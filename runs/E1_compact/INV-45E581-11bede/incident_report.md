# Incident Report — CASE-45E581

*Investigation `INV-45E581-11bede` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | low |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows a single connection attempt to port 21114 with 289 peer flows, which is unusual. The model suggests 'benign' but the evidence is weak.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Single connection attempt (S0) to port 21114 [`E1.1` (inspect_traffic, INV-45E581-11bede-C01)]
- 289 peer flows to the same destination [`E1.3` (inspect_traffic, INV-45E581-11bede-C01)]

### Detector evidence
- Model predicts 'benign' with a score of 0.43 [`E2.1` (run_detector, INV-45E581-11bede-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Features support 'bruteforce' class [`E3.1` (explain_prediction, INV-45E581-11bede-C03)]

### Security interpretation
- Passages suggest network scan or direct network flood [`E4.1` (retrieve_knowledge, INV-45E581-11bede-C04), `E4.2` (retrieve_knowledge, INV-45E581-11bede-C04)] — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html) — passage `T1498.001-3`: [MITRE ATT&CK T1498.001 Network Denial of Service: Direct Network Flood](https://attack.mitre.org/techniques/T1498/001/)

## Alternative explanations
- Benign activity with 289 peer flows
- Network scan or direct network flood

## Limitations
- Weak evidence (top score < 0.6, margin < 0.2)
- Single-flow view
- No timestamps

## Recommended response
Monitor the network for further activity and consider human review.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-45E581-11bede-C01 | inspect_traffic | ok | 29.71 | E1.1, E1.2, E1.3 |  |
| INV-45E581-11bede-C02 | run_detector | ok | 24.315 | E2.1 |  |
| INV-45E581-11bede-C03 | explain_prediction | ok | 22.875 | E3.1 |  |
| INV-45E581-11bede-C04 | retrieve_knowledge | ok | 0.583 | E4.1, E4.2 |  |

LLM calls: 5 · tokens in/out: 11588/1084 · wall: 50.102 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 6/6
- Unsupported findings (automated): 0/5
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': True, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*