"""Step 4: run the agent on the fixed held-out case set and compute quality + resource metrics.

usage:
  python scripts/run_eval.py --run-name B0_baseline --repeats 3
  python scripts/run_eval.py --run-name E1_compact  --repeats 3 --set agent.tool_output=compact
  python scripts/run_eval.py --run-name E2_efficient --repeats 3 --config configs/efficient.yaml
  python scripts/run_eval.py --run-name D1_no_knowledge --disable-tool retrieve_knowledge   # diagnostic
  python scripts/run_eval.py --run-name smoke --mock

Counting rule for undecided cases (docs/DECISIONS.md D16): 'insufficient_evidence' is an abstention.
Strict metrics count an abstention as an error (predicted label 'abstain'); selective metrics are
computed on decided cases only and always reported together with coverage. Nothing is excluded silently.
"""
import argparse
import json
import statistics as st
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from idsagent.config import ROOT, load_config  # noqa: E402
from idsagent.harness.agent import Investigation  # noqa: E402
from idsagent.harness.llm import MockLLM, OllamaLLM  # noqa: E402
from idsagent.report import render  # noqa: E402
from idsagent.resources import Monitor, hardware_info  # noqa: E402
from idsagent.tools.base import Context  # noqa: E402
from idsagent.validate import validate  # noqa: E402
from sklearn.metrics import f1_score  # noqa: E402


def agent_label(a: dict) -> str:
    d = a.get("decision")
    if d == "benign":
        return "benign"
    if d == "attack":
        return a.get("suspected_class") or "attack_unspecified"
    return "abstain"


def mstd(xs):
    xs = [x for x in xs if x is not None]
    if not xs:
        return None
    return {"mean": round(st.mean(xs), 4), "std": round(st.pstdev(xs), 4), "min": round(min(xs), 4),
            "max": round(max(xs), 4), "n": len(xs)}


