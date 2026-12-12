# Incident Report — CASE-17BD59

*Investigation `INV-17BD59-7e883f` · run `standard` · status **budget_exhausted** · agent `qwen2.5:1.5b-instruct` (1.5B, Q4_K_M) · prompt v1.5*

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
| INV-17BD59-7e883f-C01 | inspect_traffic | ok | 78.351 | E1.1, E1.2, E1.3 |  |
| INV-17BD59-7e883f-C02 | run_detector | ok | 40.753 | E2.1 |  |
| INV-17BD59-7e883f-C03 | explain_prediction | ok | 32.591 | E3.1 |  |
| INV-17BD59-7e883f-C04 | retrieve_knowledge | ok | 0.8 | E4.1, E4.2 |  |
| INV-17BD59-7e883f-C05 | retrieve_knowledge | ok | 0.0 | E5.1, E5.2 | INV-17BD59-7e883f-C04 |
| INV-17BD59-7e883f-C06 | retrieve_knowledge | ok | 0.34 | E6.1, E6.2 |  |
| INV-17BD59-7e883f-C07 | retrieve_knowledge | ok | 0.0 | E7.1, E7.2 | INV-17BD59-7e883f-C06 |
| INV-17BD59-7e883f-C08 | retrieve_knowledge | ok | 0.0 | E8.1, E8.2 | INV-17BD59-7e883f-C06 |
| INV-17BD59-7e883f-C09 | retrieve_knowledge | ok | 0.0 | E9.1, E9.2 | INV-17BD59-7e883f-C06 |

LLM calls: 10 · tokens in/out: 38997/2086 · wall: 29.602 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 0/0
- Unsupported findings (automated): 0/0
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*