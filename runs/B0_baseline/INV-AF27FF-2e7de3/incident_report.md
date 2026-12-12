# Incident Report — CASE-AF27FF

*Investigation `INV-AF27FF-2e7de3` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | bruteforce |
| Severity | low |
| Confidence in assessment | medium |
| Human review recommended | False |

## Summary
The traffic shows characteristics of a slowloris DDoS attack, with long-lived HTTP connections and few bytes, supported by the model's prediction. However, the traffic does not exhibit typical brute-force behavior.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows long-lived HTTP connections with very few bytes. [`E1.1` (inspect_traffic, INV-AF27FF-2e7de3-C01), `E1.2` (inspect_traffic, INV-AF27FF-2e7de3-C01), `E1.3` (inspect_traffic, INV-AF27FF-2e7de3-C01)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)
- The traffic does not show typical brute-force behavior. [`E1.1` (inspect_traffic, INV-AF27FF-2e7de3-C01), `E1.2` (inspect_traffic, INV-AF27FF-2e7de3-C01), `E1.3` (inspect_traffic, INV-AF27FF-2e7de3-C01)]

### Detector evidence
- The model predicts 'bruteforce' with high confidence. [`E2.1` (run_detector, INV-AF27FF-2e7de3-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The model supports the 'bruteforce' class with strong margin. [`E3.1` (explain_prediction, INV-AF27FF-2e7de3-C03)]

### Security interpretation
- The traffic could be a slowloris DDoS attack. [`E4.1` (retrieve_knowledge, INV-AF27FF-2e7de3-C04)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

## Alternative explanations
- The traffic could be a benign FTP connection with unusual behavior.
- The traffic could be a slowloris DDoS attack.

## Limitations
- The traffic does not show typical brute-force behavior.
- The model's prediction is not strongly supported by the traffic.

## Recommended response
Monitor the traffic and consider further investigation to confirm the nature of the attack.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-AF27FF-2e7de3-C01 | inspect_traffic | ok | 42.768 | E1.1, E1.2, E1.3 |  |
| INV-AF27FF-2e7de3-C02 | run_detector | ok | 27.326 | E2.1 |  |
| INV-AF27FF-2e7de3-C03 | explain_prediction | ok | 46.395 | E3.1 |  |
| INV-AF27FF-2e7de3-C04 | retrieve_knowledge | ok | 0.377 | E4.1, E4.2, E4.3 |  |

LLM calls: 6 · tokens in/out: 22222/1430 · wall: 72.815 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 9/9
- Unsupported findings (automated): 0/5
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*