# Incident Report — CASE-C2F106

*Investigation `INV-C2F106-c63e43` · run `diagnostic:retrieve_knowledge` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | web |
| Severity | low |
| Confidence in assessment | medium |
| Human review recommended | False |

## Summary
The traffic shows typical web attack patterns, but the low duration and packet counts are unusual. The model is confident in the 'web' class.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- HTTP request with low duration and packet counts [`E1.1` (inspect_traffic, INV-C2F106-c63e43-C01), `E1.2` (inspect_traffic, INV-C2F106-c63e43-C01), `E1.3` (inspect_traffic, INV-C2F106-c63e43-C01)]

### Detector evidence
- High confidence in 'web' class from model [`E2.1` (run_detector, INV-C2F106-c63e43-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Supports 'web' class from model [`E3.1` (explain_prediction, INV-C2F106-c63e43-C03)]

## Alternative explanations
- Benign HTTP request
- Network probe or scan

## Limitations
- Knowledge retrieval tool unavailable
- Unusual traffic pattern

## Recommended response
Monitor the source IP for further activity and consider rate limiting if necessary.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-C2F106-c63e43-C01 | inspect_traffic | ok | 136.106 | E1.1, E1.2, E1.3 |  |
| INV-C2F106-c63e43-C02 | run_detector | ok | 98.961 | E2.1 |  |
| INV-C2F106-c63e43-C03 | explain_prediction | ok | 36.807 | E3.1 |  |
| INV-C2F106-c63e43-C04 | retrieve_knowledge | unavailable | 0.0 |  |  |

LLM calls: 5 · tokens in/out: 16533/748 · wall: 41.906 s

## Validation
- Required tools complete: **False** ['retrieve_knowledge']
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/3
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*