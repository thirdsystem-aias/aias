# v1.28 pre-registration: changes from DRAFT r0 to DRAFT r1

Lane C3b of the control chat, Thu 2026-12-03, from about 3:37 pm CT. Source of the items: review R12 (`_runner_tmp/r1203_ctl_R12/review-v1-28-prereg-r0-dec03.md`, finished 3:36 pm CT; 2 blocking, 11 should-fix, 12 nits, five open questions). r0 (`PRE_REGISTRATION_v1_28_DRAFT_r0.md`, SHA-256 `fabc0b181c23bbdcbeb837b17d19327b4f779f4fbc3f564173868250b53bd2f3`) is unchanged. Every item was accepted; where r1 did something other than the review's literal suggestion, the reason is given. r1 is **not lockable** yet (its first section and §13 say why).

## Blocking

**B1 (identity-load ties; G-P2 forbade the fix).** Done.
- §4.1, change **C1** (also listed in §0 "Stated changes from the imports"): identity load is the exact rational (k_cult·n_cat − k_cat·n_cult)/(n_cult·n_cat), and π̂ the exact (k_cat + k_cult)/(n_cat + n_cult), each converted to the nearest double once (`score_v1_28.il_exact`); everything else is v1.19's `il_from_t4` line for line, with the category set as a parameter. Equal identity loads get bit-identical doubles and tie in `rankdata`; different ones keep their order. v1.19's `h35` stays unchanged and is called on these inputs.
- Why not the review's two literal options: ranking on the integer numerator works within a category but the value would no longer be identity load on its own scale; rounding to 12 decimals still splits an exact tie whenever the two noisy doubles fall on either side of a rounding boundary. The exact conversion has neither problem and keeps `h35` unchanged.
- The same paragraph decides Cov\*: **left as Paper A computes it, unrounded** (a fitted value with no exact form; rounding it would break G-P5). The excess profile is also unrounded. P_N3 for the new units is computed exactly as well, because C_P/3 and π̂ can tie exactly.
- G-P2 (§8) now reads: the same 72 units, the same eligible set, every identity load and π̂ within 10⁻¹², and v1.19's recorded counts (51; 26; 6 / 12 / 8). The SCORED_ONCE record now holds the Python, numpy and scipy versions (§8 step 5).
- **The check asked for: did B1's float-tie behaviour affect any value v1.19 published? No.** Run in scratch on v1.19's own locked inputs (the 18 blobs of v1.19's run log, every SHA-256 verified; `score_v1_19.py` `7bbf6b1c…4242` and `score_v1_12.py` `f7689898…9d20` unchanged; Python 3.14.4, numpy 2.4.4, scipy 1.17.1; no model call; script and output committed as `prereg/b1_stage_v1_28.sh`, `b1_tie_check_v1_28.py`, `b1_tie_check_v1_28.json`). Findings: t4 has 27 answered calls per channel in each trio category; both versions give the same 72 units, the same 51 eligible units and bit-identical π̂; 9 eligible units' floating-point identity loads differ from the exact double (at most 1.1×10⁻¹⁶); the 51 hold 7 exact tie groups (15 units), 2 of which the floating-point version splits (5 units); among the 26 paired units 2 change within-category rank (v0.21 L'Oréal Paris and Pat McGrath Labs), so the ρ_w that `h35` computes in memory before its floor check differs between the versions by more than 10⁻¹² (value not recorded). All nine H35 paths v1.19 ran (primary, S-COI, S-Floor6, five S-LOCO, S-C3) return identical output under both versions, equal to the published verdicts and counts (all UNDETERMINED below the floor); S-IL-t1 uses integer counts and is unaffected. On the 27 × 27 grid, 40 of the 55 exact values map to more than one double (the review's figure, reproduced). So the problem was real in v1.19's statistic and was masked by the floor.

**B2 (drop rule pointed to a fallback the design does not have).** Done: §9 is v1.28's own rule, the same for each of the three models. (1) A model under 90% of its 360 calls answered leaves the primary panel. (2) Rating rule: n_b ≥ 14 on the remaining models and at least 2 of them naming the unit (with two models, both); the floor is not lowered. (3) Identity load is recomputed on the same remaining models (both sides on the same models, as in v1.19); identity load on all three archived models is a sensitivity (S-IL-N3). (4) With two models, CONFIRMED, CONFIRMED_REVERSED **and FALSIFIED** are reported as MARGINAL with the label "two-model panel" (uncapped word beside it); the cap also covers the robust cell, the cue-type test and the pooled test (whose trio part is recomputed on the same two models); fewer than two models → UNDETERMINED. (5) A replaced model (v0.45 §4.3's rule, DEVIATIONS entry first) leaves the primary like a dropped one; the replacement's Coverage answers are a labelled sensitivity (S-Replacement, "mixed models"), never part of the primary. (6) Drops are decided from MC_Complete before any statistic and written to SCORED_ONCE. Code: `score_v1_28.panel_after_checks`, `apply_cap`; the dry run exercises all four cases.

