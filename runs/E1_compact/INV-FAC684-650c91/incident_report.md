# Incident Report — CASE-FAC684

*Investigation `INV-FAC684-650c91` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | dos |
| Severity | high |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows a connection attempt to port 80 with no replies, consistent with a DoS attack. The model and knowledge confirm this pattern.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Connection attempt to port 80 with no replies. [`E1.1` (inspect_traffic, INV-FAC684-650c91-C01)]

### Detector evidence
- High confidence from the model. [`E2.1` (run_detector, INV-FAC684-650c91-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Connection state S0 supports DoS attack. [`E3.1` (explain_prediction, INV-FAC684-650c91-C03)]

### Security interpretation
- Connection attempt to port 80 with no replies is consistent with DoS attack patterns. [`E6.1` (retrieve_knowledge, INV-FAC684-650c91-C06), `E6.2` (retrieve_knowledge, INV-FAC684-650c91-C06)] — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html) — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)  ⚠️ validator: ['unverified_number:80']

## Alternative explanations

## Limitations

## Recommended response
Implement rate limiting and consider blocking the source IP.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-FAC684-650c91-C01 | inspect_traffic | ok | 58.293 | E1.1, E1.2, E1.3 |  |
| INV-FAC684-650c91-C02 | run_detector | ok | 40.123 | E2.1 |  |
| INV-FAC684-650c91-C03 | explain_prediction | ok | 23.866 | E3.1 |  |
| INV-FAC684-650c91-C04 | retrieve_knowledge | ok | 0.334 | E4.1, E4.2 |  |
| INV-FAC684-650c91-C05 | retrieve_knowledge | invalid_input | 0.223 |  |  |
| INV-FAC684-650c91-C06 | retrieve_knowledge | ok | 0.423 | E6.1, E6.2 |  |

LLM calls: 7 · tokens in/out: 18380/930 · wall: 44.856 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 5/5
- Unsupported findings (automated): 1/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*