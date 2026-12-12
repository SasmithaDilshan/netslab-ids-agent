# Incident Report — CASE-AF27FF

*Investigation `INV-AF27FF-d68d9c` · run `standard` · status **budget_exhausted** · agent `qwen2.5:1.5b-instruct` (1.5B, Q4_K_M) · prompt v1.5*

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
| INV-AF27FF-d68d9c-C01 | inspect_traffic | ok | 23.908 | E1.1, E1.2, E1.3 |  |
| INV-AF27FF-d68d9c-C02 | run_detector | ok | 15.626 | E2.1 |  |
| INV-AF27FF-d68d9c-C03 | explain_prediction | ok | 25.058 | E3.1 |  |
| INV-AF27FF-d68d9c-C04 | retrieve_knowledge | ok | 1.137 | E4.1, E4.2 |  |
| INV-AF27FF-d68d9c-C05 | explain_prediction | ok | 0.0 | E5.1 | INV-AF27FF-d68d9c-C03 |
| INV-AF27FF-d68d9c-C06 | retrieve_knowledge | ok | 0.0 | E6.1, E6.2 | INV-AF27FF-d68d9c-C04 |
| INV-AF27FF-d68d9c-C07 | explain_prediction | ok | 0.0 | E7.1 | INV-AF27FF-d68d9c-C03 |
| INV-AF27FF-d68d9c-C08 | retrieve_knowledge | ok | 0.0 | E8.1, E8.2 | INV-AF27FF-d68d9c-C04 |
| INV-AF27FF-d68d9c-C09 | explain_prediction | ok | 0.0 | E9.1 | INV-AF27FF-d68d9c-C03 |
| INV-AF27FF-d68d9c-C10 | retrieve_knowledge | ok | 0.0 | E10.1, E10.2 | INV-AF27FF-d68d9c-C04 |

LLM calls: 11 · tokens in/out: 40127/1042 · wall: 17.007 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 0/0
- Unsupported findings (automated): 0/0
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*