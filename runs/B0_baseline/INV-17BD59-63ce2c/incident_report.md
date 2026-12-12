# Incident Report — CASE-17BD59

*Investigation `INV-17BD59-63ce2c` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | high |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows characteristics of a DDoS attack, specifically an ACK flood, with high byte counts and a rare connection state RSTRH. The model and explanation support this, and the knowledge confirms the presence of such an attack.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Connection state RSTRH is rare in benign flows. [`E1.2` (inspect_traffic, INV-17BD59-63ce2c-C01)]
- High byte counts and duration are outside the typical range. [`E1.2` (inspect_traffic, INV-17BD59-63ce2c-C01)]

### Detector evidence
- The model predicts DDoS with high confidence. [`E2.1` (run_detector, INV-17BD59-63ce2c-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The connection state RSTRH supports the DDoS prediction. [`E3.1` (explain_prediction, INV-17BD59-63ce2c-C03)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)
- High byte counts and duration support the DDoS prediction. [`E3.1` (explain_prediction, INV-17BD59-63ce2c-C03)]

### Security interpretation
- The traffic is consistent with an ACK flood DDoS attack. [`E4.2` (retrieve_knowledge, INV-17BD59-63ce2c-C04)] — passage `CF-ACK-1`: [Cloudflare Learning Center: What is an ACK flood DDoS attack?](https://www.cloudflare.com/learning/ddos/what-is-an-ack-flood/)

## Alternative explanations
- Probe or scan activity
- Normal network traffic

## Limitations

## Recommended response
Implement rate limiting and packet filtering to mitigate the attack.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-17BD59-63ce2c-C01 | inspect_traffic | ok | 85.252 | E1.1, E1.2, E1.3 |  |
| INV-17BD59-63ce2c-C02 | run_detector | ok | 29.899 | E2.1 |  |
| INV-17BD59-63ce2c-C03 | explain_prediction | ok | 24.971 | E3.1 |  |
| INV-17BD59-63ce2c-C04 | retrieve_knowledge | ok | 0.792 | E4.1, E4.2, E4.3 |  |

LLM calls: 6 · tokens in/out: 22232/1420 · wall: 72.53 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 6/6
- Unsupported findings (automated): 0/6
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*