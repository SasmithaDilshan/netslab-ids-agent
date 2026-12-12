# Incident Report — DEV-7BE184

*Investigation `INV-7BE184-e1a173` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | dos |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows characteristics of a Slowloris DoS attack, with minimal packet exchange and targeting port 443. The model is highly confident, and the knowledge supports this interpretation.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows a connection attempt with minimal packet exchange and short duration, targeting port 443. [`E1.1` (inspect_traffic, INV-7BE184-e1a173-C01), `E1.2` (inspect_traffic, INV-7BE184-e1a173-C01), `E1.3` (inspect_traffic, INV-7BE184-e1a173-C01)]

### Detector evidence
- The model is highly confident that this is a 'dos' attack. [`E2.1` (run_detector, INV-7BE184-e1a173-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The connection attempt supports the Slowloris DDoS attack description. [`E3.1` (explain_prediction, INV-7BE184-e1a173-C03)] — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html) — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/) — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Security interpretation
- The traffic aligns with the description of a TCP SYN (half-open) scan, which is a technique used in Slowloris attacks. [`E4.1` (retrieve_knowledge, INV-7BE184-e1a173-C04)] — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html)

## Alternative explanations
- Port scanning
- Normal network activity

## Limitations
- Single-flow view
- No timestamps

## Recommended response
Implement per-IP connection limits and timeouts to mitigate the attack.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-7BE184-e1a173-C01 | inspect_traffic | ok | 39.812 | E1.1, E1.2, E1.3 |  |
| INV-7BE184-e1a173-C02 | run_detector | ok | 69.228 | E2.1 |  |
| INV-7BE184-e1a173-C03 | explain_prediction | ok | 22.72 | E3.1 |  |
| INV-7BE184-e1a173-C04 | retrieve_knowledge | ok | 3.011 | E4.1, E4.2, E4.3 |  |

LLM calls: 6 · tokens in/out: 21699/1214 · wall: 64.233 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 6/6
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*