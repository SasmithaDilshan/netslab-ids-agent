# Incident Report — CASE-369BF7

*Investigation `INV-369BF7-fda692` · run `standard` · status **budget_exhausted** · agent `qwen2.5:1.5b-instruct` (1.5B, Q4_K_M) · prompt v1.5*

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
| INV-369BF7-fda692-C01 | inspect_traffic | ok | 31.749 | E1.1, E1.2, E1.3 |  |
| INV-369BF7-fda692-C02 | run_detector | ok | 25.872 | E2.1 |  |
| INV-369BF7-fda692-C03 | explain_prediction | ok | 18.712 | E3.1 |  |
| INV-369BF7-fda692-C04 | retrieve_knowledge | ok | 0.19 | E4.1, E4.2 |  |
| INV-369BF7-fda692-C05 | explain_prediction | ok | 0.0 | E5.1 | INV-369BF7-fda692-C03 |
| INV-369BF7-fda692-C06 | retrieve_knowledge | ok | 0.0 | E6.1, E6.2 | INV-369BF7-fda692-C04 |
| INV-369BF7-fda692-C07 | explain_prediction | ok | 0.0 | E7.1 | INV-369BF7-fda692-C03 |
| INV-369BF7-fda692-C08 | run_detector | ok | 0.0 | E8.1 | INV-369BF7-fda692-C02 |
| INV-369BF7-fda692-C09 | explain_prediction | ok | 0.0 | E9.1 | INV-369BF7-fda692-C03 |
| INV-369BF7-fda692-C10 | run_detector | ok | 0.0 | E10.1 | INV-369BF7-fda692-C02 |

LLM calls: 11 · tokens in/out: 38976/1359 · wall: 19.49 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 0/0
- Unsupported findings (automated): 0/0
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': True, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*