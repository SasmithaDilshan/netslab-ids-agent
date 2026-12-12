# Incident Report — CASE-FAC684

*Investigation `INV-FAC684-84349d` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | dos |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows characteristics of a DoS attack, with a connection attempt and short duration. The model is highly confident in this classification.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The connection state is S0, indicating a connection attempt with no reply. [`E1.1` (inspect_traffic, INV-FAC684-84349d-C01)] — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Detector evidence
- The model predicts 'dos' with a high score and large margin. [`E2.1` (run_detector, INV-FAC684-84349d-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The duration and packet counts support the 'dos' class. [`E3.1` (explain_prediction, INV-FAC684-84349d-C03)]

### Security interpretation
- The traffic could be a TCP SYN scan, but the model's confidence in 'dos' is very high. [`E4.3` (retrieve_knowledge, INV-FAC684-84349d-C04)] — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html)

## Alternative explanations
- TCP SYN scan
- UDP scan

## Limitations
- No timestamps in dataset
- Single-flow view

## Recommended response
Implement rate limiting and monitor for further attacks.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-FAC684-84349d-C01 | inspect_traffic | ok | 78.489 | E1.1, E1.2, E1.3 |  |
| INV-FAC684-84349d-C02 | run_detector | ok | 32.183 | E2.1 |  |
| INV-FAC684-84349d-C03 | explain_prediction | ok | 23.596 | E3.1 |  |
| INV-FAC684-84349d-C04 | retrieve_knowledge | ok | 0.913 | E4.1, E4.2, E4.3 |  |

LLM calls: 5 · tokens in/out: 16437/762 · wall: 44.734 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 4/4
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*