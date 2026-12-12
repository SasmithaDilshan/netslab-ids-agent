"""Shared runtime context for tools (loaded once per process, label-free)."""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

from ..data import CATEGORICAL


class ToolError(Exception):
    """Raised for invalid input / unavailable resource; recorded as a failed call."""


class Context:
    """Holds the label-free data the tools are allowed to read.

    The agent only ever sees case IDs. The case->record mapping is loaded from the cases file,
    which contains no label information. Labels live in a separate evaluator-only file.
    """

    def __init__(self, cfg: dict, root: Path):
        self.cfg = cfg
        self.root = root
        d = root / cfg["data"]["processed_dir"]
        self.X = pd.read_parquet(d / "features.parquet")
        for c in CATEGORICAL:
            self.X[c] = self.X[c].astype("category")
        self.obs = pd.read_parquet(d / "observations.parquet")
        split = pd.read_parquet(d / "labels.parquet", columns=["split"])["split"]
        # Held-out pool used for peer context (labels are NOT loaded here).
        self.test_ids = split.index[split == "test"]
        self.pool = self.obs.loc[self.test_ids]
        self.ref = json.loads((d / "benign_reference.json").read_text())
        cases_path = root / cfg["eval"]["cases_file"]
        self.cases = json.loads(cases_path.read_text())["cases"] if cases_path.exists() else {}
        self.compact = cfg["agent"].get("tool_output", "verbose") == "compact"
        self._detector = None
        self._kb = None

    def record_for(self, case_id: str) -> str:
        if not isinstance(case_id, str) or case_id not in self.cases:
            raise ToolError(f"unknown case_id {case_id!r}")
        return self.cases[case_id]["record_id"]

    def warmup(self) -> float:
        """Load detector + knowledge index before measurement (warm-start condition, documented)."""
        import time
        t0 = time.perf_counter()
        rid = self.test_ids[0]
        self.detector.predict(self.X.loc[[rid]])
        self.detector.contributions(self.X.loc[[rid]])
        self.kb.search("warm up", 1)
        return time.perf_counter() - t0

    @property
    def detector(self):
        if self._detector is None:
            from ..detector import Detector
            self._detector = Detector(self.root / "artifacts")
        return self._detector

    @property
    def kb(self):
        if self._kb is None:
            from .knowledge import KnowledgeBase
            self._kb = KnowledgeBase(self.root / self.cfg["knowledge"]["corpus"])
        return self._kb
