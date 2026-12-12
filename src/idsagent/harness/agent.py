"""Custom agent harness: a ReAct-style loop (Yao et al., 2023) with explicit budgets.

Why a small custom harness instead of LangChain/LangGraph (docs/DECISIONS.md D13): the exercise is
graded on *provenance*; owning the loop means every tool call, LLM call and budget event is written
by our code at the moment it happens, with no hidden framework retries, prompt rewriting or
callbacks that could make the trace incomplete. It is ~250 lines and has no heavy dependencies.

Responsibilities: tool registration/execution, argument validation, retries, result caching
(marked), investigation state, budgets (tool calls, LLM calls, tokens, wall time), required-tool
gate, failure handling, trace export, final assessment capture.
"""
from __future__ import annotations

import copy
import inspect
import json
import time
import uuid

from ..tools.base import ToolError
from ..tools.registry import TOOLS, describe
from . import prompts
from .llm import LLMError
from .trace import Trace


def _compact_json(obj) -> str:
    return json.dumps(obj, separators=(",", ":"), default=str)


class Investigation:
    def __init__(self, cfg: dict, ctx, llm, run_dir, case_id: str, *, investigation_id: str | None = None,
                 disabled_tools: tuple[str, ...] = (), label: str = "standard"):
        self.cfg, self.ctx, self.llm = cfg, ctx, llm
        self.case_id = case_id
        self.inv_id = investigation_id or f"INV-{case_id.split('-')[-1]}-{uuid.uuid4().hex[:6]}"
        self.trace = Trace(run_dir, self.inv_id)
        self.b = cfg["agent"]["budgets"]
        self.required = list(cfg["agent"]["required_tools"])
        self.disabled = set(disabled_tools)
        self.run_label = label
        self.classes = cfg["data"]["classes"]
        self.usage = {"llm_calls": 0, "tool_calls": 0, "prompt_tokens": 0, "completion_tokens": 0,
                      "llm_wall_s": 0.0, "tool_wall_s": 0.0, "invalid_llm_outputs": 0, "assessment_repairs": 0,
                      "truncated_outputs": 0, "context_masks": 0, "prompt_eval_s": 0.0, "eval_s": 0.0}
        self.failures: dict[str, int] = {}
        self.cache: dict[str, tuple[str, dict]] = {}
        self.succeeded: set[str] = set()
        self._last_prompt_tokens = 0
        self._last_prompt_chars = 0
        self._map_sent = False
        self.num_ctx = int(cfg["agent"]["num_ctx"])
        self.ctx_reserve = int(cfg["agent"].get("context_reserve_tokens", 1000))

    # ---------------------------------------------------------------- tools
    def _exec_tool(self, name: str, args: dict) -> str:
        seq, call_id = self.trace.next_call_id()
        t_start = time.time()
        t0 = time.perf_counter()
        self.usage["tool_calls"] += 1
        if name not in TOOLS:
            self.trace.record_tool(seq, call_id, str(name), args, "invalid_input", t_start, 0.0, None,
                                   f"unknown tool {name!r}")
            return f"OBSERVATION call_id={call_id} tool={name} status=invalid_input error=unknown tool. Valid: {list(TOOLS)}"
        if not isinstance(args, dict):
            args = {}
        if name in self.disabled:
            err = "tool unavailable (controlled diagnostic: evidence source removed)"
            self.failures[name] = self.failures.get(name, 0) + 1
            self.trace.record_tool(seq, call_id, name, args, "unavailable", t_start, 0.0, None, err)
            return f"OBSERVATION call_id={call_id} tool={name} status=unavailable error={err}"
        key = name + _compact_json(args)
        if key in self.cache:  # identical repeated call -> served from cache, marked in trace
            origin, res = self.cache[key]
            res = copy.deepcopy(res)
            ev = self.trace.record_tool(seq, call_id, name, args, "ok", t_start, 0.0, res, None, cached_from=origin)
            return self._observation(call_id, name, "ok", res, ev, cached=origin)
        fn = TOOLS[name][1]
        allowed = set(inspect.signature(fn).parameters) - {"ctx"}
        extra = set(args) - allowed
        try:
            if extra:
                raise ToolError(f"unexpected arguments {sorted(extra)}; allowed {sorted(allowed)}")
            res = fn(self.ctx, **args)
            status, err = "ok", None
        except ToolError as e:
            res, status, err = None, "invalid_input", str(e)
        except TypeError as e:
            res, status, err = None, "invalid_input", f"bad arguments: {e}"
        except Exception as e:  # tool crashed: recorded, never hidden
            res, status, err = None, "error", f"{type(e).__name__}: {e}"
        dt = time.perf_counter() - t0
        self.usage["tool_wall_s"] += dt
        ev = self.trace.record_tool(seq, call_id, name, args, status, t_start, dt, res, err)
        if status == "ok":
            self.succeeded.add(name)
            self.cache[key] = (call_id, copy.deepcopy(res))
            return self._observation(call_id, name, status, res, ev)
        self.failures[name] = self.failures.get(name, 0) + 1
        left = self.b["max_retries_per_tool"] + 1 - self.failures[name]
        return (f"OBSERVATION call_id={call_id} tool={name} status={status} error={err} "
                f"(retries left for this tool: {max(left, 0)})")

    def _observation(self, call_id, name, status, res, ev_ids, cached=None) -> str:
        items = []
        for item in res.get("evidence", []):
            body = {k: v for k, v in item.items() if k != "evidence_id"}
            items.append(f"{item['evidence_id']} = {_compact_json(body)}")
        c = (f" cached_from={cached} DUPLICATE: identical to an earlier call, no new information; "
             f"choose a different action or finish") if cached else ""
        return (f"OBSERVATION call_id={call_id} tool={name} status={status}{c} evidence:\n" + "\n".join(items))

    # ---------------------------------------------------------------- evidence bookkeeping
    @staticmethod
    def _id_key(eid: str):
        a, b = eid[1:].split(".")
        return int(a), int(b)

    def _evidence_ids(self) -> list[str]:
        return sorted(self.trace.evidence, key=self._id_key)

    def _passage_ids(self) -> list[str]:
        return sorted({v["item"]["passage_id"] for v in self.trace.evidence.values()
                       if v["item"].get("kind") == "passage"})

    def _evidence_map(self) -> str:
        """Which evidence IDs belong to which finding type (fixes the most common v1.4 repair reasons)."""
        lines = []
        for t, kinds in self.KIND_FOR_TYPE.items():
            ids = [e for e in self._evidence_ids() if self.trace.evidence[e]["item"].get("kind") in kinds]
            if not ids:
                lines.append(f"- {t}: (no evidence available; say so in limitations)")
                continue
            if t == "knowledge":
                parts = [f"{e} (passage {self.trace.evidence[e]['item']['passage_id']})" for e in ids]
                lines.append(f"- {t}: " + ", ".join(parts) + "  -> also put the passage IDs in passage_ids")
            else:
                lines.append(f"- {t}: " + ", ".join(ids))
        return "\n".join(lines)

    def _all_required_done(self) -> bool:
        return all(t in self.succeeded or t in self._unavailable() for t in self.required)

    # ---------------------------------------------------------------- context guard
    def _guard_context(self, msgs: list[dict]) -> None:
        """Keep the next prompt inside num_ctx WITHOUT an LLM summariser (docs/DECISIONS.md D20).

        Ollama silently drops the oldest non-system messages when a prompt is too long, which would remove
        the case and the earliest evidence. Instead, when the estimated prompt plus a reply reserve would not
        fit, the harness replaces the OLDEST observations with a deterministic digest (evidence IDs and the
        start of each item). The full results stay in the trace, so the validator is unaffected."""
        chars = sum(len(m["content"]) for m in msgs)
        ratio = (self._last_prompt_tokens / self._last_prompt_chars) if self._last_prompt_chars else 1 / 3.5
        est = int(chars * ratio)
        if est + self.ctx_reserve <= self.num_ctx:
            return
        masked = []
        obs_idx = [i for i, m in enumerate(msgs) if m["role"] == "user" and m["content"].startswith("OBSERVATION")
                   and "[digest]" not in m["content"]]
        for i in obs_idx[:-1]:  # never mask the newest observation
            lines = msgs[i]["content"].split("\n")
            digest = [lines[0] + " [digest]"]
            for ln in lines[1:]:
                digest.append(ln if len(ln) <= 160 else ln[:160] + " ...[cut by harness; full result in trace]")
            msgs[i] = {"role": "user", "content": "\n".join(digest)}
            masked.append(i)
            chars = sum(len(m["content"]) for m in msgs)
            if int(chars * ratio) + self.ctx_reserve <= self.num_ctx:
                break
        new_est = int(sum(len(m["content"]) for m in msgs) * ratio)
        if not masked:  # nothing old enough to mask: record the risk, never hide it
            self.trace.log("context_over_limit", estimated_tokens=est, num_ctx=self.num_ctx, reserve=self.ctx_reserve)
            return
        self.usage["context_masks"] += 1
        self.trace.log("context_masked", estimated_tokens_before=est, estimated_tokens_after=new_est,
                       num_ctx=self.num_ctx, reserve=self.ctx_reserve, masked_message_indexes=masked,
                       still_over=new_est + self.ctx_reserve > self.num_ctx)

    # ---------------------------------------------------------------- assessment pre-check
    KIND_FOR_TYPE = {"observation": {"observation", "benign_comparison", "peer_context"}, "model": {"prediction"},
                     "explanation": {"explanation"}, "knowledge": {"passage"}}
    TOOL_FOR_TYPE = {"observation": "inspect_traffic", "model": "run_detector", "explanation": "explain_prediction",
                     "knowledge": "retrieve_knowledge"}

    def _precheck(self, asm: dict) -> list[str]:
        """STRUCTURAL check only (IDs exist, passages retrieved, finding types present). Value, sign and
        number fidelity are deliberately NOT checked here, so the independent validator still measures them."""
        problems = []
        ev = self.trace.evidence
        retrieved = {v["item"]["passage_id"] for v in ev.values() if v["item"].get("kind") == "passage"}
        findings = asm.get("key_findings") or []
        for i, f in enumerate(findings, 1):
            ids = f.get("evidence_ids") or []
            if not ids:
                problems.append(f"finding {i}: cites no evidence_ids")
            bad = [x for x in ids if x not in ev]
            if bad:
                problems.append(f"finding {i}: evidence IDs not returned by any successful tool call: {bad}")
            kinds = {ev[x]["item"].get("kind") for x in ids if x in ev}
            want = self.KIND_FOR_TYPE.get(f.get("type"))
            if want and kinds and not (kinds & want):
                problems.append(f"finding {i}: type '{f.get('type')}' must cite {self.TOOL_FOR_TYPE[f['type']]} evidence")
            badp = [p for p in (f.get("passage_ids") or []) if p not in retrieved]
            if badp:
                problems.append(f"finding {i}: passage_ids not retrieved in this investigation: {badp} "
                                f"(retrieved: {sorted(retrieved)})")
        # consistency: overriding a confident detector needs justification
        preds = [v["item"] for v in ev.values() if v["item"].get("kind") == "prediction"]
        sc = asm.get("suspected_class")
        if preds:
            p0 = preds[0]
            top = max(p0["class_scores"].values())
            dp, dec = p0["predicted_class"], asm.get("decision")
            if top >= 0.9:
                agent_cls = sc if dec == "attack" else ("benign" if dec == "benign" else None)
                if dp == "benign" and dec in ("insufficient_evidence", "attack") and not self._benign_flags():
                    problems.append(f"the detector is confident the flow is benign (score {top}) and the benign "
                                    f"comparison flags no field as rare or outside the benign p01-p99 range. Decide "
                                    f"'benign', or cite a flagged comparison that justifies doubting the detector")
                elif dec == "attack" and sc and sc != dp and dp != "benign":
                    problems.append(f"suspected_class '{sc}' contradicts the detector's '{dp}' (score {top}). Use "
                                    f"'{dp}', or cite evidence that justifies the override ('dos' = single source, "
                                    f"'ddos' = many sources)")
                elif agent_cls == "benign" and dp != "benign":
                    problems.append(f"decision 'benign' contradicts a confident detector ('{dp}', score {top}). Check "
                                    f"the benign comparison for rare or out-of-range values; if the conflict is real, "
                                    f"use confidence 'low' with human_review true (decision rule C)")
                elif dec == "insufficient_evidence" and dp != "benign":
                    problems.append(f"'insufficient_evidence' while the detector is confident ('{dp}', score {top}). "
                                    f"Per decision rules A-B, decide 'attack' with class '{dp}' unless you cite specific "
                                    f"conflicting traffic evidence (rule C)")
        present = {f.get("type") for f in findings}
        for t, tool in self.TOOL_FOR_TYPE.items():
            if t not in present and tool in self.succeeded:
                problems.append(f"missing a '{t}' finding (evidence from {tool} is available)")
        return problems

    def _benign_flags(self) -> list[str]:
        out = []
        for v in self.trace.evidence.values():
            it = v["item"]
            if it.get("kind") == "benign_comparison":
                out += [c["field"] for c in it.get("comparisons", [])
                        if c.get("outside_benign_p01_p99") or c.get("rare_in_benign")]
        return out

    # ---------------------------------------------------------------- budgets
    def _tokens(self):
        return self.usage["prompt_tokens"] + self.usage["completion_tokens"]

    def _budget_state(self, t0):
        return {"llm_calls_left": self.b["max_llm_calls"] - self.usage["llm_calls"],
                "tool_calls_left": self.b["max_tool_calls"] - self.usage["tool_calls"],
                "tokens_left": self.b["max_total_tokens"] - self._tokens(),
                "seconds_left": self.b["max_wall_seconds"] - (time.perf_counter() - t0)}

    def _unavailable(self) -> set[str]:
        lim = self.b["max_retries_per_tool"] + 1
        return {t for t in self.required if t not in self.succeeded and (t in self.disabled or self.failures.get(t, 0) >= lim)}

    # ---------------------------------------------------------------- loop
    def run(self) -> dict:
        t0 = time.perf_counter()
        a = self.cfg["agent"]
        suggest = a.get("suggest_tool_order", True)
        self._tool_names = list(TOOLS) if suggest else sorted(TOOLS)
        system = prompts.SYSTEM.format(tools=describe(self._tool_names), low_conf=a["low_confidence"],
                                       low_margin=a["low_margin"], classes=self.classes,
                                       order_hint=prompts.ORDER_HINT if suggest else prompts.NO_ORDER_HINT,
                                       required_list=(prompts.REQUIRED_LIST_V15 if suggest else ", ".join(sorted(TOOLS))))
        payload = {"case_id": self.case_id, "objective": "investigate network intrusion alert for this case"}
        msgs = [{"role": "system", "content": system},
                {"role": "user", "content": prompts.USER.format(payload=json.dumps(payload))}]
        self.trace.log("investigation_start", case_id=self.case_id, run_label=self.run_label,
                       prompt_version=prompts.PROMPT_VERSION, llm=self.llm.info(),
                       budgets=self.b, required_tools=self.required, disabled_tools=sorted(self.disabled),
                       tool_output=a.get("tool_output"), config_model=a["model"],
                       prompt_variant="order_hint" if suggest else "no_order_hint")
        assessment, status, stop_reason = None, "running", None
        while True:
            st = self._budget_state(t0)
            if st["llm_calls_left"] <= 0 or st["tokens_left"] <= 0 or st["seconds_left"] <= 0:
                status, stop_reason = "budget_exhausted", {k: v for k, v in st.items()}
                self.trace.log("budget_exhausted", **st)
                break
            # the next call re-sends the whole conversation: expect ~ last prompt + ~1.5k new tokens
            need_next = self._last_prompt_tokens + 1500
            if st["llm_calls_left"] == 1 or st["tool_calls_left"] <= 0 or st["tokens_left"] < need_next:
                msgs.append({"role": "user", "content": prompts.FINISH_NOW.format(left=st["llm_calls_left"])})
                self.trace.log("budget_notice", **st)
            self._guard_context(msgs)
            schema = prompts.step_schema(self.classes, self._tool_names, self._evidence_ids(), self._passage_ids())
            try:
                out = self.llm.chat(msgs, schema=schema, max_tokens=1400)
            except LLMError as e:
                self.trace.log("llm_error", error=str(e))
                status, stop_reason = "llm_failure", str(e)
                break
            self.usage["llm_calls"] += 1
            self._last_prompt_tokens = out["prompt_tokens"]
            self._last_prompt_chars = sum(len(m["content"]) for m in msgs)
            self.usage["prompt_eval_s"] += out.get("prompt_eval_s") or 0.0
            self.usage["eval_s"] += out.get("eval_s") or 0.0
            self.usage["prompt_tokens"] += out["prompt_tokens"]
            self.usage["completion_tokens"] += out["completion_tokens"]
            self.usage["llm_wall_s"] += out["wall_s"]
            self.trace.log("llm_call", n=self.usage["llm_calls"], prompt_tokens=out["prompt_tokens"],
                           completion_tokens=out["completion_tokens"], wall_s=round(out["wall_s"], 3),
                           load_s=round(out["load_s"], 3), prompt_eval_s=round(out.get("prompt_eval_s") or 0, 3),
                           eval_s=round(out.get("eval_s") or 0, 3), done_reason=out.get("done_reason"),
                           output=out["text"])
            if out.get("done_reason") == "length":
                # cut off at num_predict (dev_v14: a greedy repetition loop). The broken text is NOT added to
                # the conversation (it would only waste context); the model is asked once more, then we stop.
                self.usage["truncated_outputs"] += 1
                self.usage["invalid_llm_outputs"] += 1
                self.trace.log("llm_output_truncated", n=self.usage["llm_calls"],
                               completion_tokens=out["completion_tokens"])
                if self.usage["truncated_outputs"] >= 2:
                    status, stop_reason = "llm_failure", "repeated_truncated_output"
                    break
                msgs.append({"role": "user", "content": prompts.TRUNCATED})
                continue
            try:
                step = json.loads(out["text"])
                action = step["action"]
            except (json.JSONDecodeError, KeyError, TypeError):
                self.usage["invalid_llm_outputs"] += 1
                msgs.append({"role": "user", "content": "INVALID: reply with one JSON object following the PROTOCOL."})
                continue
            msgs.append({"role": "assistant", "content": out["text"]})
            if action == "call_tool":
                if st["tool_calls_left"] <= 0:
                    msgs.append({"role": "user", "content": "REJECTED: tool-call budget exhausted; finish now."})
                    self.trace.log("tool_budget_rejected")
                    continue
                obs = self._exec_tool(step.get("tool"), step.get("args") or {})
                if not self._map_sent and self._all_required_done():
                    self._map_sent = True
                    obs += "\n\n" + prompts.EVIDENCE_MAP.format(lines=self._evidence_map())
                    self.trace.log("evidence_map_sent")
                msgs.append({"role": "user", "content": obs})
                continue
            if action == "finish":
                missing = [t for t in self.required if t not in self.succeeded and t not in self._unavailable()]
                asm = step.get("assessment")
                if missing and self._budget_state(t0)["llm_calls_left"] > 1:
                    self.trace.log("finish_rejected", missing_tools=missing)
                    msgs.append({"role": "user", "content": prompts.MISSING_TOOLS.format(missing=missing)})
                    continue
                if not isinstance(asm, dict):
                    self.usage["invalid_llm_outputs"] += 1
                    msgs.append({"role": "user", "content": "INVALID: finish requires an 'assessment' object."})
                    continue
                problems = self._precheck(asm)
                if (problems and self.usage["assessment_repairs"] < self.b.get("max_assessment_repairs", 1)
                        and self._budget_state(t0)["llm_calls_left"] > 1):
                    self.usage["assessment_repairs"] += 1
                    self.trace.log("finish_rejected", reason="assessment_precheck", problems=problems)
                    msgs.append({"role": "user", "content": prompts.ASSESSMENT_REJECTED.format(
                        problems="\n".join(f"- {p}" for p in problems)) + "\n" + prompts.EVIDENCE_MAP.format(
                        lines=self._evidence_map())})
                    continue
                if problems:
                    self.trace.log("assessment_precheck_unresolved", problems=problems)
                assessment = asm
                status = "complete" if not missing and not self._unavailable() else "incomplete"
                break
            self.usage["invalid_llm_outputs"] += 1
            msgs.append({"role": "user", "content": "INVALID: action must be call_tool or finish."})

        generated_by = "agent"
        if assessment is None:
            generated_by = "harness_fallback"
            assessment = {"decision": "insufficient_evidence", "suspected_class": None, "severity": "none",
                          "confidence_in_assessment": "low",
                          "summary": f"Investigation ended without an agent assessment ({status}).",
                          "key_findings": [], "alternative_explanations": [],
                          "limitations": [f"investigation stopped: {status}"],
                          "recommended_response": "Escalate to a human analyst.", "human_review": True}
            if status == "running":
                status = "incomplete"
        wall = time.perf_counter() - t0
        result = {"investigation_id": self.inv_id, "case_id": self.case_id, "run_label": self.run_label,
                  "status": status, "stop_reason": stop_reason, "assessment_generated_by": generated_by,
                  "tools_succeeded": sorted(self.succeeded), "tools_unavailable": sorted(self._unavailable()),
                  "usage": {**self.usage, "wall_s": round(wall, 3)}, "assessment": assessment,
                  "llm_model": self.llm.model}
        self.trace.export()
        self.trace.log("final_assessment", **result)
        (self.trace.dir / "assessment.json").write_text(json.dumps(result, indent=1, default=str))
        return result
