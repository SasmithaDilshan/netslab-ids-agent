# Incident Report — CASE-A0FAB7

*Investigation `INV-A0FAB7-c860a2` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | dos |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows a connection attempt with no reply and a long duration, consistent with a DoS attack. The model and explanation support this, and the knowledge confirms the meaning of the connection state.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Connection state 'S0' indicates a connection attempt with no reply. [`E1.1` (inspect_traffic, INV-A0FAB7-c860a2-C01), `E4.1` (retrieve_knowledge, INV-A0FAB7-c860a2-C04)] — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)
- The long duration of 53 seconds supports the DoS attack hypothesis. [`E1.1` (inspect_traffic, INV-A0FAB7-c860a2-C01)]

### Detector evidence
- The model predicts a DoS attack with high confidence. [`E2.1` (run_detector, INV-A0FAB7-c860a2-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The connection state 'S0' is supported by the model and knowledge. [`E3.1` (explain_prediction, INV-A0FAB7-c860a2-C03)] — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Security interpretation
- Connection state 'S0' means a connection attempt seen, no reply. [`E4.2` (retrieve_knowledge, INV-A0FAB7-c860a2-C04)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

## Alternative explanations

## Limitations

## Recommended response
Implement rate limiting and monitoring for the affected service.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-A0FAB7-c860a2-C01 | inspect_traffic | ok | 68.424 | E1.1, E1.2, E1.3 |  |
| INV-A0FAB7-c860a2-C02 | run_detector | ok | 87.796 | E2.1 |  |
| INV-A0FAB7-c860a2-C03 | explain_prediction | ok | 26.484 | E3.1 |  |
| INV-A0FAB7-c860a2-C04 | retrieve_knowledge | ok | 0.37 | E4.1, E4.2 |  |

LLM calls: 6 · tokens in/out: 14957/1253 · wall: 56.453 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 6/6
- Unsupported findings (automated): 0/5
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*