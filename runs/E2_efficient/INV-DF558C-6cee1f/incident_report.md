# Incident Report — CASE-DF558C

*Investigation `INV-DF558C-6cee1f` · run `standard` · status **budget_exhausted** · agent `qwen2.5:1.5b-instruct` (1.5B, Q4_K_M) · prompt v1.5*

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
| INV-DF558C-6cee1f-C01 | inspect_traffic | ok | 63.26 | E1.1, E1.2, E1.3 |  |
| INV-DF558C-6cee1f-C02 | run_detector | ok | 35.087 | E2.1 |  |
| INV-DF558C-6cee1f-C03 | explain_prediction | ok | 22.699 | E3.1 |  |
| INV-DF558C-6cee1f-C04 | retrieve_knowledge | ok | 0.19 | E4.1, E4.2 |  |
| INV-DF558C-6cee1f-C05 | explain_prediction | ok | 0.0 | E5.1 | INV-DF558C-6cee1f-C03 |
| INV-DF558C-6cee1f-C06 | explain_prediction | ok | 0.0 | E6.1 | INV-DF558C-6cee1f-C03 |
| INV-DF558C-6cee1f-C07 | explain_prediction | ok | 0.0 | E7.1 | INV-DF558C-6cee1f-C03 |
| INV-DF558C-6cee1f-C08 | explain_prediction | ok | 0.0 | E8.1 | INV-DF558C-6cee1f-C03 |
| INV-DF558C-6cee1f-C09 | explain_prediction | ok | 0.0 | E9.1 | INV-DF558C-6cee1f-C03 |
| INV-DF558C-6cee1f-C10 | explain_prediction | ok | 0.0 | E10.1 | INV-DF558C-6cee1f-C03 |

LLM calls: 11 · tokens in/out: 41957/1867 · wall: 25.681 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 0/0
- Unsupported findings (automated): 0/0
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*