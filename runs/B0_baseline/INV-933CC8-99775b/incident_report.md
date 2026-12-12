# Incident Report — CASE-933CC8

*Investigation `INV-933CC8-99775b` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | bruteforce |
| Severity | low |
| Confidence in assessment | medium |
| Human review recommended | False |

## Summary
The traffic shows characteristics of a brute-force attack, with a single connection attempt rejected and minimal packet exchange. The model and explanations strongly support this class.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Single connection attempt rejected (REJ) with minimal packet exchange. [`E1.1` (inspect_traffic, INV-933CC8-99775b-C01), `E1.2` (inspect_traffic, INV-933CC8-99775b-C01)]

### Detector evidence
- High confidence in 'bruteforce' class from the model. [`E2.1` (run_detector, INV-933CC8-99775b-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Significant contributions from features like 'dst_port', 'src_ip_bytes', and 'src_bytes_per_pkt' support the 'bruteforce' class. [`E3.1` (explain_prediction, INV-933CC8-99775b-C03)]

### Security interpretation
- The traffic could also be a slowloris DDoS attack, as it shares some characteristics. [`E4.2` (retrieve_knowledge, INV-933CC8-99775b-C04)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

## Alternative explanations
- slowloris DDoS attack

## Limitations
- single-flow view
- no timestamps

## Recommended response
Monitor the source IP and take appropriate measures to mitigate potential brute-force attacks.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-933CC8-99775b-C01 | inspect_traffic | ok | 28.99 | E1.1, E1.2, E1.3 |  |
| INV-933CC8-99775b-C02 | run_detector | ok | 39.761 | E2.1 |  |
| INV-933CC8-99775b-C03 | explain_prediction | ok | 22.336 | E3.1 |  |
| INV-933CC8-99775b-C04 | retrieve_knowledge | ok | 0.732 | E4.1, E4.2, E4.3 |  |

LLM calls: 5 · tokens in/out: 16446/877 · wall: 49.764 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*