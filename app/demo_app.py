"""Local demo UI for the evidence-based network security agent (Part 5).

Run from the repository root (Ollama must be running):
    streamlit run app/demo_app.py

The page shows, in brief order: the open model and local environment, selection of a held-out case,
the investigation running live (tool calls with call IDs and evidence, read from the real trace file as
it is written), the detector prediction, TreeSHAP explanation, traffic observations, retrieved passages,
the final assessment with citations, the validation result, and the baseline-vs-improved comparison.
The agent never sees labels; ground truth is shown only if the evaluator toggle is switched on.
"""
from __future__ import annotations

import json
import sys
import threading
import time
import uuid
from pathlib import Path

import altair as alt
import pandas as pd
import requests
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from idsagent.config import load_config  # noqa: E402
from idsagent.harness.agent import Investigation  # noqa: E402
from idsagent.harness.llm import MockLLM, OllamaLLM  # noqa: E402
from idsagent.report import render  # noqa: E402
from idsagent.resources import Monitor, hardware_info  # noqa: E402
from idsagent.tools.base import Context  # noqa: E402
from idsagent.validate import validate  # noqa: E402

CONFIGS = {"Baseline (B0): qwen2.5 7B, full tool outputs": None,
           "Improved (E1): qwen2.5 7B, compact tool outputs": "agent.tool_output=compact",
           "Small model (E2): qwen2.5 1.5B, compact": "configs/efficient.yaml"}
DEMO_RUN = "demo_ui"

st.set_page_config(page_title="Evidence-based network security agent", layout="wide")


# ------------------------------------------------------------------ loading
@st.cache_resource(show_spinner="Loading detector, benign reference and knowledge index...")
def load_context(cfg_key: str):
    cfg = _cfg(cfg_key)
    ctx = Context(cfg, ROOT)
    warm = ctx.warmup()
    return cfg, ctx, warm


def _cfg(cfg_key: str) -> dict:
    v = CONFIGS[cfg_key]
    if v is None:
        return load_config(None, [])
    if v.endswith(".yaml"):
        return load_config(str(ROOT / v), [])
    return load_config(None, [v])


@st.cache_data(ttl=60, show_spinner=False)
def ollama_env(host: str, model: str) -> dict:
    out = {}
    try:
        out["ollama_version"] = requests.get(f"{host}/api/version", timeout=3).json().get("version")
        show = requests.post(f"{host}/api/show", json={"model": model}, timeout=5).json()
        det = show.get("details", {})
        out.update(parameter_size=det.get("parameter_size"), quantization=det.get("quantization_level"),
                   family=det.get("family"), format=det.get("format"),
                   license=(show.get("license") or "").strip().splitlines()[0] if show.get("license") else None)
        tags = requests.get(f"{host}/api/tags", timeout=3).json().get("models", [])
        out["digest"] = next((m["digest"][:12] for m in tags if m["name"] == model), None)
    except Exception as e:  # Ollama not running
        out["error"] = str(e)
    return out


def read_trace(inv_dir: Path) -> list[dict]:
    p = inv_dir / "trace.jsonl"
    if not p.exists():
        return []
    events = []
    for line in p.read_text().splitlines():
        try:
            events.append(json.loads(line))
        except json.JSONDecodeError:  # a line being written right now
            break
    return events


def evidence_items(inv_dir: Path) -> dict[str, dict]:
    items = {}
    for f in sorted((inv_dir / "results").glob("*.json")):
        for it in json.loads(f.read_text()).get("evidence", []):
            if "evidence_id" in it:
                items[it["evidence_id"]] = {**it, "_call": f.stem}
    return items


