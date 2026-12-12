# Incident Report — CASE-D392D8

*Investigation `INV-D392D8-3c165c` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | high |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows rare connection states and a high share of connections with the same destination, which are characteristics of a DDoS attack. The model and explanation support this, and the knowledge passage confirms that many contributing sources is a characteristic of DDoS.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Rare connection state RSTRH [`E1.1` (inspect_traffic, INV-D392D8-3c165c-C01), `E1.2` (inspect_traffic, INV-D392D8-3c165c-C01)] — passage `T1498.001-2`: [MITRE ATT&CK T1498.001 Network Denial of Service: Direct Network Flood](https://attack.mitre.org/techniques/T1498/001/)
- High share of connections with the same destination [`E1.3` (inspect_traffic, INV-D392D8-3c165c-C01)]

### Detector evidence
- Model supports DDoS class [`E2.1` (run_detector, INV-D392D8-3c165c-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Explanation supports DDoS class [`E3.1` (explain_prediction, INV-D392D8-3c165c-C03)]

### Security interpretation
- Many contributing sources is a characteristic of DDoS [`E4.1` (retrieve_knowledge, INV-D392D8-3c165c-C04), `E4.2` (retrieve_knowledge, INV-D392D8-3c165c-C04)] — passage `T1498.001-2`: [MITRE ATT&CK T1498.001 Network Denial of Service: Direct Network Flood](https://attack.mitre.org/techniques/T1498/001/) — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

## Alternative explanations

## Limitations

## Recommended response
Implement rate limiting and IP blacklisting to mitigate the attack.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-D392D8-3c165c-C01 | inspect_traffic | ok | 71.533 | E1.1, E1.2, E1.3 |  |
| INV-D392D8-3c165c-C02 | run_detector | ok | 44.734 | E2.1 |  |
| INV-D392D8-3c165c-C03 | explain_prediction | ok | 21.515 | E3.1 |  |
| INV-D392D8-3c165c-C04 | retrieve_knowledge | ok | 0.475 | E4.1, E4.2 |  |

LLM calls: 6 · tokens in/out: 15523/1226 · wall: 56.234 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 7/7
- Unsupported findings (automated): 0/5
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*