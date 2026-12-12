"""Step 1: validate schema, clean, engineer features, leakage-aware split, benign reference.

usage: python scripts/prepare_data.py [--config configs/default.yaml] [--nrows N] [--set data.split.mode=src_ip]
"""
import argparse
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from idsagent.config import ROOT, load_config  # noqa: E402
from idsagent.data import prepare  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--config")
ap.add_argument("--nrows", type=int)
ap.add_argument("--set", action="append", default=[])
a = ap.parse_args()
cfg = load_config(a.config, a.set)
t0 = time.perf_counter()
stats = prepare(cfg, ROOT, a.nrows)
stats["prepare_seconds"] = time.perf_counter() - t0
(ROOT / cfg["data"]["processed_dir"] / "data_stats.json").write_text(json.dumps(stats, indent=1))
print(json.dumps({k: v for k, v in stats.items() if k not in ("features",)}, indent=1))
