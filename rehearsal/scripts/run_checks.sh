#!/bin/zsh
# usage: run_checks.sh TAG  -> site_checks.sh on the rehearsal site worktree, timed
R=/Users/pablou/aias/_worktrees/_runner_tmp/r1129_laneC
export PW_CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
t=$(date +%s)
zsh /Users/pablou/aias/_worktrees/_runner_tmp/r1129b/site_checks.sh /Users/pablou/aias/_worktrees/rehearsal-site-aias-3.0 $R/logs/checks_$1.log
echo "site_checks_$1\t$(tr '\n' ' ' < $R/logs/checks_$1.log)\t$(( $(date +%s)-t ))s\t$(date +%H:%M:%S)" >> $R/times.tsv
echo CHECKS_DONE >> $R/logs/checks_$1.log
