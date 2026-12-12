# Incident Report — CASE-A1739C

*Investigation `INV-A1739C-4c7fa6` · run `diagnostic:retrieve_knowledge` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | probe |
| Severity | low |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows a single UDP connection attempt to a non-well-known port, consistent with probing behavior. The detector and model are very confident in this classification.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Single UDP connection attempt to non-well-known port [`E1.1` (inspect_traffic, INV-A1739C-4c7fa6-C01), `E1.2` (inspect_traffic, INV-A1739C-4c7fa6-C01), `E1.3` (inspect_traffic, INV-A1739C-4c7fa6-C01)]

### Detector evidence
- Very high confidence in probe class [`E2.1` (run_detector, INV-A1739C-4c7fa6-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Supports probe class [`E3.1` (explain_prediction, INV-A1739C-4c7fa6-C03)]

## Alternative explanations
- Benign network scan or probe
- Network diagnostic or testing

## Limitations
- Knowledge retrieval tool unavailable

## Recommended response
Monitor the network for further probes or suspicious activity

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-A1739C-4c7fa6-C01 | inspect_traffic | ok | 84.474 | E1.1, E1.2, E1.3 |  |
| INV-A1739C-4c7fa6-C02 | run_detector | ok | 79.396 | E2.1 |  |
| INV-A1739C-4c7fa6-C03 | explain_prediction | ok | 17.815 | E3.1 |  |
| INV-A1739C-4c7fa6-C04 | retrieve_knowledge | unavailable | 0.0 |  |  |

LLM calls: 5 · tokens in/out: 15846/645 · wall: 37.765 s

## Validation
- Required tools complete: **False** ['retrieve_knowledge']
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/3
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*