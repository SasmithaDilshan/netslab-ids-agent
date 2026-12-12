# Incident Report — CASE-A1739C

*Investigation `INV-A1739C-f1832f` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | probe |
| Severity | low |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows a single UDP connection attempt to port 10729 with no replies, consistent with a port scan. The detector is very confident, and the explanations support this.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Single UDP connection attempt to port 10729 with no replies [`E1.1` (inspect_traffic, INV-A1739C-f1832f-C01), `E1.2` (inspect_traffic, INV-A1739C-f1832f-C01), `E1.3` (inspect_traffic, INV-A1739C-f1832f-C01)] — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html) — passage `NMAP-OS-1`: [Nmap Reference Guide: OS Detection](https://nmap.org/book/man-os-detection.html)

### Detector evidence
- Detector predicted 'probe' with high confidence [`E2.1` (run_detector, INV-A1739C-f1832f-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Explanation supports 'probe' class [`E3.1` (explain_prediction, INV-A1739C-f1832f-C03)]

### Security interpretation
- Nmap reference guide confirms port scanning techniques [`E4.2` (retrieve_knowledge, INV-A1739C-f1832f-C04)] — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html)

## Alternative explanations

## Limitations

## Recommended response
Monitor the network for further signs of scanning activity and consider implementing rate limiting or other defensive measures.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-A1739C-f1832f-C01 | inspect_traffic | ok | 21.464 | E1.1, E1.2, E1.3 |  |
| INV-A1739C-f1832f-C02 | run_detector | ok | 44.468 | E2.1 |  |
| INV-A1739C-f1832f-C03 | explain_prediction | ok | 28.609 | E3.1 |  |
| INV-A1739C-f1832f-C04 | retrieve_knowledge | ok | 0.777 | E4.1, E4.2, E4.3 |  |

LLM calls: 6 · tokens in/out: 21216/1090 · wall: 58.434 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 6/6
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*