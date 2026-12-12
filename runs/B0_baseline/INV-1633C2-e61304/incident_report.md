# Incident Report — CASE-1633C2

*Investigation `INV-1633C2-e61304` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | low |
| Confidence in assessment | medium |
| Human review recommended | True |

## Summary
The traffic shows characteristics of a slowloris DDoS attack, but the model is weak, and the evidence is conflicting. Further human review is recommended.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- ICMP traffic with low `src_bytes` and `dst_bytes`, rare `dst_port`, and `OTH` connection state [`E1.1` (inspect_traffic, INV-1633C2-e61304-C01), `E1.2` (inspect_traffic, INV-1633C2-e61304-C01), `E1.3` (inspect_traffic, INV-1633C2-e61304-C01)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/) — passage `ZEEK-LOG-1`: [Zeek documentation: conn.log](https://docs.zeek.org/en/master/logs/conn.html) — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Detector evidence
- Model predicts 'probe' with low confidence [`E2.1` (run_detector, INV-1633C2-e61304-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Explanation supports 'probe' with `dst_port` and `duration` [`E3.1` (explain_prediction, INV-1633C2-e61304-C03)]
- Explanation opposes 'probe' with `src_ip_bytes` [`E3.1` (explain_prediction, INV-1633C2-e61304-C03)]

### Security interpretation
- Knowledge supports 'probe' as a slowloris DDoS attack [`E5.1` (retrieve_knowledge, INV-1633C2-e61304-C05), `E5.2` (retrieve_knowledge, INV-1633C2-e61304-C05), `E5.3` (retrieve_knowledge, INV-1633C2-e61304-C05)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/) — passage `ZEEK-LOG-1`: [Zeek documentation: conn.log](https://docs.zeek.org/en/master/logs/conn.html) — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

## Alternative explanations
- Benign traffic
- Slowloris DDoS attack

## Limitations
- Weak model confidence
- Conflicting evidence

## Recommended response
Monitor the traffic and perform a human review

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-1633C2-e61304-C01 | inspect_traffic | ok | 101.092 | E1.1, E1.2, E1.3 |  |
| INV-1633C2-e61304-C02 | run_detector | ok | 48.87 | E2.1 |  |
| INV-1633C2-e61304-C03 | explain_prediction | ok | 23.069 | E3.1 |  |
| INV-1633C2-e61304-C04 | explain_prediction | ok | 24.158 | E4.1 |  |
| INV-1633C2-e61304-C05 | retrieve_knowledge | ok | 1.878 | E5.1, E5.2, E5.3 |  |

LLM calls: 7 · tokens in/out: 27151/1591 · wall: 88.712 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 9/9
- Unsupported findings (automated): 0/5
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': True, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*