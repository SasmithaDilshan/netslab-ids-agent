# Incident Report — CASE-2D3C9F

*Investigation `INV-2D3C9F-04405b` · run `standard` · status **budget_exhausted** · agent `qwen2.5:1.5b-instruct` (1.5B, Q4_K_M) · prompt v1.5*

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
| INV-2D3C9F-04405b-C01 | inspect_traffic | ok | 14.603 | E1.1, E1.2, E1.3 |  |
| INV-2D3C9F-04405b-C02 | run_detector | ok | 19.649 | E2.1 |  |
| INV-2D3C9F-04405b-C03 | explain_prediction | ok | 37.029 | E3.1 |  |
| INV-2D3C9F-04405b-C04 | retrieve_knowledge | ok | 1.33 | E4.1, E4.2 |  |
| INV-2D3C9F-04405b-C05 | explain_prediction | ok | 0.0 | E5.1 | INV-2D3C9F-04405b-C03 |
| INV-2D3C9F-04405b-C06 | retrieve_knowledge | ok | 0.0 | E6.1, E6.2 | INV-2D3C9F-04405b-C04 |
| INV-2D3C9F-04405b-C07 | explain_prediction | ok | 0.0 | E7.1 | INV-2D3C9F-04405b-C03 |
| INV-2D3C9F-04405b-C08 | retrieve_knowledge | ok | 0.0 | E8.1, E8.2 | INV-2D3C9F-04405b-C04 |
| INV-2D3C9F-04405b-C09 | explain_prediction | ok | 0.0 | E9.1 | INV-2D3C9F-04405b-C03 |
| INV-2D3C9F-04405b-C10 | retrieve_knowledge | ok | 0.0 | E10.1, E10.2 | INV-2D3C9F-04405b-C04 |

LLM calls: 11 · tokens in/out: 43287/2105 · wall: 29.095 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 0/0
- Unsupported findings (automated): 0/0
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*