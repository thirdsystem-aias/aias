#!/bin/zsh
# Website half of the rehearsal (SYNTHETIC PDFs; local branch rehearsal-site-aias-3.0; never main, never pushed).
R=/Users/pablou/aias/_worktrees/_runner_tmp/r1129_laneC
O=$R/rehearsal_A_distinct
W=/Users/pablou/aias/_worktrees/rehearsal-site-aias-3.0
export PATH=/Users/pablou/aias/_worktrees/_node/node-v24.11.0-darwin-arm64/bin:$PATH
lg() { echo "$1\t$2\t$3s\t$(date +%H:%M:%S)" >> $R/times.tsv; }
cd $W || exit 9
t=$(date +%s); python3 $R/wire_site.py $W $O/site/aias-3-0.filled.json $O/paper/aias_3_0_release_paper.pdf $O/report/SYNTHETIC_TS-SY-AIAS3.0-r1_named-in-which-situations.pdf > $R/logs/site_1_wire.log 2>&1; lg site_1_wire $? $(( $(date +%s)-t ))
t=$(date +%s); npm run boards > $R/logs/site_3_boards.log 2>&1; lg site_3_boards $? $(( $(date +%s)-t ))
t=$(date +%s); python3 scripts/abstracts.py > $R/logs/site_4_abstracts.log 2>&1; lg site_4_abstracts $? $(( $(date +%s)-t ))
t=$(date +%s); npm run boards > $R/logs/site_5_boards2.log 2>&1; lg site_5_boards2 $? $(( $(date +%s)-t ))
git status --short > $R/logs/site_status.txt
echo SITE_STEPS_DONE
