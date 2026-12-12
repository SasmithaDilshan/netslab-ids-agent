# Incident Report — CASE-E590B8

*Investigation `INV-E590B8-07a4c9` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | none |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows a single UDP connection attempt with no replies, typical of benign traffic. The model is uncertain, and the explanation is mixed. Further human review is recommended.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows a single UDP connection attempt with no replies. [`E1.1` (inspect_traffic, INV-E590B8-07a4c9-C01)]

### Detector evidence
- The model predicts 'bruteforce' with low confidence. [`E2.1` (run_detector, INV-E590B8-07a4c9-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The explanation supports 'ddos' but is opposed by the connection state 'S0'. [`E3.1` (explain_prediction, INV-E590B8-07a4c9-C03)]

### Security interpretation
- The knowledge indicates that direct network floods can be detected by unusually high-rate traffic to a single destination, but this case does not match that pattern. [`E4.1` (retrieve_knowledge, INV-E590B8-07a4c9-C04), `E4.2` (retrieve_knowledge, INV-E590B8-07a4c9-C04)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `T1498.001-3`: [MITRE ATT&CK T1498.001 Network Denial of Service: Direct Network Flood](https://attack.mitre.org/techniques/T1498/001/)

## Alternative explanations
- Benign traffic
- Probing or scanning

## Limitations
- The model is uncertain with a low confidence score and a small margin.
- The traffic shows a single UDP connection attempt with no replies, which is typical of benign traffic.

## Recommended response
Monitor the traffic and perform a human review.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-E590B8-07a4c9-C01 | inspect_traffic | ok | 109.424 | E1.1, E1.2, E1.3 |  |
| INV-E590B8-07a4c9-C02 | run_detector | ok | 47.006 | E2.1 |  |
| INV-E590B8-07a4c9-C03 | explain_prediction | ok | 25.786 | E3.1 |  |
| INV-E590B8-07a4c9-C04 | retrieve_knowledge | ok | 0.531 | E4.1, E4.2 |  |

LLM calls: 5 · tokens in/out: 11469/957 · wall: 45.374 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': True, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*