# Consistency recompute

Reruns the program's locked scorers under four settings and collects every statistic into one table.

## Variants

| Variant | Ties | Apostrophes |
|---|---|---|
| pub | as published | as published |
| ties | average ranks for tied values | as published |
| apos | as published | typographic apostrophes normalised before name matching |
| both | average ranks | normalised |

The switches are the environment variables `TIES` and `NORM`. The patches are in `common.py`.

## Inputs

All read from this repository with `git archive`. From the base tag only the `osf` folders named in `input_folders.txt` are extracted (one pathspec per line), together with `prereg`, `scripts` and `CLAUDE.md`:

- tag `aias-2-0-data-locked` (94f6618): scorers and locked data for the studies the table covers
- tag `v1.8-results-r1` (85d2202): v1.8 results files
- commit `ffdfd27`: v0.42 scorer and its t4 data
- commit `47f1748`: v0.45 sensitivity coded tables (`osf/v45/sensitivity/t4_SQ`)

Nothing outside the listed folders is read.

## Scripts

- `input_folders.txt` lists the base-tag input folders the scripts read.
- `run_recompute.sh [WORK_DIR]` builds the base tree, makes four variant trees, runs the scorers in order (v1.7, core, v0.42, v0.37, v1.8, v1.9 alternative, v0.30) and then the collectors. For the two apostrophe variants it deletes v0.37's stored input-hash baseline first, so the scorer records a new one instead of halting.
- `common.py` holds the tie and apostrophe patches and shared helpers.
- `run_core.py`, `run_scorer.py`, `run_v42.py`, `run_v19alt.py` run individual scorers inside a variant tree.
- `collect.py`, `collect2.py` read the four variants' outputs and write `recompute.csv`.
- `labels.py` compares every verdict label and pass flag across the four runs and writes `labels.csv`.

## Outputs

`results/recompute.csv` (106 rows, one per statistic) and `results/labels.csv`. The four value columns (`reproduced_published`, `ties_only`, `apostrophe_only`, `combined`) are rounded to the printed precision of the row (four decimals for most rows); the four `*_7dp` columns at the end give the same values to seven decimals, and the flag columns (`reproduces_at_printed_precision`, `moves_at_printed_precision`, `ties_moves_printed`, `apos_moves_printed`) are computed from those seven-decimal values, so a value near a rounding boundary is rounded once; a row printed in scientific notation (A04) is compared at its printed mantissa digits. Rerunning from this branch reproduces both byte for byte. The one known difference in raw scorer output is v1.8's `v1_8_verdicts.json`, whose pooled value differs in the 17th decimal place between runs (summation order); no CSV is affected.

## Run

```
PY=python3 corrections/dec15_recompute/consistency_recompute/run_recompute.sh /tmp/recompute_work
```
