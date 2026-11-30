#!/bin/zsh
R=/Users/pablou/aias/_worktrees/_runner_tmp/r1129_laneC
export PATH=/Users/pablou/aias/_worktrees/_node/node-v24.11.0-darwin-arm64/bin:$PATH
export PW_CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
cd /Users/pablou/aias/_worktrees/rehearsal-site-aias-3.0
mkdir -p $R/shots
node scripts/serve.mjs out 4391 > $R/logs/serve.log 2>&1 &
SP=$!
sleep 2
t=$(date +%s)
node rehearsal_shots.mjs $R/shots > $R/logs/shots.log 2>&1
echo "shots\t$?\t$(( $(date +%s)-t ))s\t$(date +%H:%M:%S)" >> $R/times.tsv
kill $SP
cat $R/logs/shots.log
