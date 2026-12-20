# Sample investigation: CASE-2D3C9F (TCP port scan)

One complete investigation from the B0 baseline evaluation run (`runs/B0_baseline/INV-2D3C9F-27acab`),
copied here unchanged as the submission's sample.

| File | What it is |
|---|---|
| `incident_report.pdf` (and `.md`) | the human-readable incident report |
| `assessment.json` | the machine-readable final assessment (decision, findings with evidence IDs, alternatives, limitations, response) |
| `trace.jsonl` | the execution trace written by the harness: every LLM call and tool call, with timestamps, arguments, status and duration |
| `results/` | the saved result of each tool call (`-C01` traffic, `-C02` detector, `-C03` explanation, `-C04` knowledge); the trace stores each file's SHA-256 |
| `evidence_index.json` | evidence IDs (E1.1, E2.1, …) mapped to the call and result file they came from |
| `validation.json` | the validator's verdict: tools completed, citations resolved, files unchanged, unsupported claims |

**The case:** a held-out TCP flow to port 30789 that the target rejected (`REJ`, history `Sr`: SYN, then reset),
2 packets, no data. The detector predicts probe (score 1.0). The agent concludes **attack, probe (port scan)**,
citing the traffic record, the detector, the SHAP explanation and passages from the Zeek documentation and the
Nmap reference guide. Validation: all 4 required tools ran, 7 of 7 citations resolve, 0 of 4 claims unsupported.
The true label (used only for scoring) is probe, TCP port scan.

**Rerun it and show that the required tools execute** (from the repository root, with Ollama running):

```
python scripts/run_investigation.py --case CASE-2D3C9F --run-name sample
python scripts/show_trace.py sample CASE-2D3C9F
```

The tool results reproduce exactly; the agent's wording can vary slightly between runs (see report, Section 5).
