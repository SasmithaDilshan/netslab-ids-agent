# Incident Report — CASE-20F2F7

*Investigation `INV-20F2F7-656e81` · run `standard` · status **budget_exhausted** · agent `qwen2.5:1.5b-instruct` (1.5B, Q4_K_M) · prompt v1.5*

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
| INV-20F2F7-656e81-C01 | inspect_traffic | ok | 7.841 | E1.1, E1.2, E1.3 |  |
| INV-20F2F7-656e81-C02 | run_detector | ok | 9.273 | E2.1 |  |
| INV-20F2F7-656e81-C03 | explain_prediction | ok | 17.58 | E3.1 |  |
| INV-20F2F7-656e81-C04 | retrieve_knowledge | ok | 0.257 | E4.1, E4.2 |  |
| INV-20F2F7-656e81-C05 | explain_prediction | ok | 0.0 | E5.1 | INV-20F2F7-656e81-C03 |
| INV-20F2F7-656e81-C06 | retrieve_knowledge | ok | 0.0 | E6.1, E6.2 | INV-20F2F7-656e81-C04 |
| INV-20F2F7-656e81-C07 | explain_prediction | ok | 0.0 | E7.1 | INV-20F2F7-656e81-C03 |
| INV-20F2F7-656e81-C08 | retrieve_knowledge | ok | 0.0 | E8.1, E8.2 | INV-20F2F7-656e81-C04 |
| INV-20F2F7-656e81-C09 | explain_prediction | ok | 0.0 | E9.1 | INV-20F2F7-656e81-C03 |
| INV-20F2F7-656e81-C10 | retrieve_knowledge | ok | 0.0 | E10.1, E10.2 | INV-20F2F7-656e81-C04 |

LLM calls: 11 · tokens in/out: 42100/1906 · wall: 26.791 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 0/0
- Unsupported findings (automated): 0/0
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*