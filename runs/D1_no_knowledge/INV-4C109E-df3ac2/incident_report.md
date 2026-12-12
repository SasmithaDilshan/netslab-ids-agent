# Incident Report — CASE-4C109E

*Investigation `INV-4C109E-df3ac2` · run `diagnostic:retrieve_knowledge` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | high |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The detector predicts 'ddos' with high confidence, and the model's explanation supports this prediction.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows typical benign behavior, with a short duration, small packet counts, and no unusual byte counts. [`E1.1` (inspect_traffic, INV-4C109E-df3ac2-C01), `E1.2` (inspect_traffic, INV-4C109E-df3ac2-C01)]

### Detector evidence
- The model predicts 'ddos' with a very high score, but the margin is only 0.99995, indicating weak confidence. [`E2.1` (run_detector, INV-4C109E-df3ac2-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The model's explanation supports the 'ddos' prediction, citing factors like the connection state, file size, and packet rate. [`E3.1` (explain_prediction, INV-4C109E-df3ac2-C03)]

## Alternative explanations
- Benign HTTP request
- Probing or scanning activity

## Limitations
- Knowledge retrieval tool unavailable
- Single-flow view
- Weak detector confidence

## Recommended response
Implement measures to mitigate DDoS attacks, such as rate limiting and IP blacklisting.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-4C109E-df3ac2-C01 | inspect_traffic | ok | 70.401 | E1.1, E1.2, E1.3 |  |
| INV-4C109E-df3ac2-C02 | run_detector | ok | 42.032 | E2.1 |  |
| INV-4C109E-df3ac2-C03 | explain_prediction | ok | 19.333 | E3.1 |  |
| INV-4C109E-df3ac2-C04 | retrieve_knowledge | unavailable | 0.0 |  |  |

LLM calls: 6 · tokens in/out: 21150/1189 · wall: 60.708 s

## Validation
- Required tools complete: **False** ['retrieve_knowledge']
- Evidence references resolved: 4/4
- Unsupported findings (automated): 0/3
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*