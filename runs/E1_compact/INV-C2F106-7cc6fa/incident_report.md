# Incident Report — CASE-C2F106

*Investigation `INV-C2F106-7cc6fa` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | web |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows HTTP requests with errors and file transfers, which are typical of web attacks. The model and knowledge passages confirm this.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- HTTP requests with errors and file transfers [`E1.1` (inspect_traffic, INV-C2F106-7cc6fa-C01), `E1.2` (inspect_traffic, INV-C2F106-7cc6fa-C01)] — passage `T1190-1`: [MITRE ATT&CK T1190 Exploit Public-Facing Application](https://attack.mitre.org/techniques/T1190/) — passage `T1499.002-1`: [MITRE ATT&CK T1499.002 Endpoint Denial of Service: Service Exhaustion Flood](https://attack.mitre.org/techniques/T1499/002/)

### Detector evidence
- High confidence from the model [`E2.1` (run_detector, INV-C2F106-7cc6fa-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Model supports 'web' class with HTTP status errors and file transfers [`E3.1` (explain_prediction, INV-C2F106-7cc6fa-C03)]

### Security interpretation
- Support from knowledge passages [`E4.1` (retrieve_knowledge, INV-C2F106-7cc6fa-C04), `E4.2` (retrieve_knowledge, INV-C2F106-7cc6fa-C04)] — passage `T1190-1`: [MITRE ATT&CK T1190 Exploit Public-Facing Application](https://attack.mitre.org/techniques/T1190/) — passage `T1499.002-1`: [MITRE ATT&CK T1499.002 Endpoint Denial of Service: Service Exhaustion Flood](https://attack.mitre.org/techniques/T1499/002/)

## Alternative explanations

## Limitations

## Recommended response
Implement rate limiting and web application firewall (WAF) to mitigate potential attacks.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-C2F106-7cc6fa-C01 | inspect_traffic | ok | 44.391 | E1.1, E1.2, E1.3 |  |
| INV-C2F106-7cc6fa-C02 | run_detector | ok | 129.578 | E2.1 |  |
| INV-C2F106-7cc6fa-C03 | explain_prediction | ok | 29.297 | E3.1 |  |
| INV-C2F106-7cc6fa-C04 | retrieve_knowledge | ok | 0.334 | E4.1, E4.2 |  |

LLM calls: 6 · tokens in/out: 15322/1027 · wall: 48.087 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 6/6
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*