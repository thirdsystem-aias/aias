# AIAS 4.0 calibration pre-registration: changes from r5 to r6

Branch `aias-4-0-calibration-prereg`, r5 at `1ef23617`. r6 is an unlocked draft with no tag and no deposit.

Reason: on Mon 2026-12-14 the pre-registrant accepted all three rules that r5 wrote at a proposed default, as proposed. r6 records the acceptance and removes the three lock-day verification marks that stood on those rules. No wording of B3's rule, B4's sentence or the note beside W2 changes. No bar, band, floor or rule of any outcome row changes. The scorer's logic, the dry run, the seen checks and §7.2 are unchanged.

## The three accepted rules

- **B3. A refusal of this plan's own scorer after v1.34 reads PASS.** `prereg/PRE_REGISTRATION_aias_4_0_calibration_r6.md:202` (§4.1). The words "Proposed default, waiting for the pre-registrant's go" and the mark are replaced by "The pre-registrant accepted this rule as written on Mon 2026-12-14." The rule's text after that sentence is unchanged.
- **B4. The sentence for a test that was not scored.** `prereg/PRE_REGISTRATION_aias_4_0_calibration_r6.md:218` (§4.3). Same replacement. The quoted sentence, the cause words and the record sentence are unchanged.
- **W2 note.** `prereg/PRE_REGISTRATION_aias_4_0_calibration_r6.md:222` (Continuity bullet, §4.3). Same replacement ("accepted this note as written"). The note's wording is unchanged. The other mark on that line (the commit where the corrections are posted) stays.

## Header, status, change log

- `prereg/PRE_REGISTRATION_aias_4_0_calibration_r6.md:5` header reads "r6 DRAFT."
- `:8` the lineage sentence says the pre-registrant accepted all three rules as proposed on Mon 2026-12-14 and that r6 changes no wording of them; "r0 to r5" stay in git history.
- `:10` and `:53` "r6 cannot lock" and the status row.
- `:448` the header example and "r0 to r5" in the upload-set clause; `:449` and `:450` "At r6" (87 tests, twelve of twelve).
- `:520` new §16 entry for r6. The r5 entry is kept as the record of what r5 did.

## Other files

- `anchor/DEVIATIONS.md:3` (Entry 0 "revised with pre-registration r6"), `:11` (r0 to r5 left out of the upload set), `:12` ("Open at r6"), `:13` (the "Proposed defaults" bullet now reads "Proposed defaults accepted by the pre-registrant (r6)" and says the three were accepted on Mon 2026-12-14, marks removed, no wording changed).
- `anchor/pablo_decision_aias_4_0_calibration.json:116` to `:133`: decisions D5 (B3), D6 (B4) and D7 (W2 note), dated 2026-12-14. `lock_go` stays null.
- `scripts/config_aias_4_0_calibration.py:143`: `UPLOAD_EXCLUDE` gains the r5 file.
- `scripts/score_aias_4_0_calibration.py:4`: docstring says r6.
- `scripts/tests/test_aias_4_0_calibration.py:616` (the upload scan test refuses r0 to r5), `:617` (the text it finds is r6), `:692` (the W2 note test reads the r6 text).

## Checks

87 tests pass. The dry run matches twelve of twelve and its committed record is byte-identical. The seen checks output is byte-identical. §7.2 is the same text. The manifest tool still refuses to write: six lock-day problems, and the count of [VERIFY AT LOCK] marks in the text goes from 12 to 9.