# ------------------------------------------------------------------ live timeline
def render_event(e: dict):
    ev = e["event"]
    if ev == "investigation_start":
        st.markdown(f"**START** `{e['investigation_id']}` · case `{e['case_id']}` · prompt {e.get('prompt_version')}"
                    f" · model `{e.get('llm', {}).get('model')}`")
    elif ev == "llm_call":
        try:
            step = json.loads(e["output"])
            what = f"calls **{step.get('tool')}**" if step.get("action") == "call_tool" else "**finishes**"
            thought = step.get("thought", "")
        except Exception:
            what, thought = "invalid output", e["output"][:120]
        st.markdown(f"🧠 LLM #{e['n']} {what} · {e['prompt_tokens']:,} tokens in · {e['wall_s']:.1f}s  \n"
                    f"<span style='color:gray'>{thought[:220]}</span>", unsafe_allow_html=True)
    elif ev == "tool_call":
        sha = e["result_ref"]["sha256"][:10] if e.get("result_ref") else "-"
        tag = " (cached)" if e.get("cached") else ""
        st.markdown(f"🔧 **`{e['call_id']}`** · `{e['tool']}`{tag} · {e['status']} · {e['duration_ms']:.0f} ms · "
                    f"evidence {', '.join(f'`{i}`' for i in e['evidence_ids']) or '-'} · sha256 `{sha}…`")
    elif ev == "finish_rejected":
        st.markdown(f"↩️ **Pre-check sent the answer back:** {'; '.join(e.get('problems', []))[:300]}")
    elif ev == "evidence_map_sent":
        st.markdown("🗺️ All required tools returned; evidence map sent to the agent")
    elif ev == "final_assessment":
        a = e["assessment"]
        st.markdown(f"✅ **FINAL** · {e['status']} · decision **{a.get('decision')}** "
                    f"({a.get('suspected_class')}) · confidence {a.get('confidence_in_assessment')}")
    elif ev in ("context_masked", "context_over_limit", "llm_output_truncated", "budget_notice", "budget_exhausted"):
        st.markdown(f"⚠️ {ev}")


def run_live(cfg, ctx, llm, case_id: str, disabled: tuple) -> Path:
    run_dir = ROOT / "runs" / DEMO_RUN
    inv_id = f"INV-{case_id.split('-')[-1]}-{uuid.uuid4().hex[:6]}"
    inv_dir = run_dir / inv_id
    box: dict = {}

    def work():
        try:
            label = "diagnostic:" + "+".join(disabled) if disabled else "standard"
            with Monitor(codecarbon=False) as mon:
                res = Investigation(cfg, ctx, llm, run_dir, case_id, investigation_id=inv_id,
                                    disabled_tools=disabled, label=label).run()
            res["resources"] = mon.summary()
            res["hardware"] = hardware_info()
            (inv_dir / "assessment.json").write_text(json.dumps(res, indent=1, default=str))
            validate(inv_dir, cfg)
            render(inv_dir)
        except Exception as ex:  # shown in the UI
            box["error"] = repr(ex)

    t = threading.Thread(target=work, daemon=True)
    t0 = time.time()
    t.start()
    status = st.status(f"Investigating {case_id} …", expanded=True)
    live = status.empty()
    while t.is_alive():
        with live.container():
            for e in read_trace(inv_dir):
                render_event(e)
            st.caption(f"elapsed {time.time() - t0:.0f}s · events are read from {inv_dir.relative_to(ROOT)}/trace.jsonl")
        time.sleep(0.8)
    with live.container():
        for e in read_trace(inv_dir):
            render_event(e)
    if "error" in box:
        status.update(label=f"Failed: {box['error']}", state="error")
    else:
        status.update(label=f"Investigation {inv_id} finished in {time.time() - t0:.0f}s", state="complete",
                      expanded=False)
    return inv_dir


