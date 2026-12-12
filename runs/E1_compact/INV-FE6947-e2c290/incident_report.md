# Incident Report — CASE-FE6947

*Investigation `INV-FE6947-e2c290` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **benign** |
| Suspected class | benign |
| Severity | low |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows typical benign HTTP behavior with a high number of transactions, supported by the model and explanation.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows typical benign HTTP behavior with a high number of transactions. [`E1.1` (inspect_traffic, INV-FE6947-e2c290-C01), `E1.2` (inspect_traffic, INV-FE6947-e2c290-C01), `E1.3` (inspect_traffic, INV-FE6947-e2c290-C01)]

### Detector evidence
- The model predicts 'benign' with very high confidence. [`E2.1` (run_detector, INV-FE6947-e2c290-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The explanation supports the benign class based on HTTP transaction depth, connection state, and byte ratio. [`E3.1` (explain_prediction, INV-FE6947-e2c290-C03)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Security interpretation
- The traffic is consistent with benign HTTP activity as described in the Zeek documentation. [`E4.1` (retrieve_knowledge, INV-FE6947-e2c290-C04)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

## Alternative explanations
- High HTTP transaction depth could be due to legitimate web scraping or data collection.

## Limitations
- Single-flow view, no timestamps

## Recommended response
Monitor the traffic for any unusual patterns or spikes in activity.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-FE6947-e2c290-C01 | inspect_traffic | ok | 39.167 | E1.1, E1.2, E1.3 |  |
| INV-FE6947-e2c290-C02 | run_detector | ok | 43.125 | E2.1 |  |
| INV-FE6947-e2c290-C03 | explain_prediction | ok | 24.555 | E3.1 |  |
| INV-FE6947-e2c290-C04 | retrieve_knowledge | ok | 0.977 | E4.1, E4.2 |  |

LLM calls: 6 · tokens in/out: 15314/1056 · wall: 49.019 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 6/6
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*