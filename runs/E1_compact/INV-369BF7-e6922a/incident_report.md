# Incident Report — CASE-369BF7

*Investigation `INV-369BF7-e6922a` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | low |
| Confidence in assessment | medium |
| Human review recommended | True |

## Summary
The traffic shows a single UDP connection with a normal connection state and no HTTP errors, supporting a benign classification. However, the model's weak margin and the possibility of a benign-typical attack pattern make a clear decision difficult.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The connection state is 'SF', indicating normal establishment and termination. [`E1.1` (inspect_traffic, INV-369BF7-e6922a-C01), `E4.1` (retrieve_knowledge, INV-369BF7-e6922a-C04)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)
- The absence of HTTP errors supports a benign classification. [`E1.1` (inspect_traffic, INV-369BF7-e6922a-C01)]

### Detector evidence
- The model predicts 'benign' with a weak margin. [`E2.1` (run_detector, INV-369BF7-e6922a-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The model supports the 'benign' class due to the connection state and HTTP errors. [`E3.1` (explain_prediction, INV-369BF7-e6922a-C03)]

### Security interpretation
- The connection state 'SF' is normal and indicates a normal connection establishment and termination. [`E4.1` (retrieve_knowledge, INV-369BF7-e6922a-C04)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

## Alternative explanations
- A benign-typical attack pattern could still be present.
- The model's weak margin could indicate a false negative.

## Limitations
- The model's weak margin and the possibility of a benign-typical attack pattern make a clear decision difficult.
- Single-flow view without timestamps limits the analysis.

## Recommended response
Recommend human review to further investigate the traffic pattern.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-369BF7-e6922a-C01 | inspect_traffic | ok | 64.957 | E1.1, E1.2, E1.3 |  |
| INV-369BF7-e6922a-C02 | run_detector | ok | 37.725 | E2.1 |  |
| INV-369BF7-e6922a-C03 | explain_prediction | ok | 30.109 | E3.1 |  |
| INV-369BF7-e6922a-C04 | retrieve_knowledge | ok | 0.635 | E4.1, E4.2 |  |

LLM calls: 6 · tokens in/out: 15181/1324 · wall: 59.469 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 6/6
- Unsupported findings (automated): 0/5
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*