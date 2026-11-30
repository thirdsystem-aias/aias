#!/bin/zsh
# REHEARSAL ONLY -- SYNTHETIC DATA, NOT RESULTS. AIAS 6.0 Preview ship chain after the scorer's outputs:
# paper charts -> paper fill -> paper PDF -> report charts -> report PDF -> page PNGs -> site page values.
#   zsh rehearsal/run_rehearsal_chain.sh <OUTPUTS dir (scorer outputs)> <BUILD dir (outside the repo)>
# Real day: the same commands without --synthetic/--watermark, with OUTPUTS=osf/aias_6_0_preview/outputs and the
# real cover photo (see rehearsal/RUNBOOK_preview_6.0.md).
set -u
WT=$(cd "$(dirname "$0")/.." && pwd); cd "$WT"
O=$1; B=$2; W="SYNTHETIC TEST — NOT RESULTS"
case "$B" in "$WT"*) echo "REFUSED: $B is inside the repository"; exit 2;; esac
mkdir -p "$B"; export PYTHONDONTWRITEBYTECODE=1 AIAS_ROOT=$WT
PY=~/aias/venv/bin/python
T0=$(date +%s)
step() { local n=$1; shift; local s=$(date +%s); "$@" > "$B/$n.log" 2>&1; local rc=$?
  echo "STEP $n rc=$rc time=$(( $(date +%s)-s ))s :: $(grep -vE '^\s*$' "$B/$n.log" | tail -2 | tr '\n' ' ' | cut -c1-220)"; }
step a_paper_charts python3 scripts/build_charts_aias6.py --outputs "$O" --out "$B/figs" --watermark "$W"
step b_paper_fill python3 papers/aias_6_0_preview/fill_paper_aias6.py --synthetic --outputs "$O" --fig-dir "$B/figs" \
     --out "$B/paper/aias_6_0_preview_paper_draft.md"
step c_paper_pdf python3 scripts/build_paper_aias6.py --source "$B/paper/aias_6_0_preview_paper_draft.md" \
     --output "$B/paper/aias_6_0_preview_paper.pdf" --watermark "$W"
step d_report_charts $PY scripts/build_charts_aias6_report.py --outputs "$O" --out "$B/report_charts" --watermark "$W"
step e_report_pdf $PY reports/build_report_aias6_preview.py --synthetic --outputs "$O" --charts "$B/report_charts" --out-dir "$B/report"
step f_pngs zsh -c "mkdir -p '$B/png/paper' '$B/png/report'; pdftoppm -r 80 -png '$B/paper/aias_6_0_preview_paper.pdf' '$B/png/paper/p'; for f in '$B'/report/*.pdf; do pdftoppm -r 80 -png \"\$f\" '$B/png/report/p'; done; ls '$B/png/paper' '$B/png/report' | wc -l"
echo "pages paper: $(pdfinfo "$B/paper/aias_6_0_preview_paper.pdf" 2>/dev/null | awk '/^Pages/{print $2}')"
for f in "$B"/report/*.pdf; do echo "pages report $(basename $f): $(pdfinfo "$f" | awk '/^Pages/{print $2}')"; done
echo "TOTAL_chain=$(( $(date +%s)-T0 ))s"
echo "tracked files changed: $(git status --porcelain --untracked-files=no | wc -l | tr -d ' ')"
