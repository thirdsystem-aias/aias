---
title: "AIAS v0.50: Predictive validity on the monthly snapshots. Does Presence lead or lag the next three months of US search interest?"
subtitle: "Pre-registration DRAFT r0 (not locked)"
date: "Thursday, December 3, 2026"
---

AIAS™ Measurement Program, Third System™. Full study list **#62**, "Predictive validity, all six parts, on the monthly snapshots" (validated-release track). Pre-registration **DRAFT r0**, written Thu 2026-12-03 (afternoon, US Central) by lane C5 of the control chat. Nothing is locked: there is no tag, no OSF deposit, no search-interest request and no paid call. Branch `snapshots-predictive-prereg`, from `3ed9e1d` (v0.43's Stage 1 scoring commit, which holds v0.43's locked plan, kit, bundles and terms and no monthly snapshot). Study id **v0.50 is provisional** (§0).

Pre-registrant: Pablo Ulpiano González Castro.

**Marks.** **OPEN** = not settled in r0; each is closed before the lock (§14). **[proposed]** = a value or rule this draft chose; it stands as written at the lock unless a later draft changes it.

## For Pablo: what this is, in plain words

v0.43 stores one Google Trends pull of its 112 brands on the first day of each month, from Dec 1, 2026 to May 1, 2027, and doesn't analyse those pulls for its Stage 2 (v0.43 §4.5). This study is the one that analyses them. It asks whether a brand's AIAS scores in mid-November say anything about how its US search interest moves over the next three months, from Nov 8, 2026 to Jan 30, 2027.

Stage 1 of v0.43 (past data) came out against the "AI leads demand" account. Brands with higher June Presence went on to *lose* search interest by November, relative to brands of the same category and search level (ρ = −0.186, FALSIFIED; −0.219 with the momentum control, FALSIFIED and REVERSED). That is what the opposite account, "AI lags", predicts. This study tests both accounts forward, on weeks nobody has looked at, with the current models' scores.

- **What it adds to v0.43 Stage 2.** Its own outcome weeks: Nov 8 to Jan 30 here, while Stage 2 owns Feb 7 to Mar 6, and the week between belongs to neither. Three horizons (4, 8 and 12 weeks) where Stage 2 has one (17 weeks). The lag account as a hypothesis with its own verdict. The current panel's Presence as the primary predictor, with Consistency, Coverage and, if Grounding passes its gate, Grounding on the same weeks.
- **Data and cost.** No model call. The Dec 1 snapshot is stored, and the Jan 1 and Feb 1 snapshots are scheduled, all under v0.43. The default design adds two pulls of v0.43's 28 request bundles on Tue Feb 2 and Wed Feb 3, 2027 (56 Google Trends requests through SerpAPI, which v0.43 runs on the free plan). That gives three pulls on the same date range, like v0.43's own design, and a result about Thu Feb 4. Without them (choice 2) the study uses the Feb 1 and Mar 1 snapshots, with the Mar 1 one cut at Jan 30, and reports about Tue Mar 2.
- **What it can say.** With about 105 brands it detects a lead association of about 0.25 roughly four times in five. It can't show that there is *no* association: at this size the 90% interval is too wide for that (§5).
- **Expectation, given Stage 1.** Lead FALSIFIED is the likelier verdict; the lag verdict is open.

### Choices for Pablo (each has a recommendation; silence = the recommendation)

1. **Study number v0.50.** Recommended: yes (§0).
2. **Design B** (the Feb 1 snapshot plus two new pulls on Feb 2 and 3; result about Thu Feb 4) **or Design A** (snapshots only: Feb 1 and Mar 1, the Mar 1 pull cut at Jan 30; result about Tue Mar 2). Recommended: B. It has three pulls like v0.43, it never opens a file that holds a Stage 2 week, it reports a month earlier, and it costs nothing (§3.2, §6).
3. **Lead and lag as two directional hypotheses on one statistic, both primary.** Recommended: yes (§4.1, §4.2).
4. **Primary predictor:** current-panel Presence at t₄ (P_new, the same numbers as AIAS 3.0's released P), with legacy Presence at t₃ as a secondary bridge to Stage 2's primary. Recommended: yes.
5. **Parts:** Consistency and Coverage verdict-bearing; Grounding only if v1.22's GB = PASS; Sentiment descriptive only (v0.43 §2.6's rule, the same default as the AIAS 5.0 r0 open question 5); Ranking stays within Presence. Recommended: yes.
6. **The "echo" question** (does Presence match last year's search level better than this autumn's or this winter's) as a descriptive without a verdict, as review R17 advised for v1.27. Recommended: yes.
7. **Lock by Fri Dec 18** (STILL_NEEDS row 21), and in any case before Fri Jan 1, so that only one snapshot exists at the lock. Recommended: yes.
8. **Joint reading with Stage 2 and the counting rule** (§4.5): the two are never counted as two independent tests. Recommended: yes.
9. **Run only after every v0.43 Stage 2 amendment is deposited or declared not made** (a closure record), or after Stage 2's first pull, so that no amendment is written after this result is known. Recommended: yes.
10. **COI text:** v1.26 §10 (the v0.41 SSRN text) with three listed changes (§10). Recommended: yes.

## 0. Status, scope and lineage

| Field | Value |
|---|---|
| Status | DRAFT r0, Thu 2026-12-03. Not sent, not locked. |
| PHASE_ID | v0.50, provisional. Checked Thu 2026-12-03, 15:48 CST: no tag, no local or origin branch and no `osf/v50` folder on any ref; the roadmap's v0.50 line is the provisional Ranking-typology slot, closed with Ranking on Nov 12 (the roadmap gives each phase "the next free number when it is scaffolded"). Taken nearby: v0.47 (t₆, provisional), v0.48 (Option B, tag `v0.48-prereg-r1`), v0.49 (#63, draft r0 of Dec 3); methodology numbers v1.27 (#60 draft), v1.28 (draft r0 on branch `il-coverage-followup-prereg`) and v1.29 (lane C4's pick). Re-checked at the lock. Seeds (§2) stay if the number changes. |
| Study list | #62, "Predictive validity, all six parts, on the monthly snapshots", goes in "Validated AIAS 5.0" (list estimate 4/23/2027). STILL_NEEDS (`papers/aias_5_0/STILL_NEEDS_aias_5_0.md`, branch `aias-5.0-draft`, `b1b024a`) row 21 and item B2: "pre-register by ~Fri 12/18 (*proposed*)", run "~Tue 3/2 (*proposed*, after the Mar 1 snapshot)". "All six parts" predates the Nov 12 renaming: five parts remain, with Ranking reported within Presence. |
| PHASE_TYPE | Validity study on scheduled search-interest data. No model call. The default design adds two Google Trends pulls (56 requests on the free plan, §6). |
| Relation to v0.43 | v0.43's locked header (tag `v0.43-prereg-r1`, `8c96d9c`) calls its Stage 2 "the Presence and Consistency part of #62". This study is the rest of #62: the analysis of the monthly snapshots that v0.43 §4.5 stores ("stored, and not analysed for Stage 2"). It changes no locked text of v0.43, adds nothing to Stage 2 and is not an amendment under v0.43 §2.6. |
| Inherits, unchanged | From v0.43 (locked at `8c96d9c`; kit and run-time records at `3ed9e1d`): the 112 units (`osf/v43/registries/units_v0_43.csv`), bundles (`bundles_v0_43.json`, SHA-256 `7d6b08ca…`), terms (`terms_v0_43.json`, `2e83420f…`), request parameters (§4.1), re-send rule (§4.4), the definitions of §2.1 (windows, change, level, momentum, seasonal adjustment, ρ_pw\|Z, permutation p, bootstrap, minimum n, verdict rule and the REVERSED label), the definedness, combination and chaining rules (§5.2 with clarifications C1 to C8 and DEVIATIONS Entry 1's C11), and the functions of `trends_common_v0_43.py` and `score_v0_43.py`, imported, never copied or edited. |
| Context | v0.43 Stage 1, scored once at `3ed9e1d` (`osf/v43/v43_stage1_run_log.md`): H_Pred_Presence FALSIFIED (ρ −0.186, n 105); H_Pred_Presence_SA FALSIFIED (−0.147, n 101); H_Pred_Presence_Momentum FALSIFIED, REVERSED (−0.219, n 103); H_Pred_Consistency UNDETERMINED (0.064, n 52); MC_Concurrent 0.416 (n 112); MC_PullReliability 0.949. Public since Nov 15 (review R17 of Dec 3, citing lane R10). |
| Design rules | The seven rules for outcome-study pre-registrations (CLAUDE.md, S&P lessons, rule 6), checked in §11. |

## 1. Research questions

- **RQ1 (lead or lag).** At equal mid-November search level, do brands with higher current-panel Presence gain US search interest over the next 12 weeks (the lead account of v0.43 §1), or lose it (the lag account), relative to brands of the same category?
- **RQ2 (beyond momentum).** Does the answer hold when the brand's search trend over the 12 weeks before is held equal?
- **RQ3 (own season).** Does it hold against the brand's own change over the same weeks a year earlier?
- **RQ4 (horizon).** How does the association move between 4, 8 and 12 weeks? (descriptive)
- **RQ5 (parts).** Do Consistency, Coverage and Grounding say anything about the same change beyond Presence and search level?
- **RQ6 (panels).** Does the legacy panel's Presence (t₃) give the same answer on these weeks? (bridge to Stage 2's primary)
- **RQ7 (echo).** Does Presence line up better with last year's search level, this autumn's, or this winter's? (descriptive)

