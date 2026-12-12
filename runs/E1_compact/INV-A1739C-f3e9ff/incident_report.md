# Incident Report — CASE-A1739C

*Investigation `INV-A1739C-f3e9ff` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | probe |
| Severity | low |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows a single UDP connection attempt to port 10729 with low source bytes, which is consistent with a network probe or scan. The model and explanations support this, and the knowledge retrieved confirms this behavior. However, the value of 'src_ip_bytes' is outside the typical range of benign flows, indicating a conflict.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Single UDP connection attempt to port 10729 with low source bytes. [`E1.1` (inspect_traffic, INV-A1739C-f3e9ff-C01), `E1.2` (inspect_traffic, INV-A1739C-f3e9ff-C01), `E5.1` (inspect_traffic, INV-A1739C-f3e9ff-C05)]

### Detector evidence
- High confidence in 'probe' class from the model. [`E2.1` (run_detector, INV-A1739C-f3e9ff-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Significant contributions from destination port, source bytes per packet, duration, and byte ratio support the 'probe' class. [`E3.1` (explain_prediction, INV-A1739C-f3e9ff-C03)]

### Security interpretation
- Network service discovery is reconnaissance in which an adversary enumerates services on remote hosts, typically with port scanners such as Nmap or masscan. [`E4.1` (retrieve_knowledge, INV-A1739C-f3e9ff-C04)] — passage `T1046-1`: [MITRE ATT&CK T1046 Network Service Discovery](https://attack.mitre.org/techniques/T1046/)

## Alternative explanations

## Limitations
- value of 'src_ip_bytes' is outside the typical range of benign flows

## Recommended response
Monitor the network for further probes or scans.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-A1739C-f3e9ff-C01 | inspect_traffic | ok | 31.075 | E1.1, E1.2, E1.3 |  |
| INV-A1739C-f3e9ff-C02 | run_detector | ok | 36.221 | E2.1 |  |
| INV-A1739C-f3e9ff-C03 | explain_prediction | ok | 29.876 | E3.1 |  |
| INV-A1739C-f3e9ff-C04 | retrieve_knowledge | ok | 0.354 | E4.1, E4.2 |  |
| INV-A1739C-f3e9ff-C05 | inspect_traffic | ok | 2.559 | E5.1, E5.2 |  |

LLM calls: 7 · tokens in/out: 19555/1453 · wall: 67.228 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 6/6
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*