## Should-fix

| Item | What r1 did |
|---|---|
| S1 two departures in D4 | D4, §4.2 and §12 item 8 state both departures ("in the US"; "Name several." for "Name several brands."), quote v1.26 §3.1 on the market cue, and §12 item 9 lists wording among the pooled test's differences. |
| S2 "unchanged" over a rewritten clause | §5 heading now names the stated changes C1 and C2; the floor clause is marked "[changed, D6]" with v1.19 §6.3's sentence quoted beside it; §1 item 4 quotes v1.19 too. |
| S3 no check that identity load carries signal | New MC_IL_Reliability (§6.1): run-level identity load, mean pairwise within-industry ρ_w stepped up to three runs by Spearman-Brown, floor 0.50 [proposed]; below it every verdict carries "identity load below the reliability floor in these industries: not interpretable". It never reads Cov\*. v0.44 §3.2 item 4 is quoted in §2 and used in §12 item 1; the wording of a FALSIFIED is fixed in §5. The floor 0.50 is this lane's proposal, chosen without data; Pablo may change it before the lock. |
| S4 "99.9% of draws reach 45" | Removed. §3 keeps the bootstrap figures but lists the three caveats with the stress case (46.7), the leave-one-category-out errors, and descriptive 6's non-registry counts (re-read from `v44_verdicts.json` at `306af42`: they match the review); a fourth point from the kit's dry run: 45 units spread as projected leave hotels (4) and grocery (3) under 5, so 38 remain and every such synthetic world was UNDETERMINED. |
| S5 below-floor and missed-window paths | §4.5: no second or top-up collection is pooled into the test; if both windows pass unused the study is reported as not run and any later attempt is a new pre-registration; the gap is about six weeks under the fallback. §12 item 3 updated. |
| S6 COI screen narrower than Part F | Done as far as one lane could (DEVIATIONS Entry 0, draft): Part F's four checks quoted and run, plus supply and retail, with sources and dates. Result: no ownership tie, no Korean distribution tie found, no Harman brand; **twelve agency-tie units, eleven brands** (GRO01 Kroger and PHA06 Kroger Pharmacy, HOT03 Choice Hotels, HOT05 IHG, INS13 Nationwide, QSR02 Starbucks, QSR06 Dunkin', QSR08 Burger King, QSR09 Subway, QSR10 Domino's, QSR13 Popeyes, QSR14 Pizza Hut; agencies Cheil Worldwide, Iris, McKinney; most found on the agencies' full client lists with years); supply or partnership with Walmart, Kroger (two units) and IHG beside v0.44's CVS and Express Scripts; one retail channel (a Chanel boutique in a Samsung-affiliated duty-free shop). S-COI is keyed by `unit_id`, the keys are checked against the registries (`coi_screen_v1_28.py`: all real) and by a new gate G-P6. **OPEN:** per-brand searches for every unit and agency, and the Korean distributor of each fashion and apparel unit (what closes them: Entry 0). |
| S7 branch base lacks most inputs | §0 says every such input is read by blob at a pinned commit with its SHA-256 in the lock manifest; §8 lists them. The r1 scripts already read v0.44's files that way (`build_probes_v1_28.py`, `coi_screen_v1_28.py`, `phase_b_reask_cost_v1_28.py`). |
| S8 no rule for a bad v1.26 result | §5: mechanical label "conditional on v1.26's FALSIFIED (or UNDETERMINED) study verdict", and "v1.26 not scored when v1.28 was scored" if no v1.26 verdict file exists; §8 step 5 orders the scoring after v1.26's verdict file, with a cutoff of 2027-01-31. |
| S9 situation sets and no independent check | The 112 situations are drafted (§4.2, `probes_v1_28.*`). Rule R12 defines the independent AI check (GPT-6.2 Sol, another provider than the drafter and outside the panel; blind; JSON extraction rule; agreement % and Cohen's κ; pass rule, redraft and re-check at most three rounds; κ ≥ 0.80; cap $2.00; no human check). The 24-hour clock starts only after it and a review lane. Its spend is before the lock, so it needs Pablo's explicit ok (D13); it ran here only as a dry run on fake replies. |
| S10 checks without consequences | §6.1 has a consequence column: MC_Complete 98% flag only (90% per model → §9); MC_Served, MC_Settings, MC_Window failures are missing cells; MC_Truncation flag only (answers kept); MC_RegistryShare flag; MC_NamingRate label; MC_Situation exclusion; MC_IL_Reliability label. |
| S11 Opus option conflicts with the budget rule | D3 keeps the option as the alternative and states both points (one flagship per provider; no Opus identity-load answers, so S-C3 would pair panels); the default is N3 only; S-C3 is listed as not carried. |

## Nits

| Item | What r1 did |
|---|---|
| N1 v1.27 now used | §0: branch `predictive-past-prereg` holds `osf/methodology/v1_27` (`cef28af`, `077d36b`); number re-checked at about 4:00 pm CT (no tag, no branch, 369 origin refs, none with 1.28). |
| N2 names outside §10 | §13 no longer names the agencies; the note in §10 now says Samsung-group company names appear only in §10 (checked by a search of r1). |
| N3 "the three current models" | Now "Paper A's panel N3". |
| N4 07:05 UTC | §2: 06:08 to 07:06 UTC, last Phase B record finished 07:06:13 UTC. |
| N5 three tier words | R5 names the four tier codes L, C, S (smaller brand), G (ghost). |
| N6 D5's alternative cost | D5 and §4.4: about $13.62 at December standard prices on v0.44's recorded Phase B tokens (estimate; `phase_b_reask_cost_v1_28.py`, which first reproduces the recorded $9.27); v0.44's own estimate kept beside it. |
| N7 design-rules table | §15. |
| N8 pooled test mixes four things | §12 item 9 lists wording, coder, time gap and q5 beside the "not blind" label; §5 points to it. |
| N9 "imported unchanged" loops | §6.2 says the kit re-implements the loops over the eight industries and v1.28's keys; §5 notes h35's "fewer than 3 trio categories" reason string. |
| N10 call_ids and reviewers' records | §7 gives `CVF\|B\|CVF_B_q1\|gemini-4-argon\|S0\|3` and `CVF\|B\|CVF_B_q2\|gemini-4-argon\|S0\|3` (found from the raw record's call-id field only) and the records of R12 and C3b. |
| N11 dry run changes no rule | §13 item 4. |
| N12 weak evidence under 0.15 | §5: within-category bootstrap 95% interval beside each ρ (seed 128950) as a descriptive; §12 item 6 cites the dry run (synthetic weak worlds gave FALSIFIED in 5 of 10 at 60 units and 6 of 10 at 79). |

