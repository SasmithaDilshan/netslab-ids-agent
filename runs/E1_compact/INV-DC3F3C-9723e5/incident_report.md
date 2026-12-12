# Incident Report — CASE-DC3F3C

*Investigation `INV-DC3F3C-9723e5` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | none |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows a single HTTPS connection with no file transfers, which is typical for benign activity. The model's prediction of 'dos' is not strongly supported.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Single connection to port 443 with no file transfers, typical for HTTPS [`E1.1` (inspect_traffic, INV-DC3F3C-9723e5-C01), `E1.2` (inspect_traffic, INV-DC3F3C-9723e5-C01), `E1.3` (inspect_traffic, INV-DC3F3C-9723e5-C01)] — passage `T1046-1`: [MITRE ATT&CK T1046 Network Service Discovery](https://attack.mitre.org/techniques/T1046/) — passage `T1498.001-3`: [MITRE ATT&CK T1498.001 Network Denial of Service: Direct Network Flood](https://attack.mitre.org/techniques/T1498/001/)

### Detector evidence
- Model predicts 'dos' with low confidence [`E2.1` (run_detector, INV-DC3F3C-9723e5-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Model supports 'dos' due to destination port 443 and lack of file transfers [`E3.1` (explain_prediction, INV-DC3F3C-9723e5-C03)]

### Security interpretation
- Single connection to port 443 is typical for network service discovery [`E4.1` (retrieve_knowledge, INV-DC3F3C-9723e5-C04), `E4.2` (retrieve_knowledge, INV-DC3F3C-9723e5-C04)] — passage `T1046-1`: [MITRE ATT&CK T1046 Network Service Discovery](https://attack.mitre.org/techniques/T1046/) — passage `T1498.001-3`: [MITRE ATT&CK T1498.001 Network Denial of Service: Direct Network Flood](https://attack.mitre.org/techniques/T1498/001/)  ⚠️ validator: ['unverified_number:443']

## Alternative explanations
- Network service discovery
- Web request

## Limitations
- Single-flow view
- Weak model evidence

## Recommended response
Monitor the traffic and consider human review

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-DC3F3C-9723e5-C01 | inspect_traffic | ok | 40.578 | E1.1, E1.2, E1.3 |  |
| INV-DC3F3C-9723e5-C02 | run_detector | ok | 45.776 | E2.1 |  |
| INV-DC3F3C-9723e5-C03 | explain_prediction | ok | 29.135 | E3.1 |  |
| INV-DC3F3C-9723e5-C04 | retrieve_knowledge | ok | 0.514 | E4.1, E4.2 |  |

LLM calls: 6 · tokens in/out: 15380/1264 · wall: 59.709 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 7/7
- Unsupported findings (automated): 1/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*