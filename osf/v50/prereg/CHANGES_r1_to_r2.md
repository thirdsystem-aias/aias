# v0.50 (#62): changes from DRAFT r1 to DRAFT r2

Lane C9 of the control chat, Sat 2026-12-05, from review R35's second review of r1 (in `r1203_ctl_R35/review-v0-50-prereg-r0-dec03.md`, SHA-256 `59d9689f…24b52d0f`, section "Second review"). r0 and r1 are kept as written; r2 is `PRE_REGISTRATION_v0_50_DRAFT_r2.md`. R35's second review found its three blocking items and 11 of its 12 should-fix items closed in r1, and reproduced the tests, the gates and the dry run.

No snapshot, Stage 2 file or Google Trends series was opened, and no preview of §4.6 (p) was computed. Every search-interest value the kit and the dry run touched was generated. No network call, no paid call, no tag, no push, no deposit.

## The lag test's power: choice 14 (R2.4)

- **Pablo's choice 14 (new):** which level control carries the primary verdict. Default (i), R35's recommendation: the level over W(2026-10-10) for every v0.50 test, with the base-window form kept as two bridge pairs (`H62_Bridge_Lead`/`Lag`, seed 500051; `H62_Legacy_Bridge_Lead`/`Lag`, seed 500052) that §4.5 reads beside Stage 2, with the level-control clause on them. Alternative (ii): r1's design, with the clause made two-sided ("The lag direction was stronger under the level control." after R6, R7 or R8 when the lag test under S-EarlyLevel is CONFIRMED) and the plain statement that a lag result short of CONFIRMED is no evidence against the lag account. Sections: "For Pablo", §2, §4.1 to §4.5, §7, §9.3, §12 items 13 and 16.
- **Scorer:** `PRIMARY_LEVEL` ("early" for (i), "base" for (ii)), set before the lock manifest is written; `pairs()` and `parts()` follow it; the bridge pairs under (i); S-EarlyLevel only under (ii); the readings carry the bridge or early-level ρ and the right clause.
- **Dry run at 1,000 studies a world** (`dryrun_v0_50_r2.py`, `dryrun_v0_50_r2.json`), in three forms (base, early, early with correlated passing movements), with the LAG-class and wrong-direction rates. Studies 0 to 299 reproduce r1's counts in all 18 worlds. Under (i), lag CONFIRMED at Stage 1's value: 45.3% to 49.6% (r1's form: 10.3% to 49.6%); false lead CONFIRMED: 4.8% to 5.9% (r1's form: up to 34.7%). §5 rewritten from it.

## R35's other findings (R2.5)

1. **Previews forbidden until the lock** (closes B2's gap): §4.6 (p), §9.1, §13 Entry 0, limitation 16. A preview computed in the forbidden period stops the lock like grade (b), with the run label "Preview computed before the lock" (Entry 0's `PARTLY_SEEN_LABEL:` line, read by the scorer).
2. **The lean and the primary:** choice 14 above.
3. **The closure record's content is checked:** `check_closure_record` (P_new hash, statuses, deposit fields, non-empty list), used by `run_guards`; test `t_closure_record`; §7, §13.
4. **Partly-seen wording:** readings R1p and R3p ("met the pre-registered bar; under this run's label no CONFIRMED is issued"); R2 and R4 stay for tests short of the bar; tests `t_partly_seen_wording`, `t_mirror_sentences`; §4.2, §4.6.
5. **The G\* crosswalk dropped** from the lock manifest: D8 is NOT COMPUTED (v1.13 keys v0.20 to v0.22 by cell code); §3.3, §7, §8, §13, §14 item 9; the scorer's messages.

Nits: the 1,000-draw table settles the "two-sided 10%" figure (9.4% clean); §4.6 and §13 say the grade line carries nothing else and the last one counts; §8 says V-P4 is the one place the kit opens Stage 1's pulls.

Also: the lean estimate R35 suggested is written as an optional lock item with its rule (§14 item 17), run by the coordinator if Pablo wants it.

## Kit

- `scripts/score_v0_50.py`: choice 14, bridge pairs and seeds, readings (R1p, R3p, the two-sided sentence, the other level's ρ), the closure-record check, the partly-seen label from Entry 0, D8's message.
- `scripts/tests/run_all_v0_50.py`: 12 tests (12 of 12 PASS on Sat 2026-12-05, synthetic data only); new: `t_choice14_both_answers` (replaces `t_early_level_and_reversion`), `t_two_sided_clause`, `t_partly_seen_wording`, `t_closure_record`.
- `prereg/dryrun_v0_50_r2.py` and its output.
- `registries/INPUTS_MANIFEST_v0_50.json`: the crosswalk entry marked dropped; the frozen inputs and the P_new file are unchanged. `scripts/acquire_trends_v0_50.py`: unchanged.
