# Incident Report — CASE-B8ED6D

*Investigation `INV-B8ED6D-3e0d32` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | high |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows rare connection states and low file sizes, which are characteristic of a DDoS attack, supported by the model and knowledge.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Rare connection states (RSTRH) and low file sizes observed. [`E1.1` (inspect_traffic, INV-B8ED6D-3e0d32-C01), `E1.2` (inspect_traffic, INV-B8ED6D-3e0d32-C01)]

### Detector evidence
- High score and large margin from the model predict 'ddos'. [`E2.1` (run_detector, INV-B8ED6D-3e0d32-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Explanation supports 'ddos' with significant contributions from rare connection states and low file sizes. [`E3.1` (explain_prediction, INV-B8ED6D-3e0d32-C03)]

### Security interpretation
- Knowledge confirms slowloris and ACK flood attacks involve unusual connection states and low file sizes. [`E4.1` (retrieve_knowledge, INV-B8ED6D-3e0d32-C04), `E4.2` (retrieve_knowledge, INV-B8ED6D-3e0d32-C04)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/) — passage `CF-ACK-1`: [Cloudflare Learning Center: What is an ACK flood DDoS attack?](https://www.cloudflare.com/learning/ddos/what-is-an-ack-flood/)

## Alternative explanations

## Limitations

## Recommended response
Implement per-IP connection limits and timeouts to mitigate the DDoS attack.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-B8ED6D-3e0d32-C01 | inspect_traffic | ok | 46.552 | E1.1, E1.2, E1.3 |  |
| INV-B8ED6D-3e0d32-C02 | run_detector | ok | 36.292 | E2.1 |  |
| INV-B8ED6D-3e0d32-C03 | explain_prediction | ok | 20.593 | E3.1 |  |
| INV-B8ED6D-3e0d32-C04 | retrieve_knowledge | ok | 0.621 | E4.1, E4.2 |  |

LLM calls: 5 · tokens in/out: 11785/822 · wall: 41.361 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 6/6
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*