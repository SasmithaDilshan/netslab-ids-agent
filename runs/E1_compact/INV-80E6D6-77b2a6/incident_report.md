# Incident Report — CASE-80E6D6

*Investigation `INV-80E6D6-77b2a6` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | bruteforce |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows a brute-force attack on an FTP service, targeting port 21, with a high confidence prediction from the model.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- FTP service on port 21 [`E1.1` (inspect_traffic, INV-80E6D6-77b2a6-C01), `E1.2` (inspect_traffic, INV-80E6D6-77b2a6-C01)] — passage `T1110.001-1`: [MITRE ATT&CK T1110.001 Brute Force: Password Guessing](https://attack.mitre.org/techniques/T1110/001/)
- Rare history pattern [`E1.1` (inspect_traffic, INV-80E6D6-77b2a6-C01), `E1.2` (inspect_traffic, INV-80E6D6-77b2a6-C01)]

### Detector evidence
- High confidence in 'bruteforce' class [`E2.1` (run_detector, INV-80E6D6-77b2a6-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Supports 'bruteforce' class [`E3.1` (explain_prediction, INV-80E6D6-77b2a6-C03)] — passage `T1110.001-1`: [MITRE ATT&CK T1110.001 Brute Force: Password Guessing](https://attack.mitre.org/techniques/T1110/001/)

### Security interpretation
- Connection state 'SF' indicates normal connection establishment and termination [`E4.1` (retrieve_knowledge, INV-80E6D6-77b2a6-C04)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

## Alternative explanations
- legitimate FTP usage
- network scanning

## Limitations
- single-flow view
- no timestamps

## Recommended response
Implement rate limiting and monitor for further suspicious activity

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-80E6D6-77b2a6-C01 | inspect_traffic | ok | 30.84 | E1.1, E1.2, E1.3 |  |
| INV-80E6D6-77b2a6-C02 | run_detector | ok | 48.037 | E2.1 |  |
| INV-80E6D6-77b2a6-C03 | explain_prediction | ok | 29.301 | E3.1 |  |
| INV-80E6D6-77b2a6-C04 | retrieve_knowledge | ok | 0.649 | E4.1, E4.2 |  |

LLM calls: 6 · tokens in/out: 15781/1183 · wall: 56.04 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 7/7
- Unsupported findings (automated): 0/5
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*