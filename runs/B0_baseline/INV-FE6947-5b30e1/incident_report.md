# Incident Report — CASE-FE6947

*Investigation `INV-FE6947-5b30e1` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **benign** |
| Suspected class | None |
| Severity | low |
| Confidence in assessment | medium |
| Human review recommended | True |

## Summary
The traffic shows typical HTTP behavior with normal connection states and byte counts, and the detector predicts 'benign' with a very high confidence but a weak margin. The slowloris DDoS attack scenario is a plausible alternative explanation, but the evidence is not strong enough to decisively rule out benign behavior.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows typical HTTP behavior with normal connection states and byte counts. [`E1.1` (inspect_traffic, INV-FE6947-5b30e1-C01), `E1.2` (inspect_traffic, INV-FE6947-5b30e1-C01), `E1.3` (inspect_traffic, INV-FE6947-5b30e1-C01)]

### Detector evidence
- The detector predicts 'benign' with a very high confidence but a weak margin. [`E2.1` (run_detector, INV-FE6947-5b30e1-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The model supports the 'benign' class strongly, with a large margin of 5.79967. [`E3.1` (explain_prediction, INV-FE6947-5b30e1-C03)]

### Security interpretation
- The traffic could be part of a slowloris DDoS attack, involving long-lived HTTP connections. [`E4.1` (retrieve_knowledge, INV-FE6947-5b30e1-C04), `E4.2` (retrieve_knowledge, INV-FE6947-5b30e1-C04), `E4.3` (retrieve_knowledge, INV-FE6947-5b30e1-C04)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `T1499.002-1`: [MITRE ATT&CK T1499.002 Endpoint Denial of Service: Service Exhaustion Flood](https://attack.mitre.org/techniques/T1499/002/) — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

## Alternative explanations
- Benign HTTP traffic
- Slowloris DDoS attack

## Limitations
- Weak margin from the detector
- Single-flow view
- No timestamps

## Recommended response
Monitor the traffic and consider human review if it continues or changes.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-FE6947-5b30e1-C01 | inspect_traffic | ok | 33.232 | E1.1, E1.2, E1.3 |  |
| INV-FE6947-5b30e1-C02 | run_detector | ok | 29.26 | E2.1 |  |
| INV-FE6947-5b30e1-C03 | explain_prediction | ok | 21.672 | E3.1 |  |
| INV-FE6947-5b30e1-C04 | retrieve_knowledge | ok | 0.616 | E4.1, E4.2, E4.3 |  |

LLM calls: 6 · tokens in/out: 22744/1514 · wall: 76.924 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 8/8
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*