# Incident Report — CASE-17BD59

*Investigation `INV-17BD59-32b8ef` · run `standard` · status **complete** · agent `qwen2.5:1.5b-instruct` (1.5B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | low |
| Confidence in assessment | low |
| Human review recommended | False |

## Summary
The flow record shows high transfer of bytes from the destination and low transfer from the source, indicating a typical DDoS attack pattern. The run_detector tool predicts the case as 'ddos' with a high margin, but the explanation claim is identical to the previous one.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The flow record shows high transfer of bytes from the destination and low transfer from the source. []  ⚠️ validator: ['no_evidence_cited']

## Alternative explanations
- The flow record shows high transfer of bytes from the destination and low transfer from the source, indicating a typical DDoS attack pattern.
- The run_detector tool predicts the case as 'ddos' with a high margin, but the explanation claim is identical to the previous one.

## Limitations
- The flow record shows high transfer of bytes from the destination and low transfer from the source, indicating a typical DDoS attack pattern.
- The run_detector tool predicts the case as 'ddos' with a high margin, but the explanation claim is identical to the previous one.

## Recommended response
Further investigation is needed to confirm the actual cause of the traffic.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-17BD59-32b8ef-C01 | inspect_traffic | ok | 83.409 | E1.1, E1.2, E1.3 |  |
| INV-17BD59-32b8ef-C02 | run_detector | ok | 22.916 | E2.1 |  |
| INV-17BD59-32b8ef-C03 | explain_prediction | ok | 23.035 | E3.1 |  |
| INV-17BD59-32b8ef-C04 | retrieve_knowledge | ok | 0.201 | E4.1, E4.2 |  |
| INV-17BD59-32b8ef-C05 | explain_prediction | ok | 0.0 | E5.1 | INV-17BD59-32b8ef-C03 |
| INV-17BD59-32b8ef-C06 | explain_prediction | ok | 0.0 | E6.1 | INV-17BD59-32b8ef-C03 |

LLM calls: 8 · tokens in/out: 26881/1562 · wall: 20.991 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 0/0
- Unsupported findings (automated): 1/1
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*