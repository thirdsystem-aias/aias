# v1.34 pre-registration: changes from r3 to r4

r4 is still a draft, with no lock. The revision applies the independent final check of r3 (5 blocking items, 11 to fix before the lock, 9 nits) and the pre-registrant's four decisions of 2026-12-13. Figures that depend on t₆ are synced to t₆ r5 (branch `t6-prep-r2`, commit `52cd05fd`). No threshold, bar, band, test, verdict rule or consequence clause changed. The output files that the AIAS 4.0 calibration reads keep their names, columns and keys.

## Blocking items

- **B1** The P6 arm's trigger is one wording in §9.7, §11, the header and the spec: the arm sends the block 5 to 7 calls that t₆ left unsent (no record in t₆'s raw file at its acquisition-locked tag), for the reasons (a) t₆'s projection pause after block 5, (b) its $80 pause if it stayed in place, (c) its $100 stop, with (d) and (e) added by decision 1.
- **B2** The lock-slip rule is keyed to t₆'s first call. t₆'s start-of-collection check decides, the availability record is record only, the anchor counts as part of the lock, and no other tag matching `v1.34-prereg-r*` is pushed. §14's Timeline and §10 item 1 say that steps 1 to 7 end before t₆'s first call. Stage 1 refuses unless the first entry of that check lists the tag (S5).
- **B3** Stage 1 pins t₆'s scored tag name (`T6_SCORED_TAG`, `v0.47-scoring-locked` in t₆ r5) in place of a commit, refuses unless that tag and t₆'s acquisition-locked tag are on origin, and reads t₆'s coded tables at the scored tag. §3.1, §9.2 and §14 item 8 follow.
- **B4** The S0 comparators P and C\* use the models with an answered search-off Phase A record, so t₆'s block 4x arms never enter (§2.3 choice 4, §3.1). Test added.
- **B5** The v0.19 bullet of §16 conforms to the corrected v0.19 record: the parent of AKG in the author's employer's group since 2017, the correction of November 10, 2026 (Denon owned by Harman International since September 23, 2025, so the registry includes one brand of the author's employer's group), and the corrected record superseding the year in the v0.19 pre-registration.

## Items to fix before the lock

- **S1** Header budget, the §11 table and the pause sentence follow t₆ r5's estimate ($79.29 central and $165.92 high for t₆; the arm's runs on t₅'s usage).
- **S2** References to t₆ r1 and r2 now name t₆ r5 (header, §1.1, §2.3, §3.1, §3.2, §3.4, §12, §18, §19).
- **S3** The text states that this study locks after t₆, and t₆'s locked pre-registration joins the manifest as a frozen input (`T6_LOCK_TAG`, `frozen_inputs_all`, the manifest header).
- **S4** `score_v1_34.py --stage 1 --undetermined refused|lock-slip` writes the UNDETERMINED record once (no table, no `units_sha256`); each refused Stage 1 is logged; §10 names it.
- **S5** The lock-slip rule is in the code: `guard_t6_pins` reads t₆'s start-of-collection check.
- **S6** The arm's partial runs: answers enter G\*_cite under the 90% rule, and HG3b reads only the runs that are whole for every kept model (`whole_runs`).
- **S7** The arm's script is a fork of t₆'s locked acquisition script, tested and recorded in a dated DEVIATIONS entry, its raw file tagged `v1.34-p6-acquisition-locked`; Stage 1 checks the arm's files against that tag.
- **S8** The financial-interests paragraph matches t₆'s sentence, with a lock-day check.
- **S9** §1.5 and §13 say that the S1 comparators at t₄ and t₅ rest on archived tables that include Google's grounded answers, and the §9.4 sentence is narrowed.
- **S10** No internal process names in deposited files: the change log, the spec, the scorer's docstring and the test literals.
- **S11** Stage 1 compares t₆'s files with git objects by repository paths named in the config (`T6_RAW_PATH`, `T6_CODED_DIR`), so t₆'s files need not be copied into this checkout.

## Nits

- **N1** "Pablo" replaced by "the pre-registrant" in the locked text (the byline and the decision record's file name stay).
- **N2** §10 item 6 no longer waits for a decision on §6's consequence, except for NOT RUN.
- **N3** The dry-run script's docstring describes the 400-world batch.
- **N4** The tests use the real ID `gpt-6.3-astra`.
- **N5** The GPT-6.3 Astra mention is cited to §3.2 in §20.
- **N6** The two-models-in-one-slot rule is described as a safeguard.
- **N7** §7 names the S-Q table path as a lock-day item.
- **N8** The manifest writer refuses unless `PREREG_TAG`, the header's revision and t₆'s three pins agree.
- **N9** §10 item 5 says that Stage 1's two files are committed and pushed before any study reads them.

## Decisions of 2026-12-13

1. The P6 arm also sends the calls of a model stopped by one of t₆'s guards (t₆'s P2) and the calls left unsent when t₆'s window closed, under t₆'s own guards (§11 reasons (d) and (e); `unsent_calls`).
2. The arm's $80 approval is recorded in advance, as t₆ does with its P4, and the arm keeps its $100 stop (§9.7, §11, the spec; `record_approval`, `budget_action`).
3. The like-for-like two-model retest of G\* (t₄ to t₆) that t₆'s D5 asks for is added at reserved seed 134007 (§3.7, §4.3, §12). It is descriptive and enters no verdict. Stage 0 freezes t₄'s `sources` counts beside the cited ones.
4. Lock order: t₆, then this study, then the calibration (§14). The locking commit pins t₆'s final tag names and includes t₆'s locked pre-registration as a frozen input in the manifest.
