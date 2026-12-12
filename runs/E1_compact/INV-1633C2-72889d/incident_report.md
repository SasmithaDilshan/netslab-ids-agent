# Incident Report — CASE-1633C2

*Investigation `INV-1633C2-72889d` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | low |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows characteristics of a probe, but the model's confidence is low, and the evidence is insufficient to make a definitive decision.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- ICMP traffic with an uncommon destination port and 'OTH' connection state [`E1.1` (inspect_traffic, INV-1633C2-72889d-C01), `E1.2` (inspect_traffic, INV-1633C2-72889d-C01), `E1.3` (inspect_traffic, INV-1633C2-72889d-C01)] — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html) — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Detector evidence
- Detector predicted 'probe' with a moderate score and small margin [`E2.1` (run_detector, INV-1633C2-72889d-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Explanation supports 'probe' with 'dst_port' and 'duration' features [`E3.1` (explain_prediction, INV-1633C2-72889d-C03)]

### Security interpretation
- Traffic characteristics match Nmap scan techniques [`E4.1` (retrieve_knowledge, INV-1633C2-72889d-C04), `E4.2` (retrieve_knowledge, INV-1633C2-72889d-C04)] — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html) — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

## Alternative explanations
- benign activity
- OS fingerprinting

## Limitations
- single-flow view
- low model confidence

## Recommended response
Monitor the network for similar activity and consider human review if necessary.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-1633C2-72889d-C01 | inspect_traffic | ok | 54.226 | E1.1, E1.2, E1.3 |  |
| INV-1633C2-72889d-C02 | run_detector | ok | 33.784 | E2.1 |  |
| INV-1633C2-72889d-C03 | explain_prediction | ok | 24.591 | E3.1 |  |
| INV-1633C2-72889d-C04 | retrieve_knowledge | ok | 0.353 | E4.1, E4.2 |  |

LLM calls: 6 · tokens in/out: 15721/1151 · wall: 54.959 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 7/7
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*