# Incident Report — CASE-2D3C9F

*Investigation `INV-2D3C9F-c8cedf` · run `diagnostic:explain_prediction` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | probe |
| Severity | low |
| Confidence in assessment | medium |
| Human review recommended | True |

## Summary
The traffic shows a connection attempt rejected with minimal packet exchange, which is rare in benign traffic. The detector predicts 'probe' with very high confidence.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Connection attempt rejected with minimal packet exchange [`E1.1` (inspect_traffic, INV-2D3C9F-c8cedf-C01), `E1.2` (inspect_traffic, INV-2D3C9F-c8cedf-C01), `E1.3` (inspect_traffic, INV-2D3C9F-c8cedf-C01)]

### Detector evidence
- Detector predicts 'probe' with very high confidence [`E2.1` (run_detector, INV-2D3C9F-c8cedf-C02)]

### Security interpretation
- Connection attempt rejected (REJ) is rare in benign traffic [`E6.1` (retrieve_knowledge, INV-2D3C9F-c8cedf-C06)] — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

## Alternative explanations
- benign network scan or probe
- false positive due to model leakage

## Limitations
- explain_prediction tool unavailable
- single-flow view

## Recommended response
Monitor the network for similar activities and consider a manual review.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-2D3C9F-c8cedf-C01 | inspect_traffic | ok | 19.342 | E1.1, E1.2, E1.3 |  |
| INV-2D3C9F-c8cedf-C02 | run_detector | ok | 36.581 | E2.1 |  |
| INV-2D3C9F-c8cedf-C03 | explain_prediction | unavailable | 0.0 |  |  |
| INV-2D3C9F-c8cedf-C04 | explain_prediction | unavailable | 0.0 |  |  |
| INV-2D3C9F-c8cedf-C05 | retrieve_knowledge | ok | 0.893 | E5.1, E5.2, E5.3 |  |
| INV-2D3C9F-c8cedf-C06 | retrieve_knowledge | ok | 0.0 | E6.1, E6.2, E6.3 | INV-2D3C9F-c8cedf-C05 |

LLM calls: 8 · tokens in/out: 29334/1071 · wall: 58.712 s

## Validation
- Required tools complete: **False** ['explain_prediction']
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/3
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*