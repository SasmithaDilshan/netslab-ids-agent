# Incident Report — CASE-E590B8

*Investigation `INV-E590B8-e2ea7c` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | low |
| Confidence in assessment | medium |
| Human review recommended | True |

## Summary
The traffic shows signs of a brute-force attack, but the model's confidence is moderate, and alternative explanations like port scanning are possible.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows a connection attempt with low byte counts and a short duration. [`E1.1` (inspect_traffic, INV-E590B8-e2ea7c-C01), `E1.2` (inspect_traffic, INV-E590B8-e2ea7c-C01)]

### Detector evidence
- The model predicts 'bruteforce' with a moderate confidence score. [`E2.1` (run_detector, INV-E590B8-e2ea7c-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The explanation supports the 'bruteforce' class with several features, but opposing contributions are also significant. [`E3.1` (explain_prediction, INV-E590B8-e2ea7c-C03)]

### Security interpretation
- The traffic could also be explained by port scanning techniques. [`E4.2` (retrieve_knowledge, INV-E590B8-e2ea7c-C04)] — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html)

## Alternative explanations
- Port scanning with short-lived UDP connections
- Slowloris DDoS attack with long-lived HTTP connections

## Limitations
- Model confidence is moderate
- Alternative explanations are possible

## Recommended response
Monitor the traffic and consider human review if the pattern persists

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-E590B8-e2ea7c-C01 | inspect_traffic | ok | 83.548 | E1.1, E1.2, E1.3 |  |
| INV-E590B8-e2ea7c-C02 | run_detector | ok | 81.938 | E2.1 |  |
| INV-E590B8-e2ea7c-C03 | explain_prediction | ok | 19.377 | E3.1 |  |
| INV-E590B8-e2ea7c-C04 | retrieve_knowledge | ok | 1.167 | E4.1, E4.2, E4.3 |  |

LLM calls: 5 · tokens in/out: 16536/730 · wall: 44.58 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*