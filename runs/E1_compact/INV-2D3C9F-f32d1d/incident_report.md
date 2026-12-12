# Incident Report — CASE-2D3C9F

*Investigation `INV-2D3C9F-f32d1d` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | probe |
| Severity | low |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows signs of a probe attack, including a rare destination port and connection rejection, which aligns with port scanning techniques.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Connection attempt rejected (REJ) with rare destination port (30789) [`E1.1` (inspect_traffic, INV-2D3C9F-f32d1d-C01), `E1.2` (inspect_traffic, INV-2D3C9F-f32d1d-C01), `E1.3` (inspect_traffic, INV-2D3C9F-f32d1d-C01)] — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html)

### Detector evidence
- High confidence in 'probe' class from model [`E2.1` (run_detector, INV-2D3C9F-f32d1d-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Model supports 'probe' class due to rare destination port and connection rejection [`E3.1` (explain_prediction, INV-2D3C9F-f32d1d-C03)] — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html)

### Security interpretation
- Traffic pattern consistent with port scanning techniques [`E4.1` (retrieve_knowledge, INV-2D3C9F-f32d1d-C04), `E4.2` (retrieve_knowledge, INV-2D3C9F-f32d1d-C04)] — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html)

## Alternative explanations
- Benign network activity
- Other types of probes

## Limitations

## Recommended response
Monitor and log the activity, but no immediate action required.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-2D3C9F-f32d1d-C01 | inspect_traffic | ok | 18.692 | E1.1, E1.2, E1.3 |  |
| INV-2D3C9F-f32d1d-C02 | run_detector | ok | 34.161 | E2.1 |  |
| INV-2D3C9F-f32d1d-C03 | explain_prediction | ok | 17.631 | E3.1 |  |
| INV-2D3C9F-f32d1d-C04 | retrieve_knowledge | ok | 2.622 | E4.1, E4.2 |  |

LLM calls: 6 · tokens in/out: 15487/1170 · wall: 54.764 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 7/7
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*