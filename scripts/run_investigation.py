"""Run (or re-run) one investigation and show that the required tools execute.

usage:
  python scripts/run_investigation.py --case CASE-XXXXXX                # baseline config
  python scripts/run_investigation.py --case CASE-XXXXXX --config configs/efficient.yaml
  python scripts/run_investigation.py --case CASE-XXXXXX --disable-tool retrieve_knowledge   # diagnostic
  python scripts/run_investigation.py --list                            # list case IDs
  python scripts/run_investigation.py --case CASE-XXXXXX --mock         # harness smoke test (no LLM)

Outputs runs/<run-name>/<INV-ID>/{trace.jsonl, results/, assessment.json, validation.json, incident_report.md}
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from idsagent.config import ROOT, load_config  # noqa: E402
from idsagent.harness.agent import Investigation  # noqa: E402
from idsagent.harness.llm import MockLLM, OllamaLLM  # noqa: E402
from idsagent.report import render  # noqa: E402
from idsagent.resources import Monitor, hardware_info  # noqa: E402
from idsagent.tools.base import Context  # noqa: E402
from idsagent.validate import validate  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--case")
ap.add_argument("--config")
ap.add_argument("--set", action="append", default=[])
ap.add_argument("--run-name", default="adhoc")
ap.add_argument("--disable-tool", action="append", default=[])
ap.add_argument("--mock", action="store_true", help="use the scripted test double instead of an LLM")
ap.add_argument("--no-codecarbon", action="store_true")
ap.add_argument("--list", action="store_true")
a = ap.parse_args()
cfg = load_config(a.config, a.set)
ctx = Context(cfg, ROOT)
if a.list:
    print("\n".join(ctx.cases))
    sys.exit(0)
llm = MockLLM(cfg) if a.mock else OllamaLLM(cfg)
print(f"warm-up (detector + BM25 load, excluded from measurement): {ctx.warmup():.2f}s")
run_dir = ROOT / "runs" / a.run_name
label = "diagnostic:" + "+".join(a.disable_tool) if a.disable_tool else "standard"
with Monitor(codecarbon=not a.no_codecarbon) as mon:
    res = Investigation(cfg, ctx, llm, run_dir, a.case, disabled_tools=tuple(a.disable_tool), label=label).run()
inv_dir = run_dir / res["investigation_id"]
res["resources"] = mon.summary()
res["hardware"] = hardware_info()
(inv_dir / "assessment.json").write_text(json.dumps(res, indent=1, default=str))
val = validate(inv_dir, cfg)
render(inv_dir)
print("\n=== TOOL CALLS ===")
for line in (inv_dir / "trace.jsonl").read_text().splitlines():
    e = json.loads(line)
    if e["event"] == "tool_call":
        print(f"{e['call_id']}  {e['tool']:<20} {e['status']:<14} {e['duration_ms']:>9.2f} ms  evidence={e['evidence_ids']}"
              + (f"  cached_from={e['cache_origin_call_id']}" if e["cached"] else "") + (f"  error={e['error']}" if e["error"] else ""))
asm = res["assessment"]
print(f"\n=== ASSESSMENT ({res['status']}, by {res['assessment_generated_by']}) ===")
print(f"decision={asm['decision']} class={asm.get('suspected_class')} severity={asm.get('severity')} "
      f"confidence={asm.get('confidence_in_assessment')} human_review={asm.get('human_review')}")
print("summary:", asm.get("summary"))
print(f"\n=== VALIDATION === valid={val['valid']} required_tools_complete={val['required_tools_complete']} "
      f"refs_resolved={val['evidence_refs_resolved']}/{val['evidence_refs_cited']} "
      f"unsupported={val['n_unsupported_findings']}/{val['n_findings']} policy={val['policy']}")
for f in val["findings"]:
    if f["problems"]:
        print("  unsupported:", f["claim"][:90], f["problems"])
print("\nusage:", res["usage"])
print("resources:", {k: v for k, v in res["resources"].items() if k != "codecarbon"})
print("\nartifacts:", inv_dir)
