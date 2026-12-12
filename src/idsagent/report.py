"""Render a human-readable incident report (Markdown) from the assessment + trace evidence."""
from __future__ import annotations

import json
from pathlib import Path

from .harness.trace import load_trace


def _fmt_ev(eid, evidence):
    if eid not in evidence:
        return f"`{eid}` (UNRESOLVED)"
    return f"`{eid}` ({evidence[eid]['tool']}, {evidence[eid]['call_id']})"


def render(inv_dir: Path) -> str:
    events, evidence = load_trace(inv_dir)
    start = next(e for e in events if e["event"] == "investigation_start")
    final = next(e for e in events if e["event"] == "final_assessment")
    val = json.loads((inv_dir / "validation.json").read_text()) if (inv_dir / "validation.json").exists() else {}
    a = final["assessment"]
    L = [f"# Incident Report — {final['case_id']}", "",
         f"*Investigation `{final['investigation_id']}` · run `{final['run_label']}` · status **{final['status']}** · "
         f"agent `{start['llm'].get('model')}` ({start['llm'].get('parameter_size','?')}, {start['llm'].get('quantization_level','?')}) · "
         f"prompt {start['prompt_version']}*", "",
         "| Field | Value |", "|---|---|",
         f"| Decision | **{a.get('decision')}** |",
         f"| Suspected class | {a.get('suspected_class')} |",
         f"| Severity | {a.get('severity')} |",
         f"| Confidence in assessment | {a.get('confidence_in_assessment')} |",
         f"| Human review recommended | {a.get('human_review')} |", "",
         "## Summary", a.get("summary", ""), "", "## Key findings and evidence"]
    sections = [("observation", "Observed behaviour (vs. benign reference)"), ("model", "Detector evidence"),
                ("explanation", "Model explanation (TreeSHAP, raw log-odds)"), ("knowledge", "Security interpretation")]
    vf = {f["claim"]: f for f in val.get("findings", [])}
    for t, title in sections:
        fs = [f for f in a.get("key_findings", []) if f.get("type") == t]
        if not fs:
            continue
        L.append(f"### {title}")
        for f in fs:
            cites = ", ".join(_fmt_ev(e, evidence) for e in f.get("evidence_ids", []))
            pids = f.get("passage_ids") or []
            src = ""
            for p in pids:
                hit = next((v["item"] for v in evidence.values() if v["item"].get("passage_id") == p), None)
                src += f" — passage `{p}`: [{hit['source_title']}]({hit['url']})" if hit else f" — passage `{p}` (not retrieved)"
            flag = "" if vf.get(f["claim"], {}).get("supported", True) else f"  ⚠️ validator: {vf[f['claim']]['problems']}"
            L.append(f"- {f.get('claim')} [{cites}]{src}{flag}")
        L.append("")
    L += ["## Alternative explanations"] + [f"- {x}" for x in a.get("alternative_explanations", [])] + [""]
    L += ["## Limitations"] + [f"- {x}" for x in a.get("limitations", [])] + [""]
    L += ["## Recommended response", a.get("recommended_response", ""), ""]
    L += ["## Execution record", "| Call ID | Tool | Status | ms | Evidence IDs | Cached |", "|---|---|---|---|---|---|"]
    for e in events:
        if e["event"] == "tool_call":
            L.append(f"| {e['call_id']} | {e['tool']} | {e['status']} | {e['duration_ms']} | {', '.join(e['evidence_ids'])} | "
                     f"{e['cache_origin_call_id'] or ''} |")
    u = final["usage"]
    L += ["", f"LLM calls: {u['llm_calls']} · tokens in/out: {u['prompt_tokens']}/{u['completion_tokens']} · "
          f"wall: {u['wall_s']} s", ""]
    if val:
        L += ["## Validation", f"- Required tools complete: **{val['required_tools_complete']}** {val['missing_required_tools'] or ''}",
              f"- Evidence references resolved: {val['evidence_refs_resolved']}/{val['evidence_refs_cited']}",
              f"- Unsupported findings (automated): {val['n_unsupported_findings']}/{val['n_findings']}",
              f"- Trace integrity (SHA-256): {val['trace_integrity_sha256_ok']}",
              f"- Weak-evidence policy: {val['policy']}",
              "", "*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*"]
    md = "\n".join(L)
    (inv_dir / "incident_report.md").write_text(md)
    return md
