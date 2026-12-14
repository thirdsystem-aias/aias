# v1.34 pre-registration: changes from r5 to r6

**Status: DRAFT r6.** Not locked.

r6 applies the independent re-check of r5 (4 nits). No threshold, bar, band, test, verdict rule or consequence clause changed. The scorer, the tests' count (118), the config and every committed record are unchanged. Line numbers below are those of the r6 files. All files are under `osf/methodology/v1_34/`.

## Nits

- **Q1** The test that checks the scanner for internal names (`scripts/tests/test_v1_34.py:769`) held one of the scanner's neutral phrases whole, as a token that must not match. It is now split like the other tokens, so the phrase stands whole in no committed file.
- **Q2** `prereg/PRE_REGISTRATION_v1_34.md:564` (§14 item 1) reads "with the header and the Status row of §1.1 naming the locked revision", with no "DRAFT" in it, so that the only lines the locking commit must change are the header and the Status row. `lock_day_problems` (`scripts/lock_manifest_v1_34.py:125`) used to say "the header" whatever line it had hit. It now names the line: the header, the Status row of §1.1, §14 item 1, or the line number if it is another line. It checks the whole text before the change log, as at r5. Test: `scripts/tests/test_v1_34.py:1379` (`test_agreement_of_tag_header_and_pins`) gains three cases, one for each of the three lines.
- **Q3** `prereg/CHANGES_r4_r5.md:19` cited `scripts/score_v1_34.py:1255` for the reading in `run_stage1`. That line is in `run_undetermined`; the reading in `run_stage1` is at `:1279`. The reference is fixed. The same file's R7 entry now says "internal process name" where it said a word for one.
- **Q4** This file. The header and the Status row of §1.1 read r6 DRAFT. Section 18's "Status at r4" table header stays as it is; the locking commit sets it.

## Other lines that follow from these items

- The header, the §1.1 Status row and the "No revision locks by itself" paragraph read r6 (`PRE_REGISTRATION_v1_34.md:5`, `:61`, `:20`); a paragraph "Revised to r6" is added (`:18`) and an r6 entry to the change log (`:703`).
- Nothing hashed in a committed record changed: the scorer, the config, the world and dry-run scripts and the records they write are byte for byte as at r5. The lock manifest is written at the locking commit and is not part of r6.
