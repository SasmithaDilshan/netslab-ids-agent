# Incident Report — CASE-4C109E

*Investigation `INV-4C109E-a2c866` · run `standard` · status **budget_exhausted** · agent `qwen2.5:1.5b-instruct` (1.5B, Q4_K_M) · prompt v1.5*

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
| INV-4C109E-a2c866-C01 | inspect_traffic | ok | 98.311 | E1.1, E1.2, E1.3 |  |
| INV-4C109E-a2c866-C02 | run_detector | ok | 17.171 | E2.1 |  |
| INV-4C109E-a2c866-C03 | explain_prediction | ok | 15.681 | E3.1 |  |
| INV-4C109E-a2c866-C04 | retrieve_knowledge | ok | 0.181 | E4.1, E4.2 |  |
| INV-4C109E-a2c866-C05 | explain_prediction | ok | 19.138 | E5.1 |  |
| INV-4C109E-a2c866-C06 | retrieve_knowledge | ok | 0.131 | E6.1, E6.2 |  |
| INV-4C109E-a2c866-C07 | explain_prediction | ok | 15.607 | E7.1 |  |
| INV-4C109E-a2c866-C08 | retrieve_knowledge | ok | 0.207 | E8.1, E8.2 |  |
| INV-4C109E-a2c866-C09 | explain_prediction | ok | 18.507 | E9.1 |  |
| INV-4C109E-a2c866-C10 | retrieve_knowledge | ok | 0.58 | E10.1, E10.2 |  |

LLM calls: 12 · tokens in/out: 43294/842 · wall: 13.711 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 0/0
- Unsupported findings (automated): 0/0
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*