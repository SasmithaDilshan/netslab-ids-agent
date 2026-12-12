"""Tests: run after scripts/prepare_data.py, train_detector.py, select_cases.py.

    python -m pytest -q tests/
"""
import copy
import json
import sys
from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from idsagent.config import load_config  # noqa: E402
from idsagent.data import CATEGORICAL, group_keys  # noqa: E402
from idsagent.harness.agent import Investigation  # noqa: E402
from idsagent.harness.llm import MockLLM  # noqa: E402
from idsagent.tools.base import Context  # noqa: E402
from idsagent.validate import validate  # noqa: E402

cfg = load_config()
P = ROOT / cfg["data"]["processed_dir"]


@pytest.fixture(scope="module")
def ctx():
    return Context(cfg, ROOT)


def test_no_label_columns_in_agent_views():
    obs = pd.read_parquet(P / "observations.parquet")
    X = pd.read_parquet(P / "features.parquet")
    for c in cfg["data"]["label_cols"]:
        assert c not in obs.columns and c not in X.columns
    for c in ["uid", "src_ip", "dst_ip", "src_port"]:
        assert c not in X.columns, "identifier/shortcut leaked into model features"
    cases = json.loads((ROOT / cfg["eval"]["cases_file"]).read_text())
    blob = json.dumps(cases).lower()
    for c in cfg["data"]["classes"]:
        assert f'"{c}"' not in blob, "class name present in agent-facing cases file"


def test_identical_feature_vectors_never_straddle_splits():
    X = pd.read_parquet(P / "features.parquet")
    for c in CATEGORICAL:
        X[c] = X[c].astype("category")
    split = pd.read_parquet(P / "labels.parquet")["split"].replace("train_unused", "train")
    g = group_keys(X, None, "feature_hash")
    assert (pd.DataFrame({"g": g.values, "s": split.values}).groupby("g")["s"].nunique() == 1).all()


def test_benign_reference_from_train_only():
    stats = json.loads((P / "data_stats.json").read_text())
    ref = json.loads((P / "benign_reference.json").read_text())
    assert ref["n_benign_train"] == stats["split_class_distribution"]["train"]["benign"] or \
        ref["n_benign_train"] <= stats["split_class_distribution"]["train"]["benign"]


def test_tool_invalid_input_is_recorded(ctx, tmp_path):
    inv = Investigation(cfg, ctx, MockLLM(cfg), tmp_path, sorted(ctx.cases)[0])
    obs = inv._exec_tool("inspect_traffic", {"case_id": "CASE-NOPE"})
    assert "status=invalid_input" in obs
    obs = inv._exec_tool("explain_prediction", {"case_id": sorted(ctx.cases)[0], "target_class": "martian"})
    assert "status=invalid_input" in obs
    calls = [json.loads(l) for l in inv.trace.path.read_text().splitlines()]
    assert [c["status"] for c in calls] == ["invalid_input", "invalid_input"]


def test_cache_is_marked(ctx, tmp_path):
    cid = sorted(ctx.cases)[0]
    inv = Investigation(cfg, ctx, MockLLM(cfg), tmp_path, cid)
    inv._exec_tool("run_detector", {"case_id": cid})
    obs = inv._exec_tool("run_detector", {"case_id": cid})
    assert "cached_from=" in obs and inv.trace.calls[-1]["cached"]


def test_full_mock_run_validates(ctx, tmp_path):
    cid = sorted(ctx.cases)[0]
    r = Investigation(cfg, ctx, MockLLM(cfg), tmp_path, cid).run()
    v = validate(tmp_path / r["investigation_id"], cfg)
    assert v["required_tools_complete"] and v["trace_integrity_sha256_ok"]
    assert v["evidence_refs_resolved"] == v["evidence_refs_cited"]


