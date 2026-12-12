# Incident Report — CASE-AF27FF

*Investigation `INV-AF27FF-9f6f81` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | bruteforce |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows signs of a brute-force login attempt, including unusual service (ftp), destination port 21, and connection state SF. The model and explanation confirm this behavior.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Unusual service (ftp) [`E1.1` (inspect_traffic, INV-AF27FF-9f6f81-C01), `E1.2` (inspect_traffic, INV-AF27FF-9f6f81-C01)] — passage `T1110.001-1`: [MITRE ATT&CK T1110.001 Brute Force: Password Guessing](https://attack.mitre.org/techniques/T1110/001/)
- Destination port 21 [`E1.1` (inspect_traffic, INV-AF27FF-9f6f81-C01), `E1.2` (inspect_traffic, INV-AF27FF-9f6f81-C01)] — passage `T1110.001-1`: [MITRE ATT&CK T1110.001 Brute Force: Password Guessing](https://attack.mitre.org/techniques/T1110/001/)
- Connection state SF [`E1.1` (inspect_traffic, INV-AF27FF-9f6f81-C01), `E1.2` (inspect_traffic, INV-AF27FF-9f6f81-C01), `E1.3` (inspect_traffic, INV-AF27FF-9f6f81-C01)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Detector evidence
- High confidence in 'bruteforce' class [`E2.1` (run_detector, INV-AF27FF-9f6f81-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Significant contributions from 'service', 'dst_port', and 'conn_state' [`E3.1` (explain_prediction, INV-AF27FF-9f6f81-C03)]

### Security interpretation
- Password guessing systematically tries common passwords against accounts [`E4.1` (retrieve_knowledge, INV-AF27FF-9f6f81-C04)] — passage `T1110.001-1`: [MITRE ATT&CK T1110.001 Brute Force: Password Guessing](https://attack.mitre.org/techniques/T1110/001/)

## Alternative explanations
- Probes and scans
- OS fingerprinting

## Limitations
- Single-flow view
- No timestamps

## Recommended response
Implement lockout thresholds, MFA, and conditional access to mitigate brute-force attacks.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-AF27FF-9f6f81-C01 | inspect_traffic | ok | 65.459 | E1.1, E1.2, E1.3 |  |
| INV-AF27FF-9f6f81-C02 | run_detector | ok | 47.075 | E2.1 |  |
| INV-AF27FF-9f6f81-C03 | explain_prediction | ok | 25.252 | E3.1 |  |
| INV-AF27FF-9f6f81-C04 | retrieve_knowledge | ok | 0.312 | E4.1, E4.2 |  |

LLM calls: 6 · tokens in/out: 16194/1486 · wall: 68.856 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 10/10
- Unsupported findings (automated): 0/6
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*