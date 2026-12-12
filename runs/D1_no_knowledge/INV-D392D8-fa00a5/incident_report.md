# Incident Report — CASE-D392D8

*Investigation `INV-D392D8-fa00a5` · run `diagnostic:retrieve_knowledge` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | high |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows rare connection states and packet patterns, consistent with a distributed denial of service attack.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Connection state RSTRH is rare in benign traffic. [`E1.1` (inspect_traffic, INV-D392D8-fa00a5-C01), `E1.2` (inspect_traffic, INV-D392D8-fa00a5-C01)]

### Detector evidence
- The model predicts 'ddos' with high confidence. [`E2.1` (run_detector, INV-D392D8-fa00a5-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The explanation supports the 'ddos' prediction. [`E3.1` (explain_prediction, INV-D392D8-fa00a5-C03)]

## Alternative explanations

## Limitations
- knowledge retrieval tool unavailable

## Recommended response
Implement rate limiting and IP blocking to mitigate potential DDoS attacks.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-D392D8-fa00a5-C01 | inspect_traffic | ok | 108.846 | E1.1, E1.2, E1.3 |  |
| INV-D392D8-fa00a5-C02 | run_detector | ok | 50.091 | E2.1 |  |
| INV-D392D8-fa00a5-C03 | explain_prediction | ok | 25.553 | E3.1 |  |
| INV-D392D8-fa00a5-C04 | retrieve_knowledge | unavailable | 0.0 |  |  |

LLM calls: 5 · tokens in/out: 16449/713 · wall: 40.242 s

## Validation
- Required tools complete: **False** ['retrieve_knowledge']
- Evidence references resolved: 4/4
- Unsupported findings (automated): 0/3
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*