def test_validator_flags_fabrication(ctx, tmp_path):
    cid = sorted(ctx.cases)[0]
    fake = {"decision": "attack", "suspected_class": "dos", "severity": "high", "confidence_in_assessment": "high",
            "summary": "x", "alternative_explanations": [], "limitations": [], "recommended_response": "x",
            "human_review": False, "key_findings": [
                {"claim": "made up id", "type": "model", "evidence_ids": ["E99.1"]},
                {"claim": "wrong value", "type": "observation", "evidence_ids": ["E1.1"], "feature": "src_pkts", "value": 123456},
                {"claim": "uncited passage", "type": "knowledge", "evidence_ids": ["E4.1"], "passage_ids": ["T9999-1"]},
                {"claim": "no evidence", "type": "model", "evidence_ids": []}]}
    r = Investigation(cfg, ctx, MockLLM(cfg, final_override=fake), tmp_path, cid).run()
    v = validate(tmp_path / r["investigation_id"], cfg)
    probs = [f["problems"] for f in v["findings"]]
    assert any("unresolved_ids" in p[0] for p in probs if p)
    assert any(any("value_mismatch" in x for x in p) for p in probs)
    assert any(any("passage_not_retrieved" in x for x in p) for p in probs)
    assert v["n_unsupported_findings"] == 4 and not v["valid"]


def test_budget_exhaustion_gives_fallback(ctx, tmp_path):
    c = copy.deepcopy(cfg)
    c["agent"]["budgets"]["max_llm_calls"] = 2
    r = Investigation(c, ctx, MockLLM(c), tmp_path, sorted(ctx.cases)[0]).run()
    assert r["status"] in ("budget_exhausted", "incomplete")
    assert r["assessment"]["decision"] == "insufficient_evidence"


def test_disabled_tool_marks_incomplete(ctx, tmp_path):
    r = Investigation(cfg, ctx, MockLLM(cfg), tmp_path, sorted(ctx.cases)[0],
                      disabled_tools=("explain_prediction",)).run()
    assert r["status"] == "incomplete" and "explain_prediction" in r["tools_unavailable"]


def test_shap_additivity(ctx):
    cid = sorted(ctx.cases)[0]
    rid = ctx.record_for(cid)
    contrib, _ = ctx.detector.contributions(ctx.X.loc[[rid]])
    raw = ctx.detector.clf.booster_.predict(ctx.X.loc[[rid]][ctx.detector.features], raw_score=True)[0]
    assert abs(contrib.sum(1) - raw).max() < 1e-6


def test_precheck_rejects_bad_finish_once(ctx, tmp_path):
    cid = sorted(ctx.cases)[0]
    fake = {"decision": "benign", "suspected_class": None, "severity": "none", "confidence_in_assessment": "low",
            "summary": "x", "alternative_explanations": [], "limitations": [], "recommended_response": "x",
            "human_review": True, "key_findings": [{"claim": "bracketed id", "type": "model", "evidence_ids": ["[E2.1]"]}]}
    r = Investigation(cfg, ctx, MockLLM(cfg, final_override=fake), tmp_path, cid).run()
    events = [json.loads(l) for l in (tmp_path / r["investigation_id"] / "trace.jsonl").read_text().splitlines()]
    rej = [e for e in events if e["event"] == "finish_rejected" and e.get("reason") == "assessment_precheck"]
    assert len(rej) == 1 and any("[E2.1]" in p for p in rej[0]["problems"])
    assert r["usage"]["assessment_repairs"] == 1


# ---------------------------------------------------------------- v1.5
def _events(tmp_path, r):
    return [json.loads(l) for l in (tmp_path / r["investigation_id"] / "trace.jsonl").read_text().splitlines()]


class _TruncatingLLM(MockLLM):
    """Mock whose first `n_bad` replies are cut off at the token limit (as in dev_v14 DEV-8E6B22)."""

    def __init__(self, c, n_bad):
        super().__init__(c)
        self.n_bad = n_bad

    def chat(self, messages, schema=None, max_tokens=1024):
        if self.n_bad > 0:
            self.n_bad -= 1
            return {"text": '{"thought": "1.3.1.4.1.2.1.3.1.4', "prompt_tokens": 100, "completion_tokens": max_tokens,
                    "wall_s": 0.0, "load_s": 0, "prompt_eval_s": 0, "eval_s": 0, "done_reason": "length"}
        return super().chat(messages, schema, max_tokens)


