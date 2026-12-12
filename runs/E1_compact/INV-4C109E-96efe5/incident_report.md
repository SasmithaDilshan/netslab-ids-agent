# Incident Report — CASE-4C109E

*Investigation `INV-4C109E-96efe5` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | low |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows a short-lived TCP connection with SYN and SYN-ACK exchanges, which is unusual for DDoS attacks. However, the detector is highly confident that this is a DDoS attack, indicating a potential DDoS attempt.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows a short-lived TCP connection with SYN and SYN-ACK exchanges. [`E1.1` (inspect_traffic, INV-4C109E-96efe5-C01)]

### Detector evidence
- The detector is highly confident that this is a DDoS attack. [`E2.1` (run_detector, INV-4C109E-96efe5-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The connection's short duration and lack of termination are unusual for DDoS attacks. [`E3.1` (explain_prediction, INV-4C109E-96efe5-C03)]

### Security interpretation
- The knowledge suggests that such connections can occur in DDoS attacks, but the pattern is not clear. [`E4.1` (retrieve_knowledge, INV-4C109E-96efe5-C04), `E4.2` (retrieve_knowledge, INV-4C109E-96efe5-C04)] — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html) — passage `RFC4987-1`: [RFC 4987: TCP SYN Flooding Attacks and Common Mitigations (Eddy, 2007)](https://www.rfc-editor.org/rfc/rfc4987)

## Alternative explanations
- The traffic could be a benign HTTP request.
- The traffic could be a short-lived DDoS attack, but the lack of termination is unusual.

## Limitations
- The connection's short duration and lack of termination are unusual for DDoS attacks.

## Recommended response
Monitor the connection and the network for any unusual activity.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-4C109E-96efe5-C01 | inspect_traffic | ok | 89.734 | E1.1, E1.2, E1.3 |  |
| INV-4C109E-96efe5-C02 | run_detector | ok | 76.233 | E2.1 |  |
| INV-4C109E-96efe5-C03 | explain_prediction | ok | 24.364 | E3.1 |  |
| INV-4C109E-96efe5-C04 | retrieve_knowledge | ok | 0.418 | E4.1, E4.2 |  |

LLM calls: 6 · tokens in/out: 15651/1578 · wall: 71.814 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*