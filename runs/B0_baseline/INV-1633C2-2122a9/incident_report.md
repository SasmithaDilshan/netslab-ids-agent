# Incident Report — CASE-1633C2

*Investigation `INV-1633C2-2122a9` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | low |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows characteristics of a network scan, but the model's prediction and explanation are uncertain due to low confidence.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- ICMP traffic with unusual `dst_port` and short `duration` [`E1.1` (inspect_traffic, INV-1633C2-2122a9-C01), `E1.2` (inspect_traffic, INV-1633C2-2122a9-C01)] — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html) — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/) — passage `T1498.001-3`: [MITRE ATT&CK T1498.001 Network Denial of Service: Direct Network Flood](https://attack.mitre.org/techniques/T1498/001/)

### Detector evidence
- Model predicts 'probe' with low confidence [`E2.1` (run_detector, INV-1633C2-2122a9-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Explanation supports 'probe' due to `dst_port` and `duration` [`E3.1` (explain_prediction, INV-1633C2-2122a9-C03)]

### Security interpretation
- Traffic aligns with network scan characteristics [`E4.1` (retrieve_knowledge, INV-1633C2-2122a9-C04), `E4.2` (retrieve_knowledge, INV-1633C2-2122a9-C04), `E4.3` (retrieve_knowledge, INV-1633C2-2122a9-C04)] — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html) — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/) — passage `T1498.001-3`: [MITRE ATT&CK T1498.001 Network Denial of Service: Direct Network Flood](https://attack.mitre.org/techniques/T1498/001/)

## Alternative explanations
- benign network scan
- low-and-slow DoS attack
- direct network flood

## Limitations
- low confidence in model prediction
- insufficient evidence for a definitive decision

## Recommended response
Monitor the network for further suspicious activity and consider human review.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-1633C2-2122a9-C01 | inspect_traffic | ok | 31.93 | E1.1, E1.2, E1.3 |  |
| INV-1633C2-2122a9-C02 | run_detector | ok | 92.588 | E2.1 |  |
| INV-1633C2-2122a9-C03 | explain_prediction | ok | 26.929 | E3.1 |  |
| INV-1633C2-2122a9-C04 | retrieve_knowledge | ok | 0.741 | E4.1, E4.2, E4.3 |  |

LLM calls: 5 · tokens in/out: 16460/900 · wall: 51.115 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 7/7
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*