# Incident Report — CASE-DC3F3C

*Investigation `INV-DC3F3C-4b4a4f` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | low |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows a single connection to port 443 with a connection state 'S1', which is typical for HTTPS. The detector's prediction is weak, and the knowledge suggests potential service exhaustion, but the evidence is not conclusive.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Single connection to port 443 with connection state 'S1' [`E1.1` (inspect_traffic, INV-DC3F3C-4b4a4f-C01)]
- Multiple connections to the same destination [`E1.3` (inspect_traffic, INV-DC3F3C-4b4a4f-C01)]

### Detector evidence
- Detector predicts 'dos' with a weak score [`E2.1` (run_detector, INV-DC3F3C-4b4a4f-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Connection state 'S1' and lack of HTTP requests support 'ddos' [`E3.1` (explain_prediction, INV-DC3F3C-4b4a4f-C03)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)
- Multiple connections to the same destination oppose 'ddos' [`E3.1` (explain_prediction, INV-DC3F3C-4b4a4f-C03)]

### Security interpretation
- Service exhaustion flood targets a specific network service [`E4.2` (retrieve_knowledge, INV-DC3F3C-4b4a4f-C04)] — passage `T1499.002-1`: [MITRE ATT&CK T1499.002 Endpoint Denial of Service: Service Exhaustion Flood](https://attack.mitre.org/techniques/T1499/002/)

## Alternative explanations
- Benign web service connection
- Service exhaustion flood targeting the web service

## Limitations
- Weak evidence from the detector
- Multiple connections to the same destination
- Small margin in the detector's prediction

## Recommended response
Monitor the connection and review the traffic in context.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-DC3F3C-4b4a4f-C01 | inspect_traffic | ok | 42.68 | E1.1, E1.2, E1.3 |  |
| INV-DC3F3C-4b4a4f-C02 | run_detector | ok | 56.563 | E2.1 |  |
| INV-DC3F3C-4b4a4f-C03 | explain_prediction | ok | 22.503 | E3.1 |  |
| INV-DC3F3C-4b4a4f-C04 | retrieve_knowledge | ok | 0.361 | E4.1, E4.2 |  |

LLM calls: 6 · tokens in/out: 15574/1608 · wall: 72.592 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 6/6
- Unsupported findings (automated): 0/6
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': True, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*