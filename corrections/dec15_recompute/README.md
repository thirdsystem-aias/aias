# Recompute scripts for the corrections of December 15, 2026

Three script sets support the AIAS 2.0 addendum and the v1.8 and v1.9 notes posted on December 15, 2026. Each set reruns from a checkout of this repository and reads the program's locked files with `git archive` or `git show` at fixed tags and commits. None of the three calls a model or an API, and none needs a network connection.

| Folder | What it does |
|---|---|
| `consistency_recompute/` | Reruns the locked scorers four ways (as published, ties fix, apostrophe fix, both) and tabulates every statistic that moves. |
| `j_recompute/` | Rebuilds v1.8's J as registered and as scored, the v1.9 Stage-1 candidates under both J, and the three-wave checks. |
| `dec05_first_recompute/` | The first, separate recompute of v1.8's J: reads only the locked v1.8 results (`recompute_v1_8_j.py`, with its printed output) and gives the values the v1.8 note cites first. |

All three need Python 3 with numpy and scipy. Set `PY` to choose the interpreter for the first two; `consistency_recompute/` and `j_recompute/` each have a README with inputs, outputs and run commands, and `dec05_first_recompute/` has a short README and takes the repository path as its one argument (default: the current folder).

The `results/` folders hold the outputs the posted texts were checked against. The addendum's table is `osf/aias_2_0/ADDENDUM_2026-12-15_recompute.csv`, a copy of `consistency_recompute/results/recompute.csv`.

Reading a row of either CSV: "published" is the value as first posted, "ties only" fixes tied-rank handling, "apostrophe only" fixes name matching for typographic apostrophes, and "combined" applies both. The combined values are the values of record from December 15, 2026.
