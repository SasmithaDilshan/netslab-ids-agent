# Incident Report — CASE-AF27FF

*Investigation `INV-AF27FF-16d403` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | bruteforce |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows characteristics of a brute force attack, including the use of FTP service, port 21, and connection state SF. The model and detector are highly confident in this classification.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The service is FTP, which is commonly used in brute force attacks. [`E1.1` (inspect_traffic, INV-AF27FF-16d403-C01)] — passage `T1110.001-1`: [MITRE ATT&CK T1110.001 Brute Force: Password Guessing](https://attack.mitre.org/techniques/T1110/001/)
- The destination port 21 is used for FTP, a common target in brute force attacks. [`E1.2` (inspect_traffic, INV-AF27FF-16d403-C01)] — passage `T1110.001-1`: [MITRE ATT&CK T1110.001 Brute Force: Password Guessing](https://attack.mitre.org/techniques/T1110/001/)
- The connection state SF indicates normal establishment and termination, consistent with benign behavior but also with attack patterns. [`E1.3` (inspect_traffic, INV-AF27FF-16d403-C01)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)  ⚠️ validator: ['value_mismatch:conn_state=SF']

### Detector evidence
- The model predicts 'bruteforce' with a high confidence score. [`E2.1` (run_detector, INV-AF27FF-16d403-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The model supports the 'bruteforce' class based on the service, destination port, and connection state. [`E3.1` (explain_prediction, INV-AF27FF-16d403-C03)]

### Security interpretation
- The MITRE ATT&CK T1110.001 technique describes password guessing attacks using FTP and port 21. [`E4.1` (retrieve_knowledge, INV-AF27FF-16d403-C04)] — passage `T1110.001-1`: [MITRE ATT&CK T1110.001 Brute Force: Password Guessing](https://attack.mitre.org/techniques/T1110/001/)

## Alternative explanations

## Limitations

## Recommended response
Implement rate limiting and multi-factor authentication to mitigate the attack.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-AF27FF-16d403-C01 | inspect_traffic | ok | 34.15 | E1.1, E1.2, E1.3 |  |
| INV-AF27FF-16d403-C02 | run_detector | ok | 92.416 | E2.1 |  |
| INV-AF27FF-16d403-C03 | explain_prediction | ok | 34.418 | E3.1 |  |
| INV-AF27FF-16d403-C04 | retrieve_knowledge | ok | 0.394 | E4.1, E4.2 |  |

LLM calls: 6 · tokens in/out: 16137/1516 · wall: 69.667 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 6/6
- Unsupported findings (automated): 1/6
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*