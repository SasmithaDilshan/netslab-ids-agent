# Incident Report — CASE-3F7EF3

*Investigation `INV-3F7EF3-0f030f` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | web |
| Severity | medium |
| Confidence in assessment | medium |
| Human review recommended | False |

## Summary
The traffic shows an HTTP request with an error status code, which is rare in benign flows. The model is very confident that this is a 'web' attack, and the explanation supports this. The knowledge retrieved from MITRE ATT&CK T1499.002 further confirms this as a potential web attack.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- HTTP request with error status code is rare in benign flows. [`E1.2` (inspect_traffic, INV-3F7EF3-0f030f-C01)]

### Detector evidence
- The model is very confident that this is a 'web' attack. [`E2.1` (run_detector, INV-3F7EF3-0f030f-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The presence of an HTTP error status code supports the 'web' class. [`E3.1` (explain_prediction, INV-3F7EF3-0f030f-C03)]

### Security interpretation
- The traffic aligns with the description of an HTTP flood in MITRE ATT&CK T1499.002. [`E4.1` (retrieve_knowledge, INV-3F7EF3-0f030f-C04)] — passage `T1499.002-1`: [MITRE ATT&CK T1499.002 Endpoint Denial of Service: Service Exhaustion Flood](https://attack.mitre.org/techniques/T1499/002/)

## Alternative explanations
- Benign probe or scan with a high number of connections from different sources.

## Limitations
- Peer context suggests a high number of connections from different sources, which could indicate a benign probe or scan.

## Recommended response
Monitor the traffic and consider rate limiting or blocking the source IP addresses if the behavior persists.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-3F7EF3-0f030f-C01 | inspect_traffic | ok | 66.539 | E1.1, E1.2, E1.3 |  |
| INV-3F7EF3-0f030f-C02 | run_detector | ok | 53.689 | E2.1 |  |
| INV-3F7EF3-0f030f-C03 | explain_prediction | ok | 37.992 | E3.1 |  |
| INV-3F7EF3-0f030f-C04 | retrieve_knowledge | ok | 0.682 | E4.1, E4.2 |  |

LLM calls: 6 · tokens in/out: 15907/1375 · wall: 63.699 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 4/4
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*