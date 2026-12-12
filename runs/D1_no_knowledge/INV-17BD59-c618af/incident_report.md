# Incident Report — CASE-17BD59

*Investigation `INV-17BD59-c618af` · run `diagnostic:retrieve_knowledge` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | high |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows characteristics of a DDoS attack, with a high byte count and RSTRH connection state, supported by the model and explanation.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Connection state RSTRH is rare in benign flows. [`E1.1` (inspect_traffic, INV-17BD59-c618af-C01), `E1.2` (inspect_traffic, INV-17BD59-c618af-C01)]
- High byte counts are outside the typical range. [`E1.2` (inspect_traffic, INV-17BD59-c618af-C01)]

### Detector evidence
- The model predicts DDoS with high confidence. [`E2.1` (run_detector, INV-17BD59-c618af-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The explanation supports the DDoS prediction. [`E3.1` (explain_prediction, INV-17BD59-c618af-C03)]

## Alternative explanations

## Limitations
- Knowledge retrieval tool unavailable

## Recommended response
Implement rate limiting and traffic filtering to mitigate potential DDoS attacks.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-17BD59-c618af-C01 | inspect_traffic | ok | 54.065 | E1.1, E1.2, E1.3 |  |
| INV-17BD59-c618af-C02 | run_detector | ok | 89.969 | E2.1 |  |
| INV-17BD59-c618af-C03 | explain_prediction | ok | 22.284 | E3.1 |  |
| INV-17BD59-c618af-C04 | retrieve_knowledge | unavailable | 0.0 |  |  |

LLM calls: 5 · tokens in/out: 16454/755 · wall: 42.089 s

## Validation
- Required tools complete: **False** ['retrieve_knowledge']
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*