# Incident Report — CASE-DC3F3C

*Investigation `INV-DC3F3C-74757a` · run `diagnostic:retrieve_knowledge` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | none |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows typical benign behavior, but the model's weak confidence makes it difficult to determine if this is an attack.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The connection state 'S1' and low packet and byte counts are typical of benign activity. [`E1.1` (inspect_traffic, INV-DC3F3C-74757a-C01), `E1.2` (inspect_traffic, INV-DC3F3C-74757a-C01)]

### Detector evidence
- The model predicts 'dos' with a weak margin, indicating uncertainty. [`E2.1` (run_detector, INV-DC3F3C-74757a-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The model supports 'dos' with significant contributions from 'dst_port' and 'files_total_bytes', but opposing contributions exist. [`E3.1` (explain_prediction, INV-DC3F3C-74757a-C03)]

## Alternative explanations
- Benign activity like a quick HTTP request.
- A probe or reconnaissance activity.

## Limitations
- Knowledge retrieval tool unavailable.
- Single-flow view without timestamps.
- Weak model confidence.

## Recommended response
Monitor the case and consider human review.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-DC3F3C-74757a-C01 | inspect_traffic | ok | 34.377 | E1.1, E1.2, E1.3 |  |
| INV-DC3F3C-74757a-C02 | run_detector | ok | 55.334 | E2.1 |  |
| INV-DC3F3C-74757a-C03 | explain_prediction | ok | 20.959 | E3.1 |  |
| INV-DC3F3C-74757a-C04 | retrieve_knowledge | unavailable | 0.0 |  |  |

LLM calls: 5 · tokens in/out: 16626/833 · wall: 46.025 s

## Validation
- Required tools complete: **False** ['retrieve_knowledge']
- Evidence references resolved: 4/4
- Unsupported findings (automated): 0/3
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*