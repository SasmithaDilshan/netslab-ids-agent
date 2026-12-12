# Incident Report — CASE-D392D8

*Investigation `INV-D392D8-37c78b` · run `diagnostic:explain_prediction` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | high |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows rare connection states and packet patterns consistent with a DDoS attack, specifically an ACK flood. The detector is highly confident in its prediction.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Connection state RSTRH and history Ar are rare in benign traffic. [`E1.1` (inspect_traffic, INV-D392D8-37c78b-C01), `E1.2` (inspect_traffic, INV-D392D8-37c78b-C01), `E1.3` (inspect_traffic, INV-D392D8-37c78b-C01)]

### Detector evidence
- The detector predicts 'ddos' with high confidence. [`E2.1` (run_detector, INV-D392D8-37c78b-C02)]

### Security interpretation
- The connection state RSTRH and history Ar are consistent with an ACK flood DDoS attack. [`E4.1` (retrieve_knowledge, INV-D392D8-37c78b-C04)] — passage `CF-ACK-1`: [Cloudflare Learning Center: What is an ACK flood DDoS attack?](https://www.cloudflare.com/learning/ddos/what-is-an-ack-flood/)

## Alternative explanations
- Benign network activity with rare connection states and packet patterns.

## Limitations
- Explain_prediction tool was unavailable, limiting understanding of model reasoning.

## Recommended response
Implement rate limiting and packet filtering to mitigate potential DDoS attacks.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-D392D8-37c78b-C01 | inspect_traffic | ok | 66.292 | E1.1, E1.2, E1.3 |  |
| INV-D392D8-37c78b-C02 | run_detector | ok | 90.675 | E2.1 |  |
| INV-D392D8-37c78b-C03 | explain_prediction | unavailable | 0.0 |  |  |
| INV-D392D8-37c78b-C04 | retrieve_knowledge | ok | 0.802 | E4.1, E4.2, E4.3 |  |

LLM calls: 5 · tokens in/out: 16059/736 · wall: 42.817 s

## Validation
- Required tools complete: **False** ['explain_prediction']
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/3
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*