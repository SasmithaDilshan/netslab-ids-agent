# Incident Report — CASE-1633C2

*Investigation `INV-1633C2-cf21db` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | probe |
| Severity | low |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows characteristics of a slowloris DDoS attack, but the model's confidence is weak, and the evidence is conflicting.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- ICMP traffic with unusual connection state and low duration [`E1.1` (inspect_traffic, INV-1633C2-cf21db-C01), `E1.2` (inspect_traffic, INV-1633C2-cf21db-C01), `E1.3` (inspect_traffic, INV-1633C2-cf21db-C01)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/) — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Detector evidence
- High probability of 'probe' class from the model [`E2.1` (run_detector, INV-1633C2-cf21db-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Supports: 'dst_port' and 'duration' features [`E3.1` (explain_prediction, INV-1633C2-cf21db-C03)]
- Opposes: 'src_ip_bytes' and 'src_bytes' features [`E3.1` (explain_prediction, INV-1633C2-cf21db-C03)]

### Security interpretation
- Indicators of slowloris DDoS attack [`E4.1` (retrieve_knowledge, INV-1633C2-cf21db-C04), `E4.2` (retrieve_knowledge, INV-1633C2-cf21db-C04)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/) — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

## Alternative explanations
- Benign network scanning or probing
- False positive due to model's weak confidence

## Limitations
- Weak model confidence (score < 0.6)
- Conflicting evidence from model and observations

## Recommended response
Recommend human review for further analysis

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-1633C2-cf21db-C01 | inspect_traffic | ok | 14.185 | E1.1, E1.2, E1.3 |  |
| INV-1633C2-cf21db-C02 | run_detector | ok | 33.278 | E2.1 |  |
| INV-1633C2-cf21db-C03 | explain_prediction | ok | 28.641 | E3.1 |  |
| INV-1633C2-cf21db-C04 | retrieve_knowledge | ok | 0.276 | E4.1, E4.2 |  |

LLM calls: 6 · tokens in/out: 15733/1245 · wall: 58.006 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 8/8
- Unsupported findings (automated): 0/5
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*