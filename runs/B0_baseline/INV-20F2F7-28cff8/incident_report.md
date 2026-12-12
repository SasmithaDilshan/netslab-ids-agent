# Incident Report — CASE-20F2F7

*Investigation `INV-20F2F7-28cff8` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | ddos |
| Severity | low |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows characteristics of a Slowloris DDoS attack, but the conflicting features suggest it could also be benign DNS queries. More evidence is needed to confirm the classification.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The 'files_total_bytes' and 'duration' values are high, consistent with a Slowloris DDoS attack. [`E1.2` (inspect_traffic, INV-20F2F7-28cff8-C01)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)
- The 'duration' is 7.977945 seconds, which is typical of a Slowloris attack. [`E1.2` (inspect_traffic, INV-20F2F7-28cff8-C01)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)
- The 'conn_state' and 'pkt_ratio_dst_src' features oppose the 'ddos' class, suggesting normal DNS behavior. [`E1.2` (inspect_traffic, INV-20F2F7-28cff8-C01), `E3.1` (explain_prediction, INV-20F2F7-28cff8-C03)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Detector evidence
- The model predicts 'ddos' with a high confidence score of 0.667. [`E2.1` (run_detector, INV-20F2F7-28cff8-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The 'files_total_bytes' and 'duration' features support the 'ddos' class, while 'conn_state' and 'pkt_ratio_dst_src' oppose it. [`E3.1` (explain_prediction, INV-20F2F7-28cff8-C03)]

### Security interpretation
- The Zeek documentation states that 'conn_state SF' denotes normal establishment and termination of a connection, which is consistent with the traffic. [`E4.1` (retrieve_knowledge, INV-20F2F7-28cff8-C04)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

## Alternative explanations
- Benign DNS queries with high 'files_total_bytes' and 'duration' due to network conditions or caching.
- A Slowloris DDoS attack with normal DNS behavior.

## Limitations
- The single-flow view may not capture the full context of the attack.
- The model's prediction is high confidence but the conflicting features suggest uncertainty.

## Recommended response
Monitor the network for additional Slowloris-like activity and consider human review of the case.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-20F2F7-28cff8-C01 | inspect_traffic | ok | 95.086 | E1.1, E1.2, E1.3 |  |
| INV-20F2F7-28cff8-C02 | run_detector | ok | 104.814 | E2.1 |  |
| INV-20F2F7-28cff8-C03 | explain_prediction | ok | 25.28 | E3.1 |  |
| INV-20F2F7-28cff8-C04 | retrieve_knowledge | ok | 1.25 | E4.1, E4.2, E4.3 |  |

LLM calls: 6 · tokens in/out: 22498/1863 · wall: 95.659 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 7/7
- Unsupported findings (automated): 0/6
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*