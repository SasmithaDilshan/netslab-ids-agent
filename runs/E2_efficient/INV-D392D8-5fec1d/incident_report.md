# Incident Report — CASE-D392D8

*Investigation `INV-D392D8-5fec1d` · run `standard` · status **budget_exhausted** · agent `qwen2.5:1.5b-instruct` (1.5B, Q4_K_M) · prompt v1.5*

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
| INV-D392D8-5fec1d-C01 | inspect_traffic | ok | 37.224 | E1.1, E1.2, E1.3 |  |
| INV-D392D8-5fec1d-C02 | run_detector | ok | 18.536 | E2.1 |  |
| INV-D392D8-5fec1d-C03 | explain_prediction | ok | 15.533 | E3.1 |  |
| INV-D392D8-5fec1d-C04 | retrieve_knowledge | ok | 0.458 | E4.1, E4.2 |  |
| INV-D392D8-5fec1d-C05 | explain_prediction | ok | 19.183 | E5.1 |  |
| INV-D392D8-5fec1d-C06 | retrieve_knowledge | ok | 0.118 | E6.1, E6.2 |  |
| INV-D392D8-5fec1d-C07 | explain_prediction | ok | 20.502 | E7.1 |  |
| INV-D392D8-5fec1d-C08 | retrieve_knowledge | ok | 0.125 | E8.1, E8.2 |  |
| INV-D392D8-5fec1d-C09 | explain_prediction | ok | 27.84 | E9.1 |  |
| INV-D392D8-5fec1d-C10 | retrieve_knowledge | ok | 0.225 | E10.1, E10.2 |  |

LLM calls: 11 · tokens in/out: 41701/2124 · wall: 30.143 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 0/0
- Unsupported findings (automated): 0/0
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*