# Incident Report — CASE-17BD59

*Investigation `INV-17BD59-64a4d0` · run `diagnostic:explain_prediction` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | high |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows a rare connection state (RSTRH) and high byte counts, consistent with a DDoS attack. The detector is very confident (score: 0.919, margin: 0.839).

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Connection state RSTRH is rare in benign traffic. [`E1.1` (inspect_traffic, INV-17BD59-64a4d0-C01), `E1.2` (inspect_traffic, INV-17BD59-64a4d0-C01)]
- High byte counts are outside the typical range. [`E1.2` (inspect_traffic, INV-17BD59-64a4d0-C01)]

### Detector evidence
- The detector is very confident in the DDoS prediction. [`E2.1` (run_detector, INV-17BD59-64a4d0-C02)]

### Security interpretation
- RSTRH state is indicative of a DDoS attack. [`E4.1` (retrieve_knowledge, INV-17BD59-64a4d0-C04)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

## Alternative explanations

## Limitations
- explain_prediction tool unavailable
- single-flow view

## Recommended response
Implement rate limiting and connection rate monitoring to mitigate potential DDoS attacks.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-17BD59-64a4d0-C01 | inspect_traffic | ok | 94.034 | E1.1, E1.2, E1.3 |  |
| INV-17BD59-64a4d0-C02 | run_detector | ok | 45.739 | E2.1 |  |
| INV-17BD59-64a4d0-C03 | explain_prediction | unavailable | 0.0 |  |  |
| INV-17BD59-64a4d0-C04 | retrieve_knowledge | ok | 1.593 | E4.1, E4.2, E4.3 |  |

LLM calls: 6 · tokens in/out: 21070/1170 · wall: 60.935 s

## Validation
- Required tools complete: **False** ['explain_prediction']
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*