"""Build the local knowledge collection (knowledge/corpus.jsonl) and its source list.

Each passage is a short paraphrase written from the cited source (retrieved 2026-12-10), so the
corpus is small, auditable, and licence-safe. Passage IDs are stable: <SOURCE>-<n>.
Retrieval is BM25 (see src/idsagent/tools/knowledge.py, docs/DECISIONS.md D10).
"""
import json
from pathlib import Path

R = "2026-12-10"
S = {
 "ZEEK-CONN": ("Zeek documentation: Conn::Info (base/protocols/conn/main.zeek)", "https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html", "Zeek Project"),
 "ZEEK-LOG": ("Zeek documentation: conn.log", "https://docs.zeek.org/en/master/logs/conn.html", "Zeek Project"),
 "T1498.001": ("MITRE ATT&CK T1498.001 Network Denial of Service: Direct Network Flood", "https://attack.mitre.org/techniques/T1498/001/", "MITRE"),
 "T1499": ("MITRE ATT&CK T1499 Endpoint Denial of Service", "https://attack.mitre.org/techniques/T1499/", "MITRE"),
 "T1499.002": ("MITRE ATT&CK T1499.002 Endpoint Denial of Service: Service Exhaustion Flood", "https://attack.mitre.org/techniques/T1499/002/", "MITRE"),
 "T1046": ("MITRE ATT&CK T1046 Network Service Discovery", "https://attack.mitre.org/techniques/T1046/", "MITRE"),
 "T1595.001": ("MITRE ATT&CK T1595.001 Active Scanning: Scanning IP Blocks", "https://attack.mitre.org/techniques/T1595/001/", "MITRE"),
 "T1110.001": ("MITRE ATT&CK T1110.001 Brute Force: Password Guessing", "https://attack.mitre.org/techniques/T1110/001/", "MITRE"),
 "T1190": ("MITRE ATT&CK T1190 Exploit Public-Facing Application", "https://attack.mitre.org/techniques/T1190/", "MITRE"),
 "RFC4987": ("RFC 4987: TCP SYN Flooding Attacks and Common Mitigations (Eddy, 2007)", "https://www.rfc-editor.org/rfc/rfc4987", "IETF"),
 "NMAP-SCAN": ("Nmap Reference Guide: Port Scanning Techniques", "https://nmap.org/book/man-port-scanning-techniques.html", "Nmap Project"),
 "NMAP-OS": ("Nmap Reference Guide: OS Detection", "https://nmap.org/book/man-os-detection.html", "Nmap Project"),
 "OWASP-SQLI": ("OWASP Community: SQL Injection", "https://owasp.org/www-community/attacks/SQL_Injection", "OWASP"),
 "OWASP-XSS": ("OWASP Community: Cross Site Scripting (XSS)", "https://owasp.org/www-community/attacks/xss/", "OWASP"),
 "CF-SLOWLORIS": ("Cloudflare Learning Center: Slowloris DDoS attack", "https://www.cloudflare.com/learning/ddos/ddos-attack-tools/slowloris/", "Cloudflare"),
 "CF-ACK": ("Cloudflare Learning Center: What is an ACK flood DDoS attack?", "https://www.cloudflare.com/learning/ddos/what-is-an-ack-flood/", "Cloudflare"),
 "NIST-61": ("NIST SP 800-61 Rev. 3: Incident Response Recommendations and Considerations for Cybersecurity Risk Management (2025)", "https://doi.org/10.6028/NIST.SP.800-61r3", "NIST"),
 "CROSSLAYER": ("Cross-Layer Intrusion Detection in 5G O-RAN: Gains and Limits of Fusing Radio Telemetry with Network Flow Records (arXiv:2606.22450)", "https://arxiv.org/abs/2606.22450", "arXiv"),
 "NETSLAB-DS": ("NetsLab-5GORAN-IDD dataset page, NetsLab UCD", "https://netslab.ucd.ie/netslab-5g-oran-idd/", "NetsLab, University College Dublin"),
}
P = [
 ("ZEEK-CONN", "conn_state S0 means Zeek saw a connection attempt (an originator SYN) but no reply at all from the responder. REJ means the attempt was rejected (the responder answered with a reset). OTH means no SYN was observed, only midstream packets.", ["conn_state","S0","REJ","OTH","syn","no reply"]),
 ("ZEEK-CONN", "conn_state SF denotes normal establishment and termination of a connection, with byte counts. S1 means established but not terminated. S2/S3 mean established with a close attempt from originator/responder that got no reply. RSTO and RSTR mean an established connection aborted by an originator or responder reset.", ["conn_state","SF","S1","RSTO","RSTR","normal"]),
 ("ZEEK-CONN", "RSTOS0 means the originator sent a SYN and then a RST without any SYN-ACK being seen from the responder; SH means the originator sent SYN then FIN with no SYN-ACK (a half-open pattern). RSTRH and SHR are the responder-side analogues where a SYN-ACK is seen without an originator SYN.", ["conn_state","RSTOS0","SH","half-open","scan"]),
 ("ZEEK-CONN", "The Zeek history field encodes packet events in order: s=SYN without ACK, h=SYN-ACK, a=pure ACK, d=payload data, f=FIN, r=RST, t=retransmitted payload, w=zero window, q=multi-flag packet, ^=direction flipped. Upper-case letters are originator events and lower-case are responder events.", ["history","flags","syn","ack","data","rst"]),
 ("ZEEK-CONN", "In Zeek history, a, d, i and q are recorded at most once per direction, f, h, r and s may repeat when sequence numbers differ, and c, g, t and w are logarithmic: a repeated letter indicates the event was seen roughly 10, then 100 times.", ["history","retransmission","counting"]),
 ("ZEEK-LOG", "In conn.log, orig_bytes counts application-layer payload bytes sent by the originator, whereas orig_ip_bytes counts all IP-level bytes including headers; a flow can therefore have orig_bytes of 0 yet non-zero orig_ip_bytes when only control packets (e.g. SYN or ACK) were sent.", ["bytes","orig_bytes","orig_ip_bytes","payload","headers"]),
 ("T1498.001", "Direct network flooding is a volumetric denial-of-service technique: one or more systems send a high volume of packets directly at a target network or service to exhaust its capacity, rather than exploiting a vulnerability. Stateless UDP and ICMP are common carriers, but TCP can also be used.", ["flood","udp","icmp","tcp","volumetric","dos","ddos"]),
 ("T1498.001", "Distributed floods commonly use botnets; in large ones each host may contribute little traffic while the aggregate saturates the target, which makes attack traffic hard to separate from legitimate clients. Many contributing sources is therefore a characteristic of DDoS as opposed to single-source DoS.", ["ddos","botnet","distributed","sources","fan-in"]),
 ("T1498.001", "Mitigation for direct network floods relies on filtering: diverting traffic upstream to an ISP, CDN or DoS-mitigation provider, or on-premises blocking of attacking source addresses, targeted ports or abused protocols when volume allows. Detection includes unusually high-rate ICMP, UDP or TCP SYN traffic to a single destination.", ["mitigation","filtering","detection","rate"]),
 ("T1499", "Endpoint denial of service exhausts resources of the host or service (OS, server software or the application) without necessarily saturating the network; network-saturating attacks fall under T1498 instead. Botnets and source address spoofing are common and make source-based filtering less effective.", ["endpoint","dos","exhaustion","spoofing","botnet"]),
 ("T1499.002", "A service exhaustion flood targets a specific network service; an HTTP flood sends large numbers of HTTP requests to overwhelm a web server or application by sheer volume. Detection guidance highlights high-frequency repetitive requests from one or few sources, and excessive inbound HTTP connections causing worker exhaustion.", ["http flood","web","service exhaustion","requests"]),
 ("RFC4987", "In a TCP SYN flood the attacker sends bursts of SYNs from spoofed or unresponsive addresses; the server allocates state, replies with SYN-ACK and waits in SYN-RECEIVED for an ACK that never arrives, so half-open entries fill the backlog and legitimate clients are refused. The attack targets one listening port.", ["syn flood","half-open","backlog","spoofed","S0"]),
 ("RFC4987", "Countermeasures to SYN flooding include ingress filtering of spoofed sources, SYN caches, and SYN cookies (state encoded in the SYN-ACK sequence number), often enabled only under attack because of option-handling trade-offs; firewalls or proxies can also complete handshakes on the host's behalf.", ["syn cookies","mitigation","filtering","proxy"]),
 ("CF-ACK", "A TCP ACK flood sends large volumes of TCP packets with only the ACK flag set and no payload; each must be processed by stateful devices such as firewalls and servers. Because forged ACKs look like legitimate ones, filtering is needed. It is a layer-4 attack distinct from a SYN flood, which abuses connection-opening SYNs.", ["ack flood","tcp_ack","layer 4","OTH","midstream","RSTRH","Ar","unsolicited ack","responder reset"]),
 ("CF-SLOWLORIS", "Slowloris is a low-and-slow application-layer DoS: the attacker opens many HTTP connections, sends incomplete headers and periodically adds fragments so connections stay open, occupying server threads with little bandwidth. Indicators are long-lived HTTP connections with very few bytes. Mitigations include per-IP connection limits and timeouts.", ["slowloris","slow","http","long duration","low bytes"]),
 ("T1046", "Network service discovery is reconnaissance in which an adversary enumerates services on remote hosts, typically with port scanners such as Nmap or masscan, sometimes only checking whether a TCP connection can be established. Detection looks for rapid connection attempts to many ports or hosts from one source within a time window.", ["probe","port scan","discovery","reconnaissance","nmap"]),
 ("T1595.001", "Active scanning of IP blocks ranges from simple ICMP pings to probes that elicit banners revealing host software; detection focuses on repeated connection attempts and probing across many addresses. Scanning usually precedes exploitation rather than causing direct impact.", ["scan","reconnaissance","probe","icmp"]),
 ("NMAP-SCAN", "In a TCP SYN (half-open) scan, a SYN-ACK reply marks a port open, a RST marks it closed and silence marks it filtered; the scanner does not complete the handshake. UDP scans infer closed ports from ICMP port-unreachable replies. Scans therefore leave many short flows with one or two packets and REJ/S0-like states across many destination ports.", ["syn scan","portscan","REJ","S0","short flows","udp scan"]),
 ("NMAP-OS", "Nmap OS fingerprinting sends crafted TCP and UDP probes and compares details of the replies (initial sequence numbers, TCP options and ordering, IP ID behaviour, window size) to a database of thousands of fingerprints; it works best when at least one open and one closed TCP port are found.", ["os fingerprinting","probe","nmap","tcp options"]),
 ("T1110.001", "Password guessing systematically tries common passwords against accounts on remotely accessible services such as SSH (22/tcp) and FTP (21/tcp). It appears as repeated authentication attempts and failures from one or a few sources over time; mitigations include lockout thresholds, MFA and conditional access.", ["bruteforce","ssh","ftp","password","authentication"]),
 ("T1190", "Exploitation of public-facing applications, including web applications and databases, is an initial-access technique; SQL injection is a common method. Detection correlates suspicious requests with spikes of HTTP 4xx/5xx errors or WAF blocks, followed by abnormal process or egress activity.", ["web","exploit","sql injection","http errors","4xx"]),
 ("OWASP-SQLI", "SQL injection inserts attacker-controlled SQL through client input (e.g. HTTP request parameters) into a dynamically built query, enabling data disclosure, authentication bypass, data modification and sometimes OS command execution.", ["sql injection","web","http","parameters"]),
 ("OWASP-XSS", "Cross-site scripting injects script into pages served by a trusted site. Reflected XSS carries the payload in a request parameter echoed in the response; stored XSS persists the payload server-side. Impacts include session cookie theft and content tampering.", ["xss","web","http","script"]),
 ("NIST-61", "NIST SP 800-61 Rev. 3 frames incident response within cybersecurity risk management as a CSF 2.0 community profile; incident handling depends on analysing signs of incidents, documenting evidence, and prioritising response proportionately rather than acting on a single uncorroborated alert.", ["incident response","triage","prioritisation","human review"]),
 ("CROSSLAYER", "On NetsLab-5GORAN-IDD, row-level random splitting leaks almost all experiment runs across partitions; the study uses run-disjoint splits. Flow-only detectors frequently confuse DoS with benign traffic, and multiclass macro-F1 stays well below row-split results, indicating that optimistic scores largely reflect leakage.", ["leakage","split","dos","benign","confusion","limitations"]),
 ("NETSLAB-DS", "NetsLab-5GORAN-IDD was collected on a physical 5G Open RAN testbed at University College Dublin by simulating DoS and DDoS attacks against the O-Cloud edge server alongside benign traffic, with both network-flow and UE radio metrics recorded.", ["dataset","oran","5g","testbed","context"]),
]
out = Path(__file__).resolve().parents[1] / "knowledge"
counts = {}
with open(out / "corpus.jsonl", "w") as f:
    for src, text, tags in P:
        counts[src] = counts.get(src, 0) + 1
        t, url, pub = S[src]
        f.write(json.dumps({"passage_id": f"{src}-{counts[src]}", "source_id": src, "title": t, "url": url,
                            "publisher": pub, "retrieved": R, "text": text, "tags": tags}) + "\n")
lines = ["# Knowledge collection sources", "", f"{len(P)} passages, paraphrased from the sources below (retrieved {R}).", "",
         "| Source ID | Title | Publisher | URL | Passages |", "|---|---|---|---|---|"]
for k, (t, u, p) in S.items():
    lines.append(f"| {k} | {t} | {p} | {u} | {counts.get(k,0)} |")
(out / "SOURCES.md").write_text("\n".join(lines) + "\n")
print("passages:", len(P))
