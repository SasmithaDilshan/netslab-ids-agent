# Incident Report — CASE-AF27FF

*Investigation `INV-AF27FF-7a1567` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | bruteforce |
| Severity | low |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows characteristics of a brute-force attack, supported by the model's high confidence prediction of 'bruteforce'.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic involves FTP service on port 21 with connection state SF. [`E1.1` (inspect_traffic, INV-AF27FF-7a1567-C01), `E1.2` (inspect_traffic, INV-AF27FF-7a1567-C01), `E1.3` (inspect_traffic, INV-AF27FF-7a1567-C01)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Detector evidence
- The model predicts 'bruteforce' with high confidence. [`E2.1` (run_detector, INV-AF27FF-7a1567-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The model supports 'bruteforce' with strong contributions from 'service', 'dst_port', and 'conn_state'. [`E3.1` (explain_prediction, INV-AF27FF-7a1567-C03)]

### Security interpretation
- The traffic involves FTP service, port 21, connection state SF, and short duration, which are typical of brute-force attacks. [`E4.2` (retrieve_knowledge, INV-AF27FF-7a1567-C04)] — passage `T1110.001-1`: [MITRE ATT&CK T1110.001 Brute Force: Password Guessing](https://attack.mitre.org/techniques/T1110/001/)

## Alternative explanations

## Limitations

## Recommended response
Implement rate limiting and monitor the traffic for further signs of brute-force activity.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-AF27FF-7a1567-C01 | inspect_traffic | ok | 42.829 | E1.1, E1.2, E1.3 |  |
| INV-AF27FF-7a1567-C02 | run_detector | ok | 46.666 | E2.1 |  |
| INV-AF27FF-7a1567-C03 | explain_prediction | ok | 24.119 | E3.1 |  |
| INV-AF27FF-7a1567-C04 | retrieve_knowledge | ok | 0.792 | E4.1, E4.2, E4.3 |  |

LLM calls: 6 · tokens in/out: 22108/1356 · wall: 69.912 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 6/6
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*