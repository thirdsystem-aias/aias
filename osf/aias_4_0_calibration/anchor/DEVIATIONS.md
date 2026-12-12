# AIAS 4.0 calibration: DEVIATIONS record

## Entry 0 (DRAFT, ex ante; written Sat 2026-12-12 with pre-registration r0; becomes the locked Entry 0 at the lock tag)

- **Lock timing and condition.** The pre-registration locks after t₆'s own lock and after v1.34's, all before t₆'s first call (not before Fri 2027-02-12 06:00 UTC), and only on the pre-registrant's explicit go with no open item. If it cannot lock by Thu 2027-02-11, 6 pm CT, it locks after GR is known and says so in its header (decision of 2026-12-12, 8:38 am CT; §8.2). A lock after GR is recorded here with the three times (the tag's, t₆'s first call, v1.34's Stage 1 commit) before any statistic.
- **What was read before the draft.** The records listed in §15 of the pre-registration, each at the ref shown there. No t₆ file existed or was read. No statistic of the plan's own (the profile with Grounding, PCC, the calibration table) was computed.
- **The one computation of r0 (seen).** `prereg/seen_checks/seen_checks_aias_4_0_calibration.py` on archived data: v1.34's Stage 0 rehearsal values for t₅ (two providers), AIAS 3.0's released profile, v1.13's scorer by blob. Descriptive; no random draw; no model call; no spend. Output SHA-256 recorded in §7. The plan's rules were fixed before these values were computed and were not changed because of them.
- **Seeds.** None reserved. The plan makes no permutation and no bootstrap draw.
- **COI carry-forward.** The declaration reproduces the source records' phrasings (v0.22 Declarations and Entry 0 Part B; v0.19 Declaration and Entry 1; the correction of 2026-11-10; v0.62 Entry 0 Part F; v0.46 Entry 0), conformed to v0.64 §9; the employer is named only there.
- **Open at r0.** The scorer, tests, dry run and manifest tools do not exist (§14, O2). Per-unit t₆ values from v1.34 are not yet written by its Stage 1 (O1). The release name on a non-PASS outcome conflicts with the numbering rule (§1.4) and awaits the pre-registrant's choice.
