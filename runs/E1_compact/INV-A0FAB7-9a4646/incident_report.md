# Incident Report — CASE-A0FAB7

*Investigation `INV-A0FAB7-9a4646` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | dos |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows a connection attempt with no reply, consistent with a DoS attack. The detector is very confident, and the model supports this with contributions from packet ratio, duration, and connection state.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Connection attempt with no reply [`E1.1` (inspect_traffic, INV-A0FAB7-9a4646-C01)]

### Detector evidence
- Very high confidence from the detector [`E2.1` (run_detector, INV-A0FAB7-9a4646-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Support from model on packet ratio, duration, and connection state [`E3.1` (explain_prediction, INV-A0FAB7-9a4646-C03)]

### Security interpretation
- Connection state S0 means a connection attempt with no reply [`E4.1` (retrieve_knowledge, INV-A0FAB7-9a4646-C04), `E4.2` (retrieve_knowledge, INV-A0FAB7-9a4646-C04)] — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

## Alternative explanations

## Limitations

## Recommended response
Implement rate limiting and monitor for further attacks.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-A0FAB7-9a4646-C01 | inspect_traffic | ok | 144.971 | E1.1, E1.2, E1.3 |  |
| INV-A0FAB7-9a4646-C02 | run_detector | ok | 111.489 | E2.1 |  |
| INV-A0FAB7-9a4646-C03 | explain_prediction | ok | 19.94 | E3.1 |  |
| INV-A0FAB7-9a4646-C04 | retrieve_knowledge | ok | 0.602 | E4.1, E4.2 |  |

LLM calls: 6 · tokens in/out: 14864/1061 · wall: 51.209 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*