def test_schema_uses_enums_of_existing_ids():
    from idsagent.harness import prompts
    s = prompts.step_schema(["benign", "dos"], ["inspect_traffic"], ["E1.1", "E2.1"], ["ZEEK-CONN-1"])
    f = s["properties"]["assessment"]["properties"]["key_findings"]["items"]["properties"]
    assert f["evidence_ids"]["items"]["enum"] == ["E1.1", "E2.1"]
    assert f["passage_ids"]["items"]["enum"] == ["ZEEK-CONN-1"]
    s0 = prompts.step_schema(["benign"], ["inspect_traffic"])  # before any evidence: bounded pattern, no enum
    f0 = s0["properties"]["assessment"]["properties"]["key_findings"]["items"]["properties"]
    assert "{1,2}" in f0["evidence_ids"]["items"]["pattern"] and "*" not in f0["passage_ids"]["items"]["pattern"]


def test_truncated_output_is_discarded_and_retried(ctx, tmp_path):
    r = Investigation(cfg, ctx, _TruncatingLLM(cfg, 1), tmp_path, sorted(ctx.cases)[0]).run()
    ev = _events(tmp_path, r)
    assert r["usage"]["truncated_outputs"] == 1 and r["status"] == "complete"
    assert any(e["event"] == "llm_output_truncated" for e in ev)


def test_two_truncations_stop_with_fallback(ctx, tmp_path):
    r = Investigation(cfg, ctx, _TruncatingLLM(cfg, 5), tmp_path, sorted(ctx.cases)[0]).run()
    assert r["status"] == "llm_failure" and r["stop_reason"] == "repeated_truncated_output"
    assert r["assessment_generated_by"] == "harness_fallback" and r["assessment"]["human_review"] is True


def test_evidence_map_sent_once(ctx, tmp_path):
    r = Investigation(cfg, ctx, MockLLM(cfg), tmp_path, sorted(ctx.cases)[0]).run()
    assert sum(e["event"] == "evidence_map_sent" for e in _events(tmp_path, r)) == 1


def test_context_guard_masks_oldest_observations(ctx, tmp_path):
    c = copy.deepcopy(cfg)
    c["agent"]["num_ctx"], c["agent"]["context_reserve_tokens"] = 1800, 200
    r = Investigation(c, ctx, MockLLM(c), tmp_path, sorted(ctx.cases)[0]).run()
    masks = [e for e in _events(tmp_path, r) if e["event"] == "context_masked"]
    assert masks and r["usage"]["context_masks"] == len(masks)
    assert masks[0]["estimated_tokens_after"] < masks[0]["estimated_tokens_before"]
    v = validate(tmp_path / r["investigation_id"], c)  # full evidence still in the trace
    assert v["evidence_resolution_rate"] == 1.0


def test_confident_benign_needs_flagged_field_to_doubt(ctx, tmp_path):
    inv = Investigation(cfg, ctx, MockLLM(cfg), tmp_path, sorted(ctx.cases)[0])
    inv.trace.evidence = {
        "E1.1": {"call_id": "c1", "tool": "inspect_traffic", "item": {"kind": "benign_comparison", "comparisons": [
            {"field": "duration", "value": 176.0, "position": ">p95", "outside_benign_p01_p99": False}]}},
        "E2.1": {"call_id": "c2", "tool": "run_detector", "item": {
            "kind": "prediction", "predicted_class": "benign", "class_scores": {"benign": 0.96, "dos": 0.04}}}}
    asm = {"decision": "insufficient_evidence", "suspected_class": None,
           "key_findings": [{"claim": "long", "type": "observation", "evidence_ids": ["E1.1"]},
                            {"claim": "benign", "type": "model", "evidence_ids": ["E2.1"]}]}
    assert any("confident the flow is benign" in p for p in inv._precheck(asm))
    inv.trace.evidence["E1.1"]["item"]["comparisons"][0]["outside_benign_p01_p99"] = True
    assert not any("confident the flow is benign" in p for p in inv._precheck(asm))


def test_order_hint_switch(ctx, tmp_path):
    """Default prompt keeps the v1.5 order hint; suggest_tool_order=false removes it and lists tools alphabetically."""
    c = copy.deepcopy(cfg)
    c["agent"]["suggest_tool_order"] = False
    r = Investigation(c, ctx, MockLLM(c), tmp_path, sorted(ctx.cases)[0]).run()
    start = _events(tmp_path, r)[0]
    assert start["prompt_variant"] == "no_order_hint" and r["status"] == "complete"
    r0 = Investigation(cfg, ctx, MockLLM(cfg), tmp_path, sorted(ctx.cases)[0]).run()
    assert _events(tmp_path, r0)[0]["prompt_variant"] == "order_hint"
