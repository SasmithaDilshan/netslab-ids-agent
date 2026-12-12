# Incident Report — CASE-A0FAB7

*Investigation `INV-A0FAB7-bec30d` · run `standard` · status **budget_exhausted** · agent `qwen2.5:1.5b-instruct` (1.5B, Q4_K_M) · prompt v1.5*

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
| INV-A0FAB7-bec30d-C01 | inspect_traffic | ok | 49.926 | E1.1, E1.2, E1.3 |  |
| INV-A0FAB7-bec30d-C02 | run_detector | ok | 6.922 | E2.1 |  |
| INV-A0FAB7-bec30d-C03 | explain_prediction | ok | 17.7 | E3.1 |  |
| INV-A0FAB7-bec30d-C04 | retrieve_knowledge | ok | 0.388 | E4.1, E4.2 |  |
| INV-A0FAB7-bec30d-C05 | explain_prediction | ok | 27.554 | E5.1 |  |
| INV-A0FAB7-bec30d-C06 | retrieve_knowledge | ok | 0.625 | E6.1, E6.2 |  |
| INV-A0FAB7-bec30d-C07 | explain_prediction | ok | 18.035 | E7.1 |  |
| INV-A0FAB7-bec30d-C08 | retrieve_knowledge | ok | 0.158 | E8.1, E8.2 |  |
| INV-A0FAB7-bec30d-C09 | explain_prediction | ok | 17.757 | E9.1 |  |
| INV-A0FAB7-bec30d-C10 | retrieve_knowledge | ok | 0.573 | E10.1, E10.2 |  |

LLM calls: 11 · tokens in/out: 38501/1513 · wall: 21.503 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 0/0
- Unsupported findings (automated): 0/0
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*