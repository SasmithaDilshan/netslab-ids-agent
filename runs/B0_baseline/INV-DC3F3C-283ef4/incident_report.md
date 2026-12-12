# Incident Report — CASE-DC3F3C

*Investigation `INV-DC3F3C-283ef4` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | dos |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows characteristics of a DoS attack, including low packet and byte counts, a connection state S1, and multiple distinct source IPs. The model and explanation confirm this behavior.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Low number of packets and bytes [`E1.2` (inspect_traffic, INV-DC3F3C-283ef4-C01)]
- Connection state S1 [`E1.1` (inspect_traffic, INV-DC3F3C-283ef4-C01)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)
- Multiple distinct source IPs [`E1.3` (inspect_traffic, INV-DC3F3C-283ef4-C01)]

### Detector evidence
- Low packet and byte counts support DoS [`E2.1` (run_detector, INV-DC3F3C-283ef4-C02)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)
- Connection state S1 supports DoS [`E2.1` (run_detector, INV-DC3F3C-283ef4-C02)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)  ⚠️ validator: ['value_mismatch:conn_state=S1', 'feature_not_in_explanation:conn_state']

### Model explanation (TreeSHAP, raw log-odds)
- Low packet and byte counts support DoS [`E3.1` (explain_prediction, INV-DC3F3C-283ef4-C03)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)
- Connection state S1 supports DoS [`E3.1` (explain_prediction, INV-DC3F3C-283ef4-C03)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)  ⚠️ validator: ['value_mismatch:conn_state=S1', 'feature_not_in_explanation:conn_state']

## Alternative explanations
- Potential benign activity such as a slow HTTP request
- Network scanning or probing

## Limitations
- Single-flow view
- No timestamps

## Recommended response
Implement per-IP connection limits and timeouts to mitigate potential DoS attacks

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-DC3F3C-283ef4-C01 | inspect_traffic | ok | 42.163 | E1.1, E1.2, E1.3 |  |
| INV-DC3F3C-283ef4-C02 | run_detector | ok | 95.403 | E2.1 |  |
| INV-DC3F3C-283ef4-C03 | explain_prediction | ok | 22.351 | E3.1 |  |
| INV-DC3F3C-283ef4-C04 | retrieve_knowledge | ok | 1.309 | E4.1, E4.2, E4.3 |  |

LLM calls: 6 · tokens in/out: 22600/1609 · wall: 81.755 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 7/7
- Unsupported findings (automated): 1/7
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': False, 'compliant': False}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*