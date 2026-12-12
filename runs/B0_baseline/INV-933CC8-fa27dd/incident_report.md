# Incident Report — CASE-933CC8

*Investigation `INV-933CC8-fa27dd` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | bruteforce |
| Severity | low |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows characteristics of a slowloris DDoS attack, supported by the model and knowledge of the attack pattern.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Single connection attempt rejected (REJ) with very short duration and minimal packet exchange. [`E1.1` (inspect_traffic, INV-933CC8-fa27dd-C01), `E1.2` (inspect_traffic, INV-933CC8-fa27dd-C01)]

### Detector evidence
- High model confidence in 'bruteforce' class with significant contributions from 'dst_port', 'src_ip_bytes', and 'src_bytes_per_pkt'. [`E2.1` (run_detector, INV-933CC8-fa27dd-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Supports 'bruteforce' class with contributions from 'dst_port', 'src_ip_bytes', and 'src_bytes_per_pkt'. [`E3.1` (explain_prediction, INV-933CC8-fa27dd-C03)]

### Security interpretation
- Knowledge of slowloris DDoS attack aligns with the traffic pattern. [`E4.2` (retrieve_knowledge, INV-933CC8-fa27dd-C04)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

## Alternative explanations
- Benign network scan or probe
- False positive by the detector

## Limitations
- Single-flow view
- No timestamps

## Recommended response
Monitor the network for further signs of DDoS activity and consider implementing per-IP connection limits and timeouts as a mitigation.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-933CC8-fa27dd-C01 | inspect_traffic | ok | 16.253 | E1.1, E1.2, E1.3 |  |
| INV-933CC8-fa27dd-C02 | run_detector | ok | 33.998 | E2.1 |  |
| INV-933CC8-fa27dd-C03 | explain_prediction | ok | 19.318 | E3.1 |  |
| INV-933CC8-fa27dd-C04 | retrieve_knowledge | ok | 1.349 | E4.1, E4.2, E4.3 |  |
| INV-933CC8-fa27dd-C05 | explain_prediction | ok | 47.686 | E5.1 |  |

LLM calls: 6 · tokens in/out: 21528/963 · wall: 55.539 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*