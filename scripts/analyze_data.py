"""Part 1 analysis: class distribution + available network features (runs on the RAW csv).

Outputs to artifacts/data_analysis/:
  class_distribution.csv/.png    counts and shares per attack_category, attack_type breakdown
  feature_inventory.csv          every column: role, dtype, % missing ('-'), #unique, example values
  numeric_by_class.csv           median [IQR] per numeric feature per class
  categorical_by_class.csv       top values of proto/service/conn_state/history per class
  missing_by_class.csv           Zeek '-' rate per field per class
  duplicates_by_class.csv        exact-duplicate rate (model features) + label-conflict rate per class
  sources_by_class.csv           distinct src_ip / dst_ip / dst_port per class (fan-in, shortcut risk)
  mutual_information.csv/.png    MI(feature; class) on a stratified sample, incl. identifiers (shortcut check)
  summary.md                     human-readable findings for the report

usage: python scripts/analyze_data.py [--nrows N] [--mi-sample 200000]
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from idsagent.config import ROOT, load_config  # noqa: E402
from idsagent.data import CATEGORICAL, NUMERIC_RAW, clean, engineer, validate_schema  # noqa: E402

import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from sklearn.feature_selection import mutual_info_classif  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--nrows", type=int)
ap.add_argument("--mi-sample", type=int, default=200000)
a = ap.parse_args()
cfg = load_config()
out = ROOT / "artifacts" / "data_analysis"
out.mkdir(parents=True, exist_ok=True)
tgt = cfg["data"]["target"]
md = ["# Data analysis — NetsLab-5GORAN-IDD (Network_Dataset.csv)", ""]

raw = pd.read_csv(ROOT / cfg["data"]["raw_csv"], nrows=a.nrows, low_memory=False)
schema = validate_schema(raw)
md += [f"Rows: **{len(raw):,}**, columns: **{raw.shape[1]}**. Extra columns vs expected schema: {schema['extra_columns'] or 'none'}.", ""]

# ---------------- 1. class distribution ----------------
cc = raw[tgt].value_counts()
cd = pd.DataFrame({"count": cc, "share_pct": (100 * cc / cc.sum()).round(2)})
cd.to_csv(out / "class_distribution.csv")
at = raw.groupby([tgt, "attack_type"]).size().rename("count").reset_index()
at["share_of_class_pct"] = (100 * at["count"] / at.groupby(tgt)["count"].transform("sum")).round(2)
at.to_csv(out / "attack_type_breakdown.csv", index=False)
imb = cc.max() / cc.min()
fig, ax = plt.subplots(figsize=(7, 3.4))
ax.barh(cd.index[::-1], cd["count"][::-1], color="#4a6fa5")
for i, (n, s) in enumerate(zip(cd["count"][::-1], cd["share_pct"][::-1])):
    ax.text(n, i, f" {n:,} ({s}%)", va="center", fontsize=8)
ax.set_xlabel("flows"); ax.set_title("Class distribution (attack_category)")
ax.set_xlim(0, cc.max() * 1.3); plt.tight_layout(); plt.savefig(out / "class_distribution.png", dpi=150); plt.close()
md += ["## 1. Class distribution", "", cd.to_markdown(), "",
       f"Imbalance ratio (largest/smallest class): **{imb:.1f}:1**. Selected classes: {cfg['data']['classes']}.", "",
       "Attack types inside each category:", "", at.to_markdown(index=False), ""]

# ---------------- 2. feature inventory ----------------
roles = {c: "label" for c in cfg["data"]["label_cols"]}
roles.update({c: "identifier / shortcut (excluded from model)" for c in cfg["data"]["id_cols"]})
inv = []
for c in raw.columns:
    s = raw[c]
    inv.append({"column": c, "role": roles.get(c, "model feature"), "dtype": str(s.dtype),
                "pct_dash_or_null": round(100 * (s.isna() | (s.astype(str) == "-")).mean(), 2),
                "n_unique": int(s.nunique()), "examples": ", ".join(map(str, s.dropna().unique()[:4]))})
inv = pd.DataFrame(inv)
inv.to_csv(out / "feature_inventory.csv", index=False)
md += ["## 2. Available features", "", inv.to_markdown(index=False), ""]

# ---------------- 3. per-class profiles ----------------
df = clean(raw)
num = [c for c in NUMERIC_RAW if c != "missed_bytes"]
rows = []
for c in num:
    g = df.groupby(tgt)[c]
    q = g.quantile([0.25, 0.5, 0.75]).unstack()
    for k in q.index:
        rows.append({"feature": c, "class": k, "median": q.loc[k, 0.5], "p25": q.loc[k, 0.25], "p75": q.loc[k, 0.75]})
nb = pd.DataFrame(rows)
nb.to_csv(out / "numeric_by_class.csv", index=False)
piv = nb.assign(cell=lambda d: d.apply(lambda r: f"{r['median']:.4g} [{r['p25']:.3g}–{r['p75']:.3g}]", axis=1)) \
        .pivot(index="feature", columns="class", values="cell")
md += ["## 3. Numeric features by class — median [IQR]", "", piv.to_markdown(), ""]

cat_rows = []
for c in CATEGORICAL + ["history"]:
    for k, g in df.groupby(tgt):
        vc = g[c].value_counts(normalize=True).head(3)
        cat_rows.append({"feature": c, "class": k, "top3": "; ".join(f"{v} {p:.0%}" for v, p in vc.items())})
cb = pd.DataFrame(cat_rows)
cb.to_csv(out / "categorical_by_class.csv", index=False)
md += ["## 4. Categorical features by class — top 3 values", "",
       cb.pivot(index="feature", columns="class", values="top3").to_markdown(), ""]

miss = df.groupby(tgt)[["duration", "src_bytes", "dst_bytes"]].apply(lambda g: g.isna().mean().round(3))
miss.to_csv(out / "missing_by_class.csv")
md += ["## 5. Zeek '-' (unset) rate by class", "", miss.to_markdown(), "",
       "Unset duration/bytes are concentrated in flood classes (single-packet flows), so missingness is informative "
       "and is kept as NaN + indicator rather than imputed.", ""]

# ---------------- 4. duplicates & label conflicts ----------------
X = engineer(df)
Xs = X.copy()
for c in CATEGORICAL:
    Xs[c] = Xs[c].astype(str)
h = pd.util.hash_pandas_object(Xs.fillna(-1.2345e9), index=False)
dd = pd.DataFrame({"h": h.values, "y": df[tgt].values})
nlab = dd.groupby("h")["y"].nunique()
dd["conflict"] = dd["h"].map(nlab) > 1
dup = dd.groupby("y").agg(n=("h", "size"), unique_vectors=("h", "nunique"), conflict_rows=("conflict", "sum"))
dup["duplicate_rate_pct"] = (100 * (1 - dup["unique_vectors"] / dup["n"])).round(2)
dup["label_conflict_pct"] = (100 * dup["conflict_rows"] / dup["n"]).round(2)
dup.to_csv(out / "duplicates_by_class.csv")
overall_dup = 1 - dd["h"].nunique() / len(dd)
pairs = dd[dd.conflict].groupby("h")["y"].apply(lambda s: " / ".join(sorted(s.unique()))).value_counts().head(8)
md += ["## 6. Exact duplicates and label conflicts (on the 48 model features)", "", dup.to_markdown(), "",
       f"Overall: **{100 * overall_dup:.1f}%** of rows duplicate another row's feature vector; "
       f"**{100 * dd.conflict.mean():.2f}%** of rows share a vector with a different label.", "",
       "Most frequent conflicting label sets (identical vectors, different labels):", "",
       pairs.rename("groups").to_frame().to_markdown(), "",
       "Implication: a random row split would place copies of the same vector in train and test (leakage), and "
       "label-conflicting vectors bound the accuracy any per-flow model can reach.", ""]

# ---------------- 5. sources per class ----------------
src = raw.groupby(tgt).agg(distinct_src_ip=("src_ip", "nunique"), distinct_dst_ip=("dst_ip", "nunique"),
                           distinct_dst_port=("dst_port", "nunique"), distinct_src_port=("src_port", "nunique"))
top_src_share = raw.groupby(tgt)["src_ip"].agg(lambda s: s.value_counts(normalize=True).iloc[0]).round(3)
src["top_src_ip_share"] = top_src_share
src.to_csv(out / "sources_by_class.csv")
md += ["## 7. Address diversity per class", "", src.to_markdown(), "",
       "Few attacker addresses per class means IPs act as near-labels inside this testbed (shortcut) and would not "
       "transfer; they are excluded from model features but shown to the analyst tool.", ""]

# ---------------- 6. mutual information ----------------
n = min(a.mi_sample, len(df))
per = max(1, n // df[tgt].nunique())
rng = np.random.default_rng(cfg["seed"])
idx = np.concatenate([rng.choice(ix, size=min(len(ix), per), replace=False) for ix in df.groupby(tgt).indices.values()])
samp = df.iloc[np.sort(idx)]
Xm = engineer(samp)
for c in CATEGORICAL:
    Xm[c] = Xm[c].cat.codes
for c in ["src_port", "src_ip", "dst_ip"]:  # include identifiers to SHOW the shortcut risk
    Xm[f"[id] {c}"] = pd.factorize(samp[c].astype(str))[0] if c != "src_port" else samp[c].values
Xm = Xm.fillna(-1)
# Discrete estimator only for genuine categoricals/flags/IP ids; high-cardinality numerics (ports, bytes)
# use the continuous kNN estimator, since plug-in MI on near-unique discrete values is biased toward H(class).
disc = [c in CATEGORICAL or c.startswith("hist_") or c in ("[id] src_ip", "[id] dst_ip") or Xm[c].nunique() <= 16
        for c in Xm.columns]
mi = mutual_info_classif(Xm.values, samp[tgt].values, discrete_features=np.array(disc), random_state=cfg["seed"])
mis = pd.Series(mi, index=Xm.columns).sort_values(ascending=False)
mis.rename("mutual_information_nats").to_csv(out / "mutual_information.csv")
top = mis.head(25)[::-1]
fig, ax = plt.subplots(figsize=(7, 6))
ax.barh(top.index, top.values, color=["#c0504d" if i.startswith("[id]") else "#4a6fa5" for i in top.index])
ax.set_xlabel("mutual information with class (nats)"); ax.set_title("Top-25 features by MI (red = excluded identifiers)")
plt.tight_layout(); plt.savefig(out / "mutual_information.png", dpi=150); plt.close()
md += ["## 8. Feature relevance — mutual information with the class (stratified sample "
       f"of {len(samp):,})", "", mis.head(30).round(4).rename("MI (nats)").to_frame().to_markdown(), "",
       "Identifiers marked `[id]` are scored only to expose shortcut risk; they are never model inputs.", ""]

(out / "summary.md").write_text("\n".join(md))
(out / "analysis.json").write_text(json.dumps({"rows": len(raw), "imbalance_ratio": float(imb),
                                               "overall_duplicate_rate": float(overall_dup),
                                               "label_conflict_rate": float(dd.conflict.mean())}, indent=1))
print("\n".join(md[:12]))
print(f"\nduplicate rate {overall_dup:.3f}, conflict rate {dd.conflict.mean():.4f}")
print("top MI:", mis.head(10).round(3).to_dict())
print("wrote", out)
