# Incident Report — CASE-C2F106

*Investigation `INV-C2F106-ca5f2e` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | web |
| Severity | low |
| Confidence in assessment | medium |
| Human review recommended | False |

## Summary
The traffic shows characteristics of a slowloris DDoS attack, but the model predicts 'web' with high confidence.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows long-lived HTTP connections with very few bytes, indicative of a slowloris DDoS attack. [`E1.1` (inspect_traffic, INV-C2F106-ca5f2e-C01), `E1.2` (inspect_traffic, INV-C2F106-ca5f2e-C01), `E4.1` (retrieve_knowledge, INV-C2F106-ca5f2e-C04)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

### Detector evidence
- The model predicts 'web' with high confidence. [`E2.1` (run_detector, INV-C2F106-ca5f2e-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The low duration and packet counts support a probe or scan hypothesis. [`E3.1` (explain_prediction, INV-C2F106-ca5f2e-C03)]

### Security interpretation
- The OWASP passages provide context on SQL injection and XSS, which are web-based attacks. [`E4.2` (retrieve_knowledge, INV-C2F106-ca5f2e-C04), `E4.3` (retrieve_knowledge, INV-C2F106-ca5f2e-C04)] — passage `OWASP-SQLI-1`: [OWASP Community: SQL Injection](https://owasp.org/www-community/attacks/SQL_Injection) — passage `OWASP-XSS-1`: [OWASP Community: Cross Site Scripting (XSS)](https://owasp.org/www-community/attacks/xss/)

## Alternative explanations
- probe or scan
- web activity

## Limitations
- single-flow view
- low duration and packet counts could indicate multiple scenarios

## Recommended response
Monitor the network for similar activities and consider implementing per-IP connection limits and timeouts as a precaution.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-C2F106-ca5f2e-C01 | inspect_traffic | ok | 95.805 | E1.1, E1.2, E1.3 |  |
| INV-C2F106-ca5f2e-C02 | run_detector | ok | 44.686 | E2.1 |  |
| INV-C2F106-ca5f2e-C03 | explain_prediction | ok | 27.454 | E3.1 |  |
| INV-C2F106-ca5f2e-C04 | retrieve_knowledge | ok | 0.782 | E4.1, E4.2, E4.3 |  |

LLM calls: 6 · tokens in/out: 21974/1202 · wall: 65.827 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 7/7
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*