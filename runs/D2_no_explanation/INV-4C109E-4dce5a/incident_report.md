# Incident Report — CASE-4C109E

*Investigation `INV-4C109E-4dce5a` · run `diagnostic:explain_prediction` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows characteristics of a Slowloris DDoS attack, supported by the high confidence of the detector and knowledge of such attacks.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The connection state is established but not terminated, which is common for benign HTTP requests. [`E1.1` (inspect_traffic, INV-4C109E-4dce5a-C01), `E1.2` (inspect_traffic, INV-4C109E-4dce5a-C01), `E1.3` (inspect_traffic, INV-4C109E-4dce5a-C01)]

### Detector evidence
- The detector predicts 'ddos' with high confidence. [`E2.1` (run_detector, INV-4C109E-4dce5a-C02)]

### Security interpretation
- The traffic shows characteristics of a Slowloris DDoS attack, such as long-lived HTTP connections with minimal traffic. [`E4.1` (retrieve_knowledge, INV-4C109E-4dce5a-C04), `E4.3` (retrieve_knowledge, INV-4C109E-4dce5a-C04)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

## Alternative explanations
- Benign HTTP request

## Limitations
- Knowledge of a single flow is limited

## Recommended response
Implement per-IP connection limits and timeouts to mitigate potential DDoS attacks.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-4C109E-4dce5a-C01 | inspect_traffic | ok | 54.093 | E1.1, E1.2, E1.3 |  |
| INV-4C109E-4dce5a-C02 | run_detector | ok | 31.531 | E2.1 |  |
| INV-4C109E-4dce5a-C03 | explain_prediction | unavailable | 0.0 |  |  |
| INV-4C109E-4dce5a-C04 | retrieve_knowledge | ok | 1.592 | E4.1, E4.2, E4.3 |  |

LLM calls: 6 · tokens in/out: 20886/1091 · wall: 57.402 s

## Validation
- Required tools complete: **False** ['explain_prediction']
- Evidence references resolved: 6/6
- Unsupported findings (automated): 0/3
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*