# Incident Report — CASE-EDD1A7

*Investigation `INV-EDD1A7-a028a1` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **benign** |
| Suspected class | None |
| Severity | low |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows unusual HTTP GET requests, but the detector is very confident it is benign. The model supports this with typical benign features. However, the knowledge suggests potential DoS attack techniques that could explain the traffic.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows typical benign HTTP GET requests with a high transaction depth. [`E1.1` (inspect_traffic, INV-EDD1A7-a028a1-C01), `E1.2` (inspect_traffic, INV-EDD1A7-a028a1-C01), `E1.3` (inspect_traffic, INV-EDD1A7-a028a1-C01)]

### Detector evidence
- The detector is very confident (99.9%) that this is benign activity. [`E2.1` (run_detector, INV-EDD1A7-a028a1-C02)]  ⚠️ validator: ['unverified_number:99.9']

### Model explanation (TreeSHAP, raw log-odds)
- The model supports the 'web' class with features like HTTP status error and connection state. [`E3.1` (explain_prediction, INV-EDD1A7-a028a1-C03)]

### Security interpretation
- The knowledge suggests potential DoS attack techniques like HTTP floods and Slowloris attacks that could explain the traffic. [`E4.1` (retrieve_knowledge, INV-EDD1A7-a028a1-C04), `E4.2` (retrieve_knowledge, INV-EDD1A7-a028a1-C04), `E4.3` (retrieve_knowledge, INV-EDD1A7-a028a1-C04)] — passage `T1499.002-1`: [MITRE ATT&CK T1499.002 Endpoint Denial of Service: Service Exhaustion Flood](https://attack.mitre.org/techniques/T1499/002/) — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/) — passage `T1190-1`: [MITRE ATT&CK T1190 Exploit Public-Facing Application](https://attack.mitre.org/techniques/T1190/)

## Alternative explanations
- HTTP flood attack
- Slowloris attack
- Benign HTTP traffic with unusual patterns

## Limitations
- The detector is very confident, but the traffic shows unusual patterns.
- The knowledge suggests potential DoS attack techniques that could explain the traffic.

## Recommended response
Monitor the traffic and consider human review to confirm the benign nature of the activity.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-EDD1A7-a028a1-C01 | inspect_traffic | ok | 28.138 | E1.1, E1.2, E1.3 |  |
| INV-EDD1A7-a028a1-C02 | run_detector | ok | 67.198 | E2.1 |  |
| INV-EDD1A7-a028a1-C03 | explain_prediction | ok | 22.402 | E3.1 |  |
| INV-EDD1A7-a028a1-C04 | retrieve_knowledge | ok | 1.174 | E4.1, E4.2, E4.3 |  |

LLM calls: 5 · tokens in/out: 17000/956 · wall: 53.573 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 8/8
- Unsupported findings (automated): 1/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*