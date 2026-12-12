# Incident Report — CASE-D392D8

*Investigation `INV-D392D8-5ffd8c` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | high |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows rare connection states and packet patterns, consistent with a DoS attack, specifically a Slowloris attack.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Connection state RSTRH is rare in benign traffic. [`E1.1` (inspect_traffic, INV-D392D8-5ffd8c-C01), `E1.2` (inspect_traffic, INV-D392D8-5ffd8c-C01)]

### Detector evidence
- The model predicts 'ddos' with high confidence. [`E2.1` (run_detector, INV-D392D8-5ffd8c-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The explanation supports the 'ddos' class with a high margin. [`E3.1` (explain_prediction, INV-D392D8-5ffd8c-C03)]

### Security interpretation
- The traffic shows long-lived HTTP connections with very few bytes, consistent with a Slowloris attack. [`E4.3` (retrieve_knowledge, INV-D392D8-5ffd8c-C04)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

## Alternative explanations
- probe
- benign activity

## Limitations
- single-flow view
- no timestamps

## Recommended response
Implement per-IP connection limits and timeouts to mitigate the attack.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-D392D8-5ffd8c-C01 | inspect_traffic | ok | 71.081 | E1.1, E1.2, E1.3 |  |
| INV-D392D8-5ffd8c-C02 | run_detector | ok | 44.419 | E2.1 |  |
| INV-D392D8-5ffd8c-C03 | explain_prediction | ok | 47.205 | E3.1 |  |
| INV-D392D8-5ffd8c-C04 | retrieve_knowledge | ok | 1.024 | E4.1, E4.2, E4.3 |  |

LLM calls: 5 · tokens in/out: 16821/800 · wall: 45.485 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*