# Incident Report — CASE-B8ED6D

*Investigation `INV-B8ED6D-828ed1` · run `standard` · status **budget_exhausted** · agent `qwen2.5:1.5b-instruct` (1.5B, Q4_K_M) · prompt v1.5*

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
| INV-B8ED6D-828ed1-C01 | inspect_traffic | ok | 74.394 | E1.1, E1.2, E1.3 |  |
| INV-B8ED6D-828ed1-C02 | run_detector | ok | 43.482 | E2.1 |  |
| INV-B8ED6D-828ed1-C03 | explain_prediction | ok | 33.248 | E3.1 |  |
| INV-B8ED6D-828ed1-C04 | retrieve_knowledge | ok | 0.179 | E4.1, E4.2 |  |
| INV-B8ED6D-828ed1-C05 | explain_prediction | ok | 15.354 | E5.1 |  |
| INV-B8ED6D-828ed1-C06 | retrieve_knowledge | ok | 0.328 | E6.1, E6.2 |  |
| INV-B8ED6D-828ed1-C07 | explain_prediction | ok | 18.276 | E7.1 |  |
| INV-B8ED6D-828ed1-C08 | retrieve_knowledge | ok | 0.212 | E8.1, E8.2 |  |
| INV-B8ED6D-828ed1-C09 | explain_prediction | ok | 22.802 | E9.1 |  |
| INV-B8ED6D-828ed1-C10 | retrieve_knowledge | ok | 0.321 | E10.1, E10.2 |  |

LLM calls: 11 · tokens in/out: 39030/1192 · wall: 17.949 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 0/0
- Unsupported findings (automated): 0/0
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*