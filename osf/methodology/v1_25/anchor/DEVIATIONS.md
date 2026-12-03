# AIAS v1.25: DEVIATIONS

## Entry 0 (ex ante, Thu 2026-12-03, about 9:30 am CT; draft r0, before any v1.25 statistic)

Part A, scope. Archived-data re-analysis only: Part II pass 1 (v1.13) and pass 3 (v1.22 C11) SDRI tables. No model call, no fetch, no spend.

Part B, COI handling. No brand selection is made; the 112 units of v0.19 to v0.23 keep their source-phase handling. Denon and the five agency-tie brands (Chevrolet, BMW, Bentley, Jack Daniel's, Eucerin) stay in every analysis and are dropped in sensitivity S-COI.

Part C, what was computed before the lock. Counts of identity-load eligible units for item #35 (prereg/eligibility_counts_v1_25.json); no IL value, Cov* value or statistic. No pass-3 value was read by the drafting lane (section 5 of the draft).

## Entry 1 (ex ante, Thu 2026-12-03, about 9:15 am CT, the lock, written before the tag)

Type: ex ante (lock record). The only data in the lock lane's reach were file lists; no model call, fetch or scoring was done for the lock; no v1.25 statistic exists on real data. Nothing is scored.

Authority. The coordinator approved the lock and authorised the tag and push (archived-data re-analyses lock immediately).

What the lock changes (no rule changes). (1) `prereg/PRE_REGISTRATION_v1_25.md` is draft r0's text with a new status line, section 0's status row, section 9's file list and a lock entry in section 11; draft r0 stays unchanged beside it. (2) `prereg/LOCK_MANIFEST_v1_25.sha256` is written last: SHA-256 of the draft, the locked pre-registration, the eligibility-count script and JSON, the scorer, the test file, the dry-run record and this DEVIATIONS file as it stands with this entry. (3) No script, test, seed or constant changes.

Open item carried from section 5, not resolved by the lock lane: whether `postcheck_pass3.json` reports an indicator-change share and whether anyone compared pass 1 and pass 3 per brand. The text is locked as written; if the coordinator or Pablo finds that a comparison was seen, the affected test is labelled "partly seen" (D_Change) or exploratory (H_SDRI_Retest) by a later DEVIATIONS entry that says so.

Checks at the lock. The v1.25 suite (`python3 -m unittest discover -s tests` in `scripts/`): 11 tests, all pass; `shasum -a 256 -c` on the lock manifest before commit and at the tag.

Order. Locked text, this entry, lock manifest, commit, tag `v1.25-prereg-r1` (annotated), push (branch, tag), OSF deposit and `anchor/osf_anchor_v1_25.json` by the control chat.
