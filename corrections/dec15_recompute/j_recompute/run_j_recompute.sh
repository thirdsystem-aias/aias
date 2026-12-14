#!/bin/bash
# Runs the J recompute and its cross-checks from a checkout of this repository.
# Reads the program repository with `git show` at fixed commits only (see README.md); no network, no model calls.
#   PY               python interpreter (default python3; numpy and scipy are needed)
#   RECOMPUTE_OUT    output folder (default: results/ next to this script)
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
PY="${PY:-python3}"
export RECOMPUTE_OUT="${RECOMPUTE_OUT:-$HERE/results}"
mkdir -p "$RECOMPUTE_OUT"
cd "$HERE"

run() {  # run SCRIPT : stdout and stderr go to results/SCRIPT.out.txt
    echo "running $1"
    "$PY" -I "$HERE/$1.py" > "$RECOMPUTE_OUT/$1.out.txt" 2>&1
}

run v18_rebuild          # rebuilds v1.8's frame sets; J as scored and as registered; v18_rebuild_results.json
run apos_probe           # where the two apostrophe names meet typographic apostrophes
run v19_candidates       # v1.9 Stage-1 candidates under both J; v19_candidates_registered_J.json
run waves                # three-wave extraction cache used by the checks
run check_waves          # separate check of the v0.41 / v1.9 Stage-2 / AIAS 2.0 values
run check_more           # separate check of the v1.7, v0.37, v0.42 and v1.8 values
run check_draws
run check_streams        # seeded resampling values
run check_d02_exact
run check_e24
run check_phi_long_p
run v18_E_alternatives   # E[J|sizes] alternatives; v18_E_alternatives.json
run write_j_csv          # J_RECOMPUTE.csv
echo "done: $RECOMPUTE_OUT"