## 2. Definitions

As v0.43 §2.1 unless stated here.

- **Units and substrates.** The 112 units of v0.43: v0.19 audiophile headphones 16, v0.20 skincare 24, v0.21 cosmetics 24, v0.22 automotive 24, v0.23 premium spirits 24. Rare Beauty is a unit in v0.20 and in v0.21. v0.23 brands keep their codes (S01 to S24) in every output.
- **Weeks and windows.** A week runs Sunday to Saturday. W(e) = the four complete weeks ending on Saturday e. S_b(W) = the sum of unit b's four weekly index values in W, inside one request.
- **This study's windows.** Every date below is computed with v0.43's own `window_starts`, `shift_weeks` and `last_saturday_before` by `prereg/windows_v0_50.py` (output `prereg/windows_v0_50.json`), which also asserts that each end is a Saturday and that no v0.50 outcome week touches Stage 2's end window.

| Window | Ends (Saturday) | Weeks | Role |
|---|---|---|---|
| B | 2026-11-07 | 2026-10-11 to 2026-11-07 | base; the same window as v0.43 Stage 2's W_base |
| E1 | 2026-12-05 | 2026-11-08 to 2026-12-05 | 4-week horizon |
| E2 | 2027-01-02 | 2026-12-06 to 2027-01-02 | 8-week horizon |
| E3 | 2027-01-30 | 2027-01-03 to 2027-01-30 | 12-week horizon (primary) |
| PRIOR | 2026-08-15 | 2026-07-19 to 2026-08-15 | momentum control: 12 weeks before B, as the outcome runs 12 weeks after it |
| B′ | 2025-11-08 | 2025-10-12 to 2025-11-08 | B one year (52 weeks) earlier |
| E3′ | 2026-01-31 | 2026-01-04 to 2026-01-31 | E3 one year earlier |
| Stage 2's W_end (not v0.50's) | 2027-03-06 | 2027-02-07 to 2027-03-06 | v0.43 §2.4, for reference only |

