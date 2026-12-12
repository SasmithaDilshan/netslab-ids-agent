# Incident Report — CASE-DF558C

*Investigation `INV-DF558C-5442d2` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **benign** |
| Suspected class | None |
| Severity | none |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows typical benign values with a weakly supported 'bruteforce' prediction. The connection state and destination port are common in benign scanning activities.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows typical benign values with a short duration and typical benign byte counts. [`E1.1` (inspect_traffic, INV-DF558C-5442d2-C01), `E1.2` (inspect_traffic, INV-DF558C-5442d2-C01), `E1.3` (inspect_traffic, INV-DF558C-5442d2-C01)]

### Detector evidence
- The model predicts 'bruteforce' with a weak margin, supporting the benign behavior. [`E2.1` (run_detector, INV-DF558C-5442d2-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The model supports the benign behavior with contributions from the destination port and connection state. [`E3.1` (explain_prediction, INV-DF558C-5442d2-C03)]

### Security interpretation
- The connection state SF and destination port 3478 are common in benign scanning activities. [`E4.1` (retrieve_knowledge, INV-DF558C-5442d2-C04), `E4.2` (retrieve_knowledge, INV-DF558C-5442d2-C04)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html)  ⚠️ validator: ['unverified_number:3478']

## Alternative explanations
- scanning activity
- benign network monitoring

## Limitations
- weak model confidence
- single-flow view
- no timestamps

## Recommended response
Monitor the network for similar activities and consider human review.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-DF558C-5442d2-C01 | inspect_traffic | ok | 66.395 | E1.1, E1.2, E1.3 |  |
| INV-DF558C-5442d2-C02 | run_detector | ok | 37.356 | E2.1 |  |
| INV-DF558C-5442d2-C03 | explain_prediction | ok | 21.257 | E3.1 |  |
| INV-DF558C-5442d2-C04 | retrieve_knowledge | ok | 0.617 | E4.1, E4.2 |  |

LLM calls: 6 · tokens in/out: 15336/1323 · wall: 60.403 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 7/7
- Unsupported findings (automated): 1/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*