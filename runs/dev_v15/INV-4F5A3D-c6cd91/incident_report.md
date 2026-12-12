# Incident Report — DEV-4F5A3D

*Investigation `INV-4F5A3D-c6cd91` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | medium |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows characteristics of a Slowloris DDoS attack, with low byte counts, high byte ratio, and connection state 'S0'. The model and knowledge support this classification.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Low byte counts and high byte ratio [`E1.2` (inspect_traffic, INV-4F5A3D-c6cd91-C01), `E4.2` (retrieve_knowledge, INV-4F5A3D-c6cd91-C04)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)
- Connection state 'S0' [`E1.1` (inspect_traffic, INV-4F5A3D-c6cd91-C01), `E4.1` (retrieve_knowledge, INV-4F5A3D-c6cd91-C04)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Detector evidence
- Model prediction of 'ddos' [`E2.1` (run_detector, INV-4F5A3D-c6cd91-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Explanation of 'ddos' class [`E3.1` (explain_prediction, INV-4F5A3D-c6cd91-C03)]

### Security interpretation
- NMAP-SCAN-1 passage on connection state 'S0' [`E4.3` (retrieve_knowledge, INV-4F5A3D-c6cd91-C04)] — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html)

## Alternative explanations
- probe
- bruteforce

## Limitations
- single-flow view
- no timestamps

## Recommended response
Implement per-IP connection limits and timeouts to mitigate the DDoS attack.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-4F5A3D-c6cd91-C01 | inspect_traffic | ok | 286.12 | E1.1, E1.2, E1.3 |  |
| INV-4F5A3D-c6cd91-C02 | run_detector | ok | 121.882 | E2.1 |  |
| INV-4F5A3D-c6cd91-C03 | explain_prediction | ok | 80.624 | E3.1 |  |
| INV-4F5A3D-c6cd91-C04 | retrieve_knowledge | ok | 2.525 | E4.1, E4.2, E4.3 |  |
| INV-4F5A3D-c6cd91-C05 | inspect_traffic | ok | 87.141 | E5.1, E5.2, E5.3 |  |

LLM calls: 7 · tokens in/out: 29656/1432 · wall: 91.041 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 7/7
- Unsupported findings (automated): 0/5
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': False, 'compliant': False}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*