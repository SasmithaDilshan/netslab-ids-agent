# Design decisions, hypotheses and rationale

Each decision lists **what** we chose, **why**, **what we rejected**, and **how it is tested**.
IDs (D1…) are referenced from code comments.

## Hypotheses

| ID | Hypothesis | Experiment |
|---|---|---|
| H1 | Random row splits inflate detector scores because flood traffic contains many byte-identical flows; a duplicate-group split gives lower, more honest scores. | `scripts/split_ablation.py` (row vs feature_hash vs src_ip) |
| H2 | DoS↔DDoS is the dominant confusion, because one Zeek flow carries no information about how many sources an attack uses. | confusion matrix; peer-context tool |
| H3 | The agent does not beat the detector's raw accuracy (it inherits the detector's scores), but evidence checks and the weak-evidence policy let it abstain on unreliable cases. That gives higher accuracy on decided cases, at the cost of coverage. | `run_eval.py`: agent strict/selective accuracy vs detector-alone on the same cases |
| H4 | Compact tool outputs cut input tokens and latency with little quality loss. Moving from 7B to 1.5B cuts latency, memory and energy further but increases unsupported claims and protocol errors. | 3-arm ablation B0/E1/E2 |
| H5 | When an evidence source is removed, the harness plus prompt policy lead to no citations of the missing evidence, an acknowledged limitation, and a more cautious decision. Small models may still fabricate citations, which the validator detects. | D1/D2 diagnostic runs + `analyze_diagnostic.py` |

## Data

**D1 — Leakage-controlled split by duplicate group.** The Kaggle release (`Network_Dataset.csv`, 1.72M Zeek flows, 26 columns) has **no timestamp, run or session ID**, so a run-disjoint split is impossible. Flood tools (hping-style SYN/ACK/UDP floods) emit huge numbers of identical records. Under a random row split, the same vector appears in train and test, and the test measures memorisation. We hash the full model-feature vector and assign each hash to exactly one partition (70/15/15, salted by seed). *Rejected:* random stratified split, which leaks. Source-IP-disjoint split is kept as a stress test only, because the testbed has few attacker IPs and whole classes can vanish from a partition (measured in `split_ablation.json`). *Residual risk:* near-duplicates (vectors that differ in one field) can still straddle partitions. This is acknowledged as a limitation. *Also measured:* `label_conflict_groups`, i.e. identical vectors carrying different labels. This sets an irreducible error floor for any flow-level model.

**D2 — Feature exclusions.** `uid`, `src_ip`, `dst_ip` are identifiers. `src_port` is an ephemeral port chosen by the OS or attack tool. Another public solution on this dataset found `src_port` among the top SHAP features, which is a classic shortcut signal that will not transfer to another network. All four stay visible to `inspect_traffic` (an analyst would see them) but are never model inputs. `attack_category`, `attack_type`, `traffic_type` are labels or label-derived and are excluded everywhere the agent can reach.

**D3 — Classes.** All six coarse categories (benign, dos, ddos, probe, web, bruteforce) are kept. This exceeds the "≥3 attacks" requirement and deliberately keeps the hard DoS/DDoS pair (H2), instead of merging it to inflate scores.

**D4 — Zeek `history` parsed into flags.** Label-encoding 3.8k arbitrary strings gives a feature with no ordinal meaning and unreadable explanations. We parse documented letters (S, h, A, D, F, R… with originator/responder case) into binary features plus history length. SHAP outputs then read as "responder never sent SYN-ACK", which maps directly to RFC 4987.

**D5 — Missing values.** Zeek writes `-` for unset fields (e.g. duration of single-packet flows). We store NaN plus explicit missing indicators. LightGBM learns a direction for missing values, and "duration unset" stays visible in explanations. *Rejected:* filling with 0, which conflates "zero seconds" with "never measured".

**D7 — Imbalance.** Class-weighted loss (`balanced`) plus a documented per-class training cap of 150k rows, for CPU time. *Rejected:* SMOTE. Interpolating between flood records fabricates flows that never occurred, and on duplicate-heavy data it mostly re-weights anyway. Validation and test are never resampled.

