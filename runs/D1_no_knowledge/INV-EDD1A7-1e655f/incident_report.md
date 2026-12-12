# Incident Report — CASE-EDD1A7

*Investigation `INV-EDD1A7-1e655f` · run `diagnostic:retrieve_knowledge` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **benign** |
| Suspected class | benign |
| Severity | low |
| Confidence in assessment | medium |
| Human review recommended | False |

## Summary
The traffic shows typical benign HTTP GET requests, but the low number of distinct source IPs and unusual connection depth suggest potential DDoS behavior. The detector is highly confident that this is benign.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The HTTP GET request depth is 6, which is rare in benign flows. [`E1.2` (inspect_traffic, INV-EDD1A7-1e655f-C01)]
- The connection state is SF, which is normal for benign flows. [`E1.1` (inspect_traffic, INV-EDD1A7-1e655f-C01)]

### Detector evidence
- The detector is highly confident that this is benign activity. [`E2.1` (run_detector, INV-EDD1A7-1e655f-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The HTTP status error is 0, which is common in benign flows. [`E3.1` (explain_prediction, INV-EDD1A7-1e655f-C03)]

## Alternative explanations
- Potential DDoS attack with low number of distinct source IPs.
- Benign HTTP traffic with unusual GET request depth.

## Limitations
- Knowledge retrieval tool unavailable.
- Single-flow view without timestamps.

## Recommended response
Monitor the source IP and traffic patterns for any unusual activity.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-EDD1A7-1e655f-C01 | inspect_traffic | ok | 25.082 | E1.1, E1.2, E1.3 |  |
| INV-EDD1A7-1e655f-C02 | run_detector | ok | 89.632 | E2.1 |  |
| INV-EDD1A7-1e655f-C03 | explain_prediction | ok | 47.426 | E3.1 |  |
| INV-EDD1A7-1e655f-C04 | retrieve_knowledge | unavailable | 0.0 |  |  |

LLM calls: 6 · tokens in/out: 21491/1230 · wall: 65.152 s

## Validation
- Required tools complete: **False** ['retrieve_knowledge']
- Evidence references resolved: 4/4
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*