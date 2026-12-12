# Incident Report — CASE-FAAA35

*Investigation `INV-FAAA35-0a9d95` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **insufficient_evidence** |
| Suspected class | None |
| Severity | low |
| Confidence in assessment | medium |
| Human review recommended | True |

## Summary
The traffic shows typical HTTP GET requests with a short duration and normal packet counts. The connection state is SF, which is normal. The number of distinct source IPs is low, which could be a red flag for DDoS, but the detector's prediction is weak, and the traffic does not clearly fit known attack patterns.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows typical HTTP GET requests with a short duration and normal packet counts. [`E1.1` (inspect_traffic, INV-FAAA35-0a9d95-C01), `E1.2` (inspect_traffic, INV-FAAA35-0a9d95-C01)]
- The connection state is SF, which is normal. [`E1.1` (inspect_traffic, INV-FAAA35-0a9d95-C01)] — passage `ZEEK-CONN-2`: [Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html)

### Detector evidence
- The detector's prediction is weak, with a margin of 0.126568. [`E2.1` (run_detector, INV-FAAA35-0a9d95-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The explanation supports 'bruteforce' but the overall margin is not strong. [`E3.1` (explain_prediction, INV-FAAA35-0a9d95-C03)]

### Security interpretation
- The traffic could be a low-and-slow DoS attack like Slowloris or a service exhaustion flood. [`E4.2` (retrieve_knowledge, INV-FAAA35-0a9d95-C04), `E4.3` (retrieve_knowledge, INV-FAAA35-0a9d95-C04)] — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/) — passage `T1499.002-1`: [MITRE ATT&CK T1499.002 Endpoint Denial of Service: Service Exhaustion Flood](https://attack.mitre.org/techniques/T1499/002/)

## Alternative explanations
- Benign HTTP traffic
- Low-and-slow DoS attack
- Service exhaustion flood

## Limitations
- Weak detector confidence
- Typical traffic pattern
- Low number of distinct source IPs

## Recommended response
Monitor the traffic and consider human review if the number of distinct source IPs increases.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-FAAA35-0a9d95-C01 | inspect_traffic | ok | 35.866 | E1.1, E1.2, E1.3 |  |
| INV-FAAA35-0a9d95-C02 | run_detector | ok | 41.546 | E2.1 |  |
| INV-FAAA35-0a9d95-C03 | explain_prediction | ok | 24.112 | E3.1 |  |
| INV-FAAA35-0a9d95-C04 | retrieve_knowledge | ok | 0.992 | E4.1, E4.2, E4.3 |  |

LLM calls: 5 · tokens in/out: 17015/1044 · wall: 55.695 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 7/7
- Unsupported findings (automated): 0/5
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': True, 'runner_up_explained': False, 'cautious_outcome': True, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*