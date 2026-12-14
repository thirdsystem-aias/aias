# AIAS 4.0 calibration pre-registration: changes from r4 to r5

Branch `aias-4-0-calibration-prereg`, r4 at `7f692fd3`. r5 is an unlocked draft with no tag and no deposit.

Reason: a final check of r4 found five blocking items, six items to fix and sixteen nits. r5 applies every item, with two exceptions listed at the end. Two blocking items need a decision from the pre-registrant (B3 and B4). They are written at the proposed default, each carries a lock-day verification mark in the text, and neither is presented as decided. Paths below are under `osf/aias_4_0_calibration/`; line numbers are those of the r5 files.

## Proposed default, waiting for the pre-registrant's go

- **B3. A refusal of this plan's own scorer after v1.34 reads PASS.** `prereg/PRE_REGISTRATION_aias_4_0_calibration_r5.md:202` (new paragraph in §4.1), `scripts/score_aias_4_0_calibration.py:821` (every refusal is appended to `refusals_aias_4_0_calibration.log`). If another consequence is preferred, only the last sentences of the paragraph change.
- **B4. The sentence for a test that was not scored, and the status and cause in the row record.** Text `:217` and `:218` (§4.3), `scripts/config_aias_4_0_calibration.py:116` and `:120` (`CLOSED_NOT_SCORED`, `V134_STATUS_CAUSE`), `scripts/score_aias_4_0_calibration.py:452` and `:473` (`route`, `v134_status` in the row record). The wording needs the pre-registrant's go.
- **R5-S1. A dated note beside W2.** Text `:222` (in the Continuity bullet of §4.3, with a lock-day verification mark), `scripts/config_aias_4_0_calibration.py:40` to `:44` (`W2_RECOMPUTE_REF`, `W2_RECOMPUTE_PATH`, `W2_RECOMPUTE_ROWS`), `:56` (the recompute table joins the frozen inputs) and `:127` (`W2_BRIDGE_NOTE`), `scripts/score_aias_4_0_calibration.py:734` (the first row's record carries `w2_bridge_note`), `scripts/tests/test_aias_4_0_calibration.py:698` (the note's values equal the combined values of record in the recompute table; the first-row test checks the note). The sentence stays word for word; the note gives the values of record from 2026-12-15 (0.827 and 0.306). Proposed default, waiting for the pre-registrant's go.

The dated note beside W2 (R5-S1) is a third proposed default. The manifest tool refuses to write while any of these marks is in the text.

## Blocking

1. **B1.** Text `:422` and `:423` (§11): the Denon correction reads word for word as the v0.19 Declaration, including its clause on the one affiliated brand in the headphones registry; the Tesla and Hyundai handling carries "non-competitive" and "two automotive supply relationships beyond the v0.22 record"; the v0.19 source is Entry 1 of the deviations section of the v0.19 paper (§5). `anchor/DEVIATIONS.md:10`: the carry-forward names the same sources.
2. **B2.** `scripts/config_aias_4_0_calibration.py:65` to `:76` (`V134_LOCK_COMMIT`, `V134_PREREG_PATH`, `T6_LOCK_TAG`, `T6_PREREG_PATH`, lock-day `FROZEN_INPUTS`), `scripts/score_aias_4_0_calibration.py:811` (`check_v134_tag`), `scripts/lock_manifest_aias_4_0_calibration.py:130` (`lock_day_problems`). Text `:466` and `:470` (the two pin rows), `:400` (slot (b)), `:456` (new §12 item 9).
3. **B5.** `scripts/score_aias_4_0_calibration.py:584` (`manifest_at`), `:610` (`lock_check` with `ok`), `:602` (`mq_blind`), `:573` (`concurrent_hits`), `:674` to `:677` (the run halts when MQ_Lock fails), `:824` (`main` always makes the release checks; the `--release` switch is removed). Text `:258`, `:263` and `:264` (the three rows) and `:271` (the sentence under the table).

## Should fix

