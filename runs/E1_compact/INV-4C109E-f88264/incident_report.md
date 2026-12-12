# Incident Report — CASE-4C109E

*Investigation `INV-4C109E-f88264` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows characteristics of a Slowloris DDoS attack, supported by the model and knowledge retrieved.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Short-lived TCP connection with SYN and SYN-ACK exchanges. [`E1.1` (inspect_traffic, INV-4C109E-f88264-C01)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/) — passage `ZEEK-CONN-4`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Detector evidence
- High confidence from the model that this is a DDoS attack. [`E2.1` (run_detector, INV-4C109E-f88264-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Connection state supports DDoS class. [`E3.1` (explain_prediction, INV-4C109E-f88264-C03)]

### Security interpretation
- Slowloris attack pattern confirmed by knowledge. [`E4.1` (retrieve_knowledge, INV-4C109E-f88264-C04), `E4.2` (retrieve_knowledge, INV-4C109E-f88264-C04)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/) — passage `ZEEK-CONN-4`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

## Alternative explanations
- Benign HTTP request
- Other low-bandwidth attack

## Limitations
- Single-flow view
- Short-lived connection contradicts typical DDoS behavior

## Recommended response
Implement DDoS mitigation measures

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-4C109E-f88264-C01 | inspect_traffic | ok | 65.11 | E1.1, E1.2, E1.3 |  |
| INV-4C109E-f88264-C02 | run_detector | ok | 32.374 | E2.1 |  |
| INV-4C109E-f88264-C03 | explain_prediction | ok | 23.938 | E3.1 |  |
| INV-4C109E-f88264-C04 | retrieve_knowledge | ok | 0.437 | E4.1, E4.2 |  |

LLM calls: 6 · tokens in/out: 15514/1271 · wall: 57.71 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*