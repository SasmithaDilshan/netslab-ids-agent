# Incident Report — CASE-69C755

*Investigation `INV-69C755-d4bdc3` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | high |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic exhibits rare connection states and low byte counts, consistent with a Slowloris DDoS attack.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Rare connection state RSTRH [`E1.1` (inspect_traffic, INV-69C755-d4bdc3-C01)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Detector evidence
- High confidence in 'ddos' class [`E2.1` (run_detector, INV-69C755-d4bdc3-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Supports 'ddos' class with significant contributions [`E3.1` (explain_prediction, INV-69C755-d4bdc3-C03)]

### Security interpretation
- Consistent with Slowloris DDoS attack [`E4.2` (retrieve_knowledge, INV-69C755-d4bdc3-C04)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

## Alternative explanations
- Benign network traffic
- Other DDoS attack types

## Limitations
- Single-flow view
- No timestamps

## Recommended response
Implement per-IP connection limits and timeouts to mitigate potential DDoS attacks.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-69C755-d4bdc3-C01 | inspect_traffic | ok | 50.014 | E1.1, E1.2, E1.3 |  |
| INV-69C755-d4bdc3-C02 | run_detector | ok | 57.094 | E2.1 |  |
| INV-69C755-d4bdc3-C03 | explain_prediction | ok | 20.474 | E3.1 |  |
| INV-69C755-d4bdc3-C04 | retrieve_knowledge | ok | 0.379 | E4.1, E4.2, E4.3 |  |

LLM calls: 5 · tokens in/out: 16825/802 · wall: 47.032 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 4/4
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*