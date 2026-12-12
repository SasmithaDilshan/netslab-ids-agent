# Incident Report — CASE-3F7EF3

*Investigation `INV-3F7EF3-ac8a31` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | web |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows typical web attack patterns, including HTTP status errors and specific connection states. The model is highly confident in the 'web' class.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- HTTP status error and connection state SF are common in web attacks. [`E1.1` (inspect_traffic, INV-3F7EF3-ac8a31-C01), `E1.2` (inspect_traffic, INV-3F7EF3-ac8a31-C01), `E1.3` (inspect_traffic, INV-3F7EF3-ac8a31-C01)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Detector evidence
- The model is highly confident in the 'web' class. [`E2.1` (run_detector, INV-3F7EF3-ac8a31-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The presence of long-lived connections with few bytes sent could indicate a Slowloris DDoS attack. [`E3.1` (explain_prediction, INV-3F7EF3-ac8a31-C03)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

### Security interpretation
- The traffic shows typical web attack patterns. [`E4.1` (retrieve_knowledge, INV-3F7EF3-ac8a31-C04), `E4.3` (retrieve_knowledge, INV-3F7EF3-ac8a31-C04)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `ZEEK-LOG-1`: [Zeek documentation: conn.log](https://docs.zeek.org/en/master/logs/conn.html)

## Alternative explanations
- Slowloris DDoS attack

## Limitations
- Single-flow view
- No timestamps

## Recommended response
Implement per-IP connection limits and timeouts to mitigate potential Slowloris attacks.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-3F7EF3-ac8a31-C01 | inspect_traffic | ok | 145.211 | E1.1, E1.2, E1.3 |  |
| INV-3F7EF3-ac8a31-C02 | run_detector | ok | 80.507 | E2.1 |  |
| INV-3F7EF3-ac8a31-C03 | explain_prediction | ok | 21.235 | E3.1 |  |
| INV-3F7EF3-ac8a31-C04 | retrieve_knowledge | ok | 1.518 | E4.1, E4.2, E4.3 |  |

LLM calls: 5 · tokens in/out: 16907/867 · wall: 49.007 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 7/7
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*