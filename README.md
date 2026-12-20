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

## How to run

Everything runs locally on a laptop: no cloud APIs. Tested on macOS (Apple M1 Pro, Python 3.14.10); Linux works the same way.

### What you need

- Python 3.11 or newer
- [Ollama](https://ollama.com/download) (serves the open LLMs locally)
- About 10 GB of free disk space (models plus dataset)

### 1. Set up (once)

```bash
git clone https://github.com/SasmithaDilshan/netslab-ids-agent.git
cd netslab-ids-agent
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

ollama serve &                        # skip if the Ollama app is already running
ollama pull qwen2.5:7b-instruct       # baseline agent, Apache-2.0, about 4.7 GB
ollama pull qwen2.5:1.5b-instruct     # small model used in E2, Apache-2.0, about 1 GB
```

### 2. Get and prepare the dataset (once)

1. Download `Network_Dataset.csv` from
   [Kaggle: NetsLab-5GORAN-IDD](https://www.kaggle.com/datasets/netslabdemo/netslab-5g-oran-idd)
   (DOI 10.34740/kaggle/ds/7416931, CC BY 4.0).
2. Put it in `data/raw/` and prepare it:

```bash
mkdir -p data/raw && mv ~/Downloads/Network_Dataset.csv data/raw/
python scripts/prepare_data.py        # cleans, builds features, makes the train/validation/test split
```

The trained detector (`artifacts/detector.joblib`) and the 24 held-out test cases
(`artifacts/eval_cases.json`) are already in the repository, so nothing needs training to run the agent.

Please cite the dataset paper: Civciss et al., "Silent Signals, Loud Threats: Using dApps for Radio Signal
Intelligence-based Intrusion Detection in 5G O-RAN", IEEE GLOBECOM 2025.

### 3. Run one investigation (the sample case)

```bash
python scripts/run_investigation.py --case CASE-2D3C9F --run-name sample
python scripts/show_trace.py sample CASE-2D3C9F     # readable timeline of every step
```

The first command runs the agent with all four tools and prints whether every required tool completed. Its
files are written to `runs/sample/<investigation id>/`: `trace.jsonl`, `results/`, `assessment.json`,
`validation.json` and `incident_report.md`.

### 4. Open the demo interface

```bash
python -m streamlit run app/demo_app.py             # opens http://localhost:8501
```

Pick a case in the sidebar and press **Submit investigation request**, or open a finished investigation under
**Or replay a finished one**.

### 5. Reproduce the evaluation (optional, several hours)

```bash
./run_agent_eval.sh       # tests, then B0/E1/E2 x 3 repeats, diagnostics D1/D2, comparison, audit sheets
```

This keeps the existing detector and the frozen test cases, and is how the reported results were produced
(on macOS, `caffeinate -i ./run_agent_eval.sh` stops the laptop from sleeping). To rebuild everything from
scratch, including retraining the detector and re-selecting test cases: `./run_all.sh`.

### Just looking at the results (nothing to run)

- Sample investigation: `artifacts/sample_investigation/`
- All reported runs, with traces and resource and energy logs: `runs/`
- B0 vs E1 vs E2 comparison: `artifacts/comparison/comparison.md`
- Manual audit: `artifacts/AUDIT_RESULTS.md`

## All commands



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
| Readable trace | `python scripts/show_trace.py sample CASE-2D3C9F` | timeline of one investigation |
| Tests | `python -m pytest -q tests/` | leakage, validator, budgets, SHAP additivity, v1.5 safeguards |

Measured energy on Apple Silicon: run the eval with `sudo -E` so CodeCarbon can read `powermetrics`;
otherwise CodeCarbon falls back to a modelled estimate (the mode is logged). `IDS_CORE_WATTS` sets the
per-core wattage of the CPU-seconds model.

## Demo UI (Part 5)

```bash
pip install -r requirements.txt     # includes streamlit
ollama serve &                      # if not already running
python -m streamlit run app/demo_app.py   # opens http://localhost:8501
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
