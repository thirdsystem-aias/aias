#!/bin/zsh
# Step 2: lock check and every test suite of the chain (synthetic data, temp dirs only)
cd "$(dirname "$0")/../.."
export PYTHONDONTWRITEBYTECODE=1 AIAS_ROOT=$PWD
PY=~/aias/venv/bin/python
tm() { local n=$1; shift; local s=$(date +%s); "$@" > /tmp/reh_$n.log 2>&1; local rc=$?; echo "$n rc=$rc time=$(( $(date +%s)-s ))s :: $(tail -3 /tmp/reh_$n.log | tr '\n' ' ' | cut -c1-200)"; }
tm verify_lock python3 -I osf/aias_6_0_preview/scripts/score_aias_6_0_preview.py --verify-lock
tm scorer_tests python3 -I osf/aias_6_0_preview/scripts/tests/test_score_aias_6_0_preview.py
tm paper_tests python3 papers/aias_6_0_preview/tests/test_fill_paper_aias6.py
tm token_tests python3 papers/aias_6_0_preview/tests/test_tokens_aias6.py
tm report_tests $PY -m unittest reports.tests.test_build_report_aias6_preview reports.tests.test_ts_layout reports.tests.test_report_code
echo ALLDONE
