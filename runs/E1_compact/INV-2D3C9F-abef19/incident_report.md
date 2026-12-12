# Incident Report — CASE-2D3C9F

*Investigation `INV-2D3C9F-abef19` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | probe |
| Severity | low |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows characteristics of a TCP SYN (half-open) scan, with a rare destination port and connection state, supporting the 'probe' prediction.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Connection attempt rejected (REJ) with rare destination port 30789. [`E1.1` (inspect_traffic, INV-2D3C9F-abef19-C01), `E1.2` (inspect_traffic, INV-2D3C9F-abef19-C01), `E1.3` (inspect_traffic, INV-2D3C9F-abef19-C01)] — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html)

### Detector evidence
- High confidence in 'probe' prediction from the detector. [`E2.1` (run_detector, INV-2D3C9F-abef19-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Destination port and connection state support 'probe' class. [`E3.1` (explain_prediction, INV-2D3C9F-abef19-C03)] — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html)

### Security interpretation
- Traffic aligns with known probe attack patterns. [`E4.1` (retrieve_knowledge, INV-2D3C9F-abef19-C04), `E4.2` (retrieve_knowledge, INV-2D3C9F-abef19-C04)] — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html)

## Alternative explanations

## Limitations

## Recommended response
Implement network monitoring and logging to detect and respond to potential probes and scans.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-2D3C9F-abef19-C01 | inspect_traffic | ok | 17.44 | E1.1, E1.2, E1.3 |  |
| INV-2D3C9F-abef19-C02 | run_detector | ok | 31.611 | E2.1 |  |
| INV-2D3C9F-abef19-C03 | explain_prediction | ok | 28.937 | E3.1 |  |
| INV-2D3C9F-abef19-C04 | retrieve_knowledge | ok | 0.373 | E4.1, E4.2 |  |

LLM calls: 5 · tokens in/out: 11807/883 · wall: 42.178 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 7/7
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*