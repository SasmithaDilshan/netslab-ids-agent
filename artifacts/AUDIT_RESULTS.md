# Manual justification audit — results

**What was audited:** 5 representative cases from the B0 baseline run (2 benign, 1 probe, 1 web attack, 1 DoS),
chosen to cover typical and difficult cases, plus the same 5 cases in the E2 run (small model).
Every claim was read against the saved tool results it cites.

**Scored by:** pre-scored by the coding assistant, reviewed and confirmed by the author.

**What we checked for each claim**
1. **Numbers and values** — does what the claim says match the saved evidence?
2. **Explanation** — does it match the SHAP output (which features, which direction)?
3. **Passages** — do the cited knowledge passages actually support the claim?

**For each case:** are alternatives and uncertainty handled well, and is the response proportionate? (1 = poor, 2 = partly, 3 = good)

---

## Summary

| | B0 (5 cases, 23 claims) |
|---|---|
| Claims the validator flagged | 1 (a false alarm: "99.9%" is a correct rounding of 0.9992) |
| Claims the audit found wrong or partly wrong | **7 of 23 (30%)**; 8 (35%) counting one weak passage citation |
| Correct final verdict | 4 of 5 (the DoS case was called DDoS, repeating the detector's error) |
| Alternatives and uncertainty (average, 1–3) | 1.6 |
| Response proportionate (average, 1–3) | 2.4 |

**Main finding:** the validator catches claims that misreport evidence, but most problems the audit found were
claims that cite real evidence while saying something vague or wrong about it. The validator cannot check those,
because they state no specific value.

**Three recurring problems**
1. **Wrong knowledge used** — a Slowloris passage was cited in 3 of 5 cases, for ICMP, short HTTP and normal
   HTTP flows where Slowloris does not fit (and for an FTP flow in another run of CASE-AF27FF). Keyword search returns it for any query mentioning HTTP or
   connections, and the agent used it uncritically.
2. **Vague observations that are partly wrong** — e.g. "single source IP" when 5 sources were recorded.
3. **Weak alternatives** — 2 of 5 cases gave no alternatives at all, or gave irrelevant ones (Slowloris) instead
   of the real one (e.g. DoS for a case called DDoS).

**E2 (small model):** 4 of 5 cases stopped on budget with no justification and were escalated to a human (safe,
but no reasoning to audit). The fifth gave one claim with no evidence and a self-contradictory summary.

---

## Case by case (B0)

### CASE-EDD1A7 — benign, typical · agent: benign, low confidence, human review
| Claim | Verdict | Why |
|---|---|---|
| Typical benign HTTP GET with high transaction depth | OK | values match; "high" is vague but nothing is wrong |
| Detector 99.9% confident benign | OK | 0.9992 rounds to 99.9% (validator false alarm) |
| Explanation supports "web" through HTTP status error and connection state | **Wrong** | SHAP shows HTTP status error *opposes* web |
| Knowledge suggests HTTP flood / Slowloris | **Weak** | passages are real but don't fit a normal 5-minute HTTP session |

Alternatives/uncertainty **2** (over-cautious, speculative alternatives) · Response **2** (human review not needed for a 0.999 benign verdict)

### CASE-2D3C9F — probe (port scan), typical · agent: probe, high confidence
| Claim | Verdict | Why |
|---|---|---|
| Rejected connection (REJ), minimal packets | OK | matches the record |
| Detector predicts probe with high confidence | OK | 1.0 |
| Explanation: dst_port, bytes per packet, conn_state… support probe | OK | all 8 features match SHAP |
| Zeek and Nmap passages describe this behaviour | OK | passages support it |

Alternatives/uncertainty **1** (none given) · Response **3**

### CASE-3F7EF3 — web (HTTP flood), typical · agent: web, high confidence
| Claim | Verdict | Why |
|---|---|---|
| Typical HTTP requests, single source IP, mix of states | **Wrong** | 5 sources recorded, not one; misses the HTTP error flag (the key web-attack sign) |
| Detector predicts web at 0.999998 | OK | matches |
| Explanation for ddos shows opposing contributions | OK | matches SHAP |
| Possible Slowloris attack | **Wrong** | a 0.16-second request is not a long-held connection |

Alternatives/uncertainty **1** (summary calls the traffic "typical" while concluding attack) · Response **2** (generic)

### CASE-1633C2 — benign, difficult (detector false alarm) · agent: insufficient evidence, human review
| Claim | Verdict | Why |
|---|---|---|
| ICMP, low bytes, rare port, OTH state | **Partly wrong** | values right, but the port was not flagged rare; cites an irrelevant Slowloris passage |
| Detector predicts probe with low confidence | OK | 0.38 |
| Explanation: dst_port and duration support probe | OK | matches SHAP |
| Explanation: src_ip_bytes opposes probe | OK | matches SHAP |
| Knowledge supports probe as a Slowloris attack | **Wrong** | contradictory (a scan is not Slowloris) and Slowloris is HTTP, not ICMP |

Alternatives/uncertainty **2** · Response **3** (escalation is right for a weak, conflicting case)

### CASE-17BD59 — DoS (ACK flood), difficult · agent: DDoS, high confidence
| Claim | Verdict | Why |
|---|---|---|
| RSTRH is rare in benign traffic | OK | flagged rare |
| High byte counts **and duration** outside the normal range | **Partly wrong** | bytes yes; duration is normal (25th–50th percentile). The agent also missed that 1.2 GB in 4 packets is impossible (a Zeek counting artefact) |
| Model predicts DDoS with high confidence | OK | 0.92 |
| RSTRH supports DDoS | OK | matches SHAP |
| High bytes and duration support DDoS | **Partly wrong** | bytes support it; duration *opposes* it in SHAP |
| Consistent with an ACK flood | OK | ACK-flood passage fits |

Alternatives/uncertainty **2** (good limitations — single flow, no timestamps — but misses DoS as the obvious alternative) · Response **2**

---

*Count: wrong or partly wrong = EDD1A7 1, 3F7EF3 2, 1633C2 2, 17BD59 2 → 7 of 23; plus 1 weak passage citation (EDD1A7) → 8.*
