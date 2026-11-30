#!/bin/zsh
# SYNTHETIC REHEARSAL: scored case -> figures -> filled paper -> paper PDF -> brief PDF -> page PNGs.
# usage: zsh rehearsal/scripts/chain_t5.sh CASEDIR      (CASEDIR written by rehearse_t5.py)
set -e
WT=${0:A:h:h:h}
D=${1:A}
cd $WT
export PYTHONDONTWRITEBYTECODE=1
# BUDGET_EVENTS: on the day, the guard's pauses and stops copied in words from the collection log ([] if none)
EV='[]'
if grep -q '"budget stop' $D/CASE.json 2>/dev/null; then
  EV='["a projection pause after search-on run 1 was not approved, so collection stopped there (SYNTHETIC)"]'
fi
cat > $D/SYNTHETIC_facts.json <<EOF
{"MONTH": "December 2026",
 "DEPOSIT": "ec6wh/v45",
 "G2": "The acquisition code equalled the code t₄ ran (G2: the locked unit tests re-run on the scoring day; SYNTHETIC REHEARSAL, no re-run made).",
 "DEVIATIONS": [],
 "BUDGET_EVENTS": $EV}
EOF
T0=$(date +%H:%M:%S)
python3 scripts/build_charts_v45.py --verdicts $D/_score/v45_verdicts.json --table $D/_score/v45_unit_table.csv --out $D/figs --synthetic
T1=$(date +%H:%M:%S)
python3 papers/v0_45/fill_paper_v0_45.py --synthetic --verdicts $D/_score/v45_verdicts.json --sq-dir $D/sq \
  --j1 $D/extras/SYNTHETIC_j1.json --facts $D/SYNTHETIC_facts.json --fig-dir $D/figs --out $D/paper/v0_45_paper_draft_SYNTHETIC.md
T2=$(date +%H:%M:%S)
python3 scripts/build_paper_v0_45.py --source $D/paper/v0_45_paper_draft_SYNTHETIC.md \
  --output $D/paper/v0_45_paper_SYNTHETIC.pdf --watermark "SYNTHETIC REHEARSAL - NOT RESULTS"
T3=$(date +%H:%M:%S)
if [[ -f reports/build_brief_v0_45.py ]]; then
  AIAS_ROOT=$PWD python3 reports/build_brief_v0_45.py --synthetic --verdicts $D/_score/v45_verdicts.json \
    --sq-dir $D/sq --chart $D/figs/brief_fig_01.pdf --out-dir $D/brief
fi
T4=$(date +%H:%M:%S)
rm -rf $D/pages && mkdir -p $D/pages
pdftoppm -r 60 -png $D/paper/v0_45_paper_SYNTHETIC.pdf $D/pages/paper
for f in $D/brief/*.pdf(N); do pdftoppm -r 70 -png $f $D/pages/brief; done
T5=$(date +%H:%M:%S)
C=${D:t}
printf "$C charts\t$T0\t$T1\tsynthetic\n$C fill paper\t$T1\t$T2\tsynthetic\n$C paper PDF\t$T2\t$T3\tsynthetic\n$C brief PDF\t$T3\t$T4\tsynthetic\n$C page PNGs\t$T4\t$T5\tsynthetic\n" >> rehearsal/times.tsv
ls $D/pages
