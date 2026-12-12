# Incident Report — CASE-E590B8

*Investigation `INV-E590B8-407a64` · run `diagnostic:retrieve_knowledge` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | none |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows characteristics of a potential bruteforce attack, but the model's confidence is low, and the evidence is insufficient to make a definitive decision.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows a connection attempt with low byte counts and a short duration. [`E1.1` (inspect_traffic, INV-E590B8-407a64-C01), `E1.2` (inspect_traffic, INV-E590B8-407a64-C01), `E1.3` (inspect_traffic, INV-E590B8-407a64-C01)]

### Detector evidence
- The model predicts 'bruteforce' with a high score but a small margin. [`E2.1` (run_detector, INV-E590B8-407a64-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The model supports the 'bruteforce' class with features like 'dst_port', 'src_bytes_per_pkt', and 'conn_state'. [`E3.1` (explain_prediction, INV-E590B8-407a64-C03)]

## Alternative explanations
- benign network activity
- scanning or probing

## Limitations
- knowledge retrieval tool unavailable
- single-flow view
- low confidence in model prediction

## Recommended response
Monitor the network and consider human review

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-E590B8-407a64-C01 | inspect_traffic | ok | 46.066 | E1.1, E1.2, E1.3 |  |
| INV-E590B8-407a64-C02 | run_detector | ok | 87.243 | E2.1 |  |
| INV-E590B8-407a64-C03 | explain_prediction | ok | 20.316 | E3.1 |  |
| INV-E590B8-407a64-C04 | retrieve_knowledge | unavailable | 0.0 |  |  |

LLM calls: 5 · tokens in/out: 16174/677 · wall: 38.477 s

## Validation
- Required tools complete: **False** ['retrieve_knowledge']
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/3
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*