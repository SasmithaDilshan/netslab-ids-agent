# Incident Report — CASE-AF27FF

*Investigation `INV-AF27FF-e40632` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | bruteforce |
| Severity | low |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows characteristics of a brute force attack, supported by the model's high confidence and the MITRE ATT&CK T1110.001 Brute Force: Password Guessing passage.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows an FTP connection with a short duration and unusual fields like 'service' and 'history'. [`E1.1` (inspect_traffic, INV-AF27FF-e40632-C01), `E1.2` (inspect_traffic, INV-AF27FF-e40632-C01), `E1.3` (inspect_traffic, INV-AF27FF-e40632-C01)]

### Detector evidence
- The model predicts 'bruteforce' with high confidence, supported by contributions from 'service', 'dst_port', and 'conn_state'. [`E2.1` (run_detector, INV-AF27FF-e40632-C02)]

### Security interpretation
- The traffic shows characteristics of a brute force attack, as supported by the MITRE ATT&CK T1110.001 Brute Force: Password Guessing passage. [`E4.1` (retrieve_knowledge, INV-AF27FF-e40632-C04)] — passage `T1110.001-1`: [MITRE ATT&CK T1110.001 Brute Force: Password Guessing](https://attack.mitre.org/techniques/T1110/001/)

## Alternative explanations
- The traffic could be a slowloris DDoS attack, as supported by the Cloudflare Slowloris DDoS attack passage.
- The traffic could be a port scanning activity, as supported by the Nmap Reference Guide: Port Scanning Techniques passage.

## Limitations
- The traffic includes unusual fields like 'service' and 'history', which could indicate benign activity.

## Recommended response
Implement measures to mitigate brute force attacks, such as rate limiting and account lockout policies.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-AF27FF-e40632-C01 | inspect_traffic | ok | 97.737 | E1.1, E1.2, E1.3 |  |
| INV-AF27FF-e40632-C02 | run_detector | ok | 67.473 | E2.1 |  |
| INV-AF27FF-e40632-C03 | explain_prediction | ok | 23.036 | E3.1 |  |
| INV-AF27FF-e40632-C04 | retrieve_knowledge | ok | 0.519 | E4.1, E4.2, E4.3 |  |

LLM calls: 6 · tokens in/out: 22217/1462 · wall: 76.051 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/3
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*