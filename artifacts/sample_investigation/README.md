# Sample investigation: CASE-369BF7

One complete investigation from the B0 baseline evaluation run (`runs/B0_baseline/INV-369BF7-3dfa4a`),
copied here unchanged as the submission's sample.

| File | What it is |
|---|---|
| `incident_report.pdf` (and `.md`) | the human-readable incident report |
| `assessment.json` | the machine-readable final assessment (decision, findings with evidence IDs, alternatives, limitations, response) |
| `trace.jsonl` | the execution trace written by the harness: every LLM call and tool call, with timestamps, arguments, status and duration |
| `results/` | the saved result of each tool call (`-C01` traffic, `-C02` detector, `-C03` explanation, `-C04` knowledge); the trace stores each file's SHA-256 |
| `evidence_index.json` | evidence IDs (E1.1, E2.1, …) mapped to the call and result file they came from |
| `validation.json` | the validator's verdict: tools completed, citations resolved, files unchanged, unsupported claims |

**The case:** a held-out flow the detector scores benign at only 0.43 (runner-up ddos 0.37). The traffic looks
normal against benign traffic, so the agent answers *insufficient evidence* and asks for human review.
Validation: all required tools ran, 8 of 8 citations resolve, 0 of 4 claims unsupported.

**Rerun it and show that the required tools execute** (from the repository root, with Ollama running):

```
python scripts/run_investigation.py --case CASE-369BF7 --run-name sample
python scripts/show_trace.py sample CASE-369BF7
```

The tool results reproduce exactly; the agent's wording can vary slightly between runs (see report, Section 5).
