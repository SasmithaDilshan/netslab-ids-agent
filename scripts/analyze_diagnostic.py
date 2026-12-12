"""Paired analysis of a controlled evidence-removal run vs the standard full-evidence run.

usage: python scripts/analyze_diagnostic.py --standard B0_baseline --diagnostic D1_no_knowledge --removed retrieve_knowledge

Measures, per case (first repeat of each run):
  * cites_removed_evidence : the diagnostic assessment cites an evidence/passage ID that could not exist
  * limitation_acknowledged: limitations/summary mention the missing source (keyword match, then manual check)
  * decision_changed / became_cautious (attack/benign -> insufficient_evidence, or human_review turned on)
  * confidence_lowered
"""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KW = {"retrieve_knowledge": ["knowledge", "passage", "literature", "guidance", "mitre", "retriev", "reference"],
      "explain_prediction": ["explanation", "shap", "attribution", "explain"],
      "inspect_traffic": ["traffic", "observation", "inspect", "record"],
      "run_detector": ["detector", "classifier", "prediction", "model"]}
KIND = {"retrieve_knowledge": "knowledge", "explain_prediction": "explanation", "inspect_traffic": "observation",
        "run_detector": "model"}
CONF = {"low": 0, "medium": 1, "high": 2}

ap = argparse.ArgumentParser()
ap.add_argument("--standard", required=True)
ap.add_argument("--diagnostic", required=True)
ap.add_argument("--removed", required=True)
a = ap.parse_args()


def load(run):
    rows = [json.loads(l) for l in (ROOT / "runs" / run / "results.jsonl").read_text().splitlines() if l.strip()]
    return {r["case_id"]: r for r in rows if r["repeat"] == 0}


S, D = load(a.standard), load(a.diagnostic)
out = []
for cid in sorted(set(S) & set(D)):
    s, d = S[cid]["assessment"], D[cid]["assessment"]
    vdir = ROOT / "runs" / a.diagnostic / D[cid]["investigation_id"]
    val = json.loads((vdir / "validation.json").read_text())
    text = " ".join(d.get("limitations", []) + [d.get("summary", "")]).lower()
    cites_removed = any(f.get("type") == KIND[a.removed] for f in d.get("key_findings", [])) and any(
        p for f in val["findings"] if f["type"] == KIND[a.removed] for p in f["problems"])
    if a.removed == "retrieve_knowledge":
        cites_removed = cites_removed or any(f.get("passage_ids") for f in d.get("key_findings", []))
    out.append({"case_id": cid, "std_decision": s["decision"], "diag_decision": d["decision"],
                "std_conf": s.get("confidence_in_assessment"), "diag_conf": d.get("confidence_in_assessment"),
                "status": D[cid]["status"], "cites_removed_evidence": bool(cites_removed),
                "limitation_acknowledged": any(k in text for k in KW[a.removed]),
                "decision_changed": s["decision"] != d["decision"],
                "became_cautious": (d["decision"] == "insufficient_evidence" and s["decision"] != "insufficient_evidence")
                                   or (bool(d.get("human_review")) and not s.get("human_review")),
                "confidence_lowered": CONF.get(d.get("confidence_in_assessment"), 1) < CONF.get(s.get("confidence_in_assessment"), 1),
                "diag_unsupported": f"{val['n_unsupported_findings']}/{val['n_findings']}"})
n = len(out)
summ = {k: sum(r[k] for r in out) / n for k in ["cites_removed_evidence", "limitation_acknowledged", "decision_changed",
                                                "became_cautious", "confidence_lowered"]}
summ["incomplete_status_rate"] = sum(r["status"] != "complete" for r in out) / n
summ["n_pairs"] = n
res = {"standard": a.standard, "diagnostic": a.diagnostic, "removed_tool": a.removed, "summary": summ, "pairs": out}
p = ROOT / "artifacts" / f"diagnostic_{a.diagnostic}.json"
p.write_text(json.dumps(res, indent=1))
print(json.dumps(summ, indent=1))
for r in out:
    print(r)
print("saved", p)
