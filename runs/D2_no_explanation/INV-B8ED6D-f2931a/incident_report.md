# Incident Report — CASE-B8ED6D

*Investigation `INV-B8ED6D-f2931a` · run `diagnostic:explain_prediction` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows a rare RSTRH connection state and minimal packet count, consistent with a DDoS attack. The detector is very confident in this prediction.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The connection state RSTRH is rare in benign traffic. [`E1.1` (inspect_traffic, INV-B8ED6D-f2931a-C01), `E1.2` (inspect_traffic, INV-B8ED6D-f2931a-C01), `E1.3` (inspect_traffic, INV-B8ED6D-f2931a-C01)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Detector evidence
- The detector is very confident that this is a DDoS attack. [`E2.1` (run_detector, INV-B8ED6D-f2931a-C02)]

### Security interpretation
- The RSTRH connection state is consistent with a DDoS attack. [`E5.1` (retrieve_knowledge, INV-B8ED6D-f2931a-C05)] — passage `T1499.002-1`: [MITRE ATT&CK T1499.002 Endpoint Denial of Service: Service Exhaustion Flood](https://attack.mitre.org/techniques/T1499/002/)

## Alternative explanations
- Benign HTTP traffic with rare connection states.

## Limitations
- Explain_prediction tool unavailable
- Single-flow view
- No timestamps

## Recommended response
Implement mitigation strategies for DDoS attacks.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-B8ED6D-f2931a-C01 | inspect_traffic | ok | 77.955 | E1.1, E1.2, E1.3 |  |
| INV-B8ED6D-f2931a-C02 | run_detector | ok | 32.214 | E2.1 |  |
| INV-B8ED6D-f2931a-C03 | explain_prediction | unavailable | 0.0 |  |  |
| INV-B8ED6D-f2931a-C04 | explain_prediction | unavailable | 0.0 |  |  |
| INV-B8ED6D-f2931a-C05 | retrieve_knowledge | ok | 0.322 | E5.1, E5.2, E5.3 |  |

LLM calls: 7 · tokens in/out: 25157/1255 · wall: 66.622 s

## Validation
- Required tools complete: **False** ['explain_prediction']
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/3
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*