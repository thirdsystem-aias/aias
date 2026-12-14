# v1.34 pre-registration: changes from r4 to r5

**Status: DRAFT r5.** Not locked.

r5 applies the independent re-check of r4 (1 blocking item, 1 item to fix before the lock, 8 nits). No threshold, bar, band, test, verdict rule or consequence clause changed. The output files that the AIAS 4.0 calibration reads keep their names, columns and keys. The committed records change only in the scorer's SHA-256 (in the Stage 0 rehearsal file that is the one changed line, and so the file's own SHA-256 changes with it; its per-unit table is unchanged). Line numbers below are those of the r5 files. All files are under `osf/methodology/v1_34/`.

## Blocking item

- **R1** The P6 arm gets a second tag, as t₆ has two. Its raw file is read at `v1.34-p6-acquisition-locked` and its coded tables at `v1.34-p6-coding-locked`, committed after coding and before Stage 1. In r4 both were compared at the first tag, which comes before coding, so Stage 1 would have refused whenever the arm ran as written.
  - `scripts/config_v1_34.py:182` adds `P6_ARM_CODED_TAG`.
  - `scripts/score_v1_34.py:786` (`check_p6_arm`) checks both tags on origin, the raw file at the first and the coded tables at the second; `:1275` calls it from `run_stage1`.
  - A call with only one of `--p6-arm-raw` and `--p6-arm-coded` now refuses with a schema failure (`check_p6_arm`), where r4 crashed on `Path(None)`.
  - `prereg/PRE_REGISTRATION_v1_34.md:486` (§9.7), `:426` (§9.3 item 26), `:392` (§9.2 Stage 1 guards); `scripts/p6_arm_spec_v1_34.txt:31` (rule 7).
  - Tests: `scripts/tests/test_v1_34.py:1291` (`TestR1ArmTwoTags`, six tests, also listed as §9.3 item 28 at `PRE_REGISTRATION_v1_34.md:428`).

## Item to fix before the lock

- **R2** The lock reading no longer takes the first entry of t₆'s start-of-collection check. The entry that counts is the last one written before t₆'s first call whose origin check succeeded. A failed origin check counts for neither side. With no entry that counts, the anchor's check of the tag on origin stands. The anchor's `recorded_utc` must be earlier than t₆'s first call. The check is read at t₆'s acquisition-locked tag or, if it is not there, at t₆'s scored tag, and a check missing at both refuses with a message that names the file. t₆'s first call is read from t₆'s raw file after that file is checked at its acquisition tag.
  - `scripts/score_v1_34.py:813` (`read_start_check_at_tags`), `:825` (`lock_reading`), `:839` (`anchor_recorded_utc`), `:847` (`first_call_of`); `:853` (`guard_t6_pins` now checks tags only); `:1279` (the reading in `run_stage1`, after the first call is known and before Stage 0's time is checked); `:1309` (the record names the tag the check was read at); `:1229` (`run_undetermined`, whose `lock-slip` branch takes `--t6-raw` and uses the same reading).
  - `prereg/PRE_REGISTRATION_v1_34.md:501` (§10, Lock slip and the "not before" wording), `:507` (Refusals), `:392` (Stage 1 guards, with the start-of-collection clause moved into the "After those checks" sentence), `:420` (§9.3 item 20).
  - Tests: `scripts/tests/test_v1_34.py:936` (`TestR2LockReading`, nine tests that replace the two tests of the first-entry rule) and `:1203` (the lock-slip record). Listed as §9.3 item 29 at `PRE_REGISTRATION_v1_34.md:429`.

## Nits

- **R3** §14 item 1 no longer says "r3 DRAFT": it reads "with the DRAFT header and the Status row of §1.1 changed to the locked revision" (`PRE_REGISTRATION_v1_34.md:562`).
- **R4** The §18 table header reads "Status at r4" (`PRE_REGISTRATION_v1_34.md:644`), as the review words it.
- **R5** The repeated sentence in §3.4 is one sentence: t₆'s window opens 2027-02-12, after Argon's shutdown, so t₆ r5 puts Gemini 4 Carbon in Google's slot and asks it search-off only (`PRE_REGISTRATION_v1_34.md:202`).
- **R6** §11 describes t₆'s budget as it stands in t₆ r5: $100 cap, its $80 line approved before its first call (decision P4), its projection pause after block 5 ending its run (decision P1) (`PRE_REGISTRATION_v1_34.md:513`).
- **R7** No test string holds an internal process name any more. The scanner for such names is a set of patterns that name none, and it is itself tested on neutral tokens (`scripts/tests/test_v1_34.py:763` and the test beside it). A scan of every committed file for such names finds none.
- **R8** `lock_day_problems` reads the whole text before the change log (r4 read only its first 3,000 characters) and refuses when "DRAFT" or "Not locked" appears anywhere in it (`scripts/lock_manifest_v1_34.py:137`; test at `scripts/tests/test_v1_34.py:1383`). §14 item 1 holds the word DRAFT, so it must be rewritten in the locking commit, which the lock-day list already names.
- **R9** The text says the refusal log is committed and pushed with the record (`PRE_REGISTRATION_v1_34.md:507`).
- **R10** `CHANGES_r3_r4.md:11` no longer restates the conflict-of-interest correction; it points to §16.

## Other lines that follow from these items

- The header, the §1.1 Status row and the "No revision locks by itself" paragraph read r5 (`PRE_REGISTRATION_v1_34.md:5`, `:61`, `:18`); a paragraph "Revised to r5" is added (`:16`) and an r5 entry to the change log (`:696`).
- The test count is 118, up from 104 (`PRE_REGISTRATION_v1_34.md:398`, and the L4 row of §18).
- The Stage 0 rehearsal file's SHA-256 in §9.6a follows the rerun.
- The scorer's SHA-256 changed, so every regenerated record carries the new value and is otherwise as at r4.
