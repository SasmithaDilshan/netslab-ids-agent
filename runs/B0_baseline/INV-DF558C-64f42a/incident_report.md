# Incident Report — CASE-DF558C

*Investigation `INV-DF558C-64f42a` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | low |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows typical UDP patterns, but the model's weak confidence and the knowledge suggest benign activity or network scanning. More context is needed.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows typical UDP patterns with small packet sizes and a single destination port 3478. [`E1.1` (inspect_traffic, INV-DF558C-64f42a-C01), `E1.2` (inspect_traffic, INV-DF558C-64f42a-C01), `E1.3` (inspect_traffic, INV-DF558C-64f42a-C01)]

### Detector evidence
- The model predicts 'bruteforce' with weak confidence. [`E2.1` (run_detector, INV-DF558C-64f42a-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The model supports the 'bruteforce' class with features like destination port and packet size, but the overall contribution is weak. [`E3.1` (explain_prediction, INV-DF558C-64f42a-C03)]

### Security interpretation
- The traffic could be benign or a form of network scanning, as suggested by the knowledge retrieved. [`E4.1` (retrieve_knowledge, INV-DF558C-64f42a-C04), `E4.2` (retrieve_knowledge, INV-DF558C-64f42a-C04), `E4.3` (retrieve_knowledge, INV-DF558C-64f42a-C04)] — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html) — passage `T1498.001-3`: [MITRE ATT&CK T1498.001 Network Denial of Service: Direct Network Flood](https://attack.mitre.org/techniques/T1498/001/) — passage `ZEEK-CONN-4`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

## Alternative explanations
- benign UDP traffic
- network scanning

## Limitations
- single-flow view
- weak model confidence
- insufficient context

## Recommended response
Monitor the traffic and gather more context before taking action.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-DF558C-64f42a-C01 | inspect_traffic | ok | 50.305 | E1.1, E1.2, E1.3 |  |
| INV-DF558C-64f42a-C02 | run_detector | ok | 56.555 | E2.1 |  |
| INV-DF558C-64f42a-C03 | explain_prediction | ok | 30.019 | E3.1 |  |
| INV-DF558C-64f42a-C04 | retrieve_knowledge | ok | 0.382 | E4.1, E4.2, E4.3 |  |

LLM calls: 5 · tokens in/out: 16723/841 · wall: 48.68 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 8/8
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*