"""LightGBM multiclass detector: training, evaluation, persistence, inference.

Why LightGBM (docs/DECISIONS.md D6): tabular flow features with mixed scales, NaNs and categoricals
are the regime where gradient-boosted trees are strongest; it trains in minutes on a laptop CPU,
the model is a few MB, inference is sub-millisecond, and *exact* TreeSHAP attributions are
available natively (pred_contrib), so the explanation tool is faithful to the model by construction.
Imbalance is handled with class weights rather than SMOTE: SMOTE interpolates between records,
which for duplicate-heavy flood data fabricates flows that never occurred.
"""
from __future__ import annotations

import hashlib
import json
import time
from pathlib import Path

import joblib
import lightgbm as lgb
import numpy as np
import pandas as pd
from sklearn.metrics import (accuracy_score, classification_report, confusion_matrix,
                             f1_score, precision_score, recall_score)


def train(cfg: dict, X: pd.DataFrame, labels: pd.DataFrame, out_dir: Path) -> dict:
    classes = cfg["data"]["classes"]
    tr = labels["split"] == "train"
    va = labels["split"] == "val"
    y_map = {c: i for i, c in enumerate(classes)}
    ytr = labels.loc[tr, "label"].map(y_map).values
    yva = labels.loc[va, "label"].map(y_map).values
    p = dict(cfg["detector"]["params"])
    # class weighting: 'balanced' = N/(K n_c); 'sqrt_balanced' = its square root (softer); 'none'
    cw = p.pop("class_weight", "balanced")
    counts = np.bincount(ytr, minlength=len(classes)).astype(float)
    base = counts.sum() / (len(classes) * np.maximum(counts, 1))
    w_class = {"balanced": base, "sqrt_balanced": np.sqrt(base), "none": np.ones_like(base)}[cw or "none"]
    sw = w_class[ytr]
    clf = lgb.LGBMClassifier(objective="multiclass", random_state=cfg["seed"], n_jobs=-1,
                             verbose=-1, **p)
    t0 = time.perf_counter()
    clf.fit(X[tr], ytr, sample_weight=sw, eval_set=[(X[va], yva)], eval_metric="multi_logloss",
            callbacks=[lgb.early_stopping(cfg["detector"]["early_stopping_rounds"], verbose=False)])
    train_s = time.perf_counter() - t0
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "detector.joblib"
    joblib.dump({"model": clf, "classes": classes, "features": list(X.columns),
                 "model_id": cfg["detector"]["model_id"]}, path)
    sha = hashlib.sha256(path.read_bytes()).hexdigest()[:16]
    meta = {"model_id": cfg["detector"]["model_id"], "sha256_16": sha, "train_seconds": train_s,
            "best_iteration": int(clf.best_iteration_ or p["n_estimators"]),
            "n_train": int(tr.sum()), "n_val": int(va.sum()),
            "size_bytes": path.stat().st_size, "params": {**p, "class_weight": cw},
            "class_weights": {c: round(float(w), 4) for c, w in zip(classes, w_class)}}
    (out_dir / "detector_meta.json").write_text(json.dumps(meta, indent=1))
    return meta


def load(out_dir: Path) -> dict:
    b = joblib.load(out_dir / "detector.joblib")
    b["meta"] = json.loads((out_dir / "detector_meta.json").read_text())
    return b


def metrics(y_true, y_pred, classes) -> dict:
    labels = list(range(len(classes)))
    cm = confusion_matrix(y_true, y_pred, labels=labels)
    benign = classes.index("benign")
    neg = y_true == benign
    fpr = float(((y_pred != benign) & neg).sum() / max(neg.sum(), 1))
    per = f1_score(y_true, y_pred, labels=labels, average=None, zero_division=0)
    return {
        "n": int(len(y_true)),
        "accuracy": float(accuracy_score(y_true, y_pred)),
        "precision_macro": float(precision_score(y_true, y_pred, labels=labels, average="macro", zero_division=0)),
        "recall_macro": float(recall_score(y_true, y_pred, labels=labels, average="macro", zero_division=0)),
        "f1_macro": float(f1_score(y_true, y_pred, labels=labels, average="macro", zero_division=0)),
        "f1_per_class": {c: float(f) for c, f in zip(classes, per)},
        "benign_false_positive_rate": fpr,
        "confusion_matrix": {"labels": classes, "matrix": cm.tolist()},
        "report": classification_report(y_true, y_pred, labels=labels, target_names=classes,
                                        zero_division=0, output_dict=True),
    }


def evaluate(cfg: dict, X: pd.DataFrame, labels: pd.DataFrame, out_dir: Path) -> dict:
    b = load(out_dir)
    clf, classes = b["model"], b["classes"]
    y_map = {c: i for i, c in enumerate(classes)}
    res = {}
    for split in ["val", "test"]:
        m = labels["split"] == split
        Xs = X[m]
        t0 = time.perf_counter()
        proba = clf.predict_proba(Xs)
        dt = time.perf_counter() - t0
        pred = proba.argmax(1)
        y = labels.loc[m, "label"].map(y_map).values
        r = metrics(y, pred, classes)
        r["inference_us_per_record"] = 1e6 * dt / max(len(Xs), 1)
        res[split] = r
        if split == "test":
            # Retain predictions + class scores for the agent tools / case selection.
            pr = pd.DataFrame(proba, index=Xs.index, columns=[f"p_{c}" for c in classes])
            pr["pred"] = [classes[i] for i in pred]
            pr.to_parquet(out_dir / "test_predictions.parquet")
    # Global importance (gain) for the report
    imp = pd.Series(clf.booster_.feature_importance("gain"), index=b["features"]).sort_values(ascending=False)
    res["feature_importance_gain_top20"] = {k: float(v) for k, v in imp.head(20).items()}
    (out_dir / "detector_metrics.json").write_text(json.dumps(res, indent=1))
    return res


class Detector:
    """Inference wrapper used by the run_detector and explain_prediction tools."""

    def __init__(self, out_dir: Path):
        b = load(out_dir)
        self.clf = b["model"]
        self.classes = b["classes"]
        self.features = b["features"]
        self.model_id = f'{b["model_id"]}@{b["meta"]["sha256_16"]}'

    def predict(self, Xrow: pd.DataFrame) -> dict:
        proba = self.clf.predict_proba(Xrow[self.features])[0]
        order = np.argsort(-proba)
        return {"predicted_class": self.classes[order[0]],
                "class_scores": {self.classes[i]: round(float(proba[i]), 6) for i in range(len(self.classes))},
                "margin_top2": round(float(proba[order[0]] - proba[order[1]]), 6),
                "runner_up": self.classes[order[1]],
                "score_type": "softmax probability (uncalibrated)",
                "model_id": self.model_id}

    def contributions(self, Xrow: pd.DataFrame) -> tuple[np.ndarray, list[str]]:
        """Exact TreeSHAP in raw-margin space: shape (n_classes, n_features + 1[bias])."""
        c = self.clf.booster_.predict(Xrow[self.features], pred_contrib=True)[0]
        k = len(self.classes)
        return np.asarray(c).reshape(k, len(self.features) + 1), self.features
