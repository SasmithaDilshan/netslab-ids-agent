# Incident Report — CASE-FE6947

*Investigation `INV-FE6947-9f61a8` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **benign** |
| Suspected class | None |
| Severity | none |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows typical benign HTTP behavior with normal connection states and high byte counts per packet, supported by the model and knowledge.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- High HTTP transaction depth and byte counts per packet [`E1.1` (inspect_traffic, INV-FE6947-9f61a8-C01), `E1.3` (inspect_traffic, INV-FE6947-9f61a8-C01)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Detector evidence
- Model predicts 'benign' with high confidence [`E2.1` (run_detector, INV-FE6947-9f61a8-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Explanation supports benign classification [`E3.1` (explain_prediction, INV-FE6947-9f61a8-C03)]

### Security interpretation
- Knowledge confirms benign HTTP behavior [`E4.1` (retrieve_knowledge, INV-FE6947-9f61a8-C04), `E4.2` (retrieve_knowledge, INV-FE6947-9f61a8-C04)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `T1499.002-1`: [MITRE ATT&CK T1499.002 Endpoint Denial of Service: Service Exhaustion Flood](https://attack.mitre.org/techniques/T1499/002/)

## Alternative explanations

## Limitations

## Recommended response
No action required

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-FE6947-9f61a8-C01 | inspect_traffic | ok | 68.649 | E1.1, E1.2, E1.3 |  |
| INV-FE6947-9f61a8-C02 | run_detector | ok | 32.94 | E2.1 |  |
| INV-FE6947-9f61a8-C03 | explain_prediction | ok | 56.193 | E3.1 |  |
| INV-FE6947-9f61a8-C04 | retrieve_knowledge | ok | 0.381 | E4.1, E4.2 |  |

LLM calls: 5 · tokens in/out: 11582/714 · wall: 36.095 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 6/6
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*