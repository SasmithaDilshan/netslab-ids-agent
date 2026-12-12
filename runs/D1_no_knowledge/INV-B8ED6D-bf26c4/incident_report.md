# Incident Report — CASE-B8ED6D

*Investigation `INV-B8ED6D-bf26c4` · run `diagnostic:retrieve_knowledge` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | medium |
| Confidence in assessment | medium |
| Human review recommended | False |

## Summary
The detector is highly confident in a DDoS attack, and the traffic shows rare patterns such as RSTRH connection state and minimal packet sizes, which are consistent with DDoS behavior.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- RSTRH connection state is rare in benign traffic. [`E1.1` (inspect_traffic, INV-B8ED6D-bf26c4-C01), `E1.2` (inspect_traffic, INV-B8ED6D-bf26c4-C01)]

### Detector evidence
- Detector predicts DDoS with high confidence. [`E2.1` (run_detector, INV-B8ED6D-bf26c4-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- RSTRH connection state and minimal packet sizes support DDoS prediction. [`E3.1` (explain_prediction, INV-B8ED6D-bf26c4-C03)]

## Alternative explanations
- Benign network behavior with rare connection states.
- Network testing or debugging with unusual patterns.

## Limitations
- Knowledge retrieval tool unavailable
- Single-flow view

## Recommended response
Implement rate limiting and monitoring for the affected service to mitigate potential DDoS attacks.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-B8ED6D-bf26c4-C01 | inspect_traffic | ok | 120.081 | E1.1, E1.2, E1.3 |  |
| INV-B8ED6D-bf26c4-C02 | run_detector | ok | 62.526 | E2.1 |  |
| INV-B8ED6D-bf26c4-C03 | explain_prediction | ok | 32.595 | E3.1 |  |
| INV-B8ED6D-bf26c4-C04 | retrieve_knowledge | unavailable | 0.0 |  |  |

LLM calls: 6 · tokens in/out: 21360/1230 · wall: 62.381 s

## Validation
- Required tools complete: **False** ['retrieve_knowledge']
- Evidence references resolved: 4/4
- Unsupported findings (automated): 0/3
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*