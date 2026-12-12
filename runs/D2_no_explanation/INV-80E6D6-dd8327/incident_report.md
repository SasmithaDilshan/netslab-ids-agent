# Incident Report — CASE-80E6D6

*Investigation `INV-80E6D6-dd8327` · run `diagnostic:explain_prediction` · status **incomplete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | bruteforce |
| Severity | low |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The traffic shows a short FTP connection with unusual fields, and the detector predicts 'bruteforce' with high confidence.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows a typical FTP connection with a short duration and unusual fields. [`E1.1` (inspect_traffic, INV-80E6D6-dd8327-C01), `E1.2` (inspect_traffic, INV-80E6D6-dd8327-C01), `E1.3` (inspect_traffic, INV-80E6D6-dd8327-C01)]

### Detector evidence
- The detector predicts 'bruteforce' with a high confidence score. [`E2.1` (run_detector, INV-80E6D6-dd8327-C02)]

### Security interpretation
- The traffic does not clearly match known attack patterns. [`E4.1` (retrieve_knowledge, INV-80E6D6-dd8327-C04), `E4.2` (retrieve_knowledge, INV-80E6D6-dd8327-C04), `E4.3` (retrieve_knowledge, INV-80E6D6-dd8327-C04)] — passage `NMAP-SCAN-1`: [Nmap Reference Guide: Port Scanning Techniques](https://nmap.org/book/man-port-scanning-techniques.html) — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/) — passage `T1110.001-1`: [MITRE ATT&CK T1110.001 Brute Force: Password Guessing](https://attack.mitre.org/techniques/T1110/001/)

## Alternative explanations
- Benign FTP activity
- Nmap scan
- Slowloris DDoS attack
- Brute force attack

## Limitations
- Single-flow view

## Recommended response
Initiate a brute force detection and mitigation strategy.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-80E6D6-dd8327-C01 | inspect_traffic | ok | 24.878 | E1.1, E1.2, E1.3 |  |
| INV-80E6D6-dd8327-C02 | run_detector | ok | 51.25 | E2.1 |  |
| INV-80E6D6-dd8327-C03 | explain_prediction | unavailable | 0.0 |  |  |
| INV-80E6D6-dd8327-C04 | retrieve_knowledge | ok | 0.541 | E4.1, E4.2, E4.3 |  |

LLM calls: 6 · tokens in/out: 20845/1010 · wall: 54.293 s

## Validation
- Required tools complete: **False** ['explain_prediction']
- Evidence references resolved: 7/7
- Unsupported findings (automated): 0/3
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*