def aggregate(rows, labels, classes):
    y = [labels[r["case_id"]]["label"] for r in rows]
    p = [r["agent_label"] for r in rows]
    det = [labels[r["case_id"]]["detector_pred"] for r in rows]
    n = len(rows)
    decided = [i for i in range(n) if p[i] != "abstain"]
    ben = [i for i in range(n) if y[i] == "benign"]
    att = [i for i in range(n) if y[i] != "benign"]
    labs = classes
    m = {
        "n_investigations": n,
        "coverage": len(decided) / n,
        "abstention_rate": 1 - len(decided) / n,
        "incomplete_rate": sum(r["status"] != "complete" for r in rows) / n,
        "accuracy_strict": float(np.mean([p[i] == y[i] for i in range(n)])),
        "macro_f1_strict": float(f1_score(y, p, labels=labs, average="macro", zero_division=0)),
        "accuracy_selective": float(np.mean([p[i] == y[i] for i in decided])) if decided else None,
        "macro_f1_selective": float(f1_score([y[i] for i in decided], [p[i] for i in decided], labels=labs,
                                             average="macro", zero_division=0)) if decided else None,
        "binary_accuracy_attack_vs_benign_strict": float(np.mean(
            [(p[i] != "benign" and p[i] != "abstain") == (y[i] != "benign") and p[i] != "abstain" for i in range(n)])),
        "false_positive_rate": (sum(p[i] not in ("benign", "abstain") for i in ben) / len(ben)) if ben else None,
        "benign_abstained": sum(p[i] == "abstain" for i in ben),
        "missed_attack_rate": (sum(p[i] == "benign" for i in att) / len(att)) if att else None,
        "detector_alone_accuracy_same_cases": float(np.mean([det[i] == y[i] for i in range(n)])),
        "detector_alone_macro_f1_same_cases": float(f1_score(y, det, labels=labs, average="macro", zero_division=0)),
        "agent_detector_agreement": float(np.mean([p[i] == det[i] for i in range(n)])),
        "required_tools_complete_rate": float(np.mean([r["validation"]["required_tools_complete"] for r in rows])),
        "evidence_refs_resolved": sum(r["validation"]["evidence_refs_resolved"] for r in rows),
        "evidence_refs_cited": sum(r["validation"]["evidence_refs_cited"] for r in rows),
        "n_findings": sum(r["validation"]["n_findings"] for r in rows),
        "n_unsupported_findings": sum(r["validation"]["n_unsupported_findings"] for r in rows),
        "all_finding_types_present_rate": float(np.mean([r["validation"]["all_finding_types_present"] for r in rows])),
        "weak_evidence_policy_compliance": (lambda xs: float(np.mean(xs)) if xs else None)(
            [r["validation"]["policy"]["compliant"] for r in rows
             if r["validation"]["policy"] and r["validation"]["policy"].get("weak_detector_evidence")]),
        "per_selection": {},
    }
    # Agent vs detector, case by case (the comparison that matters for a triage agent: strict accuracy counts an
    # escalation to a human as an error, so it cannot show the agent catching detector mistakes).
    det_wrong = [i for i in range(n) if det[i] != y[i]]
    det_right = [i for i in range(n) if det[i] == y[i]]
    m["verdicts_given"] = len(decided)
    m["wrong_verdicts_agent"] = sum(p[i] != y[i] for i in decided)
    m["wrong_verdicts_detector"] = len(det_wrong)
    m["detector_errors_escalated"] = sum(p[i] == "abstain" for i in det_wrong)
    m["detector_errors_repeated"] = sum(p[i] == det[i] for i in det_wrong)
    m["detector_errors_corrected"] = sum(p[i] == y[i] for i in det_wrong)
    m["detector_correct_confirmed"] = sum(p[i] == y[i] for i in det_right)
    m["detector_correct_escalated"] = sum(p[i] == "abstain" for i in det_right)
    m["detector_correct_overturned_wrongly"] = sum(p[i] not in (y[i], "abstain") for i in det_right)
    m["evidence_resolution_rate"] = m["evidence_refs_resolved"] / max(m["evidence_refs_cited"], 1)
    m["unsupported_claim_rate_micro"] = m["n_unsupported_findings"] / max(m["n_findings"], 1)
    for sel in ["typical", "difficult"]:
        idx = [i for i in range(n) if labels[rows[i]["case_id"]]["selection"].startswith(sel)]
        if idx:
            m["per_selection"][sel] = {"n": len(idx), "accuracy_strict": float(np.mean([p[i] == y[i] for i in idx])),
                                       "abstention": float(np.mean([p[i] == "abstain" for i in idx]))}
    res = [r["resources"] for r in rows]
    u = [r["usage"] for r in rows]
    m["resources_per_investigation"] = {
        "latency_s": mstd([x["wall_s"] for x in res]),
        "llm_wall_s": mstd([x["llm_wall_s"] for x in u]),
        "tool_wall_s": mstd([x["tool_wall_s"] for x in u]),
        "prompt_tokens": mstd([x["prompt_tokens"] for x in u]),
        "completion_tokens": mstd([x["completion_tokens"] for x in u]),
        "total_tokens": mstd([x["prompt_tokens"] + x["completion_tokens"] for x in u]),
        "llm_calls": mstd([x["llm_calls"] for x in u]),
        "tool_calls": mstd([x["tool_calls"] for x in u]),
        "invalid_llm_outputs": mstd([x["invalid_llm_outputs"] for x in u]),
        "assessment_repairs": mstd([x.get("assessment_repairs") for x in u]),
        "truncated_outputs": mstd([x.get("truncated_outputs") for x in u]),
        "context_masks": mstd([x.get("context_masks") for x in u]),
        "prefill_s": mstd([x.get("prompt_eval_s") for x in u]),
        "decode_s": mstd([x.get("eval_s") for x in u]),
        "cpu_seconds": mstd([x["cpu_seconds_harness_plus_ollama"] for x in res]),
        "peak_rss_harness_mb": mstd([x["peak_rss_harness_mb"] for x in res]),
        "peak_rss_ollama_mb": mstd([x["peak_rss_ollama_mb"] for x in res]),
        "ollama_model_size_mb": mstd([sum(m["size_mb"] for m in (x.get("ollama_loaded_models") or [])) or None for x in res]),
        "ollama_model_vram_mb": mstd([sum(m["size_vram_mb"] for m in (x.get("ollama_loaded_models") or [])) or None for x in res]),
        "energy_modelled_j": mstd([x["energy_modelled_j"] for x in res]),
    }
    return m


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config")
    ap.add_argument("--set", action="append", default=[])
    ap.add_argument("--run-name", required=True)
    ap.add_argument("--repeats", type=int, default=1)
    ap.add_argument("--disable-tool", action="append", default=[])
    ap.add_argument("--cases", nargs="*")
    ap.add_argument("--mock", action="store_true")
    ap.add_argument("--no-codecarbon", action="store_true")
    a = ap.parse_args()
    cfg = load_config(a.config, a.set)
    ctx = Context(cfg, ROOT)
    labels = json.loads((ROOT / cfg["eval"]["labels_file"]).read_text())  # evaluator only
    classes = cfg["data"]["classes"]
    llm = MockLLM(cfg) if a.mock else OllamaLLM(cfg)
    run_dir = ROOT / "runs" / a.run_name
    run_dir.mkdir(parents=True, exist_ok=True)
    label = "diagnostic:" + "+".join(a.disable_tool) if a.disable_tool else "standard"
    cases = a.cases or sorted(ctx.cases)

    # ---- warm-up (excluded from measurement; documented) ----
    warm = {"tools_s": round(ctx.warmup(), 3)}
    if not a.mock:
        t0 = time.perf_counter()
        llm.chat([{"role": "user", "content": "Reply with {\"ok\": true}"}], max_tokens=8)
        warm["llm_load_s"] = round(time.perf_counter() - t0, 3)
        # fail fast if this Ollama version rejects the v1.5 schema features (enums, maxLength, maxItems, bounded regex)
        from idsagent.harness import prompts
        from idsagent.harness.llm import LLMError
        from idsagent.tools.registry import TOOLS
        probe = prompts.step_schema(classes, list(TOOLS), ["E1.1", "E2.1"], ["ZEEK-CONN-1"])
        try:
            llm.chat([{"role": "user", "content": "Reply with a JSON object with thought 'ok' and action 'finish'."}],
                     schema=probe, max_tokens=24)
            probe2 = prompts.step_schema(classes, list(TOOLS))  # bounded-pattern form used before evidence exists
            llm.chat([{"role": "user", "content": "Reply with a JSON object with thought 'ok' and action 'finish'."}],
                     schema=probe2, max_tokens=24)
            warm["schema_probe"] = "ok"
        except LLMError as e:
            sys.exit(f"Ollama rejected the v1.5 output schema ({e}). Update Ollama or report this error; "
                     f"no investigations were run.")
    meta = {"run_name": a.run_name, "run_label": label, "config": cfg, "llm": llm.info(), "hardware": hardware_info(),
            "warmup": warm, "cases": cases, "repeats": a.repeats,
            "cache_condition": "warm model (loaded by warm-up call), tool cache is per-investigation only"}
    (run_dir / "run_meta.json").write_text(json.dumps(meta, indent=1, default=str))

    rows = []
    out = open(run_dir / "results.jsonl", "w")
    with Monitor(codecarbon=not a.no_codecarbon, label=a.run_name) as batch:
        for rep in range(a.repeats):
            for cid in cases:
                with Monitor(codecarbon=False) as mon:
                    res = Investigation(cfg, ctx, llm, run_dir, cid, label=label,
                                        disabled_tools=tuple(a.disable_tool)).run()
                inv_dir = run_dir / res["investigation_id"]
                res["resources"] = mon.summary()
                (inv_dir / "assessment.json").write_text(json.dumps(res, indent=1, default=str))
                v = validate(inv_dir, cfg)
                render(inv_dir)
                row = {"repeat": rep, "case_id": cid, "investigation_id": res["investigation_id"],
                       "status": res["status"], "agent_label": agent_label(res["assessment"]),
                       "assessment": res["assessment"], "usage": res["usage"], "resources": res["resources"],
                       "validation": {k: v[k] for k in ["valid", "required_tools_complete", "evidence_refs_cited",
                                                        "evidence_refs_resolved", "n_findings", "n_unsupported_findings",
                                                        "all_finding_types_present", "policy", "n_failed_tool_calls",
                                                        "n_cached_tool_calls"]}}
                rows.append(row)
                out.write(json.dumps(row, default=str) + "\n")
                out.flush()
                gt = labels[cid]["label"]
                print(f"[rep{rep}] {cid} true={gt:<10} agent={row['agent_label']:<20} status={res['status']:<16} "
                      f"t={res['resources']['wall_s']:.1f}s tok={res['usage']['prompt_tokens']}+{res['usage']['completion_tokens']} "
                      f"unsup={v['n_unsupported_findings']}/{v['n_findings']}", flush=True)
    out.close()
    summary = {"run_name": a.run_name, "run_label": label, "model": cfg["agent"]["model"],
               "tool_output": cfg["agent"]["tool_output"], "overall": aggregate(rows, labels, classes),
               "per_repeat": [aggregate([r for r in rows if r["repeat"] == k], labels, classes) for k in range(a.repeats)],
               "batch_resources": batch.summary()}
    cc = summary["batch_resources"].get("codecarbon") or {}
    if cc.get("energy_kwh") is not None:
        summary["energy_per_investigation_codecarbon_j"] = cc["energy_kwh"] * 3.6e6 / len(rows)
    (run_dir / "summary.json").write_text(json.dumps(summary, indent=1, default=str))
    o = summary["overall"]
    print(json.dumps({k: o[k] for k in ["accuracy_strict", "macro_f1_strict", "coverage", "false_positive_rate",
                                        "incomplete_rate", "required_tools_complete_rate", "evidence_resolution_rate",
                                        "unsupported_claim_rate_micro", "detector_alone_accuracy_same_cases",
                                        "verdicts_given", "wrong_verdicts_agent", "wrong_verdicts_detector",
                                        "detector_errors_escalated", "detector_errors_repeated",
                                        "detector_correct_confirmed", "detector_correct_escalated"]}, indent=1))
    r = o["resources_per_investigation"]
    print("repairs:", r["assessment_repairs"], "truncated:", r["truncated_outputs"], "masks:", r["context_masks"])
    print("prefill_s:", r["prefill_s"], "decode_s:", r["decode_s"])
    print("latency:", o["resources_per_investigation"]["latency_s"], "tokens:", o["resources_per_investigation"]["total_tokens"])


if __name__ == "__main__":
    main()
