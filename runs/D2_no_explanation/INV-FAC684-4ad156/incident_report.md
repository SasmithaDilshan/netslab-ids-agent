# Incident Report — CASE-FAC684

*Investigation `INV-FAC684-4ad156` · run `diagnostic:explain_prediction` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | dos |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The case shows characteristics of a DoS attack, with the detector being very confident in this classification. The connection state S0 and the duration and packet counts are within the benign range, but the model's high score indicates a DoS attack.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The connection state is S0, indicating a connection attempt seen, no reply. [`E1.1` (inspect_traffic, INV-FAC684-4ad156-C01)] — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Detector evidence
- The model is very confident in a 'dos' attack, with a score of 0.999884. [`E2.1` (run_detector, INV-FAC684-4ad156-C02)]

### Security interpretation
- The connection state S0 is also observed in Nmap's TCP SYN (half-open) scan technique, but the model's high score suggests a DoS attack. [`E5.3` (retrieve_knowledge, INV-FAC684-4ad156-C05)] — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html)

## Alternative explanations
- Possible scan behavior, as indicated by the connection state S0 in Nmap's TCP SYN (half-open) scan technique.
- Benign network behavior, as the duration and packet counts are within the benign range.

## Limitations
- Explain_prediction tool is unavailable, preventing detailed model explanation.

## Recommended response
Implement measures to mitigate DoS attacks, such as rate limiting and anomaly detection.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-FAC684-4ad156-C01 | inspect_traffic | ok | 107.435 | E1.1, E1.2, E1.3 |  |
| INV-FAC684-4ad156-C02 | run_detector | ok | 59.77 | E2.1 |  |
| INV-FAC684-4ad156-C03 | explain_prediction | unavailable | 0.0 |  |  |
| INV-FAC684-4ad156-C04 | explain_prediction | unavailable | 0.0 |  |  |
| INV-FAC684-4ad156-C05 | retrieve_knowledge | ok | 1.172 | E5.1, E5.2, E5.3 |  |

LLM calls: 7 · tokens in/out: 24392/1278 · wall: 66.978 s

## Validation
- Required tools complete: **False** ['explain_prediction']
- Evidence references resolved: 3/3
- Unsupported findings (automated): 0/3
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*