**D9 — Benign reference.** Percentiles (p01…p99), mean/std and categorical frequencies, computed from **train-split benign flows only**. The traffic tool reports a value's position relative to this reference (e.g. `>p99`). Percentiles are used rather than z-scores because flow features are heavy-tailed.

## Detector

**D6 — LightGBM.** Gradient-boosted trees are the strongest family on tabular flow features with mixed scales, NaNs and categoricals. LightGBM trains in minutes on a laptop CPU, the model is a few MB, and inference is sub-millisecond. Native `pred_contrib` gives **exact TreeSHAP** attributions with no sampling approximation. *Rejected:* Random Forest (similar accuracy, larger model, slower TreeSHAP); small MLP (needs scaling and imputation, and only approximate explanations); XGBoost (equivalent; LightGBM chosen for native categorical handling). Early stopping on the validation split. Hyperparameters were not tuned on test.

## Agent

**D13 — Custom harness instead of a framework.** The assessment centres on provenance. Owning a small loop (~250 lines) guarantees every LLM call, tool call, failure, retry, cache hit and budget event is logged by our code at the moment it happens. There are no hidden framework retries or prompt rewriting. *Rejected:* LangGraph/LangChain (opaque callbacks, heavier dependencies); native Ollama tool-calling (inconsistent on 1.5B models). We use **JSON-schema-constrained decoding** (Ollama `format`) for one action per turn, a ReAct-style loop (Yao et al., ICLR 2023).

**D14 — Budgets and failure policy.**

| Limit | Value | Behaviour when hit |
|---|---|---|
| tool calls | 10 | further calls rejected → agent told to finish |
| LLM calls | 12 | at 1 remaining, "finish now" notice; at 0, harness fallback assessment = `insufficient_evidence` |
| total tokens | 24k | notice below 2.5k remaining; stop at 0 |
| wall time | 300 s | stop; fallback |
| retries per tool | 1 | after 2 failures the tool is marked *unavailable* and the investigation becomes **incomplete** |

Invalid tool names or arguments are recorded as `invalid_input` calls. Unexpected crashes are recorded as `error`. The `finish` action is **rejected** while a required tool has no successful call (unless that tool is unavailable). Identical repeated calls are served from a per-investigation cache and **marked** `cached=true` with the origin call ID.

**D8 — Peer context.** Without timestamps, the "traffic window" is the set of held-out flows sharing `(dst_ip, dst_port, proto)`. It reports fan-in (distinct sources) and state mix. It is label-free, but it pools all traffic to that service, so it is weak evidence. The prompt says so explicitly.

**D10 — Knowledge retrieval.** BM25 over 26 hand-curated passages, each paraphrased from an authoritative source: MITRE ATT&CK T1498.001/T1499/T1499.002/T1046/T1595.001/T1110.001/T1190, Zeek Conn::Info, RFC 4987, Nmap, OWASP, NIST SP 800-61r3, and the dataset papers. Lexical retrieval matches exact protocol tokens (S0, REJ, slowloris, ssh), is deterministic, and needs no embedding model or energy. *Rejected:* dense embeddings (an extra model, nondeterminism, no gain at 26 passages).

**D11 — Models.** Baseline `qwen2.5:7b-instruct` and efficient `qwen2.5:1.5b-instruct`, both **Apache-2.0**, GGUF Q4_K_M via Ollama, temperature 0 and fixed seed. *Rejected:* `qwen2.5:3b` (Qwen Research Licence, restrictive); Llama 3.2 (custom community licence). No fine-tuning: the task is evidence-following, not domain knowledge, and fine-tuning on our own traces would leak the evaluation design.

## Evidence and validation

**D15 — Evidence IDs and validation.** Evidence ID `E<call>.<k>`. Results are saved per call with SHA-256 in the trace. The validator re-loads only results referenced by `ok` tool calls. Its checks:

- required-tool completion;
- reference resolution;
- type consistency (a knowledge claim must cite a passage);
- value and SHAP-direction fidelity;
- passage IDs actually retrieved in this investigation;
- numbers in the claim text present in the cited evidence;
- weak-evidence policy compliance.

