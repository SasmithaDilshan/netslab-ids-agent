# Incident Report — CASE-3F7EF3

*Investigation `INV-3F7EF3-4232a9` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | web |
| Severity | medium |
| Confidence in assessment | medium |
| Human review recommended | False |

## Summary
The traffic shows an HTTP request with an error status code, which is rare in benign flows, and the model is very confident this is a web attack. The peer context indicates a high number of connections from different sources, which could suggest a probe or scan.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- HTTP request with error status code [`E1.1` (inspect_traffic, INV-3F7EF3-4232a9-C01), `E1.2` (inspect_traffic, INV-3F7EF3-4232a9-C01)] — passage `T1499.002-1`: [MITRE ATT&CK T1499.002 Endpoint Denial of Service: Service Exhaustion Flood](https://attack.mitre.org/techniques/T1499/002/)
- High number of connections from different sources [`E1.3` (inspect_traffic, INV-3F7EF3-4232a9-C01)] — passage `T1499.002-1`: [MITRE ATT&CK T1499.002 Endpoint Denial of Service: Service Exhaustion Flood](https://attack.mitre.org/techniques/T1499/002/)

### Detector evidence
- Model prediction: web attack [`E2.1` (run_detector, INV-3F7EF3-4232a9-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Supports web attack: HTTP error status code, normal connection state [`E3.1` (explain_prediction, INV-3F7EF3-4232a9-C03)] — passage `T1499.002-1`: [MITRE ATT&CK T1499.002 Endpoint Denial of Service: Service Exhaustion Flood](https://attack.mitre.org/techniques/T1499/002/)

### Security interpretation
- Connection state 'SF' is normal establishment and termination [`E4.2` (retrieve_knowledge, INV-3F7EF3-4232a9-C04)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

## Alternative explanations
- probe or scan

## Limitations
- peer context suggests probe or scan

## Recommended response
Implement rate limiting and monitoring for HTTP requests to the web server.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-3F7EF3-4232a9-C01 | inspect_traffic | ok | 82.746 | E1.1, E1.2, E1.3 |  |
| INV-3F7EF3-4232a9-C02 | run_detector | ok | 29.037 | E2.1 |  |
| INV-3F7EF3-4232a9-C03 | explain_prediction | ok | 21.397 | E3.1 |  |
| INV-3F7EF3-4232a9-C04 | retrieve_knowledge | ok | 0.369 | E4.1, E4.2 |  |

LLM calls: 6 · tokens in/out: 15924/1396 · wall: 62.971 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 6/6
- Unsupported findings (automated): 0/5
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*