# Incident Report — CASE-C2F106

*Investigation `INV-C2F106-521fc2` · run `diagnostic:explain_prediction` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | web |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The case is flagged as a web attack with high confidence by the detector, supported by rare fields in benign flows. The traffic shows typical HTTP request patterns, and the passage about slowloris DDoS attacks suggests this could be a DoS attack.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The 'http_status_error' and 'files_total_bytes' fields are rare in benign flows. [`E1.2` (inspect_traffic, INV-C2F106-521fc2-C01)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)
- The traffic shows typical HTTP request patterns. [`E1.1` (inspect_traffic, INV-C2F106-521fc2-C01)]

### Detector evidence
- The detector predicts 'web' with high confidence. [`E2.1` (run_detector, INV-C2F106-521fc2-C02)]

### Security interpretation
- The passage about slowloris DDoS attacks suggests this could be a DoS attack. [`E4.1` (retrieve_knowledge, INV-C2F106-521fc2-C04)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

## Alternative explanations
- Benign HTTP request with rare fields
- Slowloris DDoS attack

## Limitations
- Explain_prediction tool unavailable
- Traffic shows typical HTTP request patterns

## Recommended response
Implement per-IP connection limits and timeouts to mitigate potential DoS attacks.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-C2F106-521fc2-C01 | inspect_traffic | ok | 65.712 | E1.1, E1.2, E1.3 |  |
| INV-C2F106-521fc2-C02 | run_detector | ok | 47.824 | E2.1 |  |
| INV-C2F106-521fc2-C03 | explain_prediction | unavailable | 0.0 |  |  |
| INV-C2F106-521fc2-C04 | retrieve_knowledge | ok | 1.26 | E4.1, E4.2, E4.3 |  |

LLM calls: 6 · tokens in/out: 21086/1248 · wall: 64.217 s

## Validation
- Required tools complete: **False** ['explain_prediction']
- Evidence references resolved: 4/4
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*