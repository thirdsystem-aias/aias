# v1.29 DRAFT r2 to DRAFT r3: what changed

Written by lane C13 of the control chat on Sun 2026-12-06 (clock read 18:36 to 18:45 CST), from the r2 trial's record (`prereg/trial_v1_29.json`, SHA-256 `48b93342e02cf042142c953098da4c5f0e3c06675b40c491749ccfaa7c6c29ea`) and the coordinator's message of the same evening. The r3 text is `PRE_REGISTRATION_v1_29_DRAFT_r3.md`. r0, r1 and r2 are unchanged beside it.

## Why

r2's trial on "running shoes" (6 calls, $0.031896, 6:33 pm CT) accepted 12 of 14 round-1 sentences (fail share 0.143) and left the category incomplete: the slots "how feeling B" and "with whom B" failed rule 9 (repeated situation) in rounds 1, 2 and 3. The checker passed every one of those sentences. The author wrote the same or nearly the same sentence each round, because the regeneration text only said that rule 9 had failed. r2's written rule needs a completed category, so the decision was "change the procedure before the lock".

## What changes (Fix A only)

| Item | Change | Where |
|---|---|---|
| Regeneration text, rounds 2 and 3 | For each open slot whose last sentence failed rule 9, a collision text lists the closest other situation of the category and its overlap score, and asks for a different situation instead of a reworded one. The text is a new file, `prereg/regen_collision_prompt_v1_29.txt` (Appendix A3). It is added only when at least one open slot failed rule 9. `regen_prompt_v1_29.txt` is unchanged. | §3.1 "Fix A", Appendix A3, `build_parallel_set_v1_29.py` (`repeat_hit`, `author_prompt`, `build_category`) |
| Trial records | The trial has its own record and marker for r3 (`trial_r3_v1_29.json`, `trial_calls_r3_v1_29.jsonl`, `trial_state_r3_v1_29.json`). The r2 files stay as written. The r3 trial's spend counts the r2 trial's spend too. | `build_parallel_set_v1_29.py` (`TRIAL_*`) |
| Tests | New class `FixA` (4 tests): `repeat_hit` returns the closest sentence and its score; the collision text appears only for slots that failed rule 9, with the sentence and the score; it doesn't appear when no slot failed rule 9; the r3 trial has its own record and marker. The trigram test also covers the collision text, and the appendix test covers r3. | `tests/test_v1_29.py` |

## What doesn't change

The 0.60 threshold; 3 rounds, no fourth; the call caps (15 author, 15 checker, 5 same-situation, 3 and 3 in the trial); the $50 cap; the trial's decision rule (share at most 0.20 and a completed category); every hypothesis, band, floor, seed, tier, verdict rule and prediction. The sentence shown to the author is always one of the same category's S_B sentences, never one of S_A's, and no trial sentence ever enters S_B.
