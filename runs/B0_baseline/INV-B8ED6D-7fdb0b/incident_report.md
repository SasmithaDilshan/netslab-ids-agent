# Incident Report — CASE-B8ED6D

*Investigation `INV-B8ED6D-7fdb0b` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows rare patterns such as RSTRH connection state and minimal packet count, which are consistent with a DDoS attack. The model is very confident in the DDoS class, and the explanation supports this class.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The connection state RSTRH and minimal packet count are rare in benign activity. [`E1.1` (inspect_traffic, INV-B8ED6D-7fdb0b-C01), `E1.2` (inspect_traffic, INV-B8ED6D-7fdb0b-C01)]

### Detector evidence
- The model is very confident in DDoS with a top score of 0.913593 and a large margin of 0.830227. [`E2.1` (run_detector, INV-B8ED6D-7fdb0b-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The model supports the DDoS class with a large margin, indicating that the traffic is likely a DDoS attack. [`E3.1` (explain_prediction, INV-B8ED6D-7fdb0b-C03)]

### Security interpretation
- The traffic shows patterns that are consistent with a DDoS attack, such as RSTRH connection state and minimal packet count. [`E4.1` (retrieve_knowledge, INV-B8ED6D-7fdb0b-C04)] — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html)

## Alternative explanations

## Limitations

## Recommended response
Implement DDoS mitigation strategies and monitor the network for further signs of an attack.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-B8ED6D-7fdb0b-C01 | inspect_traffic | ok | 73.784 | E1.1, E1.2, E1.3 |  |
| INV-B8ED6D-7fdb0b-C02 | run_detector | ok | 56.239 | E2.1 |  |
| INV-B8ED6D-7fdb0b-C03 | explain_prediction | ok | 23.601 | E3.1 |  |
| INV-B8ED6D-7fdb0b-C04 | retrieve_knowledge | ok | 5.983 | E4.1, E4.2, E4.3 |  |

LLM calls: 6 · tokens in/out: 22400/1451 · wall: 74.729 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*