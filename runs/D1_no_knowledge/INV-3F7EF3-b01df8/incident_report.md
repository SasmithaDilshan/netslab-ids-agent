# Incident Report — CASE-3F7EF3

*Investigation `INV-3F7EF3-b01df8` · run `diagnostic:retrieve_knowledge` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | web |
| Severity | low |
| Confidence in assessment | medium |
| Human review recommended | False |

## Summary
The traffic shows typical web attack patterns, with significant contributions from HTTP status errors and unusual connection states. However, the traffic also shows some benign-typical characteristics.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- HTTP status error 1 is rare in benign traffic. [`E1.2` (inspect_traffic, INV-3F7EF3-b01df8-C01)]
- Connection state SF is common in benign traffic. [`E1.2` (inspect_traffic, INV-3F7EF3-b01df8-C01)]

### Detector evidence
- The model is very confident that this is a 'web' attack. [`E2.1` (run_detector, INV-3F7EF3-b01df8-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- HTTP status errors and connection states support the 'web' class. [`E3.1` (explain_prediction, INV-3F7EF3-b01df8-C03)]

## Alternative explanations
- Benign HTTP request with an error status code.
- A benign test or scan that triggered an error response.

## Limitations
- Knowledge retrieval tool unavailable.
- Single flow view, no timestamps.

## Recommended response
Monitor the source IP and investigate further if similar patterns are observed.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-3F7EF3-b01df8-C01 | inspect_traffic | ok | 59.377 | E1.1, E1.2, E1.3 |  |
| INV-3F7EF3-b01df8-C02 | run_detector | ok | 53.074 | E2.1 |  |
| INV-3F7EF3-b01df8-C03 | explain_prediction | ok | 84.289 | E3.1 |  |
| INV-3F7EF3-b01df8-C04 | retrieve_knowledge | unavailable | 0.0 |  |  |

LLM calls: 5 · tokens in/out: 16527/782 · wall: 43.374 s

## Validation
- Required tools complete: **False** ['retrieve_knowledge']
- Evidence references resolved: 4/4
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*