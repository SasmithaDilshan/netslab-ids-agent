# Incident Report — CASE-DF558C

*Investigation `INV-DF558C-61faed` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | low |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows characteristics of a slowloris DDoS attack or a port scan, but the model's confidence is low, making it difficult to determine if this is an attack or benign activity.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows typical characteristics of a slowloris DDoS attack or a port scan. [`E1.1` (inspect_traffic, INV-DF558C-61faed-C01), `E1.2` (inspect_traffic, INV-DF558C-61faed-C01), `E1.3` (inspect_traffic, INV-DF558C-61faed-C01), `E5.1` (inspect_traffic, INV-DF558C-61faed-C05), `E5.2` (inspect_traffic, INV-DF558C-61faed-C05), `E5.3` (inspect_traffic, INV-DF558C-61faed-C05)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/) — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html)

### Detector evidence
- The model predicts 'bruteforce' with low confidence. [`E2.1` (run_detector, INV-DF558C-61faed-C02), `E6.1` (run_detector, INV-DF558C-61faed-C06)]

### Model explanation (TreeSHAP, raw log-odds)
- The model supports the 'bruteforce' class with several features, but the overall margin is not strong. [`E3.1` (explain_prediction, INV-DF558C-61faed-C03)]

### Security interpretation
- The traffic shows characteristics of a slowloris DDoS attack or a port scan, as described in the Zeek documentation, Cloudflare, and Nmap. [`E4.1` (retrieve_knowledge, INV-DF558C-61faed-C04), `E4.2` (retrieve_knowledge, INV-DF558C-61faed-C04), `E4.3` (retrieve_knowledge, INV-DF558C-61faed-C04)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/) — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html)

## Alternative explanations
- benign port scan
- slowloris DDoS attack

## Limitations
- single-flow view
- low model confidence

## Recommended response
Monitor the network for similar activities and consider human review if more data becomes available.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-DF558C-61faed-C01 | inspect_traffic | ok | 58.064 | E1.1, E1.2, E1.3 |  |
| INV-DF558C-61faed-C02 | run_detector | ok | 49.445 | E2.1 |  |
| INV-DF558C-61faed-C03 | explain_prediction | ok | 70.738 | E3.1 |  |
| INV-DF558C-61faed-C04 | retrieve_knowledge | ok | 0.652 | E4.1, E4.2, E4.3 |  |
| INV-DF558C-61faed-C05 | inspect_traffic | ok | 23.471 | E5.1, E5.2, E5.3 |  |
| INV-DF558C-61faed-C06 | run_detector | ok | 0.0 | E6.1 | INV-DF558C-61faed-C02 |

LLM calls: 8 · tokens in/out: 35420/1479 · wall: 102.893 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 12/12
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*