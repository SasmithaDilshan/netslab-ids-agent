# Incident Report — CASE-933CC8

*Investigation `INV-933CC8-4d7c26` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | bruteforce |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows connection rejection and unusual connection states, consistent with a brute-force attack. The model and knowledge retrieval confirm this.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Connection attempt rejected (REJ) and rare history 'Sr' [`E1.1` (inspect_traffic, INV-933CC8-4d7c26-C01), `E1.2` (inspect_traffic, INV-933CC8-4d7c26-C01)]

### Detector evidence
- High model score and significant contributions support 'bruteforce' class [`E2.1` (run_detector, INV-933CC8-4d7c26-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Destination port 6943, source IP bytes 60, source bytes per packet 30, and high packets per second support brute-force attack [`E3.1` (explain_prediction, INV-933CC8-4d7c26-C03)]

### Security interpretation
- Connection states S0 and SF from Zeek documentation [`E4.1` (retrieve_knowledge, INV-933CC8-4d7c26-C04), `E4.2` (retrieve_knowledge, INV-933CC8-4d7c26-C04)] — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

## Alternative explanations

## Limitations

## Recommended response
Implement rate limiting and monitor for further brute-force attempts.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-933CC8-4d7c26-C01 | inspect_traffic | ok | 76.783 | E1.1, E1.2, E1.3 |  |
| INV-933CC8-4d7c26-C02 | run_detector | ok | 64.074 | E2.1 |  |
| INV-933CC8-4d7c26-C03 | explain_prediction | ok | 40.786 | E3.1 |  |
| INV-933CC8-4d7c26-C04 | retrieve_knowledge | ok | 0.392 | E4.1, E4.2 |  |

LLM calls: 5 · tokens in/out: 11715/859 · wall: 41.818 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 6/6
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*