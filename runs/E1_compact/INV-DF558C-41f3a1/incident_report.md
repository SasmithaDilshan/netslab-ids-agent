# Incident Report — CASE-DF558C

*Investigation `INV-DF558C-41f3a1` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | none |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows typical benign characteristics, but the detector's prediction of 'bruteforce' is weakly supported. Further human review is recommended.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows a typical benign connection with a short duration and typical benign values. [`E1.1` (inspect_traffic, INV-DF558C-41f3a1-C01), `E1.2` (inspect_traffic, INV-DF558C-41f3a1-C01), `E1.3` (inspect_traffic, INV-DF558C-41f3a1-C01)]

### Detector evidence
- The model predicts 'bruteforce' with a weak margin, supporting the 'benign' class. [`E2.1` (run_detector, INV-DF558C-41f3a1-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The explanation supports the 'benign' class, with contributions from the destination port and connection state. [`E3.1` (explain_prediction, INV-DF558C-41f3a1-C03), `E5.1` (explain_prediction, INV-DF558C-41f3a1-C05)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)
- The explanation slightly opposes the 'benign' class, but the overall margin is weak. [`E3.1` (explain_prediction, INV-DF558C-41f3a1-C03), `E5.1` (explain_prediction, INV-DF558C-41f3a1-C05)]

### Security interpretation
- The destination port 3478 is commonly used for signaling protocols, not typically associated with brute force attacks. [`E4.1` (retrieve_knowledge, INV-DF558C-41f3a1-C04), `E4.2` (retrieve_knowledge, INV-DF558C-41f3a1-C04)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `T1110.001-1`: [MITRE ATT&CK T1110.001 Brute Force: Password Guessing](https://attack.mitre.org/techniques/T1110/001/)  ⚠️ validator: ['unverified_number:3478']

## Alternative explanations
- The traffic could be a benign probe or scan.
- The traffic could be a false positive by the detector.

## Limitations
- The detector's prediction is weakly supported.
- The traffic shows typical benign characteristics.

## Recommended response
Monitor the traffic and perform a manual review.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-DF558C-41f3a1-C01 | inspect_traffic | ok | 42.522 | E1.1, E1.2, E1.3 |  |
| INV-DF558C-41f3a1-C02 | run_detector | ok | 42.475 | E2.1 |  |
| INV-DF558C-41f3a1-C03 | explain_prediction | ok | 17.986 | E3.1 |  |
| INV-DF558C-41f3a1-C04 | retrieve_knowledge | ok | 0.348 | E4.1, E4.2 |  |
| INV-DF558C-41f3a1-C05 | explain_prediction | ok | 67.657 | E5.1 |  |

LLM calls: 7 · tokens in/out: 19447/1653 · wall: 74.804 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 10/10
- Unsupported findings (automated): 1/5
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': True, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*