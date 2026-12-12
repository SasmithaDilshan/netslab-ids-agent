# Incident Report — CASE-20F2F7

*Investigation `INV-20F2F7-4172d5` · run `diagnostic:explain_prediction` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | none |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows typical benign DNS query behavior, but the model's prediction of 'ddos' is uncertain due to a small margin.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows typical benign DNS query behavior. [`E1.1` (inspect_traffic, INV-20F2F7-4172d5-C01), `E1.2` (inspect_traffic, INV-20F2F7-4172d5-C01), `E1.3` (inspect_traffic, INV-20F2F7-4172d5-C01)]

### Detector evidence
- The model predicts 'ddos' with a high score but a small margin. [`E2.1` (run_detector, INV-20F2F7-4172d5-C02)]

### Security interpretation
- The connection state and history fields are consistent with normal DNS queries. [`E4.1` (retrieve_knowledge, INV-20F2F7-4172d5-C04), `E4.2` (retrieve_knowledge, INV-20F2F7-4172d5-C04), `E4.3` (retrieve_knowledge, INV-20F2F7-4172d5-C04)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `ZEEK-CONN-4`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `ZEEK-CONN-5`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

## Alternative explanations
- Benign DNS query traffic
- Probing or scanning activity

## Limitations
- Small margin in model prediction
- Explain_prediction tool unavailable

## Recommended response
Monitor the traffic and consider human review

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-20F2F7-4172d5-C01 | inspect_traffic | ok | 36.442 | E1.1, E1.2, E1.3 |  |
| INV-20F2F7-4172d5-C02 | run_detector | ok | 48.198 | E2.1 |  |
| INV-20F2F7-4172d5-C03 | explain_prediction | unavailable | 0.0 |  |  |
| INV-20F2F7-4172d5-C04 | retrieve_knowledge | ok | 0.502 | E4.1, E4.2, E4.3 |  |

LLM calls: 6 · tokens in/out: 20987/1054 · wall: 57.014 s

## Validation
- Required tools complete: **False** ['explain_prediction']
- Evidence references resolved: 7/7
- Unsupported findings (automated): 0/3
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*