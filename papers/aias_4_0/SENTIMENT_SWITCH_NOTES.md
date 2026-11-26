# AIAS 4.0: notes for a Sentiment release (not locked; not part of the pre-registration)

Written Thu 2026-11-26 (US Central) on branch `aias-4.0-draft`, with pre-registration r0b. **Working notes only.**

**Why this file exists.** On Thu 2026-11-26, 7:13 am, Pablo set (via the control chat) that the AIAS 4.0 release pre-registration locks before t5's first call (Thu 2026-12-03 06:00 UTC) and is conditional on v1.22's GB = PASS: "with any other GB it never runs". A substitution mechanism for another part therefore cannot sit in the lockable text. r0's Appendix B (the Sentiment substitutions) is moved here unchanged, so that nothing is lost; the pre-registration's §1.4 now gives the Fri 2027-02-19 slot to the next part that passes under its own release pre-registration.

**How to use it.** If GB is not PASS and v1.21's GATE is PASS, a separate AIAS 4.0 (Sentiment) release pre-registration is written from `osf/aias_4_0/prereg/PRE_REGISTRATION_aias_4_0.md` with these substitutions, sent to Pablo, and locked 24 hours later, before that release's own analyses exist; it carries v1.21 §8's binding pre-check first. The pre-build keeps the Sentiment wording (`papers/aias_4_0/tokens_aias4.py`, `PARTS["sentiment"]`; `build_aias4.py --part sentiment`), and the token tests cover both parts.

**Read the block below as r0 wrote it.** Its cross-references ("§1.4's second row", "§1.4's third row", "r1 of the Sentiment version", "this text") point to r0 at `1f4f107`, where §1.4 had a Sentiment row; in r0b, §1.4 has no such row. Seed 430053 is named here only; r0b's pre-registration does not reserve it.

---

Verbatim from `osf/aias_4_0/prereg/PRE_REGISTRATION_aias_4_0.md` at `1f4f107` (r0):

## Appendix B. If Sentiment (v1.21) takes Grounding's place

Applies only under §1.4's second row (GB not PASS; v1.21 GATE PASS). The structure of §2–§17 is unchanged; these substitutions are made at r1 of the Sentiment version (the pre-build switches with `--part sentiment`; every Grounding-only sentence lives in `PARTS["grounding"]`):

1. **Pre-check (v1.21 §8, binding).** "Before any calibration that combines Sentiment with another component, ρ_w(TONE, that component) is computed on the same units under the same bands; FALSIFIED there turns PASS into FAIL." AIAS 4.0 computes ρ_w(TONE_t4, P), ρ_w(TONE_t4, C\*), ρ_w(TONE_t4, Cov\*) on each pair's complete set, first, as v1.21's check. Any FALSIFIED → Sentiment's PASS becomes FAIL, AIAS 4.0 is not Sentiment, and §1.4's third row applies.
2. **Score.** X = TONE_t4 (v1.21 Stage J, t4 re-scored; search off, so §13 item 1 drops), rated by v1.21 §3.3's rule `[r1: path and column]`. G1 = v1.21 GATE PASS (H1_t5, H2_t5, H3_t5, H4 CONFIRMED; H5_t4 not FALSIFIED).
3. **Calibration.** SHRINK uses κ = v1.21's rating floor and the scale's neutral point as v1.21 §3.2 defines it `[r1]`; the selection uses TONE_t5 (v1.21) in A_t5†.
4. **Dissociation.** H4_S_Joint (R_adj of TONE on P, C\*, Cov\*, j = 3, seed 404001); H4_S_Cov_U4 class-bearing as G3 (its pre-check value from step 1 carried if U4 equals that set). **G4 does not exist:** the Preview's Sentiment is v1.11's score applied to t4, not v1.21's tone (Preview §3.4), so it prints no row for TONE; the class rests on G2 and G3. Programme order differs from the Preview's (P → C → R → S → Cov → G): the released order is P → C → Cov → S, so TONE's I-test predecessors are P, C\* and Cov\*.
5. **Wording.** "Grounding" → "Sentiment"; W10 → "Sentiment is AI-judged and provisional until the human-label check (v1.21 LABEL)"; W6 → v1.21 H4 (t4 → t5 retest with the within-answer shuffle null); headlines as §6.2 with "on answers its test had not seen" in place of "on a second wave of answers".
6. **Predictive leg.** `H_Pred_Sentiment_Confirm`, X = TONE_t4, seed 430053, otherwise as Appendix A (v1.20's FALSIFIED was Sentiment Paper A's separability result on the earlier measure; the redesign's PASS is the gate §2.6 reads `[OPEN: confirm this reading of §2.6 at r1]`).
7. **Dates and deposit.** Lock 24 hours after r1 (the day v1.21's GATE = PASS, date `[OPEN]`); ship Fri 2027-02-19. A lock in 2026 deposits to ec6wh; from January 2027 the pre-registration goes to OSF Registries and data, code, paper and report to Zenodo (CLAUDE.md, Nov 25; needs Pablo's Zenodo token and the December test deposit).
