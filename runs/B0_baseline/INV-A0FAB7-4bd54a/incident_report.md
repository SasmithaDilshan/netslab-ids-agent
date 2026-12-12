# Incident Report — CASE-A0FAB7

*Investigation `INV-A0FAB7-4bd54a` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | dos |
| Severity | high |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic exhibits long-lived UDP connections to port 80, consistent with a Slowloris DoS attack, supported by the model and explanation.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows long-lived UDP connections to port 80. [`E1.1` (inspect_traffic, INV-A0FAB7-4bd54a-C01), `E1.2` (inspect_traffic, INV-A0FAB7-4bd54a-C01), `E1.3` (inspect_traffic, INV-A0FAB7-4bd54a-C01)]

### Detector evidence
- The model predicts 'dos' with high confidence. [`E2.1` (run_detector, INV-A0FAB7-4bd54a-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The duration and connection state support the 'dos' class. [`E3.1` (explain_prediction, INV-A0FAB7-4bd54a-C03)]

### Security interpretation
- The traffic matches the description of a Slowloris attack. [`E4.1` (retrieve_knowledge, INV-A0FAB7-4bd54a-C04)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

## Alternative explanations
- Port scanning
- Other low-and-slow DoS attacks

## Limitations
- Single-flow view
- No timestamps

## Recommended response
Implement per-IP connection limits and timeouts to mitigate the attack.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-A0FAB7-4bd54a-C01 | inspect_traffic | ok | 36.198 | E1.1, E1.2, E1.3 |  |
| INV-A0FAB7-4bd54a-C02 | run_detector | ok | 36.251 | E2.1 |  |
| INV-A0FAB7-4bd54a-C03 | explain_prediction | ok | 17.378 | E3.1 |  |
| INV-A0FAB7-4bd54a-C04 | retrieve_knowledge | ok | 0.521 | E4.1, E4.2, E4.3 |  |

LLM calls: 5 · tokens in/out: 16366/674 · wall: 41.324 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 6/6
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*