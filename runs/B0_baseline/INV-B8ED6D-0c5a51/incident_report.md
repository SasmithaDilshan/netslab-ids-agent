# Incident Report — CASE-B8ED6D

*Investigation `INV-B8ED6D-0c5a51` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows patterns consistent with DDoS, such as the RSTRH connection state and minimal packet count. The model is very confident that this is a DDoS attack, with a high score of 0.913593.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Connection state RSTRH and minimal packet count are rare in benign traffic. [`E1.1` (inspect_traffic, INV-B8ED6D-0c5a51-C01), `E1.2` (inspect_traffic, INV-B8ED6D-0c5a51-C01)]

### Detector evidence
- The model is very confident that this is a DDoS attack. [`E2.1` (run_detector, INV-B8ED6D-0c5a51-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The RSTRH connection state and minimal packet count are not typical of DDoS. [`E3.1` (explain_prediction, INV-B8ED6D-0c5a51-C03)]

### Security interpretation
- The RSTRH connection state and minimal packet count are consistent with ACK floods, a type of DDoS. [`E4.1` (retrieve_knowledge, INV-B8ED6D-0c5a51-C04)] — passage `CF-ACK-1`: [Cloudflare Learning Center: What is an ACK flood DDoS attack?](https://www.cloudflare.com/learning/ddos/what-is-an-ack-flood/)

## Alternative explanations
- The traffic could be a false positive due to the rare connection state and minimal packet count.

## Limitations
- The traffic shows patterns consistent with DDoS, but the rare connection state and minimal packet count are not typical of DDoS.

## Recommended response
Implement DDoS mitigation strategies, such as rate limiting and connection filtering.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-B8ED6D-0c5a51-C01 | inspect_traffic | ok | 90.318 | E1.1, E1.2, E1.3 |  |
| INV-B8ED6D-0c5a51-C02 | run_detector | ok | 25.243 | E2.1 |  |
| INV-B8ED6D-0c5a51-C03 | explain_prediction | ok | 20.015 | E3.1 |  |
| INV-B8ED6D-0c5a51-C04 | retrieve_knowledge | ok | 0.562 | E4.1, E4.2, E4.3 |  |

LLM calls: 6 · tokens in/out: 22459/1552 · wall: 81.398 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*