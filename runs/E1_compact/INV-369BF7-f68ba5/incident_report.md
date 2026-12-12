# Incident Report — CASE-369BF7

*Investigation `INV-369BF7-f68ba5` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | low |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows a normal UDP connection with no HTTP errors, but the model's confidence is low, indicating insufficient evidence to make a definitive decision.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The connection state is normal (SF). [`E1.1` (inspect_traffic, INV-369BF7-f68ba5-C01)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Detector evidence
- The model predicts 'benign' with a low confidence score. [`E2.1` (run_detector, INV-369BF7-f68ba5-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The model supports the 'benign' class due to the normal connection state and absence of HTTP errors. [`E3.1` (explain_prediction, INV-369BF7-f68ba5-C03)]

### Security interpretation
- The traffic shows a normal UDP connection with no HTTP errors. [`E4.1` (retrieve_knowledge, INV-369BF7-f68ba5-C04), `E4.2` (retrieve_knowledge, INV-369BF7-f68ba5-C04)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

## Alternative explanations
- The traffic could be a benign UDP connection.
- The model might be overfitting or underfitting.

## Limitations
- Single-flow view
- Low model confidence

## Recommended response
Monitor the traffic and consider human review.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-369BF7-f68ba5-C01 | inspect_traffic | ok | 25.435 | E1.1, E1.2, E1.3 |  |
| INV-369BF7-f68ba5-C02 | run_detector | ok | 52.622 | E2.1 |  |
| INV-369BF7-f68ba5-C03 | explain_prediction | ok | 20.365 | E3.1 |  |
| INV-369BF7-f68ba5-C04 | retrieve_knowledge | ok | 0.771 | E4.1, E4.2 |  |

LLM calls: 5 · tokens in/out: 11334/777 · wall: 36.647 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*