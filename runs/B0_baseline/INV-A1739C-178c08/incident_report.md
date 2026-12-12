# Incident Report — CASE-A1739C

*Investigation `INV-A1739C-178c08` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | probe |
| Severity | low |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows a single UDP connection attempt to a non-well-known port with no replies, consistent with a probe attack such as a TCP SYN scan or Nmap OS fingerprinting.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Single UDP connection attempt to port 10729 with no replies. [`E1.1` (inspect_traffic, INV-A1739C-178c08-C01), `E1.2` (inspect_traffic, INV-A1739C-178c08-C01), `E1.3` (inspect_traffic, INV-A1739C-178c08-C01)] — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html) — passage `NMAP-OS-1`: [Nmap Reference Guide: OS Detection](https://nmap.org/book/man-os-detection.html)

### Detector evidence
- Model predicts probe with high confidence. [`E2.1` (run_detector, INV-A1739C-178c08-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Explanation supports probe class with strong contributions. [`E3.1` (explain_prediction, INV-A1739C-178c08-C03)]

### Security interpretation
- Traffic consistent with TCP SYN scan or Nmap OS fingerprinting. [`E4.1` (retrieve_knowledge, INV-A1739C-178c08-C04), `E4.2` (retrieve_knowledge, INV-A1739C-178c08-C04), `E4.3` (retrieve_knowledge, INV-A1739C-178c08-C04)] — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html) — passage `NMAP-OS-1`: [Nmap Reference Guide: OS Detection](https://nmap.org/book/man-os-detection.html)

## Alternative explanations
- Benign network traffic
- Other types of scans or probes

## Limitations

## Recommended response
Monitor and log the traffic, but no immediate action required.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-A1739C-178c08-C01 | inspect_traffic | ok | 103.399 | E1.1, E1.2, E1.3 |  |
| INV-A1739C-178c08-C02 | run_detector | ok | 56.615 | E2.1 |  |
| INV-A1739C-178c08-C03 | explain_prediction | ok | 17.906 | E3.1 |  |
| INV-A1739C-178c08-C04 | retrieve_knowledge | ok | 0.364 | E4.1, E4.2, E4.3 |  |

LLM calls: 5 · tokens in/out: 16197/775 · wall: 43.544 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 8/8
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*