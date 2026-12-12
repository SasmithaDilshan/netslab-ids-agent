# Incident Report — CASE-20F2F7

*Investigation `INV-20F2F7-5137a0` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | low |
| Confidence in assessment | low |
| Human review recommended | True |

## Summary
The traffic shows characteristics typical of a DDoS attack, but the model's confidence is moderate. Further review is recommended.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows high 'files_total_bytes' and long 'duration', typical for DDoS attacks. [`E1.1` (inspect_traffic, INV-20F2F7-5137a0-C01), `E1.2` (inspect_traffic, INV-20F2F7-5137a0-C01), `E1.3` (inspect_traffic, INV-20F2F7-5137a0-C01)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

### Detector evidence
- The model predicts 'ddos' with a high score but a narrow margin. [`E2.1` (run_detector, INV-20F2F7-5137a0-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The model supports the 'ddos' class due to high 'files_total_bytes' and 'duration', while opposing it slightly with 'conn_state'. [`E3.1` (explain_prediction, INV-20F2F7-5137a0-C03)]

### Security interpretation
- The traffic is typical of DDoS attacks as described in the NetsLab-5GORAN-IDD dataset. [`E4.3` (retrieve_knowledge, INV-20F2F7-5137a0-C04)] — passage `NETSLAB-DS-1`: [NetsLab-5GORAN-IDD dataset page, NetsLab UCD](https://netslab.ucd.ie/netslab-5g-oran-idd/)

## Alternative explanations
- The traffic could be benign activity, such as a legitimate DNS query with high file bytes.
- The traffic could be a slowloris attack, which is a type of DDoS attack.

## Limitations
- The model's confidence is moderate, with a narrow margin between classes.
- Further context is needed to confirm the nature of the traffic.

## Recommended response
Monitor the traffic and perform a manual review to confirm the nature of the activity.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-20F2F7-5137a0-C01 | inspect_traffic | ok | 46.007 | E1.1, E1.2, E1.3 |  |
| INV-20F2F7-5137a0-C02 | run_detector | ok | 43.866 | E2.1 |  |
| INV-20F2F7-5137a0-C03 | explain_prediction | ok | 38.483 | E3.1 |  |
| INV-20F2F7-5137a0-C04 | retrieve_knowledge | ok | 0.611 | E4.1, E4.2, E4.3 |  |

LLM calls: 5 · tokens in/out: 16839/982 · wall: 55.729 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 6/6
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*