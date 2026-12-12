# Incident Report — CASE-A0FAB7

*Investigation `INV-A0FAB7-c8bbbd` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | dos |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows a connection attempt with no data transfer and a short duration, consistent with a Slowloris DoS attack. The detector is very confident in this classification.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Connection attempt with no data transfer and short duration [`E1.1` (inspect_traffic, INV-A0FAB7-c8bbbd-C01), `E1.2` (inspect_traffic, INV-A0FAB7-c8bbbd-C01), `E5.1` (inspect_traffic, INV-A0FAB7-c8bbbd-C05)]

### Detector evidence
- High confidence from the detector [`E2.1` (run_detector, INV-A0FAB7-c8bbbd-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Connection state S0 supports DoS [`E3.1` (explain_prediction, INV-A0FAB7-c8bbbd-C03)]

### Security interpretation
- Slowloris attack pattern [`E4.2` (retrieve_knowledge, INV-A0FAB7-c8bbbd-C04)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

## Alternative explanations
- Benign connection attempt
- Other low-and-slow DoS attacks

## Limitations
- Single-flow view
- No timestamps

## Recommended response
Monitor the network for similar patterns and consider implementing per-IP connection limits and timeouts to mitigate potential Slowloris attacks.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-A0FAB7-c8bbbd-C01 | inspect_traffic | ok | 88.819 | E1.1, E1.2, E1.3 |  |
| INV-A0FAB7-c8bbbd-C02 | run_detector | ok | 37.696 | E2.1 |  |
| INV-A0FAB7-c8bbbd-C03 | explain_prediction | ok | 41.153 | E3.1 |  |
| INV-A0FAB7-c8bbbd-C04 | retrieve_knowledge | ok | 0.419 | E4.1, E4.2, E4.3 |  |
| INV-A0FAB7-c8bbbd-C05 | inspect_traffic | ok | 0.775 | E5.1, E5.2 |  |

LLM calls: 6 · tokens in/out: 21994/909 · wall: 54.943 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 6/6
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*