## The five open questions (each now "default, pending Pablo's ok")

1. All eight industries (D2) and no Claude Opus 5.5 beside Fable (D3).
2. Add "in the US" (D4), with both wording changes disclosed (S1).
3. Reuse the Nov 24 identity-load answers (D5), hash-pinned (§8 table), with MC_IL_Reliability (S3) and the gap stated (S5).
4. Drop a category under 5 units (D6), the clause labelled as changed (S2).
5. Keep the Denon and Jack Daniel's disclosures (D12) and add in the paragraph: "No v0.19 or v0.23 unit enters any v1.28 test; the v0.19 and v0.23 items are kept so that this declaration matches the Coverage record of v1.12, v1.19 and v1.26."

## Before-lock work r0 listed (§13 of r0), and its state

| r0 item | State at r1 |
|---|---|
| 1 Situation sets | Done: 112 situations and 8 controls; MC_BrandFree 0 hits with v0.44's matcher (274 aliases, 159 units, 20 other names); lexical R5, R6, R9 screens 0 hits; balance and lengths pass. R12 check: OPEN (needs Pablo's ok). |
| 2 Kit | r1: `acquire_v1_28.py` (specs, guard, window, one-collection and v1.26 checks; dry run on fake providers: 1,080 specs, pause after 133 calls at $80.15, stop after 165 at $99.37 in the worst case, as r0 computed); `score_v1_28.py` (exact identity load, P, reliability, drop rule, labels, S-COI keys, verdicts through the imported h35; dry run on synthetic data only); `check_situations_v1_28.py` (dry run). OPEN for r2: the scorer's loader into Paper A's functions with an end-to-end synthetic test, and the `--collect` wiring. |
| 3 Agency-tie screen | Done with OPEN parts (S6). |
| 4 Declarations | The OPEN clause is replaced by the screen's result; the v0.19 and v0.23 items kept with the added sentence. |
| 5 Prices and models | Re-read on the vendors' pages at about 3:45 pm CT: all unchanged (Fable 5.2 $8 / $40; GPT-6 Astra $10 / $50; Gemini 4 Argon $4 / $20 from Dec 1; Opus 5.5 $4 / $20); no panel model deprecated; `cost_v1_28.py` needs no rerun (`model_verification_v1_28.json`). |
| 6 OSF check | OPEN (no OSF call allowed in this lane). |
| 7 Number | Re-checked (N1); re-check again at the lock. |
| 8 Coordinator confirmation | OPEN; this lane's record is in §7. |

## Where this lane did not follow a suggestion to the letter

- B1: exact conversion instead of integer ranking or 12-decimal rounding (reasons above).
- S3: the review offered split-half agreement "for example"; r1 uses the three run pairs with a Spearman-Brown step, because v0.44 has three runs and no natural question split inside a channel of three questions.
- S6 and S9 are only partly closed, for the reasons in the table (no per-brand search pass; no paid call before Pablo's ok).
No review item was rejected.
