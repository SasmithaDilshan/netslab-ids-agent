#!/usr/bin/env bash
# End-to-end reproduction. Prereqs: data/raw/Network_Dataset.csv, `ollama serve`, models pulled.
set -euo pipefail
cd "$(dirname "$0")"
PY=${PY:-python3}
REPEATS=${REPEATS:-3}

echo "== 1. data preparation ==";        $PY scripts/prepare_data.py
echo "== 2. detector training/eval ==";  $PY scripts/train_detector.py
echo "== 2b. split ablation (H1; retrains 3x, restores default) =="; $PY scripts/split_ablation.py
echo "== 3. held-out case selection =="; $PY scripts/select_cases.py
echo "== 4. tests ==";                   $PY -m pytest -q tests/
echo "== 5. agent evaluation (efficiency arms, same cases, same hardware) =="
$PY scripts/run_eval.py --run-name B0_baseline  --repeats "$REPEATS"
$PY scripts/run_eval.py --run-name E1_compact   --repeats "$REPEATS" --set agent.tool_output=compact
$PY scripts/run_eval.py --run-name E2_efficient --repeats "$REPEATS" --config configs/efficient.yaml
echo "== 6. diagnostic: evidence removal (labelled separately) =="
$PY scripts/run_eval.py --run-name D1_no_knowledge   --disable-tool retrieve_knowledge
$PY scripts/run_eval.py --run-name D2_no_explanation --disable-tool explain_prediction
$PY scripts/analyze_diagnostic.py --standard B0_baseline --diagnostic D1_no_knowledge   --removed retrieve_knowledge
$PY scripts/analyze_diagnostic.py --standard B0_baseline --diagnostic D2_no_explanation --removed explain_prediction
echo "== 7. comparison + audit sheets =="
$PY scripts/compare_runs.py B0_baseline E1_compact E2_efficient D1_no_knowledge D2_no_explanation
$PY scripts/audit_sheet.py --run B0_baseline
$PY scripts/audit_sheet.py --run E2_efficient
echo "done. See artifacts/ and runs/."
