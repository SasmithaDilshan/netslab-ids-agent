# Incident Report — CASE-45E581

*Investigation `INV-45E581-71028a` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | low |
| Confidence in assessment | medium |
| Human review recommended | True |

## Summary
The traffic shows a connection state 'S0' and low packet count, which could indicate a slowloris DDoS attack. However, the detector's low confidence and the presence of benign explanations like a port scan make the decision uncertain.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Connection state 'S0' and low packet count [`E1.1` (inspect_traffic, INV-45E581-71028a-C01), `E1.2` (inspect_traffic, INV-45E581-71028a-C01), `E1.3` (inspect_traffic, INV-45E581-71028a-C01)] — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Detector evidence
- Low confidence from the detector [`E2.1` (run_detector, INV-45E581-71028a-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Supports slowloris DDoS attack [`E3.1` (explain_prediction, INV-45E581-71028a-C03)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

### Security interpretation
- Port scan as a benign explanation [`E4.2` (retrieve_knowledge, INV-45E581-71028a-C04)] — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html)

## Alternative explanations
- Port scan
- Slowloris DDoS attack

## Limitations
- Detector's low confidence
- Single-flow view
- No timestamps

## Recommended response
Monitor the traffic and consider human review if the pattern persists.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-45E581-71028a-C01 | inspect_traffic | ok | 56.211 | E1.1, E1.2, E1.3 |  |
| INV-45E581-71028a-C02 | run_detector | ok | 40.247 | E2.1 |  |
| INV-45E581-71028a-C03 | explain_prediction | ok | 42.206 | E3.1 |  |
| INV-45E581-71028a-C04 | retrieve_knowledge | ok | 0.58 | E4.1, E4.2, E4.3 |  |

LLM calls: 5 · tokens in/out: 16636/824 · wall: 48.857 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 6/6
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': True, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*