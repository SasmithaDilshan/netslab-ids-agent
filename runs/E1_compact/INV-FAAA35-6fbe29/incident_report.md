# Incident Report — CASE-FAAA35

*Investigation `INV-FAAA35-6fbe29` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | low |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows characteristics of a Slowloris DDoS attack, but the model's weak margin and the possibility of benign activity make the decision uncertain.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows a rare history: ShADTadtfFR, with many retransmissions and a FIN packet. [`E1.1` (inspect_traffic, INV-FAAA35-6fbe29-C01), `E1.2` (inspect_traffic, INV-FAAA35-6fbe29-C01)] — passage `ZEEK-CONN-4`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Detector evidence
- The model predicts 'bruteforce' with a high score, but the margin to the second class is only 0.13. [`E2.1` (run_detector, INV-FAAA35-6fbe29-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The model supports the 'bruteforce' class with features like high byte count per packet and retransmission. [`E3.1` (explain_prediction, INV-FAAA35-6fbe29-C03)]

### Security interpretation
- The traffic could be benign activity, as the model's margin is weak. [`E4.1` (retrieve_knowledge, INV-FAAA35-6fbe29-C04), `E4.2` (retrieve_knowledge, INV-FAAA35-6fbe29-C04)] — passage `ZEEK-CONN-4`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

## Alternative explanations
- Benign HTTP activity with a rare history.
- A Slowloris DDoS attack with a weak model prediction.

## Limitations
- The model's weak margin indicates uncertainty.
- The traffic could be benign activity.

## Recommended response
Monitor the traffic and consider human review.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-FAAA35-6fbe29-C01 | inspect_traffic | ok | 65.792 | E1.1, E1.2, E1.3 |  |
| INV-FAAA35-6fbe29-C02 | run_detector | ok | 85.005 | E2.1 |  |
| INV-FAAA35-6fbe29-C03 | explain_prediction | ok | 19.07 | E3.1 |  |
| INV-FAAA35-6fbe29-C04 | retrieve_knowledge | ok | 0.468 | E4.1, E4.2 |  |

LLM calls: 6 · tokens in/out: 15646/1390 · wall: 63.004 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 6/6
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*