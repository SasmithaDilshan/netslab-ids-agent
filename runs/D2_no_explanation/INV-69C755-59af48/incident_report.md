# Incident Report — CASE-69C755

*Investigation `INV-69C755-59af48` · run `diagnostic:explain_prediction` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | high |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows rare connection states and packet patterns typical of a DDoS attack, supported by the detector's high confidence prediction.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Connection state RSTRH and history Ar are rare in benign traffic. [`E1.1` (inspect_traffic, INV-69C755-59af48-C01), `E1.2` (inspect_traffic, INV-69C755-59af48-C01)]

### Detector evidence
- Detector predicts 'ddos' with high confidence. [`E2.1` (run_detector, INV-69C755-59af48-C02)]

### Security interpretation
- Connection state RSTRH and history Ar are characteristic of DDoS attacks. [`E4.1` (retrieve_knowledge, INV-69C755-59af48-C04)] — passage `CF-ACK-1`: [Cloudflare Learning Center: What is an ACK flood DDoS attack?](https://www.cloudflare.com/learning/ddos/what-is-an-ack-flood/)

## Alternative explanations

## Limitations
- explanation from model unavailable

## Recommended response
Implement rate limiting and packet filtering to mitigate potential DDoS attacks.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-69C755-59af48-C01 | inspect_traffic | ok | 142.935 | E1.1, E1.2, E1.3 |  |
| INV-69C755-59af48-C02 | run_detector | ok | 62.352 | E2.1 |  |
| INV-69C755-59af48-C03 | explain_prediction | unavailable | 0.0 |  |  |
| INV-69C755-59af48-C04 | retrieve_knowledge | ok | 0.668 | E4.1, E4.2, E4.3 |  |

LLM calls: 5 · tokens in/out: 16104/714 · wall: 41.992 s

## Validation
- Required tools complete: **False** ['explain_prediction']
- Evidence references resolved: 4/4
- Unsupported findings (automated): 0/3
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*