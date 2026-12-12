# Incident Report — CASE-369BF7

*Investigation `INV-369BF7-863b10` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | none |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows a normal UDP connection, but the model's prediction is weak, and there is insufficient evidence to determine if this is an attack or benign activity.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The connection state is normal (SF). [`E1.1` (inspect_traffic, INV-369BF7-863b10-C01)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Detector evidence
- The model's prediction is weak, with a score of 0.43 and a margin of 0.0575. [`E2.1` (run_detector, INV-369BF7-863b10-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The model supports the 'ddos' class, but the contributions are weak. [`E3.1` (explain_prediction, INV-369BF7-863b10-C03)]

### Security interpretation
- The connection state 'SF' is normal, as documented. [`E4.1` (retrieve_knowledge, INV-369BF7-863b10-C04)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

## Alternative explanations
- Benign activity with normal UDP traffic.
- Probing or scanning activity with normal connection states.

## Limitations
- Weak model prediction
- Insufficient evidence for a definitive decision

## Recommended response
Monitor the traffic and consider human review if the situation persists.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-369BF7-863b10-C01 | inspect_traffic | ok | 32.2 | E1.1, E1.2, E1.3 |  |
| INV-369BF7-863b10-C02 | run_detector | ok | 73.878 | E2.1 |  |
| INV-369BF7-863b10-C03 | explain_prediction | ok | 58.955 | E3.1 |  |
| INV-369BF7-863b10-C04 | retrieve_knowledge | ok | 4.234 | E4.1, E4.2 |  |

LLM calls: 6 · tokens in/out: 15245/1242 · wall: 57.703 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 4/4
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': True, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*