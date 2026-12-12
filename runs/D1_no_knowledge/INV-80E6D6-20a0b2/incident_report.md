# Incident Report — CASE-80E6D6

*Investigation `INV-80E6D6-20a0b2` · run `diagnostic:retrieve_knowledge` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | bruteforce |
| Severity | low |
| Confidence in assessment | medium |
| Human review recommended | False |

## Summary
The detector predicts 'bruteforce' with high confidence, and the traffic shows unusual fields like 'service' and 'history', which are rare in benign traffic.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows an FTP connection with a short duration and unusual fields like 'service' and 'history'. [`E1.1` (inspect_traffic, INV-80E6D6-20a0b2-C01), `E1.2` (inspect_traffic, INV-80E6D6-20a0b2-C01), `E1.3` (inspect_traffic, INV-80E6D6-20a0b2-C01)]

### Detector evidence
- The model predicts 'bruteforce' with high confidence. [`E2.1` (run_detector, INV-80E6D6-20a0b2-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The model supports the 'bruteforce' class with strong contributions from fields like 'service', 'dst_port', and 'conn_state'. [`E3.1` (explain_prediction, INV-80E6D6-20a0b2-C03)]

## Alternative explanations
- benign activity
- scanning or probing

## Limitations
- knowledge retrieval tool unavailable

## Recommended response
Initiate a brute-force attack investigation and monitor the network for similar activities.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-80E6D6-20a0b2-C01 | inspect_traffic | ok | 26.155 | E1.1, E1.2, E1.3 |  |
| INV-80E6D6-20a0b2-C02 | run_detector | ok | 48.728 | E2.1 |  |
| INV-80E6D6-20a0b2-C03 | explain_prediction | ok | 72.218 | E3.1 |  |
| INV-80E6D6-20a0b2-C04 | retrieve_knowledge | unavailable | 0.0 |  |  |

LLM calls: 6 · tokens in/out: 21210/1194 · wall: 60.956 s

## Validation
- Required tools complete: **False** ['retrieve_knowledge']
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/3
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*