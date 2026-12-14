#!/bin/bash
# Consistency recompute: the locked scorers, run four times on the locked data
#   pub   published coding, no change (reproduction check)
#   ties  equal scores in exact arithmetic share a rank
#   apos  typographic apostrophes (U+2019, U+2018) read as a straight one before names are matched
#   both  both changes together
# Nothing else in the code changes. No network, no model calls.
#
#   usage: run_recompute.sh [WORK_DIR]        (default: work/ next to this script)
#   PY     python interpreter (default python3; numpy and scipy are needed)
#
# Inputs are read from this repository with `git archive` at fixed tags and commits (see README.md).
# Only the input folders listed in input_folders.txt are extracted into the working trees.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
REPO="$(git -C "$HERE" rev-parse --show-toplevel)"
PY="${PY:-python3}"
WORK="${1:-${RECOMPUTE_WORK:-$HERE/work}}"
mkdir -p "$WORK"
WORK="$(cd "$WORK" && pwd)"
export RECOMPUTE_WORK="$WORK"
export PYTHONDONTWRITEBYTECODE=1
UB="$("$PY" -c 'import site;print(site.getuserbase())')"

BASE_TAG=aias-2-0-data-locked      # 94f6618
V18_RESULTS=v1.8-results-r1        # 85d2202
V42_SCORER=ffdfd27                 # v0.42 paper r2 (scorer and t4 data)
V45_SQ=47f1748                     # t4 tables coded after the apostrophe re-code (S-Q)

if [ ! -d "$WORK/base" ]; then
    echo "building base tree"
    mkdir -p "$WORK/base"
    # extract only the input folders named in input_folders.txt
    INPUTS=()
    while IFS= read -r line; do
        case "$line" in ''|'#'*) ;; *) INPUTS+=("$line") ;; esac
    done < "$HERE/input_folders.txt"
    git -C "$REPO" archive "$BASE_TAG" -- "${INPUTS[@]}" prereg scripts CLAUDE.md | tar -x -C "$WORK/base"
    git -C "$REPO" archive "$V18_RESULTS" -- osf/methodology/v1_8 scripts/score_v1_8.py prereg/v1_8_consistency_instrument_content.py prereg/v1_8_mega_prompt.md | tar -x -C "$WORK/base"
    git -C "$REPO" archive "$V42_SCORER" -- osf/v42 | tar -x -C "$WORK/base"
    git -C "$REPO" archive "$V45_SQ" -- osf/v45/sensitivity/t4_SQ | tar -x -C "$WORK/base"
fi
mkdir -p "$WORK/home" && ln -sfn "$WORK/base" "$WORK/home/aias"

# tree_run VAR TIES NORM NAME SCRIPT [ARGS]  : a scorer that writes into the variant's own tree
tree_run() {
    local var=$1 ties=$2 norm=$3 name=$4 rel=$5; shift 5
    local outd="$WORK/out/$var/$name"; mkdir -p "$outd"
    local rc=0
    (cd "$WORK/trees/$var" && env HOME="$WORK/trees/$var.home" PYTHONUSERBASE="$UB" AIAS_ROOT="$WORK/trees/$var" TIES="$ties" NORM="$norm" \
        "$PY" "$HERE/run_scorer.py" "$rel" "$@" > "$outd/run.log" 2>&1) || rc=$?
    echo "exit $rc" >> "$outd/run.log"
}
# base_run VAR TIES NORM NAME SCRIPT [ARGS]  : a script that reads the base tree and writes only under out/
base_run() {
    local var=$1 ties=$2 norm=$3 name=$4 script=$5; shift 5
    local outd="$WORK/out/$var/$name"; mkdir -p "$outd"
    local rc=0
    env HOME="$WORK/home" PYTHONUSERBASE="$UB" AIAS_ROOT="$WORK/base" TIES="$ties" NORM="$norm" \
        "$PY" "$HERE/$script" "$outd" "$@" > "$outd/run.log" 2>&1 || rc=$?
    echo "exit $rc" >> "$outd/run.log"
}

variant() {
    local var=$1 ties=$2 norm=$3
    if [ ! -d "$WORK/trees/$var" ]; then
        mkdir -p "$WORK/trees"
        cp -R "$WORK/base" "$WORK/trees/$var"
        mkdir -p "$WORK/trees/$var.home" && ln -sfn "$WORK/trees/$var" "$WORK/trees/$var.home/aias"
    fi
    tree_run "$var" "$ties" "$norm" v17 osf/methodology/v1_7/scoring/score_v1_7.py
    base_run "$var" "$ties" "$norm" run_core run_core.py
    base_run "$var" "$ties" "$norm" v42 run_v42.py "$WORK/out/$var/run_core/v41out/v41_three_wave_table.csv" "$WORK/base/osf/v45/sensitivity/t4_SQ/coded"
    if [ "$norm" = 1 ]; then
        # The re-code changes the v1.7 table that v0.37 hashes as its input baseline. The deposited
        # baseline is removed so the scorer records the hash of this run's input (it halts on a mismatch).
        rm -f "$WORK/trees/$var/osf/v37/.v37_il_direct_baseline.sha256"
    fi
    tree_run "$var" "$ties" "$norm" v37 scripts/score_v0_37.py --run
    tree_run "$var" "$ties" "$norm" v18 scripts/score_v1_8.py --run
    base_run "$var" "$ties" "$norm" v19alt run_v19alt.py
    tree_run "$var" "$ties" "$norm" v30 scripts/score_v30.py
    echo "variant $var finished"
}

variant pub 0 0 &
variant ties 1 0 &
variant apos 0 1 &
variant both 1 1 &
wait
if grep -l "^exit [1-9]" "$WORK"/out/*/*/run.log; then echo "a run failed"; exit 1; fi

cd "$WORK"
"$PY" "$HERE/collect.py"  > "$WORK/collect.out.txt"
"$PY" "$HERE/collect2.py" > "$WORK/collect2.out.txt"
"$PY" "$HERE/labels.py"   > "$WORK/labels.out.txt"
mkdir -p "$HERE/results"
cp "$WORK/recompute.csv" "$WORK/labels.csv" "$HERE/results/"
echo "done: $HERE/results/recompute.csv, labels.csv"
