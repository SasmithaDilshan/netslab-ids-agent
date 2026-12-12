# Incident Report — CASE-45E581

*Investigation `INV-45E581-a66cc9` · run `standard` · status **budget_exhausted** · agent `qwen2.5:1.5b-instruct` (1.5B, Q4_K_M) · prompt v1.5*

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
| INV-45E581-a66cc9-C01 | inspect_traffic | ok | 23.053 | E1.1, E1.2, E1.3 |  |
| INV-45E581-a66cc9-C02 | run_detector | ok | 17.451 | E2.1 |  |
| INV-45E581-a66cc9-C03 | explain_prediction | ok | 16.197 | E3.1 |  |
| INV-45E581-a66cc9-C04 | retrieve_knowledge | ok | 0.393 | E4.1 |  |
| INV-45E581-a66cc9-C05 | explain_prediction | ok | 0.0 | E5.1 | INV-45E581-a66cc9-C03 |
| INV-45E581-a66cc9-C06 | retrieve_knowledge | ok | 0.0 | E6.1 | INV-45E581-a66cc9-C04 |
| INV-45E581-a66cc9-C07 | explain_prediction | ok | 0.0 | E7.1 | INV-45E581-a66cc9-C03 |
| INV-45E581-a66cc9-C08 | explain_prediction | ok | 0.0 | E8.1 | INV-45E581-a66cc9-C03 |
| INV-45E581-a66cc9-C09 | explain_prediction | ok | 0.0 | E9.1 | INV-45E581-a66cc9-C03 |
| INV-45E581-a66cc9-C10 | explain_prediction | ok | 0.0 | E10.1 | INV-45E581-a66cc9-C03 |

LLM calls: 11 · tokens in/out: 40370/2233 · wall: 30.155 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 0/0
- Unsupported findings (automated): 0/0
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': True, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*