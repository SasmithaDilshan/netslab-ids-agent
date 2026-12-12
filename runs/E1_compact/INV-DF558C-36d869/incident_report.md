# Incident Report — CASE-DF558C

*Investigation `INV-DF558C-36d869` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | low |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows typical benign values, but the weak model confidence and knowledge about UDP scans introduce uncertainty.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The connection state 'SF' is normal for a complete connection. [`E1.1` (inspect_traffic, INV-DF558C-36d869-C01)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Detector evidence
- The model predicts 'bruteforce' with a weak margin. [`E2.1` (run_detector, INV-DF558C-36d869-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The 'dst_port' and 'conn_state' support the 'bruteforce' class, but the contributions are weak. [`E3.1` (explain_prediction, INV-DF558C-36d869-C03)]

### Security interpretation
- UDP scans can leave many short flows with 'SF' states. [`E4.1` (retrieve_knowledge, INV-DF558C-36d869-C04), `E4.2` (retrieve_knowledge, INV-DF558C-36d869-C04)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html)

## Alternative explanations
- benign activity
- UDP scan

## Limitations
- weak model confidence
- knowledge about UDP scans introduces uncertainty

## Recommended response
Monitor the case and consider human review.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-DF558C-36d869-C01 | inspect_traffic | ok | 35.265 | E1.1, E1.2, E1.3 |  |
| INV-DF558C-36d869-C02 | run_detector | ok | 34.771 | E2.1 |  |
| INV-DF558C-36d869-C03 | explain_prediction | ok | 20.344 | E3.1 |  |
| INV-DF558C-36d869-C04 | retrieve_knowledge | ok | 0.386 | E4.1, E4.2 |  |

LLM calls: 5 · tokens in/out: 11576/903 · wall: 42.815 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*