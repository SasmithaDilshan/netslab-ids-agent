# Incident Report — CASE-69C755

*Investigation `INV-69C755-8510fb` · run `standard` · status **budget_exhausted** · agent `qwen2.5:1.5b-instruct` (1.5B, Q4_K_M) · prompt v1.5*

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
| INV-69C755-8510fb-C01 | inspect_traffic | ok | 103.677 | E1.1, E1.2, E1.3 |  |
| INV-69C755-8510fb-C02 | run_detector | ok | 49.387 | E2.1 |  |
| INV-69C755-8510fb-C03 | explain_prediction | ok | 20.834 | E3.1 |  |
| INV-69C755-8510fb-C04 | retrieve_knowledge | ok | 0.168 | E4.1, E4.2 |  |
| INV-69C755-8510fb-C05 | explain_prediction | ok | 29.797 | E5.1 |  |
| INV-69C755-8510fb-C06 | retrieve_knowledge | ok | 0.18 | E6.1, E6.2 |  |
| INV-69C755-8510fb-C07 | explain_prediction | ok | 22.843 | E7.1 |  |
| INV-69C755-8510fb-C08 | retrieve_knowledge | ok | 0.126 | E8.1, E8.2 |  |
| INV-69C755-8510fb-C09 | explain_prediction | ok | 16.067 | E9.1 |  |
| INV-69C755-8510fb-C10 | retrieve_knowledge | ok | 0.293 | E10.1, E10.2 |  |

LLM calls: 11 · tokens in/out: 39989/1160 · wall: 17.559 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 0/0
- Unsupported findings (automated): 0/0
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*