# v1.26 DEVIATIONS, continued (post-lock entries)

Entries 0–1 are in anchor/DEVIATIONS.md, which is part of the lock (SHA-256 b08cc7ee…0e27) and is left unchanged. Later entries are appended here, never edited, following the v1.22 precedent (postlock/DEVIATIONS_continued_v1_22.md).

## Entry 2 (ex ante, Thu 2026-12-03, afternoon CT; before any v1.26 call, answer or statistic on real data)

**Type:** ex ante (kit test note). No v1.26 answer exists; no model was called for this entry.

**What differs.** The locked test `test_collect_full_path_with_fakes` (`scripts/tests/test_kit_v1_26.py`, line 199) asserts that the real data folder does not exist (`assertFalse(Q.V125.joinpath("data").exists())`, "the real data folder is never written by a test"). The availability record that §3.2 requires, `data/availability_v1_26.json` (commit 7fabc4a), lives in that folder, so the folder now exists and the assertion fails. The test checks only that folder, not what any test writes into it.

**Decision.** The test is left unchanged (a locked file); no locked file, script or test was edited. This is a known failure of the folder-absence assertion and not a defect in `collect()`.

**Verification, re-run Thu 12/3 for this entry.** (1) In the worktree on branch `coverage-wording-prereg` at 7fabc4a, `python3 -m unittest discover -s osf/methodology/v1_26/scripts/tests` from the repository root: 40 tests, 39 pass, 1 fails (`test_collect_full_path_with_fakes`, at the line above). (2) In a clean copy of the tree (the worktree without `.git`, `archive/` and `osf/methodology/v1_26/data/`; `_runner_tmp/r1203j/clean`), the same command: 40 tests, all pass, and no `data/` folder was created by the run. No network, no key, no model call in either run.
