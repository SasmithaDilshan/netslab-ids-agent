# Incident Report — CASE-80E6D6

*Investigation `INV-80E6D6-386f13` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | bruteforce |
| Severity | low |
| Confidence in assessment | medium |
| Human review recommended | False |

## Summary
The traffic shows characteristics of a brute-force attack on an FTP service, supported by the model and knowledge. However, the presence of many connections from different sources suggests a probing activity.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The 'service' field is 'ftp' [`E1.1` (inspect_traffic, INV-80E6D6-386f13-C01)] — passage `T1110.001-1`: [MITRE ATT&CK T1110.001 Brute Force: Password Guessing](https://attack.mitre.org/techniques/T1110/001/)
- The 'conn_state' is 'SF' [`E1.1` (inspect_traffic, INV-80E6D6-386f13-C01)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Detector evidence
- The model predicts 'bruteforce' with high confidence [`E2.1` (run_detector, INV-80E6D6-386f13-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The 'service' field being 'ftp' supports the 'bruteforce' class [`E3.1` (explain_prediction, INV-80E6D6-386f13-C03)] — passage `T1110.001-1`: [MITRE ATT&CK T1110.001 Brute Force: Password Guessing](https://attack.mitre.org/techniques/T1110/001/)

### Security interpretation
- The presence of many connections from different sources suggests a probing activity [`E4.2` (retrieve_knowledge, INV-80E6D6-386f13-C04)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

## Alternative explanations
- probe

## Limitations
- single-flow view
- no timestamps

## Recommended response
Monitor the FTP service for further suspicious activity and consider implementing rate limiting and authentication mechanisms.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-80E6D6-386f13-C01 | inspect_traffic | ok | 73.704 | E1.1, E1.2, E1.3 |  |
| INV-80E6D6-386f13-C02 | run_detector | ok | 50.74 | E2.1 |  |
| INV-80E6D6-386f13-C03 | explain_prediction | ok | 22.21 | E3.1 |  |
| INV-80E6D6-386f13-C04 | retrieve_knowledge | ok | 1.297 | E4.1, E4.2, E4.3 |  |

LLM calls: 5 · tokens in/out: 16794/952 · wall: 51.816 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/5
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*