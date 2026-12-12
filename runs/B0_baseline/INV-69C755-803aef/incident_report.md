# Incident Report — CASE-69C755

*Investigation `INV-69C755-803aef` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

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
- Connection state RSTRH is rare in benign traffic. [`E1.1` (inspect_traffic, INV-69C755-803aef-C01), `E1.2` (inspect_traffic, INV-69C755-803aef-C01)]

### Detector evidence
- Low byte counts and absence of file transfers or HTTP transactions support DDoS attack. [`E2.1` (run_detector, INV-69C755-803aef-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The model supports the 'ddos' class with significant contributions from rare connection states and low byte counts. [`E3.1` (explain_prediction, INV-69C755-803aef-C03)]

### Security interpretation
- The traffic pattern matches Slowloris DDoS attack characteristics. [`E4.1` (retrieve_knowledge, INV-69C755-803aef-C04), `E4.2` (retrieve_knowledge, INV-69C755-803aef-C04), `E4.3` (retrieve_knowledge, INV-69C755-803aef-C04)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/) — passage `ZEEK-LOG-1`: [Zeek documentation: conn.log](https://docs.zeek.org/en/master/logs/conn.html)

## Alternative explanations
- Probes and scans
- OS fingerprinting

## Limitations
- Single-flow view
- No timestamps

## Recommended response
Implement per-IP connection limits and timeouts to mitigate DDoS attacks.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-69C755-803aef-C01 | inspect_traffic | ok | 109.484 | E1.1, E1.2, E1.3 |  |
| INV-69C755-803aef-C02 | run_detector | ok | 98.483 | E2.1 |  |
| INV-69C755-803aef-C03 | explain_prediction | ok | 61.156 | E3.1 |  |
| INV-69C755-803aef-C04 | retrieve_knowledge | ok | 0.456 | E4.1, E4.2, E4.3 |  |

LLM calls: 5 · tokens in/out: 16836/859 · wall: 49.396 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 7/7
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*