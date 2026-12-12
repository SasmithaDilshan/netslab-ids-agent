# Incident Report — CASE-933CC8

*Investigation `INV-933CC8-5c157c` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | bruteforce |
| Severity | low |
| Confidence in assessment | medium |
| Human review recommended | False |

## Summary
The traffic shows a single connection attempt rejected, which is rare in benign traffic. The model predicts 'bruteforce' with high confidence, supported by features like the high dst_port value.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Single connection attempt rejected with high dst_port value [`E1.1` (inspect_traffic, INV-933CC8-5c157c-C01), `E1.2` (inspect_traffic, INV-933CC8-5c157c-C01), `E1.3` (inspect_traffic, INV-933CC8-5c157c-C01)] — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Detector evidence
- Model predicts 'bruteforce' with high confidence [`E2.1` (run_detector, INV-933CC8-5c157c-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- High dst_port value supports 'bruteforce' class [`E3.1` (explain_prediction, INV-933CC8-5c157c-C03)]

### Security interpretation
- Single connection attempt rejected is a characteristic of DoS attacks [`E4.1` (retrieve_knowledge, INV-933CC8-5c157c-C04)] — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

## Alternative explanations
- Single-source DoS attack

## Limitations
- Single-flow view
- No timestamps

## Recommended response
Monitor and log the source IP for further investigation

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-933CC8-5c157c-C01 | inspect_traffic | ok | 29.869 | E1.1, E1.2, E1.3 |  |
| INV-933CC8-5c157c-C02 | run_detector | ok | 49.453 | E2.1 |  |
| INV-933CC8-5c157c-C03 | explain_prediction | ok | 27.878 | E3.1 |  |
| INV-933CC8-5c157c-C04 | retrieve_knowledge | ok | 1.326 | E4.1, E4.2, E4.3 |  |

LLM calls: 6 · tokens in/out: 21606/1121 · wall: 59.403 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 6/6
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*