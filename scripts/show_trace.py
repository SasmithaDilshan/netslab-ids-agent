"""Print an investigation trace as a readable timeline.

usage:
  python scripts/show_trace.py runs/dev_v15/INV-32F272-66b42a      # one investigation folder
  python scripts/show_trace.py dev_v15 DEV-32F272                  # run name + case id
  python scripts/show_trace.py B0_baseline CASE-AF27FF --full      # --full: whole model outputs
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def find_dir(args) -> Path:
    p = Path(args.target)
    if p.is_dir():
        return p
    run = ROOT / "runs" / args.target
    if not args.case:
        sys.exit(f"give a case id, e.g.: python scripts/show_trace.py {args.target} DEV-32F272")
    hits = sorted(run.glob(f"INV-{args.case.split('-')[-1]}-*"))
    if not hits:
        sys.exit(f"no investigation for {args.case} in {run}")
    if len(hits) > 1:
        print(f"({len(hits)} investigations for this case, e.g. repeats; showing the first: {hits[0].name})\n")
    return hits[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("target", help="investigation folder, or a run name under runs/")
    ap.add_argument("case", nargs="?", help="case id when target is a run name")
    ap.add_argument("--full", action="store_true", help="print whole model outputs")
    a = ap.parse_args()
    d = find_dir(a)
    cut = None if a.full else 140
    for line in (d / "trace.jsonl").read_text().splitlines():
        e = json.loads(line)
        ev = e["event"]
        if ev == "investigation_start":
            llm = e.get("llm", {})
            print(f"START  {e['case_id']}  prompt {e.get('prompt_version')}  {llm.get('model')}  "
                  f"digest {str(llm.get('digest'))[:12]}  disabled tools: {e.get('disabled_tools') or 'none'}")
        elif ev == "llm_call":
            out = e["output"] if cut is None else e["output"][:cut]
            print(f"LLM  #{e['n']}  in={e['prompt_tokens']} out={e['completion_tokens']}  {e['wall_s']}s  "
                  f"(stop: {e.get('done_reason')})\n       {out}")
        elif ev == "tool_call":
            sha = e["result_ref"]["sha256"][:10] if e.get("result_ref") else "-"
            cached = f"  CACHED from {e['cache_origin_call_id']}" if e.get("cached") else ""
            err = f"  error: {e['error']}" if e.get("error") else ""
            print(f"TOOL {e['call_id'][-3:]}  {e['tool']}  {json.dumps(e['arguments'])}  -> {e['status']}  "
                  f"{e['duration_ms']} ms  ids={e['evidence_ids']}  sha={sha}{cached}{err}")
        elif ev == "final_assessment":
            asm = e["assessment"]
            print(f"FINAL  status={e['status']}  decision={asm.get('decision')}  class={asm.get('suspected_class')}  "
                  f"confidence={asm.get('confidence_in_assessment')}  human_review={asm.get('human_review')}  "
                  f"(written by: {e.get('assessment_generated_by')})")
        else:
            extra = {k: v for k, v in e.items() if k not in ("investigation_id", "event", "ts")}
            print(f"{ev.upper()}  {json.dumps(extra)[:300]}")
    v = d / "validation.json"
    if v.exists():
        v = json.loads(v.read_text())
        print(f"\nVALIDATION  refs {v['evidence_refs_resolved']}/{v['evidence_refs_cited']}  "
              f"unsupported {v['n_unsupported_findings']}/{v['n_findings']}  sha_ok={v['trace_integrity_sha256_ok']}  "
              f"policy={v['policy']}")
        for f in v["findings"]:
            if not f["supported"]:
                print(f"  UNSUPPORTED: {f['claim']}  -> {f['problems']}")
    print(f"\nReport: {d / 'incident_report.md'}")


if __name__ == "__main__":
    main()
