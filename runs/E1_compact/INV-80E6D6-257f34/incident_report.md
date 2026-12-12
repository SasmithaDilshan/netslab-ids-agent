# Incident Report — CASE-80E6D6

*Investigation `INV-80E6D6-257f34` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | bruteforce |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows a rare FTP connection pattern with an uncommon destination port 21 and connection state 'SF', which the model predicts as 'bruteforce' with high confidence.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows a rare FTP connection pattern with an uncommon destination port 21 and connection state 'SF'. [`E1.1` (inspect_traffic, INV-80E6D6-257f34-C01), `E1.2` (inspect_traffic, INV-80E6D6-257f34-C01), `E1.3` (inspect_traffic, INV-80E6D6-257f34-C01)]

### Detector evidence
- The model predicts 'bruteforce' with a high confidence score. [`E2.1` (run_detector, INV-80E6D6-257f34-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The model supports the 'bruteforce' class due to the FTP service, destination port 21, and connection state 'SF'. [`E3.1` (explain_prediction, INV-80E6D6-257f34-C03)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Security interpretation
- The traffic shows a rare FTP connection pattern with an uncommon destination port 21 and connection state 'SF', which the model predicts as 'bruteforce' with high confidence. [`E4.1` (retrieve_knowledge, INV-80E6D6-257f34-C04), `E4.2` (retrieve_knowledge, INV-80E6D6-257f34-C04)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `T1110.001-1`: [MITRE ATT&CK T1110.001 Brute Force: Password Guessing](https://attack.mitre.org/techniques/T1110/001/)

## Alternative explanations
- benign FTP activity
- legitimate brute force testing

## Limitations
- single-flow view
- no timestamps

## Recommended response
Implement rate limiting and monitor for further suspicious activity

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-80E6D6-257f34-C01 | inspect_traffic | ok | 98.933 | E1.1, E1.2, E1.3 |  |
| INV-80E6D6-257f34-C02 | run_detector | ok | 56.818 | E2.1 |  |
| INV-80E6D6-257f34-C03 | explain_prediction | ok | 20.854 | E3.1 |  |
| INV-80E6D6-257f34-C04 | retrieve_knowledge | ok | 0.304 | E4.1, E4.2 |  |

LLM calls: 5 · tokens in/out: 11975/839 · wall: 41.393 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 7/7
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*