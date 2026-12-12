# Incident Report — CASE-4C109E

*Investigation `INV-4C109E-a11a5b` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | low |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The detector predicts 'ddos' with high confidence, supported by the model's explanation. However, the traffic shows typical benign HTTP request behavior, which could indicate a false positive.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The connection state is 'S1' with a SYN-ACK response. [`E1.1` (inspect_traffic, INV-4C109E-a11a5b-C01), `E1.2` (inspect_traffic, INV-4C109E-a11a5b-C01)] — passage `ZEEK-CONN-4`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Detector evidence
- The detector predicts 'ddos' with a high confidence score. [`E2.1` (run_detector, INV-4C109E-a11a5b-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The model supports the 'ddos' class due to the connection state and SYN-ACK response. [`E3.1` (explain_prediction, INV-4C109E-a11a5b-C03)]

### Security interpretation
- The traffic could be consistent with a slowloris DDoS attack or a TCP SYN scan. [`E4.1` (retrieve_knowledge, INV-4C109E-a11a5b-C04), `E4.2` (retrieve_knowledge, INV-4C109E-a11a5b-C04), `E4.3` (retrieve_knowledge, INV-4C109E-a11a5b-C04)] — passage `ZEEK-CONN-4`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/) — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html)

## Alternative explanations
- benign HTTP request
- slowloris DDoS attack
- TCP SYN scan

## Limitations
- detector confidence high but traffic shows benign behavior
- single-flow view
- no timestamps

## Recommended response
Monitor the network for similar behavior and consider adjusting the detector's threshold.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-4C109E-a11a5b-C01 | inspect_traffic | ok | 231.415 | E1.1, E1.2, E1.3 |  |
| INV-4C109E-a11a5b-C02 | run_detector | ok | 66.357 | E2.1 |  |
| INV-4C109E-a11a5b-C03 | explain_prediction | ok | 20.172 | E3.1 |  |
| INV-4C109E-a11a5b-C04 | retrieve_knowledge | ok | 1.209 | E4.1, E4.2, E4.3 |  |

LLM calls: 5 · tokens in/out: 16797/947 · wall: 52.045 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 7/7
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*