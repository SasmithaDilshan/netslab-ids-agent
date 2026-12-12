# Incident Report — CASE-C2F106

*Investigation `INV-C2F106-cb2935` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | web |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows HTTP requests with errors and file transfers, consistent with a web attack as predicted by the model and supported by the knowledge passages.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- HTTP requests with errors and file transfers observed. [`E1.1` (inspect_traffic, INV-C2F106-cb2935-C01), `E1.2` (inspect_traffic, INV-C2F106-cb2935-C01), `E1.3` (inspect_traffic, INV-C2F106-cb2935-C01)] — passage `T1190-1`: [MITRE ATT&CK T1190 Exploit Public-Facing Application](https://attack.mitre.org/techniques/T1190/) — passage `T1499.002-1`: [MITRE ATT&CK T1499.002 Endpoint Denial of Service: Service Exhaustion Flood](https://attack.mitre.org/techniques/T1499/002/)

### Detector evidence
- Model predicts 'web' attack with high confidence. [`E2.1` (run_detector, INV-C2F106-cb2935-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Model supports 'web' class with HTTP status errors and file transfers. [`E3.1` (explain_prediction, INV-C2F106-cb2935-C03)]

### Security interpretation
- Knowledge passages describe similar behaviors. [`E4.1` (retrieve_knowledge, INV-C2F106-cb2935-C04), `E4.2` (retrieve_knowledge, INV-C2F106-cb2935-C04)] — passage `T1190-1`: [MITRE ATT&CK T1190 Exploit Public-Facing Application](https://attack.mitre.org/techniques/T1190/) — passage `T1499.002-1`: [MITRE ATT&CK T1499.002 Endpoint Denial of Service: Service Exhaustion Flood](https://attack.mitre.org/techniques/T1499/002/)

## Alternative explanations

## Limitations

## Recommended response
Implement rate limiting and web application firewall (WAF) to mitigate potential web attacks.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-C2F106-cb2935-C01 | inspect_traffic | ok | 65.576 | E1.1, E1.2, E1.3 |  |
| INV-C2F106-cb2935-C02 | run_detector | ok | 39.75 | E2.1 |  |
| INV-C2F106-cb2935-C03 | explain_prediction | ok | 40.764 | E3.1 |  |
| INV-C2F106-cb2935-C04 | retrieve_knowledge | ok | 0.394 | E4.1, E4.2 |  |

LLM calls: 5 · tokens in/out: 11664/716 · wall: 35.924 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 7/7
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*