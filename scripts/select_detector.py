"""Model selection on the VALIDATION split only (test untouched): class-weighting scheme.

Trains the detector under each weighting scheme with early stopping and compares validation macro-F1
and benign false-positive rate. Writes artifacts/detector_selection.json. The chosen scheme is then
set in configs/default.yaml and train_detector.py is re-run (which evaluates test once).
usage: python scripts/select_detector.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from idsagent.config import ROOT, load_config  # noqa: E402
from idsagent.data import load_processed  # noqa: E402
from idsagent import detector  # noqa: E402
import numpy as np  # noqa: E402

base = load_config()
X, labels, _, _ = load_processed(base, ROOT)
va = labels["split"] == "val"
res = {}
for scheme in ["balanced", "sqrt_balanced", "none"]:
    cfg = load_config(sets=[f"detector.params.class_weight={scheme}", "detector.params.n_estimators=1500"])
    out = ROOT / "artifacts" / "selection" / scheme
    meta = detector.train(cfg, X, labels, out)
    b = detector.load(out)
    pred = b["model"].predict_proba(X[va]).argmax(1)
    y = labels.loc[va, "label"].map({c: i for i, c in enumerate(b["classes"])}).values
    m = detector.metrics(y, pred, b["classes"])
    res[scheme] = {"val_macro_f1": m["f1_macro"], "val_accuracy": m["accuracy"],
                   "val_benign_fpr": m["benign_false_positive_rate"], "val_f1_per_class": m["f1_per_class"],
                   "best_iteration": meta["best_iteration"], "train_seconds": meta["train_seconds"],
                   "class_weights": meta["class_weights"]}
    print(scheme, json.dumps({k: (round(v, 4) if isinstance(v, float) else v) for k, v in res[scheme].items()
                              if k not in ("val_f1_per_class", "class_weights")}),
          {k: round(v, 3) for k, v in m["f1_per_class"].items()}, flush=True)
(ROOT / "artifacts" / "detector_selection.json").write_text(json.dumps(res, indent=1))
