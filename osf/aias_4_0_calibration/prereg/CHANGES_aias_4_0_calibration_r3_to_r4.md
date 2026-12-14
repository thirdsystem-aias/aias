# AIAS 4.0 calibration pre-registration: changes from r3 to r4

Branch `aias-4-0-calibration-prereg`, r3 at `dbd883f1`. r4 is an unlocked draft with no tag and no deposit.

Reason: study v1.34 (§10) writes two UNDETERMINED records of its own, status REFUSED (a Stage 1 refusal) and status LOCK SLIP. Neither carries a per-unit table or `units_sha256`. r3's scorer refused both ("Stage 1 does not record units_sha256"), so the calibration would have published a refusal where v1.34's record belongs in the UNDETERMINED row. r4 accepts both records. Paths below are under `osf/aias_4_0_calibration/`; line numbers are those of the r4 files.

## Code

1. `scripts/config_aias_4_0_calibration.py:80`: new constant `V134_NO_TABLE_STATUSES = ("REFUSED", "LOCK SLIP")`.
2. `scripts/score_aias_4_0_calibration.py:273`: the `verify_stage1_doc` docstring describes the two records.
3. `scripts/score_aias_4_0_calibration.py:287` and the three lines after it: after the tag and scorer checks, an UNDETERMINED document with one of those statuses is accepted and reported with `status` and `table` "none (v1.34 section 10)". It refuses if the document records `units_sha256` or a table is present. Every other document is checked as before.
4. `scripts/tests/test_aias_4_0_calibration.py:520`: new test `test_v134_refused_and_lock_slip_records` (both statuses accepted; a wrong tag, a wrong scorer hash, a table beside the record and a recorded `units_sha256` each refuse; a scored UNDETERMINED without its table still refuses; a full run routes to the UNDETERMINED row with no release). The suite is 71 tests.
5. `scripts/score_aias_4_0_calibration.py:4`: module docstring names r4.
6. `scripts/config_aias_4_0_calibration.py:109` and `scripts/tests/test_aias_4_0_calibration.py:615-616`: r3 joins r0 to r2 in `UPLOAD_EXCLUDE`; the upload-set test now expects `_r4.md` and not `_r3.md`.

## Text (`prereg/PRE_REGISTRATION_aias_4_0_calibration_r4.md`)

7. Lines 5, 10, 53 and 441: header, "cannot lock" sentence, status row and lock-file list name r4. Line 441 also reads "r0 to r3" for the revisions left out of the upload set.
8. Line 8: one sentence added for r4 at the head of the paragraph on earlier revisions.
9. Line 70: a note under the §1.3 heading says §1.3 still cites t₆ r3 and is re-read against t₆'s locked text on the lock day (slot (a) of §9).
10. Line 196, UNDETERMINED row, last cell: the cause list gains "a Stage 1 refusal or lock slip recorded by v1.34 under its §10".
11. Line 197, NOT RUN row, first cell: "t₆ never collected: v1.34's own NOT RUN record" (v1.34 never scored is dropped).
12. Line 199: the paragraph after the table adds the two UNDETERMINED records (no table, no `units_sha256`, tag and scorer hash still checked, a table beside them refuses) and "(other than the two records just named)" after "lacks `units_sha256`".
13. Line 254, MQ_Gate: every other document must carry `units_sha256`; the two records have no table and route to the UNDETERMINED row.
14. Line 258, MQ_Blind: not computed when v1.34's record carries no `stage0_timing` (NOT RUN, REFUSED, LOCK SLIP).
15. Lines 339 and 340, §8.1 items 1 and 2: rewritten without naming a revision of t₆ or v1.34. Item 1: t₆ locks first on the pre-registrant's go (t₆ r5 decision D3). Item 2: v1.34 locks second; t₆ records v1.34's tag and never waits for it (t₆ r5 §1.2 item 6, decision D1); v1.34's lock-slip rule reads that check and a slip gives the LOCK SLIP record (§4.1).
16. Line 442: "At r4 the tests number 71". Line 443: "At r4 all twelve match" (the dry run is unchanged).
17. Line 507: change-log entry for r4.

## Other files

18. `anchor/DEVIATIONS.md:3` and `:11`: Entry 0 is "revised with pre-registration r4"; the upload-set line reads "r0 to r3".

## Not changed

No bar, band, floor, rule or committed record changed. The dry-run record (`prereg/dry_run/dryrun_aias_4_0_calibration.json`) and the seen-checks output are byte-identical on rerun. r3 is kept in the folder and in git history.
