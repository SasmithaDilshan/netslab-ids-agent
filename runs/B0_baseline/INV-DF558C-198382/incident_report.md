# Incident Report — CASE-DF558C

*Investigation `INV-DF558C-198382` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | low |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows typical UDP behavior, but the model's prediction is weak. The knowledge suggests potential for scans or DoS attacks, but the evidence is insufficient to make a definitive decision.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows typical UDP behavior with small packet sizes and a single destination port. [`E1.1` (inspect_traffic, INV-DF558C-198382-C01), `E1.2` (inspect_traffic, INV-DF558C-198382-C01), `E1.3` (inspect_traffic, INV-DF558C-198382-C01)]

### Detector evidence
- The model predicts 'bruteforce' with weak confidence. [`E2.1` (run_detector, INV-DF558C-198382-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The model supports 'bruteforce' with several features, but the overall contribution is weak. [`E3.1` (explain_prediction, INV-DF558C-198382-C03)]

### Security interpretation
- The traffic could be associated with scans or denial of service attacks, but the evidence is insufficient. [`E4.1` (retrieve_knowledge, INV-DF558C-198382-C04), `E4.2` (retrieve_knowledge, INV-DF558C-198382-C04), `E4.3` (retrieve_knowledge, INV-DF558C-198382-C04)] — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html) — passage `T1498.001-3`: [MITRE ATT&CK T1498.001 Network Denial of Service: Direct Network Flood](https://attack.mitre.org/techniques/T1498/001/) — passage `ZEEK-CONN-4`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

## Alternative explanations
- Benign UDP traffic
- Port scanning

## Limitations
- Weak model confidence
- Insufficient evidence to make a definitive decision

## Recommended response
Monitor the traffic and perform a human review.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-DF558C-198382-C01 | inspect_traffic | ok | 56.601 | E1.1, E1.2, E1.3 |  |
| INV-DF558C-198382-C02 | run_detector | ok | 23.754 | E2.1 |  |
| INV-DF558C-198382-C03 | explain_prediction | ok | 39.96 | E3.1 |  |
| INV-DF558C-198382-C04 | retrieve_knowledge | ok | 2.485 | E4.1, E4.2, E4.3 |  |

LLM calls: 5 · tokens in/out: 16748/875 · wall: 49.015 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 8/8
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*