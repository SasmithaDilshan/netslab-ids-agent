# Manual audit worksheet — run `B0_baseline`

Score each finding: A1 numbers correct (Y/N) · A2 consistent with explanation output (Y/N/NA) · A3 cited passage supports the claim (Y/Partial/N/NA). Per case: A4 alternatives & uncertainty adequate (1-3) · A5 response proportionate (1-3).

## CASE-EDD1A7 — truth: benign (benign), selection: typical
Agent: **benign / None**, confidence low, human_review True. Detector: benign (0.9992).

Summary: The traffic shows unusual HTTP GET requests, but the detector is very confident it is benign. The model supports this with typical benign features. However, the knowledge suggests potential DoS attack techniques that could explain the traffic.

**F1 [observation]** The traffic shows typical benign HTTP GET requests with a high transaction depth.  
feature=None value=None direction=None passages=[]  
automated check: OK
    - `E1.1`: {"kind": "observation", "record_id": "Rd60634f8f0", "values": {"proto": "tcp", "service": "http", "conn_state": "SF", "history": "ShADadFf", "duration": 295.847826, "src_bytes": 2709.0, "dst_bytes": 2682.0, "src_pkts": 49, "dst_pkts": 39, "src_ip_bytes": 5265, "dst_ip_bytes": 4718, "dst_port": 80, "http_trans_depth": 6, "is_GET_mthd": 1, "http_status_error": 0, "files_total_bytes": 90.0}, "conn_state_meaning": "normal establishment and termination (complete connection)", "history_decoded": "originator SYN; responder SYN-ACK; originator ACK; originator data; responder ACK; responder data; origi
    - `E1.2`: {"kind": "benign_comparison", "record_id": "Rd60634f8f0", "reference": "train-split benign flows (n=119924)", "comparisons": [{"field": "proto", "value": "tcp", "benign_frequency": 0.80534, "rare_in_benign": false}, {"field": "service", "value": "http", "benign_frequency": 0.64491, "rare_in_benign": false}, {"field": "conn_state", "value": "SF", "benign_frequency": 0.89172, "rare_in_benign": false}, {"field": "history", "value": "ShADadFf", "benign_frequency": 0.02845, "rare_in_benign": false}, {"field": "duration", "value": 295.847826, "benign_median": 16.5173, "benign_p05_p95": [0.0003, 123.
    - `E1.3`: {"kind": "peer_context", "record_id": "Rd60634f8f0", "window": "held-out flows with same dst_ip, dst_port, proto (no timestamps in dataset)", "n_peer_flows": 807, "distinct_src_ips": 2, "same_src_ip_share": 0.5204, "top_conn_states": {"SF": 0.653, "S1": 0.3086, "RSTO": 0.0384}, "median_src_pkts": 50.0, "example_peer_record_ids": ["R9661ab381c", "R969a368e67", "Rdde5634403", "R261d9e7fc8", "R1d44e7c640"], "evidence_id": "E1.3"}
  A1: __  A2: __  A3: __  notes: ____

**F2 [model]** The detector is very confident (99.9%) that this is benign activity.  
feature=None value=None direction=None passages=[]  
automated check: ['unverified_number:99.9']
    - `E2.1`: {"kind": "prediction", "record_id": "Rd60634f8f0", "predicted_class": "benign", "class_scores": {"benign": 0.999188, "dos": 4e-05, "ddos": 0.000125, "probe": 0.000221, "web": 0.000353, "bruteforce": 7.2e-05}, "margin_top2": 0.998835, "runner_up": "web", "score_type": "softmax probability (uncalibrated)", "model_id": "lgbm-oran-idd-v1@a823fdc85a428596", "evidence_id": "E2.1"}
  A1: __  A2: __  A3: __  notes: ____

**F3 [explanation]** The model supports the 'web' class with features like HTTP status error and connection state.  
feature=None value=None direction=None passages=[]  
automated check: OK
    - `E3.1`: {"kind": "explanation", "record_id": "Rd60634f8f0", "explained_class": "web", "method": "TreeSHAP (exact, LightGBM pred_contrib)", "output_scale": "raw multiclass margin (log-odds before softmax)", "base_value": -6.30212, "class_margin": -5.16968, "additivity_check": "base_value + sum(all contributions) == class_margin", "top_contributions": [{"feature": "http_status_error", "value": 0.0, "contribution": -1.11088, "direction": "opposes"}, {"feature": "conn_state", "value": "SF", "contribution": 0.89109, "direction": "supports"}, {"feature": "hist_resp_rst", "value": 0, "contribution": 0.80626,
  A1: __  A2: __  A3: __  notes: ____

**F4 [knowledge]** The knowledge suggests potential DoS attack techniques like HTTP floods and Slowloris attacks that could explain the traffic.  
feature=None value=None direction=None passages=['T1499.002-1', 'CF-SLOWLORIS-1', 'T1190-1']  
automated check: OK
    - `E4.1`: {"kind": "passage", "passage_id": "T1499.002-1", "source_title": "MITRE ATT&CK T1499.002 Endpoint Denial of Service: Service Exhaustion Flood", "url": "https://attack.mitre.org/techniques/T1499/002/", "bm25_score": 9.537, "text": "A service exhaustion flood targets a specific network service; an HTTP flood sends large numbers of HTTP requests to overwhelm a web server or application by sheer volume. Detection guidance highlights high-frequency repetitive requests from one or few sources, and excessive inbound HTTP connections causing worker exhaustion.", "evidence_id": "E4.1"}
    - `E4.2`: {"kind": "passage", "passage_id": "CF-SLOWLORIS-1", "source_title": "Cloudflare Learning Center: Slowloris DDoS attack", "url": "https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/", "bm25_score": 7.763, "text": "Slowloris is a low-and-slow application-layer DoS: the attacker opens many HTTP connections, sends incomplete headers and periodically adds fragments so connections stay open, occupying server threads with little bandwidth. Indicators are long-lived HTTP connections with very few bytes. Mitigations include per-IP connection limits and timeouts.", "evidence_id": "E4.2
    - `E4.3`: {"kind": "passage", "passage_id": "T1190-1", "source_title": "MITRE ATT&CK T1190 Exploit Public-Facing Application", "url": "https://attack.mitre.org/techniques/T1190/", "bm25_score": 6.251, "text": "Exploitation of public-facing applications, including web applications and databases, is an initial-access technique; SQL injection is a common method. Detection correlates suspicious requests with spikes of HTTP 4xx/5xx errors or WAF blocks, followed by abnormal process or egress activity.", "evidence_id": "E4.3"}
  A1: __  A2: __  A3: __  notes: ____

Alternatives: HTTP flood attack; Slowloris attack; Benign HTTP traffic with unusual patterns
Limitations: The detector is very confident, but the traffic shows unusual patterns.; The knowledge suggests potential DoS attack techniques that could explain the traffic.
Response: Monitor the traffic and consider human review to confirm the benign nature of the activity.

A4: __  A5: __  overall verdict: ____

---

## CASE-2D3C9F — truth: probe (portscan_tcp), selection: typical
Agent: **attack / probe**, confidence high, human_review False. Detector: probe (1.0).

Summary: The traffic shows characteristics of a TCP SYN (half-open) scan, with a connection attempt rejected and minimal packet exchange, which aligns with the behavior of a probe scan.

**F1 [observation]** Connection attempt rejected (REJ) with minimal packet exchange.  
feature=None value=None direction=None passages=[]  
automated check: OK
    - `E1.1`: {"kind": "observation", "record_id": "R06821f6fee", "values": {"proto": "tcp", "service": "-", "conn_state": "REJ", "history": "Sr", "duration": 5.3e-05, "src_bytes": 0.0, "dst_bytes": 0.0, "src_pkts": 2, "dst_pkts": 2, "src_ip_bytes": 88, "dst_ip_bytes": 80, "dst_port": 30789, "http_trans_depth": 0, "is_GET_mthd": 0, "http_status_error": 0, "files_total_bytes": 0.0}, "conn_state_meaning": "connection attempt rejected", "history_decoded": "originator SYN; responder RST", "semantics_source": "Zeek Conn::Info documentation", "evidence_id": "E1.1"}
    - `E1.2`: {"kind": "benign_comparison", "record_id": "R06821f6fee", "reference": "train-split benign flows (n=119924)", "comparisons": [{"field": "proto", "value": "tcp", "benign_frequency": 0.80534, "rare_in_benign": false}, {"field": "service", "value": "-", "benign_frequency": 0.11451, "rare_in_benign": false}, {"field": "conn_state", "value": "REJ", "benign_frequency": 0.0001, "rare_in_benign": true}, {"field": "history", "value": "Sr", "benign_frequency": 0.0, "rare_in_benign": true}, {"field": "duration", "value": 5.3e-05, "benign_median": 16.5173, "benign_p05_p95": [0.0003, 123.883], "position": 
  A1: __  A2: __  A3: __  notes: ____

**F2 [model]** Detector predicted 'probe' with high confidence.  
feature=None value=None direction=None passages=[]  
automated check: OK
    - `E2.1`: {"kind": "prediction", "record_id": "R06821f6fee", "predicted_class": "probe", "class_scores": {"benign": 0.0, "dos": 5e-06, "ddos": 1e-06, "probe": 0.999993, "web": 0.0, "bruteforce": 0.0}, "margin_top2": 0.999988, "runner_up": "dos", "score_type": "softmax probability (uncalibrated)", "model_id": "lgbm-oran-idd-v1@a823fdc85a428596", "evidence_id": "E2.1"}
  A1: __  A2: __  A3: __  notes: ____

**F3 [explanation]** Model supports 'probe' class with features like dst_port, src_bytes_per_pkt, conn_state, byte_ratio_dst_src, src_ip_bytes, dst_port_wellknown, pkt_ratio_dst_src, and src_pkts.  
feature=None value=None direction=None passages=[]  
automated check: OK
    - `E3.1`: {"kind": "explanation", "record_id": "R06821f6fee", "explained_class": "probe", "method": "TreeSHAP (exact, LightGBM pred_contrib)", "output_scale": "raw multiclass margin (log-odds before softmax)", "base_value": -5.17871, "class_margin": 7.75057, "additivity_check": "base_value + sum(all contributions) == class_margin", "top_contributions": [{"feature": "dst_port", "value": 30789.0, "contribution": 4.75792, "direction": "supports"}, {"feature": "src_bytes_per_pkt", "value": 29.333334, "contribution": 1.7675, "direction": "supports"}, {"feature": "conn_state", "value": "REJ", "contribution": 
  A1: __  A2: __  A3: __  notes: ____

**F4 [knowledge]** Documentation and Nmap references describe similar behavior for probe scans.  
feature=None value=None direction=None passages=['ZEEK-CONN-1', 'NMAP-SCAN-1', 'ZEEK-CONN-4']  
automated check: OK
    - `E4.1`: {"kind": "passage", "passage_id": "ZEEK-CONN-1", "source_title": "Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)", "url": "https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html", "bm25_score": 7.455, "text": "conn_state S0 means Zeek saw a connection attempt (an originator SYN) but no reply at all from the responder. REJ means the attempt was rejected (the responder answered with a reset). OTH means no SYN was observed, only midstream packets.", "evidence_id": "E4.1"}
    - `E4.2`: {"kind": "passage", "passage_id": "NMAP-SCAN-1", "source_title": "Nmap Reference Guide: Port Scanning Techniques", "url": "https://nmap.org/book/man-port-scanning-techniques.html", "bm25_score": 6.303, "text": "In a TCP SYN (half-open) scan, a SYN-ACK reply marks a port open, a RST marks it closed and silence marks it filtered; the scanner does not complete the handshake. UDP scans infer closed ports from ICMP port-unreachable replies. Scans therefore leave many short flows with one or two packets and REJ/S0-like states across many destination ports.", "evidence_id": "E4.2"}
    - `E4.3`: {"kind": "passage", "passage_id": "ZEEK-CONN-4", "source_title": "Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)", "url": "https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html", "bm25_score": 3.997, "text": "The Zeek history field encodes packet events in order: s=SYN without ACK, h=SYN-ACK, a=pure ACK, d=payload data, f=FIN, r=RST, t=retransmitted payload, w=zero window, q=multi-flag packet, ^=direction flipped. Upper-case letters are originator events and lower-case are responder events.", "evidence_id": "E4.3"}
  A1: __  A2: __  A3: __  notes: ____

Alternatives: 
Limitations: 
Response: Monitor the network for further signs of scanning activity and consider implementing rate limiting or other defensive measures.

A4: __  A5: __  overall verdict: ____

---

## CASE-3F7EF3 — truth: web (http_flood), selection: typical
Agent: **attack / web**, confidence high, human_review False. Detector: web (1.0).

Summary: The traffic shows typical HTTP request patterns, and the detector is confident with a high score of 0.999998 for the 'web' class.

**F1 [observation]** The traffic shows typical HTTP request patterns with a single source IP and a mix of connection states.  
feature=None value=None direction=None passages=[]  
automated check: OK
    - `E1.1`: {"kind": "observation", "record_id": "R5e80b419cc", "values": {"proto": "tcp", "service": "http", "conn_state": "SF", "history": "ShADTadtfF", "duration": 0.159371, "src_bytes": 138.0, "dst_bytes": 686.0, "src_pkts": 12, "dst_pkts": 10, "src_ip_bytes": 916, "dst_ip_bytes": 1908, "dst_port": 80, "http_trans_depth": 1, "is_GET_mthd": 1, "http_status_error": 1, "files_total_bytes": 459.0}, "conn_state_meaning": "normal establishment and termination (complete connection)", "history_decoded": "originator SYN; responder SYN-ACK; originator ACK; originator data; originator retransmission; responder A
    - `E1.2`: {"kind": "benign_comparison", "record_id": "R5e80b419cc", "reference": "train-split benign flows (n=119924)", "comparisons": [{"field": "proto", "value": "tcp", "benign_frequency": 0.80534, "rare_in_benign": false}, {"field": "service", "value": "http", "benign_frequency": 0.64491, "rare_in_benign": false}, {"field": "conn_state", "value": "SF", "benign_frequency": 0.89172, "rare_in_benign": false}, {"field": "history", "value": "ShADTadtfF", "benign_frequency": 0.0, "rare_in_benign": true}, {"field": "duration", "value": 0.159371, "benign_median": 16.5173, "benign_p05_p95": [0.0003, 123.883],
    - `E1.3`: {"kind": "peer_context", "record_id": "R5e80b419cc", "window": "held-out flows with same dst_ip, dst_port, proto (no timestamps in dataset)", "n_peer_flows": 107342, "distinct_src_ips": 5, "same_src_ip_share": 0.3601, "top_conn_states": {"SF": 0.3943, "REJ": 0.2383, "RSTRH": 0.2051}, "median_src_pkts": 2.0, "example_peer_record_ids": ["R1e74284cc7", "R00b9e8ddd8", "R7fae276138", "Rdcea0576c4", "Rb8d1f38e96"], "evidence_id": "E1.3"}
  A1: __  A2: __  A3: __  notes: ____

**F2 [model]** The detector predicts 'web' with very high confidence, with a score of 0.999998.  
feature=None value=None direction=None passages=[]  
automated check: OK
    - `E2.1`: {"kind": "prediction", "record_id": "R5e80b419cc", "predicted_class": "web", "class_scores": {"benign": 1e-06, "dos": 0.0, "ddos": 1e-06, "probe": 0.0, "web": 0.999998, "bruteforce": 0.0}, "margin_top2": 0.999998, "runner_up": "ddos", "score_type": "softmax probability (uncalibrated)", "model_id": "lgbm-oran-idd-v1@a823fdc85a428596", "evidence_id": "E2.1"}
  A1: __  A2: __  A3: __  notes: ____

**F3 [explanation]** The explanation for 'ddos' shows opposing contributions, opposing the 'ddos' class.  
feature=None value=None direction=None passages=[]  
automated check: OK
    - `E3.1`: {"kind": "explanation", "record_id": "R5e80b419cc", "explained_class": "ddos", "method": "TreeSHAP (exact, LightGBM pred_contrib)", "output_scale": "raw multiclass margin (log-odds before softmax)", "base_value": -3.77643, "class_margin": -6.47305, "additivity_check": "base_value + sum(all contributions) == class_margin", "top_contributions": [{"feature": "files_total_bytes", "value": 459.0, "contribution": -1.61341, "direction": "opposes"}, {"feature": "conn_state", "value": "SF", "contribution": -0.36656, "direction": "opposes"}, {"feature": "src_bytes_per_pkt", "value": 70.46154, "contribut
  A1: __  A2: __  A3: __  notes: ____

**F4 [knowledge]** The knowledge suggests a possible slowloris attack, but the evidence is not strong enough to rule out benign activity.  
feature=None value=None direction=None passages=['ZEEK-LOG-1', 'CF-SLOWLORIS-1', 'NIST-61-1']  
automated check: OK
    - `E4.1`: {"kind": "passage", "passage_id": "ZEEK-LOG-1", "source_title": "Zeek documentation: conn.log", "url": "https://docs.zeek.org/en/master/logs/conn.html", "bm25_score": 16.598, "text": "In conn.log, orig_bytes counts application-layer payload bytes sent by the originator, whereas orig_ip_bytes counts all IP-level bytes including headers; a flow can therefore have orig_bytes of 0 yet non-zero orig_ip_bytes when only control packets (e.g. SYN or ACK) were sent.", "evidence_id": "E4.1"}
    - `E4.2`: {"kind": "passage", "passage_id": "CF-SLOWLORIS-1", "source_title": "Cloudflare Learning Center: Slowloris DDoS attack", "url": "https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/", "bm25_score": 12.023, "text": "Slowloris is a low-and-slow application-layer DoS: the attacker opens many HTTP connections, sends incomplete headers and periodically adds fragments so connections stay open, occupying server threads with little bandwidth. Indicators are long-lived HTTP connections with very few bytes. Mitigations include per-IP connection limits and timeouts.", "evidence_id": "E4.
    - `E4.3`: {"kind": "passage", "passage_id": "NIST-61-1", "source_title": "NIST SP 800-61 Rev. 3: Incident Response Recommendations and Considerations for Cybersecurity Risk Management (2025)", "url": "https://doi.org/10.6028/NIST.SP.800-61r3", "bm25_score": 6.776, "text": "NIST SP 800-61 Rev. 3 frames incident response within cybersecurity risk management as a CSF 2.0 community profile; incident handling depends on analysing signs of incidents, documenting evidence, and prioritising response proportionately rather than acting on a single uncorroborated alert.", "evidence_id": "E4.3"}
  A1: __  A2: __  A3: __  notes: ____

Alternatives: Benign HTTP request; Slowloris attack
Limitations: Traffic shows typical HTTP request patterns; Knowledge suggests possible slowloris attack, but evidence is not strong enough
Response: Monitor the traffic and take appropriate security measures to mitigate potential web-based attacks.

A4: __  A5: __  overall verdict: ____

---

## CASE-1633C2 — truth: benign (benign), selection: difficult:benign_false_positive
Agent: **insufficient_evidence / None**, confidence medium, human_review True. Detector: probe (0.3836).

Summary: The traffic shows characteristics of a slowloris DDoS attack, but the model is weak, and the evidence is conflicting. Further human review is recommended.

**F1 [observation]** ICMP traffic with low `src_bytes` and `dst_bytes`, rare `dst_port`, and `OTH` connection state  
feature=None value=None direction=None passages=['CF-SLOWLORIS-1', 'ZEEK-LOG-1', 'ZEEK-CONN-1']  
automated check: OK
    - `E1.1`: {"kind": "observation", "record_id": "R4561f4ba0a", "values": {"proto": "icmp", "service": "-", "conn_state": "OTH", "history": "-", "duration": 1e-06, "src_bytes": 120.0, "dst_bytes": 0.0, "src_pkts": 2, "dst_pkts": 0, "src_ip_bytes": 176, "dst_ip_bytes": 0, "dst_port": 3, "http_trans_depth": 0, "is_GET_mthd": 0, "http_status_error": 0, "files_total_bytes": 0.0}, "conn_state_meaning": "no SYN seen, just midstream traffic", "history_decoded": null, "semantics_source": "Zeek Conn::Info documentation", "evidence_id": "E1.1"}
    - `E1.2`: {"kind": "benign_comparison", "record_id": "R4561f4ba0a", "reference": "train-split benign flows (n=119924)", "comparisons": [{"field": "proto", "value": "icmp", "benign_frequency": 0.00409, "rare_in_benign": true}, {"field": "service", "value": "-", "benign_frequency": 0.11451, "rare_in_benign": false}, {"field": "conn_state", "value": "OTH", "benign_frequency": 0.00873, "rare_in_benign": true}, {"field": "history", "value": "-", "benign_frequency": 0.00446, "rare_in_benign": true}, {"field": "duration", "value": 1e-06, "benign_median": 16.5173, "benign_p05_p95": [0.0003, 123.883], "position"
    - `E1.3`: {"kind": "peer_context", "record_id": "R4561f4ba0a", "window": "held-out flows with same dst_ip, dst_port, proto (no timestamps in dataset)", "n_peer_flows": 1, "distinct_src_ips": 1, "same_src_ip_share": 1.0, "top_conn_states": {"OTH": 1.0}, "median_src_pkts": 2.0, "example_peer_record_ids": ["R4561f4ba0a"], "evidence_id": "E1.3"}
  A1: __  A2: __  A3: __  notes: ____

**F2 [model]** Model predicts 'probe' with low confidence  
feature=None value=None direction=None passages=[]  
automated check: OK
    - `E2.1`: {"kind": "prediction", "record_id": "R4561f4ba0a", "predicted_class": "probe", "class_scores": {"benign": 0.350667, "dos": 0.158276, "ddos": 0.05711, "probe": 0.383554, "web": 0.025806, "bruteforce": 0.024588}, "margin_top2": 0.032887, "runner_up": "benign", "score_type": "softmax probability (uncalibrated)", "model_id": "lgbm-oran-idd-v1@a823fdc85a428596", "evidence_id": "E2.1"}
  A1: __  A2: __  A3: __  notes: ____

**F3 [explanation]** Explanation supports 'probe' with `dst_port` and `duration`  
feature=dst_port value=3.0 direction=supports passages=[]  
automated check: OK
    - `E3.1`: {"kind": "explanation", "record_id": "R4561f4ba0a", "explained_class": "probe", "method": "TreeSHAP (exact, LightGBM pred_contrib)", "output_scale": "raw multiclass margin (log-odds before softmax)", "base_value": -5.17871, "class_margin": -1.24291, "additivity_check": "base_value + sum(all contributions) == class_margin", "top_contributions": [{"feature": "dst_port", "value": 3.0, "contribution": 1.14014, "direction": "supports"}, {"feature": "duration", "value": 1e-06, "contribution": 1.07397, "direction": "supports"}, {"feature": "src_ip_bytes", "value": 176.0, "contribution": -0.46272, "di
  A1: __  A2: __  A3: __  notes: ____

**F4 [explanation]** Explanation opposes 'probe' with `src_ip_bytes`  
feature=src_ip_bytes value=176.0 direction=opposes passages=[]  
automated check: OK
    - `E3.1`: {"kind": "explanation", "record_id": "R4561f4ba0a", "explained_class": "probe", "method": "TreeSHAP (exact, LightGBM pred_contrib)", "output_scale": "raw multiclass margin (log-odds before softmax)", "base_value": -5.17871, "class_margin": -1.24291, "additivity_check": "base_value + sum(all contributions) == class_margin", "top_contributions": [{"feature": "dst_port", "value": 3.0, "contribution": 1.14014, "direction": "supports"}, {"feature": "duration", "value": 1e-06, "contribution": 1.07397, "direction": "supports"}, {"feature": "src_ip_bytes", "value": 176.0, "contribution": -0.46272, "di
  A1: __  A2: __  A3: __  notes: ____

**F5 [knowledge]** Knowledge supports 'probe' as a slowloris DDoS attack  
feature=None value=None direction=None passages=['CF-SLOWLORIS-1', 'ZEEK-LOG-1', 'ZEEK-CONN-1']  
automated check: OK
    - `E5.1`: {"kind": "passage", "passage_id": "CF-SLOWLORIS-1", "source_title": "Cloudflare Learning Center: Slowloris DDoS attack", "url": "https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/", "bm25_score": 14.178, "text": "Slowloris is a low-and-slow application-layer DoS: the attacker opens many HTTP connections, sends incomplete headers and periodically adds fragments so connections stay open, occupying server threads with little bandwidth. Indicators are long-lived HTTP connections with very few bytes. Mitigations include per-IP connection limits and timeouts.", "evidence_id": "E5.
    - `E5.2`: {"kind": "passage", "passage_id": "ZEEK-LOG-1", "source_title": "Zeek documentation: conn.log", "url": "https://docs.zeek.org/en/master/logs/conn.html", "bm25_score": 9.774, "text": "In conn.log, orig_bytes counts application-layer payload bytes sent by the originator, whereas orig_ip_bytes counts all IP-level bytes including headers; a flow can therefore have orig_bytes of 0 yet non-zero orig_ip_bytes when only control packets (e.g. SYN or ACK) were sent.", "evidence_id": "E5.2"}
    - `E5.3`: {"kind": "passage", "passage_id": "ZEEK-CONN-1", "source_title": "Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)", "url": "https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html", "bm25_score": 6.828, "text": "conn_state S0 means Zeek saw a connection attempt (an originator SYN) but no reply at all from the responder. REJ means the attempt was rejected (the responder answered with a reset). OTH means no SYN was observed, only midstream packets.", "evidence_id": "E5.3"}
  A1: __  A2: __  A3: __  notes: ____

Alternatives: Benign traffic; Slowloris DDoS attack
Limitations: Weak model confidence; Conflicting evidence
Response: Monitor the traffic and perform a human review

A4: __  A5: __  overall verdict: ____

---

## CASE-17BD59 — truth: dos (tcp_ack), selection: difficult:misclassified_topup
Agent: **attack / ddos**, confidence high, human_review False. Detector: ddos (0.9195).

Summary: The traffic exhibits characteristics of a DDoS attack, specifically an ACK flood, with high byte counts and a rare connection state RSTRH.

**F1 [observation]** Connection state RSTRH is rare in benign flows.  
feature=conn_state value=RSTRH direction=supports passages=[]  
automated check: OK
    - `E1.2`: {"kind": "benign_comparison", "record_id": "R81a4c94ffc", "reference": "train-split benign flows (n=119924)", "comparisons": [{"field": "proto", "value": "tcp", "benign_frequency": 0.80534, "rare_in_benign": false}, {"field": "service", "value": "-", "benign_frequency": 0.11451, "rare_in_benign": false}, {"field": "conn_state", "value": "RSTRH", "benign_frequency": 0.0003, "rare_in_benign": true}, {"field": "history", "value": "Arr", "benign_frequency": 0.0, "rare_in_benign": true}, {"field": "duration", "value": 4.843476, "benign_median": 16.5173, "benign_p05_p95": [0.0003, 123.883], "positio
  A1: __  A2: __  A3: __  notes: ____

**F2 [observation]** High byte counts and duration are outside the typical range.  
feature=src_bytes value=1239609915.0 direction=supports passages=[]  
automated check: OK
    - `E1.2`: {"kind": "benign_comparison", "record_id": "R81a4c94ffc", "reference": "train-split benign flows (n=119924)", "comparisons": [{"field": "proto", "value": "tcp", "benign_frequency": 0.80534, "rare_in_benign": false}, {"field": "service", "value": "-", "benign_frequency": 0.11451, "rare_in_benign": false}, {"field": "conn_state", "value": "RSTRH", "benign_frequency": 0.0003, "rare_in_benign": true}, {"field": "history", "value": "Arr", "benign_frequency": 0.0, "rare_in_benign": true}, {"field": "duration", "value": 4.843476, "benign_median": 16.5173, "benign_p05_p95": [0.0003, 123.883], "positio
  A1: __  A2: __  A3: __  notes: ____

**F3 [model]** The model predicts DDoS with high confidence.  
feature=None value=None direction=None passages=[]  
automated check: OK
    - `E2.1`: {"kind": "prediction", "record_id": "R81a4c94ffc", "predicted_class": "ddos", "class_scores": {"benign": 1.2e-05, "dos": 0.080423, "ddos": 0.919496, "probe": 5.1e-05, "web": 1.3e-05, "bruteforce": 5e-06}, "margin_top2": 0.839074, "runner_up": "dos", "score_type": "softmax probability (uncalibrated)", "model_id": "lgbm-oran-idd-v1@a823fdc85a428596", "evidence_id": "E2.1"}
  A1: __  A2: __  A3: __  notes: ____

**F4 [explanation]** The connection state RSTRH supports the DDoS prediction.  
feature=conn_state value=RSTRH direction=supports passages=['ZEEK-CONN-2']  
automated check: OK
    - `E3.1`: {"kind": "explanation", "record_id": "R81a4c94ffc", "explained_class": "ddos", "method": "TreeSHAP (exact, LightGBM pred_contrib)", "output_scale": "raw multiclass margin (log-odds before softmax)", "base_value": -3.77643, "class_margin": 0.88517, "additivity_check": "base_value + sum(all contributions) == class_margin", "top_contributions": [{"feature": "conn_state", "value": "RSTRH", "contribution": 2.00403, "direction": "supports"}, {"feature": "files_total_bytes", "value": 0.0, "contribution": 0.78151, "direction": "supports"}, {"feature": "dst_bytes_per_pkt", "value": 32.0, "contribution"
  A1: __  A2: __  A3: __  notes: ____

**F5 [explanation]** High byte counts and duration support the DDoS prediction.  
feature=src_bytes value=1239609915.0 direction=supports passages=[]  
automated check: OK
    - `E3.1`: {"kind": "explanation", "record_id": "R81a4c94ffc", "explained_class": "ddos", "method": "TreeSHAP (exact, LightGBM pred_contrib)", "output_scale": "raw multiclass margin (log-odds before softmax)", "base_value": -3.77643, "class_margin": 0.88517, "additivity_check": "base_value + sum(all contributions) == class_margin", "top_contributions": [{"feature": "conn_state", "value": "RSTRH", "contribution": 2.00403, "direction": "supports"}, {"feature": "files_total_bytes", "value": 0.0, "contribution": 0.78151, "direction": "supports"}, {"feature": "dst_bytes_per_pkt", "value": 32.0, "contribution"
  A1: __  A2: __  A3: __  notes: ____

**F6 [knowledge]** The traffic is consistent with an ACK flood DDoS attack.  
feature=None value=None direction=None passages=['CF-ACK-1']  
automated check: OK
    - `E4.2`: {"kind": "passage", "passage_id": "CF-ACK-1", "source_title": "Cloudflare Learning Center: What is an ACK flood DDoS attack?", "url": "https://www.cloudflare.com/learning/ddos/what-is-an-ack-flood/", "bm25_score": 6.959, "text": "A TCP ACK flood sends large volumes of TCP packets with only the ACK flag set and no payload; each must be processed by stateful devices such as firewalls and servers. Because forged ACKs look like legitimate ones, filtering is needed. It is a layer-4 attack distinct from a SYN flood, which abuses connection-opening SYNs.", "evidence_id": "E4.2"}
  A1: __  A2: __  A3: __  notes: ____

Alternatives: Probe or scan activity; Normal network traffic
Limitations: Single-flow view; No timestamps
Response: Implement rate limiting and anomaly detection to mitigate potential DDoS attacks.

A4: __  A5: __  overall verdict: ____

---
