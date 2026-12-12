# Incident Report — CASE-A0FAB7

*Investigation `INV-A0FAB7-d3cc70` · run `standard` · status **budget_exhausted** · agent `qwen2.5:1.5b-instruct` (1.5B, Q4_K_M) · prompt v1.5*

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
| INV-A0FAB7-d3cc70-C01 | inspect_traffic | ok | 22.541 | E1.1, E1.2, E1.3 |  |
| INV-A0FAB7-d3cc70-C02 | run_detector | ok | 18.02 | E2.1 |  |
| INV-A0FAB7-d3cc70-C03 | explain_prediction | ok | 18.856 | E3.1 |  |
| INV-A0FAB7-d3cc70-C04 | retrieve_knowledge | ok | 0.534 | E4.1, E4.2 |  |
| INV-A0FAB7-d3cc70-C05 | explain_prediction | ok | 15.39 | E5.1 |  |
| INV-A0FAB7-d3cc70-C06 | retrieve_knowledge | ok | 0.148 | E6.1, E6.2 |  |
| INV-A0FAB7-d3cc70-C07 | explain_prediction | ok | 22.491 | E7.1 |  |
| INV-A0FAB7-d3cc70-C08 | retrieve_knowledge | ok | 0.153 | E8.1, E8.2 |  |
| INV-A0FAB7-d3cc70-C09 | explain_prediction | ok | 29.068 | E9.1 |  |
| INV-A0FAB7-d3cc70-C10 | retrieve_knowledge | ok | 0.442 | E10.1, E10.2 |  |

LLM calls: 11 · tokens in/out: 38501/1513 · wall: 21.836 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 0/0
- Unsupported findings (automated): 0/0
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*