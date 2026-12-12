# Incident Report — CASE-FAAA35

*Investigation `INV-FAAA35-1d1dfd` · run `diagnostic:explain_prediction` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | none |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows typical HTTP GET requests, and the detector's prediction is uncertain. The knowledge base does not provide clear evidence of an attack.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows typical HTTP GET requests with a short duration and normal packet counts. [`E1.1` (inspect_traffic, INV-FAAA35-1d1dfd-C01), `E1.2` (inspect_traffic, INV-FAAA35-1d1dfd-C01), `E1.3` (inspect_traffic, INV-FAAA35-1d1dfd-C01)]

### Detector evidence
- The detector's prediction of 'bruteforce' is uncertain. [`E2.1` (run_detector, INV-FAAA35-1d1dfd-C02)]

### Security interpretation
- The traffic does not show characteristics of HTTP floods or Slowloris attacks. [`E6.2` (retrieve_knowledge, INV-FAAA35-1d1dfd-C06), `E6.3` (retrieve_knowledge, INV-FAAA35-1d1dfd-C06)] — passage `T1499.002-1`: [MITRE ATT&CK T1499.002 Endpoint Denial of Service: Service Exhaustion Flood](https://attack.mitre.org/techniques/T1499/002/) — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

## Alternative explanations
- Benign HTTP requests
- HTTP flood (uncertain)
- Slowloris attack (uncertain)

## Limitations
- Explain_prediction tool unavailable
- Detector prediction is uncertain

## Recommended response
Monitor the traffic and consider human review if the pattern persists.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-FAAA35-1d1dfd-C01 | inspect_traffic | ok | 70.289 | E1.1, E1.2, E1.3 |  |
| INV-FAAA35-1d1dfd-C02 | run_detector | ok | 42.782 | E2.1 |  |
| INV-FAAA35-1d1dfd-C03 | explain_prediction | unavailable | 0.0 |  |  |
| INV-FAAA35-1d1dfd-C04 | explain_prediction | unavailable | 0.0 |  |  |
| INV-FAAA35-1d1dfd-C05 | retrieve_knowledge | ok | 0.387 | E5.1, E5.2, E5.3 |  |
| INV-FAAA35-1d1dfd-C06 | retrieve_knowledge | ok | 0.0 | E6.1, E6.2, E6.3 | INV-FAAA35-1d1dfd-C05 |

LLM calls: 8 · tokens in/out: 30891/1315 · wall: 72.624 s

## Validation
- Required tools complete: **False** ['explain_prediction']
- Evidence references resolved: 6/6
- Unsupported findings (automated): 0/3
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*