# Incident Report — CASE-C2F106

*Investigation `INV-C2F106-503e6d` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | web |
| Severity | low |
| Confidence in assessment | medium |
| Human review recommended | False |

## Summary
The traffic shows typical HTTP request patterns with a rare HTTP status error, suggesting a potential web attack, likely a slowloris DDoS.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The HTTP status error is rare in benign traffic. [`E1.2` (inspect_traffic, INV-C2F106-503e6d-C01)] — passage `OWASP-SQLI-1`: [OWASP Community: SQL Injection](https://owasp.org/www-community/attacks/SQL_Injection)

### Detector evidence
- The model is very confident in the 'web' class. [`E2.1` (run_detector, INV-C2F106-503e6d-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The HTTP status error and low packet counts support a web attack. [`E3.1` (explain_prediction, INV-C2F106-503e6d-C03)] — passage `OWASP-SQLI-1`: [OWASP Community: SQL Injection](https://owasp.org/www-community/attacks/SQL_Injection)

### Security interpretation
- The connection state is normal, which is unusual for a DDoS attack. [`E4.2` (retrieve_knowledge, INV-C2F106-503e6d-C04)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

## Alternative explanations
- Benign HTTP request with a rare error.
- A specific type of web attack that mimics benign traffic.

## Limitations
- Single-flow view
- The connection state is normal, which is unusual for a DDoS attack.

## Recommended response
Monitor the traffic and consider rate limiting or connection limits to mitigate potential DDoS attacks.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-C2F106-503e6d-C01 | inspect_traffic | ok | 102.532 | E1.1, E1.2, E1.3 |  |
| INV-C2F106-503e6d-C02 | run_detector | ok | 38.331 | E2.1 |  |
| INV-C2F106-503e6d-C03 | explain_prediction | ok | 48.316 | E3.1 |  |
| INV-C2F106-503e6d-C04 | retrieve_knowledge | ok | 1.497 | E4.1, E4.2, E4.3 |  |

LLM calls: 5 · tokens in/out: 16871/867 · wall: 48.364 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 4/4
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*