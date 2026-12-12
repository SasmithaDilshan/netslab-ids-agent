# Incident Report — CASE-4C109E

*Investigation `INV-4C109E-e9feb8` · run `standard` · status **budget_exhausted** · agent `qwen2.5:1.5b-instruct` (1.5B, Q4_K_M) · prompt v1.5*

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
| INV-4C109E-e9feb8-C01 | inspect_traffic | ok | 106.276 | E1.1, E1.2, E1.3 |  |
| INV-4C109E-e9feb8-C02 | run_detector | ok | 34.983 | E2.1 |  |
| INV-4C109E-e9feb8-C03 | explain_prediction | ok | 21.916 | E3.1 |  |
| INV-4C109E-e9feb8-C04 | retrieve_knowledge | ok | 0.178 | E4.1, E4.2 |  |
| INV-4C109E-e9feb8-C05 | explain_prediction | ok | 0.0 | E5.1 | INV-4C109E-e9feb8-C03 |
| INV-4C109E-e9feb8-C06 | explain_prediction | ok | 0.0 | E6.1 | INV-4C109E-e9feb8-C03 |
| INV-4C109E-e9feb8-C07 | explain_prediction | ok | 0.0 | E7.1 | INV-4C109E-e9feb8-C03 |
| INV-4C109E-e9feb8-C08 | explain_prediction | ok | 0.0 | E8.1 | INV-4C109E-e9feb8-C03 |
| INV-4C109E-e9feb8-C09 | explain_prediction | ok | 0.0 | E9.1 | INV-4C109E-e9feb8-C03 |
| INV-4C109E-e9feb8-C10 | explain_prediction | ok | 0.0 | E10.1 | INV-4C109E-e9feb8-C03 |

LLM calls: 11 · tokens in/out: 40460/1989 · wall: 28.709 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 0/0
- Unsupported findings (automated): 0/0
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*