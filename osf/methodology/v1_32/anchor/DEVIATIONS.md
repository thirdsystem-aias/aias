# AIAS v1.32 (proposed): DEVIATIONS

Sentiment Paper B, stability of co-mention tone across model versions (Full study list #20). Pre-registration `prereg/PRE_REGISTRATION_v1_32_DRAFT_r1.md` (DRAFT r1; r0 kept beside it). Entries are appended, never edited; each says whether it was written before (ex ante) or after any v1.32 statistic existed on real data.

## Entry 0 (ex ante; DRAFT, written Sat 2026-12-05 from 08:52 CST and revised for r1 from 09:16 CST; completed and dated at the lock)

**Part A, state of the data.** No v1.32 statistic exists. No model was called, no paid request was sent, nothing was deposited at OSF. No TONE value has been computed at any wave: v1.21's DEVIATIONS Entry 2 (Mon 2026-11-30, branch `v1.21-u0`) records that v1.21 "has made no model call and computed no TONE, contrast, S, P, C\* or Ranking value on any real wave", and no v1.21 U0, judge or Stage J output was found on `sentiment-redesign`, `v1.21-u0` or `rehearsal-v1.21` on Thu 2026-12-03 at 16:58 CST or on Sat 2026-12-05 at 08:49 CST (file listings only). The judgements of t1 to t4 are in the repository and the locked code is importable, so the state is "not computed", which this entry attests at the lock (Part F, item 1). The archived unit tables were read for structure only (pre-registration §12).

**Part B, conflict-of-interest handling.** No new brand selection: the 112 units and the five omnibus registries (v0.19 to v0.23) are the ones v1.21 uses, so each registry's handling is carried forward from its source phase. The declaration (pre-registration §10) is v1.26 §10's text at tag `v1.26-prereg-r1` (the v0.41 text sent to SSRN on Dec 3, with v1.26's study-specific changes), word for word except two study-specific changes listed under it ("re-acquires" reads "re-analyses"; "before any v1.26 call" reads "before any v1.32 call or statistic"), copied by `prereg/copy_coi_v1_32.py` at r0 and carried unchanged into r1 (source paragraph SHA-256 `bc337bee0e47b2e369e9649636f2424fab0375f4446171a898565fe45c2a93f2`; v1.32 paragraph `45c4297aa17064b7ed2eba0335c10a64dfdf7fa4b32980ff1afda3239ce690c1`; `prereg/coi_copy_v1_32.json`). Denon and the five agency-tie brands (Chevrolet, BMW, Bentley, Jack Daniel's, Eucerin) stay in every analysis and are dropped in sensitivity S-COI; Denon alone in SD. Non-registry brands in answers are not scored. The employer is named only in §10 of the pre-registration.

**Part C, what was read before the draft.** As listed in pre-registration §12 (text read; structure-only data reads with the columns named; aggregates known from published files and lane summaries; synthetic-only computations; what was not read). Two outputs of other studies existed when this part was drafted and were not opened: v1.26's collection and scoring (commit `400495f` on `coverage-wording-prereg`, committed Sat 2026-12-05 08:18:20 CST) and v1.31's drafts r1 (`cebae98`, 08:45:13 CST) and r2 (`e680902`, 08:54:16 CST) on `sentiment-priming-prereg`.

**Part D, lock timing and run condition.** Choice 3 of the pre-registration: lock before v1.21's Stage J writes any TONE value, on Pablo's explicit ok, or the fallback (lock after v1.21's gate is recorded, under §12's rule). The run waits for v1.21's recorded PASS (or Pablo's recorded decision). At the lock this part records which applies.

**Part E, gates run before the lock.** PG2 (matcher) and PG3 (question texts) results, to be written here before the lock.

**Part F, review R45's eight items, recorded at the lock** (review `_runner_tmp/r1205_ctl_R45/review-v1-32-prereg-r0-dec05.md`, SHA-256 `efa2a8703cb704e24b0bf5dd886a36ff989fe04aaf86472aa1fb9b0b8e524688`, B4):

1. An attestation that no TONE, CONTRAST, win matrix or cross-wave co-mention correlation was computed on real t1 to t4 judgements by any lane or script, with who attests and when.
2. That the rehearsal outputs in `_runner_tmp/r1130_v121/` (folders `t4_standin`, `t5`, `scored`) are stand-ins: their frozen records carry `dry_run` true and raw SHA-256 values other than v1.15's `926ed9b0505608a273a089d6395fc63b4d235f142247b00718191c4f9a9db01a` (review R45 checked headers only; re-checked at the lock the same way).
3. The state and commit times of every v1.21 U0, judge and Stage J file at the lock, and who opened which.
4. The S-level aggregates known (v1.20's S statistics at t1 to t3, its retests 0.7345 and 0.7431; v0.42's generation results), and that §9's leans used them.
5. Pablo's ok for choice 3, quoted with its time, as a departure from v1.13 §8's timing (or the fallback, with the coordinator's record that §3.4 asks for).
6. PG2's and PG3's results, and the SHA-256 of `dryrun/precision_v1_32.json` with A1 to A3's outcome (§5).
7. The lock commit's time against v1.21's first judge-batch submission.
8. Review R45 and what it read (its blinding statement), and the judge-run days it read from the frozen records (v1.15's 3,353 records on 2026-11-12 UTC; v1.11's 12,336 on 2026-11-22 UTC), re-read at the lock.
