# Incident Report — CASE-A1739C

*Investigation `INV-A1739C-9e34fc` · run `standard` · status **budget_exhausted** · agent `qwen2.5:1.5b-instruct` (1.5B, Q4_K_M) · prompt v1.5*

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
| INV-A1739C-9e34fc-C01 | inspect_traffic | ok | 25.512 | E1.1, E1.2, E1.3 |  |
| INV-A1739C-9e34fc-C02 | run_detector | ok | 29.131 | E2.1 |  |
| INV-A1739C-9e34fc-C03 | explain_prediction | ok | 14.529 | E3.1 |  |
| INV-A1739C-9e34fc-C04 | retrieve_knowledge | ok | 0.255 | E4.1, E4.2 |  |
| INV-A1739C-9e34fc-C05 | retrieve_knowledge | ok | 0.0 | E5.1, E5.2 | INV-A1739C-9e34fc-C04 |
| INV-A1739C-9e34fc-C06 | retrieve_knowledge | ok | 0.0 | E6.1, E6.2 | INV-A1739C-9e34fc-C04 |
| INV-A1739C-9e34fc-C07 | retrieve_knowledge | ok | 0.0 | E7.1, E7.2 | INV-A1739C-9e34fc-C04 |
| INV-A1739C-9e34fc-C08 | retrieve_knowledge | ok | 0.0 | E8.1, E8.2 | INV-A1739C-9e34fc-C04 |
| INV-A1739C-9e34fc-C09 | retrieve_knowledge | ok | 0.0 | E9.1, E9.2 | INV-A1739C-9e34fc-C04 |
| INV-A1739C-9e34fc-C10 | retrieve_knowledge | ok | 0.0 | E10.1, E10.2 | INV-A1739C-9e34fc-C04 |

LLM calls: 11 · tokens in/out: 40031/1472 · wall: 21.658 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 0/0
- Unsupported findings (automated): 0/0
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*