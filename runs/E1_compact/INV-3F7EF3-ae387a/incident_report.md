# Incident Report — CASE-3F7EF3

*Investigation `INV-3F7EF3-ae387a` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | web |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows HTTP requests with errors and file transfers, which are typical of web attacks. The model and explanations confirm this behavior.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- HTTP requests with errors and file transfers [`E1.1` (inspect_traffic, INV-3F7EF3-ae387a-C01), `E1.2` (inspect_traffic, INV-3F7EF3-ae387a-C01)]

### Detector evidence
- High confidence in 'web' class [`E2.1` (run_detector, INV-3F7EF3-ae387a-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Supports HTTP status errors and file transfers [`E3.1` (explain_prediction, INV-3F7EF3-ae387a-C03)]

### Security interpretation
- Exploitation of public-facing applications [`E4.1` (retrieve_knowledge, INV-3F7EF3-ae387a-C04)] — passage `T1190-1`: [MITRE ATT&CK T1190 Exploit Public-Facing Application](https://attack.mitre.org/techniques/T1190/)

## Alternative explanations
- Dos or DDoS attacks could also explain the HTTP errors and file transfers, but the model and observations strongly suggest a web attack.

## Limitations

## Recommended response
Implement rate limiting and web application firewall (WAF) to mitigate potential web attacks.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-3F7EF3-ae387a-C01 | inspect_traffic | ok | 60.611 | E1.1, E1.2, E1.3 |  |
| INV-3F7EF3-ae387a-C02 | run_detector | ok | 42.531 | E2.1 |  |
| INV-3F7EF3-ae387a-C03 | explain_prediction | ok | 31.958 | E3.1 |  |
| INV-3F7EF3-ae387a-C04 | retrieve_knowledge | ok | 0.553 | E4.1, E4.2 |  |

LLM calls: 5 · tokens in/out: 11702/681 · wall: 33.291 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*