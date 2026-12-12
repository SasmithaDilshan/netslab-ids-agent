# Incident Report — CASE-D392D8

*Investigation `INV-D392D8-b3ae04` · run `standard` · status **complete** · agent `qwen2.5:1.5b-instruct` (1.5B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **attack** |
| Suspected class | ddos |
| Severity | high |
| Confidence in assessment | high |
| Human review recommended | False |

## Summary
The case is a ddos attack with a high confidence score and rare connection state and history, indicating a potential probe or scan.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- Connection reset with rare connection state and history [`E1.1` (inspect_traffic, INV-D392D8-b3ae04-C01), `E1.2` (inspect_traffic, INV-D392D8-b3ae04-C01), `E1.3` (inspect_traffic, INV-D392D8-b3ae04-C01)]

### Detector evidence
- Run detector predicts ddos attack with high confidence [`E2.1` (run_detector, INV-D392D8-b3ae04-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- Explain prediction supports ddos class with contributions [`E3.1` (explain_prediction, INV-D392D8-b3ae04-C03)]

### Security interpretation
- Probe or scan indicated by MITRE ATT&CK T1595.001 and T1046.001 [`E4.1` (retrieve_knowledge, INV-D392D8-b3ae04-C04), `E4.2` (retrieve_knowledge, INV-D392D8-b3ae04-C04)]

## Alternative explanations
- The case could be a benign network service discovery or a simple ICMP ping.
- The case could be a denial of service attack with a low confidence score.

## Limitations
- The case is a single flow, making it difficult to determine the number of sources.
- The case does not have timestamps, making it impossible to determine the time window.

## Recommended response
Investigate further to confirm the probe or scan behavior.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-D392D8-b3ae04-C01 | inspect_traffic | ok | 56.462 | E1.1, E1.2, E1.3 |  |
| INV-D392D8-b3ae04-C02 | run_detector | ok | 43.729 | E2.1 |  |
| INV-D392D8-b3ae04-C03 | explain_prediction | ok | 18.303 | E3.1 |  |
| INV-D392D8-b3ae04-C04 | retrieve_knowledge | ok | 0.849 | E4.1, E4.2 |  |
| INV-D392D8-b3ae04-C05 | retrieve_knowledge | ok | 0.12 | E5.1, E5.2 |  |
| INV-D392D8-b3ae04-C06 | retrieve_knowledge | ok | 0.0 | E6.1, E6.2 | INV-D392D8-b3ae04-C05 |
| INV-D392D8-b3ae04-C07 | retrieve_knowledge | ok | 0.0 | E7.1, E7.2 | INV-D392D8-b3ae04-C05 |
| INV-D392D8-b3ae04-C08 | retrieve_knowledge | ok | 0.0 | E8.1, E8.2 | INV-D392D8-b3ae04-C05 |
| INV-D392D8-b3ae04-C09 | retrieve_knowledge | ok | 0.0 | E9.1, E9.2 | INV-D392D8-b3ae04-C05 |
| INV-D392D8-b3ae04-C10 | retrieve_knowledge | ok | 0.0 | E10.1, E10.2 | INV-D392D8-b3ae04-C05 |

LLM calls: 11 · tokens in/out: 42880/2112 · wall: 29.233 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 7/7
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*