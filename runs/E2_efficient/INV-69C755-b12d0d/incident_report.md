# Incident Report — CASE-69C755

*Investigation `INV-69C755-b12d0d` · run `standard` · status **budget_exhausted** · agent `qwen2.5:1.5b-instruct` (1.5B, Q4_K_M) · prompt v1.5*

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
| INV-69C755-b12d0d-C01 | inspect_traffic | ok | 19.475 | E1.1, E1.2, E1.3 |  |
| INV-69C755-b12d0d-C02 | run_detector | ok | 20.225 | E2.1 |  |
| INV-69C755-b12d0d-C03 | explain_prediction | ok | 20.459 | E3.1 |  |
| INV-69C755-b12d0d-C04 | retrieve_knowledge | ok | 0.321 | E4.1, E4.2 |  |
| INV-69C755-b12d0d-C05 | explain_prediction | ok | 26.053 | E5.1 |  |
| INV-69C755-b12d0d-C06 | retrieve_knowledge | ok | 0.28 | E6.1, E6.2 |  |
| INV-69C755-b12d0d-C07 | explain_prediction | ok | 24.66 | E7.1 |  |
| INV-69C755-b12d0d-C08 | retrieve_knowledge | ok | 0.282 | E8.1, E8.2 |  |
| INV-69C755-b12d0d-C09 | explain_prediction | ok | 16.091 | E9.1 |  |
| INV-69C755-b12d0d-C10 | retrieve_knowledge | ok | 0.116 | E10.1, E10.2 |  |

LLM calls: 11 · tokens in/out: 39989/1160 · wall: 17.398 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 0/0
- Unsupported findings (automated): 0/0
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*