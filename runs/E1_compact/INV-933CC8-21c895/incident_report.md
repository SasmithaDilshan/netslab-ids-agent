# Incident Report — CASE-933CC8

*Investigation `INV-933CC8-21c895` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | bruteforce |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows signs of a brute-force attack, including a connection attempt rejected state and a rare history pattern. The model and explanations strongly support this.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Connection attempt rejected (REJ) state [`E1.1` (inspect_traffic, INV-933CC8-21c895-C01)]
- Rare history pattern 'Sr' [`E1.2` (inspect_traffic, INV-933CC8-21c895-C01)]

### Detector evidence
- High confidence in 'bruteforce' class [`E2.1` (run_detector, INV-933CC8-21c895-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Significant contributions from destination port, source IP bytes, and packet rate [`E3.1` (explain_prediction, INV-933CC8-21c895-C03)]

### Security interpretation
- Port scanning techniques can explain the traffic [`E4.1` (retrieve_knowledge, INV-933CC8-21c895-C04), `E4.2` (retrieve_knowledge, INV-933CC8-21c895-C04)] — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html)

## Alternative explanations
- Port scanning activity

## Limitations

## Recommended response
Implement rate limiting and monitor for further brute-force attempts.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-933CC8-21c895-C01 | inspect_traffic | ok | 28.024 | E1.1, E1.2, E1.3 |  |
| INV-933CC8-21c895-C02 | run_detector | ok | 47.109 | E2.1 |  |
| INV-933CC8-21c895-C03 | explain_prediction | ok | 20.825 | E3.1 |  |
| INV-933CC8-21c895-C04 | retrieve_knowledge | ok | 0.624 | E4.1, E4.2 |  |

LLM calls: 5 · tokens in/out: 11498/785 · wall: 37.293 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 6/6
- Unsupported findings (automated): 0/5
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*