"""Data preparation for NetsLab-5GORAN-IDD (Kaggle `Network_Dataset.csv`, Zeek conn-log flows).

Design decisions (full rationale in docs/DECISIONS.md):
  D1  Leakage control: the Kaggle release has no timestamp or run/session ID, so a run-disjoint
      split (as in the cross-layer paper) is impossible. Flood traffic produces huge numbers of
      byte-identical flow records; a random row split puts the same vector in train and test and
      inflates scores. We therefore split by *group = hash of the model-feature vector*: every
      identical vector lands in exactly one partition. An optional `src_ip` mode gives a harsher
      source-disjoint stress test.
  D2  Identifiers (uid, IPs) and the ephemeral `src_port` are excluded from model features
      (testbed shortcuts that do not generalise); they remain visible to traffic inspection.
  D4  Zeek `history` (3.8k distinct strings) is parsed into protocol-meaningful flag features
      instead of label-encoding arbitrary strings.
  D5  Zeek '-' (unset) becomes NaN plus an explicit missing indicator; LightGBM handles NaN
      natively and the indicator keeps "field not set" visible to explanations.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd

EXPECTED_COLUMNS = [
    "uid", "src_ip", "src_port", "dst_ip", "dst_port", "proto", "service", "duration",
    "src_bytes", "dst_bytes", "conn_state", "missed_bytes", "history", "src_pkts",
    "src_ip_bytes", "dst_pkts", "dst_ip_bytes", "ip_proto", "http_trans_depth",
    "attack_category", "attack_type", "files_total_bytes", "is_GET_mthd",
    "http_status_error", "is_file_transfered", "traffic_type",
]
NUMERIC_RAW = [
    "dst_port", "duration", "src_bytes", "dst_bytes", "missed_bytes", "src_pkts",
    "src_ip_bytes", "dst_pkts", "dst_ip_bytes", "http_trans_depth", "files_total_bytes",
    "is_GET_mthd", "http_status_error", "is_file_transfered",
]
CATEGORICAL = ["proto", "service", "conn_state"]
# Zeek history letters: upper-case = originator, lower-case = responder.
HISTORY_FLAGS = {
    "S": "syn", "H": "synack", "A": "ack", "D": "data", "F": "fin", "R": "rst",
    "C": "badcksum", "T": "retrans", "W": "zerowin", "I": "inconsistent", "Q": "multiflag",
    "^": "dir_flipped",
}


def validate_schema(df: pd.DataFrame) -> dict:
    missing = [c for c in EXPECTED_COLUMNS if c not in df.columns]
    extra = [c for c in df.columns if c not in EXPECTED_COLUMNS]
    if missing:
        raise ValueError(f"Dataset is missing expected columns: {missing}")
    return {"n_rows": int(len(df)), "n_cols": int(df.shape[1]), "extra_columns": extra}


def _history_features(h: pd.Series) -> pd.DataFrame:
    h = h.fillna("").astype(str).replace("-", "")
    out = {"hist_len": h.str.len().astype("float32")}
    for ch, name in HISTORY_FLAGS.items():
        out[f"hist_orig_{name}"] = h.str.contains(ch, regex=False).astype("int8")
        if ch.isalpha():
            out[f"hist_resp_{name}"] = h.str.contains(ch.lower(), regex=False).astype("int8")
    return pd.DataFrame(out, index=h.index)


def clean(df: pd.DataFrame) -> pd.DataFrame:
    """Type-coerce Zeek fields. '-' -> NaN (+ missing indicator for duration/bytes)."""
    df = df.copy()
    for c in NUMERIC_RAW:
        df[c] = pd.to_numeric(df[c].replace("-", np.nan), errors="coerce")
    for c in CATEGORICAL:
        df[c] = df[c].fillna("-").astype(str)
    df["history"] = df["history"].fillna("-").astype(str)
    return df


def engineer(df: pd.DataFrame) -> pd.DataFrame:
    """Model feature frame (no labels, no identifiers)."""
    X = pd.DataFrame(index=df.index)
    for c in NUMERIC_RAW:
        if c == "missed_bytes":
            continue  # constant ~0 in this capture (MI~0); kept only for inspection
        X[c] = df[c].astype("float32")
    X["duration_missing"] = df["duration"].isna().astype("int8")
    X["bytes_missing"] = df["src_bytes"].isna().astype("int8")
    eps = 1.0
    X["src_bytes_per_pkt"] = (df["src_ip_bytes"] / (df["src_pkts"] + eps)).astype("float32")
    X["dst_bytes_per_pkt"] = (df["dst_ip_bytes"] / (df["dst_pkts"] + eps)).astype("float32")
    X["pkt_ratio_dst_src"] = ((df["dst_pkts"] + eps) / (df["src_pkts"] + eps)).astype("float32")
    X["byte_ratio_dst_src"] = ((df["dst_ip_bytes"] + eps) / (df["src_ip_bytes"] + eps)).astype("float32")
    X["pkts_per_sec"] = ((df["src_pkts"] + df["dst_pkts"]) / (df["duration"].fillna(0) + 1e-3)).astype("float32")
    X["dst_port_wellknown"] = (df["dst_port"] < 1024).astype("int8")
    X = pd.concat([X, _history_features(df["history"])], axis=1)
    for c in CATEGORICAL:
        X[c] = df[c].astype("category")
    return X


def group_keys(X: pd.DataFrame, df: pd.DataFrame, mode: str) -> pd.Series:
    if mode == "src_ip":
        return df["src_ip"].astype(str)
    if mode == "row":  # naive random row split (leaky reference point for the split ablation)
        return pd.Series([f"row{i}" for i in range(len(X))], index=X.index)
    # feature_hash: identical model-feature vectors share a group.
    Xs = X.copy()
    for c in CATEGORICAL:
        Xs[c] = Xs[c].astype(str)
    h = pd.util.hash_pandas_object(Xs.fillna(-1.2345e9), index=False)
    return h.astype(str)


def assign_split(groups: pd.Series, fractions, seed: int) -> pd.Series:
    """Deterministic group -> split assignment by salted hash (no group straddles splits)."""
    salt = str(seed).encode()
    uniq = pd.Series(groups.unique())
    uval = uniq.map(lambda g: int(hashlib.blake2b(salt + g.encode(), digest_size=8).hexdigest(), 16) / 2**64)
    u = groups.map(dict(zip(uniq, uval)))
    a, b = fractions[0], fractions[0] + fractions[1]
    return pd.Series(np.where(u < a, "train", np.where(u < b, "val", "test")), index=groups.index)


def benign_reference(df_train: pd.DataFrame, y_train: pd.Series) -> dict:
    """Benign reference statistics from TRAINING data only (used by inspect_traffic)."""
    b = df_train[y_train == "benign"]
    ref = {"n_benign_train": int(len(b)), "numeric": {}, "categorical": {}}
    num_cols = ["duration", "src_bytes", "dst_bytes", "src_pkts", "dst_pkts", "src_ip_bytes",
                "dst_ip_bytes", "dst_port", "http_trans_depth", "files_total_bytes"]
    for c in num_cols:
        v = b[c].dropna().astype(float)
        if len(v) == 0:
            continue
        q = np.quantile(v, [0.01, 0.05, 0.25, 0.5, 0.75, 0.95, 0.99])
        ref["numeric"][c] = {
            "n": int(len(v)), "mean": float(v.mean()), "std": float(v.std()),
            "p01": q[0], "p05": q[1], "p25": q[2], "p50": q[3], "p75": q[4], "p95": q[5], "p99": q[6],
            "missing_frac": float(b[c].isna().mean()),
        }
    for c in ["proto", "service", "conn_state", "history"]:
        vc = b[c].value_counts(normalize=True)
        ref["categorical"][c] = {str(k): float(v) for k, v in vc.head(25).items()}
    # Binary HTTP/file indicators (e.g. http_status_error=1: 0.02% of benign vs 98% of web attacks)
    for c in ["http_status_error", "is_GET_mthd", "is_file_transfered"]:
        vc = b[c].fillna(-1).astype(int).value_counts(normalize=True)
        ref["categorical"][c] = {str(int(k)): float(v) for k, v in vc.items()}
    # Ports contacted by benign traffic (frequency)
    ref["categorical"]["dst_port"] = {str(int(k)): float(v) for k, v in
                                      b["dst_port"].value_counts(normalize=True).head(25).items()}
    return ref


def prepare(cfg: dict, root: Path, nrows: int | None = None) -> dict:
    raw = root / cfg["data"]["raw_csv"]
    out = root / cfg["data"]["processed_dir"]
    out.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(raw, nrows=nrows, low_memory=False)
    schema = validate_schema(df)
    tgt = cfg["data"]["target"]
    classes = cfg["data"]["classes"]
    before = df[tgt].value_counts().to_dict()
    df = df[df[tgt].isin(classes)].reset_index(drop=True)
    df = clean(df)
    X = engineer(df)
    y = df[tgt].astype(str)

    groups = group_keys(X, df, cfg["data"]["split"]["mode"])
    split = assign_split(groups, cfg["data"]["split"]["fractions"], cfg["seed"])

    # Label conflicts: identical feature vectors with different labels (irreducible error floor).
    g_lab = pd.DataFrame({"g": groups, "y": y}).groupby("g")["y"].nunique()
    conflict_groups = int((g_lab > 1).sum())
    conflict_rows = int(groups.isin(g_lab[g_lab > 1].index).sum())

    # Stable public record ID (no label information; random-looking but deterministic).
    rid = [f"R{hashlib.blake2b(f'{u}-{i}'.encode(), digest_size=5).hexdigest()}" for i, u in enumerate(df["uid"])]
    df.insert(0, "record_id", rid)
    X.index = df["record_id"]
    df.index = df["record_id"]
    y.index = df["record_id"]
    split.index = df["record_id"]

    # Training cap per class (documented sampling).
    rng = np.random.default_rng(cfg["seed"])
    cap = cfg["data"].get("train_cap_per_class")
    keep = pd.Series(True, index=df.index)
    if cap:
        for c in classes:
            idx = df.index[(split == "train") & (y == c)]
            if len(idx) > cap:
                drop = rng.choice(idx, size=len(idx) - cap, replace=False)
                keep[drop] = False
    split = split.where(keep, "train_unused")

    ref = benign_reference(df[split == "train"], y[split == "train"])

    # Persist. Features+split are what tools may read; labels are stored separately.
    X.to_parquet(out / "features.parquet")
    obs_cols = [c for c in df.columns if c not in cfg["data"]["label_cols"]]
    df[obs_cols].to_parquet(out / "observations.parquet")      # label-free view for tools
    pd.DataFrame({"label": y, "attack_type": df["attack_type"], "split": split}).to_parquet(out / "labels.parquet")
    (out / "benign_reference.json").write_text(json.dumps(ref, indent=1, default=float))

    dist = pd.crosstab(y, split)
    stats = {
        "schema": schema,
        "class_counts_raw": {k: int(v) for k, v in before.items()},
        "selected_classes": classes,
        "n_rows_selected": int(len(df)),
        "split_mode": cfg["data"]["split"]["mode"],
        "n_groups": int(groups.nunique()),
        "duplicate_rate": float(1 - groups.nunique() / len(groups)),
        "label_conflict_groups": conflict_groups,
        "label_conflict_rows": conflict_rows,
        "split_class_distribution": {s: {k: int(v) for k, v in dist[s].items()} for s in dist.columns},
        "n_features": int(X.shape[1]),
        "features": list(X.columns),
        "missing_frac": {c: float(v) for c, v in df[NUMERIC_RAW].isna().mean().items() if v > 0},
    }
    (out / "data_stats.json").write_text(json.dumps(stats, indent=1))
    return stats


def load_processed(cfg: dict, root: Path):
    d = root / cfg["data"]["processed_dir"]
    X = pd.read_parquet(d / "features.parquet")
    for c in CATEGORICAL:
        X[c] = X[c].astype("category")
    labels = pd.read_parquet(d / "labels.parquet")
    obs = pd.read_parquet(d / "observations.parquet")
    ref = json.loads((d / "benign_reference.json").read_text())
    return X, labels, obs, ref
