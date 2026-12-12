# Incident Report — CASE-EDD1A7

*Investigation `INV-EDD1A7-ac56fc` · run `standard` · status **complete** · agent `qwen2.5:7b-instruct` (7.6B, Q4_K_M) · prompt v1.5*

| Field | Value |
|---|---|
| Decision | **benign** |
| Suspected class | None |
| Severity | low |
| Confidence in assessment | high |
| Human review recommended | True |

## Summary
The traffic shows typical HTTP GET requests with a normal connection state (SF) and a moderate number of packets. The detector is very confident that this is benign activity, and the model strongly supports this classification. The unusual byte counts could indicate a web attack, but the overall evidence supports benign activity.

## Key findings and evidence
### Observed behaviour (vs. benign reference)
- The traffic shows typical HTTP GET requests with a normal connection state (SF) and a moderate number of packets. [`E1.1` (inspect_traffic, INV-EDD1A7-ac56fc-C01), `E1.2` (inspect_traffic, INV-EDD1A7-ac56fc-C01), `E1.3` (inspect_traffic, INV-EDD1A7-ac56fc-C01)]

### Detector evidence
- The detector is very confident that this is benign activity. [`E2.1` (run_detector, INV-EDD1A7-ac56fc-C02)]

### Model explanation (TreeSHAP, raw log-odds)
- The model strongly supports the 'benign' class with features like HTTP transaction depth, connection state, and source bytes per packet. [`E5.1` (explain_prediction, INV-EDD1A7-ac56fc-C05)]

### Security interpretation
- The traffic could be a Slowloris DDoS attack, given the long-lived HTTP connections and low byte counts. [`E4.1` (retrieve_knowledge, INV-EDD1A7-ac56fc-C04), `E4.2` (retrieve_knowledge, INV-EDD1A7-ac56fc-C04)] — passage `T1499.002-1`: [MITRE ATT&CK T1499.002 Endpoint Denial of Service: Service Exhaustion Flood](https://attack.mitre.org/techniques/T1499/002/) — passage `CF-SLOWLORIS-1`: [Cloudflare Learning Center: Slowloris DDoS attack](https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/)

## Alternative explanations
- Benign HTTP traffic
- Slowloris DDoS attack

## Limitations
- The unusual byte counts could indicate a web attack, but the overall evidence supports benign activity.

## Recommended response
Monitor the traffic and consider human review if the behavior persists or changes.

## Execution record
| Call ID | Tool | Status | ms | Evidence IDs | Cached |
|---|---|---|---|---|---|
| INV-EDD1A7-ac56fc-C01 | inspect_traffic | ok | 25.246 | E1.1, E1.2, E1.3 |  |
| INV-EDD1A7-ac56fc-C02 | run_detector | ok | 54.186 | E2.1 |  |
| INV-EDD1A7-ac56fc-C03 | explain_prediction | ok | 48.163 | E3.1 |  |
| INV-EDD1A7-ac56fc-C04 | retrieve_knowledge | ok | 5.535 | E4.1, E4.2, E4.3 |  |
| INV-EDD1A7-ac56fc-C05 | explain_prediction | ok | 51.081 | E5.1 |  |

LLM calls: 7 · tokens in/out: 28465/1619 · wall: 83.25 s

## Validation
- Required tools complete: **True** 
- Evidence references resolved: 7/7
- Unsupported findings (automated): 0/4
- Trace integrity (SHA-256): True
- Weak-evidence policy: {'weak_detector_evidence': False, 'compliant': True}

*Structural validation demonstrates traceability; factual support is reviewed manually (docs/AUDIT.md).*