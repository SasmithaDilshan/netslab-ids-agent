# Incident Report — CASE-FAC684

*Investigation `INV-FAC684-a10c57` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | dos |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows a UDP connection attempt to port 80 with no replies, consistent with a DoS attack. The model and explanation support this, and the knowledge confirms the 'S0' state is indicative of such an attack.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- UDP connection attempt to port 80 with no replies [`E1.1` (inspect_traffic, INV-FAC684-a10c57-C01)]

### Detector evidence
- High confidence from the model [`E2.1` (run_detector, INV-FAC684-a10c57-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Duration and connection state support DoS classification [`E3.1` (explain_prediction, INV-FAC684-a10c57-C03)]

### Security interpretation
- Connection state S0 is indicative of a connection attempt without a reply [`E4.1` (retrieve_knowledge, INV-FAC684-a10c57-C04)] — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

## Alternative explanations

## Limitations

## Recommended response
Implement rate limiting and monitoring for the affected service.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-FAC684-a10c57-C01 | inspect_traffic | ok | 38.09 | E1.1, E1.2, E1.3 |  |
| INV-FAC684-a10c57-C02 | run_detector | ok | 39.461 | E2.1 |  |
| INV-FAC684-a10c57-C03 | explain_prediction | ok | 17.227 | E3.1 |  |
| INV-FAC684-a10c57-C04 | retrieve_knowledge | ok | 0.501 | E4.1, E4.2 |  |

LLM calls: 5 · tokens in/out: 11333/766 · wall: 38.221 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 4/4
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*