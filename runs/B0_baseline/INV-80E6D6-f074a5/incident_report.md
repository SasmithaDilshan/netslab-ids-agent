# Incident Report — CASE-80E6D6

*Investigation `INV-80E6D6-f074a5` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | bruteforce |
| Severity | low |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows characteristics of a brute-force attack, including unusual FTP service and connection states, supported by the model and knowledge.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The 'service' field is 'ftp' and 'dst_port' is 21. [`E1.1` (inspect_traffic, INV-80E6D6-f074a5-C01)] — passage `T1110.001-1`: [MITRE ATT&CK T1110.001 Brute Force: Password Guessing](https://attack.mitre.org/techniques/T1110/001/)
- The connection state 'SF' is unusual and rare in benign traffic. [`E1.2` (inspect_traffic, INV-80E6D6-f074a5-C01)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Detector evidence
- The model predicts 'bruteforce' with high confidence. [`E2.1` (run_detector, INV-80E6D6-f074a5-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The 'service' and 'dst_port' fields support the 'bruteforce' class. [`E3.1` (explain_prediction, INV-80E6D6-f074a5-C03)] — passage `T1110.001-1`: [MITRE ATT&CK T1110.001 Brute Force: Password Guessing](https://attack.mitre.org/techniques/T1110/001/)
- The 'conn_state' field supports the 'bruteforce' class. [`E3.1` (explain_prediction, INV-80E6D6-f074a5-C03)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Security interpretation
- The traffic could also be a benign FTP scan. [`E4.3` (retrieve_knowledge, INV-80E6D6-f074a5-C04)] — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html)

## Alternative explanations
- benign FTP scan

## Limitations
- single-flow view
- no timestamps

## Recommended response
Monitor the FTP service for unusual activity and consider implementing lockout thresholds and MFA.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-80E6D6-f074a5-C01 | inspect_traffic | ok | 27.903 | E1.1, E1.2, E1.3 |  |
| INV-80E6D6-f074a5-C02 | run_detector | ok | 36.912 | E2.1 |  |
| INV-80E6D6-f074a5-C03 | explain_prediction | ok | 32.826 | E3.1 |  |
| INV-80E6D6-f074a5-C04 | retrieve_knowledge | ok | 0.45 | E4.1, E4.2, E4.3 |  |

LLM calls: 5 · tokens in/out: 16794/971 · wall: 53.69 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 6/6
- Unsupported findings (automated): 0/6
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*