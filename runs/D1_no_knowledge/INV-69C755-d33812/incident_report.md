# Incident Report — CASE-69C755

*Investigation `INV-69C755-d33812` · run `diagnostic:retrieve_knowledge` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | low |
| Confidence in assessment | medium |
| Human review recommended | True |

## Summary
The traffic shows rare connection states and low byte counts per packet, which are consistent with a potential 'ddos' attack, but the absence of supporting knowledge makes the decision uncertain.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Connection state RSTRH is rare in benign traffic. [`E1.1` (inspect_traffic, INV-69C755-d33812-C01), `E1.2` (inspect_traffic, INV-69C755-d33812-C01)]
- Low byte counts per packet are rare in benign traffic. [`E1.2` (inspect_traffic, INV-69C755-d33812-C01)]  ⚠️ validator: ['value_mismatch:src_bytes_per_pkt=26.666666']

### Detector evidence
- The model predicts 'ddos' with high confidence. [`E2.1` (run_detector, INV-69C755-d33812-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Connection state RSTRH and low byte counts per packet support the 'ddos' class. [`E3.1` (explain_prediction, INV-69C755-d33812-C03)]

## Alternative explanations
- benign network noise
- network testing

## Limitations
- knowledge retrieval tool unavailable
- single-flow view

## Recommended response
Monitor the network for similar patterns and consider human review if the pattern persists.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-69C755-d33812-C01 | inspect_traffic | ok | 60.533 | E1.1, E1.2, E1.3 |  |
| INV-69C755-d33812-C02 | run_detector | ok | 43.14 | E2.1 |  |
| INV-69C755-d33812-C03 | explain_prediction | ok | 40.275 | E3.1 |  |
| INV-69C755-d33812-C04 | retrieve_knowledge | unavailable | 0.0 |  |  |

LLM calls: 5 · tokens in/out: 16473/851 · wall: 45.572 s

## Validation
- Required tools complete: **False** ['retrieve_knowledge']
- Evidence references resolved: 5/5
- Unsupported findings (automated): 1/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*