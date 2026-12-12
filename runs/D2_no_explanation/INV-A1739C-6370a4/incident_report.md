# Incident Report — CASE-A1739C

*Investigation `INV-A1739C-6370a4` · run `diagnostic:explain_prediction` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | probe |
| Severity | none |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows a single UDP connection attempt to port 10729 with no replies, which is rare in benign traffic but consistent with Nmap scanning and OS fingerprinting. The detector is very confident, but the traffic looks typical of benign activities.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The connection attempt shows a single UDP packet to port 10729 with no replies. [`E1.1` (inspect_traffic, INV-A1739C-6370a4-C01), `E1.2` (inspect_traffic, INV-A1739C-6370a4-C01), `E1.3` (inspect_traffic, INV-A1739C-6370a4-C01)]

### Detector evidence
- The detector is very confident that this is a probe attack. [`E2.1` (run_detector, INV-A1739C-6370a4-C02)]

### Security interpretation
- The traffic is consistent with Nmap scanning and OS fingerprinting. [`E4.1` (retrieve_knowledge, INV-A1739C-6370a4-C04), `E4.2` (retrieve_knowledge, INV-A1739C-6370a4-C04), `E4.3` (retrieve_knowledge, INV-A1739C-6370a4-C04)] — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html) — passage `NMAP-OS-1`: [Nmap Reference Guide: OS Detection](https://nmap.org/book/man-os-detection.html)

## Alternative explanations
- Nmap port scanning
- Nmap OS fingerprinting

## Limitations
- explanation unavailable
- single-flow view
- detector confident but traffic looks benign-typical

## Recommended response
Monitor the network for further suspicious activity and consider human review.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-A1739C-6370a4-C01 | inspect_traffic | ok | 42.418 | E1.1, E1.2, E1.3 |  |
| INV-A1739C-6370a4-C02 | run_detector | ok | 45.13 | E2.1 |  |
| INV-A1739C-6370a4-C03 | explain_prediction | unavailable | 0.0 |  |  |
| INV-A1739C-6370a4-C04 | retrieve_knowledge | ok | 0.573 | E4.1, E4.2, E4.3 |  |
| INV-A1739C-6370a4-C05 | explain_prediction | unavailable | 0.0 |  |  |
| INV-A1739C-6370a4-C06 | retrieve_knowledge | ok | 0.0 | E6.1, E6.2, E6.3 | INV-A1739C-6370a4-C04 |

LLM calls: 8 · tokens in/out: 30429/1252 · wall: 67.306 s

## Validation
- Required tools complete: **False** ['explain_prediction']
- Evidence references resolved: 7/7
- Unsupported findings (automated): 0/3
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*