# Incident Report — CASE-EDD1A7

*Investigation `INV-EDD1A7-b1283e` · run `standard` · status **budget_exhausted** · agent `qwen2.5:1.5b-instruct` (1.5B, Q4_K_M) · prompt v1.5*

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
| INV-EDD1A7-b1283e-C01 | inspect_traffic | ok | 56.833 | E1.1, E1.2, E1.3 |  |
| INV-EDD1A7-b1283e-C02 | run_detector | ok | 55.971 | E2.1 |  |
| INV-EDD1A7-b1283e-C03 | explain_prediction | ok | 31.773 | E3.1 |  |
| INV-EDD1A7-b1283e-C04 | retrieve_knowledge | invalid_input | 0.173 |  |  |
| INV-EDD1A7-b1283e-C05 | retrieve_knowledge | invalid_input | 0.048 |  |  |
| INV-EDD1A7-b1283e-C06 | explain_prediction | ok | 0.0 | E6.1 | INV-EDD1A7-b1283e-C03 |
| INV-EDD1A7-b1283e-C07 | retrieve_knowledge | invalid_input | 0.045 |  |  |
| INV-EDD1A7-b1283e-C08 | retrieve_knowledge | invalid_input | 0.146 |  |  |
| INV-EDD1A7-b1283e-C09 | retrieve_knowledge | invalid_input | 0.203 |  |  |
| INV-EDD1A7-b1283e-C10 | retrieve_knowledge | invalid_input | 0.047 |  |  |

LLM calls: 13 · tokens in/out: 42675/1103 · wall: 16.032 s

## Validation
- Required tools complete: **False** ['retrieve_knowledge']
- Evidence references resolved: 0/0
- Unsupported findings (automated): 0/0
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*