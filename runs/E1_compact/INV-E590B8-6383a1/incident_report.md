# Incident Report — CASE-E590B8

*Investigation `INV-E590B8-6383a1` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | low |
| Confidence in assessment | medium |
| Human review recommended | True |

## Summary
The traffic shows a single UDP connection attempt with no replies, typical of benign traffic. The detector's weak confidence and explanations suggest both benign and DDoS attack possibilities.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Single UDP connection attempt with no replies. [`E1.1` (inspect_traffic, INV-E590B8-6383a1-C01)]

### Detector evidence
- Detector predicts 'bruteforce' with a score of 32.58%. [`E2.1` (run_detector, INV-E590B8-6383a1-C02)]  ⚠️ validator: ['unverified_number:32.58']

### Model explanation (TreeSHAP, raw log-odds)
- High packet rate and low byte ratio support 'ddos' class. [`E3.1` (explain_prediction, INV-E590B8-6383a1-C03)] — passage `T1498.001-3`: [MITRE ATT&CK T1498.001 Network Denial of Service: Direct Network Flood](https://attack.mitre.org/techniques/T1498/001/)
- Connection state 'S0' suggests a benign connection attempt. [`E3.1` (explain_prediction, INV-E590B8-6383a1-C03)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Security interpretation
- Connection attempt to port 1900 is typical of benign traffic. [`E4.1` (retrieve_knowledge, INV-E590B8-6383a1-C04)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)  ⚠️ validator: ['unverified_number:1900']

## Alternative explanations
- Benign connection attempt with no replies.
- DDoS attack with high packet rate and low byte ratio.

## Limitations
- Single-flow view
- Weak confidence in detector prediction

## Recommended response
Monitor the traffic and consider human review if more data becomes available.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-E590B8-6383a1-C01 | inspect_traffic | ok | 42.476 | E1.1, E1.2, E1.3 |  |
| INV-E590B8-6383a1-C02 | run_detector | ok | 36.223 | E2.1 |  |
| INV-E590B8-6383a1-C03 | explain_prediction | ok | 17.904 | E3.1 |  |
| INV-E590B8-6383a1-C04 | retrieve_knowledge | ok | 0.354 | E4.1, E4.2 |  |

LLM calls: 6 · tokens in/out: 15326/1416 · wall: 63.259 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 5/5
- Unsupported findings (automated): 2/5
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': True, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*