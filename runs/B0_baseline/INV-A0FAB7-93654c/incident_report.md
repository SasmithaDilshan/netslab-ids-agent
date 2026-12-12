# Incident Report — CASE-A0FAB7

*Investigation `INV-A0FAB7-93654c` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | dos |
| Severity | high |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows characteristics of a DoS attack, with a high duration and specific connection states. The model and explanations strongly support this, and the knowledge retrieved aligns with DoS attack patterns.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows a high duration and specific connection states (S0). [`E1.1` (inspect_traffic, INV-A0FAB7-93654c-C01), `E1.2` (inspect_traffic, INV-A0FAB7-93654c-C01), `E1.3` (inspect_traffic, INV-A0FAB7-93654c-C01)]

### Detector evidence
- The model is very confident that this is a DoS attack. [`E2.1` (run_detector, INV-A0FAB7-93654c-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The duration and packet ratio contribute significantly to the model's prediction. [`E3.1` (explain_prediction, INV-A0FAB7-93654c-C03)]

### Security interpretation
- The traffic aligns with the description of a TCP SYN (half-open) scan and a direct network flood. [`E4.1` (retrieve_knowledge, INV-A0FAB7-93654c-C04), `E4.2` (retrieve_knowledge, INV-A0FAB7-93654c-C04), `E4.3` (retrieve_knowledge, INV-A0FAB7-93654c-C04)] — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html) — passage `T1498.001-3`: [MITRE ATT&CK T1498.001 Network Denial of Service: Direct Network Flood](https://attack.mitre.org/techniques/T1498/001/) — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

## Alternative explanations

## Limitations

## Recommended response
Implement DoS mitigation strategies, such as filtering and blocking suspicious source addresses.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-A0FAB7-93654c-C01 | inspect_traffic | ok | 49.163 | E1.1, E1.2, E1.3 |  |
| INV-A0FAB7-93654c-C02 | run_detector | ok | 41.924 | E2.1 |  |
| INV-A0FAB7-93654c-C03 | explain_prediction | ok | 28.838 | E3.1 |  |
| INV-A0FAB7-93654c-C04 | retrieve_knowledge | ok | 0.346 | E4.1, E4.2, E4.3 |  |

LLM calls: 5 · tokens in/out: 16392/730 · wall: 42.564 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 8/8
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*