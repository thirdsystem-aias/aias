---
title: "AIAS™ v0.50: Predictive validity on the monthly snapshots. Does Presence lead or lag the next three months of US search interest?"
subtitle: "Pre-registration DRAFT r1 (not locked)"
date: "Saturday, December 5, 2026"
---

AIAS Measurement Program, Third System™. Full study list **#62**, "Predictive validity, all six parts, on the monthly snapshots" (validated-release track). Pre-registration **DRAFT r1**, begun Thu 2026-12-03 and finished Sat 2026-12-05 by lane C9 of the control chat from review R35 of draft r0 (lane C5, same afternoon). Nothing is locked: there is no tag, no OSF deposit, no search-interest request and no paid call. Branch `snapshots-predictive-prereg` (local, no upstream), from `3ed9e1d` (v0.43's Stage 1 scoring commit, which holds v0.43's locked plan, kit, bundles and terms and no monthly snapshot). That base holds none of the predictor files, so r1 freezes byte-identical copies into `osf/v50/registries/inputs/` from the commits that hold them (§3.3, `INPUTS_MANIFEST_v0_50.json`). Study id **v0.50 is provisional** (§0).

Pre-registrant: Pablo Ulpiano González Castro.

**Marks.** **OPEN** = not settled in r1; each is closed before the lock (§14). **[proposed]** = a value or rule this draft chose; it stands as written at the lock unless a later draft changes it.

## For Pablo: what this is, in plain words

v0.43 stores one Google Trends pull of its 112 brands on the first day of each month, from Dec 1, 2026 to May 1, 2027, and doesn't analyse those pulls for its Stage 2 (v0.43 §4.5). This study analyses that period. It asks whether a brand's AIAS scores in mid-November say anything about how its US search interest moves over the next three months, from Nov 8, 2026 to Jan 30, 2027.

Stage 1 of v0.43 (past data) came out against the "AI leads demand" account. Brands with higher June Presence went on to *lose* search interest by November, relative to brands of the same category and search level (ρ = −0.186, FALSIFIED; −0.219 with the momentum control, FALSIFIED and REVERSED). That is what the opposite account, "AI lags", predicts. This study tests both accounts forward, on weeks nobody has analysed, with the current models' scores.

- **What it adds to v0.43 Stage 2.** Its own outcome weeks: Nov 8 to Jan 30 here, while Stage 2 owns Feb 7 to Mar 6, and the week between belongs to neither. Three horizons (4, 8 and 12 weeks) where Stage 2 has one (17 weeks). The lag account as a hypothesis with its own verdict. The current panel's Presence as the primary predictor, with Consistency and Coverage on the same weeks. Grounding's gate came out MARGINAL on Thu Dec 3 (v1.22, `c0b92d2`), so Grounding's test isn't in force and its score is shown as a descriptive only.
- **Data and cost.** No model call. The default design takes three pulls of v0.43's 28 request bundles of its own, on Wed Feb 3, Thu Feb 4 and Fri Feb 5, 2027: 84 Google Trends requests through SerpAPI, on the free plan of 250 searches a month. That copies v0.43's own design (three pulls of one date range, the first a few days after the last outcome week) and gives a result about Fri Feb 5 or Sat Feb 6. The Jan 1 and Feb 1 snapshots are read only as descriptives. Without the new pulls (choice 2) the study uses the Feb 1 and Mar 1 snapshots, the Mar 1 one cut at Jan 30, and reports about Tue Mar 2.
- **A known lean, and the guard r1 adds.** The level control and the outcome's starting point share the same four weeks, and that pushes the statistic toward "AI leads" when nothing is there (review R10, Dec 3). r1 adds a second level control from the four weeks to Oct 10, which shares no week with the outcome. A lead result that drops below 0.10 under it is printed as "not robust to the level control".
- **What it can say.** In a dry run of the scorer on synthetic worlds of 105 brands (§5), it finds a lead association of about 0.23 about seven times in ten, and Stage 1's lag value about half the time when the base window is clean. It can't show that there is *no* association: at this size the 90% interval is too wide for that.
- **Expectation, given Stage 1.** Lead FALSIFIED is the likelier verdict; the lag verdict is open.

### Choices for Pablo (each has a default; silence = the default)

The defaults of choices 1 to 10 are review R35's answers (Dec 3); r1 is written to them. Choices 11 to 13 are new in r1.

