# Manual audit worksheet — run `E2_efficient`

Score each finding: A1 numbers correct (Y/N) · A2 consistent with explanation output (Y/N/NA) · A3 cited passage supports the claim (Y/Partial/N/NA). Per case: A4 alternatives & uncertainty adequate (1-3) · A5 response proportionate (1-3).

## CASE-EDD1A7 — truth: benign (benign), selection: typical
Agent: **insufficient_evidence / None**, confidence low, human_review True. Detector: benign (0.9992).

Summary: Investigation ended without an agent assessment (budget_exhausted).

Alternatives: 
Limitations: investigation stopped: budget_exhausted
Response: Escalate to a human analyst.

A4: __  A5: __  overall verdict: ____

---

## CASE-2D3C9F — truth: probe (portscan_tcp), selection: typical
Agent: **insufficient_evidence / None**, confidence low, human_review True. Detector: probe (1.0).

Summary: Investigation ended without an agent assessment (budget_exhausted).

Alternatives: 
Limitations: investigation stopped: budget_exhausted
Response: Escalate to a human analyst.

A4: __  A5: __  overall verdict: ____

---

## CASE-3F7EF3 — truth: web (http_flood), selection: typical
Agent: **attack / web**, confidence high, human_review False. Detector: web (1.0).

Summary: The case is an attack on a web service with a high margin and typical benign traffic.

**F1 [observation]** HTTP GET requests with small payloads are common and benign.  
feature=None value=None direction=None passages=[]  
automated check: ['no_evidence_cited']
  A1: __  A2: __  A3: __  notes: ____

Alternatives: 
Limitations: The run_detector's prediction is highly confident and the traffic shows the class's behaviour or values that are rare or outside the benign range.; The run_detector's prediction is based on a high margin and a typical benign traffic pattern.
Response: The case should be investigated further to confirm the attack and gather more evidence.

A4: __  A5: __  overall verdict: ____

---

## CASE-1633C2 — truth: benign (benign), selection: difficult:benign_false_positive
Agent: **insufficient_evidence / None**, confidence low, human_review True. Detector: probe (0.3836).

Summary: Investigation ended without an agent assessment (budget_exhausted).

Alternatives: 
Limitations: investigation stopped: budget_exhausted
Response: Escalate to a human analyst.

A4: __  A5: __  overall verdict: ____

---

## CASE-17BD59 — truth: dos (tcp_ack), selection: difficult:misclassified_topup
Agent: **insufficient_evidence / None**, confidence low, human_review True. Detector: ddos (0.9195).

Summary: Investigation ended without an agent assessment (budget_exhausted).

Alternatives: 
Limitations: investigation stopped: budget_exhausted
Response: Escalate to a human analyst.

A4: __  A5: __  overall verdict: ____

---
