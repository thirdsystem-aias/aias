# v1.33 (proposed): changes from DRAFT r1 to DRAFT r2

Lane C11, Sat 2026-12-05 from 10:50 CST (clock read), after R46's recheck of r1 (`r1205_ctl_R46/recheck-v1-33-prereg-r1-dec05.md`, SHA-256 `ea0dcf474af3a9fccf1aa9b1a2c0a5f2f51d2ccbc40a42b632fcb4eff8ddfda5`; verdict "lock-ready after listed fixes") and the coordinator's change of plan (received about 10:50 CST). Drafts r0 and r1 are unchanged. No paid call, tag, push or deposit. No judge reply, valence, TONE, Presence or Consistency value was read or computed.

## Fix 1, R46's B4: the code still to write is bound before it exists (recheck, section 2)

- **A, frozen scorer** (§7 "Code written after the lock", §6 item 3, §13 policy). The locked scorer doesn't change after the lock; new code goes into new files only (`scripts/run_v1_33.py` and its tests); `--run` refuses unless the scorer's SHA-256 equals the lock manifest's; a change to the locked scorer is a DEVIATIONS entry with outputs before and after on the expected-output fixtures.
- **B, PG1b** (§8, new gate; §7 step 4). Per category and wave each answer has one channel, the quality and culture win matrices add up exactly to PG1's whole-wave matrix, and each unit's contributing answers add up. A failure is VOID.
- **C, expected outputs** (§5, §7). `dryrun/build_expected_v1_33.py` (new) wrote `dryrun/expected_v1_33.json` (new) from v1.21's six synthetic test fixtures only (Sat 11:00 CST, 8 seconds): per fixture U, ρ_Q, ρ_C, both weights, R_T, R_T_plain, the channel-label and shuffle p (199 draws each, seeds 133001 and 133011), the verdict, MARGINAL's reason, each channel's TONE for every rated unit, and k, silhouette, ARI and the cell under all three machineries (199 null draws, 50 gap references). Lean verdicts on the fixtures: `confirmed` MARGINAL, `falsified` FALSIFIED, `judge_noise` MARGINAL, `marginal` FALSIFIED, `retest_fail` UNDETERMINED, `two_cats` UNDETERMINED. The fixtures were built for v1.21's hypotheses, so these words mean nothing about tone; the record fixes numbers that the code written after the lock must reproduce to 1e-9.
- **D, exact algorithms.** S-SPLIT (§7: strata category, model and channel in sorted order, sorted ids, one generator seeded 133030, first half rounded up to half A, U's weights, raw and Spearman-Brown values printed). S-CAP5 (§7: v1.11's `cap_windows`, `scripts/score_v1_11.py`, blob `5e46e863`, with its oracle, checked at r2 on structure columns only: on the 1,644 F-block windows of v1.15's t4 unit table it keeps exactly the 1,547 marked judged). The added windows' frames (§2, §4.5 MC_Added: from v1.32's `prereg/units_add_v1_32.csv` by `unit_id`, valid frames only). The bootstrap (§2: one generator seeded 133020, categories sorted, `rng.integers`, weights recomputed in each resample). R_X's draw order (§4.1). Property tests named (§7).
- **E, completion record** (§6 item 3, §7, §13, §14.1 item 5). New files only, with the test log, the reproduction of the expected-output record and the coder's statement that no v1.21 output was opened; pushed and tagged `v1.33-kit-complete` before v1.21's Stage C; `--run` refuses without that tag on origin.

## Fix 2, Q9 (recheck, section 3)

Default: the structure reading is a description (Q9 setting DESCRIPTIVE). Both machineries' cells are printed side by side with §5's rates, and no verdict or release sentence depends on them; after a CONFIRMED lean the release adds R46's "and whether the leans form types can't be tested at this number of brands". The alternative, CELL, keeps r1's verdict-bearing cell with r1's machinery as primary; it's one word on §4.3's setting line at the lock, and r1's cell sentences stay in §4.4 marked "CELL only". Both detection figures (3 and 15 of 50) are given. Where: choice 9, §4.2 table, §4.3 (setting line, rates, matrix), §4.4 (case 4, release sentences), §5, §9, §14.1 item 10, §14.2 Q9.

## Fix 3, R1: the bar a lean has to clear

"About 0.32" (r0's brand permutation) gave way to this rule's own bar: R_T's 95th percentile in §5's 1,000 no-lean worlds N0, 0.414 (97.5th percentile 0.485). The committed record holds only the 10th, 50th and 90th percentiles, so N0 was rerun with the committed seeds and simulator and the r2 scorer, R_T only, no null drawn (7.5 seconds; script `r1205_ctl_C11/n0_p95_r2.py`, record `n0_p95_r2.json`, both in the lane folder). The rerun's mean (0.08291525918090303) and 10th, 50th and 90th percentiles equal the record's exactly. Where: For Pablo (the r2 bullet and the catches), §4.2 (table and "Why this rule"), §5, §9, §14.1 item 2. The 0.32 stays where the text describes r0's permutation.

## Fix 4, R2: FALSIFIED's release sentence

It's R46's wording: "the tone lean's retest was below 0.10 (value and 95% interval printed), so this study finds no tone typology beyond the one TONE score" (§4.4).

## Fix 5, nits

- a: `scripts/dry_run_v1_33.py` moved, unchanged, beside r0's record as `dryrun/dry_run_v1_33_r0.py`; it runs only against r0's scorer (`aae7a67`).
- b: the scorer's status line and last message; no statistic changed. Its SHA-256 is now `017cc8248691b03a85f91953c0bd67458465745a41ab597588a36f54b9b81e69`, and the 21 tests pass.
- c: `anchor/DEVIATIONS.md` names DRAFT r2 in its header line; the lock script points it at the locked file.
- d: §2's nulls: each category keeps its own numbers of quality and culture answers (v0.23 has 26 and 25 at t4).
- e: §4.2: MARGINAL's "beyond chance but small" is nearly unreachable at about 38 units.
- R3 (no change asked): the no-lean coin flip between FALSIFIED and MARGINAL (513 and 446 of 1,000) is now also in "For Pablo".

## Also

- §12 "Read at r2", including the code written between r1 and r2, parked uncommitted in the lane folder (`r1205_ctl_C11/parked_kit_WIP/`) as material for the completion commit, and what it read.
- `anchor/DEVIATIONS.md`: r2 additions to Entry 0 (Parts A, C, E, F, I), with the lock's two fill-ins as placeholders.
- `prereg/verify_lock_v1_33.sh` (new): the lock's check (manifest, fill-ins, tests).
- §13's lock procedure names the locked file, the manifest's contents and the verify step; §14.1 items 2, 4, 5, 9 and 10 updated; §15 lists r2's files with SHA-256 and two more inputs (v1.11's cap function, v1.21's fixtures).
