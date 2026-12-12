# Incident Report — CASE-3F7EF3

*Investigation `INV-3F7EF3-f92c79` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | web |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows typical web attack patterns, with a high confidence from the model that this is a 'web' attack. The HTTP status error and rare fields suggest a more complex scenario.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows typical HTTP request patterns. [`E1.1` (inspect_traffic, INV-3F7EF3-f92c79-C01)]

### Detector evidence
- The model is very confident that this is a 'web' attack. [`E2.1` (run_detector, INV-3F7EF3-f92c79-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The HTTP status error and rare fields support the 'web' class. [`E3.1` (explain_prediction, INV-3F7EF3-f92c79-C03)]

### Security interpretation
- The presence of HTTP status errors and rare fields could indicate a more complex scenario. [`E4.2` (retrieve_knowledge, INV-3F7EF3-f92c79-C04), `E4.3` (retrieve_knowledge, INV-3F7EF3-f92c79-C04)] — passage `T1499.002-1`: [MITRE ATT&CK T1499.002 Endpoint Denial of Service: Service Exhaustion Flood](https://attack.mitre.org/techniques/T1499/002/) — passage `OWASP-XSS-1`: [OWASP Community: Cross Site Scripting (XSS)](https://owasp.org/www-community/attacks/xss/)

## Alternative explanations
- The traffic could be a benign HTTP request with an error.
- The rare fields could be due to a misconfiguration or testing.

## Limitations
- The single-flow view may not capture the full context.
- The model's confidence does not necessarily reflect the real-world scenario.

## Recommended response
Monitor the traffic and consider additional context before taking action.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-3F7EF3-f92c79-C01 | inspect_traffic | ok | 60.752 | E1.1, E1.2, E1.3 |  |
| INV-3F7EF3-f92c79-C02 | run_detector | ok | 36.453 | E2.1 |  |
| INV-3F7EF3-f92c79-C03 | explain_prediction | ok | 46.892 | E3.1 |  |
| INV-3F7EF3-f92c79-C04 | retrieve_knowledge | ok | 0.819 | E4.1, E4.2, E4.3 |  |

LLM calls: 5 · tokens in/out: 16907/866 · wall: 48.33 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*