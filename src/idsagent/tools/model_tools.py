"""Tools: run_detector (compulsory) and explain_prediction (exact TreeSHAP)."""
from __future__ import annotations

import numpy as np

from .base import Context, ToolError

DETECTOR_SCHEMA = {
    "name": "run_detector",
    "description": ("Execute the trained LightGBM intrusion detector on the case's flow record. Returns the "
                    "predicted class, per-class scores (uncalibrated softmax), top-2 margin and model ID."),
    "args": {"case_id": "string (required)"},
}
EXPLAIN_SCHEMA = {
    "name": "explain_prediction",
    "description": ("Compute an exact TreeSHAP local explanation for one target class. Returns feature names, "
                    "values and contributions in raw log-odds (margin) units: positive = supports the target "
                    "class, negative = opposes it. Use target_class to explain a runner-up class too."),
    "args": {"case_id": "string (required)", "target_class": "string (optional; default = predicted class)",
             "top_k": "int (optional, default 8)"},
}


def run_detector(ctx: Context, case_id: str) -> dict:
    rid = ctx.record_for(case_id)
    out = ctx.detector.predict(ctx.X.loc[[rid]])
    return {"case_id": case_id, "record_ids": [rid],
            "evidence": [{"kind": "prediction", "record_id": rid, **out}]}


def _fmt(v):
    if v is None or (isinstance(v, float) and np.isnan(v)):
        return None
    if isinstance(v, (np.floating, float)):
        return round(float(v), 6)
    if isinstance(v, (np.integer,)):
        return int(v)
    return str(v)


def explain_prediction(ctx: Context, case_id: str, target_class: str | None = None, top_k: int = 8) -> dict:
    rid = ctx.record_for(case_id)
    det = ctx.detector
    xr = ctx.X.loc[[rid]]
    if target_class is None:
        target_class = det.predict(xr)["predicted_class"]
    if target_class not in det.classes:
        raise ToolError(f"target_class must be one of {det.classes}")
    try:
        top_k = int(top_k)
    except (TypeError, ValueError):
        raise ToolError("top_k must be an integer")
    top_k = max(3, min(top_k, 4 if ctx.compact else 15))
    contrib, feats = det.contributions(xr)
    k = det.classes.index(target_class)
    phi, bias = contrib[k, :-1], float(contrib[k, -1])
    order = np.argsort(-np.abs(phi))[:top_k]
    items = [{"feature": feats[i], "value": _fmt(xr.iloc[0][feats[i]]),
              "contribution": round(float(phi[i]), 5),
              "direction": "supports" if phi[i] > 0 else ("opposes" if phi[i] < 0 else "neutral")}
             for i in order]
    margin = bias + float(phi.sum())
    ev = {"kind": "explanation", "record_id": rid, "explained_class": target_class,
          "method": "TreeSHAP (exact, LightGBM pred_contrib)",
          "output_scale": "raw multiclass margin (log-odds before softmax)",
          "base_value": round(bias, 5), "class_margin": round(margin, 5),
          "additivity_check": "base_value + sum(all contributions) == class_margin",
          "top_contributions": items,
          "caveat": "Attributions describe model behaviour, not the real-world cause of the traffic."}
    if not ctx.compact:
        ev["sum_supporting"] = round(float(phi[phi > 0].sum()), 5)
        ev["sum_opposing"] = round(float(phi[phi < 0].sum()), 5)
    return {"case_id": case_id, "record_ids": [rid], "evidence": [ev]}
