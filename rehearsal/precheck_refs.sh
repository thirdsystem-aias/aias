#!/bin/zsh
# REHEARSAL / real-day pre-check (read only): for each component ref the Preview's --run will name, is the scorer blob
# the one pinned in the anchor, and are the files the Preview reads present? Reads no score.
#   zsh rehearsal/precheck_refs.sh [V114_REF] [V112_REF] [V113_REF]     (defaults: origin branch heads)
cd /Users/pablou/aias && git fetch -q origin
V114=${1:-origin/v1.14}; V112=${2:-origin/v1.12}; V113=${3:-origin/v1.13}
blob() { git rev-parse -q --verify "$1:$2" 2>/dev/null || echo MISSING; }
chk() { local n=$1 ref=$2 rel=$3 pin=$4; local b=$(blob $ref $rel)
  if [[ $b == $pin* ]]; then echo "ok    $n scorer $ref:$rel = ${b:0:12}"; else echo "DIFF  $n scorer $ref:$rel = ${b:0:12} (pinned ${pin:0:12})"; fi; }
chk v0.42 v0.42-scoring-locked osf/v42/scripts/score_v0_42.py 934f09ae69300cb13bdde56c7964b7b2cc7700b9
chk v1.14 $V114 scripts/score_v1_14.py 7aeb18316a23c699a0a6a4358e52ab09f9546ca9
chk v1.12 $V112 osf/methodology/v1_12/scripts/score_v1_12.py 11cded95437fd2ed30c1cdf1120b23a5a3cebe2d
chk v1.13 $V113 osf/methodology/v1_13/scripts/score_v1_13.py 7ac062d998fb7f3c3c38d8138af7bab041b2ab58
for spec in "$V114:osf/methodology/v1_14/outputs/stage1/stage1_v1_14.json" "$V114:osf/methodology/v1_14/outputs/stage2/stage2_v1_14.json" \
            "$V112:osf/methodology/v1_12/v112_verdicts.json" "$V112:osf/methodology/v1_12/v112_unit_table.csv" \
            "$V113:osf/methodology/v1_13/v1_13_verdicts.json" "aias-2-0-data-locked:osf/aias_2_0/aias_2_0_profiles.csv"; do
  git cat-file -e "$spec" 2>/dev/null && echo "ok    present $spec" || echo "MISS  $spec"
done
for r in $V114 $V112 $V113; do echo "ref $r = $(git rev-parse --short $r) ($(git log -1 --format=%cI $r))"; done
git tag -l "v0.45-acquisition-locked" | grep -q . && echo "ok    t5 tag v0.45-acquisition-locked exists" || echo "WAIT  t5 tag v0.45-acquisition-locked does not exist yet"
git tag -l "aias-6-0-preview-data-locked" | grep -q . && echo "NOTE  aias-6-0-preview-data-locked already exists" || echo "ok    no data-lock tag yet"
