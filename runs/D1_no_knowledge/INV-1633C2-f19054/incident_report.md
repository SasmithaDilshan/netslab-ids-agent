# Incident Report — CASE-1633C2

*Investigation `INV-1633C2-f19054` · run `diagnostic:retrieve_knowledge` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | low |
| Confidence in assessment | medium |
| Human review recommended | True |

## Summary
The traffic shows unusual characteristics, but the model's prediction is uncertain, making it difficult to determine if this is a benign activity or an attack.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- ICMP traffic with short duration and low byte counts [`E1.1` (inspect_traffic, INV-1633C2-f19054-C01), `E1.2` (inspect_traffic, INV-1633C2-f19054-C01)]
- Destination port 3 and rare connection state OTH [`E1.1` (inspect_traffic, INV-1633C2-f19054-C01), `E1.2` (inspect_traffic, INV-1633C2-f19054-C01)]

### Detector evidence
- Detector predicts 'probe' with a small margin [`E2.1` (run_detector, INV-1633C2-f19054-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Explanation supports 'probe' class [`E3.1` (explain_prediction, INV-1633C2-f19054-C03)]

## Alternative explanations
- Benign network scanning or probing activity
- Network noise or error

## Limitations
- Knowledge retrieval tool unavailable
- Single flow view
- Small margin in detector prediction

## Recommended response
Human review is recommended to confirm the nature of the traffic.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-1633C2-f19054-C01 | inspect_traffic | ok | 46.582 | E1.1, E1.2, E1.3 |  |
| INV-1633C2-f19054-C02 | run_detector | ok | 32.578 | E2.1 |  |
| INV-1633C2-f19054-C03 | explain_prediction | ok | 28.754 | E3.1 |  |
| INV-1633C2-f19054-C04 | retrieve_knowledge | unavailable | 0.0 |  |  |

LLM calls: 5 · tokens in/out: 15965/761 · wall: 47.377 s

## Validation
- Required tools complete: **False** ['retrieve_knowledge']
- Evidence references resolved: 6/6
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*