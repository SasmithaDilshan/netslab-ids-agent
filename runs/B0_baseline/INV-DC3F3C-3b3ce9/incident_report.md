# Incident Report — CASE-DC3F3C

*Investigation `INV-DC3F3C-3b3ce9` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | dos |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows characteristics of a DoS attack, specifically a Slowloris attack, with low packet and byte counts and an unusual connection state 'S1'.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Low number of packets and bytes [`E1.2` (inspect_traffic, INV-DC3F3C-3b3ce9-C01)]
- Unusual destination port 443 [`E1.1` (inspect_traffic, INV-DC3F3C-3b3ce9-C01)]
- Connection state 'S1' [`E1.1` (inspect_traffic, INV-DC3F3C-3b3ce9-C01)]

### Detector evidence
- High margin for 'dos' class [`E2.1` (run_detector, INV-DC3F3C-3b3ce9-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Supports 'dos' class [`E3.1` (explain_prediction, INV-DC3F3C-3b3ce9-C03)]

### Security interpretation
- Indicators of Slowloris attack [`E5.1` (retrieve_knowledge, INV-DC3F3C-3b3ce9-C05)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

## Alternative explanations
- benign HTTP request
- scanning activity

## Limitations
- single-flow view
- no timestamps

## Recommended response
Implement per-IP connection limits and timeouts to mitigate the attack.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-DC3F3C-3b3ce9-C01 | inspect_traffic | ok | 44.631 | E1.1, E1.2, E1.3 |  |
| INV-DC3F3C-3b3ce9-C02 | run_detector | ok | 27.316 | E2.1 |  |
| INV-DC3F3C-3b3ce9-C03 | explain_prediction | ok | 48.173 | E3.1 |  |
| INV-DC3F3C-3b3ce9-C04 | explain_prediction | ok | 18.393 | E4.1 |  |
| INV-DC3F3C-3b3ce9-C05 | retrieve_knowledge | ok | 1.187 | E5.1, E5.2, E5.3 |  |

LLM calls: 6 · tokens in/out: 22221/1177 · wall: 64.363 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 6/6
- Unsupported findings (automated): 0/6
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': True, 'cautious_outcome': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*