# Evidence-Based Network Intrusion Investigation Agent (NetsLab-5GORAN-IDD)

A lightweight, fully local, tool-using LLM agent that investigates 5G O-RAN intrusion cases and justifies
its decision with **traceable evidence**: traffic observations vs a benign reference, a LightGBM detector,
exact TreeSHAP explanations, and retrieved security knowledge. Every call is recorded in a JSONL trace;
a validator checks that every cited evidence ID resolves and that claims match the evidence.

```
case_id ─▶ ┌──────────────────── custom ReAct harness (budgets, retries, cache, trace) ───────────────────┐
           │  Ollama LLM (qwen2.5 7B / 1.5B, Apache-2.0, Q4_K_M, temp 0)  ◀── JSON-schema actions          │
           │     │ call_tool                                                                              │
           │     ├─▶ inspect_traffic    → observed values, benign percentiles, peer fan-in   [E1.k]       │
           │     ├─▶ run_detector       → class, scores, margin, model ID (LightGBM)          [E2.1]       │
           │     ├─▶ explain_prediction → TreeSHAP contributions (log-odds), any target class [E3.1]       │
           │     └─▶ retrieve_knowledge → BM25 passages (MITRE, Zeek, RFC 4987, …) + IDs     [E4.k]       │
           │     finish → structured assessment (claims cite evidence IDs / passage IDs)                  │
           └───────────────┬──────────────────────────────────────────────────────────────────────────────┘
                           ▼
   runs/<run>/<INV>/trace.jsonl · results/<call>.json (SHA-256) · assessment.json · validation.json · incident_report.md
```

## Quick start (macOS / Linux)

```bash
# 0) environment
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
ollama serve &                                 # if not already running
ollama pull qwen2.5:7b-instruct                # baseline agent  (Apache-2.0)
ollama pull qwen2.5:1.5b-instruct              # efficient agent (Apache-2.0)

# 1) dataset: download Network_Dataset.csv from
#    https://www.kaggle.com/datasets/netslabdemo/netslab-5g-oran-idd   (DOI 10.34740/kaggle/ds/7416931, CC BY 4.0)
#    Cite: Civciss et al., "Silent Signals, Loud Threats: Using dApps for Radio Signal Intelligence-based
#    Intrusion Detection in 5G O-RAN", IEEE GLOBECOM 2025.
mkdir -p data/raw && mv ~/Downloads/Network_Dataset.csv data/raw/

# 2) everything (prep → train → cases → tests → 3 efficiency arms × 3 repeats → diagnostics → comparison)
./run_all.sh
```

**Re-running only the agent evaluation** (keeps the existing detector and the frozen 24 test cases; this is
how the reported results were produced): `caffeinate -i ./run_agent_eval.sh` (macOS) or `./run_agent_eval.sh`.
Note that `run_all.sh` starts from scratch, including re-selecting the test cases.

Step by step:

| Step | Command | Output |
|---|---|---|
| Prepare data | `python scripts/prepare_data.py` | `data/processed/*` + `data_stats.json` |
| Train / evaluate detector | `python scripts/train_detector.py` | `artifacts/detector.joblib`, `detector_metrics.json`, `test_predictions.parquet` |
| Split ablation (H1) | `python scripts/split_ablation.py` | `artifacts/split_ablation.json` |
| Select 24 held-out cases | `python scripts/select_cases.py` | `artifacts/eval_cases.json` (agent), `eval_labels.json` (evaluator only) |
| **Re-run one investigation** | `python scripts/run_investigation.py --case CASE-XXXXXX --run-name sample` | trace, results, report, validation |
| Evaluate agent | `python scripts/run_eval.py --run-name B0_baseline --repeats 3` | `runs/B0_baseline/summary.json` |
| Diagnostic (evidence removal) | `python scripts/run_eval.py --run-name D1_no_knowledge --disable-tool retrieve_knowledge` | labelled `diagnostic:*` |
| Compare | `python scripts/compare_runs.py B0_baseline E1_compact E2_efficient` | `artifacts/comparison/` |
| Audit worksheet | `python scripts/audit_sheet.py --run B0_baseline` | `artifacts/audit_B0_baseline.md` |
| Readable trace | `python scripts/show_trace.py dev_v15 DEV-32F272` | timeline of one investigation |
| Tests | `python -m pytest -q tests/` | leakage, validator, budgets, SHAP additivity, v1.5 safeguards |

