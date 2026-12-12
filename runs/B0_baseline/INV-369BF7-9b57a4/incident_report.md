# Incident Report — CASE-369BF7

*Investigation `INV-369BF7-9b57a4` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | low |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows typical benign behavior, but the model's low confidence and the presence of opposing contributions make the decision uncertain. Further review is recommended.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows typical benign behavior with no fields outside the normal range. [`E1.1` (inspect_traffic, INV-369BF7-9b57a4-C01), `E1.2` (inspect_traffic, INV-369BF7-9b57a4-C01), `E1.3` (inspect_traffic, INV-369BF7-9b57a4-C01)]

### Detector evidence
- The model predicts 'benign' with a low confidence score. [`E2.1` (run_detector, INV-369BF7-9b57a4-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The model supports the benign class with several features, but there are opposing contributions as well. [`E3.1` (explain_prediction, INV-369BF7-9b57a4-C03)]

### Security interpretation
- The knowledge suggests potential attack patterns, particularly the Slowloris DDoS attack. [`E4.1` (retrieve_knowledge, INV-369BF7-9b57a4-C04), `E4.2` (retrieve_knowledge, INV-369BF7-9b57a4-C04), `E4.3` (retrieve_knowledge, INV-369BF7-9b57a4-C04)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/) — passage `T1498.001-3`: [MITRE ATT&CK T1498.001 Network Denial of Service: Direct Network Flood](https://attack.mitre.org/techniques/T1498/001/)

## Alternative explanations
- benign activity
- Slowloris DDoS attack

## Limitations
- low confidence in model prediction
- opposing contributions in model explanation
- potential attack patterns suggested by knowledge

## Recommended response
Monitor the case and recommend human review for further analysis.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-369BF7-9b57a4-C01 | inspect_traffic | ok | 30.544 | E1.1, E1.2, E1.3 |  |
| INV-369BF7-9b57a4-C02 | run_detector | ok | 27.213 | E2.1 |  |
| INV-369BF7-9b57a4-C03 | explain_prediction | ok | 19.302 | E3.1 |  |
| INV-369BF7-9b57a4-C04 | retrieve_knowledge | ok | 0.272 | E4.1, E4.2, E4.3 |  |

LLM calls: 5 · tokens in/out: 16499/788 · wall: 46.37 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 8/8
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*