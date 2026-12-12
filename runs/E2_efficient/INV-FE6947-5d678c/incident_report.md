# Incident Report — CASE-FE6947

*Investigation `INV-FE6947-5d678c` · run `standard` · status **budget_exhausted** · agent `qwen2.5:1.5b-instruct` (1.5B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | none |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
Investigation ended without an agent assessment (budget_exhausted).

## Key findings and evidence
## Alternative explanations

## Limitations
- investigation stopped: budget_exhausted

## Recommended response
Escalate to a human analyst.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-FE6947-5d678c-C01 | inspect_traffic | ok | 24.127 | E1.1, E1.2, E1.3 |  |
| INV-FE6947-5d678c-C02 | run_detector | ok | 40.61 | E2.1 |  |
| INV-FE6947-5d678c-C03 | explain_prediction | ok | 15.202 | E3.1 |  |
| INV-FE6947-5d678c-C04 | retrieve_knowledge | ok | 0.241 | E4.1, E4.2 |  |
| INV-FE6947-5d678c-C05 | retrieve_knowledge | ok | 0.0 | E5.1, E5.2 | INV-FE6947-5d678c-C04 |
| INV-FE6947-5d678c-C06 | explain_prediction | ok | 15.707 | E6.1 |  |
| INV-FE6947-5d678c-C07 | retrieve_knowledge | ok | 0.214 | E7.1, E7.2 |  |
| INV-FE6947-5d678c-C08 | explain_prediction | ok | 21.982 | E8.1 |  |
| INV-FE6947-5d678c-C09 | retrieve_knowledge | ok | 0.224 | E9.1, E9.2 |  |
| INV-FE6947-5d678c-C10 | explain_prediction | ok | 0.0 | E10.1 | INV-FE6947-5d678c-C03 |

LLM calls: 11 · tokens in/out: 43051/2553 · wall: 35.712 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 0/0
- Unsupported findings (automated): 0/0
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*