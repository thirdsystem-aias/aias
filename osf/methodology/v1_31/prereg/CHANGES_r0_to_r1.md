# v1.31 (proposed): changes from DRAFT r0 to DRAFT r1

Written Sat 2026-12-05 by lane C7 (r1 begun Thu Dec 3 at 16:52 CST, stopped at 17:01 CST to save usage, resumed Sat Dec 5 at 08:39 CST; times read from the clock). Source of every change: review R40 of r0 (`_runner_tmp/r1203_ctl_R40/review-v1-31-prereg-r0-dec03.md`, SHA-256 `5a825272a4972b91c690c8a883d7de4db64cf60ce46dc5758c2f57c049b1c6f5`) and the coordinator's brief. r0 (`PRE_REGISTRATION_v1_31_DRAFT_r0.md`, commit `a374f1a`, SHA-256 `b8fe1828…b2b0`) and its companion files are unchanged. No paid call; nothing computed on any answer, judgement or score.

## Blocking

| Item | r0 | r1 | Where |
|---|---|---|---|
| B1 benchmark gap | the guard fired only when H21_Retest was FALSIFIED by its shuffle p, so a primary could be CONFIRMED against a ρ_T whose permutation p was at or above .05 | the guard fires whenever H21_Retest is FALSIFIED, for any reason (ρ_T < 0.30, p_perm,T ≥ .05 or p_shuffle,T ≥ .05), as v1.21 §6's guard does; the p values in a primary's clauses are stated to be ρ_k's | §4.2 |
| B2 simulation criteria | method only; back to Pablo only if the floors failed | nine criteria P1 to P9 with the consequence of missing each, written before any run; scenarios added: drift together with priming (D050P100), a uniform shift with the scale's ends (U100), fewer brands in WN (N070), and lock-time calibration (P9); a preview run on invented worlds (27 rows × 100 collections): P1, P2, P5, P7, P8 met at every noise level, P3 missed in the noisiest world, P4 and P6 missed; two runs per arm meet the criteria that decide whether two runs can lock (P1, P5) | §5, `scripts/simulate_power_v1_31.py`, `scripts/preview_table_v1_31.py`, `dryrun/` |
| B3 run condition | header allowed a run after MARGINAL or UNDETERMINED on Pablo's decision; §4.3 and §14.1 also after FAIL | PASS only, no override in the locked text; a later wish to run is a new pre-registration [pending Pablo] | header, §0, §4.3 case 1, §14.1 item 2, Q2 |
| B4 reserve | judge reserve $13.22 (central); answers could reach $36.78 while J1 alone is $17.19 at the high count, ending in VOID with more than $32 spent | reserve R_J = the larger of the judge's high estimate ($18.18) and a projection from the answers coded so far, never below $18.18; answers stop at $31.82 (A) or $41.82 (B); worst case reserved per request including empty-answer retries and the re-run pass; J1 first, J2 cut before J1; if J1 still cannot cover every window, whole answers are left unjudged in a seeded order; VOID only before the first paid call; no path passes the cap | §6.1, §4.3 cases 2 and 3, §3.3, `cost_v1_31_r1.py` |

## Should-fix

| Item | Change | Where |
|---|---|---|
| S1 lenient benchmark | same-session benchmark added at no cost (H21_Same_WP and H21_Same_WN on run-split sets, the primary's bands); fixed sentence when a CONFIRMED primary meets a FALSIFIED H21_Same; judge batch dates and served IDs recorded per set | §3.4, §4.1, §4.2, §4.3, §7 |
| S2 blinding | anchoring request for r0 and r1 before Mon 2026-12-07 06:00 UTC (coordinator or control chat; this lane does not push); Entry 0 lists R40's eight items plus a ninth on v1.26's scoring on Dec 5 | header, §13, §14.1 item 1 |
| S3 panels and units | both terms of Δ on the panel of the test; S-UNITS3 on units rated in all three sets; a lost model caps only CONFIRMED | §4.1, §4.2, §7 |
| S4 what the primaries test | statements and sentences speak of an added sentence about experience and next purchase; only H21_Valence speaks of mood | §1, §3.1, §4.2, §4.3 |
| S5 fewer brands named | MC_Named with a 75% threshold and a fixed UNDETERMINED sentence | §4.4, §4.3 |
| S6 tie rule reason | r0's reason (a `fit_bt` gap above 1e-12) withdrawn; R40's check (largest gap 2.22e-16 over 2,000 synthetic cases, none split by v1.10's rounding) cited; the 9-decimal step kept for consistency with the Nov 30 convention; S-TIE is v1.10's 12-decimal rule alone; a `fit_bt` identical-record test added to the kit | §2, §7, §14.1 |
| S7 matcher | statement that this study's primary TONE at t5 is not v1.21's series unless v1.21's U0 read the corrected ref; fixed sentence when the primary and S-APOS disagree; J1 judges the added t5 windows of all three runs | §2, §4.3, §7 |
| S8 batch timing | latest planned start Dec 12 under A, Dec 15 under B; rule for a failed or expired batch; the fallback's gap of 32 to 36 days stated | §3.3, §6.2 |
| S9 served IDs | compared with t5's; flag and sensitivity S-SERVED | §3.2, §4.4, §7 |
| S10 ledger | per-paper totals under both packaging choices | §6.1 |
| S11 bundle | own pre-registration kept as default; partners measure S | Q9 |
| S12 small gaps | MC_Prime's bootstrap paired by question; H21_Judge stated weaker than v1.21's H1; t5's usage beside t4's ($26.23 / $46.75 under A); Argon's Batch tier and why it is not used ($2.35 central saving); Argon recorded 0 thinking tokens at t4 and t5, and the cap's coverage of reasoning is checked at the vendor re-read | §4.4, §4.2, §6.1, §3.3 |

## Nits taken

1. "X, not Y" forms in r0's own text rewritten (the locked declaration's wording stays). 2. Contractions used in the plain-words section; the body stays formal, as v1.26. 5. "One to two weeks" replaced by days (6 to 15; 32 to 36 in the fallback). 6. A line on the nouns. 7. W0 plus one sentence at three runs named as P1's fallback option. 8. MC_BrandFree described as still to be run. 9. The coded ref v1.21's U0 reads is recorded at the lock, and PG1's wording follows it. (Nits 3 and 4 needed no change.)

## Open questions

Q1 to Q9 carry R40's answers as defaults, each pending Pablo's ok; Q3 sets out options A ($26.35 / $48.17, cap $50, Batch) and B ($30.15 / $57.10, cap $60, synchronous) as Pablo's choice, both inside the $100 per-paper rule. Q10 is new: it records that the preview misses P6 mainly through the N070 scenario; default: keep P6 as written.

## Not changed

Probes and primes (`probes_v1_31.jsonl`, SHA-256 `e6f8a6cf…cacc`); bands 0.10, 0.25, 0.30; floors; the TONE definition and judges; the COI paragraph (SHA-256 `7210ae6e…7b90`, equal to r0's); r0's predictions (copied verbatim; one dated line added for H21_Same).

## Context recorded

v1.26 was collected and scored on Sat 2026-12-05 (8:17 am CT, commit `400495f` on `coverage-wording-prereg`), as the coordinator reported; this lane did not open its outputs, and r1 takes nothing from them (Entry 0, item 9).
