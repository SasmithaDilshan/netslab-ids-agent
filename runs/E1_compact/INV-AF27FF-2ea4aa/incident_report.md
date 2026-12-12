# Incident Report — CASE-AF27FF

*Investigation `INV-AF27FF-2ea4aa` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | bruteforce |
| Severity | low |
| Confidence in assessment | medium |
| Human review recommended | False |

## Summary
The traffic shows a rare FTP connection pattern and uncommon destination port, which aligns with a brute force attack. The model predicts 'bruteforce' with high confidence.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows a rare FTP connection pattern and uncommon destination port. [`E1.1` (inspect_traffic, INV-AF27FF-2ea4aa-C01), `E1.2` (inspect_traffic, INV-AF27FF-2ea4aa-C01), `E1.3` (inspect_traffic, INV-AF27FF-2ea4aa-C01)]

### Detector evidence
- The model predicts 'bruteforce' with high confidence. [`E2.1` (run_detector, INV-AF27FF-2ea4aa-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The traffic pattern supports the model's prediction of a brute force attack. [`E3.1` (explain_prediction, INV-AF27FF-2ea4aa-C03)] — passage `T1110.001-1`: [MITRE ATT&CK T1110.001 Brute Force: Password Guessing](https://attack.mitre.org/techniques/T1110/001/)

### Security interpretation
- The peer context indicates a high share of similar connections, which could suggest a scan or probe. [] — passage `T1110.001-1`: [MITRE ATT&CK T1110.001 Brute Force: Password Guessing](https://attack.mitre.org/techniques/T1110/001/) — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html)  ⚠️ validator: ['no_evidence_cited']

## Alternative explanations
- A scan or probe with many short flows and REJ/S0-like states.

## Limitations
- Peer context suggests a scan or probe, conflicting with the model's prediction

## Recommended response
Implement rate limiting and monitor for further signs of malicious activity.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-AF27FF-2ea4aa-C01 | inspect_traffic | ok | 27.638 | E1.1, E1.2, E1.3 |  |
| INV-AF27FF-2ea4aa-C02 | run_detector | ok | 47.828 | E2.1 |  |
| INV-AF27FF-2ea4aa-C03 | explain_prediction | ok | 29.36 | E3.1 |  |
| INV-AF27FF-2ea4aa-C04 | retrieve_knowledge | ok | 0.316 | E4.1, E4.2 |  |

LLM calls: 6 · tokens in/out: 16023/1332 · wall: 60.868 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 5/5
- Unsupported findings (automated): 1/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*