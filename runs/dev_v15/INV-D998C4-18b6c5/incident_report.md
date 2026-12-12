# Incident Report — DEV-D998C4

*Investigation `INV-D998C4-18b6c5` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The model is very confident that this is a DDoS attack, with a high score and large margin. The traffic shows a connection established and terminated (S1 state), which supports the DDoS class. The traffic does not match typical DDoS patterns, but the model's prediction is strong.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows a connection established and terminated (S1 state). [`E1.1` (inspect_traffic, INV-D998C4-18b6c5-C01), `E1.2` (inspect_traffic, INV-D998C4-18b6c5-C01)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Detector evidence
- The model is very confident that this is a DDoS attack. [`E2.1` (run_detector, INV-D998C4-18b6c5-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The connection state and other features support the DDoS class. [`E3.1` (explain_prediction, INV-D998C4-18b6c5-C03)]

### Security interpretation
- The traffic does not match typical DDoS patterns. [`E4.2` (retrieve_knowledge, INV-D998C4-18b6c5-C04)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

## Alternative explanations
- Benign network activity
- Slowloris DDoS attack
- Network service discovery

## Limitations
- Single-flow view
- Traffic does not match typical DDoS patterns

## Recommended response
Implement DDoS mitigation strategies and monitor the network for similar activity.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-D998C4-18b6c5-C01 | inspect_traffic | ok | 266.422 | E1.1, E1.2, E1.3 |  |
| INV-D998C4-18b6c5-C02 | run_detector | ok | 58.664 | E2.1 |  |
| INV-D998C4-18b6c5-C03 | explain_prediction | ok | 30.921 | E3.1 |  |
| INV-D998C4-18b6c5-C04 | retrieve_knowledge | ok | 0.754 | E4.1, E4.2, E4.3 |  |

LLM calls: 6 · tokens in/out: 22029/1287 · wall: 67.186 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*