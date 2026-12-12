# Incident Report — CASE-369BF7

*Investigation `INV-369BF7-1c369a` · run `diagnostic:retrieve_knowledge` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | none |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows typical benign behavior, but the model's confidence is low, indicating insufficient evidence.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows typical benign behavior with no fields outside the normal range. [`E1.1` (inspect_traffic, INV-369BF7-1c369a-C01), `E1.2` (inspect_traffic, INV-369BF7-1c369a-C01), `E1.3` (inspect_traffic, INV-369BF7-1c369a-C01)]

### Detector evidence
- The model predicts 'benign' with a low confidence score. [`E2.1` (run_detector, INV-369BF7-1c369a-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The model's top contributions support the benign class. [`E3.1` (explain_prediction, INV-369BF7-1c369a-C03)]

## Alternative explanations
- The traffic could be a benign network scan or probe.

## Limitations
- Knowledge retrieval tool unavailable
- Low confidence in the model's prediction

## Recommended response
Review the traffic by a human analyst.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-369BF7-1c369a-C01 | inspect_traffic | ok | 26.36 | E1.1, E1.2, E1.3 |  |
| INV-369BF7-1c369a-C02 | run_detector | ok | 65.403 | E2.1 |  |
| INV-369BF7-1c369a-C03 | explain_prediction | ok | 30.192 | E3.1 |  |
| INV-369BF7-1c369a-C04 | retrieve_knowledge | unavailable | 0.0 |  |  |

LLM calls: 5 · tokens in/out: 16121/626 · wall: 36.062 s

## Validation
- Required tools complete: **False** ['retrieve_knowledge']
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/3
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*