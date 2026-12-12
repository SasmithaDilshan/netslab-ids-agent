# Incident Report — CASE-20F2F7

*Investigation `INV-20F2F7-ba103f` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | low |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The model predicts a DDoS attack based on long connection duration and high data transfer, but the traffic observations are consistent with benign behavior.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic uses DNS queries with high data transfer and long duration. [`E1.1` (inspect_traffic, INV-20F2F7-ba103f-C01), `E1.2` (inspect_traffic, INV-20F2F7-ba103f-C01), `E1.3` (inspect_traffic, INV-20F2F7-ba103f-C01)]
- The traffic observations are consistent with benign behavior. [`E1.1` (inspect_traffic, INV-20F2F7-ba103f-C01), `E1.2` (inspect_traffic, INV-20F2F7-ba103f-C01), `E1.3` (inspect_traffic, INV-20F2F7-ba103f-C01)]

### Detector evidence
- The model predicts 'ddos' with high confidence. [`E2.1` (run_detector, INV-20F2F7-ba103f-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The explanation supports the 'ddos' class based on high data transfer and long duration. [`E3.1` (explain_prediction, INV-20F2F7-ba103f-C03)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)  ⚠️ validator: ['value_mismatch:files_total_bytes=3750.0']

## Alternative explanations
- Benign DNS query traffic
- Slowloris DDoS attack

## Limitations
- Single-flow view
- Conflicting model and traffic observations

## Recommended response
Monitor the network for similar patterns and consider human review.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-20F2F7-ba103f-C01 | inspect_traffic | ok | 41.647 | E1.1, E1.2, E1.3 |  |
| INV-20F2F7-ba103f-C02 | run_detector | ok | 38.104 | E2.1 |  |
| INV-20F2F7-ba103f-C03 | explain_prediction | ok | 25.807 | E3.1 |  |
| INV-20F2F7-ba103f-C04 | retrieve_knowledge | ok | 0.712 | E4.1, E4.2 |  |

LLM calls: 6 · tokens in/out: 15324/1277 · wall: 57.569 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 8/8
- Unsupported findings (automated): 1/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*