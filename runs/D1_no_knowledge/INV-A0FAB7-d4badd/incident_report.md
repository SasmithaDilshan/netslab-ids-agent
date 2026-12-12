# Incident Report — CASE-A0FAB7

*Investigation `INV-A0FAB7-d4badd` · run `diagnostic:retrieve_knowledge` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | dos |
| Severity | high |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows characteristics of a DoS attack, with high packet ratio and S0 connection state. The model is very confident in this classification.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows a high packet ratio and S0 connection state. [`E1.1` (inspect_traffic, INV-A0FAB7-d4badd-C01), `E1.2` (inspect_traffic, INV-A0FAB7-d4badd-C01), `E1.3` (inspect_traffic, INV-A0FAB7-d4badd-C01)]  ⚠️ validator: ['value_mismatch:pkt_ratio_dst_src=0.02439']

### Detector evidence
- The model predicts a 'dos' attack with high confidence. [`E2.1` (run_detector, INV-A0FAB7-d4badd-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The model supports the 'dos' class with features like duration, connection state, and packet ratio. [`E3.1` (explain_prediction, INV-A0FAB7-d4badd-C03)]

## Alternative explanations
- Benign traffic to a web server with high packet ratio could be legitimate.
- The traffic could be a probe or scan activity.

## Limitations
- Knowledge retrieval tool is unavailable.
- Single-flow view without timestamps.

## Recommended response
Implement rate limiting and monitoring for the affected service.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-A0FAB7-d4badd-C01 | inspect_traffic | ok | 104.06 | E1.1, E1.2, E1.3 |  |
| INV-A0FAB7-d4badd-C02 | run_detector | ok | 45.535 | E2.1 |  |
| INV-A0FAB7-d4badd-C03 | explain_prediction | ok | 38.104 | E3.1 |  |
| INV-A0FAB7-d4badd-C04 | retrieve_knowledge | unavailable | 0.0 |  |  |

LLM calls: 5 · tokens in/out: 16004/656 · wall: 37.912 s

## Validation
- Required tools complete: **False** ['retrieve_knowledge']
- Evidence references resolved: 5/5
- Unsupported findings (automated): 1/3
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*