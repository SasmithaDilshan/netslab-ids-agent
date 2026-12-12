# Incident Report — CASE-EDD1A7

*Investigation `INV-EDD1A7-057213` · run `diagnostic:explain_prediction` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **benign** |
| Suspected class | None |
| Severity | low |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows typical HTTP GET requests with a depth of 6, and the detector is very confident that this is benign activity. The low number of distinct source IPs and high duration are unusual, but the detector's confidence in the benign classification is very high.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows typical HTTP GET requests with a depth of 6. [`E1.1` (inspect_traffic, INV-EDD1A7-057213-C01), `E1.2` (inspect_traffic, INV-EDD1A7-057213-C01)]
- The low number of distinct source IPs and high duration are unusual. [`E1.3` (inspect_traffic, INV-EDD1A7-057213-C01)]

### Detector evidence
- The detector is very confident that this is benign activity. [`E2.1` (run_detector, INV-EDD1A7-057213-C02)]

## Alternative explanations

## Limitations
- Knowledge of single flow, no timestamps

## Recommended response
Monitor the traffic and consider human review if the patterns persist.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-EDD1A7-057213-C01 | inspect_traffic | ok | 36.071 | E1.1, E1.2, E1.3 |  |
| INV-EDD1A7-057213-C02 | run_detector | ok | 29.581 | E2.1 |  |
| INV-EDD1A7-057213-C03 | explain_prediction | unavailable | 0.0 |  |  |
| INV-EDD1A7-057213-C04 | retrieve_knowledge | ok | 0.678 | E4.1, E4.2, E4.3 |  |

LLM calls: 6 · tokens in/out: 21336/1132 · wall: 61.757 s

## Validation
- Required tools complete: **False** ['explain_prediction']
- Evidence references resolved: 4/4
- Unsupported findings (automated): 0/3
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*