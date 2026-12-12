# Incident Report — CASE-933CC8

*Investigation `INV-933CC8-e5106b` · run `diagnostic:retrieve_knowledge` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | bruteforce |
| Severity | low |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows a single connection attempt rejected with minimal packet exchange, consistent with a brute-force attack pattern.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Single connection attempt rejected (REJ) with minimal packet exchange. [`E1.1` (inspect_traffic, INV-933CC8-e5106b-C01), `E1.2` (inspect_traffic, INV-933CC8-e5106b-C01), `E1.3` (inspect_traffic, INV-933CC8-e5106b-C01)]

### Detector evidence
- High confidence in 'bruteforce' class from the model. [`E2.1` (run_detector, INV-933CC8-e5106b-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Strong contributions from 'dst_port', 'src_ip_bytes', and 'src_bytes_per_pkt' support 'bruteforce' class. [`E3.1` (explain_prediction, INV-933CC8-e5106b-C03)]

## Alternative explanations

## Limitations
- Knowledge retrieval tool unavailable

## Recommended response
Monitor the source IP for further brute-force attempts and consider rate limiting or blocking the IP if necessary.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-933CC8-e5106b-C01 | inspect_traffic | ok | 45.927 | E1.1, E1.2, E1.3 |  |
| INV-933CC8-e5106b-C02 | run_detector | ok | 50.871 | E2.1 |  |
| INV-933CC8-e5106b-C03 | explain_prediction | ok | 27.664 | E3.1 |  |
| INV-933CC8-e5106b-C04 | retrieve_knowledge | unavailable | 0.0 |  |  |

LLM calls: 5 · tokens in/out: 16002/701 · wall: 38.944 s

## Validation
- Required tools complete: **False** ['retrieve_knowledge']
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/3
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*