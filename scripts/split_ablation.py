"""Split ablation (hypothesis H1): how much does duplicate/source leakage inflate detector scores?

Trains the identical detector under three split protocols and reports test metrics side by side:
  row          : naive random row split (identical flows can sit in train and test)
  feature_hash : our default, identical feature vectors confined to one partition
  src_ip       : source-disjoint (harsh; few attacker IPs -> classes may vanish from a split)
Writes artifacts/split_ablation.json. Restores the default processed data at the end.
usage: python scripts/split_ablation.py [--nrows N]
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ap = argparse.ArgumentParser()
ap.add_argument("--nrows", type=int)
a = ap.parse_args()
extra = ["--nrows", str(a.nrows)] if a.nrows else []
res = {}
for mode in ["row", "src_ip", "feature_hash"]:          # default last so artifacts end in default state
    s = ["--set", f"data.split.mode={mode}"]
    subprocess.run([sys.executable, "scripts/prepare_data.py", *s, *extra], cwd=ROOT, check=True, capture_output=True)
    d = json.loads((ROOT / "data" / "processed" / "data_stats.json").read_text())
    dist = d["split_class_distribution"]
    missing = {sp: [c for c in d["selected_classes"] if dist.get(sp, {}).get(c, 0) == 0] for sp in ["train", "val", "test"]}
    if any(missing.values()):
        res[mode] = {"feasible": False, "classes_missing_per_split": missing, "split_class_distribution": dist,
                     "n_groups": d["n_groups"]}
        print(mode, "INFEASIBLE:", missing)
        continue
    subprocess.run([sys.executable, "scripts/train_detector.py", *s], cwd=ROOT, check=True, capture_output=True)
    m = json.loads((ROOT / "artifacts" / "detector_metrics.json").read_text())
    res[mode] = {"feasible": True, "test_accuracy": m["test"]["accuracy"], "test_macro_f1": m["test"]["f1_macro"],
                 "test_benign_fpr": m["test"]["benign_false_positive_rate"], "f1_per_class": m["test"]["f1_per_class"],
                 "test_class_counts": d["split_class_distribution"].get("test")}
    print(mode, json.dumps({k: v for k, v in res[mode].items() if k != "test_class_counts"}))
(ROOT / "artifacts" / "split_ablation.json").write_text(json.dumps(res, indent=1))
print("note: rerun scripts/select_cases.py afterwards if needed (predictions now reflect feature_hash split)")
