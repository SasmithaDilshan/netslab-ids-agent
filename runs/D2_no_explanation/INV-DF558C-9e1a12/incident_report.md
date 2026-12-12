# Incident Report — CASE-DF558C

*Investigation `INV-DF558C-9e1a12` · run `diagnostic:explain_prediction` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | none |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows typical benign behavior, but the detector's prediction of 'bruteforce' is weakly supported. Benign explanations like port scanning and slowloris attacks are consistent with the traffic pattern.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows typical UDP traffic with small packet sizes and short durations. [`E1.1` (inspect_traffic, INV-DF558C-9e1a12-C01), `E1.2` (inspect_traffic, INV-DF558C-9e1a12-C01)]

### Detector evidence
- The detector predicts 'bruteforce' with a score of 0.429, but the margin to the second highest score is only 0.053754. [`E2.1` (run_detector, INV-DF558C-9e1a12-C02)]

### Security interpretation
- The traffic pattern is consistent with benign scenarios like port scanning and slowloris attacks. [`E5.1` (retrieve_knowledge, INV-DF558C-9e1a12-C05), `E5.2` (retrieve_knowledge, INV-DF558C-9e1a12-C05), `E5.3` (retrieve_knowledge, INV-DF558C-9e1a12-C05)] — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html) — passage `ZEEK-CONN-4`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

## Alternative explanations
- Port scanning
- Slowloris attack

## Limitations
- Explain_prediction tool unavailable
- Weak confidence in detector's prediction

## Recommended response
Monitor the traffic and consider human review for further analysis.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-DF558C-9e1a12-C01 | inspect_traffic | ok | 45.731 | E1.1, E1.2, E1.3 |  |
| INV-DF558C-9e1a12-C02 | run_detector | ok | 35.223 | E2.1 |  |
| INV-DF558C-9e1a12-C03 | explain_prediction | unavailable | 0.0 |  |  |
| INV-DF558C-9e1a12-C04 | explain_prediction | unavailable | 0.0 |  |  |
| INV-DF558C-9e1a12-C05 | retrieve_knowledge | ok | 0.798 | E5.1, E5.2, E5.3 |  |

LLM calls: 6 · tokens in/out: 19812/888 · wall: 49.552 s

## Validation
- Required tools complete: **False** ['explain_prediction']
- Evidence references resolved: 6/6
- Unsupported findings (automated): 0/3
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*