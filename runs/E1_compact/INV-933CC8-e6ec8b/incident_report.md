# Incident Report — CASE-933CC8

*Investigation `INV-933CC8-e6ec8b` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | bruteforce |
| Severity | low |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows a connection attempt rejected state and a destination port commonly used in probing activities, supported by the model's high confidence in 'bruteforce'.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Connection attempt rejected (REJ) state [`E1.1` (inspect_traffic, INV-933CC8-e6ec8b-C01), `E1.2` (inspect_traffic, INV-933CC8-e6ec8b-C01)]

### Detector evidence
- High confidence in 'bruteforce' class [`E2.1` (run_detector, INV-933CC8-e6ec8b-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Support from destination port 6943 [`E3.1` (explain_prediction, INV-933CC8-e6ec8b-C03)] — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)
- Weak support for 'probe' class [`E4.1` (explain_prediction, INV-933CC8-e6ec8b-C04)]

### Security interpretation
- TCP SYN (half-open) scan technique [`E5.1` (retrieve_knowledge, INV-933CC8-e6ec8b-C05), `E5.2` (retrieve_knowledge, INV-933CC8-e6ec8b-C05)] — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html)

## Alternative explanations
- probe

## Limitations
- single-flow view

## Recommended response
Monitor the target IP and port for further activity.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-933CC8-e6ec8b-C01 | inspect_traffic | ok | 25.063 | E1.1, E1.2, E1.3 |  |
| INV-933CC8-e6ec8b-C02 | run_detector | ok | 35.683 | E2.1 |  |
| INV-933CC8-e6ec8b-C03 | explain_prediction | ok | 20.697 | E3.1 |  |
| INV-933CC8-e6ec8b-C04 | explain_prediction | ok | 34.973 | E4.1 |  |
| INV-933CC8-e6ec8b-C05 | retrieve_knowledge | ok | 0.259 | E5.1, E5.2 |  |

LLM calls: 7 · tokens in/out: 19391/1443 · wall: 67.052 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 7/7
- Unsupported findings (automated): 0/5
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*