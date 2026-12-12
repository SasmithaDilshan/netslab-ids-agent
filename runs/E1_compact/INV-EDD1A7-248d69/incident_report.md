# Incident Report — CASE-EDD1A7

*Investigation `INV-EDD1A7-248d69` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **benign** |
| Suspected class | web |
| Severity | low |
| Confidence in assessment | medium |
| Human review recommended | True |

## Summary
The traffic shows typical benign HTTP GET requests with a depth of 6, normal connection states, and typical packet sizes. The detector is highly confident in the 'benign' class, and the model explanations do not strongly support the web class.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows typical benign HTTP GET requests with a depth of 6. [`E1.1` (inspect_traffic, INV-EDD1A7-248d69-C01)]

### Detector evidence
- The detector is highly confident in the 'benign' class. [`E2.1` (run_detector, INV-EDD1A7-248d69-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The model supports the web class with features like 'http_status_error' and 'conn_state', but these are not strong indicators of a web attack. [`E3.1` (explain_prediction, INV-EDD1A7-248d69-C03)]

### Security interpretation
- The traffic patterns are consistent with benign HTTP requests. [`E4.1` (retrieve_knowledge, INV-EDD1A7-248d69-C04), `E4.2` (retrieve_knowledge, INV-EDD1A7-248d69-C04)] — passage `T1499.002-1`: [MITRE ATT&CK T1499.002 Endpoint Denial of Service: Service Exhaustion Flood](https://attack.mitre.org/techniques/T1499/002/) — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

## Alternative explanations
- web attack with SQL injection or XSS
- OS fingerprinting

## Limitations
- single-flow view
- no timestamps

## Recommended response
Monitor the traffic for any unusual activity and perform a human review.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-EDD1A7-248d69-C01 | inspect_traffic | ok | 18.382 | E1.1, E1.2, E1.3 |  |
| INV-EDD1A7-248d69-C02 | run_detector | ok | 35.057 | E2.1 |  |
| INV-EDD1A7-248d69-C03 | explain_prediction | ok | 23.829 | E3.1 |  |
| INV-EDD1A7-248d69-C04 | retrieve_knowledge | ok | 2.514 | E4.1, E4.2 |  |

LLM calls: 5 · tokens in/out: 11780/956 · wall: 46.318 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*