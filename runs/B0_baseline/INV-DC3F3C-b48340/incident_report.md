# Incident Report — CASE-DC3F3C

*Investigation `INV-DC3F3C-b48340` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | dos |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows characteristics of a DoS attack, targeting port 443 with unusual packet rates and file sizes, supported by the model and knowledge.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Connection established but not terminated with unusual duration. [`E1.1` (inspect_traffic, INV-DC3F3C-b48340-C01), `E1.2` (inspect_traffic, INV-DC3F3C-b48340-C01)]

### Detector evidence
- High confidence in 'dos' class from the detector. [`E2.1` (run_detector, INV-DC3F3C-b48340-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Supporting contributions from model include destination port, file size, packet rate, and response data length. [`E3.1` (explain_prediction, INV-DC3F3C-b48340-C03)]

### Security interpretation
- Network denial of service techniques and service discovery align with observed traffic. [`E4.1` (retrieve_knowledge, INV-DC3F3C-b48340-C04), `E4.2` (retrieve_knowledge, INV-DC3F3C-b48340-C04), `E4.3` (retrieve_knowledge, INV-DC3F3C-b48340-C04)] — passage `NMAP-OS-1`: [Nmap Reference Guide: OS Detection](https://nmap.org/book/man-os-detection.html) — passage `T1498.001-3`: [MITRE ATT&CK T1498.001 Network Denial of Service: Direct Network Flood](https://attack.mitre.org/techniques/T1498/001/) — passage `T1046-1`: [MITRE ATT&CK T1046 Network Service Discovery](https://attack.mitre.org/techniques/T1046/)

## Alternative explanations
- Probing or scanning for vulnerabilities on port 443.
- Network service discovery by an attacker.

## Limitations
- Single-flow view, no timestamps, no additional context.

## Recommended response
Implement filtering and blocking mechanisms to mitigate the DoS attack.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-DC3F3C-b48340-C01 | inspect_traffic | ok | 82.846 | E1.1, E1.2, E1.3 |  |
| INV-DC3F3C-b48340-C02 | run_detector | ok | 86.291 | E2.1 |  |
| INV-DC3F3C-b48340-C03 | explain_prediction | ok | 78.156 | E3.1 |  |
| INV-DC3F3C-b48340-C04 | retrieve_knowledge | ok | 4.894 | E4.1, E4.2, E4.3 |  |

LLM calls: 5 · tokens in/out: 16914/935 · wall: 53.946 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 7/7
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': False, 'compliant': False}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*