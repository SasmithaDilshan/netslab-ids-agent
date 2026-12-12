# Incident Report — CASE-E590B8

*Investigation `INV-E590B8-30dc0c` · run `diagnostic:explain_prediction` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | low |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows characteristics of both a Slowloris DDoS attack and a network scan, but the model's prediction is not strongly supported.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Short-lived UDP connection with low byte counts [`E1.1` (inspect_traffic, INV-E590B8-30dc0c-C01), `E1.2` (inspect_traffic, INV-E590B8-30dc0c-C01), `E1.3` (inspect_traffic, INV-E590B8-30dc0c-C01)]

### Detector evidence
- Model predicts 'bruteforce' with moderate confidence [`E2.1` (run_detector, INV-E590B8-30dc0c-C02)]

### Security interpretation
- Traffic pattern consistent with Slowloris DDoS attack or network scan [`E5.1` (retrieve_knowledge, INV-E590B8-30dc0c-C05), `E5.2` (retrieve_knowledge, INV-E590B8-30dc0c-C05), `E5.3` (retrieve_knowledge, INV-E590B8-30dc0c-C05)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/) — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html)

## Alternative explanations
- Slowloris DDoS attack
- Network scan

## Limitations
- Explain_prediction tool unavailable
- Insufficient model confidence

## Recommended response
Monitor the network for further suspicious activity and consider human review.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-E590B8-30dc0c-C01 | inspect_traffic | ok | 61.353 | E1.1, E1.2, E1.3 |  |
| INV-E590B8-30dc0c-C02 | run_detector | ok | 44.094 | E2.1 |  |
| INV-E590B8-30dc0c-C03 | explain_prediction | unavailable | 0.0 |  |  |
| INV-E590B8-30dc0c-C04 | explain_prediction | unavailable | 0.0 |  |  |
| INV-E590B8-30dc0c-C05 | retrieve_knowledge | ok | 0.479 | E5.1, E5.2, E5.3 |  |

LLM calls: 7 · tokens in/out: 24468/1077 · wall: 58.168 s

## Validation
- Required tools complete: **False** ['explain_prediction']
- Evidence references resolved: 7/7
- Unsupported findings (automated): 0/3
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*