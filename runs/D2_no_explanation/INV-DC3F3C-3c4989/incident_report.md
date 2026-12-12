# Incident Report — CASE-DC3F3C

*Investigation `INV-DC3F3C-3c4989` · run `diagnostic:explain_prediction` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | dos |
| Severity | low |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows characteristics of both a DoS attack and a scan, making the decision uncertain.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The connection has a SYN-ACK history and low packet count. [`E1.1` (inspect_traffic, INV-DC3F3C-3c4989-C01), `E1.2` (inspect_traffic, INV-DC3F3C-3c4989-C01)] — passage `ZEEK-CONN-4`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Detector evidence
- The detector predicts 'dos' with a high score and a large margin. [`E2.1` (run_detector, INV-DC3F3C-3c4989-C02)]

### Security interpretation
- The connection has a low duration and packet count, which could indicate a Slowloris DDoS attack. [`E5.2` (retrieve_knowledge, INV-DC3F3C-3c4989-C05)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)
- The connection has multiple connections to the same destination port, which could indicate a scan. [`E5.3` (retrieve_knowledge, INV-DC3F3C-3c4989-C05)] — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html)

## Alternative explanations
- Scan
- Slowloris DDoS attack

## Limitations
- Explain_prediction tool unavailable
- Detector's prediction of 'dos' with a high score and a large margin
- Traffic shows characteristics of both a DoS attack and a scan

## Recommended response
Monitor the traffic and consider human review for further analysis.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-DC3F3C-3c4989-C01 | inspect_traffic | ok | 87.747 | E1.1, E1.2, E1.3 |  |
| INV-DC3F3C-3c4989-C02 | run_detector | ok | 91.433 | E2.1 |  |
| INV-DC3F3C-3c4989-C03 | explain_prediction | unavailable | 0.0 |  |  |
| INV-DC3F3C-3c4989-C04 | explain_prediction | unavailable | 0.0 |  |  |
| INV-DC3F3C-3c4989-C05 | retrieve_knowledge | ok | 0.732 | E5.1, E5.2, E5.3 |  |

LLM calls: 7 · tokens in/out: 24708/1335 · wall: 69.363 s

## Validation
- Required tools complete: **False** ['explain_prediction']
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*