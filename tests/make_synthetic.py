"""Generate a SYNTHETIC file with the exact Kaggle schema, for code smoke tests only.

Never used for reported results. Distributions are crude caricatures of each class so the
pipeline (split, training, tools, agent loop) can be exercised end-to-end without the real data.
"""
import sys
import uuid

import numpy as np
import pandas as pd

rng = np.random.default_rng(0)


def rows(cat, atype, n):
    r = {}
    r["uid"] = ["C" + uuid.UUID(int=int(rng.integers(0, 2**63))).hex[:17] for _ in range(n)]
    r["src_port"] = rng.integers(1024, 65535, n)
    r["dst_ip"] = ["192.168.0.10"] * n
    r["missed_bytes"] = 0
    r["ip_proto"] = 6
    r["http_trans_depth"] = 0
    r["files_total_bytes"] = 0.0
    r["is_GET_mthd"] = 0
    r["http_status_error"] = 0
    r["is_file_transfered"] = 0
    if cat == "benign":
        r["src_ip"] = rng.choice(["172.16.0.3", "172.16.0.4"], n)
        r["dst_ip"] = rng.choice(["192.168.0.10", "52.207.202.187", "8.8.8.8"], n)
        r["dst_port"] = rng.choice([443, 80, 53], n)
        r["proto"] = np.where(r["dst_port"] == 53, "udp", "tcp")
        r["service"] = np.where(r["dst_port"] == 53, "dns", np.where(r["dst_port"] == 443, "ssl", "http"))
        r["duration"] = np.round(rng.exponential(20, n), 6).astype(object)
        r["src_bytes"] = rng.integers(200, 80000, n).astype(float)
        r["dst_bytes"] = rng.integers(500, 900000, n).astype(float)
        r["conn_state"] = rng.choice(["SF", "S1", "RSTO"], n, p=[.8, .1, .1])
        r["history"] = rng.choice(["ShADadfF", "ShADadFf", "ShADad"], n)
        r["src_pkts"] = rng.integers(5, 300, n)
        r["dst_pkts"] = rng.integers(5, 800, n)
    elif cat in ("dos", "ddos"):
        r["src_ip"] = ["192.168.0.1"] * n if cat == "dos" else rng.choice(["192.168.0.1", "172.31.0.134", "172.16.0.3"], n)
        if atype == "udp":
            r["proto"], r["service"], r["dst_port"] = "udp", "-", rng.integers(1, 65535, n)
            r["conn_state"], r["history"] = "S0", "D"
            r["duration"] = np.where(rng.random(n) < .5, "-", "0.0").astype(object)
            r["src_bytes"] = rng.choice([0., 1400.], n); r["dst_bytes"] = 0.
            r["src_pkts"] = rng.integers(1, 3, n); r["dst_pkts"] = 0
            r["ip_proto"] = 17
        else:
            r["proto"], r["service"], r["dst_port"] = "tcp", "-", 80
            r["conn_state"] = rng.choice(["S0", "REJ", "OTH"], n)
            r["history"] = rng.choice(["S", "Sr", "A"], n)
            r["duration"] = np.where(rng.random(n) < .6, "-", np.round(rng.exponential(0.0005, n), 6)).astype(object)
            r["src_bytes"] = 0.; r["dst_bytes"] = 0.
            r["src_pkts"] = rng.integers(1, 3 if cat == "dos" else 4, n); r["dst_pkts"] = rng.integers(0, 2, n)
    elif cat == "probe":
        r["src_ip"] = ["192.168.0.1"] * n
        r["proto"] = "tcp"; r["service"] = "-"; r["dst_port"] = rng.integers(1, 10000, n)
        r["conn_state"] = rng.choice(["REJ", "S0", "RSTOS0"], n)
        r["history"] = rng.choice(["Sr", "S", "Sh"], n)
        r["duration"] = np.round(rng.exponential(0.0002, n), 6).astype(object)
        r["src_bytes"] = 0.; r["dst_bytes"] = 0.
        r["src_pkts"] = 1; r["dst_pkts"] = rng.integers(0, 2, n)
    elif cat == "web":
        r["src_ip"] = ["172.31.0.134"] * n
        r["proto"] = "tcp"; r["service"] = "http"; r["dst_port"] = 80
        r["conn_state"] = rng.choice(["SF", "RSTO"], n)
        r["history"] = "ShADadfF"
        r["duration"] = np.round(rng.exponential(0.05, n), 6).astype(object)
        r["src_bytes"] = rng.integers(80, 600, n).astype(float); r["dst_bytes"] = rng.integers(200, 5000, n).astype(float)
        r["src_pkts"] = rng.integers(4, 8, n); r["dst_pkts"] = rng.integers(4, 8, n)
        r["http_trans_depth"] = 1; r["is_GET_mthd"] = 1
        r["http_status_error"] = rng.choice([0, 1], n, p=[.6, .4])
    else:  # bruteforce
        r["src_ip"] = ["192.168.0.1"] * n
        r["proto"] = "tcp"; r["service"] = np.where(atype == "ssh", "ssh", "ftp"); r["dst_port"] = 22 if atype == "ssh" else 21
        r["conn_state"] = rng.choice(["SF", "RSTO", "S3"], n)
        r["history"] = rng.choice(["ShAdDaFf", "ShAdDaR"], n)
        r["duration"] = np.round(rng.normal(2.5, .7, n).clip(.1), 6).astype(object)
        r["src_bytes"] = rng.integers(400, 2000, n).astype(float); r["dst_bytes"] = rng.integers(800, 3000, n).astype(float)
        r["src_pkts"] = rng.integers(10, 25, n); r["dst_pkts"] = rng.integers(10, 25, n)
    df = pd.DataFrame(r, index=range(n))
    df["src_ip_bytes"] = (df["src_pkts"] * 52 + df["src_bytes"].astype(float)).astype(int)
    df["dst_ip_bytes"] = (df["dst_pkts"] * 52 + df["dst_bytes"].astype(float)).astype(int)
    df["attack_category"] = cat
    df["attack_type"] = atype
    df["traffic_type"] = int(cat != "benign")
    return df


spec = [("benign", "benign", 6000), ("dos", "syn", 6000), ("dos", "udp", 3000), ("ddos", "syn", 4000),
        ("ddos", "tcp_ack", 3000), ("probe", "portscan_tcp", 4000), ("web", "http_flood", 4000),
        ("bruteforce", "ssh", 1500), ("bruteforce", "ftp", 1500)]
df = pd.concat([rows(*s) for s in spec], ignore_index=True).sample(frac=1, random_state=0)
cols = ["uid", "src_ip", "src_port", "dst_ip", "dst_port", "proto", "service", "duration", "src_bytes",
        "dst_bytes", "conn_state", "missed_bytes", "history", "src_pkts", "src_ip_bytes", "dst_pkts",
        "dst_ip_bytes", "ip_proto", "http_trans_depth", "attack_category", "attack_type",
        "files_total_bytes", "is_GET_mthd", "http_status_error", "is_file_transfered", "traffic_type"]
# Zeek-style '-' for missing duration / bytes
df.loc[df["duration"] == "-", ["src_bytes", "dst_bytes"]] = np.nan
df[cols].to_csv(sys.argv[1], index=False, na_rep="-")
print("wrote", len(df))
