# Incident Report — CASE-20F2F7

*Investigation `INV-20F2F7-7744d5` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | high |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows characteristics of a slowloris DDoS attack, including long-lived connections and minimal payload. The model and explanation confirm this behavior.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic has long duration and minimal payload, consistent with slowloris DDoS. [`E1.1` (inspect_traffic, INV-20F2F7-7744d5-C01), `E1.3` (inspect_traffic, INV-20F2F7-7744d5-C01)]

### Detector evidence
- The 'ddos' class is supported by the model and explanation. [`E2.1` (run_detector, INV-20F2F7-7744d5-C02), `E3.1` (explain_prediction, INV-20F2F7-7744d5-C03)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/) — passage `ZEEK-LOG-1`: [Zeek documentation: conn.log](https://docs.zeek.org/en/master/logs/conn.html)

### Model explanation (TreeSHAP, raw log-odds)
- The model supports the 'ddos' class based on long duration and minimal payload. [`E3.1` (explain_prediction, INV-20F2F7-7744d5-C03)]

### Security interpretation
- The traffic matches the behavior described in the slowloris DDoS attack documentation. [`E4.1` (retrieve_knowledge, INV-20F2F7-7744d5-C04), `E4.2` (retrieve_knowledge, INV-20F2F7-7744d5-C04)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/) — passage `ZEEK-LOG-1`: [Zeek documentation: conn.log](https://docs.zeek.org/en/master/logs/conn.html)

## Alternative explanations

## Limitations

## Recommended response
Implement per-IP connection limits and timeouts to mitigate the attack.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-20F2F7-7744d5-C01 | inspect_traffic | ok | 48.997 | E1.1, E1.2, E1.3 |  |
| INV-20F2F7-7744d5-C02 | run_detector | ok | 42.068 | E2.1 |  |
| INV-20F2F7-7744d5-C03 | explain_prediction | ok | 21.601 | E3.1 |  |
| INV-20F2F7-7744d5-C04 | retrieve_knowledge | ok | 1.592 | E4.1, E4.2 |  |

LLM calls: 6 · tokens in/out: 15297/1188 · wall: 55.33 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 7/7
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*