# Incident Report — CASE-69C755

*Investigation `INV-69C755-eb6515` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | high |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows rare connection states and low byte counts, consistent with a DDoS attack, specifically a Slowloris variant.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Rare connection state RSTRH [`E1.1` (inspect_traffic, INV-69C755-eb6515-C01), `E5.1` (inspect_traffic, INV-69C755-eb6515-C05)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)
- Low byte counts [`E1.2` (inspect_traffic, INV-69C755-eb6515-C01), `E5.2` (inspect_traffic, INV-69C755-eb6515-C05)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

### Detector evidence
- Model predicts ddos with high confidence [`E2.1` (run_detector, INV-69C755-eb6515-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Explanation supports ddos [`E3.1` (explain_prediction, INV-69C755-eb6515-C03)]

### Security interpretation
- Knowledge confirms DDoS pattern [`E4.1` (retrieve_knowledge, INV-69C755-eb6515-C04), `E4.2` (retrieve_knowledge, INV-69C755-eb6515-C04), `E4.3` (retrieve_knowledge, INV-69C755-eb6515-C04)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/) — passage `ZEEK-LOG-1`: [Zeek documentation: conn.log](https://docs.zeek.org/en/master/logs/conn.html)

## Alternative explanations
- benign network noise
- network testing

## Limitations

## Recommended response
Implement DDoS mitigation strategies such as rate limiting and connection timeouts.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-69C755-eb6515-C01 | inspect_traffic | ok | 69.802 | E1.1, E1.2, E1.3 |  |
| INV-69C755-eb6515-C02 | run_detector | ok | 100.496 | E2.1 |  |
| INV-69C755-eb6515-C03 | explain_prediction | ok | 21.838 | E3.1 |  |
| INV-69C755-eb6515-C04 | retrieve_knowledge | ok | 0.664 | E4.1, E4.2, E4.3 |  |
| INV-69C755-eb6515-C05 | inspect_traffic | ok | 5.103 | E5.1, E5.2 |  |

LLM calls: 6 · tokens in/out: 22987/1051 · wall: 63.294 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 9/9
- Unsupported findings (automated): 0/5
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*