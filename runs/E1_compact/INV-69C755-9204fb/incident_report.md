# Incident Report — CASE-69C755

*Investigation `INV-69C755-9204fb` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | ddos |
| Severity | low |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows rare connection states and low byte counts per packet, which are consistent with a Slowloris DDoS attack. However, the unusual connection history 'Ar' is a conflict, making the decision uncertain.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Rare connection state 'RSTRH' and low byte count per packet [`E1.1` (inspect_traffic, INV-69C755-9204fb-C01), `E1.2` (inspect_traffic, INV-69C755-9204fb-C01), `E1.3` (inspect_traffic, INV-69C755-9204fb-C01)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/) — passage `ZEEK-CONN-4`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)
- Connection history 'Ar' is unusual [`E1.2` (inspect_traffic, INV-69C755-9204fb-C01)]

### Detector evidence
- High margin supports 'ddos' class [`E2.1` (run_detector, INV-69C755-9204fb-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Connection state 'RSTRH' supports 'ddos' class [`E3.1` (explain_prediction, INV-69C755-9204fb-C03)]

### Security interpretation
- Connection history 'Ar' is indicative of Slowloris DDoS attack [`E4.1` (retrieve_knowledge, INV-69C755-9204fb-C04), `E4.2` (retrieve_knowledge, INV-69C755-9204fb-C04)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/) — passage `ZEEK-CONN-4`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

## Alternative explanations
- benign activity with rare connection states
- other types of DDoS attacks

## Limitations
- unusual connection history 'Ar' is a conflict
- single-flow view
- no timestamps in dataset

## Recommended response
Monitor the network for similar patterns and consider human review

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-69C755-9204fb-C01 | inspect_traffic | ok | 67.799 | E1.1, E1.2, E1.3 |  |
| INV-69C755-9204fb-C02 | run_detector | ok | 52.085 | E2.1 |  |
| INV-69C755-9204fb-C03 | explain_prediction | ok | 72.857 | E3.1 |  |
| INV-69C755-9204fb-C04 | retrieve_knowledge | ok | 0.348 | E4.1, E4.2 |  |

LLM calls: 6 · tokens in/out: 15767/1432 · wall: 64.743 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 8/8
- Unsupported findings (automated): 0/5
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*