# Incident Report — CASE-FAC684

*Investigation `INV-FAC684-de7455` · run `diagnostic:retrieve_knowledge` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | dos |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The case shows typical characteristics of a denial of service attack, supported by the model's high confidence.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The connection state is S0, indicating a connection attempt seen, no reply. [`E1.1` (inspect_traffic, INV-FAC684-de7455-C01)]
- The duration is 53.387307, which is outside the benign range. [`E1.2` (inspect_traffic, INV-FAC684-de7455-C01)]

### Detector evidence
- The model predicts 'dos' with a high margin of 0.999809. [`E2.1` (run_detector, INV-FAC684-de7455-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The duration, connection state, and packet counts support the 'dos' class. [`E3.1` (explain_prediction, INV-FAC684-de7455-C03)]

## Alternative explanations

## Limitations
- knowledge retrieval tool unavailable

## Recommended response
Implement rate limiting and packet filtering to mitigate potential DoS attacks.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-FAC684-de7455-C01 | inspect_traffic | ok | 36.776 | E1.1, E1.2, E1.3 |  |
| INV-FAC684-de7455-C02 | run_detector | ok | 59.426 | E2.1 |  |
| INV-FAC684-de7455-C03 | explain_prediction | ok | 18.038 | E3.1 |  |
| INV-FAC684-de7455-C04 | retrieve_knowledge | unavailable | 0.0 |  |  |

LLM calls: 5 · tokens in/out: 16065/700 · wall: 39.124 s

## Validation
- Required tools complete: **False** ['retrieve_knowledge']
- Evidence references resolved: 4/4
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*