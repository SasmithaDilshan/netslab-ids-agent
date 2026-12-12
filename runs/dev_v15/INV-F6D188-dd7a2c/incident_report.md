# Incident Report — DEV-F6D188

*Investigation `INV-F6D188-dd7a2c` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | probe |
| Severity | low |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows a connection attempt rejected with minimal packet exchange and a specific destination port, consistent with a port scanning technique.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Connection attempt rejected (REJ) with minimal packet exchange and a specific destination port (18191) [`E1.1` (inspect_traffic, INV-F6D188-dd7a2c-C01), `E1.2` (inspect_traffic, INV-F6D188-dd7a2c-C01), `E1.3` (inspect_traffic, INV-F6D188-dd7a2c-C01)] — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html) — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Detector evidence
- Detector predicted 'probe' with high confidence [`E2.1` (run_detector, INV-F6D188-dd7a2c-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Model supports 'probe' class with 'dst_port' and 'src_bytes_per_pkt' [`E3.1` (explain_prediction, INV-F6D188-dd7a2c-C03)]

### Security interpretation
- Port scanning techniques leave many short flows with one or two packets and REJ/S0-like states across many destination ports [`E4.2` (retrieve_knowledge, INV-F6D188-dd7a2c-C04)] — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html)

## Alternative explanations
- benign activity
- other-class attacks

## Limitations
- single-flow view
- no timestamps

## Recommended response
Monitor and log the activity

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-F6D188-dd7a2c-C01 | inspect_traffic | ok | 26.486 | E1.1, E1.2, E1.3 |  |
| INV-F6D188-dd7a2c-C02 | run_detector | ok | 108.366 | E2.1 |  |
| INV-F6D188-dd7a2c-C03 | explain_prediction | ok | 20.615 | E3.1 |  |
| INV-F6D188-dd7a2c-C04 | retrieve_knowledge | ok | 0.784 | E4.1, E4.2, E4.3 |  |

LLM calls: 6 · tokens in/out: 21265/1133 · wall: 59.629 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 6/6
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*