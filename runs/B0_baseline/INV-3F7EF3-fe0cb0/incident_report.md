# Incident Report — CASE-3F7EF3

*Investigation `INV-3F7EF3-fe0cb0` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | web |
| Severity | low |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows typical HTTP request patterns, and the detector is confident with a high score of 0.999998 for the 'web' class.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows typical HTTP request patterns with a single source IP and a mix of connection states. [`E1.1` (inspect_traffic, INV-3F7EF3-fe0cb0-C01), `E1.2` (inspect_traffic, INV-3F7EF3-fe0cb0-C01), `E1.3` (inspect_traffic, INV-3F7EF3-fe0cb0-C01)]

### Detector evidence
- The detector predicts 'web' with very high confidence, with a score of 0.999998. [`E2.1` (run_detector, INV-3F7EF3-fe0cb0-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The explanation for 'ddos' shows opposing contributions, opposing the 'ddos' class. [`E3.1` (explain_prediction, INV-3F7EF3-fe0cb0-C03)]

### Security interpretation
- The knowledge suggests a possible slowloris attack, but the evidence is not strong enough to rule out benign activity. [`E4.1` (retrieve_knowledge, INV-3F7EF3-fe0cb0-C04), `E4.2` (retrieve_knowledge, INV-3F7EF3-fe0cb0-C04), `E4.3` (retrieve_knowledge, INV-3F7EF3-fe0cb0-C04)] — passage `ZEEK-LOG-1`: [Zeek documentation: conn.log](https://docs.zeek.org/en/master/logs/conn.html) — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/) — passage `NIST-61-1`: [NIST SP 800-61 Rev. 3: Incident Response Recommendations and Considerations for Cybersecurity Risk Management (2025)](https://doi.org/10.6028/NIST.SP.800-61r3)

## Alternative explanations
- Benign HTTP request
- Slowloris attack

## Limitations
- Traffic shows typical HTTP request patterns
- Knowledge suggests possible slowloris attack, but evidence is not strong enough

## Recommended response
Monitor the traffic and take appropriate security measures to mitigate potential web-based attacks.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-3F7EF3-fe0cb0-C01 | inspect_traffic | ok | 116.079 | E1.1, E1.2, E1.3 |  |
| INV-3F7EF3-fe0cb0-C02 | run_detector | ok | 50.847 | E2.1 |  |
| INV-3F7EF3-fe0cb0-C03 | explain_prediction | ok | 30.572 | E3.1 |  |
| INV-3F7EF3-fe0cb0-C04 | retrieve_knowledge | ok | 11.294 | E4.1, E4.2, E4.3 |  |

LLM calls: 6 · tokens in/out: 22480/1513 · wall: 79.669 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 8/8
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*