# Incident Report — DEV-475AB3

*Investigation `INV-475AB3-a401b6` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | low |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows characteristics of both a slowloris DDoS attack and a benign network scan, but the model predictions and explanations are weak, making it difficult to determine the true nature of the traffic.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Connection established with 2 source packets and 6 destination packets, destination port 443, no HTTP transaction depth, low number of packets, files_total_bytes 0.0 [`E1.1` (inspect_traffic, INV-475AB3-a401b6-C01), `E1.2` (inspect_traffic, INV-475AB3-a401b6-C01), `E1.3` (inspect_traffic, INV-475AB3-a401b6-C01)] — passage `ZEEK-LOG-1`: [Zeek documentation: conn.log](https://docs.zeek.org/en/master/logs/conn.html) — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/) — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html)

### Detector evidence
- Model predicts 'dos' with a score of 0.52 and a margin of 0.21, which is weak. [`E2.1` (run_detector, INV-475AB3-a401b6-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The 'dos' class is supported by features like 'dst_port', 'files_total_bytes', and 'pkts_per_sec', while the 'ddos' class is supported by 'conn_state' and 'files_total_bytes'. [`E3.1` (explain_prediction, INV-475AB3-a401b6-C03), `E4.1` (explain_prediction, INV-475AB3-a401b6-C04)]

### Security interpretation
- The traffic could be a slowloris DDoS attack or a benign network scan, as indicated by the Zeek documentation, Cloudflare, and Nmap references. [`E5.1` (retrieve_knowledge, INV-475AB3-a401b6-C05), `E5.2` (retrieve_knowledge, INV-475AB3-a401b6-C05), `E5.3` (retrieve_knowledge, INV-475AB3-a401b6-C05)] — passage `ZEEK-LOG-1`: [Zeek documentation: conn.log](https://docs.zeek.org/en/master/logs/conn.html) — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/) — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html)

## Alternative explanations
- Benign network scan (Nmap)
- Slowloris DDoS attack

## Limitations
- Weak model predictions
- Conflicting explanations
- Insufficient evidence

## Recommended response
Human review is recommended to determine the true nature of the traffic.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-475AB3-a401b6-C01 | inspect_traffic | ok | 132.387 | E1.1, E1.2, E1.3 |  |
| INV-475AB3-a401b6-C02 | run_detector | ok | 67.808 | E2.1 |  |
| INV-475AB3-a401b6-C03 | explain_prediction | ok | 62.552 | E3.1 |  |
| INV-475AB3-a401b6-C04 | explain_prediction | ok | 117.23 | E4.1 |  |
| INV-475AB3-a401b6-C05 | retrieve_knowledge | ok | 0.528 | E5.1, E5.2, E5.3 |  |

LLM calls: 6 · tokens in/out: 21999/1201 · wall: 69.633 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 9/9
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': True, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*