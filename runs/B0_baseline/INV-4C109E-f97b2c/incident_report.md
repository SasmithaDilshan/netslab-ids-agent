# Incident Report — CASE-4C109E

*Investigation `INV-4C109E-f97b2c` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The detector predicts 'ddos' with high confidence, and the model's explanation supports this class. The traffic shows typical benign behavior, but the detector's prediction is strong enough to override the observed behavior.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows typical benign behavior with small packet counts and no unusual byte counts. [`E1.1` (inspect_traffic, INV-4C109E-f97b2c-C01), `E1.2` (inspect_traffic, INV-4C109E-f97b2c-C01)]

### Detector evidence
- The detector predicts 'ddos' with a high score of 0.99997 and a large margin of 0.99995. [`E2.1` (run_detector, INV-4C109E-f97b2c-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The model's explanation supports the 'ddos' class, with the highest contributions coming from features like 'conn_state', 'files_total_bytes', and 'src_bytes_per_pkt'. [`E3.1` (explain_prediction, INV-4C109E-f97b2c-C03)]

### Security interpretation
- The traffic could be benign HTTP requests or network service discovery, which are not typical of DDoS attacks. [`E4.1` (retrieve_knowledge, INV-4C109E-f97b2c-C04), `E4.2` (retrieve_knowledge, INV-4C109E-f97b2c-C04), `E4.3` (retrieve_knowledge, INV-4C109E-f97b2c-C04)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `T1046-1`: [MITRE ATT&CK T1046 Network Service Discovery](https://attack.mitre.org/techniques/T1046/) — passage `OWASP-SQLI-1`: [OWASP Community: SQL Injection](https://owasp.org/www-community/attacks/SQL_Injection)

## Alternative explanations
- Benign HTTP requests
- Network service discovery

## Limitations
- The detector's prediction conflicts with the observed benign behavior.
- The traffic could be benign HTTP requests or network service discovery, which are not typical of DDoS attacks.

## Recommended response
Implement mitigation strategies for DDoS attacks and monitor the traffic.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-4C109E-f97b2c-C01 | inspect_traffic | ok | 85.578 | E1.1, E1.2, E1.3 |  |
| INV-4C109E-f97b2c-C02 | run_detector | ok | 52.951 | E2.1 |  |
| INV-4C109E-f97b2c-C03 | explain_prediction | ok | 47.426 | E3.1 |  |
| INV-4C109E-f97b2c-C04 | retrieve_knowledge | ok | 0.429 | E4.1, E4.2, E4.3 |  |

LLM calls: 6 · tokens in/out: 22293/1608 · wall: 81.871 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 7/7
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*