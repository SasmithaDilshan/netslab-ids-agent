# Incident Report — CASE-933CC8

*Investigation `INV-933CC8-9e8ab5` · run `standard` · status **budget_exhausted** · agent `qwen2.5:1.5b-instruct` (1.5B, Q4_K_M) · prompt v1.5*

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
| INV-933CC8-9e8ab5-C01 | inspect_traffic | ok | 7.093 | E1.1, E1.2, E1.3 |  |
| INV-933CC8-9e8ab5-C02 | run_detector | ok | 28.727 | E2.1 |  |
| INV-933CC8-9e8ab5-C03 | explain_prediction | ok | 16.619 | E3.1 |  |
| INV-933CC8-9e8ab5-C04 | retrieve_knowledge | invalid_input | 0.08 |  |  |
| INV-933CC8-9e8ab5-C05 | retrieve_knowledge | invalid_input | 0.113 |  |  |
| INV-933CC8-9e8ab5-C06 | explain_prediction | ok | 0.0 | E6.1 | INV-933CC8-9e8ab5-C03 |
| INV-933CC8-9e8ab5-C07 | retrieve_knowledge | invalid_input | 0.051 |  |  |
| INV-933CC8-9e8ab5-C08 | retrieve_knowledge | invalid_input | 0.046 |  |  |
| INV-933CC8-9e8ab5-C09 | retrieve_knowledge | invalid_input | 0.047 |  |  |
| INV-933CC8-9e8ab5-C10 | retrieve_knowledge | invalid_input | 0.046 |  |  |

LLM calls: 13 · tokens in/out: 42269/1095 · wall: 14.684 s

## Validation
- Required tools complete: **False** ['retrieve_knowledge']
- Evidence references resolved: 0/0
- Unsupported findings (automated): 0/0
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*