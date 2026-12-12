# Incident Report — CASE-3F7EF3

*Investigation `INV-3F7EF3-673d0e` · run `standard` · status **complete** · agent `qwen2.5:1.5b-instruct` (1.5B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | web |
| Severity | high |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The case is an attack on a web service with a high margin and typical benign traffic.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- HTTP GET requests with small payloads are common and benign. []  ⚠️ validator: ['no_evidence_cited']

## Alternative explanations

## Limitations
- The run_detector's prediction is highly confident and the traffic shows the class's behaviour or values that are rare or outside the benign range.
- The run_detector's prediction is based on a high margin and a typical benign traffic pattern.

## Recommended response
The case should be investigated further to confirm the attack and gather more evidence.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-3F7EF3-673d0e-C01 | inspect_traffic | ok | 84.656 | E1.1, E1.2, E1.3 |  |
| INV-3F7EF3-673d0e-C02 | run_detector | ok | 63.018 | E2.1 |  |
| INV-3F7EF3-673d0e-C03 | explain_prediction | ok | 17.002 | E3.1 |  |
| INV-3F7EF3-673d0e-C04 | retrieve_knowledge | ok | 0.749 | E4.1, E4.2 |  |
| INV-3F7EF3-673d0e-C05 | explain_prediction | ok | 0.0 | E5.1 | INV-3F7EF3-673d0e-C03 |
| INV-3F7EF3-673d0e-C06 | retrieve_knowledge | ok | 0.0 | E6.1, E6.2 | INV-3F7EF3-673d0e-C04 |
| INV-3F7EF3-673d0e-C07 | explain_prediction | ok | 0.0 | E7.1 | INV-3F7EF3-673d0e-C03 |
| INV-3F7EF3-673d0e-C08 | retrieve_knowledge | ok | 0.0 | E8.1, E8.2 | INV-3F7EF3-673d0e-C04 |
| INV-3F7EF3-673d0e-C09 | explain_prediction | ok | 0.0 | E9.1 | INV-3F7EF3-673d0e-C03 |
| INV-3F7EF3-673d0e-C10 | retrieve_knowledge | ok | 0.0 | E10.1, E10.2 | INV-3F7EF3-673d0e-C04 |

LLM calls: 12 · tokens in/out: 44975/1109 · wall: 18.181 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 0/0
- Unsupported findings (automated): 1/1
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*