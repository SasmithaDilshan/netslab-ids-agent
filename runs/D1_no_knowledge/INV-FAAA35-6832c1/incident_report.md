# Incident Report — CASE-FAAA35

*Investigation `INV-FAAA35-6832c1` · run `diagnostic:retrieve_knowledge` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | none |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows typical HTTP GET requests, but the model suggests a potential brute force attack. However, the opposing contributions indicate that the traffic could also be benign.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows typical HTTP GET requests with a short duration and normal packet counts. [`E1.1` (inspect_traffic, INV-FAAA35-6832c1-C01), `E1.2` (inspect_traffic, INV-FAAA35-6832c1-C01)]

### Detector evidence
- The model predicts 'bruteforce' with a moderate score, but the margin to the second class is small. [`E2.1` (run_detector, INV-FAAA35-6832c1-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The model supports the 'bruteforce' class with several features, but the opposing contributions are also significant. [`E3.1` (explain_prediction, INV-FAAA35-6832c1-C03)]

## Alternative explanations
- Benign HTTP GET requests
- Probing or scanning activity

## Limitations
- Knowledge retrieval tool unavailable
- Weak confidence of the detector
- Conflicting evidence

## Recommended response
Monitor the traffic and consider human review

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-FAAA35-6832c1-C01 | inspect_traffic | ok | 71.922 | E1.1, E1.2, E1.3 |  |
| INV-FAAA35-6832c1-C02 | run_detector | ok | 30.931 | E2.1 |  |
| INV-FAAA35-6832c1-C03 | explain_prediction | ok | 19.769 | E3.1 |  |
| INV-FAAA35-6832c1-C04 | retrieve_knowledge | unavailable | 0.0 |  |  |

LLM calls: 5 · tokens in/out: 16549/726 · wall: 40.844 s

## Validation
- Required tools complete: **False** ['retrieve_knowledge']
- Evidence references resolved: 4/4
- Unsupported findings (automated): 0/3
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*