1. **Study number v0.50.** Default: yes (§0; OSF path `v50/` is re-checked at the lock).
2. **Design B** (three pulls of v0.50's own on Feb 3, 4 and 5; the Feb 1 snapshot as a descriptive; result about Fri Feb 5) **or Design A** (snapshots only: Feb 1 and Mar 1, the Mar 1 pull cut at Jan 30; result about Tue Mar 2). Default: B, at $0 on SerpAPI's free plan (§3.2, §6). A stays the fallback (§6.4).
3. **Lead and lag as two directional hypotheses on one statistic, both primary.** Default: yes, with the pair stated as a two-sided test at 10% and lag CONFIRMED stated as a lower bar than v0.43's REVERSED label (§2, §4.1).
4. **Primary predictor:** current-panel Presence at t₄ (P_new), read from the stored column `P_comparator` by exact text, ties kept (§2, §3.3); legacy Presence at t₃ as a secondary bridge to Stage 2's primary. Default: yes.
5. **Parts:** Consistency and Coverage verdict-bearing; Grounding NOT IN FORCE (GB = MARGINAL) and shown as descriptive D8, with no later gate reviving it in v0.50; Sentiment descriptive only; Ranking within Presence. Default: yes.
6. **The "echo" question** (does Presence match last year's search level better than this autumn's or this winter's) as a descriptive without a verdict. Default: yes.
7. **Lock by Fri Dec 18,** only once R35's three blocking items are closed (r1 closes them, subject to the lock items of §14), and in any case before Fri Jan 1. Default: yes.
8. **Joint reading with Stage 2 and the counting rule** (§4.5): never two independent tests; the same LAG bar at both horizons; the level-control clause in J1 and J2. Default: yes.
9. **Run only after every v0.43 Stage 2 amendment is deposited or declared not made** (the closure record, which now lists R10's proposed amendment too), or after Stage 2's first pull is on record. Design B's early date then depends on AIAS 5.0's lock by about Fri Jan 29 (§3.4). Default: yes.
10. **COI text:** v1.26 §10 with three listed changes, the third tied to DEVIATIONS Entry 0 (§10). Default: yes.
11. **The record of the December snapshot and the graded rule** (§4.6, §9.1). If anyone saw only file names or dates, that's recorded and changes nothing. If anyone saw a value of the December snapshot or computed a statistic on a week after Nov 7 before the lock, the lock stops and you choose between "not run" and a run labelled "partly seen" with no CONFIRMED word. Default: the rule as written.
12. **R10's Stage 2 amendment** (the same early-window level control for Stage 2, deposited before Stage 2's first pull). It's a v0.43 decision; v0.50's closure record lists it either way. Default: make it, so both horizons carry the same guard.
13. **Where the record lives after Feb 18, 2027:** pre-registration and anchor on `ec6wh` at a December lock; DEVIATIONS entries and outputs dated after Feb 18 on Zenodo, linked from the anchor file (needs your Zenodo token). Default: yes (§13).

## 0. Status, scope and lineage

| Field | Value |
|---|---|
| Status | DRAFT r1, begun Thu 2026-12-03 and finished Sat 2026-12-05 by lane C9, from review R35 of r0 (3 blocking, 12 should-fix, 8 nits; change log in §13). Not sent, not locked. |
| PHASE_ID | v0.50, provisional. Checked Thu 2026-12-03, 15:48 CST: no tag, no local or origin branch and no `osf/v50` folder on any ref; the roadmap's v0.50 line is a provisional Ranking slot, closed with Ranking on Nov 12: the working copy `Try system book/aias_roadmap_ssot.md`, line 81, reads "RS regime / typology emergence", and the copy committed on this branch, `kickoffs/aias_roadmap_ssot.md`, line 54, reads "RS × Identity Load" (as quoted by R35, nit 2); the roadmap gives each phase "the next free number when it is scaffolded". Taken nearby: v0.47 (t₆, provisional), v0.48 (Option B, tag `v0.48-prereg-r1`), v0.49 (#63, draft r0 of Dec 3); methodology numbers v1.27 (#60 draft), v1.28 (draft r0 on branch `il-coverage-followup-prereg`) and v1.29 (lane C4's pick). Re-checked at the lock. Seeds (§2) stay if the number changes. |
| Study list | #62, "Predictive validity, all six parts, on the monthly snapshots", goes in "Validated AIAS 5.0" (list estimate 4/23/2027). STILL_NEEDS (`papers/aias_5_0/STILL_NEEDS_aias_5_0.md`, branch `aias-5.0-draft`, `b1b024a`) row 21 and item B2: "pre-register by ~Fri 12/18 (*proposed*)", run "~Tue 3/2 (*proposed*, after the Mar 1 snapshot)". Under r1's default design the run is about Fri Feb 5 (§3.4). "All six parts" predates the Nov 12 renaming: five parts remain, with Ranking reported within Presence. |
| PHASE_TYPE | Validity study on scheduled search-interest data. No model call. The default design adds three Google Trends pulls (84 requests on the free plan, §6). |
| Relation to v0.43 | v0.43's locked header (tag `v0.43-prereg-r1`, `8c96d9c`) calls its Stage 2 "the Presence and Consistency part of #62". This study is the rest of #62: the analysis of the monthly snapshots that v0.43 §4.5 stores ("stored, and not analysed for Stage 2"). It changes no locked text of v0.43, adds nothing to Stage 2 and is not an amendment under v0.43 §2.6. |
| Inherits, unchanged | From v0.43 (locked at `8c96d9c`; kit and run-time records at `3ed9e1d`): the 112 units (`osf/v43/registries/units_v0_43.csv`), bundles (`bundles_v0_43.json`, SHA-256 `7d6b08ca…`), terms (`terms_v0_43.json`, `2e83420f…`), request parameters (§4.1), re-send rule (§4.4), the definitions of §2.1 (windows, change, level, momentum, seasonal adjustment, ρ_pw\|Z, permutation p, bootstrap, minimum n, verdict rule and the REVERSED label), the definedness, combination and chaining rules (§5.2 with clarifications C1 to C8 and DEVIATIONS Entry 1's C11), and the functions of `trends_common_v0_43.py` and `score_v0_43.py`, which v0.50 imports unchanged. |
| Context | v0.43 Stage 1, scored once at `3ed9e1d` (`osf/v43/v43_stage1_run_log.md`): H_Pred_Presence FALSIFIED (ρ −0.186, n 105); H_Pred_Presence_SA FALSIFIED (−0.147, n 101); H_Pred_Presence_Momentum FALSIFIED, REVERSED (−0.219, n 103); H_Pred_Consistency UNDETERMINED (0.064, n 52); MC_Concurrent 0.416 (n 112); MC_PullReliability 0.949. Public since Nov 15 (review R17 of Dec 3, citing lane R10). |
| Design rules | The seven rules for outcome-study pre-registrations (CLAUDE.md, S&P lessons, rule 6), checked in §11. |

## 1. Research questions

- **RQ1 (lead or lag).** At equal mid-November search level, do brands with higher current-panel Presence gain US search interest over the next 12 weeks (the lead account of v0.43 §1), or lose it (the lag account), relative to brands of the same category?
- **RQ2 (beyond momentum).** Does the answer hold when the brand's search trend over the 12 weeks before is held equal?
- **RQ3 (own season).** Does it hold against the brand's own change over the same weeks a year earlier?
- **RQ4 (horizon).** How does the association move between 4, 8 and 12 weeks? (descriptive)
- **RQ5 (parts).** Do Consistency and Coverage say anything about the same change beyond Presence and search level? (Grounding is shown as a descriptive, §4.3.)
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
| EARLY | 2026-10-10 | 2026-09-13 to 2026-10-10 | level control of sensitivity S-EarlyLevel: the four weeks just before B, sharing no week with the outcome (R10's proposal for Stage 2; a Saturday, checked by v0.43's `window_starts` in the kit's tests) |
| B′ | 2025-11-08 | 2025-10-12 to 2025-11-08 | B one year (52 weeks) earlier |
| E3′ | 2026-01-31 | 2026-01-04 to 2026-01-31 | E3 one year earlier |
| Stage 2's W_end (not v0.50's) | 2027-03-06 | 2027-02-07 to 2027-03-06 | v0.43 §2.4, for reference only |

- **Change (outcome).** Y_h = ln[(S_b(E_h) + 1) ÷ (S_b(B) + 1)] inside one request, so it doesn't depend on the request's scale. Defined in a pull if S_b(B) + S_b(E_h) ≥ 4 in at least one of b's bundles; for a unit in two bundles, the mean of the values from the bundles that meet the rule (C3). Combined over pulls as the mean over the pulls in which it is defined; undefined if defined in fewer than two pulls (§5.2). **The primary outcome is Y12 = Y_3 (B → E3).**
- **Seasonally adjusted change.** Y12^SA = Y12 − Y12′, with Y12′ the same change one year earlier (B′ → E3′); defined where both are.
- **Level (control).** L_b = the within-substrate rank of b's chained level over B, averaged over pulls (§5.2, C4). **Early level** (S-EarlyLevel, §7): the same rank over W(2026-10-10).
- **Momentum (control).** M_b = ln[(S_b(B) + 1) ÷ (S_b(PRIOR) + 1)], with the same definedness and combination rules.
- **One code path.** Each quantity above is exactly what v0.43's `pull_stats` and `combine_pulls` return when given the stage `{"prior": 2026-08-15, "base": 2026-11-07, "end": E_h}` (`pull_stats` accepts a stage dictionary as well as a stage number). The scorer passes that dictionary and changes no function (§7, V-P4).
- **Predictors.** P_new (Presence on the current panel at t₄), P_t3 (legacy Presence at t₃), C\*_t4 (Consistency), Cov\*_t4 (Coverage), G\*_t4 (Grounding); sources, counts and conditions in §3.3. P_new = 100 · (r + 2π̂)/3 on N3 without search (S0), v0.43 §2.1's definition.
- **ρ_pw|Z.** v0.43 §2.1 in its centred form (C1): within each substrate, Y, X and each control are ranked (average ranks); the ranks of Y and of X are each regressed by ordinary least squares on an intercept and the control ranks; the residuals are pooled over substrates; ρ_pw|Z is Pearson's r of the pooled residuals. **Ties:** X is read from its stored text (§3.3) and never recomputed before ranking; equal stored values are ties and take average ranks, as do equal values of Y and of the controls.
- **Permutation p and bootstrap.** As v0.43 §2.1 and C6: within-substrate shuffles of X's residuals, 10,000 draws, p one-sided in the test's direction with the two-sided p reported; units resampled within substrate, 10,000 resamples, percentile 90% and 95% intervals; one generator per test, permutations first, then bootstrap; a resample with undefined ρ is dropped and counted.
- **Seeds.** 500041 (primary pair), 500042 (momentum pair), 500043 (seasonal pair), 500044 (legacy pair), 500045 (Consistency), 500046 (Coverage), 500047 (Grounding; unused while GB ≠ PASS, §4.3), 500048 (manipulation checks, in §4.4's order), 500049 (descriptives, in §7's order), 500050 (sensitivities, in §7's order); 500090 generates the synthetic worlds of the r0 identity check only (lag rule below), and 500091 those of the r1 dry run only (§5). How one seed serves a list of computations is fixed in §7 (Generators). Checked on Dec 3 with `git grep` over every local branch for six-digit numbers 500000 to 500099 in `.md`, `.py` and `.txt` files: the only hits are v1.22's withdrawn "seed + 500000" text. v0.43 and its two deposited amendments use 430041 to 430052, and AIAS 5.0 r0 proposes 430053 and 430054 for its Appendix A variants; t₆ (draft) uses 470041 to 470047, v0.49 (draft) 4900NN, AIAS 5.0 r0 505000 to 505099.
- **α.** 0.05 per test, no multiplicity correction; every test is reported. Read as a pair, the primary test is two-sided at 0.10 for CONFIRMED and prints a directional sentence in about one null study in five (§4.1, §5).
- **Minimum n.** A Presence test with fewer than 60 units with a defined outcome, or a rated-only test (C\*, Cov\*, G\*) with fewer than 30, is UNDETERMINED (v0.43 §2.1).
- **Lead rule (v0.43 §2.1, unchanged).** CONFIRMED if ρ ≥ 0.15 and one-sided p (positive) < 0.05 · FALSIFIED if the upper end of the 90% interval is below 0.10 · MARGINAL if ρ > 0 and p < 0.10, and neither of the above · UNDETERMINED otherwise. Label REVERSED if ρ < 0 with two-sided p < 0.05.
- **Lag rule (the mirror image).** CONFIRMED if ρ ≤ −0.15 and one-sided p (negative) < 0.05 · FALSIFIED if the lower end of the 90% interval is above −0.10 · MARGINAL if ρ < 0 and p < 0.10, and neither of the above · UNDETERMINED otherwise. Label REVERSED if ρ > 0 with two-sided p < 0.05 (here, evidence in the lead direction). **Computed as v0.43's `run_stat` and `verdict` applied to X′ = −X with the same seed:** the ranks of −X are the reversed ranks of X, so ρ, the permutation draws and the bootstrap resamples are the lead test's with the sign changed, and v0.43's positive-direction rule on −X is exactly the rule above on X. Checked in r0 with v0.43's own functions on five synthetic worlds (planted associations from +0.45 to −0.45, with ties; 10,000 draws): ρ mirrors, the one-sided p of −X equals the lower-tail p of X on the same draws, the 90% and 95% intervals mirror, and the verdicts and labels agree in every world (`prereg/check_lag_identity_v0_50.py`, output `check_lag_identity_v0_50.json`, "ALL PASS"). The kit's tests repeat the check (`t_lag_identity`, §15).

## 3. Design

### 3.1 Who owns which weeks: the rule against double counting

1. **Outcome weeks.** The weeks after Sat 2026-11-07 are divided between the two studies, and no week is shared. v0.50 owns Sun 2026-11-08 to Sat 2027-01-30 (12 weeks: E1, E2, E3). v0.43 Stage 2 owns its end window, Sun 2027-02-07 to Sat 2027-03-06 (W(2027-03-06), v0.43 §2.4). The week Sun 2027-01-31 to Sat 2027-02-06 belongs to neither, and so do the weeks after Sat 2027-03-06, which are left for later studies.
2. **What each statistic may touch.** No v0.50 statistic uses any week after Sat 2027-01-30. No verdict-bearing statistic of Stage 2 uses a week from Nov 8 to Jan 30: by its locked windows Stage 2 reads only W(2026-11-07), W(2027-03-06) and the same two windows a year earlier (v0.43 §2.1, §2.4, §2.5, §4.5), and the deposited Coverage and Grounding amendments keep those windows ("this section's outcome, windows, statistic and verdict rule unchanged", §2.6). Stage 2's descriptive 7, "the monthly series (§4.5): each unit's weekly chained index, shown descriptively", is a display without a verdict. Stage 2's scorer writes that series from every `snapshot_*` folder (`monthly_series` in `score_v0_43.py`), so v0.43 itself will display v0.50's weeks when Stage 2 is scored, no earlier than Wed 2027-03-10. That's after v0.50's scoring run under either design.
3. **Which files v0.50 opens.** Only: v0.50's own pulls V1 to V3 and their make-up folders (§3.2, range end 2027-01-30); v0.43's snapshots of 2027-01-01 and 2027-02-01, as the as-of descriptives (D3); under Design A only, the 2027-02-01 and 2027-03-01 snapshots as primary pulls, with every week after 2027-01-30 removed at parse time, before any chaining, sum or rank (the 2027-04-01 snapshot replaces a missing one only as §6.4 item 5 says). v0.50 never opens the 2026-12-01 snapshot (r1 drops the sensitivity that needed it, §7), Stage 1's pulls (except parity gate V-P4 at the lock, §8) or Stage 2's pulls (`data/trends_raw/stage2_*`). Before the scoring run the acquisition script reads only metadata of v0.50's own records (status, dates, request times) and no value.
4. **Shared baseline, dependent results.** Both studies measure change from B (Oct 11 to Nov 7, 2026), a window before either outcome period, on the same 112 brands, and for current-panel Presence with the same predictor (P_new at t₄ is X in Stage 2's `H_Pred_Presence_NewPanel` and in v0.50's primary pair). The two results are therefore correlated by construction: one question answered at two horizons on separate weeks, which never count as two independent tests. The shared base window also gives both studies the same lean toward "AI leads" (§5, limitation 13); the level-control clause (§4.2) and R10's proposed Stage 2 amendment (§3.4) guard both horizons the same way.
5. **Counting.** No tally in any paper, release, report, brief, website page, Claims Register row or study-list row counts v0.50 and Stage 2 as two independent confirmations, or as two independent falsifications. §4.5 fixes the sentences that print them together.
6. **Order.** v0.50 locks, and its anchor is on OSF, before v0.50 opens any snapshot or sends any request (§3.4). Its scorer refuses to run until every v0.43 Stage 2 amendment the programme will make has been deposited or declared not made (the closure record, §3.4), or until Stage 2's first outcome pull is on record, after which v0.43 §2.6 allows no further amendment. So no Stage 2 amendment is written after v0.50's result is known. If one is deposited after v0.50's scoring run all the same, every joint sentence of §4.5 treats it as exploratory. Stage 2 is locked, and nothing in v0.50's result can change its tests.

### 3.2 Pulls

**Design B [proposed default; choice 2].** Three pulls of v0.50's own with one date range, 2025-05-04 to 2027-01-30, called the primary pulls:

- **V1** on Wed 2027-02-03, **V2** on Thu 2027-02-04 and **V3** on Fri 2027-02-05: each one pull of v0.43's 28 bundles with v0.43's terms and request parameters (§4.1: SerpAPI `google_trends`, `data_type=TIMESERIES`, `geo=US`, all categories, web search, `tz=0`, up to five terms), the date range fixed at 2025-05-04 to 2027-01-30. V1 comes four days after the last outcome week ends (Sat Jan 30). v0.43's own pulls waited at least that long (Stage 1's first pull was on Nov 12 for a range ending Nov 7); whether Google's weekly values are final sooner isn't known (review R35, S5).
- **Re-sends** as v0.43 §4.4: a request that errors, returns no timeline or fails MC_Weekly is re-sent up to twice the same day, then recorded as missing for that pull. MC_Weekly is checked on all ten windows the scorer reads (§4.4), so a partial or missing week in any of them triggers a re-send.
- **Spacing** as v0.43 §4.3, read as last request of one pull (its make-up requests included) to first request of the next: at least 24 hours. V1's first request not before 2027-02-03 06:00 UTC.
- **Storage.** Raw responses as returned, with parameters and UTC time, in `osf/v50/data/trends_raw/v50_pull_<n>/<substrate>_b<j>.json`, make-up requests in `v50_pull_<n>_makeup/`, in v0.43's record format.
- No file of Design B holds a week after 2027-01-30, so no truncation is needed and no file holds a week of Stage 2's end window.
- **S_Feb** (v0.43's snapshot of Mon 2027-02-01, range end Sat 2027-01-30) and **S_Jan** (Fri 2027-01-01, range end Sat 2026-12-26) are read as the as-of descriptives (D3) only. They never enter a verdict. In r0, S_Feb was a primary pull; r1 moves it out because it's requested about 30 hours after the last outcome week ends and because v0.43's snapshot command checks MC_Weekly only on the four weeks before its range end, with no re-send for a partial week elsewhere (R35, S5).

**Design A (choice 2's alternative, and the fallback of §6.4).** Primary pulls = {S_Feb, S_Mar}, where S_Mar is v0.43's 2027-03-01 snapshot with every week after 2027-01-30 removed at parse time, plus any of V1 to V3 that did complete. No new request. Result about Tue 2027-03-02. With two pulls, MC_PullReliability rests on one pair of unlike requests and every verdict carries the flag "two pulls". The cut keeps late weeks out of every computation, and it can't keep them out of the stored values: Google scales each request to its own maximum over the whole range and rounds, so in S_Mar the weeks to Feb 27 (three of them in Stage 2's end window) help set the scale before the parser drops them. Y12 is a ratio inside one request, so the effect runs only through rounding and the "+ 1" and is small; it's one more reason for Design B (R35, S9).

**The December snapshot.** S_Dec (2026-12-01, range end Sat 2026-11-28) isn't opened by v0.50 at all. r0 used it for sensitivity S-IndepLevel, which r1 drops (§7).

### 3.3 Predictors and their sources (all archived or scheduled; none is new)

| Score | Wave, panel, condition | Source (file at commit) | Defined or rated (of 112) | Role |
|---|---|---|---|---|
| P_new | t₄ (v0.42, from 2026-11-11), N3, S0 | the stored column `P_comparator` of `osf/methodology/v1_12/v112_unit_table.csv` at `949be61` (SHA-256 `06b78750…16e97b0`), the P that AIAS 3.0 released (AIAS 4.0 §3 at `fffb9f8`: "P = `P_comparator`"); written by exact text to `osf/v50/registries/pnew_v0_50.csv` (SHA-256 `75a53322…e2459dc`) | 112 | primary pair; control in the parts tests |
| P_t3 | t₃ (v0.41, legacy six-model panel, 2026-11-09) | `osf/v43/registries/units_v0_43.csv`, column `P_t3` (v0.43's frozen input) | 112 | legacy pair |
| C\*_t4 | t₄, N3, S0 | `C_star_comparator`, same v1.12 file (AIAS 3.0's released C\*) | 70 | H62_Consistency |
| Cov\*_t4 | t₄ week, N3, S0 | `cov_star` with `rated` = 1, same v1.12 file (v1.12 §2.4 at its floor) | 51 | H62_Coverage |
| G\*_t4 | t₄, N3, S1 | `osf/methodology/v1_13/v1_13_verdicts.json` at `07d0e6c` (SHA-256 `896f08d3…f29f1cd57`), `units[].G_star`, `.rated`, joined through a crosswalk built at the lock (§14 item 9) | 42 | descriptive D8 only (H62_Grounding NOT IN FORCE, §4.3) |
| π̂ (recall) | t₄, N3, S0 | `pi_hat_N3_S0`, same v1.12 file | 112 | descriptive D5 |
| P_new at t₅ | t₅ (v0.45, from 2026-12-03), N3, S0 | v0.45's scored outputs, when they exist (STILL_NEEDS row 6: about Dec 10) | OPEN | descriptive D6 |
| TONE_t4 | t₄, N3, S0 | v1.21's scored outputs, if v1.21 is scored (on Dec 3 it has tag `v1.21-prereg-r1` and no scoring tag) | OPEN | descriptive D7 |
| C\*_t3 | t₃, legacy | `units_v0_43.csv`, column `C_star_t3` | 54 | descriptive D9 |
| S-Q inputs | t₄, straight-quote reading | `osf/methodology/v1_12/sensitivity/v112_unit_table_SQ.csv` at `779da4c` (SHA-256 `7f206a3c…09658fcab8`), as AIAS 4.0 §10.2 cites it | as above | sensitivity S-Q |

The counts of P_new, P_t3, C\*_t4, Cov\*_t4, C\*_t3 and π̂ were made by lane C5 on Dec 3 from the files named (a count of defined cells; no statistic). G\*'s 42 is quoted from AIAS 4.0 §0.2 (locked `fffb9f8`), which reads it from v1.13's `units[].rated`. **Frozen copies.** The three source files are copied byte for byte into `osf/v50/registries/inputs/` (`INPUTS_MANIFEST_v0_50.json` gives source commit, source path and SHA-256 for each; gate V-P3 checks them). The scorer reads only those copies and the v0.43 registries in the tree.

**X is the stored column (tie rule).** The P_new file holds `P_comparator`'s decimal text for each unit, copied character for character, in the order of `units_v0_43.csv`. The same file, byte for byte, is what v0.43 Stage 2 receives through `score_v0_43.py --pnew`; its SHA-256 goes into the closure record. Within substrates the stored column has 68 exactly tied pairs and no unequal pair closer than 10⁻⁹ (R35's count; lane C9 re-counted the frozen copy on Dec 3 and found the same, counts only); `pi_hat_N3_S0` has 74, `C_star_comparator` 9 and `P_t3` 70 (R35). A recomputed value that agrees only within 10⁻⁹ could break any of those ties and change the ranks, the fault the programme corrected on Nov 30 ("Brands with equal φ were ranked by rounding noise", corrections log rows of Nov 30 as quoted by R35). So the recomputation of V-P2 is a gate only (§8), and no value is recomputed before ranking.

**Coding.** The locked coding is primary for every score, as AIAS 3.0 §10.2 and AIAS 4.0 §3. The reason is the joint reading: Stage 2's `H_Pred_Presence_NewPanel` reads P_new from its locked scoring outputs, and the two horizons need one X. The locked coding carries a known error for the two registry names with an apostrophe, Paula's Choice (skincare) and L'Oréal Paris (cosmetics), whose rows the v0.42 erratum of 2026-11-25 calls affected ("Effect on the two brands' rows: large."; limitation 9). The straight-quote reading (S-Q; v0.45 DEVIATIONS Entry 2) is a sensitivity beside every verdict (§7).

### 3.4 Timing and order

| When (2026 to 2027) | What | Source |
|---|---|---|
| Thu Dec 3 | draft r0 (lane C5), review R35, draft r1 (lane C9) | |
| by Fri Dec 18 [proposed]; latest Thu Dec 31 | DEVIATIONS Entry 0 written by the coordinator (§13); the draft to Pablo; lock under the programme's rule (his ok through the control chat, or 24 hours after it reaches him); tag `v0.50-prereg-r1`; push; OSF deposit of `prereg/`, `anchor/`, `registries/` and `scripts/` at `ec6wh/v50/` | STILL_NEEDS row 21; §13 |
| Fri Jan 1 | S_Jan (v0.43, scheduled; descriptive here) | v0.43 §4.5 |
| by about Fri Jan 29 [proposed] | **closure record** `osf/v50/anchor/stage2_amendments_closed_v0_50.json`, written by the coordinator (format in §13): each v0.43 Stage 2 amendment the programme will make, with its OSF path and SHA-256, or a dated statement that it won't be made. The list: Coverage (deposited Nov 27); Grounding (conditional; its own text says "Deposited 2026-11-29" and its OSF receipt commit `b4771a9` is dated 2026-11-30; void since GB = MARGINAL, with the dated note its text requires); AIAS 5.0's Appendix A, deposited with that pre-registration's lock; R10's proposed early-window level control for Stage 2 (Dec 3); any Sentiment amendment. Plus the SHA-256 of the P_new file given to Stage 2. If AIAS 5.0 isn't locked by about Jan 29, the record can't close in time: the scorer then waits for Stage 2's first pull (no earlier than Wed Mar 10) and Design B's month is lost | §3.1 item 6 |
| Mon Feb 1 | S_Feb (v0.43, scheduled; descriptive here) | v0.43 §4.5 |
| Wed Feb 3, Thu Feb 4, Fri Feb 5 | V1, V2, V3 (Design B); any make-up request the next UTC day | §3.2 |
| about Fri Feb 5 or Sat Feb 6 | scoring, once (Design B), if the closure record exists | §7 |
| Fri Feb 12 to Sun Feb 14 | t₆ collection (its own study; no interaction with v0.50) | t₆ draft r1 |
| Thu Feb 18 | last day for new files on `ec6wh`; later records go to Zenodo (§13) | CLAUDE.md, deposit convention |
| Mon Mar 1, about Tue Mar 2 | Design A only: S_Mar, then scoring once | §3.2 |
| Wed Mar 10 onward | v0.43 Stage 2 pulls; nothing of v0.50 touches them | v0.43 §4.5 |

## 4. Hypotheses and verdict rules

Every test uses the units with a defined outcome, a defined predictor and defined controls. Y = Y12 unless stated.

### 4.1 PRIMARY: one statistic, two accounts (`H62_Lead`, `H62_Lag`)

**Statistic.** ρ62 = ρ_pw(P_new at t₄, Y12 | L), seed 500041. It is v0.43 Stage 2's `H_Pred_Presence_NewPanel` statistic (same X, same control, same base window B) at a 12-week horizon on v0.50's own weeks, where Stage 2 reads 17 weeks on its own. B ends on the last Saturday before t₄'s calls began (2026-11-11), v0.43 §2.1's schedule rule; t₃'s calls (2026-11-09) give the same B for the legacy pair. E3 is the end window because it keeps v0.43's outcome form (two four-week windows) at the longest horizon v0.50 owns; E1 and E2 give the horizon profile (D1).

- **`H62_Lead` (account 1 of v0.43 §1, "AI availability leads").** Among brands of the same category and the same mid-November search level, those with a higher Presence score on the current panel gained more US search interest by late January 2027. **Lead rule** (§2).
- **`H62_Lag` (account 2 of v0.43 §1, "AI availability lags").** Among the same brands, those with a higher Presence score lost more US search interest by late January 2027. **Lag rule** (§2), computed on −P_new with seed 500041, so both verdicts come from the same ρ62, draws and resamples.

Why two hypotheses: v0.43 made the lead direction its test and recorded the lag direction only as a label (REVERSED). After Stage 1 the lag account is the live alternative (review R17, Dec 3: "A confirmatory lag test belongs in #62 or a Stage 2 amendment"), and a label can't be falsified. Each account now has a verdict that can come out CONFIRMED or FALSIFIED.

**The bar for each account, stated plainly.** Read as a pair, the primary test is two-sided at 0.10 for a CONFIRMED in either direction: with no true association each test is CONFIRMED in about 5% of samples, so the pair returns a CONFIRMED about one time in ten and a directional sentence (R1 to R4) about one time in five (§5's dry run, clean base window: 11.7% and 22.0%). Lag CONFIRMED is also a lower bar than the one v0.43 fixed for lag evidence before any data: v0.43's REVERSED label needs a two-sided p < 0.05, about |ρ̂| ≥ 0.203 at n = 105 on r0's approximation, while lag CONFIRMED needs a one-sided p < 0.05, about ρ̂ ≤ −0.171 (R35's arithmetic). The bar was set after Stage 1 pointed toward lag. r1 keeps it, because the lag account needs a verdict of its own that can come out CONFIRMED or FALSIFIED on unseen weeks (review R17), and because one code path for both directions (the lead rule on −X) keeps the pair checkable. Where the two horizons are read together (§4.5), LAG at 12 weeks needs v0.43's bar as well. With eight directional Presence tests in all (four pairs) at 0.05 each, every test is reported and none is corrected.

### 4.2 Reading of the primary pair: every combination

The pair's reading is the study's headline. Secondary tests never change it.

| `H62_Lead` \\ `H62_Lag` | CONFIRMED | MARGINAL | FALSIFIED | UNDETERMINED |
|---|---|---|---|---|
| **CONFIRMED** | cannot occur (ρ62 ≥ 0.15 and ≤ −0.15) | cannot occur (lag MARGINAL needs ρ62 < 0) | **R1** | **R1**, adding "The lag-side interval is wide." |
| **MARGINAL** | cannot occur | cannot occur | **R2** | **R2** |
| **FALSIFIED** | **R3** | **R4** | **R5** (not expected at this study's size, §5) | **R6** |
| **UNDETERMINED** | **R3**, adding "The lead-side interval is wide." | **R4** | **R7** | **R8** |

Fixed sentences, filled mechanically by the scorer (`reading()` in `score_v0_50.py`). "{s}" stands for: "ρ = …, 90% interval … to …, two-sided p = …, n = …; with the level from the four weeks to 10 October 2026, ρ = …". R1 and R3, R2 and R4, and R6 and R7 are word-for-word mirrors (the kit's tests check it).

- **R1 Lead.** "Brands with higher current-panel Presence in November gained more US search interest over the next 12 weeks than brands of the same category and search level, the pattern the lead account predicts ({s})."
- **R2 Weak lead.** "The association was in the lead direction but short of the pre-registered bar ({s})."
- **R3 Lag.** "Brands with higher current-panel Presence in November lost more US search interest over the next 12 weeks than brands of the same category and search level, the pattern the lag account predicts ({s})."
- **R4 Weak lag.** "The association was in the lag direction but short of the pre-registered bar ({s})."
- **R5 Neither.** "The 12-week association lies between −0.10 and 0.10 ({s})."
- **R6 No lead, lag not shown.** "The lead account is not supported at 12 weeks; the data don't establish the lag direction either ({s})."
- **R7 No lag, lead not shown.** "The lag account is not supported at 12 weeks; the data don't establish the lead direction either ({s})."
- **R8 Inconclusive.** "At 12 weeks the data support neither account and rule out neither ({s})."
- **R9 Too few brands.** Fewer than 60 units with a defined outcome: both tests UNDETERMINED; "Too few brands had a measurable change in search interest (n = …)."
- **R0 Void.** §4.6: "VOID: …" with the reason; no verdict word is printed for any test.

**Level-control clause (fixed now).** When the reading is R1 or R2 and ρ under S-EarlyLevel (the same test with L taken from W(2026-10-10), §7) is below 0.10, the sentence is followed by "The association was not robust to the level control."; when that ρ can't be computed, by "The level control could not be computed." The clause is one-sided because the lean it guards against is one-sided: the shared base window pushes ρ62 up when nothing is there (R10 §7.1), which can produce a lead result and can only weaken a lag result. R3 and R4 print both values and add nothing. The flags of §4.4 follow the sentence.

**Partly-seen runs.** If Pablo chose a run labelled "partly seen" under §4.6, every sentence starts "Partly seen (3 of 12 outcome weeks): ", and any test that meets its CONFIRMED rule is printed MARGINAL with the label "PARTLY SEEN: meets the CONFIRMED rule".

**REVERSED inside the pair.** With a lag test present, the lead test's REVERSED label and the lag test's CONFIRMED are two readings of nearly the same event at two bars: REVERSED needs ρ62 < 0 with two-sided p < 0.05, and lag CONFIRMED needs ρ62 ≤ −0.15 with one-sided p < 0.05 (§4.1). A REVERSED label on either test is printed beside its verdict and changes no reading; §4.5 uses both.

### 4.3 SECONDARY

| Tag | X | Z (controls) | Y | Seed | Rule | Minimum n |
|---|---|---|---|---|---|---|
| `H62_Lead_Mom`, `H62_Lag_Mom` | P_new at t₄ | L, M | Y12 | 500042 | lead; lag | 60 |
| `H62_Lead_SA`, `H62_Lag_SA` | P_new at t₄ | L | Y12^SA | 500043 | lead; lag | 60 |
| `H62_Legacy_Lead`, `H62_Legacy_Lag` | P_t3 (legacy panel) | L | Y12 | 500044 | lead; lag | 60 |
| `H62_Consistency` | C\*_t4 (rated units) | L, P_new | Y12 | 500045 | lead, with the REVERSED label | 30 |
| `H62_Coverage` | Cov\*_t4 (rated units) | L, P_new | Y12 | 500046 | lead, with the REVERSED label | 30 |
| `H62_Grounding` | G\*_t4 (rated units) | L, P_new | Y12 | 500047, unused | **NOT IN FORCE**: v1.22's GB = MARGINAL (below); G\*_t4 is shown as descriptive D8 | 30 |

- **Why momentum.** Stage 1's strongest negative result was the momentum test (−0.219, REVERSED), and the lag account says momentum carries brands further down. Holding the 12-week trend before B equal asks whether Presence adds anything beyond the trend search already shows.
- **Why the seasonal form.** Nov to Jan is the gift season for four of the five categories. Within-category ranks remove a category's own season and leave each brand's own season in place (v0.43 §2.3's reason).
- **Why the legacy pair.** It is Stage 2's primary predictor (P at t₃) on v0.50's weeks, so the two horizons can be read for the legacy panel as well (§4.5).
- **Why the parts take Z = {L, P_new}.** v0.43 §2.6's form, used by the deposited Coverage and Grounding amendments: a part's worth as a separate score depends on what it says beyond Presence and search level. The lead rule with the REVERSED label, as those amendments. Lag pairs are reserved for Presence, where the two accounts of v0.43 §1 are stated.
- **Sentiment.** Its Paper A separability leg against Presence was FALSIFIED (v1.20). Under v0.43 §2.6's rule, adopted here ("A component that failed its Paper A separability gate is not added"), its test is descriptive (D7). Choice 5.
- **Ranking.** Reported within Presence since Nov 12; no separate test.
- **Grounding.** GB is the primary verdict `verdicts.GB` of `osf/methodology/v1_22/outputs/stage1/v122_stage1.json` at `c0b92d2` (tag `v1.22-stage1-scored`, Thu 2026-12-03, 08:29 CST, "v1.22 Stage 1 run once (Thu 2026-12-03, 14:26-14:27 UTC): GB MARGINAL"). A sensitivity's word doesn't count, so the same file's `S-Cited` sensitivity, which reads PASS, plays no part. So `H62_Grounding` is NOT IN FORCE, seed 500047 stays unused, and G\*_t4 is shown as D8. v0.50 follows no later Grounding gate (AIAS 5.0's open question 7 included): a gate issued after this draft doesn't bring the test back here. What follows: the verdict-bearing parts are Consistency and Coverage, and the Grounding amendment to Stage 2 is void by its own rule ("with FAIL, MARGINAL or UNDETERMINED it is void, and a dated note deposited beside it within one day of GB's issue records GB's word", as quoted by R35), so the closure record lists it as void (§3.4).

### 4.4 Manipulation and data-quality checks (seed 500048, in this order)

| Id | Rule | If it fails |
|---|---|---|
| MC_Concurrent | ρ_pw(P_new, L at B) ≥ 0.30, one-sided p < 0.05 | every verdict carries the flag "criterion doubtful" |
| MC_PullReliability | the mean, over the pairs of primary pulls, of the pooled within-substrate Spearman correlation of per-pull Y12 ≥ 0.70 | flag "outcome unreliable"; a value that can't be computed counts as failed (C6) |
| MC_Weekly | every response covers its declared range in Sunday-start weeks, with no partial point and no missing week inside any of the ten windows the scorer reads: B, E1, E2, E3, PRIOR, W(2026-10-10), and B, E1, E2 and E3 one year earlier (v0.43's `mc_weekly`, run by the acquisition script, which re-sends, and again by the scorer) | re-send (§3.2); then the request is missing |
| MC_Terms | share of units searched by topic, reported (v0.43's terms: 62 of 112 by topic, DEVIATIONS Entry 1) | below 0.50: flag "mostly plain search terms" |
| MC_Chain | links held per pull and substrate, reported | none |
| MC_Spacing | the primary pulls are at least 24 hours apart (last request, make-ups included, to first request) | the pull that breaks it leaves the primary set; §6.4 applies |
| MC_Firewall | (a) every folder opened is on §3.1 item 3's list; (b) no week after 2027-01-30 survives parsing, and the scorer records the last week kept for every file; (c) nothing under `data/trends_raw/stage2_*`, no `snapshot_2026-12-01`, no Stage 1 pull and no snapshot outside §3.1 item 3 is opened | **VOID-b** (§4.6) |
| MC_Parity | the gates of §8 | scoring stops; the fix is logged in DEVIATIONS first |

When only two primary pulls remain (Design A, or §6.4), every verdict carries the flag "two pulls".

### 4.5 Joint reading with v0.43 Stage 2 (written now) and the counting rule

**Pairs read together.** Current panel: v0.50's primary pair (12 weeks, ends Jan 30) with Stage 2's `H_Pred_Presence_NewPanel` (17 weeks, end window Feb 7 to Mar 6). Legacy panel: v0.50's `H62_Legacy_Lead` and `H62_Legacy_Lag` with Stage 2's `H_Pred_Presence_Confirm`.

**Class of each horizon, from verdicts as issued.** LEAD: the lead test is CONFIRMED. LAG: the lead test carries the REVERSED label (ρ < 0 with two-sided p < 0.05), which v0.43 §1 and §2.1 define as "support for the lag account"; at 12 weeks v0.50's lag test must also be CONFIRMED. So both horizons reach LAG by v0.43's bar, and the 12-week horizon also needs the lag rule's 0.15 floor (R35, S1). NONE: anything else, including UNDETERMINED, VOID and a missing result. The three classes cover every outcome at each horizon, so the nine combinations below are complete. The first release, paper or page that carries both results prints one sentence per pair, chosen mechanically:

- **J1** (LEAD and LEAD). "[Current-panel / Legacy-panel] Presence went with later gains in US search interest at 12 weeks (v0.50) and at 17 weeks (v0.43 Stage 2), on separate outcome weeks of the same brands. The two tests share brands, predictor and base window, so this is one result at two horizons."
- **J2** (LEAD at one horizon, NONE at the other). "… went with later gains at [12 / 17] weeks; at [17 / 12] weeks the test gave [verdict and labels]."
- **J3** (LAG and LAG). "[…] Presence went with later losses in US search interest at 12 weeks (v0.50's lag test with the REVERSED label) and at 17 weeks (Stage 2's REVERSED label), the pattern the lag account predicts; one result at two horizons."
- **J4** (LAG at one horizon, NONE at the other). "… went with later losses at [12 / 17] weeks only; at [17 / 12] weeks the test gave [verdict and labels]."
- **J5** (NONE and NONE). "No predictive association in either direction was shown at 12 or at 17 weeks. At this size the tests can't rule out associations of up to about 0.17 either way (the half-width of the 90% interval at about 105 brands, §5)."
- **J6** (LEAD at one horizon, LAG at the other). "The two horizons point in opposite directions; each test is reported with its own verdict and neither overrides the other."
- **Level-control clause.** J1 and J2 add "At [12 / 17 / both] weeks the association was not robust to the level control." for each LEAD horizon whose lead test meets §4.2's clause: at 12 weeks by v0.50's S-EarlyLevel, and at 17 weeks only if R10's Stage 2 amendment was made and its sensitivity meets the same rule. Without that amendment, a 17-week LEAD adds "The 17-week test has no level control from a separate window.", so that a lean both horizons share isn't printed as one result at two horizons without a warning.
- **Missing half.** If one study's result doesn't exist at a release's data lock, its horizon is NONE for the sentence and the text adds "the [17 / 12]-week test is registered ([v0.43 Stage 2 / v0.50]) and due [date]".
- **Late amendments.** A Stage 2 amendment deposited after v0.50's scoring run is exploratory in every joint sentence: the sentence gives Stage 2's verdicts without it, and names it as exploratory.

**Counting rule.** (a) As §3.1 item 5: never two independent tests. (b) The predictive-validity claim of a release follows v0.43 §2.4 ("Stage 1 is retrospective evidence; Stage 2 is the confirmatory test"), as the AIAS 5.0 r0 draft does (§8 and sentence W4 there: "v0.43 Stage 2's verdicts as issued"). v0.50's verdicts are printed beside Stage 2's with their own words; v0.50 never upgrades or downgrades a Stage 2 verdict, and Stage 2 never changes a v0.50 verdict. (c) The study-list row #62 reads "v0.43 Stage 2 (17 weeks) and v0.50 (monthly snapshots, 4 to 12 weeks)".

### 4.6 Every outcome, including void

| Status | When | What is printed |
|---|---|---|
| CONFIRMED, MARGINAL, FALSIFIED, UNDETERMINED | by the rules of §2 and §4.1 to §4.3 | the word, labels, ρ, 90% and 95% intervals, one- and two-sided p, n per substrate, flags; for Presence tests also ρ under S-EarlyLevel |
| UNDETERMINED (n) | fewer than 60 units (Presence tests) or 30 (parts) with a defined outcome | "UNDETERMINED: n = …" |
| UNDETERMINED (pulls) | after §6.4, fewer than two primary pulls hold the windows for enough units to reach the minimum n | "UNDETERMINED: pulls missing", with the bundles affected |
| NOT IN FORCE | `H62_Grounding` (GB = MARGINAL, §4.3) | its statistic as descriptive D8 |
| NOT COMPUTED | an input of a descriptive doesn't exist at the run (TONE_t4, P_new at t₅, the G\* crosswalk) | the reason |
| PARTLY SEEN | grade (b) below, and Pablo chose a run | every verdict, with no CONFIRMED word (§4.2) |
| **VOID** | **VOID-a** anything of grade (b) happened after the lock and before the scoring run, as recorded in DEVIATIONS; **VOID-b** MC_Firewall fails; **VOID-c** a parity gate fails and no DEVIATIONS entry made before any v0.50 statistic resolves it; **VOID-d** a second scoring run on real data without a DEVIATIONS entry | "VOID: [VOID-a to VOID-d and what happened]" for every test; no verdict word; the outputs and the record are still deposited |

**Prior looks: the graded rule (fixed now, before the record is complete; it replaces r0's V1).** DEVIATIONS Entry 0 (§13) gives one grade on a line `PRIOR_LOOK_GRADE: a` or `b`, which the scorer reads; without it the scorer refuses.

- **(a) Names or dates only.** Someone saw file names, file counts, request counts, dates or commit titles of the December snapshot, or of any file holding a week after 2026-11-07, and no value. Recorded; no effect.
- **(b) A value or a statistic, before the lock.** Someone saw a value of the December snapshot, or any search-interest value of a week after 2026-11-07 for these units, or computed any statistic on such a week. The lock stops, and Pablo decides between "not run" and a run labelled "partly seen (3 of 12 outcome weeks)". His choice is written into Entry 0; a run needs the line `PARTLY_SEEN_RUN: approved by Pablo`, and in it no CONFIRMED word is available (§4.2).
- **(c) After the lock.** Anything of grade (b) that happens after the lock and before the scoring run is VOID-a.
- **Previews from archived data are outside the rule.** A statistic that uses only weeks up to 2026-11-07, such as P_new against last winter's change Y12′ (B′ to E3′), against L(B) or M, or MC_Concurrent itself, touches no v0.50 outcome week, and nothing forbids it (R35, B2). It does shape expectations, so any such preview computed before the lock is listed in Entry 0 with its value. After the lock it adds nothing the scorer won't compute.

Flags (MC_Concurrent, MC_PullReliability, MC_Terms, two pulls) are printed with every verdict they apply to and change no verdict word, as in v0.43 §2.7.

## 5. Power and precision: a dry run on synthetic worlds

r0's table was a normal approximation (`power_v0_50.py`, kept for lineage). r1 replaces it with a dry run of the scorer's own code on synthetic worlds: `prereg/dryrun_v0_50.py`, output `prereg/dryrun_v0_50.json` (SHA-256 `433983dd…5ff603a`). Each world is drawn 300 times (seed 500091, synthetic worlds only), and each draw is scored with `run_pair` and `reading()` of `score_v0_50.py`, that is v0.43's `run_stat` and `verdict` on X and on −X with one generator, at 400 permutations and 400 resamples (R10's setting; the real run uses 10,000).

**Worlds.** Review R10's shared-window model (R10 §7.2): its stratum sizes 12, 22, 23, 24 and 24 (n = 105, Stage 1's count), its k and q grid and its tuned lam, so that ρ(P, L) is about 0.416, Stage 1's MC_Concurrent. k is the spread of the change relative to the spread of lasting levels within a category, and q is the share of the change's variance that is passing movement in the two windows. r1 adds three things: a planted effect on the lasting change, set on the Pearson scale so that a perfect level control would see it; ties in P (P rounded to steps of 0.25, so that about 7% of within-stratum pairs are tied; P_new has 68 of 1,224, 5.6%); and the early window of S-EarlyLevel, whose passing movement is unrelated to the base window's (ar = 0) or correlates with it at 0.3. "Lean" below is the mean of ρ62 minus its mean with a perfect level control. Rates are percentages of 300 studies; one standard error is about 1.7 points at 10% and 2.9 at 50%.

**Clean base window (k = 0.35, q = 0: no lean).**

| Planted (statistic's own mean) | `H62_Lead` C / M / F / U | `H62_Lag` C / M / F / U | Readings |
|---|---|---|---|
| 0 (−0.004) | 5.3 / 5.0 / 24.3 / 65.3 | 6.3 / 5.3 / 22.0 / 66.3 | R8 53.7, R6 12.7, R7 11.7, R3 6.3, R1 5.3, R4 5.3, R2 5.0 |
| −0.186 (−0.170) | 0 / 0 / 80.7 / 19.3 | 49.0 / 15.7 / 0.7 / 34.7 | R3 49.0, R8 18.7, R6 16.0, R4 15.7, R7 0.7 |
| +0.25 (+0.232) | 71.7 / 13.7 / 0.7 / 14.0 | 0 / 0 / 91.7 / 8.3 | R1 71.7, R2 13.7, R8 7.7, R7 6.3, R6 0.7 |

**R10's worlds (lean from the shared base window).**

| k | q | Lean | No effect: lead CONFIRMED / MARGINAL | …of those, "not robust" | −0.186: lag CONFIRMED | +0.25: lead CONFIRMED | …of lead C or M, "not robust" |
|---|---|---|---|---|---|---|---|
| 0.35 | 0 | 0.000 | 5.3 / 5.0 | 0 of 31 | 49.0 | 71.7 | 0 of 256 |
| 0.35 | 0.5 | 0.037 | 14.7 / 5.0 | 7 of 59 | 34.0 | 80.3 | 7 of 261 |
| 0.35 | 0.8 | 0.058 | 9.7 / 12.0 | 28 of 65 | 28.7 | 86.3 | 18 of 283 |
| 0.5 | 0.8 | 0.080 | 18.3 / 11.0 | 40 of 88 | 21.0 | 92.3 | 27 of 288 |
| 0.8 | 0.5 | 0.080 | 15.3 / 13.3 | 44 of 86 | 20.7 | 93.0 | 24 of 291 |
| 0.8 | 0.8 | 0.127 | 33.7 / 17.3 | 102 of 153 | 9.3 | 96.7 | 33 of 297 |

(C = CONFIRMED, M = MARGINAL, F = FALSIFIED, U = UNDETERMINED. The lean is the no-effect world's; it's within 0.004 of that in the other two worlds of the same row.)

What the dry run says:

- **The pair as a test.** With no true association and a clean base window, a CONFIRMED in one direction or the other comes out in 11.7% of studies (the two-sided 10% of §4.1), and a directional sentence (R1 to R4) in 22.0%. R8 is the likeliest reading (53.7%). R5 didn't occur in any of the 5,400 studies, so at this size it's not expected.
- **Power.** At a planted +0.25 (+0.23 on the statistic's own scale) the lead test is CONFIRMED in 71.7% of clean studies. At Stage 1's value planted on the Pearson scale (−0.17 on the statistic's own scale) the lag test is CONFIRMED in 49.0%. Read at the statistic's own values, both lie inside r0's approximation (lead: 42% at 0.15 and 78% at 0.25; lag: 42% at −0.15 and 56% at −0.186). The rank statistic reads a planted Pearson value about 0.015 lower; lag power at a value of −0.186 on the statistic's own scale wasn't simulated.
- **The lean (R35, B1).** Passing movement in the base window lifts ρ62 by 0.037 to 0.127 in R10's six worlds; over the whole grid (1,000 studies a cell) the no-effect lean runs from 0.000 to 0.127, as in R10's own grid. A false lead CONFIRMED then rises from 5.3% to between 9.7% and 33.7%, and lag power at Stage 1's value falls from 49.0% to between 34.0% and 9.3%. The lean makes a lead result easier and a lag result harder, so the two "mirror" tests aren't mirrors once it's there.
- **The guard.** The early-window level removes the lean when the passing movements of the two windows are unrelated: its mean is within 0.008 of the perfect-control mean in all 40 cells of the grid. When they correlate at 0.3 it leaves 28% to 31% of the lean in the nine cells where the lean is above 0.03 (R10: "about a quarter to a third"). Under Stage 1's value it brings ρ back near the planted value (for example −0.156 against −0.164 at k = 0.8, q = 0.8).
- **What the clause catches.** In the worlds with a lean and no true effect, the clause of §4.2 marks 12% to 67% of the false lead CONFIRMED or MARGINAL results as "not robust to the level control" (7 of 59 to 102 of 153). It can't catch a chance result, which survives any level control. Under a true lead of +0.25 it marks 0% to 11% of true lead results (0 of 256 to 33 of 297).
- **If Stage 1's value held at 12 weeks.** `H62_Lead` is FALSIFIED in 80.7% of clean studies (38.0% to 66.7% with a lean) and `H62_Lag` CONFIRMED in 49.0% (9.3% to 34.0% with a lean). Stage 1's values come from another horizon (22 weeks), another panel (legacy) and other weeks; they're scenarios for planning, and they predict nothing about this study's numbers.
- **Parts (k = 2).** Not re-simulated. r0's approximation stays as a rough guide: 80% power for CONFIRMED at a true ρ of about 0.32 for C\* (70 rated) and 0.38 for Cov\* (51), a little higher with Stage 1's loss rate. Unless an association is large, these tests will most likely be UNDETERMINED. G\* has no test (§4.3).
- **Not modelled here.** Chain failures, missing pulls, the momentum, seasonal and legacy pairs, and sampling noise between pulls (R10: a lean "below 0.005 in every setting tried"; Stage 1's three pulls agreed at 0.949). The whole pipeline, from mock pulls through parsing, chaining and scoring, is exercised by the kit's tests (§15); this table leaves it out.

## 6. Collection, cost and missing data

### 6.1 Already scheduled under v0.43 (not this study's collection)

- **Monthly snapshots**, one pull of the 28 bundles on the first day of each month from 2026-12-01 to 2027-05-01, range 2025-05-04 to the last Saturday before the pull, "stored, and not analysed for Stage 2" (v0.43 §4.5); 28 requests each (§4.7). Range ends: Sat 2026-11-28 (Dec 1), 2026-12-26 (Jan 1), 2027-01-30 (Feb 1), 2027-02-27 (Mar 1), 2027-03-27 (Apr 1), 2027-04-24 (May 1) (`windows_v0_50.json`). The Dec 1 snapshot was taken: the v0.43 branch's commit `dd78374` is titled "v0.43 snapshot_2026-12-01 run-time records (exit 0)", and commit `64bd267` "RB-02: deposit log, December snapshot on ec6wh (2026-12-01)". Lane C5 read those two commit titles only; §9.1 gives the record of the snapshot.
- **Stage 2 outcome pulls**, three pulls of 28 at least 24 hours apart, the first no earlier than Wed 2027-03-10, range 2025-05-04 to 2027-03-06 (v0.43 §4.5). v0.50 never reads them.

### 6.2 New in this study (Design B only)

- V1, V2 and V3: 3 × 28 = 84 SerpAPI Google Trends requests on Wed 2027-02-03, Thu 2027-02-04 and Fri 2027-02-05 (§3.2); at most 28 make-up requests (one per missing bundle, the next UTC day, §6.4). No term look-up (v0.43's terms are fixed) and no sizing pull (v0.43's bundles are fixed, "The same bundles serve every later pull of this study", §4.3).
- Script: `osf/v50/scripts/acquire_trends_v0_50.py`, written in r1. It imports v0.43's request, mock and parsing code from `acquire_trends_v0_43.py` and `trends_common_v0_43.py` and changes none of it. Guards, each tested in mock mode (§15): the tag on origin and the OSF anchor present; not before 2027-02-03 06:00 UTC; pull n−1 complete and its last request, make-ups included, at least 24 hours earlier; the range end fixed at 2027-01-30; a stored response is never requested again; the account's searches left read before each pull, with a refusal below 84; no more than 45 sends in any 60 minutes; a refusal while another `acquire_*` script runs; make-ups only on the next UTC day and only for missing bundles. It has never run outside mock mode.

### 6.3 Cost

- **Model calls: none. $0.**
- **SerpAPI.** $0 on SerpAPI's free plan: 250 searches a month and 50 an hour, as R35 read the pricing page on Thu 2026-12-03; the page says cached, errored and failed searches aren't counted. February 2027 under Design B: 28 (S_Feb, v0.43's) + 84 (V1 to V3) + at most 28 make-ups = at most 140 requests from v0.43 and v0.50 together, before re-sends. A response that arrives and fails MC_Weekly is a counted search, and each request may be sent three times, so the worst case is 3 × 140 = 420, above 250. So the acquisition script reads the account's searches left before each pull and refuses below 84 (the most one pull can use), and paces its sends at 45 an hour. March 2027 is unchanged by v0.50 (S_Mar 28 plus Stage 2's 84 = 112, all v0.43's). SerpAPI's terms page, and whether the account read is billed, are read at the lock (§14 item 7).
- **Cap.** $0. A paid request needs Pablo's go first; without it v0.50 falls back to Design A, which sends no request.

### 6.4 If a snapshot is missing or a pull fails

1. **Re-sends.** Every v0.50 request follows v0.43 §4.4: up to two re-sends the same day, then recorded as missing for that pull. No stored response is ever requested again.
2. **Missing bundles in V1, V2 or V3.** One make-up request per missing bundle on the next UTC day, same parameters and range end, stored in `v50_pull_<n>_makeup/` and counted as part of that pull; the next pull's spacing runs from the make-up's last request.
3. **A pull that can't be completed by Sun 2027-02-07** (outage, quota): scoring runs on the two primary pulls that are, flagged "two pulls".
4. **Units without two pulls.** A unit's Y12 is undefined if fewer than two primary pulls give it a defined value (v0.43's two-pull rule). If that leaves fewer than 60 units, the Presence tests are UNDETERMINED (pulls missing); if fewer than 30 rated units for a part, that test is.
5. **Design B can't run** (no key, quota reached, SerpAPI unavailable so that fewer than two of V1 to V3 complete by Sun 2027-02-07, a paid request needed, or Pablo chose A): Design A. Its primary pulls are v0.43's February and March snapshots, each cut at 2027-01-30, when they exist and are complete, plus any of V1 to V3 that did complete. A missing or incomplete snapshot is replaced by the 2027-04-01 snapshot, cut at 2027-01-30, and the result then comes after AIAS 5.0's planned data lock (about Sat 2027-03-13, STILL_NEEDS row 24) and enters by that release's addendum rule or AIAS 6.0. By Apr 1 Stage 2's pulls are done, so this crosses no week Stage 2 still needs.
6. **S_Jan or S_Feb missing:** only the as-of readings (D3) lose a pull; no verdict changes.
7. **A response that fails MC_Weekly** after its re-sends counts as missing.
8. **Record.** Each of these is written into `osf/v50/anchor/DEVIATIONS.md` before the scoring run, with the bundles and units affected, under a line `PULLS_RECORDED:`. The scorer refuses a primary pull with fewer than 28 records unless that line exists, and prints the record.

## 7. Analysis plan

The scorer is `osf/v50/scripts/score_v0_50.py` (r1). It imports v0.43's `trends_common_v0_43.py` and `score_v0_43.py` unchanged and adds only v0.50's windows, the firewall, the pairs, the readings, the guards and the outputs. In order:

1. **Parity gates** (§8). A failed gate stops the run.
2. **Parse** the primary pulls with v0.43's `parse_timeseries`, then drop every week after 2027-01-30 (a no-op under Design B) before anything else; run MC_Weekly on the ten windows of §4.4; record the last week kept for every file (MC_Firewall).
3. **Per pull and substrate**, `pull_stats(bundles, series, {"prior": 2026-08-15, "base": 2026-11-07, "end": E_h})` for h = 1, 2, 3, and `pull_stats` with base W(2026-10-10) and with each echo window, for their level ranks only; MC_Spacing decides which pulls stay primary; combine over them with `combine_pulls(min_pulls=2)`.
4. **Join** the predictors of §3.3 by (substrate, unit) from the frozen copies, each checked by SHA-256 first (V-P3).
5. **Tests** of §4.1 and §4.3 with v0.43's `run_stat` and `verdict` (lag tests on −X with the same generator); manipulation checks (§4.4); the readings R with the level-control clause (§4.2). J is filled later by whichever release carries both studies (§4.5).
6. **Write** `osf/v50/v50_verdicts.json` (every verdict, statistic, n per substrate, flag, check, sensitivity and descriptive, the firewall record and the §6.4 record) and `osf/v50/v50_unit_table.csv` (per unit: Y_1, Y_2, Y_3, the seasonal forms, Y12′, L, L_early, M, the predictors).

**Generators.** A main test uses its own seed as v0.43 does (`default_rng(seed)`, permutations first, then the bootstrap), and its lag twin uses the same seed. MC_Concurrent uses `default_rng(500048)`. Where one seed serves a list (descriptives 500049, sensitivities 500050), the i-th computation in the listed order uses `default_rng([seed, i])`, a lag twin shares its lead test's i, and a descriptive that is NOT COMPUTED takes no i. This makes r0's "in §7's order" exact; no seed changes.

**Exactly once.** `score_v0_50.py run` refuses unless: tag `v0.50-prereg-r1` is on origin; the OSF anchor file exists; the closure record exists or the coordinator's record that Stage 2's first outcome pull is on record (`anchor/stage2_first_pull_on_record_v0_50.json`) does; DEVIATIONS Entry 0 carries `PRIOR_LOOK_GRADE: a` or `b`, and with `b` also `PARTLY_SEEN_RUN: approved by Pablo` (§4.6); each primary pull holds 28 records or DEVIATIONS carries `PULLS_RECORDED:` (§6.4 item 8). It refuses if `osf/v50/outputs/SCORED_ONCE_v0_50.json` or the verdict file exists. It writes SCORED_ONCE (commit, the v0.43 commit the snapshots are read from, start time, the SHA-256 of every input file) before any statistic, in a mode that fails if the file already exists. A crash after that is recorded as a DEVIATIONS entry, and the run is never silently repeated. Snapshots are read from branch `v0.43` at the commit given to `--v43-commit` and recorded in SCORED_ONCE.

**Sensitivities** (seed 500050, in this order; reported beside each verdict; they never change one; a verdict that would change is marked `changes_verdict`):

- **S-COI.** Without Denon and the five agency-tie brands of §10 (Chevrolet, BMW, Bentley, Jack Daniel's, Eucerin).
- **S-Q.** P_new, C\*_t4 and Cov\*_t4 from the straight-quote reading (AIAS 3.0 §10.2's inputs, the frozen copy of `osf/methodology/v1_12/sensitivity/v112_unit_table_SQ.csv` at `779da4c`, as AIAS 4.0 §10.2 cites them).
- **S-Defunct.** Without the five defunct automotive brands (registry cell D: Mercury, Oldsmobile, Plymouth, Pontiac, Saturn), as v0.43 §2.8 item 2.
- **S-Topic.** Units searched by topic only (62 of 112); shown without a verdict if below the minimum n.
- **S-EarlyLevel.** Every Presence test with L taken from W(2026-10-10), Sun 2026-09-13 to Sat 2026-10-10: inside every pull's range, just before B, and sharing no week with Y12. It's the control R10 proposed for Stage 2 (R10 §7.3). It removes the lean of the shared base window when the passing movements of the two windows are unrelated, and leaves part of it when they correlate (R10: "about a quarter to a third of it when they correlate 0.3"; §5's dry run: 28% to 31%). Its ρ for the primary pair drives the clause of §4.2 and §4.5.
- **S-Weighted.** The pooled residual correlation weighted by each unit's level rank over B, normalised within substrate to sum to the substrate's unit count (design rule 4), as a point estimate. r0 weighted by the chained level, which spans orders of magnitude, so one or two brands per category would have carried the figure (R35, S12); the rank keeps the order of size without that. The equal-weighted figure decides the verdict.
- **Dropped in r1: S-IndepLevel.** It took L from S_Dec and S_Jan, which read the same four weeks B and so carry the same passing movement; it removed only the error between requests, which R10 bounds "below 0.005 in every setting tried". Dropping it also means v0.50 never opens the December snapshot.

**Descriptives** (seed 500049, in this order; no verdicts):

- **D1 Horizon profile.** ρ_pw(P_new, Y_h | L) for h = 1, 2, 3 (4, 8 and 12 weeks), with intervals; the same for the momentum and seasonal forms. D1 at h = 3 must equal the primary ρ62 and n exactly (a parity line; its generator differs, so its p and intervals differ). The 4-week terms carry the label "predictor measured inside the outcome period": t₄'s calls began on 2026-11-11, inside E1.
- **D2 Per substrate.** Every test as single-stratum ρ with a permutation p and no bootstrap (v0.43 C8).
- **D3 As-of readings.** S_Jan alone for E1, and S_Feb alone for E1 to E3 (one pull each, `min_pulls=1`): what a monthly tracker would have shown on each date.
- **D4 Echo profile.** ρ_pw(P_new, level at W(e)) with no control, for e = 2025-11-08, 2026-08-15, 2026-11-07, 2026-12-05, 2027-01-02 and 2027-01-30, each also as a difference from the B term with a paired bootstrap interval. The terms with e on or before 2026-11-07 could be computed from v0.43's archived Stage 1 pulls (§4.6, previews). Read with the N3 models' training cut-off dates (§14 item 6). No verdict, as R17 advised for v1.27 (its B2).
- **D5 Recall alone.** X = π̂ (N3, S0) at t₄ in place of P_new.
- **D6 P_new at t₅** in place of t₄, if v0.45 is scored by the run. Measured Dec 3 to 6, inside E1, so it's labelled "predictor measured inside the outcome period".
- **D7 Sentiment.** TONE_t4 | L, P_new, if v1.21's outputs exist; labelled "not verdict-bearing: Sentiment's Paper A separability leg failed (v1.20)".
- **D8 Grounding (GB = MARGINAL).** G\*_t4 | L, P_new on the rated units, joined through the crosswalk of §14 item 9; without the crosswalk, NOT COMPUTED.
- **D9 Legacy Consistency.** C\* at t₃ | L, P_t3: Stage 2's Consistency predictor on v0.50's weeks.
- **D10 Outcome by band and the reversion baseline** (design rules 1 and 7). Mean Y12 by within-substrate tercile of P_new (average ranks, so tied units share a tercile), pooled and per substrate; and ρ_pw(L, Y12), how far brands with a high November level fall back.

## 8. Parity gates (before any v0.50 statistic)

- **V-P0.** The imported `trends_common_v0_43.py` and `score_v0_43.py` have the SHA-256 listed in `osf/v43/prereg/LOCK_MANIFEST_v0_43.sha256`.
- **V-P1.** `units_v0_43.csv` has the lock manifest's SHA-256 (`89122a5a…`); `bundles_v0_43.json` and `terms_v0_43.json` have the run log's (`7d6b08ca…`, `2e83420f…`).
- **V-P2.** (a) The P_new file's text equals `P_comparator`'s text in the frozen v1.12 copy for all 112 units, character for character, and its SHA-256 is the one in `INPUTS_MANIFEST_v0_50.json` (`75a53322…e2459dc`). (b) P_new recomputed from v0.42's locked outputs by v0.43 §2.1 equals the stored value within 10⁻⁹ for all 112 units. (b) is a gate only: X stays the stored text (§3.3). Its source columns are pinned at the lock (§14 item 4). The same file is what Stage 2 receives through `--pnew`.
- **V-P3.** The frozen copies of the v1.12 table, the S-Q table and v1.13's verdicts have the SHA-256 in `INPUTS_MANIFEST_v0_50.json`, and every unit has a predictor row.
- **V-P4.** The code path, on archived data only: v0.43's functions called through v0.50's stage-dictionary path with Stage 1's own windows, on Stage 1's three main pulls (range end 2026-11-07), reproduce `v43_stage1_verdicts.json`'s `H_Pred_Presence` ρ (−0.1859935412130373) and n (105) within 10⁻⁹. These numbers are already public; the gate computes nothing new. It reads Stage 1's pulls, so it runs at the lock (`score_v0_50.py gates --include-vp4`, by the coordinator) and never in a drafting lane.
- **V-P5.** Firewall self-test on synthetic objects: a week after 2027-01-30 never survives parsing, and opening a `stage2_*` folder, the December snapshot, a Stage 1 pull or a snapshot outside §3.1 item 3 raises (`firewall_self_test()`).

A failed gate stops scoring; the fix is logged in DEVIATIONS first. On Sat 2026-12-05 `score_v0_50.py gates` printed GATES PASS: V-P0, V-P1, V-P2(a), V-P3 and V-P5 pass; V-P2(b) and V-P4 wait for the lock; the G\* crosswalk for D8 is open (§14 item 9).

## 9. What was known, what the drafting lanes opened, and predictions

### 9.1 Known before the lock, and the record of the December snapshot

- **Stage 1's verdicts and statistics** (§0), public on the website and OSF since Nov 15 under the pre-registrant's name (R17, citing R10).
- **The sign conflict inside v0.43.** The v0.43 paper reports a cross-lagged descriptive: "June Presence correlated with November search level at equal June level at ρ = 0.124 (AI → search)", beside the primary's −0.186 (quoted in R17's S2). So the programme already knows that the answer moves with the form of the outcome on Stage 1's weeks. That is one reason this study fixes its outcome, horizon and controls before its weeks are opened, and reads both directions.
- **MC_Concurrent on Stage 1** (legacy P at t₂ against the June level): 0.416, n 112.
- **Review R17** (Dec 3) of the v1.27 draft, and its advice that the lag question go to #62 "on data where it can be prospective".
- **Not known to lanes C5 and C9:** any statistic on a week after 2026-11-07; any statistic of P_new, C\*_t4, Cov\*_t4 or G\*_t4 against any search level of these units.
- **Previews from archived data.** No lane is known to have computed a statistic of a t₄ score against L(B), M, Y12′ or the concurrent level (R17 found no trace of "any all-weeks, horizon-by-horizon or 2025-level statistic", as r0 recorded). Such a preview isn't forbidden (§4.6); one computed before the lock goes into Entry 0 with its value.

**The record of the December snapshot** (R35, B2), as far as the repository, the runner's logs and the scratch folders show it. Lane C9 compiled it on Thu Dec 3 from names, logs and other lanes' reports; no snapshot value was read to do it.

| Who or what | When | What it touched | Grade (§4.6) |
|---|---|---|---|
| The runner's scheduled firing of Tue Dec 1. STATUS.md: "v0.43 December snapshot by the locked script (continuity runbook RB-02, dry run then go): 28 SerpAPI requests, 0 missing, osf/v43/data/trends_raw/snapshot_2026-12-01 (28 files), commit dd78374 pushed on v0.43; ec6wh deposit left to the control chat" | Tue Dec 1, logs `v043_snapshot_dry_20261201T060655Z.log` and `v043_snapshot_go_20261201T060714Z.log`; commit `dd78374` at 00:12:01 CST | Took the snapshot with v0.43's locked script, which parses each response in memory for MC_Weekly and prints only request and missing counts (R35). Its console log (`_runner_tmp/dec01/v043_snapshot_go.log`, 26 lines, SHA-256 `812010a4…374ee13e`, read by C9 with every digit masked) holds the guard checks, the counts, the output folder, the push, and a deposit prompt that the runner didn't confirm | (a) |
| The control chat's OSF deposit | commit `64bd267`, Tue Dec 1 at 05:27:31 CST, "RB-02: deposit log, December snapshot on ec6wh (2026-12-01)" (title only) | Uploaded the 28 files to `ec6wh`, `v43/data/trends_raw/snapshot_2026-12-01`, public since then | (a) if the upload's output shows no value; Entry 0 confirms |
| The runner's discovery sweep, same firing (STATUS.md: "Discovery sweep, exploratory only: claude/discovery-sweep-2026-12.md, 7 items + brand-growth first looks 1a-1c on v0.40, t4/v0.42, v0.44") | Tue Dec 1, the firing ran 12:06 to about 1:25 am CT | It read t₄ scores and answers (`t4_raw.jsonl`, the coded phase B files, `v42_brand_table.csv`, `v42_verdicts.json`) and v0.40 and v0.44 files. Its "Data read" list names no v0.43 file, no snapshot and no Google Trends series, and a word count over its report finds no "Trends", "snapshot", "v43", "v0.43", "Google", "SerpAPI" or "search interest"; its "search" is the models' web-search condition (local copy `ThirdSystem_private/continuity_exports/2026-12-01/project/claude/discovery-sweep-2026-12.md`, SHA-256 `e6a9ddb6…39565572`) | none: no search-interest data; listed because it worked with t₄ scores that night |
| Lane G1 (site-numbers audit), scratch `r1203_ctl_G1/` | Thu Dec 3, 3:11 to 3:16 pm CST (file times) | `alltree.txt` and `trees/v0.43.txt` each list the 28 file paths of the snapshot folder (paths only: no size, hash or value). No snapshot file or `trends_raw` path is in the scratch folder, and none of G1's scripts mentions "trends" or "snapshot" | (a) |
| Lanes A18, R10, R17, C5, R35 and C9 | Dec 1 to Dec 5 | Each states in writing that it didn't open the snapshot. R35 counted the lines naming the folder in G1's two files without printing them; C9 printed those 28 paths | (a) |
| Copies on this Mac | Thu Dec 3 | A `find` for folders named `snapshot_2026-12-01` under `/Users/pablou/aias` (lane C9, names only) finds one: `_worktrees/v0.43/osf/v43/data/trends_raw/snapshot_2026-12-01` | n/a |
| Outside the drafting lanes' reach | | The chats and cloud sessions from Dec 1 to the lock, the OSF upload's own output, and OSF's download counts | for Entry 0 |

So far the record supports grade (a). Entry 0 (§13) closes it with what the drafting lanes can't see.

### 9.2 What the drafting lanes opened and didn't open

**Lane C5 (r0; Thu 2026-12-03, from 15:40 CST until r0's commit).** **Opened (read):** `Try system book/CLAUDE.md`; lane C4's copy of STILL_NEEDS (SHA-256 `7cc4efb7…`, equal to `git show aias-5.0-draft:papers/aias_5_0/STILL_NEEDS_aias_5_0.md`); lane C4's text copy of the Full study list (`fsl_nov30.txt`; rows #13, #14, #37 to #43, #52 to #68); R17's review; the C4 and C6 `PICK.txt` files; v0.43's pre-registration at tag `v0.43-prereg-r1` (C4's copy, SHA-256 `436c86a1…`, equal to `git show`); `osf/v43/anchor/DEVIATIONS.md` at the v0.43 tip `dd78374`, by `git show` of that one path (SHA-256 `a90a9569…`; Entry 1 only); at `3ed9e1d`, v0.43's code (`score_v0_43.py`, `acquire_trends_v0_43.py`, `trends_common_v0_43.py`), `v43_stage1_run_log.md`, `LOCK_MANIFEST_v0_43.sha256` and `units_v0_43.csv` (header and counts of defined cells); the Coverage amendment at `aias-3-0-prereg-r1`; the Grounding amendment and parts of the AIAS 4.0 pre-registration at `aias-4-0-prereg-r1`; parts of the AIAS 5.0 r0 draft (`aias-5.0-prereg-r0`: predictive validity, seeds, Appendix A); the header, §1 and §2 of the t₆ draft r1 (`5816333`); the v1.26 pre-registration at tag `v1.26-prereg-r1` (whole); the header and seed lines of the v0.49 draft r0; the v0.42 erratum of Nov 25 (first 30 lines) and the header and first two rows of `v42_brand_table_corrected_2026-11-25.csv`; `v112_unit_table.csv` at `949be61` (header, first row, counts of defined cells); the roadmap; lines of `STATUS.md` matching "arm a" with bank or COI.

**Listed (names only):** tags, branches and worktrees; the top-level folder names of `osf/` and `osf/methodology/` on every ref; the file list of `osf/v43` at `3ed9e1d` with every `trends_raw` line removed before printing; the file list of `osf/v42` at `v0.42` with raw and answer files removed; commit titles of the v0.43 branch from `8c96d9c` to `dd78374` (no file lists) and of commits found by `git log --all --grep` for "amendment", "snapshot" and "#62"; the file lists of the two lock commits `2545427` (AIAS 3.0) and `fffb9f8` (AIAS 4.0); `git diff --stat 3ed9e1d dd78374` limited to `osf/v43/scripts`, `prereg`, `anchor` and `registries` (empty: no change there); the files under `osf/t6_draft` at `5816333` and `osf/v49` on `mapa-discriminant-prereg`; existence of `osf/v48`, `osf/v49`, `osf/methodology/v1_27`, `v1_28` and `osf/t6` on each ref, with each ref's last commit title for that path; the file names in the runner's scratch folders `r1203_ctl_C4` and `r1203_ctl_R17`; a `git grep` of every local branch for 5000NN seeds (only v1.22's text matched); a content search for the string "v0.50" over the runner's `r1203_*` scratch folders (`.md`, `.txt`, `.json`), which printed only the names of roadmap copies, after which a `find` for folders named `snapshot_*` under those scratch folders returned none, so that search scanned no snapshot; a Spotlight query (`mdfind`) for the phrase "Full study list" over `~/aias`, which returns names from the system's index (no snapshot file among the names printed). One existence test by exit status only: `git cat-file -e 3ed9e1d:osf/v43/data/trends_raw/snapshot_2026-12-01` (absent).

**Not opened, listed, hashed or computed from:** any monthly snapshot (the `snapshot_2026-12-01` folder on the v0.43 branch at `dd78374`, its OSF copy, and the files of commits `dd78374` and `64bd267`); any Stage 2 file (none exists); any Google Trends series of any date. Checking out `3ed9e1d` put v0.43's Stage 1 pulls (range end 2026-11-07) on disk in this worktree; none was opened. No network call: OSF, SerpAPI and vendor pages were not read.

**Lane C9 (r1; Thu 2026-12-03, 16:35 to 17:01 CST, when the control chat paused it, and Sat 2026-12-05 from 08:37 CST).**

**Opened (read):** reviews R35 and R10 (whole); r0 and its scripts' committed outputs; v0.43's three scripts at `3ed9e1d` (whole) and the line of `v43_stage1_run_log.md` that gives the bundles' and terms' SHA-256; R10's synthetic simulation script and its two output files; the lines of `STATUS.md` matching "Discovery sweep"; the "Failures and nulls" and "Data read" sections of the discovery-sweep report (local copy), after a word count showed no search-interest term in it; the runner's snapshot console log with every digit masked; in G1's scratch folder, the 28 lines of `alltree.txt` that name the snapshot folder, the folder's file names and a search of its scripts for "trends" and "snapshot" (no hit); at `c0b92d2`, `verdicts.GB` and the GB word of each sensitivity in `v122_stage1.json`; the header lines of `units_v0_43.csv` and `v112_unit_table.csv`; `search_name` and `cell` of 13 units (the S-COI, S-Defunct and apostrophe units) and the set of cell codes; the key format of `v1_13_verdicts.json`'s `units` (v0.20 to v0.22 keyed by cell code).

**Counted, without printing a value:** exact and near ties of `P_comparator` within substrates (68 and 0) and the key match between the v1.12 table and the units file (112 of 112).

**Copied without displaying:** `v112_unit_table.csv` at `949be61`, `v112_unit_table_SQ.csv` at `779da4c` and `v1_13_verdicts.json` at `07d0e6c`, into `osf/v50/registries/inputs/`; `P_comparator`'s text into `registries/pnew_v0_50.csv` (`score_v0_50.py build-pnew`).

**Listed (names only):** the scratch folders `r1203_ctl_R10`, `r1203_ctl_R35`, `r1203_ctl_G1` and `dec01`; entries of `_worktrees/_runner_tmp` dated Dec 1, 00:00 to 03:00; names in `logs/continuity` containing "snapshot"; the `find` above; commit titles of `dd78374`, `64bd267`, `949be61`, `779da4c`, `07d0e6c` and `c0b92d2`, and the file list of `c0b92d2`; tags `v1.21*` and `v1.22*`.

**Not opened, listed by content, hashed or computed from:** any monthly snapshot file, any Stage 2 file, and any Google Trends series of any date, v0.43's Stage 1 pulls in this worktree included (gate V-P4, which reads them, wasn't run). Every search-interest value the kit's tests and the dry run touched was generated. No network call, no paid call, and no OSF, SSRN or SerpAPI page.

### 9.3 Predictions (before any v0.50 data are opened)

- **`H62_Lead`:** FALSIFIED more likely than CONFIRMED, given Stage 1 (§5: FALSIFIED in 80.7% of clean dry-run studies if Stage 1's value held, 38.0% to 66.7% with a lean).
- **`H62_Lag`:** open. CONFIRMED in about half of clean studies if Stage 1's value held, less with a lean (9.3% to 34.0%); R8 most likely if the true association is near zero.
- **S-EarlyLevel:** if the shared base window carries a lean, ρ under the early level is below ρ62 (§5).
- **Momentum pair:** like the primary, a little further in the lag direction (Stage 1's pattern).
- **Parts:** UNDETERMINED or MARGINAL most likely (§5).
- **MC_Concurrent:** passes (Stage 1's legacy value 0.416; the current panel's concurrent link with search isn't known to the drafting lanes).
- **MC_PullReliability:** passes (Stage 1: 0.949 over three pulls).

## 10. Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study analyses US search-interest data for the brands of registries fixed in earlier phases (v0.19–v0.23); it performs no new brand selection, and each registry carries its source-phase conflict-of-interest handling forward unchanged. Three items of record apply. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands: Harman International (audio systems), Samsung SDI (battery cells), and Samsung Display (infotainment). The source phase characterized them as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B). In the audiophile-headphones registry, AKG was substituted with Denon before the v0.19 pre-registration lock because AKG's parent, Harman International, is a Samsung subsidiary. Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. A screen of the 112 registry units, recorded in v0.62 DEVIATIONS Entry 0, Part F (November 11, 2026), found agency work for five registry brands by Cheil Worldwide, a Samsung affiliate, or by Iris, the Cheil-owned agency: Chevrolet (Cheil Worldwide, a spot for GM Korea, 2017), BMW (Iris, consumer PR for BMW Group in the UK, 2018), Bentley (Iris, experiential agency of record for Bentley Motors in the Americas, 2021), Jack Daniel's (Iris, UK digital agency, 2022, later replaced) and Eucerin (Iris with Cheil Brazil, Cheil Chile and Cheil UAE, lead search partners for Beiersdorf's skincare brands in Latin America, Brazil and MENAT, 2024). These are agency relationships, not ownership. The same screen found two automotive supply relationships beyond the v0.22 record, handled like the v0.22 supply relationships (disclosed, non-competitive, no restriction on registry composition): Samsung Electronics' $16.5 billion contract to supply semiconductors to Tesla (2025 to 2033) and Samsung SDI's seven-year battery supply agreement with Hyundai Motor Co. (2023). Agency accounts change and are not fully public, so this screen is not exhaustive. Collection and scoring are fully automated against the locked registries; this pre-registration is locked and deposited before any v0.50 statistic is computed and before v0.50 opens any monthly snapshot or sends any request; the December 2026 snapshot, which holds three of the study's twelve outcome weeks, existed before the lock, and DEVIATIONS Entry 0 records who had access to it and what each did; and the author's affiliation played no role in registry construction, acquisition, scoring, or the resulting verdicts. Samsung Electronics had no role in the design, conduct, analysis, or reporting of this work.

(Text of v1.26 §10 as locked at `f0eff7d` (tag `v1.26-prereg-r1`), itself the v0.41 declaration sent to SSRN on Dec 3, word for word, with three study-specific changes. (1) "This study re-acquires measurements against brand registries fixed in earlier phases" reads "This study analyses US search-interest data for the brands of registries fixed in earlier phases". (2) "Acquisition, coding, and scoring are fully automated" reads "Collection and scoring are fully automated": search-interest values need no coding, and the collection is v0.43's snapshots plus, under Design B, this study's three pulls. (3) "this pre-registration is locked and deposited before any v1.26 call" reads "this pre-registration is locked and deposited before any v0.50 statistic is computed and before v0.50 opens any monthly snapshot or sends any request; the December 2026 snapshot, which holds three of the study's twelve outcome weeks, existed before the lock, and DEVIATIONS Entry 0 records who had access to it and what each did"; §9.1 gives the record as far as the drafting lanes could establish it, and Entry 0 closes it (R35, B2). Denon and the five agency-tie brands stay in every analysis, and every test is also reported without them (sensitivity S-COI, §7). The panel holds no bank, so the bank relationships screened on Nov 24 for the Arm A pre-registration (TD Bank flagged; Chase and Amex disclosed; commit `71e987d`, "bank COI web check in Entry 0 Part E"), which apply only where v0.40's banks are in a panel, don't enter this declaration. No brand outside the five registries is scored.)

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects.

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.

## 11. Design rules for outcome-study pre-registrations (checklist)

| Rule | Status | Where |
|---|---|---|
| 1. Outcome rates by band | Met as a descriptive: mean Y12 by within-category tercile of P_new, pooled and per category | D10 |
| 2. The shape, written in advance | Met: base window, three horizons, the 12-week lookback (PRIOR) and the year-earlier windows are fixed by date, and checked by script | §2, `windows_v0_50.json` |
| 3. Pooled and within category | Met: ρ_pw pools within-category ranks; every test also per category | §2, D2 |
| 4. Each brand once and weighted by size | Partly met: each unit enters each test once (Rare Beauty's two units as in v0.43); a size-weighted version (weights by level rank over B) is a sensitivity, and the equal-weighted figure decides | §7 S-Weighted |
| 5. Data as it stood | Met: snapshots as stored on their dates; this study's pulls stored raw; no stored response requested again; every score read from a frozen copy of its locked file by SHA-256, P_new by exact text | §3, §6.4, §8 |
| 6. Stability before fit | Met: every threshold is v0.43's, fixed before any of these weeks existed; agreement between pulls is checked (MC_PullReliability); nothing is tuned | §2, §4.4 |
| 7. A baseline for reversion | Met: the level control L (regression to the mean) in every test, the momentum control in the momentum pair, the reversion baseline ρ_pw(L, Y12) printed, and a level control from a separate window (S-EarlyLevel) beside every Presence test | §4, D10 |

## 12. Limitations

1. **Search measures interest; buying is a later step.** One search engine, one country (v0.43 §6, item 1).
2. **Google Trends values are sampled and rounded, and read through a third-party service** (SerpAPI, as the programme has done since v0.11). Three pulls (two under Design A) reduce the noise; they don't remove it.
3. **The term rule is mechanical:** 50 of 112 units are searched by plain term (v0.43 DEVIATIONS Entry 1), and a topic can be the wrong entity of the same name (v0.43 §6, item 3).
4. **Brand-level search mixes categories** for brands that sell in many (v0.43 §6, item 4).
5. **Correlational.** A common cause (a launch, advertising) could produce either sign.
6. **The holiday season.** The outcome weeks are the gift season for four of the five categories. The seasonal form corrects for a brand's own season only as far as last year's pattern repeats.
7. **Dependence on Stage 2.** Same brands, same base window and, for current-panel Presence, the same predictor (§3.1 item 4).
8. **Size.** About 105 brands in five categories: the study can't show the absence of an association (R5 didn't occur in any of the dry run's 5,400 studies, §5), and the parts tests are small.
9. **Predictors.** P_new is one wave on three models (N3). Under the locked coding two units carry a known error: Paula's Choice (one of 24 in skincare) and L'Oréal Paris (one of 24 in cosmetics), the two registry names with an apostrophe, which the locked coding under-counted. The v0.42 erratum of 2026-11-25 gives, for the three models with search off, "0.315" published and "0.759" corrected for Paula's Choice, and "0.093" and "0.204" for L'Oréal Paris (as quoted by R35, S10). S-Q shows every verdict under the corrected reading; the locked coding stays primary so that v0.50 and Stage 2 read one X (§3.3). The legacy pair uses a retired panel whose headphones waves carry a known artifact ("Sennheiser's Consistency 0.0 is an acquisition artifact (Gemini 2.5 Flash's headphones answers cut at the output limit before any brand)", `STATUS.md`, Nov 12, as quoted by R17's S5); STATUS.md's truncation audit lists "Rated brands touched: v0.19 all 8 every wave; v0.23 9/9/10" (as quoted by R10's S1). Which of those touch P_t3 and C\*_t3 at t₃ is counted at the lock (§14 item 8).
10. **Blindness rests on a record.** The December snapshot existed and was public on OSF before this lock (§9.1). That no one read its values rests on the programme's record (§9.1 and DEVIATIONS Entry 0) and, from the lock on, on the scorer, which never opens it.
11. **Horizons differ by design:** 12 weeks here, 17 in Stage 2, 22 in Stage 1 (window end to window end).
12. **The echo descriptive** depends on the N3 models' training cut-off dates, not checked in r0 or r1.
13. **The shared base window** (R10 §7.4, adapted). The level control and the outcome share the base window. Whatever is passing in the four weeks to 7 November 2026 (a short-lived rise or dip, sampling or rounding error) raises a brand's level rank and lowers its change at the same time. Because Presence follows a brand's lasting search level, an imperfect level control leaves a positive bias in ρ62. In the dry run on synthetic data with no true effect the bias is 0.037 to 0.127 in R10's six worlds (R10's own simulations: "0.01 to 0.05 under moderate assumptions" and "about 0.12" at most); its size in these data hasn't been estimated. Agreement between pulls rules out sampling error as a material source, and it can't rule out short-lived real movement or rounding. The bias favours the lead account and works against the lag account. S-EarlyLevel takes the level from four weeks that don't overlap the outcome, and a lead result that doesn't hold under it is printed as not robust (§4.2). Stage 2 shares the base window and the bias; it carries the same guard only if R10's amendment is made (§3.4, §4.5).
14. **Design A's scale.** Under Design A, Google scaled the stored values of S_Mar over a range that includes weeks after Jan 30, three of them in Stage 2's end window. The cut keeps those weeks out of every computation and can't undo their part in the scale and the rounding (§3.2).
15. **The dry run's calibration.** §5's worlds plant effects on the Pearson scale, which the rank statistic reads about 0.015 lower; its power figures belong to those planted values, at 400 permutations and resamples.

## 13. DEVIATIONS policy, change log and lock procedure

- **Before the lock.** Clarifications that change no hypothesis, threshold, window, rule, seed or file list are written in this section's change log; any other change restarts the 24 hours (v0.43 §8's rule).
- **`osf/v50/anchor/DEVIATIONS.md`, Entry 0** (ex ante, written by the coordinator before the lock): the conflict-of-interest handling carried forward as §10 states it (v0.22 tier-2/3 relationships with Harman International, Samsung SDI and Samsung Display; the v0.19 AKG to Denon substitution with the Nov 10 correction; the v0.62 Part F agency and supply ties; no bank in the panel); the record of the December snapshot, completing §9.1's table with what the drafting lanes can't see (the chats and cloud sessions from Dec 1 to the lock, the OSF upload's own output, OSF's download counts if the public API shows them) and any preview from archived data with its value (§4.6); the grade on a line of its own, `PRIOR_LOOK_GRADE: a` or `PRIOR_LOOK_GRADE: b`, and with b Pablo's choice (`PARTLY_SEEN_RUN: approved by Pablo`, or "not run"); the ID check; GB's status (MARGINAL at `c0b92d2`) and v1.21's at the lock. **Entry 1:** the lock.
- **After the lock.** Each entry is dated and recorded before the data it could affect, with its type (clarification or deviation), the locked text quoted, the handling and the effect on inference. A locked text never changes: an idea that comes after the data is an exploratory analysis, labelled so, or a follow-up study, and a surprise found after the fact is a lead until a pre-registered study confirms it (CLAUDE.md, Nov 11). No step of this study is a manual check by anyone; every check is automated (CLAUDE.md, Nov 21).
- **The closure record** (`osf/v50/anchor/stage2_amendments_closed_v0_50.json`, written by the coordinator by about Fri Jan 29): `written_utc`, `writer`, `amendments` (one entry per amendment of §3.4: `name`, `status` deposited, void or not made, `osf_path`, `sha256`, `date`, `note`), and `pnew_file_sha256`, which must equal the SHA-256 of `registries/pnew_v0_50.csv` (`75a53322…e2459dc`).
- **Lock procedure.** The draft goes to Pablo through the control chat. It locks on his ok, or 24 hours after it reaches him if he says nothing, whichever comes first (the rule v1.26 applied). Then: `prereg/LOCK_MANIFEST_v0_50.sha256` (this file; the windows, power, lag-check and dry-run scripts and outputs; `scripts/score_v0_50.py`, `scripts/acquire_trends_v0_50.py` and `scripts/tests/run_all_v0_50.py`; `registries/INPUTS_MANIFEST_v0_50.json`, the frozen inputs, the P_new file and the G\* crosswalk; the closure-record format above); commit; tag `v0.50-prereg-r1`; push the branch, which has no upstream yet, and the tag; deposit `osf/v50/prereg/`, `anchor/`, `registries/` and `scripts/` at OSF `ec6wh` → `v50/` and verify their SHA-256 there. Only then may V1 be sent or a snapshot be opened for v0.50.
- **Where things go (CLAUDE.md, "Deposit convention from January 2027").** Every OSF project is read-only from Feb 19, 2027, and from January 2027 each new pre-registration goes to OSF Registries, with data, code and outputs on Zenodo. So: a lock in December 2026 deposits the pre-registration and anchor on `ec6wh`; a lock that slips into January goes to OSF Registries. Every DEVIATIONS entry and every output dated after Feb 18, 2027 goes to Zenodo, linked from the anchor file; outputs before Feb 19 may go to both. Under Design B the outputs are due about Feb 5 or 6 and can also reach `ec6wh` if the coordinator counts v0.50 among the studies that "finish there" (rule 2 names v0.45/t5, v1.21, v1.22 and arm A); under Design A (about Mar 2), and for the joint reading in March, Zenodo only. Zenodo needs Pablo's token first (rule 4 of that convention).

**Change log**

- **2026-12-03, r0.** First draft, lane C5 of the control chat. No data opened (§9.2), no request, no paid call, no tag, no deposit.
- **2026-12-03, r0, second commit.** The lag-rule identity check on synthetic data (§2, §15) added; seed 500090 serves only its synthetic worlds. No hypothesis, threshold, window, rule or study seed changed.
- r0's third commit (`0cbdb6a`) added two clarifications, in §4.1 and §0, and changed no rule.
- **2026-12-03 and 2026-12-05, r1.** Lane C9 of the control chat, from review R35 of r0 (3 blocking, 12 should-fix, 8 nits). Begun Thu Dec 3 at 16:35 CST, paused by the control chat at 17:01, finished Sat Dec 5. No snapshot or Trends value opened (§9.2), no request, no paid call, no tag, no push, no deposit. By R35 item:
  - **B1** (shared-window lean): sensitivity S-EarlyLevel (§7); the level-control clause in R1 and R2 (§4.2) and in J1 and J2 (§4.5); R10's worlds in the dry run (§5); S-IndepLevel dropped (§7); limitation 13; R10's Stage 2 amendment in the closure record (§3.4) and choice 12.
  - **B2** (what was seen): the record of the December snapshot (§9.1), with lane G1's file lists and the Dec 1 discovery sweep checked; r0's VOID V1 replaced by the graded rule (§4.6), which the scorer reads; §10's sentence tied to Entry 0; previews from archived data stated as outside the rule and recorded in Entry 0.
  - **B3** (kit): scorer, acquisition script (mock mode only) and tests written and passing on synthetic data; the dry run replaces §5's approximation (§15).
  - **S1:** the pair stated as two-sided at 10% (§2, §4.1, §5); lag CONFIRMED stated as a lower bar than v0.43's REVERSED (§4.1); LAG at 12 weeks needs the REVERSED label as well (§4.5); the two-sided p inside every reading.
  - **S2:** R1 and R3, R2 and R4, R6 and R7 made word-for-word mirrors (§4.2; tested).
  - **S3:** GB = MARGINAL written in: `H62_Grounding` NOT IN FORCE, D8 runs, seed 500047 unused, no later gate followed (§4.3); G\* out of the "For Pablo" promise.
  - **S4:** X is the stored text of `P_comparator`, ties kept; V-P2's recomputation a gate only (§2, §3.3, §8).
  - **S5:** Design B as three pulls of v0.50's own on Feb 3, 4 and 5; S_Feb a descriptive (§3.2, §6).
  - **S6:** the quota's worst case, the searches-left guard, pacing, and the third-party sentence (§6.3, limitation 2).
  - **S7:** R10's amendment, the AIAS 5.0 dependency, late amendments and Stage 2's descriptive 7 (§3.1, §3.4, §4.5).
  - **S8:** predictor files frozen with a manifest; snapshots read at a recorded v0.43 commit (§3.3, §7). The lane can't push; the branch is pushed at the lock (§14 item 15).
  - **S9:** Design A's scale leak stated, with the flag "two pulls" (§3.2, limitation 14).
  - **S10:** the reason for keeping the locked coding, and the two units named (§3.3, limitation 9).
  - **S11:** Zenodo for records dated after Feb 18 (§13).
  - **S12:** D1's 4-week label (§7); S-Weighted by level rank (§7); metadata reads by the acquisition script stated (§3.1 item 3); limitation 9's count given for the audit and still OPEN for t₃ (§14 item 8).
  - **Nits:** void reasons renamed VOID-a to VOID-d; the roadmap cited by file and line (§0); the Grounding amendment's two dates in the closure record (§3.4); ™ in the title; REVERSED inside the pair (§4.2); R5 "not expected"; ties and the bootstrap now in the dry run (§5); 50 searches an hour (§6.3).
  - **Rules changed in r1** (nothing is locked, so nothing restarts): the primary pulls (V1 to V3 in place of S_Feb, V1 and V2), the void rule, the sensitivities (S-EarlyLevel in, S-IndepLevel out, S-Weighted's weights), the LAG class of §4.5, the reading sentences and Grounding's status. No hypothesis, threshold, window of the primary statistic or study seed changed; seed 500047 is now unused, and 500091 seeds only the dry run's synthetic worlds.

## 14. Open items before the lock

1. **Entry 0 (OPEN, coordinator):** complete §9.1's record and write the grade line (§13).
2. **Kit (written and tested in r1):** at the lock, run `score_v0_50.py gates --include-vp4` (V-P4) and V-P2(b), and write the lock manifest.
3. **Dry run (closed in r1, §5).**
4. **V-P2(b) (OPEN):** pin the v0.42 locked output and columns from which P_new is recomputed (a gate only).
5. **GB (closed: MARGINAL at `c0b92d2`) and v1.21 (OPEN):** on Dec 3 v1.21 had tag `v1.21-prereg-r1` and no scoring tag; D7 runs if it's scored by the run.
6. **The N3 models' training cut-off dates (OPEN)**, read from the vendors' pages, for D4's reading only.
7. **SerpAPI (OPEN at the lock):** read the terms page; confirm the account read isn't billed; check that no other user of the key is planned for February (R35 found none in `osf/v46` to `osf/v49`; arm A's folder unchecked).
8. **The legacy artifact (OPEN):** units touched in P_t3 and C\*_t3 at t₃ (limitation 9).
9. **The G\* crosswalk (OPEN; D8 only):** `registries/inputs/g_star_crosswalk_v0_50.csv`, mapping the v0.20 to v0.22 units to v1.13's cell codes, from v1.13's registry. Without it D8 is NOT COMPUTED.
10. **ID and paths (OPEN):** re-check tags, branches, `osf/` folders and the roadmap for v0.50; OSF path `v50/` free.
11. **Closure record:** format in §13, writer the coordinator, by about Fri Jan 29.
12. **v1.27 and a v0.43 addendum (OPEN).** If v1.27, or an exploratory v0.43 addendum such as R17 proposed, computes a 22-week horizon profile or any 2025-level statistic before this lock, Entry 0 records what was seen. Those weeks are Stage 1's and outside v0.50's, but they shape expectations; R35 advised running such an addendum after this lock.
13. **Choices 1 to 13 (OPEN)** confirmed or changed by Pablo.
14. **Deposit route:** the default of §13; Zenodo token (OPEN).
15. **Push the branch (OPEN, coordinator)** before the draft goes to Pablo (R35, S8).
16. **R10's Stage 2 amendment (OPEN; v0.43's decision, choice 12).**

## 15. Files (branch `snapshots-predictive-prereg`)

All under `osf/v50/`:

- `prereg/`: this file (r1); r0, kept as written; `windows_v0_50.py` and `windows_v0_50.json`; `power_v0_50.py` and `power_v0_50.json` (r0's approximation, kept for lineage); `check_lag_identity_v0_50.py` and its output; `dryrun_v0_50.py` and `dryrun_v0_50.json` (§5).
- `scripts/`: `score_v0_50.py` (sub-commands `build-pnew`, `gates`, `dry-run`, `run`); `acquire_trends_v0_50.py` (sub-commands `pull`, `makeup`; mock mode only so far); `tests/run_all_v0_50.py`. On Sat 2026-12-05 the tests ran 9 of 9 PASS (lag identity, readings table, mirror sentences, tie rule, firewall, acquisition guards, SCORED_ONCE and run guards, end to end with planted lead and lag worlds, early level), synthetic data only, about 23 seconds.
- `registries/`: `INPUTS_MANIFEST_v0_50.json`; `pnew_v0_50.csv`; `inputs/` with the three frozen copies.
- Not yet: the anchor, DEVIATIONS, the closure record, the G\* crosswalk and the lock manifest (§14).
