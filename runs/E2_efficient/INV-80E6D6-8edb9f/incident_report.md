# Incident Report — CASE-80E6D6

*Investigation `INV-80E6D6-8edb9f` · run `standard` · status **budget_exhausted** · agent `qwen2.5:1.5b-instruct` (1.5B, Q4_K_M) · prompt v1.5*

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
| INV-80E6D6-8edb9f-C01 | inspect_traffic | ok | 24.639 | E1.1, E1.2, E1.3 |  |
| INV-80E6D6-8edb9f-C02 | run_detector | ok | 31.515 | E2.1 |  |
| INV-80E6D6-8edb9f-C03 | explain_prediction | ok | 25.827 | E3.1 |  |
| INV-80E6D6-8edb9f-C04 | retrieve_knowledge | ok | 1.032 | E4.1 |  |
| INV-80E6D6-8edb9f-C05 | explain_prediction | ok | 0.0 | E5.1 | INV-80E6D6-8edb9f-C03 |
| INV-80E6D6-8edb9f-C06 | retrieve_knowledge | ok | 0.0 | E6.1 | INV-80E6D6-8edb9f-C04 |
| INV-80E6D6-8edb9f-C07 | explain_prediction | ok | 0.0 | E7.1 | INV-80E6D6-8edb9f-C03 |
| INV-80E6D6-8edb9f-C08 | retrieve_knowledge | ok | 0.0 | E8.1 | INV-80E6D6-8edb9f-C04 |
| INV-80E6D6-8edb9f-C09 | explain_prediction | ok | 0.0 | E9.1 | INV-80E6D6-8edb9f-C03 |
| INV-80E6D6-8edb9f-C10 | retrieve_knowledge | ok | 0.0 | E10.1 | INV-80E6D6-8edb9f-C04 |

LLM calls: 12 · tokens in/out: 42778/870 · wall: 14.291 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 0/0
- Unsupported findings (automated): 0/0
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*