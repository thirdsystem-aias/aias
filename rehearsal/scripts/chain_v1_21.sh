#!/bin/zsh
# chain_v1_21.sh - SYNTHETIC rehearsal chain for v1.21 (stub judge, no API key in the environment, no network).
# Usage: rehearsal/scripts/chain_v1_21.sh OUTROOT DRAWS
# Cases: A separable + synthetic student labels (agree); B tracks, no labels (Paper B on hold);
#        C judge_fail (Stage J must halt); D separable + noisy student labels (Paper B INCONCLUSIVE).
# Then the paper path (fill + build + watermark) for A and B.
set -u
OUT=$1; DRAWS=${2:-10000}
REPO=${0:A:h:h:h}
PY=~/aias/venv/bin/python
TIMES=$REPO/rehearsal/times.tsv
[[ -f $TIMES ]] || print -r -- $'step\trc\tsecs\tclock' > $TIMES
step() {   # step NAME cmd...
  local name=$1; shift
  local t0=$SECONDS
  env -u ANTHROPIC_API_KEY -u OPENAI_API_KEY -u GOOGLE_API_KEY -u GEMINI_API_KEY PYTHONDONTWRITEBYTECODE=1 "$@" \
    > $OUT/$name.log 2>&1
  local rc=$?
  print -r -- "$name"$'\t'"$rc"$'\t'"$((SECONDS - t0))"$'\t'"$(date +%H:%M:%S)" >> $TIMES
  print -r -- "$name rc=$rc $((SECONDS - t0))s"
}
mkdir -p $OUT
cd $REPO
step A_rehearse $PY rehearsal/scripts/rehearse_v1_21.py separable $OUT/A --draws $DRAWS --labels agree
step B_rehearse $PY rehearsal/scripts/rehearse_v1_21.py tracks $OUT/B --draws $DRAWS --labels none
step C_rehearse $PY rehearsal/scripts/rehearse_v1_21.py judge_fail $OUT/C --draws $DRAWS --labels none
step D_rehearse $PY rehearsal/scripts/rehearse_v1_21.py separable $OUT/D --draws $DRAWS --labels noisy
for c in A B D; do
  [[ -f $OUT/$c/scored/v1_21_verdicts.json ]] || continue
  step ${c}_fill $PY papers/v1_21/fill_paper_v1_21.py --run-dir $OUT/$c --out $OUT/$c/paper/v1_21_paper_draft.md
  step ${c}_build $PY scripts/build_paper_v1_21.py --source $OUT/$c/paper/v1_21_paper_draft.md \
      --output $OUT/$c/paper/v1_21_paper_SYNTHETIC.pdf --watermark "SYNTHETIC REHEARSAL - NOT RESULTS"
done
