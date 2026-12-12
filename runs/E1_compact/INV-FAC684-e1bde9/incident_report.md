# Incident Report — CASE-FAC684

*Investigation `INV-FAC684-e1bde9` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | dos |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows a connection attempt with no reply, consistent with a DoS attack. The model and explanation support this, and the knowledge confirms the meaning of the connection state 'S0'.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows a connection attempt with no reply. [`E1.1` (inspect_traffic, INV-FAC684-e1bde9-C01), `E1.2` (inspect_traffic, INV-FAC684-e1bde9-C01), `E1.3` (inspect_traffic, INV-FAC684-e1bde9-C01)]

### Detector evidence
- The model is very confident that this is a DoS attack. [`E2.1` (run_detector, INV-FAC684-e1bde9-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The duration and connection state support the DoS attack. [`E3.1` (explain_prediction, INV-FAC684-e1bde9-C03)]

### Security interpretation
- The connection state 'S0' means a connection attempt with no reply. [`E4.1` (retrieve_knowledge, INV-FAC684-e1bde9-C04)] — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

## Alternative explanations

## Limitations

## Recommended response
Implement rate limiting and monitoring for the affected service to mitigate potential DoS attacks.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-FAC684-e1bde9-C01 | inspect_traffic | ok | 108.714 | E1.1, E1.2, E1.3 |  |
| INV-FAC684-e1bde9-C02 | run_detector | ok | 114.207 | E2.1 |  |
| INV-FAC684-e1bde9-C03 | explain_prediction | ok | 18.88 | E3.1 |  |
| INV-FAC684-e1bde9-C04 | retrieve_knowledge | ok | 0.428 | E4.1, E4.2 |  |

LLM calls: 5 · tokens in/out: 11286/747 · wall: 38.044 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 6/6
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*