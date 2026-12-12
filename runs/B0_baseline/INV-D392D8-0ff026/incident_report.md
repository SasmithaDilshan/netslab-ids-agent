# Incident Report — CASE-D392D8

*Investigation `INV-D392D8-0ff026` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | high |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic exhibits rare connection states and low byte counts, consistent with a Slowloris DDoS attack.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Connection state RSTRH is rare in benign traffic. [`E1.1` (inspect_traffic, INV-D392D8-0ff026-C01), `E1.2` (inspect_traffic, INV-D392D8-0ff026-C01)]
- Low byte counts and short duration support DDoS behavior. [`E1.2` (inspect_traffic, INV-D392D8-0ff026-C01)]

### Detector evidence
- The model predicts 'ddos' with high confidence. [`E2.1` (run_detector, INV-D392D8-0ff026-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Connection state RSTRH and low byte counts support Slowloris behavior. [`E3.1` (explain_prediction, INV-D392D8-0ff026-C03)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Security interpretation
- Slowloris DDoS attack is consistent with the traffic pattern. [`E4.2` (retrieve_knowledge, INV-D392D8-0ff026-C04)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

## Alternative explanations
- TCP SYN scan
- HTTP flood

## Limitations
- Single-flow view
- No timestamps

## Recommended response
Implement per-IP connection limits and timeouts to mitigate DDoS attacks.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-D392D8-0ff026-C01 | inspect_traffic | ok | 33.588 | E1.1, E1.2, E1.3 |  |
| INV-D392D8-0ff026-C02 | run_detector | ok | 54.585 | E2.1 |  |
| INV-D392D8-0ff026-C03 | explain_prediction | ok | 26.604 | E3.1 |  |
| INV-D392D8-0ff026-C04 | retrieve_knowledge | ok | 0.465 | E4.1, E4.2, E4.3 |  |

LLM calls: 5 · tokens in/out: 16808/862 · wall: 50.326 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 6/6
- Unsupported findings (automated): 0/5
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*