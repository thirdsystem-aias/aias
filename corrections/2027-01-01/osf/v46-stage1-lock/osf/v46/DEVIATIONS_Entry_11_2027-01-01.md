## Entry 11: H4 permutation refits that did not converge; diagnostic reading with converged refits (post-publication; diagnostic only; 2026-12-03)

**Approval.** Pablo Ulpiano González Castro, January 1, 2027, 00:16 CT: “Ya” (yes), in answer to the question “Once you’ve read both files: do you approve the seven interest notes, and publishing everything on January 1 to OSF, the website and GitHub?”

**Status.** Written after publication of the Stage 2 report r2 and brief r2. Diagnostic only. The registered verdicts are those of the single locked scoring run (commit 33e3fbb) and none of them is changed by this entry: no hypothesis, threshold, seed, draw sequence or verdict rule is touched. `score_v0_46.py` is not edited (git blob 393f7b5, SHA-256 a2efd8a6…5363, the same blob at tag `v0.46-stage1-ipa`, at the scoring commit and at c49b569). No model or API was called.

**What was found.** H4 is tested by a Freedman-Lane permutation test: 2,000 draws at seed 460004, each refitting the conditional logit on a permuted design. The locked `h4_test` refits each draw with `clogit_fit(Xs, mask, y, beta0=beta, iters=25, tol=1e-8)`: plain Newton steps from the observed coefficients, with no step control, and it doesn't read the function's convergence flag. In some designs a share of the refits diverge (|β_R| of 1.1e12 or more, log-likelihood at least 2.9e15 below the maximum). A diverged refit with a huge positive β_R counts as a hit (β_R at or above the observed value), so diverged refits inflate the p-value. An independent audit of 3 December 2026 found this in two sensitivity runs; a follow-up the same day replayed all ten H4 tests.

**How the diagnostic reading was made.** Each of the ten H4 configurations was rebuilt exactly as `sensitivities()` builds it (main, S-COI, S-Recall, four S-LOCO runs, three S-Model runs) and replayed on the locked draw sequence. Check: the replayed locked p equals the published p exactly in all ten. Each draw was then fitted twice on the same permuted design:

- *Locked refit:* the locked call itself. A hit is β_R ≥ observed β_R − 1e-12 and NaN is a non-hit, as in the locked code.
- *Converged refit:* damped Newton (step halving on the log-likelihood), started from the locked refit when its flag says converged and its result is finite, otherwise from the observed coefficients, with zero as a fallback.

*Convergence rule.* A locked refit is taken as converged when the locked function's own flag is true (a Newton step with max |step| < 1e-8 within the 25 steps), and as diverged when its log-likelihood is more than 1e-6 below the certified maximum or is non-finite. A converged refit is certified when every coefficient is finite, max |gradient| ≤ 1e-6 and the smallest eigenvalue of the information matrix is above 1e-8; the conditional-logit log-likelihood is concave, so a certified stationary point is the unique maximum. All 20,000 converged refits were certified (largest |gradient| 1.3e-13; smallest eigenvalue 2.35). Every draw whose locked flag was false was fitted a third time from zero with scipy `minimize(method="trust-exact")`: 0 hit disagreements, largest |Δβ_R| 2.4e-8. Where the locked flag says converged, locked and certified coefficients agree within 3.6e-15. In these data the flag and divergence coincide exactly: every refit flagged as not converged had diverged.

**Results (diagnostic reading; the "published" columns are the registered values and stand).**

| H4 test | n | OR_R | Published p (registered verdict) | Locked refits that diverged, of 2,000 | Locked hits | Hits from diverged refits | Hits with converged refits | p with converged refits (MC SE) | Verdict rule applied to that p |
|---|---|---|---|---|---|---|---|---|---|
| Main | 510 | 2.17 | 0.0165 (CONFIRMED) | 1 | 32 | 0 | 32 | 0.0165 = 33/2,001 (0.0028) | CONFIRMED |
| S-COI | 510 | 2.04 | 0.0240 (CONFIRMED) | 0 | 47 | 0 | 47 | 0.0240 = 48/2,001 (0.0034) | CONFIRMED |
| S-Recall | 510 | 2.17 | 0.0165 (CONFIRMED) | 1 (design identical to main) | 32 | 0 | 32 | 0.0165 | CONFIRMED |
| S-LOCO without skincare | 366 | 3.25 | 0.0670 (MARGINAL) | 218 | 133 | 100 | 33 | 0.0170 = 34/2,001 (0.0029) | CONFIRMED |
| S-LOCO without cosmetics | 376 | 2.36 | 0.0700 (MARGINAL) | 40 | 139 | 19 | 120 | 0.0605 = 121/2,001 (0.0053) | MARGINAL |
| S-LOCO without cars | 402 | 1.68 | 0.0850 (MARGINAL) | 0 | 169 | 0 | 169 | 0.0850 = 170/2,001 (0.0062) | MARGINAL |
| S-LOCO without spirits | 386 | 1.97 | 0.0290 (CONFIRMED) | 0 | 57 | 0 | 57 | 0.0290 = 58/2,001 (0.0038) | CONFIRMED |
| S-Model Claude Fable 5.2 | 180 | 1.73 | 0.0650 (MARGINAL) | 0 | 129 | 0 | 129 | 0.0650 = 130/2,001 (0.0055) | MARGINAL |
| S-Model Gemini 4 Carbon | 154 | 1.79 | 0.0640 (MARGINAL) | 0 | 127 | 0 | 127 | 0.0640 = 128/2,001 (0.0055) | MARGINAL |
| S-Model GPT-6.2 Astra | 176 | 3.92 | 0.0835 (MARGINAL) | 405 | 166 | 160 | 6 | 0.0035 = 7/2,001 (0.0013) | CONFIRMED |

