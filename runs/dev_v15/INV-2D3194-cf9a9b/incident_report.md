# Incident Report — DEV-2D3194

*Investigation `INV-2D3194-cf9a9b` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | bruteforce |
| Severity | low |
| Confidence in assessment | medium |
| Human review recommended | False |

## Summary
The model predicts 'bruteforce' with high confidence, and the traffic shows typical SSH connection behavior. The 'src_bytes_per_pkt' value supports the model's prediction, indicating a potential brute-force attack.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic is an SSH connection with typical behavior. [`E1.1` (inspect_traffic, INV-2D3194-cf9a9b-C01), `E1.2` (inspect_traffic, INV-2D3194-cf9a9b-C01), `E1.3` (inspect_traffic, INV-2D3194-cf9a9b-C01)]

### Detector evidence
- The model predicts 'bruteforce' with high confidence. [`E2.1` (run_detector, INV-2D3194-cf9a9b-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The 'src_bytes_per_pkt' value supports the model's prediction of a brute-force attack. [`E3.1` (explain_prediction, INV-2D3194-cf9a9b-C03)]

## Alternative explanations
- SSH connection with typical behavior
- Brute-force attack with unusual 'src_bytes_per_pkt' value

## Limitations
- Single-flow view without timestamps
- Insufficient context for definitive classification

## Recommended response
Implement rate limiting and monitor the connection for further signs of brute-force activity.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-2D3194-cf9a9b-C01 | inspect_traffic | ok | 358.03 | E1.1, E1.2, E1.3 |  |
| INV-2D3194-cf9a9b-C02 | run_detector | ok | 49.618 | E2.1 |  |
| INV-2D3194-cf9a9b-C03 | explain_prediction | ok | 29.015 | E3.1 |  |
| INV-2D3194-cf9a9b-C04 | retrieve_knowledge | ok | 0.709 | E4.1, E4.2, E4.3 |  |

LLM calls: 6 · tokens in/out: 22282/1262 · wall: 66.901 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/3
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*