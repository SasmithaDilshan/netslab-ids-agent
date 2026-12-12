# Incident Report — CASE-C2F106

*Investigation `INV-C2F106-791a2e` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | web |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows typical web request patterns with a low HTTP status error, supporting a 'web' attack. The detector is very confident, and the knowledge retrieved aligns with a slowloris DoS attack.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The HTTP status error is rare in benign traffic. [`E1.2` (inspect_traffic, INV-C2F106-791a2e-C01)] — passage `T1498.001-2`: [MITRE ATT&CK T1498.001 Network Denial of Service: Direct Network Flood](https://attack.mitre.org/techniques/T1498/001/)
- The traffic shows low packet counts and a single source IP with 5 distinct source IPs. [`E1.1` (inspect_traffic, INV-C2F106-791a2e-C01), `E1.2` (inspect_traffic, INV-C2F106-791a2e-C01), `E1.3` (inspect_traffic, INV-C2F106-791a2e-C01)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

### Detector evidence
- The model is very confident in the 'web' class prediction. [`E2.1` (run_detector, INV-C2F106-791a2e-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The HTTP status error and low packet counts support a slowloris DoS attack. [`E3.1` (explain_prediction, INV-C2F106-791a2e-C03)] — passage `T1498.001-2`: [MITRE ATT&CK T1498.001 Network Denial of Service: Direct Network Flood](https://attack.mitre.org/techniques/T1498/001/) — passage `T1498.001-3`: [MITRE ATT&CK T1498.001 Network Denial of Service: Direct Network Flood](https://attack.mitre.org/techniques/T1498/001/)

### Security interpretation
- The traffic shows typical web request patterns. [`E4.1` (retrieve_knowledge, INV-C2F106-791a2e-C04)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

## Alternative explanations
- Benign HTTP request with a rare error code
- Network scan or probe

## Limitations
- Single-flow view
- No timestamps

## Recommended response
Implement per-IP connection limits and timeouts to mitigate potential DoS attacks.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-C2F106-791a2e-C01 | inspect_traffic | ok | 149.172 | E1.1, E1.2, E1.3 |  |
| INV-C2F106-791a2e-C02 | run_detector | ok | 115.643 | E2.1 |  |
| INV-C2F106-791a2e-C03 | explain_prediction | ok | 25.405 | E3.1 |  |
| INV-C2F106-791a2e-C04 | retrieve_knowledge | ok | 0.671 | E4.1, E4.2, E4.3 |  |

LLM calls: 5 · tokens in/out: 16939/971 · wall: 53.06 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 7/7
- Unsupported findings (automated): 0/5
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*