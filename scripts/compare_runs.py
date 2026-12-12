"""Step 5: compare runs (baseline vs efficiency arms, standard vs diagnostic) -> table + figures.

usage: python scripts/compare_runs.py B0_baseline E1_compact E2_efficient [--diagnostic D1_no_knowledge]
"""
import argparse
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
ap = argparse.ArgumentParser()
ap.add_argument("runs", nargs="+")
ap.add_argument("--out", default="artifacts/comparison")
a = ap.parse_args()
out = ROOT / a.out
out.mkdir(parents=True, exist_ok=True)

rows = []
for r in a.runs:
    s = json.loads((ROOT / "runs" / r / "summary.json").read_text())
    o, res = s["overall"], s["overall"]["resources_per_investigation"]
    g = lambda k: (res[k] or {}).get("mean")  # noqa: E731
    gs = lambda k: (res[k] or {}).get("std")  # noqa: E731
    rows.append({"run": r, "label": s["run_label"], "model": s["model"], "tool_output": s["tool_output"],
                 "n": o["n_investigations"], "acc_strict": o["accuracy_strict"], "macroF1_strict": o["macro_f1_strict"],
                 "coverage": o["coverage"], "FPR": o["false_positive_rate"], "incomplete": o["incomplete_rate"],
                 "tools_complete": o["required_tools_complete_rate"], "refs_resolved": o["evidence_resolution_rate"],
                 "unsupported": o["unsupported_claim_rate_micro"], "policy_ok": o["weak_evidence_policy_compliance"],
                 "latency_s": g("latency_s"), "latency_sd": gs("latency_s"), "tokens_in": g("prompt_tokens"),
                 "tokens_out": g("completion_tokens"), "llm_calls": g("llm_calls"), "tool_calls": g("tool_calls"),
                 "peak_ollama_mb": g("peak_rss_ollama_mb"), "ollama_model_mb": g("ollama_model_size_mb"), "peak_harness_mb": g("peak_rss_harness_mb"),
                 "energy_modelled_j": g("energy_modelled_j"),
                 "energy_codecarbon_j": s.get("energy_per_investigation_codecarbon_j"),
                 "codecarbon_mode": ((s["batch_resources"].get("codecarbon") or {}).get("tracking_mode"))})

cols = list(rows[0])
fmt = lambda v: f"{v:.3f}" if isinstance(v, float) else str(v)  # noqa: E731
md = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)] + ["| " + " | ".join(fmt(r[c]) for c in cols) + " |" for r in rows]
(out / "comparison.md").write_text("\n".join(md) + "\n")
(out / "comparison.json").write_text(json.dumps(rows, indent=1))
print("\n".join(md))

if len(rows) >= 2:
    b = rows[0]
    print("\nRelative to", b["run"])
    for r in rows[1:]:
        d = {k: (r[k] - b[k]) / b[k] * 100 for k in ["latency_s", "tokens_in", "tokens_out", "energy_modelled_j", "peak_ollama_mb"]
             if isinstance(r[k], (int, float)) and isinstance(b[k], (int, float)) and b[k]}
        print(f"  {r['run']}: " + ", ".join(f"{k} {v:+.1f}%" for k, v in d.items())
              + f" | acc {r['acc_strict'] - b['acc_strict']:+.3f}, unsupported {r['unsupported'] - b['unsupported']:+.3f}")

fig, ax = plt.subplots(1, 3, figsize=(13, 3.6))
names = [r["run"] for r in rows]
ax[0].bar(names, [r["latency_s"] for r in rows], yerr=[r["latency_sd"] or 0 for r in rows], color="#4a6fa5")
ax[0].set_title("Latency / investigation (s)")
ax[1].bar(names, [r["tokens_in"] for r in rows], label="input", color="#4a6fa5")
ax[1].bar(names, [r["tokens_out"] for r in rows], bottom=[r["tokens_in"] for r in rows], label="output", color="#9cb8d9")
ax[1].set_title("Tokens / investigation"); ax[1].legend()
ax[2].bar(names, [r["acc_strict"] for r in rows], color="#4a6fa5", label="accuracy (strict)")
ax[2].plot(names, [r["unsupported"] for r in rows], "o-", color="#c0504d", label="unsupported-claim rate")
ax[2].set_ylim(0, 1); ax[2].set_title("Quality"); ax[2].legend(fontsize=8)
for x in ax:
    x.tick_params(axis="x", rotation=20)
plt.tight_layout()
plt.savefig(out / "quality_resource_tradeoff.png", dpi=150)
print("saved", out)
