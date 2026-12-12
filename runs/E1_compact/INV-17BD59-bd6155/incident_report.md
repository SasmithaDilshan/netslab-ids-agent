# Incident Report — CASE-17BD59

*Investigation `INV-17BD59-bd6155` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | high |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows a connection state of RSTRH and high byte counts, which are rare in benign traffic. The model and knowledge confirm this as a DDoS attack, specifically an ACK flood.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Connection state RSTRH is rare in benign traffic. [`E1.1` (inspect_traffic, INV-17BD59-bd6155-C01), `E1.2` (inspect_traffic, INV-17BD59-bd6155-C01)]
- High byte counts are outside the benign range. [`E1.2` (inspect_traffic, INV-17BD59-bd6155-C01)]

### Detector evidence
- Model predicts 'ddos' with high confidence. [`E2.1` (run_detector, INV-17BD59-bd6155-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Explanation supports 'ddos' with significant contributions from connection state and byte counts. [`E3.1` (explain_prediction, INV-17BD59-bd6155-C03)]

### Security interpretation
- Knowledge confirms DDoS attack behavior. [`E4.1` (retrieve_knowledge, INV-17BD59-bd6155-C04), `E4.2` (retrieve_knowledge, INV-17BD59-bd6155-C04)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `CF-ACK-1`: [Cloudflare Learning Center: What is an ACK flood DDoS attack?](https://www.cloudflare.com/learning/ddos/what-is-an-ack-flood/)

## Alternative explanations

## Limitations

## Recommended response
Implement DDoS mitigation strategies such as rate limiting and IP blacklisting.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-17BD59-bd6155-C01 | inspect_traffic | ok | 69.61 | E1.1, E1.2, E1.3 |  |
| INV-17BD59-bd6155-C02 | run_detector | ok | 34.784 | E2.1 |  |
| INV-17BD59-bd6155-C03 | explain_prediction | ok | 17.146 | E3.1 |  |
| INV-17BD59-bd6155-C04 | retrieve_knowledge | ok | 0.788 | E4.1, E4.2 |  |

LLM calls: 5 · tokens in/out: 12451/861 · wall: 41.269 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 7/7
- Unsupported findings (automated): 0/5
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*