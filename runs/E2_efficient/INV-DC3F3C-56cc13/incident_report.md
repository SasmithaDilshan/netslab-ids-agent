# Incident Report — CASE-DC3F3C

*Investigation `INV-DC3F3C-56cc13` · run `standard` · status **budget_exhausted** · agent `qwen2.5:1.5b-instruct` (1.5B, Q4_K_M) · prompt v1.5*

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
| INV-DC3F3C-56cc13-C01 | inspect_traffic | ok | 37.304 | E1.1, E1.2, E1.3 |  |
| INV-DC3F3C-56cc13-C02 | run_detector | ok | 19.106 | E2.1 |  |
| INV-DC3F3C-56cc13-C03 | explain_prediction | ok | 15.995 | E3.1 |  |
| INV-DC3F3C-56cc13-C04 | retrieve_knowledge | ok | 0.318 | E4.1, E4.2 |  |
| INV-DC3F3C-56cc13-C05 | explain_prediction | ok | 40.141 | E5.1 |  |
| INV-DC3F3C-56cc13-C06 | retrieve_knowledge | ok | 0.485 | E6.1, E6.2 |  |
| INV-DC3F3C-56cc13-C07 | explain_prediction | ok | 28.053 | E7.1 |  |
| INV-DC3F3C-56cc13-C08 | retrieve_knowledge | ok | 0.13 | E8.1, E8.2 |  |
| INV-DC3F3C-56cc13-C09 | explain_prediction | ok | 20.71 | E9.1 |  |
| INV-DC3F3C-56cc13-C10 | retrieve_knowledge | ok | 0.14 | E10.1, E10.2 |  |

LLM calls: 11 · tokens in/out: 41006/1770 · wall: 24.683 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 0/0
- Unsupported findings (automated): 0/0
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': True, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*