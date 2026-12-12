# Incident Report — CASE-FE6947

*Investigation `INV-FE6947-48c1dc` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **benign** |
| Suspected class | benign |
| Severity | none |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows typical benign HTTP behavior with normal connection states and transaction depths, supported by the model and knowledge.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The connection state is SF, indicating normal establishment and termination. [`E1.1` (inspect_traffic, INV-FE6947-48c1dc-C01), `E4.1` (retrieve_knowledge, INV-FE6947-48c1dc-C04)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)
- The HTTP transaction depth is 103, which is within the typical range for benign traffic. [`E1.1` (inspect_traffic, INV-FE6947-48c1dc-C01)]

### Detector evidence
- The model predicts 'benign' with very high confidence. [`E2.1` (run_detector, INV-FE6947-48c1dc-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The explanation supports the benign class with contributions from HTTP transaction depth and connection state. [`E3.1` (explain_prediction, INV-FE6947-48c1dc-C03)]

### Security interpretation
- The traffic does not show signs of being a DDoS or other attack. [`E4.2` (retrieve_knowledge, INV-FE6947-48c1dc-C04)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

## Alternative explanations

## Limitations

## Recommended response
No action required

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-FE6947-48c1dc-C01 | inspect_traffic | ok | 31.382 | E1.1, E1.2, E1.3 |  |
| INV-FE6947-48c1dc-C02 | run_detector | ok | 24.9 | E2.1 |  |
| INV-FE6947-48c1dc-C03 | explain_prediction | ok | 28.541 | E3.1 |  |
| INV-FE6947-48c1dc-C04 | retrieve_knowledge | ok | 0.386 | E4.1, E4.2 |  |

LLM calls: 5 · tokens in/out: 11571/780 · wall: 37.193 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 6/6
- Unsupported findings (automated): 0/5
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*