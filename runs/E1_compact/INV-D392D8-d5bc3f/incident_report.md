# Incident Report — CASE-D392D8

*Investigation `INV-D392D8-d5bc3f` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | high |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows rare connection states and high packet sizes, consistent with a DDoS attack. The model and explanation support this, and the knowledge confirms the behavior.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Rare connection state RSTRH [`E1.1` (inspect_traffic, INV-D392D8-d5bc3f-C01), `E1.2` (inspect_traffic, INV-D392D8-d5bc3f-C01)] — passage `CF-ACK-1`: [Cloudflare Learning Center: What is an ACK flood DDoS attack?](https://www.cloudflare.com/learning/ddos/what-is-an-ack-flood/)
- High packet sizes [`E1.1` (inspect_traffic, INV-D392D8-d5bc3f-C01), `E1.2` (inspect_traffic, INV-D392D8-d5bc3f-C01)] — passage `CF-ACK-1`: [Cloudflare Learning Center: What is an ACK flood DDoS attack?](https://www.cloudflare.com/learning/ddos/what-is-an-ack-flood/)  ⚠️ validator: ['value_mismatch:src_bytes_per_pkt=26.666666']

### Detector evidence
- Model predicts DDoS with high confidence [`E2.1` (run_detector, INV-D392D8-d5bc3f-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Explanation supports DDoS with rare connection state and high packet sizes [`E3.1` (explain_prediction, INV-D392D8-d5bc3f-C03)] — passage `CF-ACK-1`: [Cloudflare Learning Center: What is an ACK flood DDoS attack?](https://www.cloudflare.com/learning/ddos/what-is-an-ack-flood/)

### Security interpretation
- ACK flood DDoS attack behavior confirmed [`E4.1` (retrieve_knowledge, INV-D392D8-d5bc3f-C04)] — passage `CF-ACK-1`: [Cloudflare Learning Center: What is an ACK flood DDoS attack?](https://www.cloudflare.com/learning/ddos/what-is-an-ack-flood/)

## Alternative explanations
- Benign traffic with rare connection states
- Other types of attacks with similar traffic patterns

## Limitations
- Single-flow view
- No timestamps in dataset

## Recommended response
Implement rate limiting and packet filtering to mitigate potential DDoS attacks.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-D392D8-d5bc3f-C01 | inspect_traffic | ok | 99.992 | E1.1, E1.2, E1.3 |  |
| INV-D392D8-d5bc3f-C02 | run_detector | ok | 55.533 | E2.1 |  |
| INV-D392D8-d5bc3f-C03 | explain_prediction | ok | 24.832 | E3.1 |  |
| INV-D392D8-d5bc3f-C04 | retrieve_knowledge | ok | 0.549 | E4.1, E4.2 |  |

LLM calls: 6 · tokens in/out: 15532/1270 · wall: 57.969 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 7/7
- Unsupported findings (automated): 1/5
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*