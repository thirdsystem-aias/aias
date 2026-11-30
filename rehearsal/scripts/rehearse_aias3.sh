#!/bin/zsh
# AIAS 3.0 ship-chain rehearsal (research repo half), scenario $1 = A_distinct | B_partly | C_not_distinct.
# SYNTHETIC Preview input; every output outside the repository; nothing published.
SC=${1:-A_distinct}
R=/Users/pablou/aias/_worktrees/_runner_tmp/r1129_laneC
S=$R/step.sh
O=$R/rehearsal_$SC
PY=/Users/pablou/aias/venv/bin/python
WT=/Users/pablou/aias/_worktrees/rehearsal-aias-3.0
rm -rf $O; mkdir -p $O
$S ${SC}_0_tests env PYTHONDONTWRITEBYTECODE=1 $PY papers/aias_3_0/tests/test_tokens_aias3.py
$S ${SC}_1_values $PY papers/aias_3_0/values_aias3.py --out $O/aias_3_0_values_prelock_check.json
$S ${SC}_2_datalock $PY papers/aias_3_0/datalock_aias3.py --preview-file $R/synth/preview/results_aias_6_0_preview_SYNTHETIC_$SC.json --synthetic --out $O/aias_3_0_values_SYNTHETIC.json
$S ${SC}_3_paper $PY papers/aias_3_0/build_aias3.py --mode final --values $O/aias_3_0_values_SYNTHETIC.json --synthetic --out $O/paper --pdf
TS_LIBRARY_DIR=$R/lib AIAS_ROOT=$WT $S ${SC}_4_report $PY reports/build_report_aias3.py --mode final --synthetic --values $O/aias_3_0_values_SYNTHETIC.json --out-dir $O/report
$S ${SC}_5_facts_site $PY papers/aias_3_0/site_aias3.py --values $O/aias_3_0_values_SYNTHETIC.json --paper-dir $O/paper --report-dir $O/report --out-dir $O/site --synthetic
cd $WT && git status --short > $O/git_status_after.txt
echo CHAIN_DONE $SC
