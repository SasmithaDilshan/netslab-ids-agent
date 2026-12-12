"""Tool: inspect_traffic — observed values + comparison against the TRAIN-only benign reference,
plus a peer-context window (other held-out flows towards the same destination service).

Why peer context (docs/DECISIONS.md D8): a single Zeek flow cannot reveal how many sources an
attack uses, which is exactly what separates DoS from DDoS. The peer window (same dst_ip,
dst_port, proto in the held-out pool) exposes fan-in (distinct sources) and state homogeneity
without using any label.
"""
from __future__ import annotations

import math

import numpy as np

from .base import Context, ToolError

DEFAULT_FIELDS = ["proto", "service", "conn_state", "history", "duration", "src_bytes", "dst_bytes",
                  "src_pkts", "dst_pkts", "src_ip_bytes", "dst_ip_bytes", "dst_port",
                  "http_trans_depth", "is_GET_mthd", "http_status_error", "files_total_bytes"]
NUMERIC = {"duration", "src_bytes", "dst_bytes", "src_pkts", "dst_pkts", "src_ip_bytes", "dst_ip_bytes",
           "dst_port", "http_trans_depth", "files_total_bytes"}
BINARY = {"http_status_error", "is_GET_mthd", "is_file_transfered"}
ALLOWED = set(DEFAULT_FIELDS) | {"src_ip", "dst_ip", "src_port", "missed_bytes", "ip_proto",
                                 "is_file_transfered"}

# Documented semantics (Zeek Conn::Info, base/protocols/conn/main.zeek), attached to observations so the
# agent reads the meaning instead of recalling it (v1.2; a 7B model misread SF as "half-open" in pilot runs).
CONN_STATE_MEANING = {
    "S0": "connection attempt seen, no reply",
    "S1": "connection established, not terminated",
    "SF": "normal establishment and termination (complete connection)",
    "REJ": "connection attempt rejected",
    "S2": "established; originator attempted close, no reply from responder",
    "S3": "established; responder attempted close, no reply from originator",
    "RSTO": "established; originator aborted with RST",
    "RSTR": "responder sent RST",
    "RSTOS0": "originator sent SYN then RST; no SYN-ACK from responder",
    "RSTRH": "responder sent SYN-ACK then RST; no SYN from originator",
    "SH": "originator sent SYN then FIN; no SYN-ACK from responder (half-open)",
    "SHR": "responder sent SYN-ACK then FIN; no SYN from originator",
    "OTH": "no SYN seen, just midstream traffic",
}
_HIST = {"s": "SYN", "h": "SYN-ACK", "a": "ACK", "d": "data", "f": "FIN", "r": "RST", "c": "bad checksum",
         "g": "content gap", "t": "retransmission", "w": "zero window", "i": "inconsistent packet",
         "q": "multi-flag packet", "^": "direction flipped"}


def decode_history(h) -> str | None:
    if not isinstance(h, str) or h in ("", "-"):
        return None
    parts = []
    for ch in h:
        if ch == "^":
            parts.append("direction flipped")
            continue
        who = "originator" if ch.isupper() else "responder"
        name = _HIST.get(ch.lower())
        if name:
            parts.append(f"{who} {name}")
    return "; ".join(parts)


SCHEMA = {
    "name": "inspect_traffic",
    "description": ("Retrieve the flow record(s) for a case, compare each field with the documented benign "
                    "reference (training data only), and summarise peer flows to the same destination "
                    "service (fan-in, connection states). Returns record IDs and observed values."),
    "args": {"case_id": "string (required)",
             "fields": "list of field names (optional; default = core Zeek fields)",
             "include_peers": "bool (optional, default true)"},
}


def _clean(v):
    if v is None:
        return None
    if isinstance(v, (np.integer,)):
        return int(v)
    if isinstance(v, (np.floating, float)):
        return None if math.isnan(float(v)) else round(float(v), 6)
    return v


