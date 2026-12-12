# Incident Report — CASE-45E581

*Investigation `INV-45E581-01fefe` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | low |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows a single connection attempt to port 21114, which is commonly used in brute force attacks. However, the model's prediction and the overall score are low, indicating insufficient evidence to confidently classify this as an attack.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Single connection attempt to port 21114 [`E1.1` (inspect_traffic, INV-45E581-01fefe-C01)] — passage `T1110.001-1`: [MITRE ATT&CK T1110.001 Brute Force: Password Guessing](https://attack.mitre.org/techniques/T1110/001/)

### Detector evidence
- Model predicts 'benign' with low confidence [`E2.1` (run_detector, INV-45E581-01fefe-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Connection state S0 supports 'bruteforce' [`E3.1` (explain_prediction, INV-45E581-01fefe-C03)]

### Security interpretation
- Destination port 21114 is used in brute force attacks [`E4.1` (retrieve_knowledge, INV-45E581-01fefe-C04)] — passage `T1110.001-1`: [MITRE ATT&CK T1110.001 Brute Force: Password Guessing](https://attack.mitre.org/techniques/T1110/001/)  ⚠️ validator: ['unverified_number:21114']

## Alternative explanations
- benign activity
- other benign traffic patterns

## Limitations
- low model confidence
- single flow view
- no timestamps

## Recommended response
Monitor the traffic and consider human review if similar patterns persist.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-45E581-01fefe-C01 | inspect_traffic | ok | 40.748 | E1.1, E1.2, E1.3 |  |
| INV-45E581-01fefe-C02 | run_detector | ok | 86.254 | E2.1 |  |
| INV-45E581-01fefe-C03 | explain_prediction | ok | 35.648 | E3.1 |  |
| INV-45E581-01fefe-C04 | retrieve_knowledge | ok | 0.33 | E4.1, E4.2 |  |

LLM calls: 5 · tokens in/out: 11505/903 · wall: 44.061 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 4/4
- Unsupported findings (automated): 1/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': True, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*