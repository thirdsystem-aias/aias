#!/bin/zsh
# AIAS 5.0 rehearsal: stand-in scorer -> data lock -> charts -> paper -> report -> page counts, for one case.
# usage: chain_aias5.sh CASE OUT_DIR TAG [scorer args...]   (SYNTHETIC only; every output outside the repository)
set -u
W=/Users/pablou/aias/_worktrees/rehearsal-aias-5.0
CASE=$1; D=$2; TAG=$3; shift 3
T6=${T6:-}   # optional: v45-schema t6 verdicts (rehearse_t6_confirmation.py)
PY=~/aias/venv/bin/python
export PYTHONDONTWRITEBYTECODE=1
TIMES=$W/rehearsal/times_aias5.tsv
PHOTO="$HOME/aias/Try system book/photo_library_ai/selected/print/AIAS-5.0-round-atrium.png"
mkdir -p $D/logs
step() {  # name, command...
  local name=$1; shift
  local t0=$(date +%s.%N)
  "$@" > $D/logs/$name.log 2>&1
  local rc=$?
  local t1=$(date +%s.%N)
  printf "%s\t%s\t%.1fs\t%s\n" "${TAG}_$name" $rc $(( t1 - t0 )) $(date +%H:%M:%S) >> $TIMES
  echo "$name rc=$rc $(( t1 - t0 ))s"; tail -2 $D/logs/$name.log
  return $rc
}
cd $W
SHA0=$(shasum -a 256 "$PHOTO" | cut -c1-16)
V=$D/values_SYNTHETIC.json
rm -f $V
step 0_scorer $PY rehearsal/scripts/rehearse_scorer_aias5.py $CASE $D "$@" || exit 1
step 1_datalock $PY papers/aias_5_0/datalock_aias5.py --outputs $D/outputs --facts rehearsal/facts1_aias5_SYNTHETIC.json \
  --out $V --fig-dir $D/figs --synthetic ${T6:+--t6} ${T6:+$T6} || exit $?
step 2_charts $PY scripts/build_charts_aias5.py --values $V --outputs $D/outputs --out $D/figs || exit 1
step 3_paper $PY papers/aias_5_0/build_aias5.py --mode final --values $V --out $D/paper --synthetic --pdf || exit 1
step 4_report env AIAS_ROOT=$W $PY reports/build_report_aias5.py --mode final --values $V --charts $D/figs/report \
  --out-dir $D/report --synthetic || exit 1
step 5_site $PY papers/aias_5_0/site_aias5.py --values $V --paper-dir $D/paper --report-dir $D/report --out-dir $D/site \
  --synthetic || exit 1
PP=$($PY -c "import json,sys; v=json.load(open(sys.argv[1]))[\"values\"]; print(v[\"PAPER_PAGES\"], v[\"REPORT_PAGES\"])" $V)
SHA1=$(shasum -a 256 "$PHOTO" | cut -c1-16)
echo "pages (paper report): $PP; photo print file sha256 before $SHA0 after $SHA1"
[ "$SHA0" = "$SHA1" ] || { echo "PHOTO CHANGED"; exit 9; }
