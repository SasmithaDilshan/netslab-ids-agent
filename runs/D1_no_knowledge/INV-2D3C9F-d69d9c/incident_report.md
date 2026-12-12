# Incident Report — CASE-2D3C9F

*Investigation `INV-2D3C9F-d69d9c` · run `diagnostic:retrieve_knowledge` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | probe |
| Severity | low |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows characteristics of a probing attempt, including a connection attempt rejected and a non-standard destination port, supported by the model's high confidence in the 'probe' class.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Connection attempt rejected (REJ) with a non-standard destination port (30789) [`E1.1` (inspect_traffic, INV-2D3C9F-d69d9c-C01), `E1.2` (inspect_traffic, INV-2D3C9F-d69d9c-C01), `E1.3` (inspect_traffic, INV-2D3C9F-d69d9c-C01)]

### Detector evidence
- High confidence in 'probe' class (0.999993) [`E2.1` (run_detector, INV-2D3C9F-d69d9c-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Supports: dst_port, src_bytes_per_pkt, conn_state, byte_ratio_dst_src, src_ip_bytes, dst_port_wellknown, pkt_ratio_dst_src, src_pkts [`E3.1` (explain_prediction, INV-2D3C9F-d69d9c-C03)]

## Alternative explanations
- Benign network activity
- Other benign network scans or probes

## Limitations
- Knowledge retrieval tool unavailable
- Single-flow view

## Recommended response
Monitor the network for similar activities and consider implementing more granular monitoring or logging.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-2D3C9F-d69d9c-C01 | inspect_traffic | ok | 23.079 | E1.1, E1.2, E1.3 |  |
| INV-2D3C9F-d69d9c-C02 | run_detector | ok | 40.514 | E2.1 |  |
| INV-2D3C9F-d69d9c-C03 | explain_prediction | ok | 29.119 | E3.1 |  |
| INV-2D3C9F-d69d9c-C04 | retrieve_knowledge | unavailable | 0.0 |  |  |

LLM calls: 5 · tokens in/out: 15892/746 · wall: 40.524 s

## Validation
- Required tools complete: **False** ['retrieve_knowledge']
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/3
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*