# AIAS v1.30: DEVIATIONS

Score-change split (Note A) and transition tables (Note B) on archived waves; S&P lessons (e), control panel rows 43 and 44. Pre-registration `prereg/PRE_REGISTRATION_v1_30.md` (drafts r0 to r4 kept beside it). Entries are appended, never edited; each says whether it was written before (ex ante) or after any v1.30 statistic existed on real data.

## Entry 0 (ex ante, Sat 2026-12-05, about 09:25 am CT; before the lock, before any v1.30 statistic)

**Type:** ex ante. No v1.30 statistic exists on real data. No model was called, no paid request was sent and nothing was deposited.

**Part A, conflict-of-interest handling carried from the source phases.** No new brand selection and no new acquisition: the 112 units, the five registries (v0.19 to v0.23) and V32's registry (v0.22's) are the source phases', so each carries its source-phase handling unchanged. The declaration is §14 of the locked text: v1.26 §10 at tag `v1.26-prereg-r1` with the three study-specific changes listed under it, compared phrase by phrase by reviews R30 and R44. Its sources: the v0.19 registry's substitution of AKG before the v0.19 lock (`osf/v19/PRE_REGISTRATION_v0_19.md` §2.3; v0.19 DEVIATIONS Entry 1) and the correction of November 10, 2026 about Denon; the v0.22 tier-2/3 supply relationships (v0.22 locked Declarations; v0.22 DEVIATIONS Entry 0, Part B); and the agency and supply screen of v0.62 DEVIATIONS Entry 0, Part F (November 11, 2026). Denon and the five agency-tie brands (Chevrolet, BMW, Bentley, Jack Daniel's (registry id S03), Eucerin) stay in every analysis and are left out in sensitivity S-COI. The employer is named only in §14 of the pre-registration.

**Part B, what was seen before the lock.**

1. The table of §12.1 as it stands at the lock:

| v1.30 output | Already known | Source |
|---|---|---|
| S12 merged floor cell, pooled ("B0 or B1" to "B0 or B1") | 56 of 57 units below the floor at t1 still below it at t2 (published coding) | v0.34, as quoted in v0.41's pre-registration (`H_Phantom_LongPersistence`) |
| S23 merged floor cell, pooled and per category | 56 of 58 pooled ("phantom 56/58", v0.41 scoring commit `119a8b9`); per-substrate values in `v41_verdicts.json` (not opened by this lane) | v0.41 `H_Phantom_LongPersistence` |
| S34 merged floor cell | 43 of 58 published; 42 of 58 with t4 corrected and t3 as published | v0.42 erratum of Nov 25 |
| S45 merged floor cell | published in the v0.45 paper (value not read by this lane) | v0.45 §2.8 item 3; v0.45 paper r1 |
| S34 unit-weighted mean of PANEL (Σ_c n_c ΔC_c ÷ 112) | +0.046 published; +0.051 with t4 corrected and t3 as published | v0.42 level shift Δ; erratum |
| S45 unit-weighted mean of CATEGORY | −0.003 | v0.45 paper §3.2 (level shift), as reproduced by audit A3 |
| S45 reading under §4.9 rule 1 and §5.9 rule 1 | largely anticipated: v0.45's `H_Stab_Drift` tests the same exchangeability idea on runs and is CONFIRMED (cross-wave to within-wave ratio SR 0.997) | v0.45 paper r1 (audit A3) |
| V32 split (Note A) and table (Note B) | functions of published per-unit, per-slot counts | v0.32 verdict file (`e500894`, `counts_A`, `counts_B`) |
| S-P on S45, automotive: recognition part | zero for every unit and for the category: v0.22's Phase A coded tables at t4 and t5 have the same SHA-256 | hashes read by lane C6b (Dec 3) |
| §5.8 noise widths | a neighbouring figure exists on P: "between rounds nine in ten brands moved 3.7 to 5.6 points or less" | index rules v1.0, line 57, citing `claude/paper-to-tool-gap-nov18.md` (not readable by this lane; §19 item 3) |

   Each of these outputs carries the label "seen before the lock" in the output files.

2. **The blind gate pass on the real files (choice 12).** Run once on Sat 2026-12-05 at 09:17 CST by review lane R44, from a scratch copy (`git archive`) of commit `85df61a` (DRAFT r4; `scripts/` is unchanged from that commit to this lock): `score_v1_30.py --gates-values run4/gates_values_real.json --work run4/gv_work --repo /Users/pablou/aias`, Python 3.14.4, numpy 2.4.4, under `nice -n 10`, with TMPDIR, stdout and stderr inside the lane's scratch folder. Exit code 0, stderr empty. Result file `_worktrees/_runner_tmp/r1205_ctl_R44/run4/gates_values_real.json`, SHA-256 `5503ae5775b171dfd3cdf810f37a2f23b5c418814a40b609647f17c46004ac70`, copied byte for byte to `prereg/gates_values_real_lock_v1_30.json`. The build (the locked v0.41 loader on t1 to t3, published and S-Q; t4, t5 and V32) completed, and every gate passed with 0 mismatches: G0 (117 checked), G1 (336 rows), G2 (224 rows), G3 (224 rows), G4 (each of t1 to t5), G5 (462 checked), G6 (112 units), G7, and G8 (24 units, so V32 stays in). The work folder was removed and its removal confirmed. Blind: the lane saw the gate lines and the JSON (pass flags and counts) and nothing else; no value was printed or kept, and no statistic of either note was computed. Source: review R44 (`_worktrees/_runner_tmp/r1205_ctl_R44/review-v1-30-prereg-r2-dec05.md`, SHA-256 `9e70729deae4e922e7b75273546e7983c3df1eaf6eda1f8867bcbb6840c1be23`), section "Recheck of DRAFT r4".
3. **Pablo's approval.** Sat 2026-12-05, 9:08 am CT: "Ok", relayed by the coordinator as approving the defaults of choices 1 to 20 as written in r4, and the lock. For the record: r3 was committed at 09:07 CST and r4 at 09:16 CST. r4's choices carry r3's defaults, except that choice 12 adds that the gate pass is blind on every path and choice 20 names r4 for the 24-hour clock, which an explicit ok makes moot.
4. **What other lanes have read** (§12.2): as the locked text lists. The control chat's confirmations of §19 item 3 (what `claude/paper-to-tool-gap-nov18.md` computed) and item 4 (no other split or transition table on t1 to t5 or V32) weren't with this lane at the lock; they're appended as ex ante entries before the run.

**Part C, the ID check at the lock** (Sat 2026-12-05, 09:20 CST, repository `/Users/pablou/aias`). `git tag -l 'v1.30*'` returns nothing; `git branch --list '*1.30*' '*1_30*' '*v130*'` returns nothing; `git ls-remote --tags origin 'v1.30*'` (read only) returns nothing, exit code 0. The roadmap file wasn't re-read at the lock. v1.30 is free.

## Entry 1 (ex ante, Sat 2026-12-05, about 09:25 am CT; the lock, written before the tag)

**Type:** ex ante (lock record). No v1.30 statistic exists on real data.

**Authority.** Pablo, Sat 12/5, 9:08 am CT: "Ok" (Entry 0, Part B, item 3), relayed by the coordinator with the order to prepare the lock commit. The tag, the push and the deposit are the runner's.

**What the lock changes (no rule changes).** (1) `prereg/PRE_REGISTRATION_v1_30.md` is DRAFT r4's text with status lines only: the subtitle; the opening paragraph; one sentence after the lock rule; the Status section, now "Status at the lock"; the two lead lines of the choices; the §0 status row (which in r4 still read "DRAFT r3"); a lock line in §18; the status of §19 items 3 to 6 and 8 to 10; and §20's file list. Its PDF comes from `build_pdf_v1_30.sh` with `pdf_prep_v1_30.py`, which change layout only (an escaped underscore after the hat of π̂, and table code spans that wrap). Drafts r0 to r4 and their CHANGES files stay unchanged. (2) `scripts/` is unchanged since `85df61a`, the commit the gate pass ran on; the scorer's docstring names DRAFT r4, whose rules this text carries unchanged. (3) New records: this file, `prereg/LOCK_MANIFEST_v1_30.sha256`, `prereg/LOCK_INPUTS_v1_30.txt`, `prereg/gates_values_real_lock_v1_30.json`, the PDF and its two build files, and `anchor/osf_upload_v1_30.sha256`.

**Number.** As Entry 0, Part C.

**Checks at the lock.** The v1.30 suite (`osf/methodology/v1_30/scripts/tests/test_score_v1_30.py`, synthetic data only): 37 of 37 pass, at 09:22 CST. `shasum -a 256 -c prereg/LOCK_MANIFEST_v1_30.sha256` from the worktree root: every file OK. Every pinned input in `LOCK_INPUTS_v1_30.txt` re-hashed from git objects at the lock: 105 of 105 match; the two records outside git are checked through their imported copies. `scripts/` equals `85df61a` (`git diff --quiet`).

**Order.** Locked text, Entries 0 and 1, the lock manifest and the deposit list, then the lock commit (this lane; no tag, no push). Then the runner: annotated tag `v1.30-prereg-r1` on the lock commit; push the branch `sp-change-notes-prereg` and the tag; OSF deposit to `osf.io/ec6wh/methodology/v1_30/` of the files in `anchor/osf_upload_v1_30.sha256`; then `anchor/osf_anchor_v1_30.json` with `"recorded": true` and the deposit's record (the run guard reads `recorded`). The control chat's answers to §19 items 3, 4 and 5 go in as ex ante entries before the run. The run follows (choice 8): `score_v1_30.py --run --work <a scratch folder>`, which refuses unless the tag is on origin, the lock manifest verifies, `prereg/` and `scripts/` equal the tag, the anchor is recorded and `outputs/` is empty.
