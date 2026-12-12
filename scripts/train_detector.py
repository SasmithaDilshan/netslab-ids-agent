"""Step 2: train LightGBM detector on train split (early stopping on val), evaluate on val+test,
save model, metrics, and test-set predictions/class scores for the agent tools.

usage: python scripts/train_detector.py [--config ...]
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from idsagent.config import ROOT, load_config  # noqa: E402
from idsagent.data import load_processed  # noqa: E402
from idsagent import detector  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--config")
ap.add_argument("--set", action="append", default=[])
a = ap.parse_args()
cfg = load_config(a.config, a.set)
X, labels, _, _ = load_processed(cfg, ROOT)
out = ROOT / "artifacts"
meta = detector.train(cfg, X, labels, out)
print("trained:", json.dumps(meta, indent=1))
res = detector.evaluate(cfg, X, labels, out)
for s in ["val", "test"]:
    r = res[s]
    print(f"[{s}] n={r['n']} acc={r['accuracy']:.4f} macroF1={r['f1_macro']:.4f} "
          f"P={r['precision_macro']:.4f} R={r['recall_macro']:.4f} benignFPR={r['benign_false_positive_rate']:.4f}")
    print("   per-class F1:", {k: round(v, 3) for k, v in r["f1_per_class"].items()})
print("confusion (test, rows=true):", res["test"]["confusion_matrix"])
