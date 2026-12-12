# Incident Report — CASE-A1739C

*Investigation `INV-A1739C-174eb4` · run `standard` · status **budget_exhausted** · agent `qwen2.5:1.5b-instruct` (1.5B, Q4_K_M) · prompt v1.5*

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
| INV-A1739C-174eb4-C01 | inspect_traffic | ok | 21.312 | E1.1, E1.2, E1.3 |  |
| INV-A1739C-174eb4-C02 | run_detector | ok | 21.895 | E2.1 |  |
| INV-A1739C-174eb4-C03 | explain_prediction | ok | 15.145 | E3.1 |  |
| INV-A1739C-174eb4-C04 | retrieve_knowledge | ok | 0.205 | E4.1, E4.2 |  |
| INV-A1739C-174eb4-C05 | retrieve_knowledge | ok | 0.0 | E5.1, E5.2 | INV-A1739C-174eb4-C04 |
| INV-A1739C-174eb4-C06 | retrieve_knowledge | ok | 0.0 | E6.1, E6.2 | INV-A1739C-174eb4-C04 |
| INV-A1739C-174eb4-C07 | retrieve_knowledge | ok | 0.0 | E7.1, E7.2 | INV-A1739C-174eb4-C04 |
| INV-A1739C-174eb4-C08 | retrieve_knowledge | ok | 0.0 | E8.1, E8.2 | INV-A1739C-174eb4-C04 |
| INV-A1739C-174eb4-C09 | retrieve_knowledge | ok | 0.0 | E9.1, E9.2 | INV-A1739C-174eb4-C04 |
| INV-A1739C-174eb4-C10 | retrieve_knowledge | ok | 0.0 | E10.1, E10.2 | INV-A1739C-174eb4-C04 |

LLM calls: 11 · tokens in/out: 40031/1472 · wall: 21.139 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 0/0
- Unsupported findings (automated): 0/0
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*