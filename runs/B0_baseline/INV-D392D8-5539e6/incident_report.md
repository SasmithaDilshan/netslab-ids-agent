# Incident Report — CASE-D392D8

*Investigation `INV-D392D8-5539e6` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | high |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic exhibits rare connection states and packet patterns, consistent with a DDoS attack, specifically a Slowloris attack.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Connection state RSTRH is rare in benign traffic. [`E1.1` (inspect_traffic, INV-D392D8-5539e6-C01), `E1.2` (inspect_traffic, INV-D392D8-5539e6-C01)]

### Detector evidence
- The model predicts 'ddos' with high confidence. [`E2.1` (run_detector, INV-D392D8-5539e6-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The explanation supports the 'ddos' class with a high margin. [`E3.1` (explain_prediction, INV-D392D8-5539e6-C03)]

### Security interpretation
- The traffic shows characteristics of a Slowloris attack, such as low byte counts and high packet rate. [`E4.1` (retrieve_knowledge, INV-D392D8-5539e6-C04), `E4.2` (retrieve_knowledge, INV-D392D8-5539e6-C04), `E4.3` (retrieve_knowledge, INV-D392D8-5539e6-C04)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `T1498.001-3`: [MITRE ATT&CK T1498.001 Network Denial of Service: Direct Network Flood](https://attack.mitre.org/techniques/T1498/001/) — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

## Alternative explanations
- Probing or scanning activity
- Normal network traffic

## Limitations
- Single-flow view
- No timestamps

## Recommended response
Implement rate limiting and connection timeouts to mitigate the attack.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-D392D8-5539e6-C01 | inspect_traffic | ok | 99.467 | E1.1, E1.2, E1.3 |  |
| INV-D392D8-5539e6-C02 | run_detector | ok | 66.291 | E2.1 |  |
| INV-D392D8-5539e6-C03 | explain_prediction | ok | 22.757 | E3.1 |  |
| INV-D392D8-5539e6-C04 | retrieve_knowledge | ok | 0.413 | E4.1, E4.2, E4.3 |  |

LLM calls: 5 · tokens in/out: 16841/848 · wall: 48.787 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 7/7
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*