# Incident Report — CASE-4C109E

*Investigation `INV-4C109E-1dfe20` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows characteristics of a DDoS attack, with a high model score and supporting features such as connection state S1 and small packet size. The model's prediction is confident, and there is no conflicting evidence.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Connection state S1 and short duration are consistent with a DDoS attack. [`E1.1` (inspect_traffic, INV-4C109E-1dfe20-C01), `E1.2` (inspect_traffic, INV-4C109E-1dfe20-C01), `E1.3` (inspect_traffic, INV-4C109E-1dfe20-C01)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)
- Small packet size and high number of distinct source IPs support a DDoS attack. [`E1.2` (inspect_traffic, INV-4C109E-1dfe20-C01)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

### Detector evidence
- The model predicts 'ddos' with a high score and a small margin. [`E2.1` (run_detector, INV-4C109E-1dfe20-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The model supports the 'ddos' class with connection state, file size, packet size, and duration. [`E3.1` (explain_prediction, INV-4C109E-1dfe20-C03)]

### Security interpretation
- The traffic shows characteristics of a slowloris DDoS attack. [`E4.1` (retrieve_knowledge, INV-4C109E-1dfe20-C04), `E4.2` (retrieve_knowledge, INV-4C109E-1dfe20-C04), `E4.3` (retrieve_knowledge, INV-4C109E-1dfe20-C04)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html) — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

## Alternative explanations

## Limitations

## Recommended response
Implement DDoS mitigation measures and monitor the network for further attacks.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-4C109E-1dfe20-C01 | inspect_traffic | ok | 76.611 | E1.1, E1.2, E1.3 |  |
| INV-4C109E-1dfe20-C02 | run_detector | ok | 85.458 | E2.1 |  |
| INV-4C109E-1dfe20-C03 | explain_prediction | ok | 29.685 | E3.1 |  |
| INV-4C109E-1dfe20-C04 | retrieve_knowledge | ok | 0.403 | E4.1, E4.2, E4.3 |  |

LLM calls: 6 · tokens in/out: 22269/1633 · wall: 81.425 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 9/9
- Unsupported findings (automated): 0/5
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*