The **unsupported-claim rate** is the share of findings that fail any of these. This proves traceability and internal consistency, not truth. A manual audit (docs/AUDIT.md) covers semantic support.

**D16 — Counting undecided cases.** `insufficient_evidence` counts as an abstention. *Strict* metrics count it as an error. *Selective* metrics are reported with coverage. The FPR is the share of benign cases called attack, with abstentions on benign reported separately.

**D12 — Case set.** 24 held-out cases from the test split: 2 confidently correct per class, plus 12 difficult cases (benign false positives, attacks missed as benign, DoS/DDoS confusions, other misclassifications, low-margin correct predictions). The agent sees opaque case IDs only. Selection reasons and labels are in an evaluator-only file.

## Efficiency

**D17 — Efficiency design and measurement boundary.** A 3-arm ablation isolates two changes: **B0** (7B, verbose outputs) → **E1** (7B, compact outputs) → **E2** (1.5B, compact). All arms use the same cases, hardware and evidence requirements, with 3 repeats. The investigation boundary covers the harness process (tool compute and retrieval included) and the Ollama processes. Setup, data preparation and training are reported separately. Warm-up (model load, detector load) is excluded and recorded. Energy is reported two ways:

1. CodeCarbon. It is *measured* via powermetrics when run with sudo on macOS, otherwise *modelled* from TDP; the mode is logged.
2. A CPU-seconds × W/core model, comparable across arms on one machine.

Fewer tokens alone are not claimed as an energy saving.

**D18 — Context management without an LLM summariser (v1.5).** Measured prompt sizes: 7B calls peaked at about 7,300 tokens (window 8,192); 38% of dev_v13 calls exceeded 4,096. Ollama (`server/prompt.go`) keeps system messages and the newest message and silently drops the oldest others, which would remove the case and the earliest evidence. Decisions: (1) `num_ctx` 8,192 for every arm, including E2 (was 4,096); (2) before each call the harness estimates the prompt from the last measured tokens-per-character ratio and, only if prompt + 1,000-token reply reserve would not fit, replaces the oldest observations with a deterministic digest (evidence IDs plus the start of each item), logged as `context_masked`. *Rejected:* LLM summarisation. It adds a model call (cost, latency, energy: the quantities Part 4 measures), and a small model rewording tool output can change values or IDs, breaking the evidence chain the validator checks. Observation masking matched LLM summarisation at lower cost in Lindenbauer et al., "The Complexity Trap" (NeurIPS 2025 DL4C workshop), on coding agents; we cite it as supporting, not proof for this domain. Prompt caching needs no code: llama.cpp reuses the shared prefix of an append-only conversation while the model stays loaded; per-call prefill and decode times are logged to show it. Masking rewrites history and invalidates that cache, another reason it only triggers near the limit.

**D19 — Decoding safety (v1.5).** dev_v14 case DEV-8E6B22 lost three calls (about 3 minutes) to a greedy repetition loop inside a passage-ID string, which the unbounded regex allowed. Decisions: the final-answer schema is rebuilt every call with *enums* of the evidence IDs and passage IDs that exist in this investigation (bounded patterns before any exist); free-text fields have `maxLength`, lists `maxItems`. A reply cut off at the token limit (`done_reason = "length"`) is logged, not added to the conversation, and re-requested once; a second cut-off stops the investigation (`repeated_truncated_output`) and the harness fallback escalates to a human. The enum also makes citing a non-existent ID impossible, which removes a class of pre-check repairs.

**D20 — Evidence map and benign consistency (v1.5).** In dev_v14, 10 of 12 first answers were rejected by the structural pre-check (missing a finding type, or citing the wrong tool's evidence), each costing a full extra call. Once all required tools have returned, the harness appends a short evidence map (IDs grouped by finding type, with passage IDs). The symmetric consistency check gains its missing case: abstaining, or calling an attack, while the detector is confident the flow is benign must cite a benign-comparison field flagged rare or outside the benign p01–p99 range.
