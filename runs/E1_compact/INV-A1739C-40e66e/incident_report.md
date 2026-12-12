# Incident Report — CASE-A1739C

*Investigation `INV-A1739C-40e66e` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | probe |
| Severity | low |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows a single UDP connection attempt to port 10729 with an unusually low byte count, consistent with a Slowloris DDoS attack, which is a type of probe attack.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Single UDP connection attempt to port 10729 with low byte count [`E1.1` (inspect_traffic, INV-A1739C-40e66e-C01), `E1.2` (inspect_traffic, INV-A1739C-40e66e-C01)]

### Detector evidence
- High confidence from the model [`E2.1` (run_detector, INV-A1739C-40e66e-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Contribution from destination port, byte ratio, and duration supports probe class [`E3.1` (explain_prediction, INV-A1739C-40e66e-C03)]

### Security interpretation
- Behavior consistent with Slowloris DDoS attack [`E4.1` (retrieve_knowledge, INV-A1739C-40e66e-C04), `E4.2` (retrieve_knowledge, INV-A1739C-40e66e-C04)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

## Alternative explanations

## Limitations

## Recommended response
Monitor the network for further signs of Slowloris DDoS attack and implement per-IP connection limits and timeouts.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-A1739C-40e66e-C01 | inspect_traffic | ok | 76.735 | E1.1, E1.2, E1.3 |  |
| INV-A1739C-40e66e-C02 | run_detector | ok | 54.967 | E2.1 |  |
| INV-A1739C-40e66e-C03 | explain_prediction | ok | 20.171 | E3.1 |  |
| INV-A1739C-40e66e-C04 | retrieve_knowledge | ok | 0.364 | E4.1, E4.2 |  |

LLM calls: 5 · tokens in/out: 11643/895 · wall: 42.977 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 6/6
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*