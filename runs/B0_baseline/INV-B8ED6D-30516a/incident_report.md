# Incident Report — CASE-B8ED6D

*Investigation `INV-B8ED6D-30516a` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | high |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows rare connection states and packet patterns consistent with a DDoS attack, supported by the model and confirmed by the knowledge retrieved.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Rare connection state RSTRH [`E1.1` (inspect_traffic, INV-B8ED6D-30516a-C01)]
- High packet rates and low byte counts per packet [`E1.2` (inspect_traffic, INV-B8ED6D-30516a-C01)]

### Detector evidence
- Model predicts 'ddos' with high confidence [`E2.1` (run_detector, INV-B8ED6D-30516a-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Explanation supports 'ddos' class [`E3.1` (explain_prediction, INV-B8ED6D-30516a-C03)]

### Security interpretation
- Traffic consistent with Slowloris DDoS attack [`E4.1` (retrieve_knowledge, INV-B8ED6D-30516a-C04)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

## Alternative explanations
- Probing or scanning activity
- Network noise

## Limitations
- Single-flow view
- No timestamps

## Recommended response
Implement per-IP connection limits and timeouts to mitigate potential DDoS attacks.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-B8ED6D-30516a-C01 | inspect_traffic | ok | 37.117 | E1.1, E1.2, E1.3 |  |
| INV-B8ED6D-30516a-C02 | run_detector | ok | 40.561 | E2.1 |  |
| INV-B8ED6D-30516a-C03 | explain_prediction | ok | 31.369 | E3.1 |  |
| INV-B8ED6D-30516a-C04 | retrieve_knowledge | ok | 0.658 | E4.1, E4.2, E4.3 |  |

LLM calls: 5 · tokens in/out: 16845/834 · wall: 48.906 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/5
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*