# Incident Report — CASE-FAAA35

*Investigation `INV-FAAA35-89db53` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | bruteforce |
| Severity | low |
| Confidence in assessment | medium |
| Human review recommended | True |

## Summary
The traffic shows characteristics of a slowloris DDoS attack, but the model's prediction is uncertain.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows long-lived HTTP connections with retransmissions and high byte counts per packet. [`E1.1` (inspect_traffic, INV-FAAA35-89db53-C01), `E1.2` (inspect_traffic, INV-FAAA35-89db53-C01), `E1.3` (inspect_traffic, INV-FAAA35-89db53-C01)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/) — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Detector evidence
- The model predicts 'bruteforce' with a moderate score. [`E2.1` (run_detector, INV-FAAA35-89db53-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The model supports the 'bruteforce' class with features like high byte count per packet and retransmission. [`E3.1` (explain_prediction, INV-FAAA35-89db53-C03)]

### Security interpretation
- The traffic shows characteristics of a slowloris DDoS attack as described in the Cloudflare Learning Center. [`E4.1` (retrieve_knowledge, INV-FAAA35-89db53-C04)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

## Alternative explanations
- benign HTTP traffic
- other types of DDoS attacks

## Limitations
- single-flow view
- small margin in model prediction

## Recommended response
Monitor the network for similar patterns and consider human review if the issue persists.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-FAAA35-89db53-C01 | inspect_traffic | ok | 161.808 | E1.1, E1.2, E1.3 |  |
| INV-FAAA35-89db53-C02 | run_detector | ok | 42.539 | E2.1 |  |
| INV-FAAA35-89db53-C03 | explain_prediction | ok | 28.078 | E3.1 |  |
| INV-FAAA35-89db53-C04 | retrieve_knowledge | ok | 0.449 | E4.1, E4.2 |  |

LLM calls: 6 · tokens in/out: 15464/1198 · wall: 56.687 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 6/6
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*