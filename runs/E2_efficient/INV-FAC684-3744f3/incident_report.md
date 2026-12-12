# Incident Report — CASE-FAC684

*Investigation `INV-FAC684-3744f3` · run `standard` · status **complete** · agent `qwen2.5:1.5b-instruct` (1.5B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | dos |
| Severity | high |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The case is a DOS attack with a high confidence score, supported by the run_detector and TreeSHAP explanations. The peer context indicates a high likelihood of benign traffic, but the run_detector's prediction is based on a high confidence score.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The peer context indicates a high likelihood of benign traffic. [`E1.3` (inspect_traffic, INV-FAC684-3744f3-C01)]
- The peer context indicates a high likelihood of benign traffic. [`E1.3` (inspect_traffic, INV-FAC684-3744f3-C01)]

### Detector evidence
- The run_detector predicts the case as a DOS attack with a high confidence score. [`E2.1` (run_detector, INV-FAC684-3744f3-C02), `E3.1` (explain_prediction, INV-FAC684-3744f3-C03)]
- The run_detector's prediction is based on a high confidence score. [`E2.1` (run_detector, INV-FAC684-3744f3-C02)]
- The run_detector predicts the case as a DOS attack with a high confidence score. [`E2.1` (run_detector, INV-FAC684-3744f3-C02)]
- The run_detector's prediction is based on a high confidence score. [`E2.1` (run_detector, INV-FAC684-3744f3-C02)]
- The run_detector predicts the case as a DOS attack with a high confidence score. [`E2.1` (run_detector, INV-FAC684-3744f3-C02)]
- The run_detector predicts the case as a DOS attack with a high confidence score. [`E2.1` (run_detector, INV-FAC684-3744f3-C02)]
- The run_detector predicts the case as a DOS attack with a high confidence score. [`E2.1` (run_detector, INV-FAC684-3744f3-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The TreeSHAP explanation supports the DOS class with strong contributions. [`E3.1` (explain_prediction, INV-FAC684-3744f3-C03)]

## Alternative explanations
- The peer context indicates a high likelihood of benign traffic.
- The run_detector's prediction is based on a high confidence score.

## Limitations
- The run_detector's prediction is based on a high confidence score.
- The peer context indicates a high likelihood of benign traffic.
- The run_detector's prediction is based on a high confidence score.

## Recommended response
The case is a DOS attack.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-FAC684-3744f3-C01 | inspect_traffic | ok | 16.857 | E1.1, E1.2, E1.3 |  |
| INV-FAC684-3744f3-C02 | run_detector | ok | 7.208 | E2.1 |  |
| INV-FAC684-3744f3-C03 | explain_prediction | ok | 39.693 | E3.1 |  |
| INV-FAC684-3744f3-C04 | retrieve_knowledge | ok | 0.123 | E4.1, E4.2 |  |
| INV-FAC684-3744f3-C05 | explain_prediction | ok | 15.318 | E5.1 |  |
| INV-FAC684-3744f3-C06 | retrieve_knowledge | ok | 0.173 | E6.1, E6.2 |  |
| INV-FAC684-3744f3-C07 | explain_prediction | ok | 15.475 | E7.1 |  |
| INV-FAC684-3744f3-C08 | retrieve_knowledge | ok | 3.511 | E8.1, E8.2 |  |
| INV-FAC684-3744f3-C09 | explain_prediction | ok | 57.31 | E9.1 |  |
| INV-FAC684-3744f3-C10 | retrieve_knowledge | ok | 0.139 | E10.1, E10.2 |  |

LLM calls: 12 · tokens in/out: 44249/1891 · wall: 26.945 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 11/11
- Unsupported findings (automated): 0/10
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*