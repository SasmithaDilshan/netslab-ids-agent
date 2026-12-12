# Incident Report — CASE-4C109E

*Investigation `INV-4C109E-459c3a` · run `standard` · status **complete** · agent `qwen2.5:1.5b-instruct` (1.5B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | high |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The ddos class is predicted with a high confidence score and a large margin, supported by several features.

## Key findings and evidence
### Detector evidence
- The ddos class is predicted with a high confidence score and a large margin, supported by several features. [`E2.1` (run_detector, INV-4C109E-459c3a-C02), `E3.1` (explain_prediction, INV-4C109E-459c3a-C03)]

### Model explanation (TreeSHAP, raw log-odds)
- The ddos class is opposed by several features. [`E5.1` (explain_prediction, INV-4C109E-459c3a-C05), `E7.1` (explain_prediction, INV-4C109E-459c3a-C07)]
- The ddos class is opposed by several features. [`E6.1` (retrieve_knowledge, INV-4C109E-459c3a-C06), `E8.1` (retrieve_knowledge, INV-4C109E-459c3a-C08)]
- The ddos class is opposed by several features. [`E9.1` (explain_prediction, INV-4C109E-459c3a-C09), `E10.1` (retrieve_knowledge, INV-4C109E-459c3a-C10)]

## Alternative explanations
- The ddos class is predicted with a high confidence score and a large margin, supported by several features.
- The ddos class is opposed by several features.
- The ddos class is opposed by several features.
- The ddos class is opposed by several features.

## Limitations
- The ddos class is predicted with a high confidence score and a large margin, supported by several features.
- The ddos class is opposed by several features.
- The ddos class is opposed by several features.
- The ddos class is opposed by several features.

## Recommended response
The ddos class is predicted with a high confidence score and a large margin, supported by several features.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-4C109E-459c3a-C01 | inspect_traffic | ok | 87.682 | E1.1, E1.2, E1.3 |  |
| INV-4C109E-459c3a-C02 | run_detector | ok | 53.646 | E2.1 |  |
| INV-4C109E-459c3a-C03 | explain_prediction | ok | 15.965 | E3.1 |  |
| INV-4C109E-459c3a-C04 | retrieve_knowledge | ok | 1.877 | E4.1, E4.2 |  |
| INV-4C109E-459c3a-C05 | explain_prediction | ok | 19.979 | E5.1 |  |
| INV-4C109E-459c3a-C06 | retrieve_knowledge | ok | 0.169 | E6.1, E6.2 |  |
| INV-4C109E-459c3a-C07 | explain_prediction | ok | 15.946 | E7.1 |  |
| INV-4C109E-459c3a-C08 | retrieve_knowledge | ok | 0.322 | E8.1, E8.2 |  |
| INV-4C109E-459c3a-C09 | explain_prediction | ok | 40.228 | E9.1 |  |
| INV-4C109E-459c3a-C10 | retrieve_knowledge | ok | 0.244 | E10.1, E10.2 |  |

LLM calls: 12 · tokens in/out: 44014/1483 · wall: 22.162 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 8/8
- Unsupported findings (automated): 1/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*