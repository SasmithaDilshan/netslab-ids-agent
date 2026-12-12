# Incident Report — DEV-C096A0

*Investigation `INV-C096A0-b4500b` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | web |
| Severity | low |
| Confidence in assessment | medium |
| Human review recommended | False |

## Summary
The traffic shows typical HTTP GET requests, but the presence of a rare HTTP status error and the 'SF' connection state are unusual. The model is strongly supporting the 'web' class, and the knowledge suggests potential DDoS attacks.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The HTTP status error is rare in benign traffic. [`E1.2` (inspect_traffic, INV-C096A0-b4500b-C01)]

### Detector evidence
- The model predicts 'web' with high confidence. [`E2.1` (run_detector, INV-C096A0-b4500b-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The HTTP status error and 'SF' connection state support the 'web' class prediction. [`E3.1` (explain_prediction, INV-C096A0-b4500b-C03)]

### Security interpretation
- The 'SF' connection state is normal, but could be used in DDoS attacks. [`E4.1` (retrieve_knowledge, INV-C096A0-b4500b-C04)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)
- The slowloris DDoS attack and service exhaustion flood could explain the unusual patterns. [`E4.2` (retrieve_knowledge, INV-C096A0-b4500b-C04), `E4.3` (retrieve_knowledge, INV-C096A0-b4500b-C04)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/) — passage `T1499.002-1`: [MITRE ATT&CK T1499.002 Endpoint Denial of Service: Service Exhaustion Flood](https://attack.mitre.org/techniques/T1499/002/)

## Alternative explanations
- Benign HTTP traffic with a rare HTTP status error.
- A slowloris DDoS attack using the 'SF' connection state.

## Limitations
- The traffic shows some unusual patterns, such as the rare HTTP status error and the 'SF' connection state.
- The model is very confident, but the traffic could be benign with a rare error.

## Recommended response
Monitor the traffic and consider implementing per-IP connection limits and timeouts to mitigate potential DDoS attacks.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-C096A0-b4500b-C01 | inspect_traffic | ok | 152.452 | E1.1, E1.2, E1.3 |  |
| INV-C096A0-b4500b-C02 | run_detector | ok | 47.86 | E2.1 |  |
| INV-C096A0-b4500b-C03 | explain_prediction | ok | 52.801 | E3.1 |  |
| INV-C096A0-b4500b-C04 | retrieve_knowledge | ok | 0.735 | E4.1, E4.2, E4.3 |  |

LLM calls: 6 · tokens in/out: 22433/1556 · wall: 80.731 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 6/6
- Unsupported findings (automated): 0/5
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*