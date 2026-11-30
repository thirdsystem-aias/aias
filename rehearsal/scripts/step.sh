#!/bin/zsh
# usage: step.sh NAME CMD...   runs CMD in the rehearsal worktree, logs wall time to times.tsv and output to logs/NAME.log
R=/Users/pablou/aias/_worktrees/_runner_tmp/r1129_laneC
mkdir -p $R/logs
name=$1; shift
cd /Users/pablou/aias/_worktrees/rehearsal-aias-3.0 || exit 9
t0=$(python3 -c 'import time;print(time.time())')
"$@" > $R/logs/$name.log 2>&1
rc=$?
t1=$(python3 -c 'import time;print(time.time())')
dt=$(python3 -c "print(round($t1-$t0,1))")
echo "$name\t$rc\t${dt}s\t$(date '+%H:%M:%S')" >> $R/times.tsv
echo "$name rc=$rc ${dt}s"
tail -25 $R/logs/$name.log
