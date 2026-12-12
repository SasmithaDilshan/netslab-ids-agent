# Incident Report — CASE-DC3F3C

*Investigation `INV-DC3F3C-08e19b` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | none |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows a single connection to port 443 with no HTTP requests or errors, which is typical of benign activity. The model's prediction is uncertain, and the explanations do not strongly support a 'dos' attack. The knowledge retrieved suggests that slowloris attacks could be a plausible explanation, but the current traffic does not match this pattern closely.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Single connection to port 443 with no HTTP requests or errors. [`E1.1` (inspect_traffic, INV-DC3F3C-08e19b-C01), `E1.2` (inspect_traffic, INV-DC3F3C-08e19b-C01), `E1.3` (inspect_traffic, INV-DC3F3C-08e19b-C01)]

### Detector evidence
- Model predicts 'dos' with low confidence. [`E2.1` (run_detector, INV-DC3F3C-08e19b-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Explanations support 'dos' due to destination port 443, lack of file transfers, and packet rate. [`E3.1` (explain_prediction, INV-DC3F3C-08e19b-C03)]

### Security interpretation
- Knowledge suggests slowloris attacks could be a plausible explanation. [`E4.1` (retrieve_knowledge, INV-DC3F3C-08e19b-C04), `E4.2` (retrieve_knowledge, INV-DC3F3C-08e19b-C04)] — passage `T1190-1`: [MITRE ATT&CK T1190 Exploit Public-Facing Application](https://attack.mitre.org/techniques/T1190/) — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

## Alternative explanations
- Benign activity: Single connection to a common port with no HTTP requests.
- Slowloris attack: Long-lived HTTP connections with very few bytes.

## Limitations
- Weak evidence from the model
- Traffic does not strongly match known attack patterns

## Recommended response
Monitor the traffic and consider human review.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-DC3F3C-08e19b-C01 | inspect_traffic | ok | 37.857 | E1.1, E1.2, E1.3 |  |
| INV-DC3F3C-08e19b-C02 | run_detector | ok | 94.603 | E2.1 |  |
| INV-DC3F3C-08e19b-C03 | explain_prediction | ok | 22.523 | E3.1 |  |
| INV-DC3F3C-08e19b-C04 | retrieve_knowledge | ok | 0.42 | E4.1, E4.2 |  |

LLM calls: 6 · tokens in/out: 15439/1408 · wall: 64.294 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 7/7
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*