#!/bin/zsh
# AIAS 5.0 rehearsal, website steps on a LOCAL rehearsal branch (never pushed, never main), from one chain_aias5.sh case.
# usage: site_steps_aias5.sh SITE_WORKTREE CASE_DIR PART5 FOUND_LINE      (PART5 = sentiment | grounding | none)
set -u
S=$1; D=$2; PART=$3; FOUND=$4
R=/Users/pablou/aias/_worktrees/rehearsal-aias-5.0
PY=~/aias/venv/bin/python
export PATH=~/aias/_worktrees/_node/node-v24.11.0-darwin-arm64/bin:$PATH
export PYTHONDONTWRITEBYTECODE=1
TIMES=$R/rehearsal/times_aias5.tsv
step() { local n=$1; shift; local t0=$(date +%s.%N); "$@" > $D/logs/site_$n.log 2>&1; local rc=$?; local t1=$(date +%s.%N)
  printf "%s\t%s\t%.1fs\t%s\n" "site_$n" $rc $(( t1 - t0 )) $(date +%H:%M:%S) >> $TIMES; echo "site_$n rc=$rc"; tail -2 $D/logs/site_$n.log; return $rc; }
cd $S
[ "$(git branch --show-current)" = "rehearsal-site-aias-5.0" ] || { echo "REFUSED: wrong branch"; exit 9; }
git checkout -q -- . && git clean -q -fd public/files content boards scripts tests
step 0_facts $PY $R/papers/aias_5_0/site_aias5.py --values $D/values_SYNTHETIC.json --paper-dir $D/paper \
  --report-dir $D/report --out-dir $D/site --synthetic --found "$FOUND" || exit 1
step 1_wire python3 $R/rehearsal/scripts/wire_site_aias5.py $S $D/site/aias-5-0.filled.json \
  $D/paper/aias_5_0_release_paper.pdf "$(ls $D/report/SYNTHETIC_*.pdf)" $PART || exit 1
# REHEARSAL ONLY: the Methodology timeline has month names without a year (Apr..Nov 2026); a 2027 paper stops
# methodology_data.py. 1e0cdfd adds Dec; this adds Jan-Mar 2027 and widens the two grids. Needs a real fix (see RUNBOOK).
python3 - <<'EOF'
from pathlib import Path
p = Path("scripts/methodology_data.py"); s = p.read_text()
s = s.replace("MONTHS = ['Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov']", "MONTHS = ['Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec', 'Jan', 'Feb', 'Mar']")
s = s.replace("'Nov': 'November'}", "'Nov': 'November', 'Dec': 'December', 'Jan': 'January', 'Feb': 'February', 'Mar': 'March'}")
p.write_text(s)
b = Path("boards/Methodology.dc.html"); b.write_text(b.read_text().replace("repeat(8,", "repeat(12,"))
EOF
step 2_meth python3 scripts/methodology_data.py
step 3_boards npm run boards
step 4_abstracts python3 scripts/abstracts.py || exit 1
step 5_keep python3 $R/rehearsal/scripts/keep_abstract_aias5.py $S || exit 1
step 6_meth python3 scripts/methodology_data.py || exit 1
step 7_boards npm run boards || exit 1
step 8_fixtures python3 $R/rehearsal/scripts/site_fixtures_aias5.py $S $PART || exit 1
cp ~/aias/_worktrees/rehearsal-site-aias-4.0/playwright.rehearsal.config.ts $S/
git status --short | wc -l
