"""Config loading with layered overrides (default.yaml <- extra yaml <- --set key=value)."""
from __future__ import annotations

import copy
import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]


def _merge(base: dict, over: dict) -> dict:
    out = copy.deepcopy(base)
    for k, v in (over or {}).items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = _merge(out[k], v)
        else:
            out[k] = v
    return out


def _set_path(cfg: dict, dotted: str, raw: str) -> None:
    keys = dotted.split(".")
    cur = cfg
    for k in keys[:-1]:
        cur = cur.setdefault(k, {})
    try:
        val = json.loads(raw)
    except json.JSONDecodeError:
        val = raw
    cur[keys[-1]] = val


def load_config(extra: str | None = None, sets: list[str] | None = None) -> dict:
    cfg = yaml.safe_load((ROOT / "configs" / "default.yaml").read_text())
    if extra:
        p = Path(extra)
        if not p.is_absolute():
            p = ROOT / p
        cfg = _merge(cfg, yaml.safe_load(p.read_text()))
    for s in sets or []:
        k, v = s.split("=", 1)
        _set_path(cfg, k, v)
    return cfg


def path(rel: str) -> Path:
    p = Path(rel)
    return p if p.is_absolute() else ROOT / p
