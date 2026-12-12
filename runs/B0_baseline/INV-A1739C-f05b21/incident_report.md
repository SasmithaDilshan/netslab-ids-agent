# Incident Report — CASE-A1739C

*Investigation `INV-A1739C-f05b21` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | probe |
| Severity | low |
| Confidence in assessment | high |
| Human review recommended | True |

## Summary
The traffic shows characteristics of a probe attack, including a single UDP connection attempt to an uncommon port with no replies. The model and explanations strongly support this, and the knowledge retrieved confirms this pattern is consistent with both port scanning and OS fingerprinting techniques.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Single UDP connection attempt to port 10729 with no replies [`E1.1` (inspect_traffic, INV-A1739C-f05b21-C01), `E1.2` (inspect_traffic, INV-A1739C-f05b21-C01), `E1.3` (inspect_traffic, INV-A1739C-f05b21-C01)] — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html) — passage `NMAP-OS-1`: [Nmap Reference Guide: OS Detection](https://nmap.org/book/man-os-detection.html)

### Detector evidence
- Detector predicted 'probe' with high confidence [`E2.1` (run_detector, INV-A1739C-f05b21-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Model supports 'probe' class with strong evidence [`E3.1` (explain_prediction, INV-A1739C-f05b21-C03)]

### Security interpretation
- Traffic consistent with port scanning and OS fingerprinting [`E4.1` (retrieve_knowledge, INV-A1739C-f05b21-C04), `E4.2` (retrieve_knowledge, INV-A1739C-f05b21-C04), `E4.3` (retrieve_knowledge, INV-A1739C-f05b21-C04)] — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html) — passage `NMAP-OS-1`: [Nmap Reference Guide: OS Detection](https://nmap.org/book/man-os-detection.html)

## Alternative explanations
- Benign network scan or probe

## Limitations
- Single-flow view
- Potential for benign explanations

## Recommended response
Monitor the network for similar activity and consider human review if necessary.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-A1739C-f05b21-C01 | inspect_traffic | ok | 32.887 | E1.1, E1.2, E1.3 |  |
| INV-A1739C-f05b21-C02 | run_detector | ok | 44.262 | E2.1 |  |
| INV-A1739C-f05b21-C03 | explain_prediction | ok | 24.885 | E3.1 |  |
| INV-A1739C-f05b21-C04 | retrieve_knowledge | ok | 0.381 | E4.1, E4.2, E4.3 |  |

LLM calls: 5 · tokens in/out: 16182/836 · wall: 47.496 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 8/8
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*