Measured energy on Apple Silicon: run the eval with `sudo -E` so CodeCarbon can read `powermetrics`;
otherwise CodeCarbon falls back to a modelled estimate (the mode is logged). `IDS_CORE_WATTS` sets the
per-core wattage of the CPU-seconds model.

## Demo UI (Part 5)

```bash
pip install -r requirements.txt     # includes streamlit
ollama serve &                      # if not already running
streamlit run app/demo_app.py       # opens http://localhost:8501
```

Sidebar: open model identifier, Ollama digest and quantisation, machine, prompt version; choose a held-out
case; **Submit investigation request**. The timeline shows each LLM step and tool call (call ID, evidence IDs,
SHA-256) live, read from the investigation's `trace.jsonl` as it is written. Tabs then show the detector
prediction, TreeSHAP explanation, traffic observations vs the benign reference, retrieved passages, the final
assessment with citations and per-claim validation, the validation result, and the B0/E1/E2 comparison.
"Replay a finished one" opens any existing investigation (useful as a fallback while recording). Ground
truth appears only with the evaluator toggle and is never given to the agent. Usage statistics are off
(`.streamlit/config.toml`).

## Submission items (where to find them)

| Brief requirement | Location |
|---|---|
| Sample incident report, final assessment, trace and referenced results | `artifacts/sample_investigation/` (CASE-2D3C9F, a TCP port scan; see its README) |
| Baseline and improved results with raw resource and energy logs | `runs/B0_baseline/`, `runs/E1_compact/`, `runs/E2_efficient/`, `artifacts/comparison/`, `artifacts/MEASUREMENT_NOTES.md` |
| Evidence-removal diagnostic | `runs/D1_no_knowledge/`, `runs/D2_no_explanation/`, `artifacts/diagnostic_*.json` |
| Manual justification audit | `artifacts/AUDIT_RESULTS.md` (worksheets: `artifacts/audit_*.md`) |
| Knowledge-source list | `knowledge/SOURCES.md` |
| Design decisions | `docs/DECISIONS.md` |

## Repository map

| Path | Purpose |
|---|---|
| `src/idsagent/data.py` | schema check, cleaning, feature engineering, duplicate-group split, benign reference |
| `src/idsagent/detector.py` | LightGBM training/eval/inference + exact TreeSHAP |
| `src/idsagent/tools/` | the four tools + registry; `base.Context` holds label-free data only |
| `src/idsagent/harness/` | `agent.py` loop, `llm.py` (Ollama; `MockLLM` test double), `trace.py`, `prompts.py` |
| `src/idsagent/validate.py` | traceability + consistency validation, unsupported-claim definition |
| `src/idsagent/report.py` | readable incident report |
| `src/idsagent/resources.py` | latency, CPU-seconds, peak RSS (harness + Ollama), CodeCarbon |
| `knowledge/` | curated corpus (`corpus.jsonl`) + `SOURCES.md`; rebuild with `scripts/build_corpus.py` |
| `configs/` | `default.yaml` (baseline), `efficient.yaml` |
| `docs/DECISIONS.md` | every design decision, alternatives, hypotheses |
| `docs/AUDIT.md` | manual audit rubric |

## Models and licences

| Component | Source | Licence | Size |
|---|---|---|---|
| Agent (baseline) | `qwen2.5:7b-instruct` (Ollama library, GGUF Q4_K_M) | Apache-2.0 | 7.6B params, ~4.7 GB |
| Agent (efficient) | `qwen2.5:1.5b-instruct` (GGUF Q4_K_M) | Apache-2.0 | 1.5B params, ~1 GB |
| Detector | LightGBM 4.7 (trained here) | MIT (library) | few MB |
| Retrieval | BM25 (rank-bm25) | Apache-2.0 | no model |
| Dataset | NetsLab-5GORAN-IDD, `Network_Dataset.csv` (downloaded 10 Dec 2026) | CC BY 4.0 | 1.72M flows |

The exact Ollama digest, quantisation and parameter count are written into every trace (`investigation_start.llm`).
No proprietary model is used as the agent, a baseline, a judge or a backend. A coding assistant was used during development.
`MockLLM` is a scripted test double for unit tests only and is never reported as a result.
