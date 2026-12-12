# Incident Report — CASE-45E581

*Investigation `INV-45E581-db23cc` · run `diagnostic:retrieve_knowledge` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | none |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows a rare connection state and low packet count, but the detector's confidence is low, and the explanation does not strongly support any class.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Connection attempt with rare connection state 'S0' and low number of packets. [`E1.1` (inspect_traffic, INV-45E581-db23cc-C01), `E1.2` (inspect_traffic, INV-45E581-db23cc-C01), `E1.3` (inspect_traffic, INV-45E581-db23cc-C01)]

### Detector evidence
- Detector predicts 'benign' with low confidence. [`E2.1` (run_detector, INV-45E581-db23cc-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Explanation supports 'bruteforce' class but margin is small. [`E3.1` (explain_prediction, INV-45E581-db23cc-C03)]

## Alternative explanations
- benign activity
- probing activity

## Limitations
- knowledge retrieval tool unavailable
- single-flow view
- low confidence in detector

## Recommended response
Human review recommended

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-45E581-db23cc-C01 | inspect_traffic | ok | 41.302 | E1.1, E1.2, E1.3 |  |
| INV-45E581-db23cc-C02 | run_detector | ok | 41.651 | E2.1 |  |
| INV-45E581-db23cc-C03 | explain_prediction | ok | 27.263 | E3.1 |  |
| INV-45E581-db23cc-C04 | retrieve_knowledge | unavailable | 0.0 |  |  |

LLM calls: 5 · tokens in/out: 16201/650 · wall: 37.191 s

## Validation
- Required tools complete: **False** ['retrieve_knowledge']
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/3
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': True, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*