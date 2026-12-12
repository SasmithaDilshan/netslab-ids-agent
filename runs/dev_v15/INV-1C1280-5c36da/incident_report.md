# Incident Report — DEV-1C1280

*Investigation `INV-1C1280-5c36da` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | none |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows typical benign behavior, but the detector's prediction is weak. The knowledge suggests possible scanning or slowloris attack indicators, but the traffic does not clearly match these patterns.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows typical benign behavior with small packet sizes and short durations. [`E1.1` (inspect_traffic, INV-1C1280-5c36da-C01), `E1.2` (inspect_traffic, INV-1C1280-5c36da-C01), `E1.3` (inspect_traffic, INV-1C1280-5c36da-C01)]

### Detector evidence
- The detector predicts 'benign' with low confidence. [`E2.1` (run_detector, INV-1C1280-5c36da-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The explanation supports the 'benign' class, but the margin is very small. [`E3.1` (explain_prediction, INV-1C1280-5c36da-C03)]

### Security interpretation
- The traffic does not clearly match the patterns of scanning or slowloris attacks. [`E4.1` (retrieve_knowledge, INV-1C1280-5c36da-C04), `E4.2` (retrieve_knowledge, INV-1C1280-5c36da-C04), `E4.3` (retrieve_knowledge, INV-1C1280-5c36da-C04)] — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html) — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

## Alternative explanations
- Scanning or slowloris attack
- Benign UDP traffic

## Limitations
- Weak evidence from the detector
- Traffic does not clearly match attack patterns

## Recommended response
Monitor the traffic and consider human review if it continues.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-1C1280-5c36da-C01 | inspect_traffic | ok | 46.905 | E1.1, E1.2, E1.3 |  |
| INV-1C1280-5c36da-C02 | run_detector | ok | 127.765 | E2.1 |  |
| INV-1C1280-5c36da-C03 | explain_prediction | ok | 33.923 | E3.1 |  |
| INV-1C1280-5c36da-C04 | retrieve_knowledge | ok | 1.157 | E4.1, E4.2, E4.3 |  |

LLM calls: 5 · tokens in/out: 16761/904 · wall: 56.26 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 8/8
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': True, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*