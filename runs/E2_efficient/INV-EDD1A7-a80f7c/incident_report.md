# Incident Report — CASE-EDD1A7

*Investigation `INV-EDD1A7-a80f7c` · run `standard` · status **budget_exhausted** · agent `qwen2.5:1.5b-instruct` (1.5B, Q4_K_M) · prompt v1.5*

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
| INV-EDD1A7-a80f7c-C01 | inspect_traffic | ok | 19.036 | E1.1, E1.2, E1.3 |  |
| INV-EDD1A7-a80f7c-C02 | run_detector | ok | 35.484 | E2.1 |  |
| INV-EDD1A7-a80f7c-C03 | explain_prediction | ok | 18.071 | E3.1 |  |
| INV-EDD1A7-a80f7c-C04 | retrieve_knowledge | ok | 0.617 | E4.1, E4.2 |  |
| INV-EDD1A7-a80f7c-C05 | retrieve_knowledge | ok | 0.339 | E5.1, E5.2 |  |
| INV-EDD1A7-a80f7c-C06 | explain_prediction | ok | 0.0 | E6.1 | INV-EDD1A7-a80f7c-C03 |
| INV-EDD1A7-a80f7c-C07 | retrieve_knowledge | ok | 0.0 | E7.1, E7.2 | INV-EDD1A7-a80f7c-C05 |
| INV-EDD1A7-a80f7c-C08 | explain_prediction | ok | 0.0 | E8.1 | INV-EDD1A7-a80f7c-C03 |
| INV-EDD1A7-a80f7c-C09 | retrieve_knowledge | ok | 0.0 | E9.1, E9.2 | INV-EDD1A7-a80f7c-C05 |
| INV-EDD1A7-a80f7c-C10 | explain_prediction | ok | 0.0 | E10.1 | INV-EDD1A7-a80f7c-C03 |

LLM calls: 11 · tokens in/out: 42075/2138 · wall: 30.207 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 0/0
- Unsupported findings (automated): 0/0
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*