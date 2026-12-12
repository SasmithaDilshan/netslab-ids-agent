# Incident Report — DEV-C41416

*Investigation `INV-C41416-06bea9` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | low |
| Confidence in assessment | medium |
| Human review recommended | True |

## Summary
The traffic shows a single SSL connection with a connection state S1, which is rare in benign traffic. However, the model's confidence is low, and the traffic does not clearly indicate an attack.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The connection state S1 is rare in benign traffic. [`E1.2` (inspect_traffic, INV-C41416-06bea9-C01)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Detector evidence
- The model predicts 'benign' with low confidence. [`E2.1` (run_detector, INV-C41416-06bea9-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The connection state S1 supports the 'benign' class. [`E3.1` (explain_prediction, INV-C41416-06bea9-C03)]

### Security interpretation
- Network service discovery is a benign activity that can involve establishing connections to various ports. [`E4.2` (retrieve_knowledge, INV-C41416-06bea9-C04)] — passage `T1046-1`: [MITRE ATT&CK T1046 Network Service Discovery](https://attack.mitre.org/techniques/T1046/)

## Alternative explanations
- Network service discovery
- Probing or scanning

## Limitations
- Low model confidence
- Single flow view
- No timestamps

## Recommended response
Monitor the connection and gather more data.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-C41416-06bea9-C01 | inspect_traffic | ok | 119.919 | E1.1, E1.2, E1.3 |  |
| INV-C41416-06bea9-C02 | run_detector | ok | 106.727 | E2.1 |  |
| INV-C41416-06bea9-C03 | explain_prediction | ok | 33.363 | E3.1 |  |
| INV-C41416-06bea9-C04 | retrieve_knowledge | ok | 1.111 | E4.1, E4.2, E4.3 |  |

LLM calls: 6 · tokens in/out: 22113/1135 · wall: 61.239 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 4/4
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*