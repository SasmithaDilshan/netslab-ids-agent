# Incident Report — CASE-80E6D6

*Investigation `INV-80E6D6-200570` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | bruteforce |
| Severity | low |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows a rare FTP connection pattern, and the model predicts 'bruteforce' with high confidence. The MITRE ATT&CK knowledge supports this as a brute force attack.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows a rare FTP connection pattern with an uncommon destination port 21 and connection state 'SF'. [`E1.1` (inspect_traffic, INV-80E6D6-200570-C01), `E1.2` (inspect_traffic, INV-80E6D6-200570-C01), `E1.3` (inspect_traffic, INV-80E6D6-200570-C01)]

### Detector evidence
- The model predicts 'bruteforce' with high confidence. [`E2.1` (run_detector, INV-80E6D6-200570-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The connection state 'SF' is normal and supports the benign class. [`E3.1` (explain_prediction, INV-80E6D6-200570-C03)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Security interpretation
- The traffic pattern and MITRE ATT&CK knowledge support a brute force attack. [`E4.2` (retrieve_knowledge, INV-80E6D6-200570-C04)] — passage `T1110.001-1`: [MITRE ATT&CK T1110.001 Brute Force: Password Guessing](https://attack.mitre.org/techniques/T1110/001/)

## Alternative explanations
- benign activity
- probing

## Limitations
- single-flow view
- rare traffic pattern

## Recommended response
Implement brute force detection and mitigation measures

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-80E6D6-200570-C01 | inspect_traffic | ok | 39.323 | E1.1, E1.2, E1.3 |  |
| INV-80E6D6-200570-C02 | run_detector | ok | 44.374 | E2.1 |  |
| INV-80E6D6-200570-C03 | explain_prediction | ok | 35.223 | E3.1 |  |
| INV-80E6D6-200570-C04 | retrieve_knowledge | ok | 0.747 | E4.1, E4.2 |  |

LLM calls: 6 · tokens in/out: 15901/1207 · wall: 58.227 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 6/6
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*