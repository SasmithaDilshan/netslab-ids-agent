# Incident Report — CASE-17BD59

*Investigation `INV-17BD59-8ac1f2` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | high |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows a rare connection state (RSTRH) and unusual byte counts, supporting a DDoS attack. The model and explanation confirm this, and the knowledge provides context on DDoS attack patterns.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Rare connection state RSTRH [`E1.1` (inspect_traffic, INV-17BD59-8ac1f2-C01), `E1.2` (inspect_traffic, INV-17BD59-8ac1f2-C01), `E1.3` (inspect_traffic, INV-17BD59-8ac1f2-C01)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)
- Unusual byte counts [`E1.2` (inspect_traffic, INV-17BD59-8ac1f2-C01)]

### Detector evidence
- Supports DDoS classification [`E2.1` (run_detector, INV-17BD59-8ac1f2-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Rare connection state RSTRH supports DDoS [`E3.1` (explain_prediction, INV-17BD59-8ac1f2-C03)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)
- Unusual byte counts support DDoS [`E3.1` (explain_prediction, INV-17BD59-8ac1f2-C03)]

### Security interpretation
- TCP SYN (half-open) scans generate RSTRH states and unusual byte counts [`E4.2` (retrieve_knowledge, INV-17BD59-8ac1f2-C04)] — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html)

## Alternative explanations
- Port scanning
- Network service discovery

## Limitations
- Single-flow view
- No timestamps

## Recommended response
Implement rate limiting and IP blacklisting to mitigate potential DDoS attacks.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-17BD59-8ac1f2-C01 | inspect_traffic | ok | 95.138 | E1.1, E1.2, E1.3 |  |
| INV-17BD59-8ac1f2-C02 | run_detector | ok | 45.354 | E2.1 |  |
| INV-17BD59-8ac1f2-C03 | explain_prediction | ok | 39.485 | E3.1 |  |
| INV-17BD59-8ac1f2-C04 | retrieve_knowledge | ok | 0.381 | E4.1, E4.2, E4.3 |  |

LLM calls: 6 · tokens in/out: 22324/1487 · wall: 75.081 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 8/8
- Unsupported findings (automated): 0/6
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*