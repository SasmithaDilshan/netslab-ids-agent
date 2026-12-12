# Incident Report — CASE-69C755

*Investigation `INV-69C755-04d250` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | medium |
| Confidence in assessment | medium |
| Human review recommended | False |

## Summary
The traffic shows rare connection states and low byte counts per packet, supporting a DDoS attack. However, the unusual connection history and benign peer context indicate a conflict.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Rare connection state 'RSTRH' [`E1.1` (inspect_traffic, INV-69C755-04d250-C01), `E1.2` (inspect_traffic, INV-69C755-04d250-C01)] — passage `CF-ACK-1`: [Cloudflare Learning Center: What is an ACK flood DDoS attack?](https://www.cloudflare.com/learning/ddos/what-is-an-ack-flood/)
- Low byte count per packet [`E1.1` (inspect_traffic, INV-69C755-04d250-C01)] — passage `CF-ACK-1`: [Cloudflare Learning Center: What is an ACK flood DDoS attack?](https://www.cloudflare.com/learning/ddos/what-is-an-ack-flood/)  ⚠️ validator: ['value_mismatch:src_bytes_per_pkt=26.666666']

### Detector evidence
- Model predicts 'ddos' with high confidence [`E2.1` (run_detector, INV-69C755-04d250-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Connection state 'RSTRH' supports 'ddos' [`E3.1` (explain_prediction, INV-69C755-04d250-C03)] — passage `CF-ACK-1`: [Cloudflare Learning Center: What is an ACK flood DDoS attack?](https://www.cloudflare.com/learning/ddos/what-is-an-ack-flood/)
- Unusual connection history 'Ar' opposes 'ddos' [`E1.1` (inspect_traffic, INV-69C755-04d250-C01)]  ⚠️ validator: ['type_mismatch:explanation', 'feature_not_in_explanation:history']

### Security interpretation
- Connection state RSTRH is consistent with ACK flood DDoS [`E4.1` (retrieve_knowledge, INV-69C755-04d250-C04)] — passage `CF-ACK-1`: [Cloudflare Learning Center: What is an ACK flood DDoS attack?](https://www.cloudflare.com/learning/ddos/what-is-an-ack-flood/)

## Alternative explanations
- Benign network scan or probe
- Normal traffic with rare connection states

## Limitations
- Unusual connection history 'Ar' and benign peer context indicate a conflict

## Recommended response
Implement rate limiting and anomaly detection to mitigate potential DDoS attacks

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-69C755-04d250-C01 | inspect_traffic | ok | 85.878 | E1.1, E1.2, E1.3 |  |
| INV-69C755-04d250-C02 | run_detector | ok | 22.423 | E2.1 |  |
| INV-69C755-04d250-C03 | explain_prediction | ok | 21.466 | E3.1 |  |
| INV-69C755-04d250-C04 | retrieve_knowledge | ok | 0.403 | E4.1, E4.2 |  |

LLM calls: 6 · tokens in/out: 15765/1444 · wall: 68.272 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 7/7
- Unsupported findings (automated): 2/6
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*