# Incident Report — CASE-EDD1A7

*Investigation `INV-EDD1A7-36c2bf` · run `standard` · status **budget_exhausted** · agent `qwen2.5:1.5b-instruct` (1.5B, Q4_K_M) · prompt v1.5*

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
| INV-EDD1A7-36c2bf-C01 | inspect_traffic | ok | 21.672 | E1.1, E1.2, E1.3 |  |
| INV-EDD1A7-36c2bf-C02 | run_detector | ok | 23.828 | E2.1 |  |
| INV-EDD1A7-36c2bf-C03 | explain_prediction | ok | 35.061 | E3.1 |  |
| INV-EDD1A7-36c2bf-C04 | retrieve_knowledge | invalid_input | 0.154 |  |  |
| INV-EDD1A7-36c2bf-C05 | retrieve_knowledge | invalid_input | 0.142 |  |  |
| INV-EDD1A7-36c2bf-C06 | explain_prediction | ok | 0.0 | E6.1 | INV-EDD1A7-36c2bf-C03 |
| INV-EDD1A7-36c2bf-C07 | retrieve_knowledge | invalid_input | 0.618 |  |  |
| INV-EDD1A7-36c2bf-C08 | retrieve_knowledge | invalid_input | 0.047 |  |  |
| INV-EDD1A7-36c2bf-C09 | retrieve_knowledge | invalid_input | 0.293 |  |  |
| INV-EDD1A7-36c2bf-C10 | retrieve_knowledge | invalid_input | 0.049 |  |  |

LLM calls: 13 · tokens in/out: 42675/1103 · wall: 14.971 s

## Validation
- Required tools complete: **False** ['retrieve_knowledge']
- Evidence references resolved: 0/0
- Unsupported findings (automated): 0/0
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*