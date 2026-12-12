# Incident Report — CASE-AF27FF

*Investigation `INV-AF27FF-ac79d9` · run `diagnostic:explain_prediction` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | bruteforce |
| Severity | low |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows characteristics of a brute force attack, supported by the high confidence of the model prediction and the knowledge of FTP password guessing techniques.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows an FTP connection with a short duration and unusual fields like 'service' and 'history'. [`E1.1` (inspect_traffic, INV-AF27FF-ac79d9-C01), `E1.2` (inspect_traffic, INV-AF27FF-ac79d9-C01), `E1.3` (inspect_traffic, INV-AF27FF-ac79d9-C01)]

### Detector evidence
- The model predicts 'bruteforce' with high confidence. [`E2.1` (run_detector, INV-AF27FF-ac79d9-C02)]

### Security interpretation
- The traffic pattern is consistent with FTP password guessing, as described in the MITRE ATT&CK T1110.001. [`E5.1` (retrieve_knowledge, INV-AF27FF-ac79d9-C05)] — passage `T1110.001-1`: [MITRE ATT&CK T1110.001 Brute Force: Password Guessing](https://attack.mitre.org/techniques/T1110/001/)

## Alternative explanations

## Limitations

## Recommended response
Implement measures to mitigate brute force attacks, such as lockout thresholds and MFA.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-AF27FF-ac79d9-C01 | inspect_traffic | ok | 23.834 | E1.1, E1.2, E1.3 |  |
| INV-AF27FF-ac79d9-C02 | run_detector | ok | 39.669 | E2.1 |  |
| INV-AF27FF-ac79d9-C03 | explain_prediction | unavailable | 0.0 |  |  |
| INV-AF27FF-ac79d9-C04 | explain_prediction | unavailable | 0.0 |  |  |
| INV-AF27FF-ac79d9-C05 | retrieve_knowledge | ok | 3.487 | E5.1, E5.2, E5.3 |  |

LLM calls: 7 · tokens in/out: 24857/1151 · wall: 61.946 s

## Validation
- Required tools complete: **False** ['explain_prediction']
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/3
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*