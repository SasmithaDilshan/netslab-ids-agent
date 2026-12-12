# Incident Report — CASE-45E581

*Investigation `INV-45E581-047ad9` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | low |
| Confidence in assessment | medium |
| Human review recommended | True |

## Summary
The traffic shows a rare connection state 'S0' and a low number of packets, which is unusual for benign traffic. However, the model predicts 'benign' with a low score and small margin, indicating uncertainty.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The connection state 'S0' is rare in benign traffic. [`E1.2` (inspect_traffic, INV-45E581-047ad9-C01)]

### Detector evidence
- The model predicts 'benign' with a low score and small margin. [`E2.1` (run_detector, INV-45E581-047ad9-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The model supports the 'benign' class due to the destination port 21114 and the number of packets per second. [`E3.1` (explain_prediction, INV-45E581-047ad9-C03)]

### Security interpretation
- The traffic could be part of a TCP SYN scan or a benign connection attempt. [`E4.1` (retrieve_knowledge, INV-45E581-047ad9-C04), `E4.2` (retrieve_knowledge, INV-45E581-047ad9-C04)] — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html) — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

## Alternative explanations
- TCP SYN scan
- Benign connection attempt

## Limitations
- Low model score and small margin
- Single-flow view

## Recommended response
Monitor the traffic and consider human review if it persists.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-45E581-047ad9-C01 | inspect_traffic | ok | 54.303 | E1.1, E1.2, E1.3 |  |
| INV-45E581-047ad9-C02 | run_detector | ok | 60.85 | E2.1 |  |
| INV-45E581-047ad9-C03 | explain_prediction | ok | 26.547 | E3.1 |  |
| INV-45E581-047ad9-C04 | retrieve_knowledge | ok | 0.348 | E4.1, E4.2, E4.3 |  |

LLM calls: 6 · tokens in/out: 21815/1172 · wall: 64.452 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*