# Incident Report — CASE-933CC8

*Investigation `INV-933CC8-c3653a` · run `diagnostic:explain_prediction` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | bruteforce |
| Severity | low |
| Confidence in assessment | medium |
| Human review recommended | False |

## Summary
The traffic shows a single connection attempt rejected with minimal packet exchange, consistent with a Slowloris DDoS attack. The detector predicts 'bruteforce' with high confidence.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Connection attempt rejected with minimal packet exchange. [`E1.1` (inspect_traffic, INV-933CC8-c3653a-C01), `E1.2` (inspect_traffic, INV-933CC8-c3653a-C01), `E1.3` (inspect_traffic, INV-933CC8-c3653a-C01)]

### Detector evidence
- Detector predicts 'bruteforce' with high confidence. [`E2.1` (run_detector, INV-933CC8-c3653a-C02)]

### Security interpretation
- Connection attempt rejected with minimal packet exchange is consistent with a Slowloris DDoS attack. [`E4.3` (retrieve_knowledge, INV-933CC8-c3653a-C04)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

## Alternative explanations
- Probing or scanning activity
- Benign network testing

## Limitations
- Explanation of prediction unavailable
- Single flow view

## Recommended response
Monitor the network for similar activities and consider implementing per-IP connection limits and timeouts as a mitigation.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-933CC8-c3653a-C01 | inspect_traffic | ok | 23.181 | E1.1, E1.2, E1.3 |  |
| INV-933CC8-c3653a-C02 | run_detector | ok | 57.83 | E2.1 |  |
| INV-933CC8-c3653a-C03 | explain_prediction | unavailable | 0.0 |  |  |
| INV-933CC8-c3653a-C04 | retrieve_knowledge | ok | 0.882 | E4.1, E4.2, E4.3 |  |

LLM calls: 6 · tokens in/out: 20295/987 · wall: 53.907 s

## Validation
- Required tools complete: **False** ['explain_prediction']
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/3
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*