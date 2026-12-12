# Incident Report — CASE-E590B8

*Investigation `INV-E590B8-5dca69` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | low |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows a single UDP connection attempt to port 1900, which is typical of benign network service discovery or port scanning. However, the model's prediction is weak, and the traffic could also be part of a brute force attack.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Single UDP connection attempt to port 1900 with no replies. [`E1.1` (inspect_traffic, INV-E590B8-5dca69-C01)]

### Detector evidence
- Model predicts 'bruteforce' with a weak margin. [`E2.1` (run_detector, INV-E590B8-5dca69-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Connection state S0 supports the model's prediction. [`E3.1` (explain_prediction, INV-E590B8-5dca69-C03)]

### Security interpretation
- Traffic pattern consistent with network service discovery or port scanning. [`E4.1` (retrieve_knowledge, INV-E590B8-5dca69-C04), `E4.2` (retrieve_knowledge, INV-E590B8-5dca69-C04)] — passage `T1046-1`: [MITRE ATT&CK T1046 Network Service Discovery](https://attack.mitre.org/techniques/T1046/) — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html)

## Alternative explanations
- Benign network service discovery or port scanning.
- Brute force attack with weak evidence.

## Limitations
- Weak model confidence.
- Single flow view.
- No timestamps.

## Recommended response
Monitor the traffic and consider human review.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-E590B8-5dca69-C01 | inspect_traffic | ok | 48.172 | E1.1, E1.2, E1.3 |  |
| INV-E590B8-5dca69-C02 | run_detector | ok | 46.632 | E2.1 |  |
| INV-E590B8-5dca69-C03 | explain_prediction | ok | 26.152 | E3.1 |  |
| INV-E590B8-5dca69-C04 | retrieve_knowledge | ok | 0.286 | E4.1, E4.2 |  |

LLM calls: 5 · tokens in/out: 11413/818 · wall: 38.293 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*