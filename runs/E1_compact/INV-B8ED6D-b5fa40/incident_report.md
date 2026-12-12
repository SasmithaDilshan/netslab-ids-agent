# Incident Report — CASE-B8ED6D

*Investigation `INV-B8ED6D-b5fa40` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows rare connection states and a high share of connections with the same destination, consistent with a Slowloris DDoS attack. The detector and model support this class.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- High share of connections with the same destination [`E1.3` (inspect_traffic, INV-B8ED6D-b5fa40-C01)]

### Detector evidence
- Rare connection state 'RSTRH' and absence of file transfers [`E3.1` (explain_prediction, INV-B8ED6D-b5fa40-C03)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)
- Supports the 'ddos' class with a high score and large margin [`E2.1` (run_detector, INV-B8ED6D-b5fa40-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Rare connection state 'RSTRH' and absence of file transfers [`E3.1` (explain_prediction, INV-B8ED6D-b5fa40-C03)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

### Security interpretation
- High share of connections with the same destination [`E4.1` (retrieve_knowledge, INV-B8ED6D-b5fa40-C04)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

## Alternative explanations
- Dos attack from a single source
- Benign network activity with rare connection states

## Limitations
- Single-flow view
- High share of connections with the same destination
- Low distinct source IPs

## Recommended response
Implement per-IP connection limits and timeouts to mitigate the attack.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-B8ED6D-b5fa40-C01 | inspect_traffic | ok | 45.098 | E1.1, E1.2, E1.3 |  |
| INV-B8ED6D-b5fa40-C02 | run_detector | ok | 42.748 | E2.1 |  |
| INV-B8ED6D-b5fa40-C03 | explain_prediction | ok | 24.864 | E3.1 |  |
| INV-B8ED6D-b5fa40-C04 | retrieve_knowledge | ok | 0.78 | E4.1, E4.2 |  |

LLM calls: 6 · tokens in/out: 15612/1296 · wall: 60.237 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 5/5
- Unsupported findings (automated): 1/5
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*