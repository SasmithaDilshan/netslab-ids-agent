# Incident Report — CASE-DF558C

*Investigation `INV-DF558C-fa1531` · run `diagnostic:retrieve_knowledge` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | none |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows typical benign behavior, but the detector predicts a 'bruteforce' attack with weak evidence.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows typical benign behavior with no fields outside the normal range. [`E1.1` (inspect_traffic, INV-DF558C-fa1531-C01), `E1.2` (inspect_traffic, INV-DF558C-fa1531-C01), `E1.3` (inspect_traffic, INV-DF558C-fa1531-C01)]

### Detector evidence
- The detector predicts 'bruteforce' with a moderate score and weak margin. [`E2.1` (run_detector, INV-DF558C-fa1531-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The model supports 'bruteforce' with weak contributions. [`E3.1` (explain_prediction, INV-DF558C-fa1531-C03)]

## Alternative explanations
- benign activity
- scanning or probing

## Limitations
- knowledge retrieval tool unavailable
- single-flow view
- conflict between detector and traffic observations

## Recommended response
Review the traffic manually and consider additional context.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-DF558C-fa1531-C01 | inspect_traffic | ok | 48.403 | E1.1, E1.2, E1.3 |  |
| INV-DF558C-fa1531-C02 | run_detector | ok | 93.726 | E2.1 |  |
| INV-DF558C-fa1531-C03 | explain_prediction | ok | 19.001 | E3.1 |  |
| INV-DF558C-fa1531-C04 | retrieve_knowledge | unavailable | 0.0 |  |  |

LLM calls: 5 · tokens in/out: 16207/660 · wall: 37.908 s

## Validation
- Required tools complete: **False** ['retrieve_knowledge']
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/3
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*