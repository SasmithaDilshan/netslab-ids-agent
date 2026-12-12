"""Step 3: select a fixed held-out evaluation set (from the TEST split only).

Selection (docs/DECISIONS.md D12):
  * typical : per class, n_per_class_typical cases the detector gets right with score >= 0.9
  * difficult: misclassified cases (prioritising benign false positives, attacks missed as benign,
               and DoS<->DDoS confusions) and correct-but-low-margin cases.
The agent-facing file (eval_cases.json) maps opaque case IDs to record IDs only; the selection
reason, true label and attack_type live in eval_labels.json, which only the evaluator reads.
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from idsagent.config import ROOT, load_config  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--config")
ap.add_argument("--set", action="append", default=[])
ap.add_argument("--split", default="test", choices=["test", "val"],
                help="test = final evaluation set; val = development set for prompt/harness tuning")
ap.add_argument("--exclude", help="JSON file with a list of record_ids that must not be selected (e.g. pilot-inspected)")
ap.add_argument("--cases-out")
ap.add_argument("--labels-out")
a = ap.parse_args()
cfg = load_config(a.config, a.set)
rng = np.random.default_rng(cfg["seed"])
classes = cfg["data"]["classes"]
if a.split == "test":
    pred = pd.read_parquet(ROOT / "artifacts" / "test_predictions.parquet")
else:  # development cases come from the validation split, never from test
    sys.path.insert(0, str(ROOT / "src"))
    from idsagent.data import load_processed
    from idsagent.detector import Detector
    X, labels_all, _, _ = load_processed(cfg, ROOT)
    vi = labels_all.index[labels_all["split"] == "val"]
    det = Detector(ROOT / "artifacts")
    P = det.clf.predict_proba(X.loc[vi][det.features])
    pred = pd.DataFrame(P, index=vi, columns=[f"p_{c}" for c in classes])
    pred["pred"] = [classes[i] for i in P.argmax(1)]
lab = pd.read_parquet(ROOT / cfg["data"]["processed_dir"] / "labels.parquet").loc[pred.index]
excluded = set(json.loads(Path(a.exclude).read_text())) if a.exclude else set()
P = pred[[f"p_{c}" for c in classes]].values
top = np.sort(P, 1)
pred["conf"] = top[:, -1]
pred["margin"] = top[:, -1] - top[:, -2]
pred["label"] = lab["label"]
pred["attack_type"] = lab["attack_type"]
pred["correct"] = pred["pred"] == pred["label"]

chosen = {}


def take(df, n, reason):
    df = df[~df.index.isin(chosen) & ~df.index.isin(excluded)]
    if len(df) == 0 or n <= 0:
        return 0
    idx = rng.choice(df.index, size=min(n, len(df)), replace=False)
    for i in idx:
        chosen[i] = reason
    return len(idx)


for c in classes:
    take(pred[(pred.label == c) & pred.correct & (pred.conf >= 0.9)], cfg["eval"]["n_per_class_typical"], "typical")

nd = cfg["eval"]["n_difficult"]
buckets = [
    (pred[(pred.label == "benign") & (pred.pred != "benign")], "difficult:benign_false_positive"),
    (pred[(pred.label != "benign") & (pred.pred == "benign")], "difficult:attack_missed_as_benign"),
    (pred[(pred.label.isin(["dos", "ddos"])) & (pred.pred.isin(["dos", "ddos"])) & ~pred.correct], "difficult:dos_ddos_confusion"),
    (pred[~pred.correct & ~pred.label.isin(["dos", "ddos"])], "difficult:other_misclassification"),
    (pred[pred.correct & (pred.margin < 0.3)], "difficult:low_margin_correct"),
]
per = max(1, nd // len(buckets))
got = 0
for df, r in buckets:
    got += take(df, per, r)
# top up with any misclassified / low-margin if a bucket was empty
got += take(pred[~pred.correct], nd - got, "difficult:misclassified_topup")
got += take(pred[pred.margin < 0.5], nd - got, "difficult:low_margin_topup")

items = list(chosen.items())
rng.shuffle(items)
cases, labels = {}, {}
for i, (rid, reason) in enumerate(items):
    prefix = "CASE-" if a.split == "test" else "DEV-"
    cid = prefix + hashlib.blake2b(f"{cfg['seed']}-{rid}".encode(), digest_size=3).hexdigest().upper()
    cases[cid] = {"record_id": rid}
    r = pred.loc[rid]
    labels[cid] = {"record_id": rid, "label": r.label, "attack_type": r.attack_type, "selection": reason,
                   "detector_pred": r.pred, "detector_conf": round(float(r.conf), 4),
                   "detector_margin": round(float(r.margin), 4)}

cases_out = ROOT / (a.cases_out or cfg["eval"]["cases_file"])
labels_out = ROOT / (a.labels_out or cfg["eval"]["labels_file"])
cases_out.write_text(json.dumps({"note": "agent-facing; no labels", "split": a.split, "cases": cases}, indent=1))
labels_out.write_text(json.dumps(labels, indent=1))
print(f"split={a.split} excluded_records={len(excluded)} -> {cases_out.name}, {labels_out.name}")
summ = pd.DataFrame(labels).T
print(f"{len(cases)} cases")
print(pd.crosstab(summ.label, summ.selection.str.split(":").str[0]))
print(summ[["label", "detector_pred", "selection"]].to_string())