# ------------------------------------------------------------------ result panels
def show_results(inv_dir: Path, show_truth: bool, ctx):
    if not (inv_dir / "assessment.json").exists():
        st.warning("No assessment.json in this folder.")
        return
    res = json.loads((inv_dir / "assessment.json").read_text())
    val = json.loads((inv_dir / "validation.json").read_text()) if (inv_dir / "validation.json").exists() else {}
    trace = read_trace(inv_dir)
    ev = evidence_items(inv_dir)
    asm = res["assessment"]
    by_kind = {}
    for eid, it in ev.items():
        by_kind.setdefault(it["kind"], []).append((eid, it))

    st.subheader(f"Investigation `{res['investigation_id']}` · case `{res['case_id']}`")
    if show_truth:
        labels_p = ROOT / "artifacts" / "eval_labels.json"
        lab = json.loads(labels_p.read_text()).get(res["case_id"]) if labels_p.exists() else None
        if lab:
            st.info(f"Evaluator view (never shown to the agent): true class **{lab['label']}** "
                    f"({lab.get('attack_type')}), case selection: {lab.get('selection')}")

    tabs = st.tabs(["1 · Tool calls", "2 · Detector + explanation", "3 · Traffic", "4 · Knowledge",
                    "5 · Assessment", "6 · Validation", "7 · Baseline vs improved"])

    with tabs[0]:
        rows = [{"call ID": e["call_id"], "tool": e["tool"], "arguments": json.dumps(e["arguments"]),
                 "status": e["status"], "ms": round(e["duration_ms"], 1), "evidence IDs": ", ".join(e["evidence_ids"]),
                 "sha256": (e["result_ref"] or {}).get("sha256", "")[:12], "cached": e.get("cached", False)}
                for e in trace if e["event"] == "tool_call"]
        st.dataframe(pd.DataFrame(rows), hide_index=True, width="stretch")
        u = res["usage"]
        c = st.columns(5)
        c[0].metric("LLM calls", u["llm_calls"])
        c[1].metric("Tool calls", u["tool_calls"])
        c[2].metric("Tokens in / out", f"{u['prompt_tokens']:,} / {u['completion_tokens']:,}")
        c[3].metric("Wall time", f"{u['wall_s']:.0f} s")
        c[4].metric("Answer repairs", u.get("assessment_repairs", 0))
        pick = st.selectbox("Inspect one piece of returned evidence", list(ev))
        if pick:
            st.caption(f"{pick} comes from call {ev[pick]['_call']}")
            st.json({k: v for k, v in ev[pick].items() if k != "_call"}, expanded=True)

    with tabs[1]:
        col1, col2 = st.columns(2)
        for eid, p in by_kind.get("prediction", []):
            with col1:
                st.markdown(f"**Detector prediction** `{eid}` · model `{p['model_id']}`")
                st.metric("Predicted class", p["predicted_class"])
                st.caption(f"score {p['class_scores'][p['predicted_class']]:.4f} · runner-up {p['runner_up']} · "
                           f"margin {p['margin_top2']:.3f}")
                df = pd.DataFrame({"class": list(p["class_scores"]), "score": list(p["class_scores"].values())})
                st.altair_chart(alt.Chart(df).mark_bar().encode(
                    x=alt.X("score:Q", scale=alt.Scale(domain=[0, 1])), y=alt.Y("class:N", sort="-x"),
                    tooltip=["class", "score"]).properties(height=200), width="stretch")
                st.caption(p["score_type"])
        for eid, x in by_kind.get("explanation", []):
            with col2:
                st.markdown(f"**Local explanation** `{eid}` · {x['method']} · class **{x['explained_class']}**")
                df = pd.DataFrame(x["top_contributions"])
                df["value"] = df["value"].astype(str)
                df["label"] = df["feature"] + " = " + df["value"].str.slice(0, 14)
                st.altair_chart(alt.Chart(df).mark_bar().encode(
                    x=alt.X("contribution:Q", title="contribution (log-odds)"), y=alt.Y("label:N", sort="-x", title=None),
                    color=alt.Color("direction:N", scale=alt.Scale(domain=["supports", "opposes"],
                                                                   range=["#2e7d32", "#c62828"])),
                    tooltip=["feature", "value", "contribution", "direction"]).properties(height=260),
                    width="stretch")
                st.caption(f"base value {x['base_value']} → class margin {x['class_margin']} ({x['output_scale']}). "
                           f"{x['additivity_check']}. Attribution explains the model, not the attack.")

    with tabs[2]:
        for eid, o in by_kind.get("observation", []):
            st.markdown(f"**Observed flow** `{eid}` · conn_state **{o['values'].get('conn_state')}**: "
                        f"{o.get('conn_state_meaning')} · history **{o['values'].get('history')}**: "
                        f"{o.get('history_decoded')} *(source: {o.get('semantics_source')})*")
            st.dataframe(pd.DataFrame([{k: str(v) for k, v in o["values"].items()}]), hide_index=True, width="stretch")
        for eid, b in by_kind.get("benign_comparison", []):
            st.markdown(f"**Compared with benign traffic** `{eid}` · {b['reference']}")
            df = pd.DataFrame(b["comparisons"])
            df["value"] = df["value"].astype(str)
            flag_cols = [c for c in ("rare_in_benign", "outside_benign_p01_p99") if c in df]
            df["unusual"] = df[flag_cols].fillna(False).any(axis=1) if flag_cols else False
            st.dataframe(df, hide_index=True, width="stretch")
        for eid, pc in by_kind.get("peer_context", []):
            st.markdown(f"**Peer context** `{eid}`")
            st.json({k: v for k, v in pc.items() if k not in ("_call",)}, expanded=False)

    with tabs[3]:
        q = next((e["arguments"].get("query") for e in trace if e["event"] == "tool_call"
                  and e["tool"] == "retrieve_knowledge" and not e.get("cached")), None)
        if q:
            st.markdown(f"Query written by the agent: *“{q}”*")
        for eid, p in by_kind.get("passage", []):
            with st.container(border=True):
                st.markdown(f"`{eid}` · passage **{p['passage_id']}** · [{p['source_title']}]({p['url']}) · "
                            f"BM25 {p['bm25_score']}")
                st.write(p["text"])

    with tabs[4]:
        c = st.columns(5)
        c[0].metric("Decision", asm.get("decision"))
        c[1].metric("Suspected class", str(asm.get("suspected_class")))
        c[2].metric("Severity", asm.get("severity"))
        c[3].metric("Confidence", asm.get("confidence_in_assessment"))
        c[4].metric("Human review", "yes" if asm.get("human_review") else "no")
        st.markdown(f"**Summary.** {asm.get('summary')}")
        st.caption(f"Written by: {res.get('assessment_generated_by')} · status {res['status']}")
        vfind = val.get("findings", [])
        for i, f in enumerate(asm.get("key_findings", [])):
            ok = vfind[i]["supported"] if i < len(vfind) else None
            badge = "✅ supported" if ok else ("❌ " + ", ".join(vfind[i]["problems"]) if ok is False else "")
            with st.container(border=True):
                st.markdown(f"**[{f['type']}]** {f['claim']}  \n"
                            f"evidence: {', '.join(f'`{x}`' for x in f.get('evidence_ids', []))}"
                            + (f" · passages: {', '.join(f'`{x}`' for x in f.get('passage_ids') or [])}"
                               if f.get("passage_ids") else "") + f" · {badge}")
        a, b = st.columns(2)
        a.markdown("**Alternative explanations**\n" + "\n".join(f"- {x}" for x in asm.get("alternative_explanations", [])))
        b.markdown("**Limitations / uncertainty**\n" + "\n".join(f"- {x}" for x in asm.get("limitations", [])))
        st.markdown(f"**Recommended response.** {asm.get('recommended_response')}")
        rep = inv_dir / "incident_report.md"
        if rep.exists():
            st.download_button("Download incident report (Markdown)", rep.read_text(), file_name=rep.name)

    with tabs[5]:
        if not val:
            st.warning("No validation.json yet.")
        else:
            c = st.columns(5)
            c[0].metric("Required tools complete", "yes" if val["required_tools_complete"] else "no")
            c[1].metric("Evidence refs resolved", f"{val['evidence_refs_resolved']}/{val['evidence_refs_cited']}")
            c[2].metric("Unsupported findings", f"{val['n_unsupported_findings']}/{val['n_findings']}")
            c[3].metric("Trace integrity (SHA-256)", "ok" if val["trace_integrity_sha256_ok"] else "FAILED")
            c[4].metric("Weak-evidence policy", "compliant" if val["policy"].get("compliant") else "breach")
            st.dataframe(pd.DataFrame([{"claim": f["claim"], "type": f["type"], "supported": f["supported"],
                                        "problems": ", ".join(f["problems"])} for f in val["findings"]]),
                         hide_index=True, width="stretch")
            st.caption("The validator is plain code: it re-reads the saved tool results and checks IDs, evidence "
                       "kind, values, SHAP direction, passage retrieval and every number in each claim. It proves "
                       "grounding, not wisdom; a manual audit covers the rest.")

    with tabs[6]:
        comp = ROOT / "artifacts" / "comparison" / "comparison.json"
        if not comp.exists():
            st.info("Run the evaluation to produce artifacts/comparison/comparison.json.")
        else:
            rows = {r["run"]: r for r in json.loads(comp.read_text())}
            keep = [k for k in ("B0_baseline", "E1_compact", "E2_efficient") if k in rows]
            for k in keep:  # size of the arm's own model as loaded by Ollama (not the mixed per-call memory mean)
                sp = ROOT / "runs" / k / "summary.json"
                if sp.exists():
                    loaded = json.loads(sp.read_text()).get("batch_resources", {}).get("ollama_loaded_models", [])
                    rows[k]["ollama_model_mb"] = next((m["size_mb"] for m in loaded if m["model"] == rows[k]["model"]),
                                                      rows[k]["ollama_model_mb"])
            table = pd.DataFrame([{
                "arm": k, "model": rows[k]["model"], "tool outputs": rows[k]["tool_output"],
                "tokens in": round(rows[k]["tokens_in"]), "latency s": round(rows[k]["latency_s"], 1),
                "energy J (CodeCarbon est.)": round(rows[k]["energy_codecarbon_j"]),
                "model size MB": round(rows[k]["ollama_model_mb"]),
                "strict accuracy": round(rows[k]["acc_strict"], 3),
                "unsupported claims": f"{rows[k]['unsupported'] * 100:.1f}%",
                "finished normally": f"{(1 - rows[k]['incomplete']) * 100:.0f}%"} for k in keep])
            st.dataframe(table, hide_index=True, width="stretch")
            if "B0_baseline" in rows and "E1_compact" in rows:
                b0, e1 = rows["B0_baseline"], rows["E1_compact"]
                c = st.columns(3)
                c[0].metric("E1 tokens in vs B0", f"{e1['tokens_in']:,.0f}", f"{(e1['tokens_in'] / b0['tokens_in'] - 1) * 100:.0f}%",
                            delta_color="inverse")
                c[1].metric("E1 latency vs B0", f"{e1['latency_s']:.1f} s", f"{(e1['latency_s'] / b0['latency_s'] - 1) * 100:.0f}%",
                            delta_color="inverse")
                c[2].metric("E1 energy vs B0", f"{e1['energy_codecarbon_j']:.0f} J",
                            f"{(e1['energy_codecarbon_j'] / b0['energy_codecarbon_j'] - 1) * 100:.0f}%", delta_color="inverse")
            st.caption("24 held-out cases × 3 repeats per arm. Energy is a CodeCarbon constant-power estimate "
                       "(see artifacts/MEASUREMENT_NOTES.md). E2's 1.5B model ran out of budget in most cases.")
            u = res["usage"]
            st.markdown(f"**This investigation:** {u['prompt_tokens']:,} tokens in, {u['completion_tokens']:,} out, "
                        f"{u['wall_s']:.0f} s, {u['llm_calls']} LLM calls.")


