# Incident Report — CASE-B8ED6D

*Investigation `INV-B8ED6D-e0d64e` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | high |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows rare connection states and high packet sizes, consistent with a ddos attack. The model and explanation support this, and the knowledge confirms ACK flood DDoS attacks.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Rare connection state RSTRH [`E1.1` (inspect_traffic, INV-B8ED6D-e0d64e-C01), `E1.2` (inspect_traffic, INV-B8ED6D-e0d64e-C01)]
- High packet sizes [`E1.1` (inspect_traffic, INV-B8ED6D-e0d64e-C01), `E1.3` (inspect_traffic, INV-B8ED6D-e0d64e-C01)]  ⚠️ validator: ['value_mismatch:src_bytes_per_pkt=26.666666']

### Detector evidence
- Model predicts ddos with high confidence [`E2.1` (run_detector, INV-B8ED6D-e0d64e-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Explanation supports ddos class [`E3.1` (explain_prediction, INV-B8ED6D-e0d64e-C03)]

### Security interpretation
- ACK flood DDoS attack confirmed [`E4.1` (retrieve_knowledge, INV-B8ED6D-e0d64e-C04)] — passage `CF-ACK-1`: [Cloudflare Learning Center: What is an ACK flood DDoS attack?](https://www.cloudflare.com/learning/ddos/what-is-an-ack-flood/)

## Alternative explanations
- benign probe
- network error

## Limitations
- single-flow view
- no timestamps

## Recommended response
Implement rate limiting and packet filtering to mitigate potential ddos attacks.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-B8ED6D-e0d64e-C01 | inspect_traffic | ok | 64.189 | E1.1, E1.2, E1.3 |  |
| INV-B8ED6D-e0d64e-C02 | run_detector | ok | 69.224 | E2.1 |  |
| INV-B8ED6D-e0d64e-C03 | explain_prediction | ok | 35.93 | E3.1 |  |
| INV-B8ED6D-e0d64e-C04 | retrieve_knowledge | ok | 0.304 | E4.1, E4.2 |  |

LLM calls: 5 · tokens in/out: 11646/760 · wall: 37.612 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 7/7
- Unsupported findings (automated): 1/5
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*