# Incident Report — CASE-FE6947

*Investigation `INV-FE6947-0ff5ee` · run `diagnostic:retrieve_knowledge` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **benign** |
| Suspected class | benign |
| Severity | low |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows typical HTTP behavior, and the model is highly confident this is benign activity.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows typical HTTP behavior with normal connection state and benign packet counts. [`E1.1` (inspect_traffic, INV-FE6947-0ff5ee-C01), `E1.2` (inspect_traffic, INV-FE6947-0ff5ee-C01), `E1.3` (inspect_traffic, INV-FE6947-0ff5ee-C01)]

### Detector evidence
- The model is highly confident this is benign activity. [`E2.1` (run_detector, INV-FE6947-0ff5ee-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Features like `http_trans_depth` and `dst_bytes_per_pkt` support the benign class. [`E3.1` (explain_prediction, INV-FE6947-0ff5ee-C03)]

## Alternative explanations
- HTTP probe or scan

## Limitations
- knowledge retrieval tool unavailable

## Recommended response
Monitor the traffic for any unusual activity.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-FE6947-0ff5ee-C01 | inspect_traffic | ok | 49.382 | E1.1, E1.2, E1.3 |  |
| INV-FE6947-0ff5ee-C02 | run_detector | ok | 85.615 | E2.1 |  |
| INV-FE6947-0ff5ee-C03 | explain_prediction | ok | 21.541 | E3.1 |  |
| INV-FE6947-0ff5ee-C04 | retrieve_knowledge | unavailable | 0.0 |  |  |

LLM calls: 5 · tokens in/out: 16756/701 · wall: 40.335 s

## Validation
- Required tools complete: **False** ['retrieve_knowledge']
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/3
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*