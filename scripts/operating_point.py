"""Operating-point analysis (validation only): trade false alarms vs missed attacks with ONE model.

Rule: predict 'benign' only if p(benign) >= t, otherwise the most likely ATTACK class.
t = argmax default behaviour is approximately t where benign wins the argmax. Sweeping t moves along the
precision/recall trade-off. For each t we report macro-F1, macro-F2, binary attack recall/precision/F2,
benign FPR and missed-attack rate. Chosen points: best macro-F1 and best binary attack-F2 (on VAL);
both are then reported on TEST once. Writes artifacts/operating_points.json.
"""
import json
import sys
from pathlib import Path

import numpy as np
from sklearn.metrics import f1_score, fbeta_score

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from idsagent.config import ROOT, load_config  # noqa: E402
from idsagent.data import load_processed  # noqa: E402
from idsagent import detector  # noqa: E402

cfg = load_config()
X, labels, _, _ = load_processed(cfg, ROOT)
b = detector.load(ROOT / "artifacts")
classes = b["classes"]
B = classes.index("benign")


def decide(P, t):
    att = P.copy()
    att[:, B] = -1
    return np.where(P[:, B] >= t, B, att.argmax(1))


def score(y, pred):
    K = list(range(len(classes)))
    ya, pa = (y != B), (pred != B)
    tp, fp, fn = (ya & pa).sum(), (~ya & pa).sum(), (ya & ~pa).sum()
    prec, rec = tp / max(tp + fp, 1), tp / max(tp + fn, 1)
    return {"macro_f1": f1_score(y, pred, labels=K, average="macro", zero_division=0),
            "macro_f2": fbeta_score(y, pred, beta=2, labels=K, average="macro", zero_division=0),
            "attack_precision": prec, "attack_recall": rec,
            "attack_f2": 5 * prec * rec / max(4 * prec + rec, 1e-12),
            "benign_fpr": fp / max((~ya).sum(), 1), "missed_attack_rate": fn / max(ya.sum(), 1),
            "accuracy": float((y == pred).mean())}


res = {}
for split in ["val", "test"]:
    m = labels["split"] == split
    P = b["model"].predict_proba(X[m])
    y = labels.loc[m, "label"].map({c: i for i, c in enumerate(classes)}).values
    res[split] = {"P": P, "y": y}
grid = [0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.85, 0.9, 0.95, 0.98, 0.99]
sweep = []
for t in grid:
    s = score(res["val"]["y"], decide(res["val"]["P"], t))
    s["t"] = t
    sweep.append(s)
    print(f"t={t:<5} macroF1={s['macro_f1']:.4f} macroF2={s['macro_f2']:.4f} attackRecall={s['attack_recall']:.4f} "
          f"attackF2={s['attack_f2']:.4f} benignFPR={s['benign_fpr']:.4f} missed={s['missed_attack_rate']:.4f}")
argmax = score(res["val"]["y"], res["val"]["P"].argmax(1))
best_f1 = max(sweep, key=lambda s: s["macro_f1"])["t"]
best_f2 = max(sweep, key=lambda s: s["attack_f2"])["t"]
out = {"rule": "benign iff p(benign) >= t else best attack class", "val_sweep": sweep, "val_argmax": argmax,
       "chosen_t_macro_f1": best_f1, "chosen_t_attack_f2": best_f2,
       "test_argmax": score(res["test"]["y"], res["test"]["P"].argmax(1)),
       "test_at_t_macro_f1": score(res["test"]["y"], decide(res["test"]["P"], best_f1)),
       "test_at_t_attack_f2": score(res["test"]["y"], decide(res["test"]["P"], best_f2))}
(ROOT / "artifacts" / "operating_points.json").write_text(json.dumps(out, indent=1, default=float))
for k in ["test_argmax", "test_at_t_macro_f1", "test_at_t_attack_f2"]:
    print(k, {a: round(float(v), 4) for a, v in out[k].items()})
print("chosen t (val): macroF1", best_f1, "attackF2", best_f2)
