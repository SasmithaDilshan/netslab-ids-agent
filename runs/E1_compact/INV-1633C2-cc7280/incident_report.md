# Incident Report — CASE-1633C2

*Investigation `INV-1633C2-cc7280` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | low |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows characteristics of a probe, but the model and evidence are weak, and there is a conflict with the detector's prediction.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- ICMP traffic with uncommon destination port and 'OTH' connection state [`E1.1` (inspect_traffic, INV-1633C2-cc7280-C01), `E1.2` (inspect_traffic, INV-1633C2-cc7280-C01), `E1.3` (inspect_traffic, INV-1633C2-cc7280-C01)] — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html) — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Detector evidence
- Detector predicts 'probe' with low confidence [`E2.1` (run_detector, INV-1633C2-cc7280-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Explanation supports 'probe' class [`E3.1` (explain_prediction, INV-1633C2-cc7280-C03)]
- Explanation opposes 'probe' class [`E3.1` (explain_prediction, INV-1633C2-cc7280-C03)]

### Security interpretation
- Passages suggest port scanning techniques [`E4.1` (retrieve_knowledge, INV-1633C2-cc7280-C04), `E4.2` (retrieve_knowledge, INV-1633C2-cc7280-C04)] — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html) — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

## Alternative explanations
- Benign network activity
- Port scanning

## Limitations
- Weak evidence
- Conflicting detector prediction
- Single-flow view

## Recommended response
Monitor the network for further suspicious activity and consider human review.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-1633C2-cc7280-C01 | inspect_traffic | ok | 100.394 | E1.1, E1.2, E1.3 |  |
| INV-1633C2-cc7280-C02 | run_detector | ok | 56.896 | E2.1 |  |
| INV-1633C2-cc7280-C03 | explain_prediction | ok | 22.697 | E3.1 |  |
| INV-1633C2-cc7280-C04 | retrieve_knowledge | ok | 1.644 | E4.1, E4.2 |  |

LLM calls: 6 · tokens in/out: 15943/1381 · wall: 64.093 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 8/8
- Unsupported findings (automated): 0/5
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*