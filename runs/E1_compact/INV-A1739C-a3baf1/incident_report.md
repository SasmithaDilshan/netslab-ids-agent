# Incident Report — CASE-A1739C

*Investigation `INV-A1739C-a3baf1` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | probe |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows a single UDP connection attempt to port 10729, consistent with probing behavior. The detector and explanation support this as a probe attack.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Single UDP connection attempt to port 10729 [`E1.1` (inspect_traffic, INV-A1739C-a3baf1-C01)]
- Benign reference shows significantly lower source IP byte count [`E1.2` (inspect_traffic, INV-A1739C-a3baf1-C01)]
- Peer flows show no variation in source IPs [`E1.3` (inspect_traffic, INV-A1739C-a3baf1-C01)]

### Detector evidence
- Detector predicts 'probe' with high confidence [`E2.1` (run_detector, INV-A1739C-a3baf1-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Explanation supports 'probe' class with significant contributions [`E3.1` (explain_prediction, INV-A1739C-a3baf1-C03)]

### Security interpretation
- Knowledge confirms UDP scans and OS fingerprinting leave short-lived flows [`E4.1` (retrieve_knowledge, INV-A1739C-a3baf1-C04), `E4.2` (retrieve_knowledge, INV-A1739C-a3baf1-C04)] — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html) — passage `NMAP-OS-1`: [Nmap Reference Guide: OS Detection](https://nmap.org/book/man-os-detection.html)

## Alternative explanations

## Limitations

## Recommended response
Implement rate limiting and monitoring for the affected port to prevent further probing activities.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-A1739C-a3baf1-C01 | inspect_traffic | ok | 25.497 | E1.1, E1.2, E1.3 |  |
| INV-A1739C-a3baf1-C02 | run_detector | ok | 34.347 | E2.1 |  |
| INV-A1739C-a3baf1-C03 | explain_prediction | ok | 25.634 | E3.1 |  |
| INV-A1739C-a3baf1-C04 | retrieve_knowledge | ok | 0.382 | E4.1, E4.2 |  |

LLM calls: 5 · tokens in/out: 11609/936 · wall: 44.245 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 7/7
- Unsupported findings (automated): 0/6
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*