# Incident Report — CASE-69C755

*Investigation `INV-69C755-52c724` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | medium |
| Confidence in assessment | medium |
| Human review recommended | False |

## Summary
The traffic shows rare connection states and low byte counts per packet, which align with a Slowloris DDoS attack. The model is confident in the 'ddos' class, but the peer context suggests mixed behavior.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Rare connection state RSTRH and history Ar [`E1.1` (inspect_traffic, INV-69C755-52c724-C01), `E1.2` (inspect_traffic, INV-69C755-52c724-C01)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)
- Low byte count per packet [`E1.1` (inspect_traffic, INV-69C755-52c724-C01)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)  ⚠️ validator: ['value_mismatch:src_bytes_per_pkt=26.666666']

### Detector evidence
- Model predicts 'ddos' with high confidence [`E2.1` (run_detector, INV-69C755-52c724-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Connection state 'RSTRH' supports 'ddos' [`E3.1` (explain_prediction, INV-69C755-52c724-C03)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

### Security interpretation
- Peer context shows mixed connection states [`E1.3` (inspect_traffic, INV-69C755-52c724-C01)] — passage `ZEEK-CONN-4`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)  ⚠️ validator: ['type_mismatch:knowledge']

## Alternative explanations
- Benign activity with mixed connection states
- Other DDoS variants with similar traffic patterns

## Limitations
- Peer context shows mixed connection states, which could indicate benign activity
- Single-flow view may miss context
- No timestamps in dataset

## Recommended response
Implement per-IP connection limits and timeouts to mitigate potential DDoS attacks.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-69C755-52c724-C01 | inspect_traffic | ok | 70.426 | E1.1, E1.2, E1.3 |  |
| INV-69C755-52c724-C02 | run_detector | ok | 42.01 | E2.1 |  |
| INV-69C755-52c724-C03 | explain_prediction | ok | 21.485 | E3.1 |  |
| INV-69C755-52c724-C04 | retrieve_knowledge | ok | 0.631 | E4.1, E4.2 |  |

LLM calls: 6 · tokens in/out: 15882/1545 · wall: 69.332 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 6/6
- Unsupported findings (automated): 2/5
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*