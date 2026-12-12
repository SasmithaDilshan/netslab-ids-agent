"""Execution trace + evidence registry.

Every event is appended to runs/<investigation_id>/trace.jsonl *as it happens* (not reconstructed
afterwards). Full tool results are saved to runs/<id>/results/<call_id>.json and referenced from the
trace with their SHA-256, so evidence can be re-inspected and tamper-checked.
Evidence IDs have the form E<call_seq>.<k> (k-th evidence item returned by call <call_seq>).
"""
from __future__ import annotations

import hashlib
import json
import time
from datetime import datetime, timezone
from pathlib import Path


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds")


class Trace:
    def __init__(self, run_dir: Path, investigation_id: str):
        self.dir = run_dir / investigation_id
        (self.dir / "results").mkdir(parents=True, exist_ok=True)
        self.path = self.dir / "trace.jsonl"
        self.path.write_text("")
        self.inv = investigation_id
        self.seq = 0
        self.evidence: dict[str, dict] = {}       # evidence_id -> {call_id, tool, item}
        self.calls: list[dict] = []

    def log(self, event: str, **kw) -> dict:
        rec = {"investigation_id": self.inv, "event": event, "ts": now_iso(), **kw}
        with open(self.path, "a") as f:
            f.write(json.dumps(rec, default=str) + "\n")
        return rec

    def next_call_id(self) -> tuple[int, str]:
        self.seq += 1
        return self.seq, f"{self.inv}-C{self.seq:02d}"

    def record_tool(self, seq: int, call_id: str, tool: str, args: dict, status: str, t_start: float,
                    duration_s: float, result: dict | None, error: str | None,
                    cached_from: str | None = None) -> list[str]:
        ev_ids = []
        result_ref = None
        if result is not None:
            for k, item in enumerate(result.get("evidence", []), start=1):
                eid = f"E{seq}.{k}"
                item["evidence_id"] = eid
                ev_ids.append(eid)
                self.evidence[eid] = {"call_id": call_id, "tool": tool, "item": item}
            blob = json.dumps(result, indent=1, default=str)
            p = self.dir / "results" / f"{call_id}.json"
            p.write_text(blob)
            result_ref = {"file": str(p.relative_to(self.dir)), "sha256": hashlib.sha256(blob.encode()).hexdigest()}
        rec = {"call_id": call_id, "seq": seq, "tool": tool, "arguments": args, "status": status,
               "started_at": datetime.fromtimestamp(t_start, timezone.utc).isoformat(timespec="milliseconds"),
               "duration_ms": round(duration_s * 1000, 3), "evidence_ids": ev_ids, "result_ref": result_ref,
               "error": error, "cached": cached_from is not None, "cache_origin_call_id": cached_from}
        self.calls.append(rec)
        self.log("tool_call", **rec)
        return ev_ids

    def export(self) -> dict:
        idx = {eid: {"call_id": v["call_id"], "tool": v["tool"]} for eid, v in self.evidence.items()}
        (self.dir / "evidence_index.json").write_text(json.dumps(idx, indent=1))
        return idx


def load_trace(inv_dir: Path) -> tuple[list[dict], dict]:
    events = [json.loads(l) for l in (inv_dir / "trace.jsonl").read_text().splitlines() if l.strip()]
    evidence = {}
    for e in events:
        if e["event"] == "tool_call" and e["status"] == "ok" and e["result_ref"]:
            res = json.loads((inv_dir / e["result_ref"]["file"]).read_text())
            for item in res.get("evidence", []):
                evidence[item["evidence_id"]] = {"call_id": e["call_id"], "tool": e["tool"], "item": item}
    return events, evidence
