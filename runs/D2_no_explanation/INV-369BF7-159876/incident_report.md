# Incident Report — CASE-369BF7

*Investigation `INV-369BF7-159876` · run `diagnostic:explain_prediction` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | low |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows typical benign behavior, but the model's low confidence and the knowledge about slowloris attacks suggest further human review is necessary.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows typical benign behavior with no fields outside the normal range. [`E1.1` (inspect_traffic, INV-369BF7-159876-C01), `E1.2` (inspect_traffic, INV-369BF7-159876-C01), `E1.3` (inspect_traffic, INV-369BF7-159876-C01)]

### Detector evidence
- The model predicts 'benign' with a low confidence score. [`E2.1` (run_detector, INV-369BF7-159876-C02)]

### Security interpretation
- The traffic could be a slowloris DDoS attack, as indicated by the knowledge about low-and-slow application-layer DoS attacks. [`E4.1` (retrieve_knowledge, INV-369BF7-159876-C04), `E4.2` (retrieve_knowledge, INV-369BF7-159876-C04), `E4.3` (retrieve_knowledge, INV-369BF7-159876-C04)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `T1498.001-3`: [MITRE ATT&CK T1498.001 Network Denial of Service: Direct Network Flood](https://attack.mitre.org/techniques/T1498/001/) — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

## Alternative explanations
- The traffic could be a slowloris DDoS attack, but the model's low confidence makes this uncertain.

## Limitations
- The model's low confidence score indicates insufficient evidence.
- Further human review is recommended.

## Recommended response
Monitor the traffic and perform a manual review.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-369BF7-159876-C01 | inspect_traffic | ok | 83.53 | E1.1, E1.2, E1.3 |  |
| INV-369BF7-159876-C02 | run_detector | ok | 28.81 | E2.1 |  |
| INV-369BF7-159876-C03 | explain_prediction | unavailable | 0.0 |  |  |
| INV-369BF7-159876-C04 | retrieve_knowledge | ok | 0.691 | E4.1, E4.2, E4.3 |  |

LLM calls: 6 · tokens in/out: 20549/1018 · wall: 55.725 s

## Validation
- Required tools complete: **False** ['explain_prediction']
- Evidence references resolved: 7/7
- Unsupported findings (automated): 0/3
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*