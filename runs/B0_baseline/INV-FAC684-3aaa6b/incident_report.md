# Incident Report — CASE-FAC684

*Investigation `INV-FAC684-3aaa6b` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | dos |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows characteristics of a DoS attack, with a connection attempt and short duration. The model is highly confident, and the explanation supports this.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows a connection attempt with no reply. [`E1.1` (inspect_traffic, INV-FAC684-3aaa6b-C01), `E1.2` (inspect_traffic, INV-FAC684-3aaa6b-C01)] — passage `ZEEK-CONN-1`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Detector evidence
- The model is highly confident of a DoS attack. [`E2.1` (run_detector, INV-FAC684-3aaa6b-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The duration and packet counts support the DoS attack class. [`E3.1` (explain_prediction, INV-FAC684-3aaa6b-C03)]

### Security interpretation
- The traffic could also be a TCP SYN scan, but the context of a DoS attack is more consistent with the observed traffic. [`E4.3` (retrieve_knowledge, INV-FAC684-3aaa6b-C04)] — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html)

## Alternative explanations
- TCP SYN scan
- OS fingerprinting

## Limitations
- Single-flow view
- No timestamps

## Recommended response
Implement rate limiting and monitor for further attacks.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-FAC684-3aaa6b-C01 | inspect_traffic | ok | 68.249 | E1.1, E1.2, E1.3 |  |
| INV-FAC684-3aaa6b-C02 | run_detector | ok | 37.866 | E2.1 |  |
| INV-FAC684-3aaa6b-C03 | explain_prediction | ok | 18.024 | E3.1 |  |
| INV-FAC684-3aaa6b-C04 | retrieve_knowledge | ok | 1.71 | E4.1, E4.2, E4.3 |  |

LLM calls: 6 · tokens in/out: 21539/1095 · wall: 58.301 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 5/5
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*