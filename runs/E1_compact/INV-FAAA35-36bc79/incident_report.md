# Incident Report — CASE-FAAA35

*Investigation `INV-FAAA35-36bc79` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | low |
| Confidence in assessment | medium |
| Human review recommended | True |

## Summary
The traffic shows patterns that could be indicative of a brute force attack, but the model's confidence is weak. Further human review is recommended.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows a history with many retransmissions and a FIN packet. [`E1.1` (inspect_traffic, INV-FAAA35-36bc79-C01), `E1.2` (inspect_traffic, INV-FAAA35-36bc79-C01)]

### Detector evidence
- The model predicts 'bruteforce' with a high score but a weak margin. [`E2.1` (run_detector, INV-FAAA35-36bc79-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The traffic shows a high byte count per packet, supporting the 'bruteforce' class. [`E3.1` (explain_prediction, INV-FAAA35-36bc79-C03)]

### Security interpretation
- The traffic pattern aligns with the description of a brute force attack. [`E4.1` (retrieve_knowledge, INV-FAAA35-36bc79-C04)] — passage `T1110.001-1`: [MITRE ATT&CK T1110.001 Brute Force: Password Guessing](https://attack.mitre.org/techniques/T1110/001/)

## Alternative explanations
- It could be a benign HTTP request with a high byte count per packet.
- It could be a slowloris DDoS attack, which also involves long-lived HTTP connections.

## Limitations
- The model's confidence is weak with a margin of 0.13.
- The traffic could be a benign HTTP request with a high byte count per packet.

## Recommended response
Human review is recommended to confirm the nature of the traffic.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-FAAA35-36bc79-C01 | inspect_traffic | ok | 30.866 | E1.1, E1.2, E1.3 |  |
| INV-FAAA35-36bc79-C02 | run_detector | ok | 28.377 | E2.1 |  |
| INV-FAAA35-36bc79-C03 | explain_prediction | ok | 26.221 | E3.1 |  |
| INV-FAAA35-36bc79-C04 | retrieve_knowledge | ok | 0.421 | E4.1, E4.2 |  |

LLM calls: 5 · tokens in/out: 11700/865 · wall: 40.619 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*