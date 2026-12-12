# Incident Report — CASE-4C109E

*Investigation `INV-4C109E-1759e7` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | low |
| Confidence in assessment | medium |
| Human review recommended | False |

## Summary
The model predicts 'ddos' with a high confidence score of 0.99997, and the explanation attributes the high score to the connection state being 'S1', which is common for DDoS attacks. Knowledge passages suggest that short-lived connections with one or two packets are typical of TCP SYN scans and Slowloris DDoS attacks, which aligns with the traffic in this case.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows a short-lived TCP connection with SYN and SYN-ACK exchanges, typical of benign HTTP requests. [`E1.1` (inspect_traffic, INV-4C109E-1759e7-C01), `E1.2` (inspect_traffic, INV-4C109E-1759e7-C01), `E1.3` (inspect_traffic, INV-4C109E-1759e7-C01)]

### Detector evidence
- The model predicts 'ddos' with a high confidence score of 0.99997 and a large margin of 0.99995. [`E2.1` (run_detector, INV-4C109E-1759e7-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The explanation attributes the high 'ddos' score to the connection state being 'S1', which is a typical state for DDoS attacks. [`E3.1` (explain_prediction, INV-4C109E-1759e7-C03)]

### Security interpretation
- Knowledge passages suggest that short-lived connections with one or two packets are typical of TCP SYN scans and Slowloris DDoS attacks. [`E4.1` (retrieve_knowledge, INV-4C109E-1759e7-C04), `E4.2` (retrieve_knowledge, INV-4C109E-1759e7-C04)] — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html) — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

## Alternative explanations
- TCP SYN scan
- Slowloris DDoS attack

## Limitations
- The traffic shows typical benign behavior, but the model predicts 'ddos' with high confidence.
- The explanation attributes the high score to the connection state being 'S1', which is common for DDoS attacks.

## Recommended response
Monitor the network for any unusual activity and consider human review of this case.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-4C109E-1759e7-C01 | inspect_traffic | ok | 60.444 | E1.1, E1.2, E1.3 |  |
| INV-4C109E-1759e7-C02 | run_detector | ok | 41.614 | E2.1 |  |
| INV-4C109E-1759e7-C03 | explain_prediction | ok | 27.844 | E3.1 |  |
| INV-4C109E-1759e7-C04 | retrieve_knowledge | ok | 0.311 | E4.1, E4.2 |  |

LLM calls: 6 · tokens in/out: 15836/1825 · wall: 81.239 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 7/7
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*