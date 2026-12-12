# Incident Report — CASE-20F2F7

*Investigation `INV-20F2F7-1ad1bf` · run `diagnostic:retrieve_knowledge` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | none |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows typical DNS query behavior, but the detector predicts 'ddos' with a weak margin. Additional context is needed.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows typical DNS query behavior. [`E1.1` (inspect_traffic, INV-20F2F7-1ad1bf-C01), `E1.2` (inspect_traffic, INV-20F2F7-1ad1bf-C01), `E1.3` (inspect_traffic, INV-20F2F7-1ad1bf-C01)]

### Detector evidence
- The detector predicts 'ddos' with a weak margin. [`E2.1` (run_detector, INV-20F2F7-1ad1bf-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The model supports the prediction with high 'files_total_bytes' and 'duration' values. [`E3.1` (explain_prediction, INV-20F2F7-1ad1bf-C03)]

## Alternative explanations
- Benign DNS query
- Dos attack

## Limitations
- Knowledge retrieval tool unavailable
- Weak evidence from detector
- Conflicting observations

## Recommended response
Review the case with a human analyst

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-20F2F7-1ad1bf-C01 | inspect_traffic | ok | 37.741 | E1.1, E1.2, E1.3 |  |
| INV-20F2F7-1ad1bf-C02 | run_detector | ok | 90.767 | E2.1 |  |
| INV-20F2F7-1ad1bf-C03 | explain_prediction | ok | 22.97 | E3.1 |  |
| INV-20F2F7-1ad1bf-C04 | retrieve_knowledge | unavailable | 0.0 |  |  |

LLM calls: 5 · tokens in/out: 16393/724 · wall: 40.683 s

## Validation
- Required tools complete: **False** ['retrieve_knowledge']
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/3
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*