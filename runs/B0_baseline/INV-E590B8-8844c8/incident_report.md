# Incident Report — CASE-E590B8

*Investigation `INV-E590B8-8844c8` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | low |
| Confidence in assessment | medium |
| Human review recommended | True |

## Summary
The traffic shows characteristics of a brute-force attack, but the model's confidence is low. The traffic could also be a port scan or a Slowloris DDoS attack.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows a connection attempt with a short duration and low byte counts, which is rare in benign traffic. [`E1.1` (inspect_traffic, INV-E590B8-8844c8-C01), `E1.2` (inspect_traffic, INV-E590B8-8844c8-C01)]

### Detector evidence
- The model predicts 'bruteforce' with a high score, but the margin is not large. [`E2.1` (run_detector, INV-E590B8-8844c8-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The model supports the 'bruteforce' class with several features, but the opposing contributions are also significant. [`E3.1` (explain_prediction, INV-E590B8-8844c8-C03)]

### Security interpretation
- The traffic could be a port scan or a Slowloris DDoS attack, as suggested by the knowledge retrieved. [`E4.1` (retrieve_knowledge, INV-E590B8-8844c8-C04), `E4.2` (retrieve_knowledge, INV-E590B8-8844c8-C04), `E4.3` (retrieve_knowledge, INV-E590B8-8844c8-C04)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html) — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

## Alternative explanations
- Port scan
- Slowloris DDoS attack

## Limitations
- The model's confidence is low.
- The traffic could be a port scan or a Slowloris DDoS attack.

## Recommended response
Monitor the traffic and consider human review if it persists.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-E590B8-8844c8-C01 | inspect_traffic | ok | 87.674 | E1.1, E1.2, E1.3 |  |
| INV-E590B8-8844c8-C02 | run_detector | ok | 50.015 | E2.1 |  |
| INV-E590B8-8844c8-C03 | explain_prediction | ok | 31.609 | E3.1 |  |
| INV-E590B8-8844c8-C04 | retrieve_knowledge | ok | 0.409 | E4.1, E4.2, E4.3 |  |

LLM calls: 5 · tokens in/out: 16556/804 · wall: 47.04 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 7/7
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*