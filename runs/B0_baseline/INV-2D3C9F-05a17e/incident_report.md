# Incident Report — CASE-2D3C9F

*Investigation `INV-2D3C9F-05a17e` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | probe |
| Severity | low |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows characteristics of a TCP SYN (half-open) scan, with a connection attempt rejected and minimal packet exchange, which aligns with the behavior of a probe scan.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Connection attempt rejected (REJ) with minimal packet exchange. [`E1.1` (inspect_traffic, INV-2D3C9F-05a17e-C01), `E1.2` (inspect_traffic, INV-2D3C9F-05a17e-C01)] — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html)

### Detector evidence
- High confidence in 'probe' class prediction. [`E2.1` (run_detector, INV-2D3C9F-05a17e-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Supports the 'probe' class with features like dst_port, src_bytes_per_pkt, and conn_state. [`E3.1` (explain_prediction, INV-2D3C9F-05a17e-C03)]

### Security interpretation
- Documentation and Nmap references confirm the behavior of a probe scan. [`E4.1` (retrieve_knowledge, INV-2D3C9F-05a17e-C04), `E4.2` (retrieve_knowledge, INV-2D3C9F-05a17e-C04), `E4.3` (retrieve_knowledge, INV-2D3C9F-05a17e-C04)] — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html) — passage `ZEEK-CONN-4`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

## Alternative explanations

## Limitations

## Recommended response
Monitor the network for further signs of scanning activity and consider implementing rate limiting or other defensive measures.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-2D3C9F-05a17e-C01 | inspect_traffic | ok | 23.416 | E1.1, E1.2, E1.3 |  |
| INV-2D3C9F-05a17e-C02 | run_detector | ok | 30.849 | E2.1 |  |
| INV-2D3C9F-05a17e-C03 | explain_prediction | ok | 69.964 | E3.1 |  |
| INV-2D3C9F-05a17e-C04 | retrieve_knowledge | ok | 1.563 | E4.1, E4.2, E4.3 |  |

LLM calls: 5 · tokens in/out: 16279/854 · wall: 46.886 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 7/7
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*