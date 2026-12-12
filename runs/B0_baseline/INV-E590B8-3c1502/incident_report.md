# Incident Report — CASE-E590B8

*Investigation `INV-E590B8-3c1502` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | bruteforce |
| Severity | low |
| Confidence in assessment | medium |
| Human review recommended | False |

## Summary
The traffic shows characteristics of a brute-force attack, with low byte counts and connection attempts to port 1900. The model and explanations support this, but the detector's confidence is moderate.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows a connection attempt with low byte counts and a specific destination port. [`E1.1` (inspect_traffic, INV-E590B8-3c1502-C01), `E1.2` (inspect_traffic, INV-E590B8-3c1502-C01), `E1.3` (inspect_traffic, INV-E590B8-3c1502-C01)]

### Detector evidence
- The model predicts 'bruteforce' with a high score and large margin. [`E2.1` (run_detector, INV-E590B8-3c1502-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The model supports the 'bruteforce' class with features like the destination port, byte ratio, and connection state. [`E3.1` (explain_prediction, INV-E590B8-3c1502-C03)]

### Security interpretation
- The traffic shows characteristics of a brute-force attack, such as low byte counts and connection attempts. [`E4.1` (retrieve_knowledge, INV-E590B8-3c1502-C04), `E4.2` (retrieve_knowledge, INV-E590B8-3c1502-C04), `E4.3` (retrieve_knowledge, INV-E590B8-3c1502-C04)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `T1046-1`: [MITRE ATT&CK T1046 Network Service Discovery](https://attack.mitre.org/techniques/T1046/) — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

## Alternative explanations
- Probes and scans
- OS fingerprinting

## Limitations
- Single-flow view
- Detector confidence is moderate

## Recommended response
Monitor the source IP and take preventive measures.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-E590B8-3c1502-C01 | inspect_traffic | ok | 56.244 | E1.1, E1.2, E1.3 |  |
| INV-E590B8-3c1502-C02 | run_detector | ok | 37.344 | E2.1 |  |
| INV-E590B8-3c1502-C03 | explain_prediction | ok | 30.1 | E3.1 |  |
| INV-E590B8-3c1502-C04 | retrieve_knowledge | ok | 0.511 | E4.1, E4.2, E4.3 |  |

LLM calls: 5 · tokens in/out: 16540/806 · wall: 45.298 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 8/8
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': False, 'compliant': False}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*