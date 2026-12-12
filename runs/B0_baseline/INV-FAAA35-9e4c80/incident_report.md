# Incident Report — CASE-FAAA35

*Investigation `INV-FAAA35-9e4c80` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | low |
| Confidence in assessment | medium |
| Human review recommended | True |

## Summary
The traffic shows typical HTTP GET requests with low HTTP status errors and high byte ratio, which could indicate a brute-force attack. However, the model's confidence is moderate, and the traffic also shows benign behavior. The knowledge suggests that HTTP flood and slowloris attacks are common, but the evidence is not conclusive.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows typical HTTP GET requests with low HTTP status errors and high byte ratio. [`E1.1` (inspect_traffic, INV-FAAA35-9e4c80-C01), `E1.2` (inspect_traffic, INV-FAAA35-9e4c80-C01), `E1.3` (inspect_traffic, INV-FAAA35-9e4c80-C01)]

### Detector evidence
- The model predicts 'bruteforce' with a moderate score. [`E2.1` (run_detector, INV-FAAA35-9e4c80-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The explanation supports the 'bruteforce' class with features like high byte ratio, low HTTP status errors, and specific connection states. [`E3.1` (explain_prediction, INV-FAAA35-9e4c80-C03)]

### Security interpretation
- The knowledge suggests that HTTP flood and slowloris attacks are common. [`E4.1` (retrieve_knowledge, INV-FAAA35-9e4c80-C04), `E4.2` (retrieve_knowledge, INV-FAAA35-9e4c80-C04), `E4.3` (retrieve_knowledge, INV-FAAA35-9e4c80-C04)] — passage `T1190-1`: [MITRE ATT&CK T1190 Exploit Public-Facing Application](https://attack.mitre.org/techniques/T1190/) — passage `T1499.002-1`: [MITRE ATT&CK T1499.002 Endpoint Denial of Service: Service Exhaustion Flood](https://attack.mitre.org/techniques/T1499/002/) — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

## Alternative explanations
- Benign HTTP requests
- HTTP flood attack
- Slowloris attack

## Limitations
- The model's confidence is moderate.
- The traffic shows typical benign behavior.

## Recommended response
Monitor the traffic and consider additional context.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-FAAA35-9e4c80-C01 | inspect_traffic | ok | 33.744 | E1.1, E1.2, E1.3 |  |
| INV-FAAA35-9e4c80-C02 | run_detector | ok | 36.281 | E2.1 |  |
| INV-FAAA35-9e4c80-C03 | explain_prediction | ok | 26.852 | E3.1 |  |
| INV-FAAA35-9e4c80-C04 | retrieve_knowledge | ok | 0.601 | E4.1, E4.2, E4.3 |  |

LLM calls: 5 · tokens in/out: 16938/932 · wall: 52.443 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 8/8
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*