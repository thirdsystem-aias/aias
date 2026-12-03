#!/bin/zsh
# AIAS 4.0 rehearsal, steps 2-6 on one scorer run: data lock -> charts -> paper -> report -> site content.
# usage: chain_aias4.sh CASE_DIR SCRATCH_REPO TAG     (SYNTHETIC only; every output outside the repository)
set -u
W=${AIAS4_TREE:-${0:A:h:h:h}}     # the worktree this script lives in (aias-4.0-ready: no longer rehearsal-aias-4.0)
D=$1; R=$2; TAG=$3
PY=~/aias/venv/bin/python
export PYTHONDONTWRITEBYTECODE=1
TIMES=${AIAS4_TIMES:-$D/times.tsv}
PHOTO="$HOME/aias/Try system book/photo_library_ai/selected/print/AIAS-4.0-concrete-terraces.png"
mkdir -p $D/logs
step() {  # name, command...
  local name=$1; shift
  local t0=$(date +%s.%N)
  "$@" > $D/logs/$name.log 2>&1
  local rc=$?
  local t1=$(date +%s.%N)
  printf "%s\t%s\t%.1fs\t%s\n" "${TAG}_$name" $rc $(( t1 - t0 )) $(date +%H:%M:%S) >> $TIMES
  echo "$name rc=$rc $(( t1 - t0 ))s"; tail -3 $D/logs/$name.log
  return $rc
}
cd $W
SHA0=$(shasum -a 256 "$PHOTO" | cut -c1-16)
V=$D/aias_4_0_values_SYNTHETIC.json
rm -f $V
step 1_datalock $PY papers/aias_4_0/datalock_aias4.py --root $R --synthetic --out $V --fig-dir $D/figs \
  --facts $D/facts1_SYNTHETIC.json || exit 1
step 2_charts $PY scripts/build_charts_aias4.py --values $V --root $R --out $D/figs || exit 1
step 3_paper $PY papers/aias_4_0/build_aias4.py --mode final --part grounding --values $V --out $D/paper --synthetic --pdf || exit 1
step 4_report env AIAS_ROOT=$W $PY reports/build_report_aias4.py --mode final --values $V --charts $D/figs/report \
  --out-dir $D/report --synthetic || exit 1
SHA1=$(shasum -a 256 "$PHOTO" | cut -c1-16)
echo "photo library print file AIAS-4.0-concrete-terraces.png sha256 before $SHA0 after $SHA1"
[ "$SHA0" = "$SHA1" ] || { echo "PHOTO CHANGED"; exit 9; }