- **Change (outcome).** Y_h = ln[(S_b(E_h) + 1) ÷ (S_b(B) + 1)] inside one request, so it doesn't depend on the request's scale. Defined in a pull if S_b(B) + S_b(E_h) ≥ 4 in at least one of b's bundles; for a unit in two bundles, the mean of the values from the bundles that meet the rule (C3). Combined over pulls as the mean over the pulls in which it is defined; undefined if defined in fewer than two pulls (§5.2). **The primary outcome is Y12 = Y_3 (B → E3).**
- **Seasonally adjusted change.** Y12^SA = Y12 − Y12′, with Y12′ the same change one year earlier (B′ → E3′); defined where both are.
- **Level (control).** L_b = the within-substrate rank of b's chained level over B, averaged over pulls (§5.2, C4).
- **Momentum (control).** M_b = ln[(S_b(B) + 1) ÷ (S_b(PRIOR) + 1)], with the same definedness and combination rules.
- **One code path.** Each quantity above is exactly what v0.43's `pull_stats` and `combine_pulls` return when given the stage `{"prior": 2026-08-15, "base": 2026-11-07, "end": E_h}` (`pull_stats` accepts a stage dictionary as well as a stage number). The scorer passes that dictionary and changes no function (§7, V-P4).
- **Predictors.** P_new (Presence on the current panel at t₄), P_t3 (legacy Presence at t₃), C\*_t4 (Consistency), Cov\*_t4 (Coverage), G\*_t4 (Grounding); sources, counts and conditions in §3.3. P_new = 100 · (r + 2π̂)/3 on N3 without search (S0), v0.43 §2.1's definition.
- **ρ_pw|Z.** v0.43 §2.1 in its centred form (C1): within each substrate, Y, X and each control are ranked (average ranks); the ranks of Y and of X are each regressed by ordinary least squares on an intercept and the control ranks; the residuals are pooled over substrates; ρ_pw|Z is Pearson's r of the pooled residuals.
- **Permutation p and bootstrap.** As v0.43 §2.1 and C6: within-substrate shuffles of X's residuals, 10,000 draws, p one-sided in the test's direction with the two-sided p reported; units resampled within substrate, 10,000 resamples, percentile 90% and 95% intervals; one generator per test, permutations first, then bootstrap; a resample with undefined ρ is dropped and counted.
- **Seeds.** 500041 (primary pair), 500042 (momentum pair), 500043 (seasonal pair), 500044 (legacy pair), 500045 (Consistency), 500046 (Coverage), 500047 (Grounding), 500048 (manipulation checks, in §4.4's order), 500049 (descriptives, in §7's order), 500050 (sensitivities, in §7's order); 500090 generates the synthetic worlds of the r0 identity check only (lag rule below). Checked on Dec 3 with `git grep` over every local branch for six-digit numbers 500000 to 500099 in `.md`, `.py` and `.txt` files: the only hits are v1.22's withdrawn "seed + 500000" text. v0.43 and its two deposited amendments use 430041 to 430052, and AIAS 5.0 r0 proposes 430053 and 430054 for its Appendix A variants; t₆ (draft) uses 470041 to 470047, v0.49 (draft) 4900NN, AIAS 5.0 r0 505000 to 505099.
- **α.** 0.05 per test, no multiplicity correction; every test is reported.
- **Minimum n.** A Presence test with fewer than 60 units with a defined outcome, or a rated-only test (C\*, Cov\*, G\*) with fewer than 30, is UNDETERMINED (v0.43 §2.1).
- **Lead rule (v0.43 §2.1, unchanged).** CONFIRMED if ρ ≥ 0.15 and one-sided p (positive) < 0.05 · FALSIFIED if the upper end of the 90% interval is below 0.10 · MARGINAL if ρ > 0 and p < 0.10, and neither of the above · UNDETERMINED otherwise. Label REVERSED if ρ < 0 with two-sided p < 0.05.
- **Lag rule (the mirror image).** CONFIRMED if ρ ≤ −0.15 and one-sided p (negative) < 0.05 · FALSIFIED if the lower end of the 90% interval is above −0.10 · MARGINAL if ρ < 0 and p < 0.10, and neither of the above · UNDETERMINED otherwise. Label REVERSED if ρ > 0 with two-sided p < 0.05 (here, evidence in the lead direction). **Computed as v0.43's `run_stat` and `verdict` applied to X′ = −X with the same seed:** the ranks of −X are the reversed ranks of X, so ρ, the permutation draws and the bootstrap resamples are the lead test's with the sign changed, and v0.43's positive-direction rule on −X is exactly the rule above on X. Checked in r0 with v0.43's own functions on five synthetic worlds (planted associations from +0.45 to −0.45, with ties; 10,000 draws): ρ mirrors, the one-sided p of −X equals the lower-tail p of X on the same draws, the 90% and 95% intervals mirror, and the verdicts and labels agree in every world (`prereg/check_lag_identity_v0_50.py`, output `check_lag_identity_v0_50.json`, "ALL PASS"). The kit's tests repeat the check (§14 item 2).

## 3. Design

### 3.1 Who owns which weeks: the rule against double counting

1. **Outcome weeks are split, never shared.** The weeks after Sat 2026-11-07 are divided between the two studies. v0.50 owns Sun 2026-11-08 to Sat 2027-01-30 (12 weeks: E1, E2, E3). v0.43 Stage 2 owns its end window, Sun 2027-02-07 to Sat 2027-03-06 (W(2027-03-06), v0.43 §2.4). The week Sun 2027-01-31 to Sat 2027-02-06 belongs to neither, and so do the weeks after Sat 2027-03-06, which are left for later studies.
2. **What each statistic may touch.** No v0.50 statistic uses any week after Sat 2027-01-30. No verdict-bearing statistic of Stage 2 uses a week from Nov 8 to Jan 30: by its locked windows Stage 2 reads only W(2026-11-07), W(2027-03-06) and the same two windows a year earlier (v0.43 §2.1, §2.4, §2.5, §4.5), and the deposited Coverage and Grounding amendments keep those windows ("this section's outcome, windows, statistic and verdict rule unchanged", §2.6). Stage 2's descriptive 7, "the monthly series (§4.5): each unit's weekly chained index, shown descriptively", is a display without a verdict and is not a test.
3. **Which files v0.50 opens.** Only: the snapshots dated 2026-12-01, 2027-01-01 and 2027-02-01 (their ranges end on Sat 2026-11-28, 2026-12-26 and 2027-01-30); v0.50's own pulls (§3.2, range end 2027-01-30); and, under Design A only, the 2027-03-01 snapshot with every week after 2027-01-30 removed at parse time, before any chaining, sum or rank (the 2027-04-01 snapshot replaces it only as §6.4 item 5 says). v0.50 never opens Stage 2's pulls (`data/trends_raw/stage2_*`), and Stage 2's statistics use only those three pulls (v0.43 §4.5).
4. **Shared baseline, dependent results.** Both studies measure change from B (Oct 11 to Nov 7, 2026), a window before either outcome period, on the same 112 brands, and for current-panel Presence with the same predictor (P_new at t₄ is X in Stage 2's `H_Pred_Presence_NewPanel` and in v0.50's primary pair). The two results are therefore correlated by construction: one question answered at two horizons on separate weeks, never two independent tests.
5. **Counting.** No tally in any paper, release, report, brief, website page, Claims Register row or study-list row counts v0.50 and Stage 2 as two independent confirmations, or as two independent falsifications. §4.5 fixes the sentences that print them together.
6. **Order.** v0.50 locks, and its anchor is on OSF, before any snapshot is opened for it (§3.4). Its scorer refuses to run until every v0.43 Stage 2 amendment the programme will make has been deposited or declared not made (the closure record, §3.4), or until Stage 2's first outcome pull is on record, after which v0.43 §2.6 allows no further amendment. So no Stage 2 amendment is written after v0.50's result is known. Stage 2 is locked, and nothing in v0.50's result can change its tests.

### 3.2 Pulls

**Design B [proposed default; choice 2].** Three pulls with the same date range, 2025-05-04 to 2027-01-30, called the primary pulls:

- **S_Feb**: v0.43's snapshot of Mon 2027-02-01, as scheduled (v0.43 §4.5 sets its range end at "the last Saturday before the pull", Sat 2027-01-30). If v0.43's February snapshot is taken later and its range ends after 2027-01-30, its later weeks are dropped at parse time, as for S_Mar under Design A, and the fact is recorded (§6.4 item 8).
- **V1** on Tue 2027-02-02 and **V2** on Wed 2027-02-03: each one pull of v0.43's 28 bundles with v0.43's terms and request parameters (§4.1: SerpAPI `google_trends`, `data_type=TIMESERIES`, `geo=US`, all categories, web search, `tz=0`, up to five terms), the date range fixed at 2025-05-04 to 2027-01-30. Re-sends as v0.43 §4.4: a request that errors, returns no timeline or fails MC_Weekly is re-sent up to twice the same day, then recorded as missing for that pull. Spacing as v0.43 §4.3, read as last request of one pull to first request of the next: V1's first request at least 24 hours after S_Feb's last and not before 2027-02-02 06:00 UTC; V2's first at least 24 hours after V1's last. Raw responses stored as returned, with parameters and UTC time, in `osf/v50/data/trends_raw/v50_pull_<n>/<substrate>_b<j>.json`.
- No file of Design B holds a week after 2027-01-30, so no truncation is needed and no file holds a week of Stage 2's end window.

**Design A (choice 2's alternative, and the fallback of §6.4).** Primary pulls = {S_Feb, S_Mar}, where S_Mar is v0.43's 2027-03-01 snapshot with every week after 2027-01-30 removed at parse time. No new request. Result about Tue 2027-03-02. Two pulls only, so MC_PullReliability rests on one pair, and the S_Mar file holds weeks Feb 7 to Feb 27, 2027 of Stage 2's end window, which the parser drops before any computation.

**Earlier snapshots (both designs).** S_Dec (2026-12-01, range end Sat 2026-11-28) and S_Jan (2027-01-01, range end Sat 2026-12-26) are separate requests. They give the as-of readings (D3) and an independent measure of the base level (sensitivity S-IndepLevel). They never enter a verdict.

### 3.3 Predictors and their sources (all archived or scheduled; none is new)

| Score | Wave, panel, condition | Source (file at commit) | Defined or rated (of 112) | Role |
|---|---|---|---|---|
| P_new | t₄ (v0.42, from 2026-11-11), N3, S0 | v0.43 §2.1's formula on v0.42's locked outputs; must equal `P_comparator` in `osf/methodology/v1_12/v112_unit_table.csv` at `949be61` (SHA-256 `06b78750…16e97b0`), the P that AIAS 3.0 released (AIAS 4.0 §3 at `fffb9f8`: "P = `P_comparator`") | 112 | primary pair; control in the parts tests |
| P_t3 | t₃ (v0.41, legacy six-model panel, 2026-11-09) | `osf/v43/registries/units_v0_43.csv`, column `P_t3` (v0.43's frozen input) | 112 | legacy pair |
| C\*_t4 | t₄, N3, S0 | `C_star_comparator`, same v1.12 file (AIAS 3.0's released C\*) | 70 | H62_Consistency |
| Cov\*_t4 | t₄ week, N3, S0 | `cov_star` with `rated` = 1, same v1.12 file (v1.12 §2.4 at its floor) | 51 | H62_Coverage |
| G\*_t4 | t₄, N3, S1 | `osf/methodology/v1_13/v1_13_verdicts.json` at `07d0e6c`, `units[].G_star`, `.rated` | 42 | H62_Grounding, only if GB = PASS |
| π̂ (recall) | t₄, N3, S0 | `pi_hat_N3_S0`, same v1.12 file | 112 | descriptive D5 |
| P_new at t₅ | t₅ (v0.45, from 2026-12-03), N3, S0 | v0.45's scored outputs, when they exist (STILL_NEEDS row 6: about Dec 10) | OPEN | descriptive D6 |
| TONE_t4 | t₄, N3, S0 | v1.21's scored outputs, if v1.21 is scored | OPEN | descriptive D7 |
| C\*_t3 | t₃, legacy | `units_v0_43.csv`, column `C_star_t3` | 54 | descriptive D9 |

The counts of P_new, P_t3, C\*_t4, Cov\*_t4, C\*_t3 and π̂ were made by this lane on Dec 3 from the files named (a count of defined cells; no statistic). G\*'s 42 is quoted from AIAS 4.0 §0.2 (locked `fffb9f8`), which reads it from v1.13's `units[].rated`. **Coding:** the locked coding is primary for every score, as AIAS 3.0 §10.2 and AIAS 4.0 §3; the straight-quote reading of the two registry names with an apostrophe (S-Q; v0.42 erratum of 2026-11-25; v0.45 DEVIATIONS Entry 2) is a sensitivity (§7).

### 3.4 Timing and order

| When (2026 to 2027) | What | Source |
|---|---|---|
| Thu Dec 3 | this draft r0 | |
| by Fri Dec 18 [proposed]; latest Thu Dec 31 | r1 to Pablo; lock under the programme's rule (his ok through the control chat, or 24 hours after it reaches him); tag `v0.50-prereg-r1`; push; OSF deposit of `prereg/` and `anchor/` at `ec6wh/v50/` | STILL_NEEDS row 21; §13 |
| Fri Jan 1 | S_Jan (v0.43, scheduled) | v0.43 §4.5 |
| by about Fri Jan 29 [proposed] | **closure record** `osf/v50/anchor/stage2_amendments_closed_v0_50.json`, written by the coordinator: each v0.43 Stage 2 amendment the programme will make (Coverage, deposited Nov 27; Grounding, conditional, Nov 29; AIAS 5.0's Appendix A with its lock; any Sentiment amendment) with its OSF path and SHA-256, or a dated statement that it will not be made; and the SHA-256 of the P_new file given to Stage 2 | §3.1 item 6 |
| Mon Feb 1 | S_Feb (v0.43, scheduled) | v0.43 §4.5 |
| Tue Feb 2, Wed Feb 3 | V1, V2 (Design B) | §3.2 |
| about Thu Feb 4 | scoring, once (Design B), if the closure record exists; otherwise as soon as it exists or Stage 2's first pull is on record | §7 |
| Fri Feb 12 to Sun Feb 14 | t₆ collection (its own study; no interaction with v0.50) | t₆ draft r1 |
| Mon Mar 1, about Tue Mar 2 | Design A only: S_Mar, then scoring once | §3.2 |
| Wed Mar 10 onward | v0.43 Stage 2 pulls; nothing of v0.50 touches them | v0.43 §4.5 |

## 4. Hypotheses and verdict rules

Every test uses the units with a defined outcome, a defined predictor and defined controls. Y = Y12 unless stated.

### 4.1 PRIMARY: one statistic, two accounts (`H62_Lead`, `H62_Lag`)

**Statistic.** ρ62 = ρ_pw(P_new at t₄, Y12 | L), seed 500041. It is v0.43 Stage 2's `H_Pred_Presence_NewPanel` statistic (same X, same control, same base window B) at a 12-week horizon on v0.50's own weeks, where Stage 2 reads 17 weeks on its own. B ends on the last Saturday before t₄'s calls began (2026-11-11), v0.43 §2.1's schedule rule; t₃'s calls (2026-11-09) give the same B for the legacy pair. E3 is the end window because it keeps v0.43's outcome form (two four-week windows) at the longest horizon v0.50 owns; E1 and E2 give the horizon profile (D1).

- **`H62_Lead` (account 1 of v0.43 §1, "AI availability leads").** Among brands of the same category and the same mid-November search level, those with a higher Presence score on the current panel gained more US search interest by late January 2027. **Lead rule** (§2).
- **`H62_Lag` (account 2 of v0.43 §1, "AI availability lags").** Among the same brands, those with a higher Presence score lost more US search interest by late January 2027. **Lag rule** (§2), computed on −P_new with seed 500041, so both verdicts come from the same ρ62, draws and resamples.

Why two hypotheses: v0.43 made the lead direction its test and recorded the lag direction only as a label (REVERSED). After Stage 1 the lag account is the live alternative (review R17, Dec 3: "A confirmatory lag test belongs in #62 or a Stage 2 amendment"), and a label can't be falsified. Each account now has a verdict that can come out CONFIRMED or FALSIFIED.

### 4.2 Reading of the primary pair: every combination

The pair's reading is the study's headline. Secondary tests never change it.

| `H62_Lead` \\ `H62_Lag` | CONFIRMED | MARGINAL | FALSIFIED | UNDETERMINED |
|---|---|---|---|---|
| **CONFIRMED** | cannot occur (ρ62 ≥ 0.15 and ≤ −0.15) | cannot occur (lag MARGINAL needs ρ62 < 0) | **R1** | **R1**, adding "the lag-side interval is wide" |
| **MARGINAL** | cannot occur | cannot occur | **R2** | **R2** |
| **FALSIFIED** | **R3** | **R4** | **R5** (cannot occur at this study's size, §5) | **R6** |
| **UNDETERMINED** | **R3**, adding "the lead-side interval is wide" | **R4** | **R7** | **R8** |

Fixed sentences (filled mechanically with ρ62, its 90% interval, n and the flags of §4.4):

- **R1 Lead.** "Brands with higher current-panel Presence in November gained more US search interest over the next 12 weeks than brands of the same category and search level (ρ = …, 90% interval …, n = …)."
- **R2 Weak lead.** "The association was in the lead direction but short of the pre-registered bar (ρ = …, …)."
- **R3 Lag.** "Brands with higher current-panel Presence in November lost more US search interest over the next 12 weeks than brands of the same category and search level, the pattern the lag account predicts (ρ = …, …)."
- **R4 Weak lag.** "The association was in the lag direction but short of the pre-registered bar; the lead account is not supported (ρ = …, …)."
- **R5 Neither.** "The 12-week association lies between −0.10 and 0.10 (90% interval …)."
- **R6 No lead, lag not shown.** "The lead account is not supported at 12 weeks; the data don't establish the lag direction either (ρ = …, …)."
- **R7 No lag, lead not shown.** "The lag account is not supported at 12 weeks; the data don't establish the lead direction either (ρ = …, …)."
- **R8 Inconclusive.** "At 12 weeks the data support neither account and rule out neither (ρ = …, …)."
- **R9 Too few brands.** Fewer than 60 units with a defined outcome: both tests UNDETERMINED; "Too few brands had a measurable change in search interest (n = …)."
- **R0 Void.** §4.6: "VOID: …" with the reason; no verdict word is printed for any test.

A REVERSED label on either test is printed beside its verdict and changes no reading.

### 4.3 SECONDARY

| Tag | X | Z (controls) | Y | Seed | Rule | Minimum n |
|---|---|---|---|---|---|---|
| `H62_Lead_Mom`, `H62_Lag_Mom` | P_new at t₄ | L, M | Y12 | 500042 | lead; lag | 60 |
| `H62_Lead_SA`, `H62_Lag_SA` | P_new at t₄ | L | Y12^SA | 500043 | lead; lag | 60 |
| `H62_Legacy_Lead`, `H62_Legacy_Lag` | P_t3 (legacy panel) | L | Y12 | 500044 | lead; lag | 60 |
| `H62_Consistency` | C\*_t4 (rated units) | L, P_new | Y12 | 500045 | lead, with the REVERSED label | 30 |
| `H62_Coverage` | Cov\*_t4 (rated units) | L, P_new | Y12 | 500046 | lead, with the REVERSED label | 30 |
| `H62_Grounding` | G\*_t4 (rated units) | L, P_new | Y12 | 500047 | lead, with the REVERSED label; **in force only if v1.22's GB = PASS**, otherwise NOT IN FORCE and shown as descriptive D8 | 30 |

- **Why momentum.** Stage 1's strongest negative result was the momentum test (−0.219, REVERSED), and the lag account says momentum carries brands further down. Holding the 12-week trend before B equal asks whether Presence adds anything beyond the trend search already shows.
- **Why the seasonal form.** Nov to Jan is the gift season for four of the five categories. Within-category ranks remove a category's own season, not a brand's (v0.43 §2.3's reason).
- **Why the legacy pair.** It is Stage 2's primary predictor (P at t₃) on v0.50's weeks, so the two horizons can be read for the legacy panel as well (§4.5).
- **Why the parts take Z = {L, P_new}.** v0.43 §2.6's form, used by the deposited Coverage and Grounding amendments: a part's worth as a separate score depends on what it says beyond Presence and search level. The lead rule with the REVERSED label, as those amendments. Lag pairs are reserved for Presence, where the two accounts of v0.43 §1 are stated.
- **Sentiment.** Its Paper A separability leg against Presence was FALSIFIED (v1.20). Under v0.43 §2.6's rule, adopted here ("A component that failed its Paper A separability gate is not added"), its test is descriptive (D7). Choice 5.
- **Ranking.** Reported within Presence since Nov 12; no separate test.

### 4.4 Manipulation and data-quality checks (seed 500048, in this order)

| Id | Rule | If it fails |
|---|---|---|
| MC_Concurrent | ρ_pw(P_new, L at B) ≥ 0.30, one-sided p < 0.05 | every verdict carries the flag "criterion doubtful" |
| MC_PullReliability | the mean, over the pairs of primary pulls, of the pooled within-substrate Spearman correlation of per-pull Y12 ≥ 0.70 | flag "outcome unreliable"; a value that can't be computed counts as failed (C6) |
| MC_Weekly | every response covers its declared range in Sunday-start weeks, with no partial point inside B, E1, E2, E3, PRIOR, B′ or E3′ (v0.43's `mc_weekly`) | re-send (§3.2); then the request is missing |
| MC_Terms | share of units searched by topic, reported (v0.43's terms: 62 of 112 by topic, DEVIATIONS Entry 1) | below 0.50: flag "mostly plain search terms" |
| MC_Chain | links held per pull and substrate, reported | none |
| MC_Spacing | the primary pulls are at least 24 hours apart (last request to first request) | the pull that breaks it leaves the primary set; §6.4 applies |
| MC_Firewall | (a) every file opened is on §3.1 item 3's list; (b) no week after 2027-01-30 enters any computation (the parser records the last week kept for every file); (c) no path under `data/trends_raw/stage2_*` is opened, and no snapshot other than v0.43's December, January and February ones, S_Mar under Design A, and S_Apr only as §6.4 item 5 allows | **VOID** (§4.6) |
| MC_Parity | the gates of §8 | scoring stops; the fix is logged in DEVIATIONS first |

### 4.5 Joint reading with v0.43 Stage 2 (written now) and the counting rule

**Pairs read together.** Current panel: v0.50's primary pair (12 weeks, ends Jan 30) with Stage 2's `H_Pred_Presence_NewPanel` (17 weeks, end window Feb 7 to Mar 6). Legacy panel: v0.50's `H62_Legacy_Lead` and `H62_Legacy_Lag` with Stage 2's `H_Pred_Presence_Confirm`.

**Class of each horizon, from verdicts as issued.** LEAD: the lead test is CONFIRMED. LAG: at 12 weeks, v0.50's lag test is CONFIRMED; at 17 weeks, Stage 2's test carries the REVERSED label, which v0.43 §1 and §2.1 define as "support for the lag account" (Stage 2 has no lag test of its own, so the two horizons reach LAG by different rules, and the sentences say so). NONE: anything else, including UNDETERMINED, VOID and a missing result. The three classes cover every outcome at each horizon, so the nine combinations below are complete. The first release, paper or page that carries both results prints one sentence per pair, chosen mechanically:

- **J1** (LEAD and LEAD). "[Current-panel / Legacy-panel] Presence went with later gains in US search interest at 12 weeks (v0.50) and at 17 weeks (v0.43 Stage 2), on separate outcome weeks of the same brands. The two tests share brands, predictor and base window, so this is one result at two horizons."
- **J2** (LEAD at one horizon, NONE at the other). "… went with later gains at [12 / 17] weeks; at [17 / 12] weeks the test gave [verdict and labels]."
- **J3** (LAG and LAG). "[…] Presence went with later losses in US search interest at 12 weeks (v0.50's lag test) and at 17 weeks (Stage 2's REVERSED label), the pattern the lag account predicts; one result at two horizons."
- **J4** (LAG at one horizon, NONE at the other). "… went with later losses at [12 / 17] weeks only; at [17 / 12] weeks the test gave [verdict and labels]."
- **J5** (NONE and NONE). "No predictive association in either direction was shown at 12 or at 17 weeks. At this size the tests can't rule out associations of up to about 0.17 either way (the half-width of the 90% interval at about 105 brands, §5)."
- **J6** (LEAD at one horizon, LAG at the other). "The two horizons point in opposite directions; each test is reported with its own verdict and neither overrides the other."
- **Missing half.** If one study's result doesn't exist at a release's data lock, its horizon is NONE for the sentence and the text adds "the [17 / 12]-week test is registered ([v0.43 Stage 2 / v0.50]) and due [date]".

**Counting rule.** (a) As §3.1 item 5: never two independent tests. (b) The predictive-validity claim of a release follows v0.43 §2.4 ("Stage 1 is retrospective evidence; Stage 2 is the confirmatory test"), as the AIAS 5.0 r0 draft does (§8 and sentence W4 there: "v0.43 Stage 2's verdicts as issued"). v0.50's verdicts are printed beside Stage 2's with their own words; v0.50 never upgrades or downgrades a Stage 2 verdict, and Stage 2 never changes a v0.50 verdict. (c) The study-list row #62 reads "v0.43 Stage 2 (17 weeks) and v0.50 (monthly snapshots, 4 to 12 weeks)".

### 4.6 Every outcome, including void

| Status | When | What is printed |
|---|---|---|
| CONFIRMED, MARGINAL, FALSIFIED, UNDETERMINED | by the rules of §2 and §4.1 to §4.3 | the word, labels, ρ, 90% and 95% intervals, one- and two-sided p, n per substrate, flags |
| UNDETERMINED (n) | fewer than 60 units (Presence tests) or 30 (parts) with a defined outcome | "UNDETERMINED: n = …" |
| UNDETERMINED (pulls) | after §6.4, fewer than two primary pulls hold the windows for enough units to reach the minimum n | "UNDETERMINED: pulls missing", with the bundles affected |
| NOT IN FORCE | `H62_Grounding` when GB ≠ PASS (or GB not issued by the run) | its statistic as descriptive D8 |
| NOT COMPUTED | an input of a descriptive doesn't exist at the run (TONE_t4, P_new at t₅) | the reason |
| **VOID** | **V1** a monthly snapshot or a v0.50 pull was opened for analysis before the OSF anchor existed, as recorded in DEVIATIONS; **V2** MC_Firewall fails; **V3** a parity gate fails and no DEVIATIONS entry made before any v0.50 statistic resolves it; **V4** a second scoring run on real data without a DEVIATIONS entry | "VOID: [V1 to V4 and what happened]" for every test; no verdict word; the outputs and the record are still deposited |

Flags (MC_Concurrent, MC_PullReliability, MC_Terms) are printed with every verdict they apply to and change no verdict word, as in v0.43 §2.7.

## 5. Power and precision (approximate)

The arithmetic is in `prereg/power_v0_50.py` (output `prereg/power_v0_50.json`): a Fisher-z normal approximation for ρ_pw|Z with se = √(1.06 ÷ (n − 3 − 5 − k)) for k controls and five substrates. For k = 1 this is the v1.27 draft's formula √(1.06 ÷ (n − 9)), whose arithmetic review R17 checked against v0.43 §2.1's power sentence. The permutation p and the bootstrap interval are approximated by the same normal. **Planning n = 105**, Stage 1's count of units with a defined outcome (7 low-volume units had none); the real n is known only at the run. Values below are rounded percentages from the script.

**Primary pair, n = 105, one control (k = 1):**

| True ρ | `H62_Lead` C / M / F / U | REVERSED label | `H62_Lag` C / M / F / U |
|---|---|---|---|
| +0.25 | 78 / 9 / 0 / 12 | 0 | 0 / 0 / 96 / 4 |
| +0.15 | 42 / 14 / 2 / 42 | 0 | 0 / 0 / 77 / 22 |
| 0 | 5 / 5 / 25 / 65 | 2 | 5 / 5 / 25 / 65 |
| −0.15 | 0 / 0 / 77 / 22 | 30 | 42 / 14 / 2 / 42 |
| −0.186 (Stage 1 primary, observed at 22 weeks) | 0 / 0 / 86 / 13 | 43 | 56 / 14 / 1 / 30 |
| −0.219 (Stage 1 momentum test, observed) | 0 / 0 / 92 / 8 | 56 | 68 / 12 / 0 / 20 |

(C = CONFIRMED, M = MARGINAL, F = FALSIFIED, U = UNDETERMINED. Rows may not sum to 100 because of rounding.)

What the table and the script say:

- **Bars.** At n = 105, CONFIRMED needs ρ̂ ≥ 0.171 (the p rule binds before the 0.15 floor; 0.171 = tanh(1.645 × se), which is also the half-width of the approximate 90% interval around ρ̂ = 0), and the lead test is FALSIFIED only for ρ̂ below −0.072 (mirror for the lag test). 80% power for `H62_Lead` CONFIRMED is reached at a true ρ of about 0.255 (about 0.247 with all 112 units; about 0.344 at the minimum of 60).
- **Can't show "no association".** Lead FALSIFIED needs ρ̂ below −0.072 and lag FALSIFIED needs ρ̂ above +0.072 at n = 105 (−0.066 and +0.066 at 112), so both can't hold: R5 cannot occur at this study's size. Under no true association the most likely reading is R8 (about 51% of samples; R6 and R7 about 14% each; R1, R2, R3 and R4 about 5% each; the script's `readings` field).
- **If Stage 1's value held at 12 weeks.** At ρ = −0.186, `H62_Lead` is FALSIFIED about 86% of the time and `H62_Lag` CONFIRMED about 56% (readings: R3 about 56%, R4 14%, R6 17%, R8 13%). For the momentum pair (n = 103, k = 2) at −0.219, `H62_Lag_Mom` is CONFIRMED about 67% of the time. Stage 1's values come from another horizon (22 weeks), another panel (legacy) and other weeks; they are scenarios, not predictions of this study's numbers.
- **Parts (k = 2).** 80% power for CONFIRMED at a true ρ of about 0.32 for C\* (70 rated), 0.38 for Cov\* (51) and 0.42 for G\* (42). With Stage 1's loss rate applied (66, 48 and 40 units) the bars rise a little (0.33, 0.39, 0.44). Unless an association is large, these tests will most likely be UNDETERMINED.
- **Not modelled.** Outcome noise beyond what the correlation already carries (Stage 1's three pulls agreed at 0.949, MC_PullReliability), ties, chain failures and the shared-request error between L and Y. **Before the lock the scorer's dry run on synthetic Trends worlds replaces this table** (§14 item 3): a lead world, a null world, a world repeating Stage 1's negative value, and a world where brands' search ranks hardly move from year to year (review R17's S7 request for v1.27).

## 6. Collection, cost and missing data

### 6.1 Already scheduled under v0.43 (not this study's collection)

- **Monthly snapshots**, one pull of the 28 bundles on the first day of each month from 2026-12-01 to 2027-05-01, range 2025-05-04 to the last Saturday before the pull, "stored, and not analysed for Stage 2" (v0.43 §4.5); 28 requests each (§4.7). Range ends: Sat 2026-11-28 (Dec 1), 2026-12-26 (Jan 1), 2027-01-30 (Feb 1), 2027-02-27 (Mar 1), 2027-03-27 (Apr 1), 2027-04-24 (May 1) (`windows_v0_50.json`). The Dec 1 snapshot was taken: the v0.43 branch's commit `dd78374` is titled "v0.43 snapshot_2026-12-01 run-time records (exit 0)", and commit `64bd267` "RB-02: deposit log, December snapshot on ec6wh (2026-12-01)". This lane read those two commit titles only, not their files.
- **Stage 2 outcome pulls**, three pulls of 28 at least 24 hours apart, the first no earlier than Wed 2027-03-10, range 2025-05-04 to 2027-03-06 (v0.43 §4.5). v0.50 never reads them.

### 6.2 New in this study (Design B only)

- V1 and V2: 2 × 28 = 56 SerpAPI Google Trends requests on Tue 2027-02-02 and Wed 2027-02-03 (§3.2); at most 28 more for V3 or for make-up requests (§6.4). No term look-up (v0.43's terms are fixed) and no sizing pull (v0.43's bundles are fixed, "The same bundles serve every later pull of this study", §4.3).
- Script: `osf/v50/scripts/acquire_trends_v0_50.py`, to be written before the lock (§14 item 2) from v0.43's `acquire_trends_v0_43.py` request code, imported where possible. Guards: the tag on origin and the OSF anchor present; the pull's date not before 2027-02-02 06:00 UTC; spacing (§3.2); the range end fixed at 2027-01-30; refusal while another `acquire_*` script runs.

### 6.3 Cost

- **Model calls: none. $0.**
- **SerpAPI.** v0.43 §4.7: "Each month stays within SerpAPI's free plan (250 searches a month)." February 2027 under Design B: 28 (S_Feb) + 56 (V1, V2) + at most 28 (V3 or make-up) = at most 112 requests from v0.43 and v0.50 together. March 2027 is unchanged by v0.50 (S_Mar 28 plus Stage 2's 84 = 112, all v0.43's). The plan's current limit and any other use of the same key in February are **[VERIFY AT LOCK]**: this lane made no network call (§14 item 7).
- **Cap.** $0. A paid request needs Pablo's go first; without it v0.50 falls back to Design A, which sends no request.

### 6.4 If a snapshot is missing or a pull fails

1. **Re-sends.** Every v0.50 request follows v0.43 §4.4: up to two re-sends the same day, then recorded as missing for that pull. No stored response is ever requested again.
2. **Missing bundles in V1 or V2.** One make-up request per missing bundle the next day, same parameters and range end, counted as part of that pull; the next pull's spacing runs from the make-up's last request.
3. **S_Feb missing or incomplete** (any bundle missing) by 2027-02-02 06:00 UTC: V1 and V2 run as planned and **V3** (the same pull, on Thu 2027-02-04, at least 24 hours after V2's last request) replaces S_Feb in the primary set; scoring then moves to about Fri 2027-02-05. v0.50 never repeats a v0.43 snapshot under v0.43's name.
4. **Units without two pulls.** A unit's Y12 is undefined if fewer than two primary pulls give it a defined value (v0.43's two-pull rule). If that leaves fewer than 60 units, the Presence tests are UNDETERMINED (pulls missing); if fewer than 30 rated units for a part, that test is.
5. **Design B can't run** (no key, quota reached, SerpAPI unavailable through Sun 2027-02-07, a paid request needed, or Pablo chose A): Design A. Its primary pulls are v0.43's February and March snapshots, each cut at 2027-01-30, when they exist and are complete; Design B pulls that did complete (V1, V2) also count. A missing or incomplete snapshot is replaced by the 2027-04-01 snapshot, cut at 2027-01-30, and the result then comes after AIAS 5.0's planned data lock (about Sat 2027-03-13, STILL_NEEDS row 24) and enters by that release's addendum rule or AIAS 6.0. By Apr 1 Stage 2's pulls are done, so this crosses no week Stage 2 still needs.
6. **S_Dec or S_Jan missing**: only the as-of readings (D3) and S-IndepLevel lose a pull; no verdict changes.
7. **A response that fails MC_Weekly** after its re-sends counts as missing.
8. **Record.** Each of these is written into `osf/v50/anchor/DEVIATIONS.md` before the scoring run, with the bundles and units affected; the scorer reads the record and prints it.

## 7. Analysis plan

1. **Parity gates** (§8). A failed gate stops the run.
2. **Parse** the primary pulls with v0.43's `parse_timeseries`; under Design A, drop every week after 2027-01-30 from S_Mar (and S_Apr) before anything else; run MC_Weekly; record the last week kept for every file (MC_Firewall).
3. **Per pull and substrate**, `pull_stats(bundles, series, {"prior": 2026-08-15, "base": 2026-11-07, "end": E_h})` for h = 1, 2, 3; combine over the primary pulls with `combine_pulls(min_pulls=2)`.
4. **Join** the predictors of §3.3 by (substrate, unit), each file checked by SHA-256 first.
5. **Tests** of §4.1 and §4.3 with v0.43's `run_stat` and `verdict` (lag tests on −X, same seed); manipulation checks (§4.4); the readings R (§4.2); J is filled later by whichever release carries both studies (§4.5).
6. **Write** `osf/v50/v50_verdicts.json` (every verdict, statistic, n per substrate, flag, check, sensitivity and descriptive, and the §6.4 record) and `osf/v50/v50_unit_table.csv` (per unit: Y_1, Y_2, Y_3, Y12^SA, L, M, predictors, defined flags).

**Exactly once.** `score_v0_50.py --run` refuses unless: tag `v0.50-prereg-r1` is on origin; the OSF anchor file exists; the primary pulls are complete under §6.4; and the closure record exists or Stage 2's first outcome pull is on record (§3.4). It refuses if `osf/v50/outputs/SCORED_ONCE_v0_50.json` or the verdict file exists, and writes SCORED_ONCE (commit, start time, the SHA-256 of every input) before any statistic. A crash after that is a DEVIATIONS entry, never a silent re-run.

**Sensitivities** (seed 500050, in this order; reported beside each verdict; they never change one; a verdict that would change is listed next to it):

- **S-COI.** Without Denon and the five agency-tie brands of §10 (Chevrolet, BMW, Bentley, Jack Daniel's, Eucerin).
- **S-Q.** P_new, C\*_t4 and Cov\*_t4 from the straight-quote reading (AIAS 3.0 §10.2's inputs, `osf/methodology/v1_12/sensitivity/v112_unit_table_SQ.csv` at `779da4c`, as AIAS 4.0 §10.2 cites them); G\*_t4 under S-Q as AIAS 4.0 §10.2 computes it.
- **S-Defunct.** Without the five defunct automotive brands (registry cell D: Mercury, Oldsmobile, Plymouth, Pontiac, Saturn), as v0.43 §2.8 item 2.
- **S-Topic.** Units searched by topic only (62 of 112); shown without a verdict if below the minimum n.
- **S-IndepLevel.** L taken from S_Dec and S_Jan, which are requests separate from those that give Y12. This removes the shared-request error between the base window and the control (the point of review R17's S6 for v1.27, applied here to the primary outcome).
- **S-Weighted.** The pooled residual correlation weighted by each unit's chained level over B, normalised within substrate to sum to the substrate's unit count (design rule 4); the equal-weighted figure decides the verdict.

**Descriptives** (seed 500049, in this order; no verdicts):

- **D1 Horizon profile.** ρ_pw(P_new, Y_h | L) for h = 1, 2, 3 (4, 8 and 12 weeks), with intervals; the same for the momentum and seasonal forms. D1 at h = 3 must equal the primary ρ62 and n exactly (a parity line; its seed differs, so its p and intervals differ).
- **D2 Per substrate.** Every test as single-stratum ρ with a permutation p and no bootstrap (v0.43 C8).
- **D3 As-of readings.** S_Jan alone for E1, and S_Feb alone for E1 to E3: what a monthly tracker would have shown on each date, one pull each.
- **D4 Echo profile.** ρ_pw(P_new, level at W(e)) with no control, for e = 2025-11-08, 2026-08-15, 2026-11-07, 2026-12-05, 2027-01-02 and 2027-01-30, each also as a difference from the B term with a paired bootstrap interval. The terms with e on or before 2026-11-07 could be computed from v0.43's archived Stage 1 pulls; to this lane's knowledge no one has (review R17 found no trace of "any all-weeks, horizon-by-horizon or 2025-level statistic"). Read with the N3 models' training cut-off dates (§14 item 6). No verdict, as R17 advised for v1.27 (its B2).
- **D5 Recall alone.** X = π̂ (N3, S0) at t₄ in place of P_new.
- **D6 P_new at t₅** in place of t₄, if v0.45 is scored by the run. Measured Dec 3 to 6, inside E1, so it is labelled "predictor measured inside the outcome period".
- **D7 Sentiment.** TONE_t4 | L, P_new, if v1.21's outputs exist; labelled "not verdict-bearing: Sentiment's Paper A separability leg failed (v1.20)".
- **D8 Grounding when GB ≠ PASS.** G\*_t4 | L, P_new.
- **D9 Legacy Consistency.** C\* at t₃ | L, P_t3: Stage 2's Consistency predictor on v0.50's weeks.
- **D10 Outcome by band and the reversion baseline** (design rules 1 and 7). Mean Y12 by within-substrate tercile of P_new, pooled and per substrate; and ρ_pw(L, Y12), how far brands with a high November level fall back.

## 8. Parity gates (before any v0.50 statistic)

- **V-P0.** The imported `trends_common_v0_43.py` and `score_v0_43.py` have the SHA-256 listed in `osf/v43/prereg/LOCK_MANIFEST_v0_43.sha256`.
- **V-P1.** `units_v0_43.csv` has the lock manifest's SHA-256 (`89122a5a…`); `bundles_v0_43.json` and `terms_v0_43.json` have the run log's (`7d6b08ca…`, `2e83420f…`).
- **V-P2.** P_new, recomputed from v0.42's locked outputs by v0.43 §2.1, equals `P_comparator` in the v1.12 unit table at `949be61` for all 112 units within 10⁻⁹. The same file, built once, is what Stage 2 receives through `score_v0_43.py --pnew` (one P_new for both studies; its SHA-256 goes into the closure record).
- **V-P3.** C\*_t4, Cov\*_t4, π̂ and their flags equal the v1.12 unit table (SHA-256 `06b7875042ee5f5c17676cab604a9d58ffd1a15102f1edc5d5f075bfd16e97b0`); G\*_t4 and its rated flags equal v1.13's `units[]` at `07d0e6c` (keys and flags exact; values within 10⁻⁹).
- **V-P4.** The code path, on archived data only: v0.43's functions called through v0.50's stage-dictionary path with Stage 1's own windows, on Stage 1's three main pulls (range end 2026-11-07), reproduce `v43_stage1_verdicts.json`'s `H_Pred_Presence` ρ (−0.1859935412130373) and n (105) within 10⁻⁹. These numbers are already public; the gate computes nothing new.
- **V-P5.** Firewall self-test on synthetic responses: a week after 2027-01-30 never reaches a sum, a chain factor or a rank; opening any path under `stage2_*` or a snapshot after the allowed list raises.

A failed gate stops scoring; the fix is logged in DEVIATIONS first.

## 9. What was known, what this lane opened, and predictions

### 9.1 Known before this draft (programme side)

- **Stage 1's verdicts and statistics** (§0), public on the website and OSF since Nov 15 under the pre-registrant's name (R17, citing R10).
- **The sign conflict inside v0.43.** The v0.43 paper reports a cross-lagged descriptive: "June Presence correlated with November search level at equal June level at ρ = 0.124 (AI → search)", beside the primary's −0.186 (quoted in R17's S2). So the programme already knows that the answer moves with the form of the outcome on Stage 1's weeks. That is one reason this study fixes its outcome, horizon and controls before its weeks are opened, and reads both directions.
- **MC_Concurrent on Stage 1** (legacy P at t₂ against the June level): 0.416, n 112.
- **Review R17** (Dec 3) of the v1.27 draft, and its advice that the lag question go to #62 "on data where it can be prospective".
- **Not known to this lane:** any statistic on a week after 2026-11-07; any statistic of P_new, C\*_t4, Cov\*_t4 or G\*_t4 against any search level of these units.
- **The Dec 1 snapshot exists** (§6.1) and, by R17's report of R10 (Dec 3), is public on OSF under `v43/data/trends_raw/`. Whether anyone has opened it, locally or on OSF, is for the coordinator to record in DEVIATIONS Entry 0 before the lock (§14 item 1). This lane can vouch only for its own reads (§9.2).

### 9.2 What this lane opened and didn't open (Thu 2026-12-03, from 15:40 CST until this draft's commit; the commit records its own time)

**Opened (read):** `Try system book/CLAUDE.md`; lane C4's copy of STILL_NEEDS (SHA-256 `7cc4efb7…`, equal to `git show aias-5.0-draft:papers/aias_5_0/STILL_NEEDS_aias_5_0.md`); lane C4's text copy of the Full study list (`fsl_nov30.txt`; rows #13, #14, #37 to #43, #52 to #68); R17's review; the C4 and C6 `PICK.txt` files; v0.43's pre-registration at tag `v0.43-prereg-r1` (C4's copy, SHA-256 `436c86a1…`, equal to `git show`); `osf/v43/anchor/DEVIATIONS.md` at the v0.43 tip `dd78374`, by `git show` of that one path (SHA-256 `a90a9569…`; Entry 1 only); at `3ed9e1d`, v0.43's code (`score_v0_43.py`, `acquire_trends_v0_43.py`, `trends_common_v0_43.py`), `v43_stage1_run_log.md`, `LOCK_MANIFEST_v0_43.sha256` and `units_v0_43.csv` (header and counts of defined cells); the Coverage amendment at `aias-3-0-prereg-r1`; the Grounding amendment and parts of the AIAS 4.0 pre-registration at `aias-4-0-prereg-r1`; parts of the AIAS 5.0 r0 draft (`aias-5.0-prereg-r0`: predictive validity, seeds, Appendix A); the header, §1 and §2 of the t₆ draft r1 (`5816333`); the v1.26 pre-registration at tag `v1.26-prereg-r1` (whole); the header and seed lines of the v0.49 draft r0; the v0.42 erratum of Nov 25 (first 30 lines) and the header and first two rows of `v42_brand_table_corrected_2026-11-25.csv`; `v112_unit_table.csv` at `949be61` (header, first row, counts of defined cells); the roadmap; lines of `STATUS.md` matching "arm a" with bank or COI.

**Listed (names only):** tags, branches and worktrees; the top-level folder names of `osf/` and `osf/methodology/` on every ref; the file list of `osf/v43` at `3ed9e1d` with every `trends_raw` line removed before printing; the file list of `osf/v42` at `v0.42` with raw and answer files removed; commit titles of the v0.43 branch from `8c96d9c` to `dd78374` (no file lists) and of commits found by `git log --all --grep` for "amendment", "snapshot" and "#62"; the file lists of the two lock commits `2545427` (AIAS 3.0) and `fffb9f8` (AIAS 4.0); `git diff --stat 3ed9e1d dd78374` limited to `osf/v43/scripts`, `prereg`, `anchor` and `registries` (empty: no change there); the files under `osf/t6_draft` at `5816333` and `osf/v49` on `mapa-discriminant-prereg`; existence of `osf/v48`, `osf/v49`, `osf/methodology/v1_27`, `v1_28` and `osf/t6` on each ref, with each ref's last commit title for that path; the file names in the runner's scratch folders `r1203_ctl_C4` and `r1203_ctl_R17`; a `git grep` of every local branch for 5000NN seeds (only v1.22's text matched); a content search for the string "v0.50" over the runner's `r1203_*` scratch folders (`.md`, `.txt`, `.json`), which printed only the names of roadmap copies, after which a `find` for folders named `snapshot_*` under those scratch folders returned none, so that search scanned no snapshot; a Spotlight query (`mdfind`) for the phrase "Full study list" over `~/aias`, which returns names from the system's index (no snapshot file among the names printed). One existence test by exit status only: `git cat-file -e 3ed9e1d:osf/v43/data/trends_raw/snapshot_2026-12-01` (absent).

**Not opened, listed, hashed or computed from:** any monthly snapshot (the `snapshot_2026-12-01` folder on the v0.43 branch at `dd78374`, its OSF copy, and the files of commits `dd78374` and `64bd267`); any Stage 2 file (none exists); any Google Trends series of any date. Checking out `3ed9e1d` put v0.43's Stage 1 pulls (range end 2026-11-07) on disk in this worktree; none was opened. No network call: OSF, SerpAPI and vendor pages were not read.

### 9.3 Predictions (before any v0.50 data are opened)

- **`H62_Lead`:** FALSIFIED more likely than CONFIRMED, given Stage 1 (§5: 86% FALSIFIED if Stage 1's −0.186 held at 12 weeks).
- **`H62_Lag`:** open. CONFIRMED in about 56% of samples if Stage 1's value held; reading R8 most likely if the true association is near zero.
- **Momentum pair:** like the primary, a little further in the lag direction (Stage 1's pattern).
- **Parts:** UNDETERMINED or MARGINAL most likely (§5).
- **MC_Concurrent:** passes (Stage 1's legacy value 0.416; the current panel's concurrent link with search is not known to this lane).
- **MC_PullReliability:** passes (Stage 1: 0.949 over three pulls).

## 10. Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study analyses US search-interest data for the brands of registries fixed in earlier phases (v0.19–v0.23); it performs no new brand selection, and each registry carries its source-phase conflict-of-interest handling forward unchanged. Three items of record apply. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands: Harman International (audio systems), Samsung SDI (battery cells), and Samsung Display (infotainment). The source phase characterized them as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B). In the audiophile-headphones registry, AKG was substituted with Denon before the v0.19 pre-registration lock because AKG's parent, Harman International, is a Samsung subsidiary. Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. A screen of the 112 registry units, recorded in v0.62 DEVIATIONS Entry 0, Part F (November 11, 2026), found agency work for five registry brands by Cheil Worldwide, a Samsung affiliate, or by Iris, the Cheil-owned agency: Chevrolet (Cheil Worldwide, a spot for GM Korea, 2017), BMW (Iris, consumer PR for BMW Group in the UK, 2018), Bentley (Iris, experiential agency of record for Bentley Motors in the Americas, 2021), Jack Daniel's (Iris, UK digital agency, 2022, later replaced) and Eucerin (Iris with Cheil Brazil, Cheil Chile and Cheil UAE, lead search partners for Beiersdorf's skincare brands in Latin America, Brazil and MENAT, 2024). These are agency relationships, not ownership. The same screen found two automotive supply relationships beyond the v0.22 record, handled like the v0.22 supply relationships (disclosed, non-competitive, no restriction on registry composition): Samsung Electronics' $16.5 billion contract to supply semiconductors to Tesla (2025 to 2033) and Samsung SDI's seven-year battery supply agreement with Hyundai Motor Co. (2023). Agency accounts change and are not fully public, so this screen is not exhaustive. Collection and scoring are fully automated against the locked registries; this pre-registration is locked and deposited before any v0.50 statistic is computed and before any monthly snapshot is opened for this study; and the author's affiliation played no role in registry construction, acquisition, scoring, or the resulting verdicts. Samsung Electronics had no role in the design, conduct, analysis, or reporting of this work.

(Text of v1.26 §10 as locked at `f0eff7d` (tag `v1.26-prereg-r1`), itself the v0.41 declaration sent to SSRN on Dec 3, word for word, with three study-specific changes. (1) "This study re-acquires measurements against brand registries fixed in earlier phases" reads "This study analyses US search-interest data for the brands of registries fixed in earlier phases". (2) "Acquisition, coding, and scoring are fully automated" reads "Collection and scoring are fully automated": search-interest values need no coding, and the collection is v0.43's snapshots plus, under Design B, this study's two pulls. (3) "this pre-registration is locked and deposited before any v1.26 call" reads "this pre-registration is locked and deposited before any v0.50 statistic is computed and before any monthly snapshot is opened for this study"; §9.1 says what was already known, including that the Dec 1 snapshot existed before the lock. Denon and the five agency-tie brands stay in every analysis, and every test is also reported without them (sensitivity S-COI, §7). The panel holds no bank, so the bank relationships screened on Nov 24 for the Arm A pre-registration (TD Bank flagged; Chase and Amex disclosed; commit `71e987d`, "bank COI web check in Entry 0 Part E"), which apply only where v0.40's banks are in a panel, don't enter this declaration. No brand outside the five registries is scored.)

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects.

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.

## 11. Design rules for outcome-study pre-registrations (checklist)

| Rule | Status | Where |
|---|---|---|
| 1. Outcome rates by band | Met as a descriptive: mean Y12 by within-category tercile of P_new, pooled and per category | D10 |
| 2. The shape, written in advance | Met: base window, three horizons, the 12-week lookback (PRIOR) and the year-earlier windows are fixed by date, and checked by script | §2, `windows_v0_50.json` |
| 3. Pooled and within category | Met: ρ_pw pools within-category ranks; every test also per category | §2, D2 |
| 4. Each brand once and weighted by size | Partly met: each unit enters each test once (Rare Beauty's two units as in v0.43); a size-weighted version is a sensitivity, and the equal-weighted figure decides | §7 S-Weighted |
| 5. Data as it stood | Met: snapshots as stored on their dates; this study's pulls stored raw; no stored response requested again; every score read from its locked file by SHA-256 | §3, §6.4, §8 |
| 6. Stability before fit | Met: every threshold is v0.43's, fixed before any of these weeks existed; agreement between pulls is checked (MC_PullReliability); nothing is tuned | §2, §4.4 |
| 7. A baseline for reversion | Met: the level control L (regression to the mean) in every test, the momentum control in the momentum pair, and the reversion baseline ρ_pw(L, Y12) printed | §4, D10 |

## 12. Limitations

1. **Search is looking, not buying;** one search engine, one country (v0.43 §6, item 1).
2. **Google Trends values are sampled and rounded.** Three pulls (two under Design A) reduce the noise; they don't remove it.
3. **The term rule is mechanical:** 50 of 112 units are searched by plain term (v0.43 DEVIATIONS Entry 1), and a topic can be the wrong entity of the same name (v0.43 §6, item 3).
4. **Brand-level search mixes categories** for brands that sell in many (v0.43 §6, item 4).
5. **Correlational.** A common cause (a launch, advertising) could produce either sign.
6. **The holiday season.** The outcome weeks are the gift season for four of the five categories. The seasonal form corrects for a brand's own season only as far as last year's pattern repeats.
7. **Dependence on Stage 2.** Same brands, same base window and, for current-panel Presence, the same predictor (§3.1 item 4).
8. **Size.** About 105 brands in five categories: the study can't show the absence of an association (R5 can't occur, §5), and the parts tests are small.
9. **Predictors.** P_new is one wave on three models (N3). The legacy pair uses a retired panel whose headphones waves carry a known artifact ("Sennheiser's Consistency 0.0 is an acquisition artifact (Gemini 2.5 Flash's headphones answers cut at the output limit before any brand)", `STATUS.md`, Nov 12, as quoted by R17's S5); it touches D9 and possibly P_t3, and the units affected are counted before the lock (§14 item 8).
10. **Blindness rests on a record.** The Dec 1 snapshot existed and was public on OSF before this lock (§9.1). The claim that no one looked rests on the programme's record and on the scorer's refusal to open files before the lock and outside the allowed list.
11. **Horizons differ by design:** 12 weeks here, 17 in Stage 2, 22 in Stage 1 (window end to window end).
12. **The echo descriptive** depends on the N3 models' training cut-off dates, not checked in r0.

## 13. DEVIATIONS policy, change log and lock procedure

- **Before the lock.** Clarifications that change no hypothesis, threshold, window, rule, seed or file list are written in this section's change log; any other change restarts the 24 hours (v0.43 §8's rule).
- **`osf/v50/anchor/DEVIATIONS.md`, Entry 0 (ex ante, written before the lock):** the conflict-of-interest handling carried forward as §10 states it (v0.22 tier-2/3 relationships with Harman International, Samsung SDI and Samsung Display; the v0.19 AKG to Denon substitution with the Nov 10 correction; the v0.62 Part F agency and supply ties; no bank in the panel); the programme's record of who opened which snapshot or computed what on weeks after 2026-11-07 (§9.1, §14 item 1); the ID check; GB's and v1.21's status at the lock. **Entry 1:** the lock.
- **After the lock.** Each entry is dated and recorded before the data it could affect, with its type (clarification or deviation), the locked text quoted, the handling and the effect on inference. A locked text never changes: an idea that comes after the data is an exploratory analysis, labelled so, or a follow-up study, and a surprise found after the fact is a lead until a pre-registered study confirms it (CLAUDE.md, Nov 11). No step of this study is a manual check by anyone; every check is automated (CLAUDE.md, Nov 21).
- **Lock procedure.** r1 goes to Pablo through the control chat. It locks on his ok, or 24 hours after it reaches him if he says nothing, whichever comes first (the rule v1.26 applied). Then: `prereg/LOCK_MANIFEST_v0_50.sha256` (this file, the windows and power scripts and outputs, the scorer, the acquisition script, their tests, the closure-record format); commit; tag `v0.50-prereg-r1`; push; deposit `osf/v50/prereg/` and `osf/v50/anchor/` at OSF `ec6wh` → `v50/` and verify their SHA-256 there. Only then may a snapshot be opened for v0.50, or V1 be sent.
- **Where things go (CLAUDE.md, "Deposit convention from January 2027").** That convention says every OSF project is read-only from Feb 19, 2027, and that from January 2027 each new pre-registration goes to OSF Registries, with data, code and outputs on Zenodo. So: a lock in December 2026 deposits on `ec6wh`; a lock that slips into January 2027 goes to OSF Registries. Outputs under Design B (about Feb 4 or 5) can reach `ec6wh` before Feb 19 only if the coordinator counts v0.50 among the studies that "finish there" (rule 2 names v0.45/t5, v1.21, v1.22 and arm A); otherwise, and always under Design A (about Mar 2), they go to Zenodo, linked from the registration (§14 item 13).

**Change log**

- **2026-12-03, r0.** First draft, lane C5 of the control chat. No data opened (§9.2), no request, no paid call, no tag, no deposit.
- **2026-12-03, r0, second commit.** The lag-rule identity check on synthetic data (§2, §15) added; seed 500090 serves only its synthetic worlds. No hypothesis, threshold, window, rule or study seed changed.

## 14. Open items before the lock

1. **Programme record (OPEN).** The coordinator records in DEVIATIONS Entry 0 whether any person, lane or script has opened `snapshot_2026-12-01` (locally or on OSF) or computed any statistic on weeks after 2026-11-07 for these 112 units. This lane can vouch only for its own reads (§9.2).
2. **Kit (OPEN).** `osf/v50/scripts/score_v0_50.py` (imports v0.43's functions unchanged; stage dictionaries; lag tests on −X; readings R; MC_Firewall; SCORED_ONCE; the §6.4 record) and `osf/v50/scripts/acquire_trends_v0_50.py` (V1 to V3; guards of §6.2; mock mode), with tests on synthetic Trends responses: planted lead and lag correlations recovered; the −X identity (lag p equals the lower-tail p of the lead test on the same draws; intervals mirror); the firewall; the fallback cascade of §6.4; V-P4 on Stage 1's archived pulls.
3. **Dry run (OPEN)** on synthetic worlds, replacing §5's approximation (a lead world, a null world, a world repeating Stage 1's negative value, a world with stable year-to-year search ranks).
4. **The P_new file (OPEN)** (V-P2), built once from v0.42's locked outputs and given to Stage 2's `--pnew` as well.
5. **GB (v1.22) and v1.21 (OPEN).** If their results exist at the lock, `H62_Grounding`'s status and D7's label are written in; otherwise the conditional text stands.
6. **The N3 models' training cut-off dates (OPEN)**, read from the vendors' pages, for D4's reading only.
7. **SerpAPI (OPEN):** the plan's monthly limit and any other February use of the key (Design B).
8. **The legacy artifact (OPEN):** units touched in P_t3 and C\*_t3 (limitation 9).
9. **ID and paths (OPEN):** re-check tags, branches, `osf/` folders and the roadmap for v0.50; OSF path `v50/` free (no network call was made in r0).
10. **Closure record (OPEN):** its format, its writer (the coordinator) and its place (`osf/v50/anchor/`).
11. **v1.27 and a v0.43 addendum (OPEN).** If v1.27, or an exploratory v0.43 addendum such as R17 proposed, computes a 22-week horizon profile or any 2025-level statistic before this lock, Entry 0 records what was seen. Those are Stage 1's weeks, not v0.50's, but they shape expectations.
12. **Choices 1 to 10 (OPEN)** confirmed or changed by Pablo.
13. **Deposit route (OPEN):** whether v0.50's outputs may finish on `ec6wh` before its read-only date (Feb 19, 2027) or go to Zenodo (§13); Zenodo needs Pablo's token first (CLAUDE.md, deposit convention, rule 4).

## 15. Files (branch `snapshots-predictive-prereg`)

All under `osf/v50/prereg/`: this file; `windows_v0_50.py` and its output `windows_v0_50.json`; `power_v0_50.py` and its output `power_v0_50.json`; `check_lag_identity_v0_50.py` and its output `check_lag_identity_v0_50.json` (synthetic data only). Nothing else yet: no scorer, acquisition script, kit tests, DEVIATIONS or lock manifest (§14).
