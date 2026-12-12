# Incident Report — CASE-20F2F7

*Investigation `INV-20F2F7-bae684` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | low |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows characteristics of a potential DoS attack, particularly a slowloris attack, but the model's prediction is weak, and the traffic is not as typical as expected. Further review is recommended.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows high 'files_total_bytes' and long duration, consistent with a slowloris attack. [`E1.1` (inspect_traffic, INV-20F2F7-bae684-C01), `E1.2` (inspect_traffic, INV-20F2F7-bae684-C01), `E4.1` (retrieve_knowledge, INV-20F2F7-bae684-C04)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)
- The traffic is consistent with normal DNS queries, as observed in the benign reference. [`E1.2` (inspect_traffic, INV-20F2F7-bae684-C01)]

### Detector evidence
- The model predicts 'ddos' with a high confidence score, but the margin is weak. [`E2.1` (run_detector, INV-20F2F7-bae684-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The 'conn_state' and 'pkt_ratio_dst_src' features oppose the 'ddos' class, suggesting the traffic is not as typical of a DoS attack. [`E3.1` (explain_prediction, INV-20F2F7-bae684-C03)]

### Security interpretation
- The 'files_total_bytes' and 'duration' are typical of slowloris attacks, as described in the Cloudflare documentation. [`E4.1` (retrieve_knowledge, INV-20F2F7-bae684-C04)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

## Alternative explanations
- The traffic could be a benign DNS query with unusual characteristics.
- The model's prediction could be influenced by other factors not present in this single flow.

## Limitations
- The model's prediction is weak with a margin of 0.465639.
- The traffic is a single flow, which may not fully represent the attack pattern.

## Recommended response
Monitor the traffic and perform a detailed analysis to confirm the nature of the traffic.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-20F2F7-bae684-C01 | inspect_traffic | ok | 42.46 | E1.1, E1.2, E1.3 |  |
| INV-20F2F7-bae684-C02 | run_detector | ok | 62.6 | E2.1 |  |
| INV-20F2F7-bae684-C03 | explain_prediction | ok | 39.543 | E3.1 |  |
| INV-20F2F7-bae684-C04 | retrieve_knowledge | ok | 1.181 | E4.1, E4.2, E4.3 |  |

LLM calls: 6 · tokens in/out: 22188/1576 · wall: 78.544 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 7/7
- Unsupported findings (automated): 0/5
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*