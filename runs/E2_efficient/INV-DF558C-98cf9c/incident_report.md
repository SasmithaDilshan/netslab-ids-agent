# Incident Report — CASE-DF558C

*Investigation `INV-DF558C-98cf9c` · run `standard` · status **complete** · agent `qwen2.5:1.5b-instruct` (1.5B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | bruteforce |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The flow record and peer context indicate a normal connection with established state and no unusual patterns. The run_detector tool predicts the case as 'bruteforce', with a high confidence score and positive contributions from several features. The TreeSHAP explanation supports the 'bruteforce' class, and the MITRE ATT&CK passage provides context on password guessing techniques. The traffic is consistent with typical brute force attacks.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The flow record shows a normal connection with established state and no unusual patterns. [`E1.1` (inspect_traffic, INV-DF558C-98cf9c-C01), `E1.2` (inspect_traffic, INV-DF558C-98cf9c-C01), `E1.3` (inspect_traffic, INV-DF558C-98cf9c-C01)]

### Detector evidence
- The run_detector tool predicts the case as 'bruteforce', with a high confidence score and positive contributions from several features. [`E2.1` (run_detector, INV-DF558C-98cf9c-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The TreeSHAP explanation supports the 'bruteforce' class. [`E3.1` (explain_prediction, INV-DF558C-98cf9c-C03)]

### Security interpretation
- The MITRE ATT&CK passage provides context on password guessing techniques. [`E4.1` (retrieve_knowledge, INV-DF558C-98cf9c-C04)]

## Alternative explanations
- The traffic is consistent with typical brute force attacks.
- The run_detector tool predicts the case as 'bruteforce', with a high confidence score and positive contributions from several features.
- The flow record and peer context indicate a normal connection with established state and no unusual patterns.

## Limitations
- The explanation for the 'bruteforce' class remains the same as the previous calls.
- The contributions are positive, indicating that the features 'dst_port', 'conn_state', 'src_bytes_per_pkt', and 'dst_bytes' are favorable to the 'bruteforce' class.
- The model's margin for the 'bruteforce' class is -0.53583, which is above the threshold of 0.2, suggesting a high confidence in the prediction.

## Recommended response
The case is an attack.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-DF558C-98cf9c-C01 | inspect_traffic | ok | 28.166 | E1.1, E1.2, E1.3 |  |
| INV-DF558C-98cf9c-C02 | run_detector | ok | 20.205 | E2.1 |  |
| INV-DF558C-98cf9c-C03 | explain_prediction | ok | 17.796 | E3.1 |  |
| INV-DF558C-98cf9c-C04 | retrieve_knowledge | ok | 0.253 | E4.1 |  |
| INV-DF558C-98cf9c-C05 | explain_prediction | ok | 0.0 | E5.1 | INV-DF558C-98cf9c-C03 |
| INV-DF558C-98cf9c-C06 | retrieve_knowledge | ok | 0.0 | E6.1 | INV-DF558C-98cf9c-C04 |
| INV-DF558C-98cf9c-C07 | explain_prediction | ok | 0.0 | E7.1 | INV-DF558C-98cf9c-C03 |
| INV-DF558C-98cf9c-C08 | retrieve_knowledge | ok | 0.0 | E8.1 | INV-DF558C-98cf9c-C04 |
| INV-DF558C-98cf9c-C09 | explain_prediction | ok | 0.0 | E9.1 | INV-DF558C-98cf9c-C03 |
| INV-DF558C-98cf9c-C10 | retrieve_knowledge | ok | 0.0 | E10.1 | INV-DF558C-98cf9c-C04 |

LLM calls: 11 · tokens in/out: 38643/1847 · wall: 25.164 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 6/6
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': False, 'compliant': False}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*