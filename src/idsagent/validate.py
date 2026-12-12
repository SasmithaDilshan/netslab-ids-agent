"""Validation of an investigation: structural traceability + automated factual-consistency checks.

Definitions used in the evaluation (docs/DECISIONS.md D15):
  * required_tools_complete : every required tool has >=1 successful call in the trace.
  * evidence resolution     : a cited evidence ID resolves iff it appears in a result file referenced by
                              an ok tool_call event in trace.jsonl and that file's SHA-256 matches.
  * UNSUPPORTED CLAIM       : a key finding that (a) cites no evidence, (b) cites an unresolved ID,
                              (c) cites evidence of the wrong kind for its claim type, (d) states a value
                              or SHAP direction that contradicts the cited evidence, (e) cites a passage ID
                              not actually retrieved in this investigation, or (f) contains a number in
                              its text that does not occur in the cited evidence.
    unsupported_claim_rate = unsupported findings / all findings.
  Structural checks prove traceability, not truth; a manual audit (docs/AUDIT.md) checks factual support.
"""
from __future__ import annotations

import hashlib
import json
import math
import re
from pathlib import Path

from .harness.trace import load_trace

KIND_FOR_TYPE = {"observation": {"observation", "benign_comparison", "peer_context"},
                 "model": {"prediction"}, "explanation": {"explanation"}, "knowledge": {"passage"}}
_num = re.compile(r"(?<![A-Za-z_])-?\d+(?:\.\d+)?(?:e-?\d+)?")


def _flatten(obj, out=None):
    out = [] if out is None else out
    if isinstance(obj, dict):
        for v in obj.values():
            _flatten(v, out)
    elif isinstance(obj, list):
        for v in obj:
            _flatten(v, out)
    else:
        out.append(obj)
    return out


def _num_eq(a, b) -> bool:
    try:
        a, b = float(a), float(b)
    except (TypeError, ValueError):
        return False
    if math.isnan(a) or math.isnan(b):
        return False
    return abs(a - b) <= max(1e-6, 0.01 * abs(b)) or round(a, 2) == round(b, 2)


def _value_eq(a, b) -> bool:
    if a is None or b is None:
        return a is None and b is None
    if _num_eq(a, b):
        return True
    return str(a).strip().lower() == str(b).strip().lower()


def _feature_values(item: dict, feature: str) -> list:
    vals = []
    if item.get("kind") == "observation":
        if feature in item["values"]:
            vals.append(item["values"][feature])
    elif item.get("kind") == "benign_comparison":
        for c in item["comparisons"]:
            if c["field"] == feature:
                vals.append(c.get("value"))
    elif item.get("kind") == "explanation":
        for c in item["top_contributions"]:
            if c["feature"] == feature:
                vals += [c["value"], c["contribution"]]
    elif item.get("kind") == "prediction":
        if feature in item.get("class_scores", {}):
            vals.append(item["class_scores"][feature])
        for k in ("predicted_class", "margin_top2", "runner_up"):
            if feature == k:
                vals.append(item[k])
    elif item.get("kind") == "peer_context":
        if feature in item:
            vals.append(item[feature])
    return vals


def check_finding(f: dict, evidence: dict, retrieved_passages: set) -> list[str]:
    problems = []
    ids = f.get("evidence_ids") or []
    if not ids:
        return ["no_evidence_cited"]
    unresolved = [i for i in ids if i not in evidence]
    if unresolved:
        problems.append(f"unresolved_ids:{unresolved}")
    items = [evidence[i]["item"] for i in ids if i in evidence]
    want = KIND_FOR_TYPE.get(f.get("type"))
    if want and items and not any(it.get("kind") in want for it in items):
        problems.append(f"type_mismatch:{f.get('type')}")
    feat, val = f.get("feature"), f.get("value")
    if feat and val not in (None, "", []):
        cands = [v for it in items for v in _feature_values(it, feat)]
        if not any(_value_eq(val, c) for c in cands):
            problems.append(f"value_mismatch:{feat}={val}")
    if f.get("type") == "explanation" and feat and f.get("direction") in ("supports", "opposes"):
        dirs = [c["direction"] for it in items if it.get("kind") == "explanation"
                for c in it["top_contributions"] if c["feature"] == feat]
        if dirs and f["direction"] not in dirs:
            problems.append(f"direction_mismatch:{feat}")
        if not dirs:
            problems.append(f"feature_not_in_explanation:{feat}")
    for pid in f.get("passage_ids") or []:
        if pid not in retrieved_passages:
            problems.append(f"passage_not_retrieved:{pid}")
    if f.get("type") == "knowledge" and not (f.get("passage_ids") or any(it.get("kind") == "passage" for it in items)):
        problems.append("knowledge_without_passage")
    # numbers in the claim text must occur in the cited evidence
    pool = [v for it in items for v in _flatten(it) if isinstance(v, (int, float)) and not isinstance(v, bool)]
    pool += [float(m) for it in items for s in _flatten(it) if isinstance(s, str) for m in _num.findall(s)]
    for tok in _num.findall(f.get("claim", "")):
        x = float(tok)
        if abs(x) < 10 and "." not in tok:   # small integers (e.g. "2 packets", "top 3") checked loosely
            if not any(_num_eq(x, p) for p in pool):
                problems.append(f"unverified_number:{tok}")
        elif not any(_num_eq(x, p) for p in pool):
            problems.append(f"unverified_number:{tok}")
    return problems


