"""Generate a manual-audit worksheet for selected investigations (docs/AUDIT.md describes the rubric).

For each finding it prints the claim next to the exact cited evidence, so the auditor can judge:
  A1 numerical accuracy   A2 agreement with explanation output   A3 passage supports the claim
  A4 alternatives/uncertainty handled   A5 proportionate response
usage: python scripts/audit_sheet.py --run B0_baseline --cases CASE-1 CASE-2 ...   (default: 1 benign, 2 attack, 2 difficult)
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from idsagent.config import load_config  # noqa: E402
from idsagent.harness.trace import load_trace  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--run", required=True)
ap.add_argument("--cases", nargs="*")
a = ap.parse_args()
cfg = load_config()
labels = json.loads((ROOT / cfg["eval"]["labels_file"]).read_text())
rows = [json.loads(l) for l in (ROOT / "runs" / a.run / "results.jsonl").read_text().splitlines() if l.strip()]
rows = [r for r in rows if r["repeat"] == 0]
if not a.cases:
    pick = []
    for want in [lambda l: l["label"] == "benign" and l["selection"] == "typical",
                 lambda l: l["label"] != "benign" and l["selection"] == "typical",
                 lambda l: l["label"] != "benign" and l["selection"] == "typical",
                 lambda l: l["selection"].startswith("difficult"), lambda l: l["selection"].startswith("difficult")]:
        c = next((r["case_id"] for r in rows if want(labels[r["case_id"]]) and r["case_id"] not in pick), None)
        if c:
            pick.append(c)
    a.cases = pick
L = [f"# Manual audit worksheet — run `{a.run}`", "",
     "Score each finding: A1 numbers correct (Y/N) · A2 consistent with explanation output (Y/N/NA) · "
     "A3 cited passage supports the claim (Y/Partial/N/NA). Per case: A4 alternatives & uncertainty adequate (1-3) · "
     "A5 response proportionate (1-3).", ""]
for cid in a.cases:
    r = next(x for x in rows if x["case_id"] == cid)
    inv = ROOT / "runs" / a.run / r["investigation_id"]
    _, ev = load_trace(inv)
    val = json.loads((inv / "validation.json").read_text())
    asm = r["assessment"]
    lab = labels[cid]
    L += [f"## {cid} — truth: {lab['label']} ({lab['attack_type']}), selection: {lab['selection']}",
          f"Agent: **{asm['decision']} / {asm.get('suspected_class')}**, confidence {asm.get('confidence_in_assessment')}, "
          f"human_review {asm.get('human_review')}. Detector: {lab['detector_pred']} ({lab['detector_conf']}).", "",
          f"Summary: {asm.get('summary')}", ""]
    for i, f in enumerate(asm.get("key_findings", []), 1):
        probs = val["findings"][i - 1]["problems"]
        L.append(f"**F{i} [{f.get('type')}]** {f.get('claim')}  ")
        L.append(f"feature={f.get('feature')} value={f.get('value')} direction={f.get('direction')} passages={f.get('passage_ids')}  ")
        L.append(f"automated check: {'OK' if not probs else probs}")
        for eid in f.get("evidence_ids", []):
            item = ev.get(eid, {}).get("item")
            s = json.dumps(item, default=str) if item else "UNRESOLVED"
            L.append(f"    - `{eid}`: {s[:600]}")
        L += ["  A1: __  A2: __  A3: __  notes: ____", ""]
    L += ["Alternatives: " + "; ".join(asm.get("alternative_explanations", [])),
          "Limitations: " + "; ".join(asm.get("limitations", [])),
          "Response: " + asm.get("recommended_response", ""), "", "A4: __  A5: __  overall verdict: ____", "", "---", ""]
p = ROOT / "artifacts" / f"audit_{a.run}.md"
p.write_text("\n".join(L))
print("wrote", p, "cases:", a.cases)
