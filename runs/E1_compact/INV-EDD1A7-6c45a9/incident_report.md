# Incident Report — CASE-EDD1A7

*Investigation `INV-EDD1A7-6c45a9` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **benign** |
| Suspected class | None |
| Severity | low |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows typical benign HTTP GET requests, and the model and knowledge support a benign classification.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows typical benign HTTP GET requests. [`E1.1` (inspect_traffic, INV-EDD1A7-6c45a9-C01), `E1.2` (inspect_traffic, INV-EDD1A7-6c45a9-C01), `E1.3` (inspect_traffic, INV-EDD1A7-6c45a9-C01)]

### Detector evidence
- The model is highly confident that this traffic is benign. [`E2.1` (run_detector, INV-EDD1A7-6c45a9-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The explanation supports the web class with contributions from HTTP status errors, connection states, and packet sizes. [`E3.1` (explain_prediction, INV-EDD1A7-6c45a9-C03)]

### Security interpretation
- The knowledge suggests that HTTP floods can be a form of attack, but the traffic does not show such behavior. [`E4.1` (retrieve_knowledge, INV-EDD1A7-6c45a9-C04), `E4.2` (retrieve_knowledge, INV-EDD1A7-6c45a9-C04)] — passage `T1499.002-1`: [MITRE ATT&CK T1499.002 Endpoint Denial of Service: Service Exhaustion Flood](https://attack.mitre.org/techniques/T1499/002/) — passage `CROSSLAYER-1`: [Cross-Layer Intrusion Detection in 5G O-RAN: Gains and Limits of Fusing Radio Telemetry with Network Flow Records (arXiv:2606.22450)](https://arxiv.org/abs/2606.22450)

## Alternative explanations
- Benign HTTP GET requests

## Limitations
- Single-flow view
- No timestamps

## Recommended response
No immediate action required, but continue monitoring.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-EDD1A7-6c45a9-C01 | inspect_traffic | ok | 45.81 | E1.1, E1.2, E1.3 |  |
| INV-EDD1A7-6c45a9-C02 | run_detector | ok | 58.211 | E2.1 |  |
| INV-EDD1A7-6c45a9-C03 | explain_prediction | ok | 79.566 | E3.1 |  |
| INV-EDD1A7-6c45a9-C04 | retrieve_knowledge | ok | 0.717 | E4.1, E4.2 |  |

LLM calls: 6 · tokens in/out: 15714/1353 · wall: 63.337 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 7/7
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*