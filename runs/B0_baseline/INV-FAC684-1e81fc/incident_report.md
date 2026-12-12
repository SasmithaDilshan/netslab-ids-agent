# Incident Report — CASE-FAC684

*Investigation `INV-FAC684-1e81fc` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | dos |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows characteristics of a DoS attack, with a connection attempt and short duration. The model is highly confident in this classification.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Connection attempt with no reply. [`E1.1` (inspect_traffic, INV-FAC684-1e81fc-C01)] — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Detector evidence
- High model confidence in 'dos' class. [`E2.1` (run_detector, INV-FAC684-1e81fc-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Duration and packet rate support 'dos' class. [`E3.1` (explain_prediction, INV-FAC684-1e81fc-C03)]

### Security interpretation
- Connection attempt with no reply. [`E4.1` (retrieve_knowledge, INV-FAC684-1e81fc-C04)] — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

## Alternative explanations
- TCP SYN scan
- UDP scan

## Limitations
- Single-flow view
- No timestamps

## Recommended response
Implement rate limiting and monitor for further attacks.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-FAC684-1e81fc-C01 | inspect_traffic | ok | 56.084 | E1.1, E1.2, E1.3 |  |
| INV-FAC684-1e81fc-C02 | run_detector | ok | 37.036 | E2.1 |  |
| INV-FAC684-1e81fc-C03 | explain_prediction | ok | 26.694 | E3.1 |  |
| INV-FAC684-1e81fc-C04 | retrieve_knowledge | ok | 0.722 | E4.1, E4.2, E4.3 |  |

LLM calls: 5 · tokens in/out: 16430/739 · wall: 42.896 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 4/4
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*