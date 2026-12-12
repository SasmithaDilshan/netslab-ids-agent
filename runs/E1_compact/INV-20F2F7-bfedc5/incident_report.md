# Incident Report — CASE-20F2F7

*Investigation `INV-20F2F7-bfedc5` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | low |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows typical DNS query behavior, but the model predicts a DDoS attack with strong confidence. The long duration and high data transfer could be benign or indicative of a Slowloris attack.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic is using DNS queries with normal connection states and packet counts. [`E1.1` (inspect_traffic, INV-20F2F7-bfedc5-C01), `E1.2` (inspect_traffic, INV-20F2F7-bfedc5-C01), `E1.3` (inspect_traffic, INV-20F2F7-bfedc5-C01)]

### Detector evidence
- The model predicts 'ddos' with a high score of 0.667 and a strong margin. [`E2.1` (run_detector, INV-20F2F7-bfedc5-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The model supports the 'ddos' class based on high data transfer and long duration. [`E3.1` (explain_prediction, INV-20F2F7-bfedc5-C03)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)  ⚠️ validator: ['value_mismatch:files_total_bytes=3750.0']

### Security interpretation
- Long-lived connections with high data transfer could indicate a Slowloris DDoS attack. [`E4.1` (retrieve_knowledge, INV-20F2F7-bfedc5-C04)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

## Alternative explanations
- Benign DNS query behavior
- Slowloris DDoS attack

## Limitations
- Single-flow view
- No timestamps

## Recommended response
Monitor the network for similar patterns and consider human review

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-20F2F7-bfedc5-C01 | inspect_traffic | ok | 40.793 | E1.1, E1.2, E1.3 |  |
| INV-20F2F7-bfedc5-C02 | run_detector | ok | 54.449 | E2.1 |  |
| INV-20F2F7-bfedc5-C03 | explain_prediction | ok | 20.095 | E3.1 |  |
| INV-20F2F7-bfedc5-C04 | retrieve_knowledge | ok | 1.073 | E4.1, E4.2 |  |

LLM calls: 6 · tokens in/out: 15270/1295 · wall: 58.206 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 6/6
- Unsupported findings (automated): 1/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*