Totals: 664 of 18,000 refits diverged across the nine distinct designs (665 of 20,000 counting S-Recall's copy of main). None was non-finite. Hits lost with converged refits: 279 (160 + 100 + 19). Hits gained: 0. OR_R and every other point estimate are unchanged: all ten observed fits converged (`"converged": true` in `v46_results.json`).

**Reading.** (1) The main H4 is unaffected: one refit of 2,000 diverged, it was a non-hit either way, and p is 0.0165 with or without it. H4 stays CONFIRMED. (2) Three sensitivity p-values move. Two cross the verdict rule's line: S-Model GPT-6.2 Astra (0.0835 to 0.0035) and S-LOCO without skincare (0.0670 to 0.0170) read CONFIRMED with converged refits where the registered run gave MARGINAL. S-LOCO without cosmetics (0.0700 to 0.0605) stays MARGINAL. (3) With converged refits, H4 is MARGINAL in 2 of the 3 single-model runs (Claude Fable 5.2, Gemini 4 Carbon) where the report counts 3 of 3, and in 2 of the 4 leave-one-category-out runs (without cosmetics, without cars) where it counts 3 of 4. The Section 11.3 list of verdict changes against the main result would hold 5 items in place of 7. (4) H1, H2, H3 and H5 don't use this test.

**Effect on inference.** None on any registered verdict. H4's reading as weak evidence was fixed in the Stage 1 text before the data (Section 4.3: low power, and an upward bias of OR_R when Presence is re-measured with noise). It doesn't rest on the sensitivity counts and stays. What changes is the supporting clause: the sensitivities add less to that caution than the published counts say. OR_R is at or above 1.68 in every sensitivity, and with converged refits H4 falls short of the rule in 4 of the 7 single-model and leave-one-category-out runs, where the published count is 6 of 7. The published sentences that carry the counts are listed in the dated note that goes with this entry.

**Entry 10, item (ii).** Entry 10 recorded that the scoring run printed one numpy RuntimeWarning (invalid value in sqrt, `score_v0_46.py` line 259) and that no reported standard error is non-finite. Both statements are accurate. A replay with warnings captured per draw shows where the warning came from: every draw that raised it, and every non-finite standard error, belongs to a diverged refit (main: 1 warning, at draw 1230; without cosmetics: 21 warnings and 40 non-finite standard errors; without skincare: 53 and 209; GPT-6.2 Astra: 48 and 405). Python prints such a warning once per code location and the main H4 runs first, so the single printed warning fits main draw 1230.

**Not affected.** The Entry 10 bootstrap refits (D2 and D3) use the same `clogit_fit` with a warm start and 60 steps and recorded 0 non-converged and 0 non-finite draws of 10,000 in each use. The Stage 1 power simulation uses a different fit (scipy BFGS from zero on a two-parameter model) and was not replayed. No other scorer on any branch head or on disk calls `clogit_fit` or forks `score_v0_46.py` (tags were not searched in full).

**Files.** Replay script `k4_replay_v46.py`; merged output `k4_replay_v46.json` (SHA-256 c7fec2a02a7f2e8897a3f9d29d92d87e983165877c41dfed1cc57bb0aedecc42); per-draw tables `draws/<config>.csv` (9 files; GPT-6.2 Astra 58a60315…680e, without skincare 5498fc58…e7d5); warning check `k4_warning_check_v46.py` and `k4_warning_check_v46.json`. They are deposited with this entry, byte-identical, beside the Stage 2 files (OSF folder `v46-stage2`, `osf/v46/diagnostics/entry11/`). This entry itself goes into `osf/v46/DEVIATIONS.md` in the OSF folder `v46-stage1-lock`, as that file's next version. Inputs: `v46_results.json` SHA-256 2ca4d9af…b9e9, from a `git archive` of c49b569.

**For later scorers.** A scorer that refits inside a resampling loop refits with step control (or from zero), checks convergence, and records the draws that didn't converge, as Entry 10's bootstrap already does.

---
*Below this line: for the control chat. Not part of the entry.*

## Changes from r0 (review R27 of 3 December 2026)

- B2: "Effect on inference" says "weak evidence" is the locked Stage 1 reading and stays; the 4 of 7 against 6 of 7 count is kept.
- B3: deposit locations name the two real OSF folders.
- S16: the scope of the search is stated (branch heads and disk; tags not searched in full).
- N5: the heading keeps its colon.
- Status: waiting for Pablo's approval line. Every figure was checked by review R27 against `k4_replay_v46.json`.
