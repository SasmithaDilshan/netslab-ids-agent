# Incident Report — DEV-909646

*Investigation `INV-909646-1b307c` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | dos |
| Severity | low |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows a connection attempt rejected (REJ) state, which is rare in benign flows, and the detector is very confident in a DoS attack.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Connection attempt rejected (REJ) state is rare in benign flows. [`E1.1` (inspect_traffic, INV-909646-1b307c-C01), `E1.2` (inspect_traffic, INV-909646-1b307c-C01)] — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Detector evidence
- Detector is very confident in a DoS attack. [`E2.1` (run_detector, INV-909646-1b307c-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- REJ state supports a DoS attack. [`E3.1` (explain_prediction, INV-909646-1b307c-C03)] — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Security interpretation
- TCP SYN scan can result in REJ states. [`E4.2` (retrieve_knowledge, INV-909646-1b307c-C04)] — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html)

## Alternative explanations
- TCP SYN scan

## Limitations

## Recommended response
Monitor and log the traffic, but no immediate action is required.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-909646-1b307c-C01 | inspect_traffic | ok | 196.84 | E1.1, E1.2, E1.3 |  |
| INV-909646-1b307c-C02 | run_detector | ok | 87.54 | E2.1 |  |
| INV-909646-1b307c-C03 | explain_prediction | ok | 44.403 | E3.1 |  |
| INV-909646-1b307c-C04 | retrieve_knowledge | ok | 0.593 | E4.1, E4.2, E4.3 |  |
| INV-909646-1b307c-C05 | inspect_traffic | ok | 2.603 | E5.1, E5.2 |  |

LLM calls: 7 · tokens in/out: 29128/1299 · wall: 74.476 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*