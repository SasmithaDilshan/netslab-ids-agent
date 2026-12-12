# Incident Report — CASE-D392D8

*Investigation `INV-D392D8-539db1` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | high |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows rare connection states and histories, which are characteristic of DDoS attacks, supported by the detector and model predictions.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Rare connection state RSTRH and history Ar [`E1.1` (inspect_traffic, INV-D392D8-539db1-C01), `E1.2` (inspect_traffic, INV-D392D8-539db1-C01)]

### Detector evidence
- High confidence in DDoS prediction from the model [`E2.1` (run_detector, INV-D392D8-539db1-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Support from model that rare connection states and histories indicate DDoS [`E3.1` (explain_prediction, INV-D392D8-539db1-C03)] — passage `CF-ACK-1`: [Cloudflare Learning Center: What is an ACK flood DDoS attack?](https://www.cloudflare.com/learning/ddos/what-is-an-ack-flood/)

### Security interpretation
- RSTRH and Ar are indicative of ACK flood DDoS attacks [`E4.1` (retrieve_knowledge, INV-D392D8-539db1-C04)] — passage `CF-ACK-1`: [Cloudflare Learning Center: What is an ACK flood DDoS attack?](https://www.cloudflare.com/learning/ddos/what-is-an-ack-flood/)

## Alternative explanations

## Limitations

## Recommended response
Implement rate limiting and packet filtering to mitigate DDoS attacks.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-D392D8-539db1-C01 | inspect_traffic | ok | 65.138 | E1.1, E1.2, E1.3 |  |
| INV-D392D8-539db1-C02 | run_detector | ok | 49.816 | E2.1 |  |
| INV-D392D8-539db1-C03 | explain_prediction | ok | 28.393 | E3.1 |  |
| INV-D392D8-539db1-C04 | retrieve_knowledge | ok | 0.648 | E4.1, E4.2 |  |

LLM calls: 6 · tokens in/out: 15593/1135 · wall: 54.151 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*