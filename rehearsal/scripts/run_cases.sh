#!/bin/zsh
# SYNTHETIC REHEARSAL: score cases A-E at the pre-registered 10,000 draws; times appended to rehearsal/times.tsv.
# usage: zsh rehearsal/scripts/run_cases.sh OUTROOT [CASES...]
set -e
WT=${0:A:h:h:h}
OUT=$1; shift
CASES=(A B C D E)
if (( $# )); then CASES=($@); fi
cd $WT
for c in $CASES; do
  rm -rf $OUT/case$c
  S=$(date +%H:%M:%S)
  PYTHONDONTWRITEBYTECODE=1 python3 rehearsal/scripts/rehearse_t5.py $c $OUT/case$c > $OUT/logs/case$c.log 2>&1
  printf "score case $c (10,000 draws, S-Q included)\t$S\t$(date +%H:%M:%S)\tsynthetic\n" >> rehearsal/times.tsv
done
echo DONE > $OUT/logs/cases.done
