# AIAS 4.0 release — DEVIATIONS record

## Entry 0 (DRAFT, ex ante; written Thu 2026-11-26 with pre-registration r0; becomes the locked Entry 0 at tag `aias-4-0-prereg-r1`)

- **What was read before the draft.** The records listed in §0.1 of `prereg/PRE_REGISTRATION_aias_4_0.md`, each at the commit shown there. Of Grounding: Paper A's deposited verdict file as re-issued at Stage C2 (`07d0e6c`: gate, legs, H3 pairs, MQ, per-unit G\* and rated flags, Stage C2's H6 and H7), Paper A's published paper (`32b85a5`) and Paper B's pre-registration draft r2 (`d17dc92`). Of Sentiment: v1.20's verdict file (`d8efc4e`) and v1.21's locked pre-registration (`2b39fc5`). The AIAS 6.0 Preview's locked pre-registration and scorer (`598990b`). The AIAS 3.0 pre-build (`6f27101`) and release pre-registration r0 (`1072cdc`). No t5 file existed or was read. No release statistic was computed; U4 was not counted (only the locked bound of 33 units from v1.13's H6 leg is used).
- **COI carry-forward.** Declarations reproduce Coverage Paper A's locked COI paragraph (Cheil revision, `86b929a`) unchanged; the employer is named only there.
- **Seeds.** 404001–404039 and 430052–430053, checked with `git grep -I -w` over all local branches and tags on 2026-11-26 (found only inside raw answer files, never as a seed).
- **Anchor sequence (planned).** r1 the day GB = PASS → 24 hours → lock manifest → commit → tag `aias-4-0-prereg-r1` → push → `anchor/git_anchor_aias_4_0.json` → OSF `ec6wh/aias_4_0/` (prereg, anchor), SHA-256 verified → Appendix A to `v43/prereg/`.