4. **S1.** Text `:68`, `:70` and `:72` (§1.3 follows t₆ r5), `:488` (O4 closed).
5. **S2.** `scripts/score_aias_4_0_calibration.py:748` (`fetch_from_ref`: each Stage 1 file committed exactly once after v1.34's tag; the two commits and the commit time are logged). Text `:243` and `:259`.
6. **S3.** `scripts/config_aias_4_0_calibration.py:134` (`CANDIDATE_SENTENCE_TWO`). Text `:175`.
7. **S4.** `scripts/score_aias_4_0_calibration.py:392`: `min_abs_rho_A_P` is written under `composite`.
8. **S5.** Internal process names removed from text `:88`, `:397`, `:398`, `:488` and `:495` and from `anchor/pablo_decision_aias_4_0_calibration.json:106` and `:113`; the test comment at `scripts/tests/test_aias_4_0_calibration.py:463`. `scripts/lock_manifest_aias_4_0_calibration.py:90` (`upload_problems` flags an earlier revision and an internal process name). Text `:267` (MQ_Wording) and `:472` (the upload folder is a staging copy of the manifest's files and the anchor, without r0 to r4).
9. **S6.** `scripts/config_aias_4_0_calibration.py:121` (`W10_SENTENCE`), `scripts/score_aias_4_0_calibration.py:730` (the first row's record carries the labels and the sentence). Text `:221`.

## Nits

10. **N1.** Text `:309`: MOD4's SD reads 8.2.
11. **N2.** Stale markers: text `:8` (the revisions are in order and "for any revision"), `scripts/config_aias_4_0_calibration.py:3`, `anchor/DEVIATIONS.md:12`, `anchor/pablo_decision_aias_4_0_calibration.json:124`.
12. **N3.** Text `:97`: the orientation check is named (PG1).
13. **N4.** Text `:469`: pins row for v1.34's Stage 0 rehearsal JSON.
14. **N5.** `scripts/config_aias_4_0_calibration.py:137` (`EXCLUDE_D_S` moved from the scorer).
15. **N6.** `scripts/tests/test_aias_4_0_calibration.py:792`: the config's bands and floors equal v1.13's.
16. **N7.** `scripts/tests/test_aias_4_0_calibration.py:788`: a table beside a NOT RUN record refuses.
17. **N8.** Text `:503`: §15 lists what r5 read.
18. **N9.** Text `:88`: the keys read.
19. **N10.** Text `:88` and `:259`; `scripts/score_aias_4_0_calibration.py:293` to `:297` (a RUN record whose `lock_reading` is not "in time" refuses); test at `scripts/tests/test_aias_4_0_calibration.py:796`.
20. **N12.** Text `:430`: the financial-interests paragraph follows v1.34 r5, with a lock-day verification mark.
21. **N15.** `scripts/tests/test_aias_4_0_calibration.py:803` (K1_4 false branches) and `:815` (K3_4 at the margin).
22. **N16.** Text `:277`: a clause says the seen script's docstring cites r0's numbering and is left as it was.

## Continuity sentences

23. **N11.** Applied as a rule, to conform to the locked parent text (C4, "Continuity"). Text `:222` (new bullet in §4.3 quoting AIAS 3.0's class, W11 headline and W2 bridge sentence verbatim) and `:487` (O9 closed, with the rule). `scripts/config_aias_4_0_calibration.py:125` to `:128` (`W11_CLASS`, `W11_HEADLINE`, `W2_BRIDGE_SENTENCE`), `scripts/score_aias_4_0_calibration.py:731` to `:734` (the first row's release record carries the three), `scripts/tests/test_aias_4_0_calibration.py:684` (the record equals AIAS 3.0's published values at `aias-3-0-data-locked` and both sentences are in the text; no other row carries them). The locked AIAS 4.0 text names the two sentences by their AIAS 3.0 rules and does not quote them, so the source of the wording is AIAS 3.0's §6.2 and §6.3 and its data-locked values file.

## Nits from the re-check of r5

25. **R5-N1.** Text `:487` (O9): the bridge sentence is quoted in §4.3, the headline is cited by its source, and the dated note sits beside the bridge sentence.
26. **R5-N2.** `anchor/DEVIATIONS.md:10`: the v0.19 source reads "the v0.19 paper's Entry 1 (§5)".

R5-N3 (printing the class proviso after the headline) is not applied.

## Version bump

24. `prereg/PRE_REGISTRATION_aias_4_0_calibration_r5.md` is new beside r4, which is kept. Text `:5`, `:10`, `:53`, `:448` (header, status row, lock-file list) and `:449` and `:450` (71 tests become 87, the dry run is unchanged). `scripts/config_aias_4_0_calibration.py:141` (r4 joins `UPLOAD_EXCLUDE`), `scripts/tests/test_aias_4_0_calibration.py:613` (the upload-set test expects r5), `scripts/score_aias_4_0_calibration.py:4` (docstring), `anchor/DEVIATIONS.md:3`, `:11`, `:13` (Entry 0 says r5, the upload set is r0 to r4, and a bullet lists the two proposed defaults). Text `:519` is the change-log entry.

## Left out

- **N13.** The per-brand attributions of the agency bullet (optional).
- **N14.** Dry-run worlds for v1.34's REFUSED and LOCK SLIP records. They would change the committed dry-run record, which this revision keeps byte-identical. The unit test covers both records.

## Not changed

No bar, band, floor or rule of an outcome row changed. The dry-run record (`prereg/dry_run/dryrun_aias_4_0_calibration.json`) and the seen-checks output are byte-identical on rerun, and every value of §7.2 reproduces. The first row's release record gains `labels`, `w10_sentence`, `w11_class`, `w11_headline` and `w2_bridge_sentence`, and a row record for v1.34's REFUSED or LOCK SLIP record gains `v134_status` and `cause`; no committed record contains either.
