# Incident Report — CASE-FE6947

*Investigation `INV-FE6947-24a6b7` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **benign** |
| Suspected class | None |
| Severity | none |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows typical benign HTTP behavior, with normal connection states and byte counts. The detector and SHAP explanation are strongly aligned with the benign class, and the knowledge retrieved does not indicate any attack patterns.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows typical benign HTTP behavior. [`E1.1` (inspect_traffic, INV-FE6947-24a6b7-C01), `E1.2` (inspect_traffic, INV-FE6947-24a6b7-C01), `E1.3` (inspect_traffic, INV-FE6947-24a6b7-C01)]

### Detector evidence
- The detector and SHAP explanation are strongly aligned with the benign class. [`E2.1` (run_detector, INV-FE6947-24a6b7-C02), `E3.1` (explain_prediction, INV-FE6947-24a6b7-C03)]

### Model explanation (TreeSHAP, raw log-odds)
- The SHAP explanation supports the benign classification. [`E3.1` (explain_prediction, INV-FE6947-24a6b7-C03)]

### Security interpretation
- The knowledge retrieved does not indicate any attack patterns. [`E4.1` (retrieve_knowledge, INV-FE6947-24a6b7-C04), `E4.2` (retrieve_knowledge, INV-FE6947-24a6b7-C04), `E4.3` (retrieve_knowledge, INV-FE6947-24a6b7-C04)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `T1499.002-1`: [MITRE ATT&CK T1499.002 Endpoint Denial of Service: Service Exhaustion Flood](https://attack.mitre.org/techniques/T1499/002/) — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

## Alternative explanations
- HTTP flood
- Slowloris DDoS attack

## Limitations
- Single-flow view
- No timestamps

## Recommended response
Monitor for any unusual activity

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-FE6947-24a6b7-C01 | inspect_traffic | ok | 48.084 | E1.1, E1.2, E1.3 |  |
| INV-FE6947-24a6b7-C02 | run_detector | ok | 78.293 | E2.1 |  |
| INV-FE6947-24a6b7-C03 | explain_prediction | ok | 38.097 | E3.1 |  |
| INV-FE6947-24a6b7-C04 | retrieve_knowledge | ok | 1.056 | E4.1, E4.2, E4.3 |  |

LLM calls: 6 · tokens in/out: 22615/1259 · wall: 66.535 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 9/9
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*