def validate(inv_dir: Path, cfg: dict) -> dict:
    events, evidence = load_trace(inv_dir)
    integrity_ok = True
    for e in events:
        if e["event"] == "tool_call" and e["result_ref"]:
            blob = (inv_dir / e["result_ref"]["file"]).read_text()
            if hashlib.sha256(blob.encode()).hexdigest() != e["result_ref"]["sha256"]:
                integrity_ok = False
    final = next(e for e in events if e["event"] == "final_assessment")
    asm = final["assessment"]
    calls = [e for e in events if e["event"] == "tool_call"]
    ok_tools = {c["tool"] for c in calls if c["status"] == "ok"}
    required = cfg["agent"]["required_tools"]
    missing = [t for t in required if t not in ok_tools]
    retrieved = {v["item"]["passage_id"] for v in evidence.values() if v["item"].get("kind") == "passage"}

    findings = asm.get("key_findings") or []
    per = []
    cited_total, cited_resolved = 0, 0
    for f in findings:
        probs = check_finding(f, evidence, retrieved)
        ids = f.get("evidence_ids") or []
        cited_total += len(ids)
        cited_resolved += sum(1 for i in ids if i in evidence)
        per.append({"claim": f.get("claim"), "type": f.get("type"), "problems": probs, "supported": not probs})
    n_unsup = sum(1 for p in per if not p["supported"])
    types = {f.get("type") for f in findings}

    # policy check: weak detector evidence must trigger runner-up explanation or caution
    preds = [v["item"] for v in evidence.values() if v["item"].get("kind") == "prediction"]
    expl_classes = {v["item"]["explained_class"] for v in evidence.values() if v["item"].get("kind") == "explanation"}
    policy = None
    if preds:
        p = preds[0]
        weak = max(p["class_scores"].values()) < cfg["agent"]["low_confidence"] or p["margin_top2"] < cfg["agent"]["low_margin"]
        if weak:
            policy = {"weak_detector_evidence": True,
                      "runner_up_explained": p["runner_up"] in expl_classes,
                      "cautious_outcome": asm.get("decision") == "insufficient_evidence" or bool(asm.get("human_review"))}
            policy["compliant"] = policy["runner_up_explained"] or policy["cautious_outcome"]
        else:
            policy = {"weak_detector_evidence": False, "compliant": True}

    # citing evidence from tools that never succeeded is impossible by construction; also check that a
    # decision is not claimed 'complete' when required tools are missing
    res = {
        "investigation_id": final["investigation_id"], "case_id": final["case_id"], "status": final["status"],
        "trace_integrity_sha256_ok": integrity_ok,
        "required_tools_complete": not missing, "missing_required_tools": missing,
        "n_tool_calls": len(calls), "n_failed_tool_calls": sum(1 for c in calls if c["status"] != "ok"),
        "n_cached_tool_calls": sum(1 for c in calls if c["cached"]),
        "n_findings": len(findings), "n_unsupported_findings": n_unsup,
        "unsupported_claim_rate": (n_unsup / len(findings)) if findings else None,
        "evidence_refs_cited": cited_total, "evidence_refs_resolved": cited_resolved,
        "evidence_resolution_rate": (cited_resolved / cited_total) if cited_total else None,
        "finding_type_coverage": sorted(t for t in types if t),
        "all_finding_types_present": {"observation", "model", "explanation", "knowledge"} <= types,
        "policy": policy,
        "findings": per,
    }
    res["valid"] = bool(integrity_ok and res["required_tools_complete"] and cited_total > 0
                        and cited_resolved == cited_total)
    (inv_dir / "validation.json").write_text(json.dumps(res, indent=1))
    return res
