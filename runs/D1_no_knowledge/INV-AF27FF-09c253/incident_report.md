# Incident Report — CASE-AF27FF

*Investigation `INV-AF27FF-09c253` · run `diagnostic:retrieve_knowledge` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | bruteforce |
| Severity | low |
| Confidence in assessment | medium |
| Human review recommended | False |

## Summary
The traffic shows an FTP connection with a short duration and unusual fields like 'service' and 'history'. The detector predicts 'bruteforce' with high confidence.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows an FTP connection with a short duration and unusual fields like 'service' and 'history'. [`E1.1` (inspect_traffic, INV-AF27FF-09c253-C01), `E1.2` (inspect_traffic, INV-AF27FF-09c253-C01), `E1.3` (inspect_traffic, INV-AF27FF-09c253-C01)]

### Detector evidence
- The detector predicts 'bruteforce' with high confidence. [`E2.1` (run_detector, INV-AF27FF-09c253-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The model supports the 'bruteforce' class with strong contributions from 'service', 'dst_port', and 'conn_state'. [`E3.1` (explain_prediction, INV-AF27FF-09c253-C03)]

## Alternative explanations
- Benign FTP traffic
- Probing or scanning

## Limitations
- Knowledge retrieval tool unavailable
- Single-flow view
- Close margin

## Recommended response
Implement rate limiting and monitor FTP traffic

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-AF27FF-09c253-C01 | inspect_traffic | ok | 61.082 | E1.1, E1.2, E1.3 |  |
| INV-AF27FF-09c253-C02 | run_detector | ok | 117.827 | E2.1 |  |
| INV-AF27FF-09c253-C03 | explain_prediction | ok | 21.357 | E3.1 |  |
| INV-AF27FF-09c253-C04 | retrieve_knowledge | unavailable | 0.0 |  |  |

LLM calls: 6 · tokens in/out: 21143/1172 · wall: 60.312 s

## Validation
- Required tools complete: **False** ['retrieve_knowledge']
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/3
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*