def _percentile_position(ref: dict, v: float) -> str:
    keys = ["p01", "p05", "p25", "p50", "p75", "p95", "p99"]
    if v < ref["p01"]:
        return "<p01"
    if v > ref["p99"]:
        return ">p99"
    for a, b in zip(keys, keys[1:]):
        if ref[a] <= v <= ref[b]:
            return f"{a}-{b}"
    return "within"


def run(ctx: Context, case_id: str, fields=None, include_peers: bool = True) -> dict:
    rid = ctx.record_for(case_id)
    fields = fields or DEFAULT_FIELDS
    if not isinstance(fields, list):
        raise ToolError("fields must be a list")
    bad = [f for f in fields if f not in ALLOWED]
    if bad:
        raise ToolError(f"fields not available in dataset view: {bad}")
    row = ctx.obs.loc[rid]
    values = {f: _clean(row[f]) for f in fields}
    obs = {"kind": "observation", "record_id": rid, "values": values}
    if "conn_state" in values:
        obs["conn_state_meaning"] = CONN_STATE_MEANING.get(str(values["conn_state"]), "unknown code")
    if "history" in values:
        obs["history_decoded"] = decode_history(values["history"])
    obs["semantics_source"] = "Zeek Conn::Info documentation"
    evidence = [obs]

    comps = []
    ref_n, ref_c = ctx.ref["numeric"], ctx.ref["categorical"]
    for f in fields:
        v = values[f]
        if f in NUMERIC and f in ref_n:
            r = ref_n[f]
            if v is None:
                comps.append({"field": f, "value": None, "note": "unset in Zeek ('-')",
                              "benign_missing_frac": round(r["missing_frac"], 4)})
                continue
            pos = _percentile_position(r, v)
            item = {"field": f, "value": v, "benign_median": round(r["p50"], 4),
                    "benign_p05_p95": [round(r["p05"], 4), round(r["p95"], 4)], "position": pos,
                    "outside_benign_p01_p99": pos in ("<p01", ">p99")}
            if not ctx.compact:
                item["benign_mean"], item["benign_std"] = round(r["mean"], 4), round(r["std"], 4)
            comps.append(item)
        elif f in ref_c or f == "history":
            key = str(int(v)) if isinstance(v, (int, float)) and v is not None and f in BINARY else str(v)
            freq = ref_c.get(f, {}).get(key, 0.0)
            comps.append({"field": f, "value": v, "benign_frequency": round(freq, 5),
                          "rare_in_benign": freq < 0.01})
    if ctx.compact:  # keep only deviations + categoricals (shorter context)
        comps = [c for c in comps if c.get("outside_benign_p01_p99") or c.get("rare_in_benign") or c.get("value") is None]
    evidence.append({"kind": "benign_comparison", "record_id": rid,
                     "reference": f"train-split benign flows (n={ctx.ref['n_benign_train']})",
                     "comparisons": comps})

    if include_peers:
        p = ctx.pool
        m = (p["dst_ip"] == row["dst_ip"]) & (p["dst_port"] == row["dst_port"]) & (p["proto"] == row["proto"])
        peers = p[m]
        st = peers["conn_state"].value_counts(normalize=True).head(3)
        peer = {"kind": "peer_context", "record_id": rid,
                "window": "held-out flows with same dst_ip, dst_port, proto (no timestamps in dataset)",
                "n_peer_flows": int(len(peers)),
                "distinct_src_ips": int(peers["src_ip"].nunique()),
                "same_src_ip_share": round(float((peers["src_ip"] == row["src_ip"]).mean()), 4) if len(peers) else None,
                "top_conn_states": {k: round(float(v), 4) for k, v in st.items()},
                "median_src_pkts": _clean(peers["src_pkts"].median()) if len(peers) else None}
        if not ctx.compact:
            peer["example_peer_record_ids"] = list(peers.index[:5])
        evidence.append(peer)
    return {"case_id": case_id, "record_ids": [rid], "evidence": evidence}