# ------------------------------------------------------------------ page
st.title("Evidence-based network security agent")
st.caption("NetsLab-5GORAN-IDD · LightGBM detector + local open LLM agent · every claim cites recorded evidence")

with st.sidebar:
    st.header("1 · Environment")
    cfg_key = st.selectbox("Configuration", list(CONFIGS))
    mock = st.toggle("Use scripted test double (no LLM)", value=False,
                     help="For testing the page only. Never used for reported results.")
    cfg, ctx, warm = load_context(cfg_key)
    model = cfg["agent"]["model"]
    host = cfg["agent"].get("ollama_url", "http://localhost:11434")
    env = ollama_env(host, model)
    st.markdown(f"**Open model:** `{model}`")
    if "error" in env:
        st.error(f"Ollama not reachable at {host}: start it with `ollama serve`.")
    else:
        st.markdown(f"Ollama {env.get('ollama_version')} · digest `{env.get('digest')}` · "
                    f"{env.get('parameter_size')} · {env.get('quantization')} · {env.get('family')} "
                    f"· licence: {env.get('license')}")
    hw = hardware_info()
    st.markdown(f"**Machine:** {hw.get('chip') or hw.get('processor')} · {hw['ram_gb']} GB RAM · "
                f"{hw['cpu_count_logical']} cores · Python {hw['python']}")
    st.markdown(f"Prompt version **{__import__('idsagent.harness.prompts', fromlist=['x']).PROMPT_VERSION}** · "
                f"temperature {cfg['agent'].get('temperature', 0)} · context {cfg['agent']['num_ctx']} tokens · "
                f"tool outputs {cfg['agent']['tool_output']}")
    st.caption(f"Detector and knowledge index loaded in {warm:.1f}s (excluded from measurements).")

    st.header("2 · Choose a held-out case")
    st.caption(f"{len(ctx.cases)} test cases; the agent sees only the case ID and record ID, never a label.")
    case_id = st.selectbox("Case", list(ctx.cases))
    st.code(f"record_id: {ctx.cases[case_id]['record_id']}", language="yaml")
    disabled = st.multiselect("Disable a tool (diagnostic only)", ["retrieve_knowledge", "explain_prediction"])
    go = st.button("Submit investigation request", type="primary", width="stretch")

    st.header("Or replay a finished one")
    runs = sorted([p.name for p in (ROOT / "runs").iterdir() if p.is_dir()], reverse=True) \
        if (ROOT / "runs").exists() else []
    run_pick = st.selectbox("Run", runs, index=runs.index(DEMO_RUN) if DEMO_RUN in runs else 0) if runs else None
    invs = sorted(p.name for p in (ROOT / "runs" / run_pick).glob("INV-*")) if run_pick else []
    inv_pick = st.selectbox("Investigation", invs) if invs else None
    replay = st.button("Show this investigation", width="stretch")

    show_truth = st.toggle("Evaluator view: show ground truth", value=False)

if go:
    llm = MockLLM(cfg) if mock else OllamaLLM(cfg)
    st.session_state["inv_dir"] = str(run_live(cfg, ctx, llm, case_id, tuple(disabled)))
elif replay and inv_pick:
    st.session_state["inv_dir"] = str(ROOT / "runs" / run_pick / inv_pick)
    with st.expander("Execution timeline (from trace.jsonl)", expanded=True):
        for e in read_trace(Path(st.session_state["inv_dir"])):
            render_event(e)

if "inv_dir" in st.session_state:
    show_results(Path(st.session_state["inv_dir"]), show_truth, ctx)
else:
    st.info("Pick a case in the sidebar and press **Submit investigation request**, or replay a finished one.")
