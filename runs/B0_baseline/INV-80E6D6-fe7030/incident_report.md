# Incident Report — CASE-80E6D6

*Investigation `INV-80E6D6-fe7030` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | bruteforce |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows unusual fields like 'service' and 'history', which are rare in benign traffic. The model predicts 'bruteforce' with high confidence, and the 'distinct_src_ips' being 3 supports this class.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The 'history' field shows a pattern that is unusual and rare in benign traffic. [`E1.1` (inspect_traffic, INV-80E6D6-fe7030-C01)] — passage `ZEEK-CONN-4`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)
- The 'distinct_src_ips' being 3 supports the 'bruteforce' class. [`E1.3` (inspect_traffic, INV-80E6D6-fe7030-C01)]

### Detector evidence
- The 'service' field (ftp) and 'dst_port' field (21) are the most significant contributors to the 'bruteforce' class. [`E2.1` (run_detector, INV-80E6D6-fe7030-C02)]
- The model predicts 'bruteforce' with a high margin of 0.999794. [`E2.1` (run_detector, INV-80E6D6-fe7030-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The 'dst_port' field (21) and 'hist_len' field support the 'probe' class. [`E5.1` (explain_prediction, INV-80E6D6-fe7030-C05)]
- The 'service' field (ftp) and 'dst_port' field (21) are the most significant contributors to the 'bruteforce' class. [`E3.1` (explain_prediction, INV-80E6D6-fe7030-C03)]

## Alternative explanations
- dos
- ddos

## Limitations
- dos/ddos uncertainty

## Recommended response
Implement filtering and blocking of attacking source addresses, targeted ports or abused protocols.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-80E6D6-fe7030-C01 | inspect_traffic | ok | 35.052 | E1.1, E1.2, E1.3 |  |
| INV-80E6D6-fe7030-C02 | run_detector | ok | 51.791 | E2.1 |  |
| INV-80E6D6-fe7030-C03 | explain_prediction | ok | 20.593 | E3.1 |  |
| INV-80E6D6-fe7030-C04 | retrieve_knowledge | ok | 1.809 | E4.1, E4.2, E4.3 |  |
| INV-80E6D6-fe7030-C05 | explain_prediction | ok | 56.647 | E5.1 |  |

LLM calls: 7 · tokens in/out: 28262/1662 · wall: 84.947 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 6/6
- Unsupported findings (automated): 1/6
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*