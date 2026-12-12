#!/usr/bin/env bash
# Overnight agent evaluation ONLY (steps 4-7 of run_all.sh). Uses the existing detector, data and the frozen
# 24 test cases (artifacts/eval_cases.json, re-drawn without the 4 pilot-inspected records). Does NOT retrain
# or re-select cases. Prereqs: `ollama serve` running, both models pulled.
# Usage:  caffeinate -i ./run_agent_eval.sh            (modelled energy)
#         sudo -E caffeinate -i ./run_agent_eval.sh    (measured energy via powermetrics)
set -euo pipefail
cd "$(dirname "$0")"
PY=${PY:-python3}
REPEATS=${REPEATS:-3}
grep -q 'PROMPT_VERSION = "v1.5"' src/idsagent/harness/prompts.py || { echo "expected prompt v1.5"; exit 1; }
echo "== 4. tests ==";  $PY -m pytest -q tests/
echo "== 5. efficiency arms (same 24 cases, $REPEATS repeats) =="
$PY scripts/run_eval.py --run-name B0_baseline  --repeats "$REPEATS"
$PY scripts/run_eval.py --run-name E1_compact   --repeats "$REPEATS" --set agent.tool_output=compact
$PY scripts/run_eval.py --run-name E2_efficient --repeats "$REPEATS" --config configs/efficient.yaml
echo "== 6. evidence-removal diagnostic =="
$PY scripts/run_eval.py --run-name D1_no_knowledge   --disable-tool retrieve_knowledge
$PY scripts/run_eval.py --run-name D2_no_explanation --disable-tool explain_prediction
$PY scripts/analyze_diagnostic.py --standard B0_baseline --diagnostic D1_no_knowledge   --removed retrieve_knowledge
$PY scripts/analyze_diagnostic.py --standard B0_baseline --diagnostic D2_no_explanation --removed explain_prediction
echo "== 7. comparison + audit sheets =="
$PY scripts/compare_runs.py B0_baseline E1_compact E2_efficient D1_no_knowledge D2_no_explanation
$PY scripts/audit_sheet.py --run B0_baseline
$PY scripts/audit_sheet.py --run E2_efficient
echo "== done =="
