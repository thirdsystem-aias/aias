# J recompute

Rebuilds v1.8's J (the positional agreement index: the mean overlap of the frame sets in which two models name a brand) two ways, as registered and as scored, and checks the v1.9 and AIAS 2.0 values that depend on it.

## Inputs

Read from this repository with `git show`, at fixed points:

- tag `aias-2-0-data-locked` (94f6618): locked data and scorers for v0.19 to v0.23, v0.34, v0.35, v0.41
- tag `v1.8-results-r1` (85d2202): v1.8 results
- tag `v1.8-prereg-r4` (16ae2ae): v1.8 registered definitions
- commit `47f1748`: v0.45 sensitivity coded tables

`recio.py` finds the repository from the script's own location and holds three of the four (47f1748 is in `check_more.py`).

## Scripts

- `v18_rebuild.py` rebuilds v1.8's frame sets and J as registered and as scored.
- `apos_probe.py` lists where the two apostrophe names meet typographic apostrophes.
- `v19_candidates.py` runs the v1.9 Stage-1 candidates under both J.
- `waves.py`, `rankstats.py` extract the three-wave data and rank statistics.
- `check_waves.py`, `check_more.py`, `check_streams.py`, `check_draws.py`, `check_d02_exact.py`, `check_e24.py`, `check_phi_long_p.py` are separate re-derivations of individual values.
- `v18_E_alternatives.py` computes the E[J | sizes] alternatives.
- `write_j_csv.py` collects the numbers into `J_RECOMPUTE.csv`.
- `run_j_recompute.sh` runs all of them with `python -I`.

## Outputs

`results/` holds `J_RECOMPUTE.csv`, `v18_instrument_rebuild.csv`, the `*_results.json` files and each script's printed output (`*.out.txt`). Rerunning from this branch reproduces them byte for byte. The three-wave cache (`results/cache/`) is not committed.

## Run

```
PY=python3 RECOMPUTE_OUT=/tmp/j_out corrections/dec15_recompute/j_recompute/run_j_recompute.sh
```
