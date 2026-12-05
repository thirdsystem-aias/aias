---
title: "AIAS v1.32 (proposed): Sentiment, Paper B (archived judgements). Stability of co-mention tone across model versions"
subtitle: "Pre-registration r1, LOCKED"
date: "Saturday, December 5, 2026"
---

AIAS™ Measurement Program, Third System™. Full study list #20, "Stability across model versions" (Sentiment Paper B; row status "Feb" in the Full study list export of Nov 30). **Pre-registration r1, LOCKED** Sat 2026-12-05 (lock commit on branch `sentiment-version-prereg`; tag `v1.32-prereg-r1` is set on that commit by the runner before Sun 2026-12-06, 11:00 pm CT, and the tag, not this line, marks the lock; lock record `anchor/DEVIATIONS.md` Entry 1; manifest `prereg/LOCK_MANIFEST_v1_32.sha256`). Text of draft r1b, which was written by lane C10 of the control chat on Sat 2026-12-05 from 09:20 CST (clock read) after review R45's recheck of r1 (same review file, its recheck section; SHA-256 `c445e50f…e9`), which found r1 lockable before Stage J as r1b with three small fixes (R1 to R3). Pablo approved the lock before Stage J at 9:08 am CT ("Ok"), conditional on that recheck. r1b follows r1, written from 09:05 CST after review R45 of r0 (`_runner_tmp/r1205_ctl_R45/review-v1-32-prereg-r0-dec05.md`, SHA-256 `efa2a870…4688`; 6 blocking, 11 should-fix, 9 nits). Drafts r0 (commit `1e8ea11`) and r1 (commit `48d96c3`) stay unchanged beside this file; `CHANGES_r0_to_r1.md` and `CHANGES_r1_to_r1b.md` map every review item. Templates as at r0: the locked v1.26 pre-registration (tag `v1.26-prereg-r1`) and the Sentiment Paper B conventions of v1.31's drafts. Draft r1b stays unchanged beside this file. No paid call was made for this pre-registration. Nothing in it was computed on any judge reply, valence, S, TONE, Presence or Consistency value. The computations are row counts on structural columns (§12), timestamp counts in two raw answer files, file hashes, the cost arithmetic (`cost_v1_32.py`), and the kit's tests, dry run and a smoke run of the precision simulation, all on synthetic data. Branch `sentiment-version-prereg` (from `sentiment-redesign` at `75c56b9`, the anchor commit of v1.21's lock, which holds v1.21's locked scorer, v1.20's scored outputs and v1.11's frozen judge record).

**Run condition (binding).** This study runs only if v1.21's gate (v1.21 §8) is recorded as **PASS**, or if Pablo records a decision to run it after a MARGINAL or UNDETERMINED gate. Otherwise it is closed with Sentiment, as Ranking's Paper B rows were closed on Nov 12, and nothing is judged or scored (§4.3, NOT RUN).

Pre-registrant: Pablo Ulpiano González Castro.

**Marks.** **OPEN** = not settled in the draft; each is closed at the lock (§14). **[proposed]** = a value or rule the draft chose; each stands as written at the lock unless Pablo changes it.

## For Pablo: what this is, in plain words

Sentiment's last redesign (v1.21, locked Nov 24) measures **co-mention tone (TONE)**: inside one AI answer, which of two named brands the judge rated more warmly, pooled into one strength per brand. Its gate is decided on the t5 answers after the judge run that starts Mon Dec 7. If it passes, Sentiment needs its Paper B before a release can use it. This study answers one Paper B question: **when the AI models change generation, does the brand order by tone carry over?**

The archive already holds the test. The retiring six-model panel answered the omnibus category questions by Nov 9 (t3, v0.41), and the newest models (N3: Claude Fable 5.2, GPT-6 Astra, Gemini 4 Argon) answered the same questions on Nov 11 (t4, v0.42). The same judges, with the same prompt, rated the brand windows of both waves, in two runs ten days apart (t4 on Nov 12, t1 to t3 on Nov 22; at t4 v1.11's per-brand cap left 97 of 1,644 windows unjudged). So the two waves differ in the models, hardly at all in when the answers were written, and in which judge run rated them. The study compares the tone order across that change (t3 against t4) with how far each panel's own order moves when it's asked again about three weeks later (legacy panel: t1, May 20 to 26, against t2, Jun 10; N3: t4, Nov 11, against t5, Dec 3). It also checks the judge's runs against each other on the same windows. If the model change moves the order no more than re-asking does, Sentiment's record can be bridged across this panel change, as v0.42 found for Presence. If it moves it more, it can't be bridged across this change.

- **What it uses:** judge replies already in the archive (v1.11's at t1 to t3, v1.15's at t4) and v1.21's at t5 once v1.21 freezes them. No new answers.
- **Cost:** $0 for the archived re-scoring. One small judge batch [proposed] covers two things: the 65 brand mentions in the searched-off category answers of t1 to t5 that the apostrophe fix of Nov 25 (v0.42 erratum) finds and the locked coder missed, so their windows were never judged; and 60 archived windows from t3 and t4 judged again, to see whether the judge's runs agree. Planning figure **$0.61**. v1.11's guard reserves a batch's worst case before sending it, so the cap is **$15** (pause $12), inside the program's $100-per-paper limit. Without the batch the study costs $0, the fix reaches only the naming counts, and the judge-run check is missing (choice 6).
- **Why now:** no TONE value has been computed at any wave. The inputs for t1 to t4 sit in the repository, so anyone could compute them. v1.21's Stage J, after the judge run that opens Mon Dec 7 06:00 UTC, will write TONE at t4 and t5 as part of its own work, and its exploratory step then writes TONE at t1 to t3. A lock before Stage J keeps this study's numbers from becoming known as a by-product.
- **The catch:** the program rule for Paper B (v1.13 §8) says Paper B studies are "Pre-registered separately, only after PASS (or MARGINAL with Pablo's recorded decision)". Locking before Stage J means locking before the gate. This draft asks for that, with the run still conditional on PASS (choice 3). You approved it on Sat Dec 5 at 9:08 am CT ("Ok"), conditional on review R45's recheck, which found r1b lockable. The lock has to be tagged and pushed before Sun Dec 6, 11:00 pm CT; if it can't be, the study locks after the gate under §12's rule for what has been seen.

### Choices for Pablo (each has a recommendation; silence = the recommendation, except choice 3)

The recommendations are review R45's answers (Sat Dec 5), pending your decision.

1. **Study number v1.32**, the next free one (§0; lane C11 has taken v1.33). Recommended: yes.
2. **Run only if v1.21's gate is PASS**, with the selection that implies stated and sized (§3.1, §5). Alternatives: run after a MARGINAL gate as a description of TONE with no component claim; or close #20 now. Recommended: PASS only.
3. **Lock before v1.21's Stage J writes any TONE value** (tagged and pushed before Sun Dec 6, 11:00 pm CT; the latest safe bound is v1.21's `--freeze`), run only after PASS. This departs from v1.13 §8's timing. **Approved** Sat Dec 5, 9:08 am CT ("Ok"), conditional on review R45's recheck, which found r1b lockable. Fallback if the lock can't be made in time: lock after the gate, and H20_Gen counts as confirmatory only if §12's conditions hold.
4. **Benchmark** = the geometric mean of the two within-generation retests, √(ρ_L · ρ_N), as primary, with a same-day split-half yardstick (S-SPLIT) beside it and the judge-run layout disclosed (§3.1, §3.2). Recommended: yes.
5. **Bands:** v1.26's 0.10, 0.25 and the 0.30 benchmark floor, with v1.21 H4's two nulls. r1 removes the path by which a chance-level ρ_G alone gave FALSIFIED: it now reads UNDETERMINED with its reason named (§4.2). Recommended: yes.
6. **The judge batch:** the 65 added windows plus the 60-window judge-run check (planning $0.61, cap $15); the locked coder stays sensitivity S-APOS. Alternative: no batch, $0. Recommended: the batch.
7. **t5 windows that v1.31 also adds:** each study judges its own copy; v1.32's small batch goes first in the Dec 9 to 18 window. Recommended: yes.
8. **Packaging:** its own pre-registration (as v1.26 was beside v1.19). Recommended: yes.

## 0. Status, scope and lineage

| Field | Value |
|---|---|
| Status | **LOCKED r1**, Sat 2026-12-05 (lock commit; tag `v1.32-prereg-r1` by the runner; `prereg/LOCK_MANIFEST_v1_32.sha256`). Text of draft r1b; drafts r0, r1 and r1b stay unchanged beside this file. No paid call. |
| PHASE_ID | **v1.32 (proposed).** Checked Thu 2026-12-03 16:49 to 16:50 CST and Sat 2026-12-05 08:49 CST: no local branch or tag matching `1.32`, `1_32` or `1-32`; no `osf/methodology/v1_32` on the branches holding v1.27 to v1.31 or on `v1.23-prereg-draft`, `v1.24-prereg-draft`, `coverage-wording-prereg`, `gb-remaining-prereg`, `mapa-discriminant-prereg`, `option-b-kit`, `snapshots-predictive-prereg`, `t6-prereg-draft`. The lanes' PICK files take v1.29 (C4), v0.50 (C5), v1.30 (C6) and v1.31 (C7; at r2, `e680902`, Sat Dec 5 08:54:16 CST), and lane C11 has taken v1.33. Methodology-track number, as the other Sentiment Paper B drafts. Re-checked at the lock, origin included. |
| Study list | #20 "Stability across model versions" (Sentiment Paper B). Ranking's #7 of the same name was closed with Ranking on Nov 12; v1.21 §11 concerns only the human-label study (#18) |
| PHASE_TYPE | methodology study, **re-analysis of archived judge replies**; no answer collection; one small judge batch (J1 and J2) on the windows the matcher correction adds and on a 60-window judge-run check sample, hard cap $15 inside the program's $100 per paper (choice 6) |
| Run condition | v1.21 GATE = PASS (§4.3 NOT RUN otherwise, unless Pablo records a decision to run) |
| Inherits, unchanged | v1.21's measure TONE (v1.21 §3.1 to §3.3: comparisons, ties, weight 1, `score_v1_16.fit_bt` with λ = 1, rating floor of 6 contributing answers and the largest connected component), v1.21 H4's retest statistic with its permutation and within-answer shuffle nulls, v1.20's reply-extraction rule, v1.11's F window rules, v1.10's `pooled_within_rho`, v1.11's floors (4 units per category, 20 pooled, 3 categories); for the batch, v1.21's judges, prompt and parameters (v1.21 §5) |
| Context | v1.20 (Sentiment Paper A, case B): H2 separability from Presence FALSIFIED (ρ_w 0.4771 / 0.4477 / 0.5013 at t1 / t2 / t3); S held its order from t1 to t2 (H4, ρ 0.7345, n 53) and from t2 to t3 (H6, ρ 0.7431, n 52). v1.21 (locked Nov 24): TONE, confirmed once on t5, judge run from Mon 2026-12-07 06:00 UTC. v0.42 (t4): `H_Gen_Presence` CONFIRMED (ρ_gen 0.828; 0.827 after the apostrophe correction), `H_Gen_Phi` MARGINAL (0.310; 0.304 corrected). |
| Design rules | the seven rules for outcome-study pre-registrations (project doc `claude/design-rules-11a-r0-draft.md`, as v1.26 §11 applies them), applied where relevant (§11) |

**Lineage.** Foundational: *AI Availability: Extending Mental and Physical Availability into Algorithmic Retrieval* (SSRN 6659000). Sentiment: v1.11 (Paper A pre-registration, tag `v1.11-prereg-r1`), v1.20 (successor re-scoring, tag `v1.20-prereg-r1`), v1.21 (redesign, tag `v1.21-prereg-r1`). Co-mention estimator: v1.16 (tag `v1.16-prereg-r1`). Retest-relative design: v1.26 (tag `v1.26-prereg-r1`). Cross-generation precedent: v0.42 (tag `v0.42-prereg-r1`; `H_Gen_Presence`, `H_Gen_Phi`) and, for Consistency, v0.32 (CPC version-snapshot stability, SSRN 6898581). Waves: t1 = v0.19 to v0.23, t2 = v0.34, t3 = v0.41, t4 = v0.42, t5 = v0.45 (tags `v0.41-prereg-r1`, `v0.42-prereg-r1`, `v0.45-prereg-r1`, `v0.45-acquisition-locked`). Program rule for Paper B: v1.13 §8 ("What Paper B inherits", `osf/methodology/v1_13/prereg/PRE_REGISTRATION_v1_13.md` at tag `v1.13-prereg-r1`, line 143), written for Grounding's Paper B and applied by v1.19 and v1.22 to the other components (as v1.23's draft r0 records): Paper B studies are "Pre-registered separately, only after PASS (or MARGINAL with Pablo's recorded decision)". This draft asks Pablo to lock earlier (choice 3, §3.4).

**The five waves** (category answers, search off; the F block of v1.11):

| Wave | Phase | Answers collected (UTC) | Panel | Answers per category | Windows judged (J1 and J2) | Judge run (UTC) |
|---|---|---|---|---|---|---|
| t1 | v0.19 to v0.23 | 2026-05-20 to 26 (v1.11 H4) | legacy six: `claude-opus-4-5`, `claude-sonnet-4-5`, `gpt-4o`, `gpt-4o-mini`, `gemini-2.5-flash`, `gemini-2.5-flash-lite` | 6 models × 6 frames × 1 run = 36 | 941 | 2026-11-22 (v1.11) |
| t2 | v0.34 | 2026-06-10 (v1.11 H4) | legacy six | 36 | 931 | 2026-11-22 (v1.11) |
| t3 | v0.41 | by 2026-11-09 (tag `v0.41-acquisition-locked`, committed 2026-11-09 16:15 UTC; v0.42 §1) | legacy six | 36 | 909 | 2026-11-22 (v1.11) |
| t4 | v0.42 | 2026-11-11 (all 990 rows of `osf/v42/data/t4_raw.jsonl` at `v0.42-acquisition-locked`) | N3: `claude-fable-5-2`, `gpt-6-astra`, `gemini-4-argon` | 3 models × 6 questions × 3 runs = 54 | 1,547 of 1,644 (97 removed by v1.11's 36-per-brand cap) | 2026-11-12 (v1.15) |
| t5 | v0.45 | 2026-12-03 (all 876 rows of `osf/v45/data/t5_raw.jsonl` at `v0.45-acquisition-locked`; tag committed Thu Dec 3 08:04 CST) | N3 | 54 | every window (no cap; v1.21 §4.2); count known at v1.21's U0 | from 2026-12-07 06:00 (v1.21) |

Window counts at t1 to t4 from v1.11's U0 (`u0_v1_11.json`) and v1.15's (`u0_v1_15.json`, as v1.21 §4.2 quotes it). Collection days of t4 and t5 are counts of the `started_utc` and `finished_utc` fields (§12). Judge-run days are review R45's read of the frozen records' timestamps (v1.15's 3,353 records all on 2026-11-12, v1.11's 12,336 records all on 2026-11-22); served model ids are the aliases `claude-opus-5-5` and `gpt-6.1-sol` in both, so snapshot identity can't be shown. Entry 0 re-reads both at the lock. v0.42 re-asks, verbatim, the omnibus Phase B questions (v0.42's design line: "Re-asks, verbatim, questions of the five-substrate omnibus"); gate PG3 (§8) checks the 30 question texts of every wave byte for byte before the lock. At t1 to t3 a brand has at most one window per answer and a category has 36 answers, so v1.11's 36-per-brand cap can't bind there: every F window at t1 to t3 was judged (structure count, §12: `judged` = 1 on all 2,781 F rows). In v0.19 the windows of every legacy wave come from five of the six models (structure count, §12).

## 1. Research questions

- **RQ1 (model generation).** Does TONE order brands within category the same way on the newest models (N3, t4) as on the retiring six-model panel (t3) a day or two earlier, compared with how far each panel's own order moves when the same questions are asked again about three weeks later?
- **RQ2 (legacy retest).** How repeatable is TONE on the legacy panel (t1 to t2)? v1.21 tests TONE's retest on N3 only (its H4, t4 to t5).
- **RQ3 (judge).** Does the answer to RQ1 hold when TONE is built from J2's judgements?
- **RQ4 (what moves).** Where the order moves across the generation change, does the movement follow the change in how often each brand is named?
- **RQ5 (judge runs).** Do the judge's runs agree when the same archived windows are judged again, so that a change in the order can be laid at the models' door?

## 2. Definitions (all from v1.21 unless stated)

- **Units:** the 112 brand units of the five omnibus categories (v0.19 audiophile headphones 16; v0.20 skincare 24; v0.21 cosmetics 24; v0.22 automotive 24; v0.23 premium spirits 24). The eight early categories of v1.11's E block have no N3 wave and stay out.
- **Answers:** each wave's category answers, search off (v1.11's F block at t1 to t3; v1.15's at t4; v1.21's at t5), after each wave's own analysis-set rules. The six question texts per category are the same at every wave (PG3, §8).
- **Mentions (the matcher).** Each wave's certified matchers (v1.11's F record at t1 to t3; v0.42's coder at t4; v0.45's coding of t5 with v0.42's coder), on the visible answer text, registry brands only, **with the v0.42 erratum's correction (25 November 2026) applied: before matching, U+2019 and U+2018 are read as U+0027; nothing else changes** (`osf/v42/ERRATUM_2026-11-25.md`, branch `v0.42` at `b3eb526`). The locked coder looks for "Paula's Choice" (v0.20) and "L'Oréal Paris" (v0.21) with a straight apostrophe only; these are the only two registry names with an apostrophe, and the v0.23 matcher already accepts both forms. The erratum's rule "The miss has to be corrected in both waves of a comparison together" is applied to **all five waves together**. Searched-off category cells the correction turns from "not named" to "named": t1 1 (Paula's Choice) and t3 2 (Paula's Choice, L'Oréal Paris), t2 none (erratum, "Earlier waves"); t4 30 (Paula's Choice: GPT-6 Astra 13, Gemini 4 Argon 11; L'Oréal Paris: Gemini 4 Argon 6; erratum table, search off); t5 32 (Paula's Choice: GPT-6 Astra 13, Gemini 4 Argon 10; L'Oréal Paris: Gemini 4 Argon 7, GPT-6 Astra 2; `osf/v45/sensitivity/out/flips_t5_SQ.json` at tag `v0.45-scored`, `f6827c7`, field `by_cell`, S0 rows). **65 in all.** The locked coder, applied to every wave together, is sensitivity S-APOS (§7). Gate PG2 (§8) checks the re-coding cell for cell before any statistic.
- **Windows:** v1.11's F rules (v1.11 §4.1, as v1.21 §4.2 applies them): one brand-block window per (answer, brand) the coded record names, matching on the whole answer, cap 1,500 characters, extraction misses counted. Stored windows are read from each wave's unit table (`units_v1_11.csv`, `units_v1_15.csv`, v1.21's `units_v1_21.csv`) and never rebuilt. **Windows the correction adds** (one per added cell, 65 at most) are built from the raw answer by the same F rule (§3.3) and judged once (§3.3), with no 36-per-brand cap, for v1.21 §4.2's reason (TONE needs every co-mention). The 97 t4 windows that v1.15's cap removed stay unjudged; they're missing and counted (§12, limitation 3).
- **Judge outcomes:** v1.20's extraction rule (`score_v1_20.parse_reply` and `outcomes`, tag `v1.20-prereg-r1`) on every stored reply, as v1.21 §5 declares it: t1 to t3 from v1.20's unit outcomes (`osf/methodology/v1_20/outputs/unit_outcomes_v1_20.csv`, which applies that rule to v1.11's frozen record; answer ids from `osf/methodology/v1_11/prereg/units_v1_11.csv`, column `answer_id`); t4 from v1.15's frozen record re-scored under the same rule (as v1.21 §4.1); t5 from v1.21's frozen record (`outputs/judge_outputs_frozen_v1_21.json`, the input of v1.21's Stage J); the added windows from this study's own frozen record (§3.3). A window enters a comparison only with a valid judgement (v1.21 §3.1: `refers_to_brand` true, not JUDGE_FAIL, not UNJUDGED).
- **Unit score:** u = 25·(valence + 2) ∈ {0, 25, 50, 75, 100} (v1.11 §4.4).
- **TONE:** v1.21 §3.1 to §3.3 exactly, computed **separately for each wave** on that wave's answers alone: every pair of valid registry brands in one answer is one comparison; the warmer unit score wins; equal unit scores give half a win to each (exact integer comparison of u); weight 1 per comparison; pooled over models, runs and questions within category; TONE_b = θ_b from `score_v1_16.fit_bt(W, prior=1.0)`, imported unchanged from tag `v1.16-prereg-r1`. J1's unit scores are primary. **TONE_J2** is the same fit on J2's unit scores.
- **Rating:** a unit is rated at a wave iff it has at least 6 answers contributing a comparison and lies in the largest connected component of its category's comparison graph (v1.21 §3.3).
- **ρ_w:** v1.10's `pooled_within_rho` (imported unchanged, as v1.21 §6): within-category ranks centred on each category's mean rank, Pearson over the pooled units. A category enters with at least 4 units rated at both compared waves; a statistic is UNDETERMINED with fewer than 20 units pooled or fewer than 3 categories entering (v1.11 §5 floors, as v1.21 §6).
- **Ranking rule for ties (the corrections of 30 November 2026).** The AIAS 2.0 erratum of that date (`papers/aias_2_0/corrections/ERRATUM_2026-11-30.md`, branch `corrections-nov30` at `1ef8c6d`) found that rank correlations took average ranks on floating-point scores, so scores equal in exact arithmetic could get different ranks, and re-ranked them "as ties (scores rounded to 9 decimals before ranking)". v1.10's ranking code, which this study imports, already rounds to 12 decimals before ranking (`_rank_avg`, `np.round(..., 12)`, line 365 of `scripts/score_v1_10.py` at tag `v1.10-prereg-r2`). TONE comes from `fit_bt`, which stops when its largest step is below 1e-10, so two strengths equal in exact arithmetic can differ after fitting by more than the 12-decimal rounding absorbs. Here, as in the erratum and in v1.31's draft, **every score is rounded to 9 decimal places before any ranking step**: before ρ_w, before every permutation, shuffle and bootstrap draw, and for the naming counts of H20_Change_Naming. Being the coarser rounding, it decides; the imported code is otherwise unchanged. The scorer records, per statistic, how many tied groups the 9-decimal step creates beyond v1.10's own. Sensitivity S-TIE reports every ρ with v1.10's 12-decimal rounding only.
- **Permutation p:** the later wave's values shuffled within category, one-sided (upper tail), 10,000 draws, p = (hits + 1)/(N + 1). **Within-answer shuffle null** (v1.21 H4's): at both compared waves, each answer's valid unit scores are shuffled among the brands it names (the answer's set of scores kept), TONE refitted, ρ_w recomputed, 10,000 draws, one-sided. **Bootstrap:** units resampled within category, 10,000 resamples, percentile 95% interval (reported; never in a verdict).
- **Seeds (new for v1.32):** 132001 (ρ_G permutation), 132002 (ρ_L permutation), 132003 (ρ_N permutation), 132011, 132012 and 132013 (within-answer shuffle nulls for ρ_G, ρ_L and ρ_N), 132020 (bootstrap of each ρ), 132021 (bootstrap of Δ_G, units resampled within category at all four waves together), 132030 (order of the judge batch), 132031 (self-consistency sample of the judge batch), 132032 (judge-run check sample), 132040 (S-SPLIT halves), 132300 (precision simulation, §5).

## 3. Design

### 3.1 The comparisons, and why the benchmark is a geometric mean

Three brand orders are compared, each a ρ_w between TONE at two waves over the units rated at both:

| Statistic | Waves | Panels | Answers apart | Judge runs |
|---|---|---|---|---|
| **ρ_G** (generation) | t3 → t4 | legacy six → N3 | 2 days at most (by Nov 9 → Nov 11) | Nov 22 → Nov 12 (two runs) |
| **ρ_L** (legacy retest) | t1 → t2 | legacy six → legacy six | about 3 weeks (May 20 to 26 → Jun 10) | one run (Nov 22) |
| **ρ_N** (N3 retest) | t4 → t5 | N3 → N3 | 22 days (Nov 11 → Dec 3) | Nov 12 → from Dec 7 (two runs) |

ρ_N is v1.21 H4's statistic, here under this study's matcher and tie rule.

**Benchmark.** ρ_B = √(ρ_L · ρ_N) when both are positive; otherwise undefined. If TONE on each panel were the same underlying brand order plus that panel's own answer-to-answer noise, and the generation change added nothing, the correlation between a legacy wave and an N3 wave would be about the square root of the product of the two panels' reliabilities (the classical attenuation formula). Each retest estimates its panel's reliability, so ρ_B is the agreement expected across the change if it added nothing. **Δ_G = ρ_B − ρ_G**; a positive Δ_G means the generation change moved the order more than each panel's own retest predicts.

**Why not a fixed band, and why not one retest.** v0.42's fixed bar for Presence (ρ_gen ≥ 0.70) rested on Presence's retest of 0.93 to 0.98 over five months on the legacy panel (v0.42 §2.2). TONE's retest is unknown on both panels. A fixed band could call the generation change harmful when the cause is ordinary noise. Using ρ_N alone (v1.26's form) would ignore the legacy panel's own noise, and ρ_L alone would ignore N3's. Both stay as sensitivities (S-BENCH-N, S-BENCH-L), beside a same-day yardstick (S-SPLIT): at t3 and at t4 the answers are halved by a seeded draw within category and answering model, TONE is fitted per half, and the half-to-half ρ_w is stepped up with the Spearman–Brown formula 2r/(1 + r); √ of the product of the two stepped-up values replaces ρ_B. The bands are v1.26's (0.10, 0.25, and the 0.30 floor on the benchmark), fixed before any value exists.

**What leans the benchmark, stated before any value exists.**

1. *Time.* The two retests span about three weeks and ρ_G at most two days. Drift lowers ρ_L and ρ_N more than ρ_G, which lowers ρ_B and makes Δ_G smaller, so the rule leans toward CONFIRMED. S-SPLIT has no time gap and answers this lean directly.
2. *Judge runs.* ρ_L compares two waves judged in one run, ρ_G compares waves judged in two runs ten days apart, and ρ_N compares runs about 25 days apart. Drift in the judge lowers ρ_G and ρ_N and leaves ρ_L untouched, so its effect on Δ_G has no known sign. The batch measures it on the same windows (MC_JudgeRun, §4.4), and the verdict sentences name it when it's flagged (§4.3).
3. *Selection on PASS.* The study runs only after v1.21's PASS, and v1.21 §8 gives PASS only if its H4 ("ρ ≥ 0.50 AND p_perm < .05 AND p_shuffle < .05" on t4 to t5) is CONFIRMED. So ρ_N is selected upward, which inflates ρ_B on average and leans Δ_G up. t4's noise is also shared by ρ_G and ρ_N.
4. *Unit sets.* The three correlations use three unit sets (projected 53 for t1 and t2 and 50 for t3 and t4; t4 and t5 unknown before v1.21's U0). Sensitivity S-UNITS5 recomputes the legs on the units rated at all five waves.
5. *Approximation.* Spearman-type correlations follow the attenuation formula only approximately.

The precision simulation (§5) sizes items 1 to 4 before the lock, and §5's precision criterion decides whether H20_Gen can carry a verdict word at all.

### 3.2 What changes across the generation

| | t3 (legacy six) | t4 (N3) |
|---|---|---|
| Models | Claude Opus 4.5, Claude Sonnet 4.5, GPT-4o, GPT-4o mini, Gemini 2.5 Flash, Gemini 2.5 Flash-Lite | Claude Fable 5.2, GPT-6 Astra, Gemini 4 Argon |
| Answers collected (UTC) | by 2026-11-09 | 2026-11-11 |
| Answers per category | 36 (one run) | 54 (three runs) |
| Windows | all judged | 97 of 1,644 removed by v1.11's cap, never judged |
| Judge | J1 Claude Opus 5.5 and J2 GPT-6.1 Sol, v1.11's prompt and parameters | the same judges, prompt and parameters (v1.21 §5) |
| Judge run (UTC) | 2026-11-22 (v1.11) | 2026-11-12 (v1.15) |
| Served ids | aliases `claude-opus-5-5`, `gpt-6.1-sol` | the same aliases |
| Mention coder | the certified record behind v1.11's F windows | v0.42's coder (the certified t1 matchers) |

As in v0.42 (limitation 1 there), model generation is bundled with serving settings, knowledge cut-off and the number of models and runs per question; H20_Gen tests that bundle as a user meets it. **The judge run is a further difference this bundle shouldn't contain.** The request side is the same in both runs (review R45 found the same system text and instructions by hash, output cap 4,096, effort "low", no sampling parameter, no replacement), but the served ids are aliases, so whether the same model snapshot judged both waves can't be shown. Under the primary coding the 30 added t4 windows (Paula's Choice and L'Oréal Paris) are judged in this study's batch and compared, inside the same answer, with rivals judged on Nov 12. The batch therefore re-judges a seeded sample of archived t3 and t4 windows (§3.3) to measure agreement between runs, and §4.3's sentences carry the result. v0.42's per-provider pairs (Anthropic: Claude Opus 4.5 + Claude Sonnet 4.5 → Claude Fable 5.2; OpenAI: GPT-4o + GPT-4o mini → GPT-6 Astra; Google: Gemini 2.5 Flash + Flash-Lite → Gemini 4 Argon) are reported as descriptives where the floors allow (§7). Sensitivity S-RUN1 recomputes ρ_G and ρ_N with t4 and t5 restricted to run 1.

**The legacy waves' status.** v1.21 used TONE at t1 to t3 as "a description, not a test" (v1.21 §4.1), because those waves "produced the failed test and were seen in aggregate" (v1.21 §10). The failed test was separability from Presence, which this study doesn't test, and no correlation of tone between waves has been seen in any form. This study uses t1 to t3 in a confirmatory benchmark and t3 in the primary comparison; §12 lists what was seen of them (S and its retests), and §12's limitation list carries the point.

### 3.3 The judge batch (choice 6)

- **Added windows (scored):** the 65 searched-off category cells of §2 that the correction turns to "named" (t1 1, t3 2, t4 30, t5 32), each built by v1.11's F rule from its raw answer (t1: the `osf/v20/` raw answer, as v1.11's input manifest lists it; t3: `osf/v41/data/`; t4: `osf/v42/data/t4_raw.jsonl` at `v0.42-acquisition-locked`; t5: `osf/v45/data/t5_raw.jsonl` at `v0.45-acquisition-locked`). A window whose brand block can't be extracted is an extraction miss, counted, and the 5% halt of v1.11 §4.1 applies per wave and category over all windows.
- **Judge-run check sample (never scored):** 60 archived windows, 6 per category at t3 and 6 at t4, drawn with seed 132032 among windows with a valid stored J1 and J2 judgement, before any call. Judged again by both judges in the same batch, and used only for MC_JudgeRun's agreement statistics (§4.4), never in TONE.
- **Judges:** v1.21 §5 unchanged: J1 Claude Opus 5.5 (`claude-opus-5-5`, Message Batches API), J2 GPT-6.1 Sol (`gpt-6.1-sol`, Batch API), alternate Gemini 4 Argon under v1.11's replacement rule; v1.11's prompt; no sampling parameter; lowest effort; output cap 4,096 tokens; blinding (the judge never sees the answering model, the wave, any other brand's window or any score); v1.20's extraction rule declared in advance; 2 retries on invalid output; the self-consistency repeat on v1.11's 5% rule (seed 132031); request order shuffled (seed 132030). One frozen record (`outputs/judge_outputs_frozen_v1_32.json`, with every input's SHA-256; raw replies `data/judge_raw_v1_32.jsonl`).
- **Cost and cap:** planning figure US$0.607184 (125 windows × US$7.514511 / 1,547, v1.15's recorded spend per judged window with both judges, the 5% repeat and retries). v1.11's guard reserves each request's worst case before a batch is sent. At review R45's read of v1.15's batch log (worst case per request up to US$0.0513 for J1 and US$0.02562 for J2), one batch per judge of 132 requests (125 windows and a 5% repeat of 7) reserves at most about US$10.15. **Hard cap US$15, pause at US$12**, inside the program's per-paper rule (v1.11 §7, as v1.21 §12 quotes it: at most US$100 of paid model calls per paper, pause at US$80). If the guard still splits a batch, the frozen record is assembled from every batch in submission order, and each record names its batch. Prices and both judges' availability are re-read on the lock day and on the run day; a change is a DEVIATIONS entry before any call.
- **When:** after this study's lock and v1.21's recorded PASS, after v1.21's judge batches have closed, and never beside another paid collection or open batch (one paid run at a time on the Mac). Window Wed Dec 9 to Fri Dec 18 [proposed], with v1.32's batch before v1.31's collection, which asks for the same window.
- **Shared windows.** v1.31's drafts also add t5 windows of runs 1 and 2. Each study judges its own copy [proposed, R45's answer]; v1.31's draft r2 doesn't mention a shared record.
- **Code.** U0-add and the judge fork hold no analytic choice and may follow the lock as ex ante DEVIATIONS entries, as v1.21's U0 and judge code did (its Entry 2, Mon 2026-11-30).

### 3.4 What exists, and what the lock protects (choice 3)

- **No TONE value has been computed at any wave.** v1.21's DEVIATIONS Entry 2 (Mon 2026-11-30, `postlock/DEVIATIONS_continued_v1_21.md`, branch `v1.21-u0`) records that "v1.21 has made no model call and computed no TONE, contrast, S, P, C\* or Ranking value on any real wave", and no v1.21 U0, judge or Stage J output exists on `sentiment-redesign`, `v1.21-u0` or `rehearsal-v1.21` (file listings, Thu Dec 3 16:58 CST and Sat Dec 5 08:49 CST; newest commits Nov 24 and Nov 30). The rehearsal outputs in `_runner_tmp/r1130_v121/` (`t4_standin`, `t5`, `scored`) are stand-ins: review R45 found their frozen records marked `dry_run` true, with raw SHA-256 values other than v1.15's `926ed9b0…b01a` (headers only).
- **The inputs exist.** The judgements of t1 to t4 sit in the repository (`unit_outcomes_v1_20.csv` on this branch; v1.15's frozen record on branch `v1.15`), and the locked code is importable, so anyone with the repository could compute ρ_G and ρ_L under the locked coder today. Entry 0 attests at the lock that no lane or script has computed TONE, CONTRAST, a win matrix or a cross-wave co-mention correlation on real t1 to t4 judgements.
- **What a lock before Stage J protects.** v1.21's Stage J (after its judge run from Mon 2026-12-07 06:00 UTC and `--freeze`) writes TONE at t5 and t4; Stage C writes H4 (ρ_w of TONE between t4 and t5); then v1.21's exploratory step writes TONE at t1 to t3 (`exploratory_t1_t3_v1_21.json`). A lock before Stage J keeps ρ_G and ρ_N from becoming known as a by-product. It doesn't hide what is already known: S at t1 to t3, from the same valences, with its retests (0.7345 and 0.7431), and v0.42's generation results for Presence and φ. §9's leans used those.
- **Choice 3, approved:** Pablo, Sat 2026-12-05, 9:08 am CT: "Ok", conditional on review R45's recheck, which found the draft lockable before Stage J as r1b. The lock comes before v1.21's Stage J output is first written: tagged and pushed before Sun 2026-12-06, 11:00 pm CT (the latest safe bound is v1.21's `--freeze`). Entry 0 records the approval with its time as a departure from v1.13 §8. The run waits for v1.21's recorded PASS.
- **Fallback (if the lock can't be tagged and pushed in time):** lock after v1.21's gate is recorded. H20_Gen and H20_Gen_J2 keep their confirmatory status only if, at the lock, the coordinator records that nobody has computed or opened a correlation of TONE between two waves other than v1.21's own H4 (ρ_N), and that `exploratory_t1_t3_v1_21.json` hasn't been opened. If that can't be recorded, every hypothesis of this study is reported as exploratory (labelled so, with the same rules and words), fixed now.
- **In either case** v1.21's H4 value (ρ_N under v1.21's conventions) is public before this study scores. It's a benchmark leg, and the rule that uses it is fixed before any value exists.

## 4. Hypotheses and verdict rules

All tests on the five omnibus categories, search off, units rated at both compared waves. Verdict words as the program's other plans: CONFIRMED, MARGINAL, FALSIFIED, UNDETERMINED; for the study as a whole also NOT RUN and VOID (§4.3).

### 4.1 Statistics

- **ρ_G** = ρ_w(TONE_t3, TONE_t4); **ρ_L** = ρ_w(TONE_t1, TONE_t2); **ρ_N** = ρ_w(TONE_t4, TONE_t5). Each has a one-sided permutation p (the later wave permuted within category; seeds 132001, 132002, 132003), a within-answer shuffle p (seeds 132011, 132012, 132013) and its MQ7 mean (the mean of its shuffled ρ).
- **ρ_B** = √(ρ_L · ρ_N) if ρ_L > 0 and ρ_N > 0; otherwise undefined. **Δ_G** = ρ_B − ρ_G, with a bootstrap interval (seed 132021; reported, never in a verdict).
- **S-SPLIT** (§3.1): at t3 and t4, answers halved by a seeded draw within category and answering model (seed 132040), TONE per half with the rating floor 3 (S_floor's lower value), the half-to-half ρ_w stepped up with 2r/(1 + r).
- **n_named** per unit and wave: answers of that wave naming the brand under the corrected matcher (a window in the wave's unit table or among the added windows, any judge outcome, so t4's 97 capped windows count) plus that brand's extraction misses, as v1.21 H6 counts it.
- **d_T** and **d_N** (H20_Change_Naming), over the units of ρ_G: d_T = c(TONE_t4) − c(TONE_t3) and d_N = c(n_named,t4) − c(n_named,t3), where c is the within-category average rank centred on the category's mean rank (v1.10's `within_ranks`), taken among those units. Ranks are scale-free, so t3's 36 answers per category and t4's 54 don't need rescaling.
- **Judge-run agreement** (MC_JudgeRun): on the check sample, per wave (t3, t4) and judge, the share of windows whose re-judged valence equals the stored one (exact agreement) and the ordinal Krippendorff α between the two.
- **Comparisons with thresholds.** ρ and p are compared unrounded. Δ_G is rounded to 9 decimals before it's compared with 0.10, 0.25 and −0.10, so floating-point noise can't move a boundary case. The 9-decimal step of §2 applies to the scores that are ranked.
- **Bootstraps.** Each of the three ρ bootstraps uses a fresh generator seeded 132020, as v1.21's `ptest` seeds one per call.

### 4.2 Hypotheses

Rules apply in the order written. "Floors" means §2's ρ_w floors.

| Tag | Tier | Statement | Verdict rule |
|---|---|---|---|
| **H20_Gen** | PRIMARY | TONE's brand order carries over the change of model generation (legacy six at t3 → N3 at t4) as well as each panel's own retest predicts. | **UNDETERMINED** if ρ_G, ρ_L or ρ_N misses the floors; or ρ_B is undefined or below 0.30 (the benchmark can't test the change); or the noise guard below applies; or §5's precision criterion wasn't met before the lock (by design; Δ_G and its interval are still reported as an estimate). Else **FALSIFIED iff Δ_G ≥ 0.25.** Else **UNDETERMINED iff p_perm,G ≥ 0.05** (reason named: ρ_G can't be told from chance and lies within 0.25 of the benchmark, so these data can't say whether the order moved). Else **CONFIRMED iff Δ_G ≤ 0.10 AND p_shuffle,G < 0.05.** Else **MARGINAL** (Δ_G above 0.10 and below 0.25; or Δ_G ≤ 0.10 with p_shuffle,G of 0.05 or more). |
| H20_Retest_Legacy | SECONDARY (benchmark leg) | TONE is repeatable on the legacy panel over about three weeks (t1 → t2). | v1.21 H4's rule on ρ_L: **CONFIRMED iff ρ_L ≥ 0.50 AND p_perm < 0.05 AND p_shuffle < 0.05; FALSIFIED iff ρ_L < 0.30 OR p_perm ≥ 0.05 OR p_shuffle ≥ 0.05; MARGINAL otherwise**; UNDETERMINED below the floors. |
| H20_Retest_N3 | SECONDARY (benchmark leg) | The same on N3 (t4 → t5), under this study's matcher and tie rule. | the same rule on ρ_N. v1.21's own H4 verdict governs v1.21 and is printed beside it. |
| H20_Gen_Abs | SECONDARY | The order carries over the generation change at all. | v1.21 H4's rule on ρ_G, with no benchmark (the absolute reading v0.42 used for φ). |
| H20_Gen_J2 | SECONDARY (judge) | H20_Gen holds when TONE is built from J2's unit scores. | H20_Gen's rule and guard, with ρ_G, ρ_L, ρ_N, ρ_B and the legs' p values all computed on TONE_J2 (same seeds). Its guard reads J2's own legs. |
| H20_Change_Naming | SECONDARY | Where the order moves across the generation change, the movement doesn't follow the change in how often each brand is named. | v1.21 H6's bands on \|ρ_w(d_T, d_N)\|: **CONFIRMED iff ≤ 0.30; FALSIFIED iff ≥ 0.50; MARGINAL otherwise**; UNDETERMINED below the floors. |

**Noise guard** (v1.21 §6, adapted; r1 covers both p values). If either benchmark leg is determinable and its permutation p or its shuffle p is 0.05 or more (its order can't be told from chance or from what list composition alone produces), H20_Gen is UNDETERMINED, with its statistics shown as descriptive. H20_Gen_J2's guard reads the legs built on TONE_J2. A low benchmark alone is handled by the 0.30 floor.

**Flag lenient_benchmark.** If Δ_G is below −0.10, the generation pair agreed more than the retests predict, which says the retests were a lenient yardstick. H20_Gen keeps its word and carries the flag.

**Why the rule compares with the retests** (v1.26 §4.2's reasoning, applied to two panels). TONE's retest is unknown on both panels before this study and v1.21 run. A fixed band could call the generation change harmful when the cause is ordinary noise. Comparing ρ_G with the retest-based benchmark asks the question #20 poses: does the change of models move the tone order more than re-asking does? The bands (0.10, 0.25, 0.30) are v1.26's, fixed before any value exists. In v1.26 the benchmark is known to be high enough to test wording; here it may be low, which is why r1 reads a chance-level ρ_G within 0.25 of the benchmark as UNDETERMINED (a power failure) instead of FALSIFIED.

### 4.3 Study verdict and the full matrix

| Case | Condition (checked in this order) | Study verdict |
|---|---|---|
| 1 | v1.21's gate is recorded FAIL, MARGINAL or UNDETERMINED, and Pablo has recorded no decision to run | **NOT RUN**: closed with Sentiment; nothing is judged or scored; a DEVIATIONS entry records it |
| 2 | Run, but the inputs can't support H20_Gen: a pinned input is missing or fails its SHA-256 and can't be restored by re-applying a rule as written; or a halt (extraction misses above 5% of a wave × category's mentions; JUDGE_FAIL above 2% of a wave × category's windows for a judge, under v1.20's rule) isn't cleared by a rule as written | **VOID** (reason recorded); no hypothesis verdict is issued; any spend is reported |
| 3 | A parity gate (§8) fails and can't be restored by a fix that only re-applies a rule as written | **VOID** (as case 2) |
| 4 | otherwise | **H20_Gen's word** (CONFIRMED, MARGINAL, FALSIFIED or UNDETERMINED, with UNDETERMINED's reason named, "by design" included) |

Secondary hypotheses, flags, sensitivities and descriptives never change the study verdict; they are reported beside it. Under §3.4's fallback, every word carries the label "exploratory" when the coordinator's record that §3.4 asks for can't be made.

**What each verdict lets a release say** (fixed now; n is the number of units in ρ_G, filled from the result):

- CONFIRMED: "On the n brands rated at both waves, the tone order carried over from the retiring six-model panel to N3 (November 2026) as well as each panel's own retest predicts, so Sentiment's record can be bridged across this panel change."
- FALSIFIED: "On the n brands rated at both waves, the tone order changed between the retiring six-model panel and N3 (November 2026) by more than retest noise, so Sentiment's record isn't bridged across this panel change."
- MARGINAL: "The evidence on whether the tone order carried over this change of models is mixed" (reason named: the change lies between the two lines, or the order held but didn't beat the within-answer shuffle).
- UNDETERMINED: "Not testable on these waves" (reason named: floors, benchmark, guard, a chance-level ρ_G, or by design).
- NOT RUN and VOID: "Not tested" (reason named).
- **Flag judge_run_drift** (MC_JudgeRun, §4.4): every sentence adds "The judge's own re-run of archived t3 and t4 windows also disagreed with its stored judgements, so part of any change may come from the judge runs."
- **Flag lenient_benchmark** (§4.2): the sentence adds "The two generations agreed more than either panel agreed with itself three weeks later."

### 4.4 Data-quality checks (numbers fixed)

| Id | Rule |
|---|---|
| MC_U0add | extraction misses among the added windows count toward v1.11's 5% halt per wave × category (all windows of that wave and category); above it, halt before the judge batch |
| MC_JudgeFail | JUDGE_FAIL at most 2% of any wave × category's windows per judge under v1.20's rule, stored and added windows together; otherwise halt before scoring (v1.11 §4.2) |
| MC_Served | every reply of the batch was served by the requested judge model or a dated snapshot of it (v1.11's check) |
| MC_Selfcon | the batch's 5% self-consistency repeat (seed 132031): flag below 0.90 exact agreement (v1.21 §10) |
| MC_JudgeRun | on the check sample, flag judge_run_drift iff J1's exact agreement between stored and re-judged valence is below 0.90 at t3 or at t4 (v1.21's self-consistency line); J2's and both α values are reported |
| MQ7 negative control | for each of ρ_G, ρ_L and ρ_N, the mean of its 10,000 shuffled values stays below 0.20; flag "list-composition-driven" on that leg if 0.20 or more (v1.21 §9, MQ7) |
| MQ9 identification | units at the floor outside the main comparison component, per wave; flag if more than 10% of the units at the floor (v1.21 §9) |
| MC_Cap | t4 windows removed by v1.15's cap, per unit rated at t4 (descriptive; no flag) |

## 5. Precision: projection, criterion and simulation

**Projection from structure only** (§12: counts of judged windows per answer, no judge outcome read). Treating every judged window as valid and ignoring the connected-component condition, the units that would reach TONE's floor of 6 contributing answers are 55 at t1, 54 at t2, 54 at t3 and 70 at t4; at both waves of a pair, 53 for t1 and t2 (per category 8, 9, 13, 14, 9) and 50 for t3 and t4 (7, 9, 11, 14, 9). The t1 and t2 count equals v1.20's H4 n (53), and the t2 and t3 projection (52) equals v1.20's H6 n (52). Every category clears the 4-unit entry and the pooled counts clear the 20-unit floor. t5's count is known only after v1.21's U0. At n = 50 a single ρ has a Fisher-z standard error of 1/√47 = 0.146, so the 0.10 and 0.25 lines on Δ_G are about one and two standard errors of one correlation apart.

**Precision criterion (fixed now, with its consequence).** The simulation below evaluates, among worlds whose t4 → t5 leg meets v1.21 H4's rule (the worlds in which this study would run):

| Id | Scenario | Requirement |
|---|---|---|
| A1 | no generation effect (latent cross-generation correlation 1.0) | H20_Gen CONFIRMED in at least 60% of worlds and FALSIFIED in at most 10% |
| A2 | large effect (latent correlation 0.5) | FALSIFIED in at least 50% and CONFIRMED in at most 10% |
| A3 | moderate effect (latent correlation 0.7) | CONFIRMED in at most 25% |

**If any of A1 to A3 fails**, H20_Gen is UNDETERMINED by design: Δ_G and its interval are reported as an estimate, no other word is issued for it, and the study verdict is UNDETERMINED (by design). This is decided before any value exists. **If the full simulation can't be run before the lock target**, choice 3 lapses and the fallback applies (§3.4).

**Simulation** (`scripts/simulate_precision_v1_32.py`, seed 132300 + world index; 200 worlds per scenario; 499 permutation and 499 shuffle draws per leg; writes `dryrun/precision_v1_32.json`, rewritten after each scenario; method and settings fixed here).

- *Structure (real; r1b, R3):* which brands each answer names, read from the unit tables' structural columns only (block, wave, category, brand, answer_id, model, judged): t1 to t3 from `units_v1_11.csv` (168, 169 and 167 answers with a judged window), t4 from v1.15's `units_v1_15.csv` (267; judged windows only, so the cap's 97 removals stay removed). t5 takes t4's structure, since t5's doesn't exist before v1.21's U0. In a smoke world the legs had 53 (ρ_L), 50 (ρ_G) and 70 (ρ_N, on t4's stand-in) units, as §5's projection gives.
- *Valences (synthetic; settings fixed now, r1b, R1):* per category a latent legacy order N(0, 1) and an N3 order with latent cross-generation correlation gen_corr; per wave a drift N(0, 0.15) per brand; an answer register N(0, 0.5) shared by the answer's brands; J1 valence = clip(rint(1.2 × latent + register + judge-run offset + shift + 0.6 × N(0, 1)), −2, 2); J2 = J1 moved one step with probability 0.15.
- *Scenarios:* gen_corr 1.0, 0.85, 0.7 and 0.5; three-week retest drift N(0, 0.4) at t2 and t5 only, none across the one-day pair (lean 1); a judge-run offset with one vector N(0, 0.3) per judge run (t1 to t3 one run, t4 a second, t5 a third), applied unscaled (lean 2; r1b, R2), alone and with gen_corr 0.7; a uniform warmth shift of 0.5 at t4 and t5 (TONE should ignore it).
- *Reported per scenario (r1b, R1):* the shares of H20_Gen's words over all worlds and over the PASS-selected worlds (the t4 → t5 leg meets v1.21 H4's rule; lean 3), with the medians of ρ_L, ρ_N, ρ_G, ρ_B, Δ_G and the legs' unit counts, so the reliability and n at which A1 to A3 are judged are visible. Draws are kept; if run time had forced cuts, scenarios would have gone first.
- *Run:* started Sat 2026-12-05 at 09:21:43 CST (15:21:43 UTC) on the Mac as a detached background process at lowered priority (PID 31927; `nohup nice -n 10 python3 osf/methodology/v1_32/scripts/simulate_precision_v1_32.py --worlds 200 --perm 499 --shuffle 499`, log `dryrun/precision_v1_32.log`; script SHA-256 `ea9cb13afdd1e6a066e084373b1666af9634ed6be193dff8acc87b084d6473d8`, scorer `295f64bdb35328ffc1e2722fde2a933a14bff32aa6517007fcb3274af99c4710`). A smoke world on the real structure took about 0.4 s at 49 permutation and 39 shuffle draws; scaled to 499 shuffle draws that is about 5 s per world, so roughly 2 to 3 hours for 1,600 worlds on a quiet machine (arithmetic on the smoke run's time; a full run hasn't been timed, and the Mac is busy). The outcome on A1 to A3 and the file's SHA-256 go into Entry 0 before the lock. If the run hasn't finished when the lock is due (Sun Dec 6, 11:00 pm CT), choice 3 lapses and the fallback applies.
- *Result* (finished 2026-12-05 17:32:26 UTC; `dryrun/precision_v1_32.json`, SHA-256 `4b1d5b1b14e74109fc6056052da0a766c441cc1351c34de23f4fdcb64030248d`; log SHA-256 `523b8d89ea0de7ee1141b2864329d6d68b10b182384a2a091437d78258f16294`): on 200 PASS-selected worlds per scenario, **A1 met** (CONFIRMED 0.995, FALSIFIED 0.000), **A2 met** (FALSIFIED 0.980, CONFIRMED 0.000), **A3 met** (CONFIRMED 0.010). The precision criterion is met, so H20_Gen can carry a verdict word. The criterion was judged at the worlds' median retests ρ_L 0.907 and ρ_N 0.916 with 50 units in ρ_G (no-effect scenario); Entry 0, Part H, records the other scenarios.

## 6. Cost, cap and timing

**Cost.** Re-scoring archived replies costs US$0. The only paid step is §3.3's batch: planning figure **US$0.61** (US$0.607184; 125 windows × US$7.514511 / 1,547, v1.15's recorded spend per judged window, as v1.21 §12 derives it); worst case reserved by v1.11's guard about US$10.15 (§3.3); **hard cap US$15, pause at US$12**, inside the program's US$100 per paper. `prereg/cost_v1_32.py` writes `cost_v1_32.json` from the cited figures only. With choice 6's alternative there is no batch and the study costs US$0.

**Timing** [proposed].

1. **Lock:** under choice 3 (approved Sat Dec 5, 9:08 am CT), tagged and pushed before Sun 2026-12-06, 11:00 pm CT and before v1.21's Stage J output is first written (latest safe bound v1.21's `--freeze`; v1.21's judge window opens Mon 2026-12-07 06:00 UTC, 00:00 CT); under the fallback, after v1.21's gate is recorded. The OSF anchor is deposited before any v1.32 call or statistic.
2. **Run condition:** v1.21's gate record reads PASS (or Pablo's decision to run is recorded in `anchor/DEVIATIONS.md`).
3. **Judge batch:** after step 2 and after v1.21's judge batches have closed; one paid run at a time on the Mac; window Wed 2026-12-09 to Fri 2026-12-18, before v1.31's collection; fallback Mon 2027-01-04 to Fri 2027-01-08.
4. **Scoring:** after v1.21's Stage C is written and the batch is frozen; once (§7).

## 7. Analysis plan

1. **Pins and run condition.** PG0 (§8); read v1.21's gate record; refuse unless PASS or Pablo's recorded decision.
2. **Re-code** every wave's searched-off category answers with the corrected matcher (t1 and t3 with the certified matchers behind v1.11's F record, t4 with v0.42's coder, t5 with v0.45's coding path, each with only §2's apostrophe step added); PG2; write the list of added cells with each answer id.
3. **U0-add:** build the added windows by v1.11's F rule (§3.3); MC_U0add; draw the judge-run check sample (seed 132032); write `prereg/units_add_v1_32.csv`, the sample list and their record with SHA-256, before any judge call.
4. **Judge batch** (§3.3): J1 and J2 on every added window and on the check sample; `--freeze` writes `outputs/judge_outputs_frozen_v1_32.json`; MC_JudgeRun.
5. **Assemble** per wave the unit outcomes under v1.20's rule (stored replies plus the batch); MC_JudgeFail.
6. **TONE** per wave on J1 and on J2; rating; PG1; MQ9; then ρ_L, ρ_N, ρ_G with their permutation and shuffle nulls and MQ7 means, ρ_B, Δ_G, S-SPLIT, d_T and d_N; the noise guard; verdicts and flags (§4.2, §4.3). P, C\* and R are not used anywhere in this study.
7. **Write** `outputs/v132_verdicts.json` (every verdict word as defined, flags, statistics, floors met, checks, sensitivities and descriptives) and `outputs/v132_unit_table.csv` (TONE, TONE_J2, rating and n_named per unit and wave).

**Exactly once.** `score_v1_32.py --run` refuses unless tag `v1.32-prereg-r1` is on origin, v1.21's gate record reads PASS (or Pablo's decision is recorded), and neither `outputs/SCORED_ONCE_v1_32.json` nor the verdict file exists. It writes the SCORED_ONCE record (commit, start time, every input's SHA-256) before any statistic. A crash after that is a DEVIATIONS entry, never a silent re-run.

**Sensitivities (reported beside each verdict; never change one).**
- **S-APOS:** the locked coder on every wave together; the added windows leave.
- **S-TIE:** every ρ with v1.10's 12-decimal rounding only.
- **S-COI:** without Denon and the five agency-tie brands of §10 (Chevrolet, BMW, Bentley, Jack Daniel's, Eucerin); as in v1.21 §10, excluded brands leave every correlation but stay in the Bradley–Terry fits as rivals. **SD:** without Denon only.
- **S-BENCH-N** and **S-BENCH-L:** H20_Gen's rule with ρ_B replaced by ρ_N alone, then by ρ_L alone.
- **S-T23:** ρ_L taken from t2 → t3 (152 days, the long legacy retest) in place of t1 → t2.
- **S-SPLIT:** H20_Gen's rule with the same-day split-half benchmark of §3.1 in place of ρ_B.
- **S-UNITS5:** ρ_G, ρ_L and ρ_N on the units rated at all five waves.
- **S-RUN1:** t4 and t5 restricted to run 1, so both sides of the generation pair have one run per model and question.
- **S-CAP5:** t5's TONE with v1.11's 36-per-brand cap applied as v1.11 §4.1 defines it (selection rule read from v1.11's scorer before the lock, OPEN), so t4 and t5 share the cap; changes ρ_N and ρ_B only.
- **S_w** (pair weight 1/(k − 1)), **S_prior** (λ 0.1 and 10), **S_floor** (rating floors 3 and 10), **TONE_NV** (pairs in which both windows are evaluative), **SU** (uncentred ranks), as v1.21 §10.
- **S-LOCO:** leave one category out; the range of ρ_G, ρ_L, ρ_N and Δ_G.

**Descriptives (no verdicts).** Per wave: answers, windows (stored, added, capped out), comparisons, tied-pair share, rated units, TONE distribution per category, mean u by answering model and by panel (the warmth level each generation writes at; TONE itself is relative); per category, ρ_G, ρ_L and ρ_N; v0.42's per-provider generation pairs (§3.2) where both sides reach the floors; per unit, the rank change from t3 to t4; the full matrix of ρ_w between TONE at every pair of waves (t1 to t5); at t4, TONE per run and the ρ_w between runs; the judge-run check's agreement table per wave and judge; the same matrix for S_ref (v1.11's S, the failed measure, at t4 and t5 as v1.21 computes it; descriptive only); added windows per wave, brand and model.

## 8. Parity gates

- **PG0 (pins).** Every imported file matches the SHA-256 or git blob its source lock lists: v1.21's `score_v1_21.py` (`LOCK_MANIFEST_v1_21.sha256`), v1.16's `scripts/score_v1_16.py` (git blob `6f14cf84a78f83ebbcad22f6f43bdd588a7fa796` at tag `v1.16-prereg-r1`, as v1.21's scorer pins it), v1.10's `scripts/score_v1_10.py` (SHA-256 `651cb8c2…75a5`, as v1.21's `CODE_PINS` carries it from v1.20's lock manifest), v1.20's `score_v1_20.py`, v1.11's judge prompt and scripts (tag `v1.11-prereg-r1`). Archived inputs at their SHA-256 (§15 table): `units_v1_11.csv` `1243e8e1…08b8`, `unit_outcomes_v1_20.csv` `710bcc1b…0950`, `judge_outputs_frozen_v1_11.json` `8f81b23b…1238`, v1.15's `units_v1_15.csv` `2fb080fb…e1ce`, `judge_raw_v1_15.jsonl` `926ed9b0…b01a`, `judge_outputs_frozen_v1_15.json` `637b8c1d…e197`; v1.21's t5 files at the SHA-256 v1.21's Stage J records. A mismatch halts.
- **PG1 (TONE reproduction).** TONE at t4 and t5, recomputed by this study's scorer under v1.21's own conventions (locked coder, v1.10's rounding, J1, v1.21's records), equals v1.21's published TONE_t4 and TONE_t5 for every rated unit (absolute difference at most 1e-9, same rated sets), and ρ_w(TONE_t4, TONE_t5) equals v1.21's H4 statistic, with v1.21's seeds reproducing its two p values exactly. Under choice 3 it runs after v1.21's Stage C and before any v1.32 statistic, and it also checks TONE at t1 to t3 under the locked coder against v1.21's `exploratory_t1_t3_v1_21.json`; under the fallback it's a lock condition.
- **PG2 (matcher).** The corrected re-coding reproduces v0.45's pre-specified re-codings cell for cell at t4 (`osf/v45/sensitivity/t4_SQ/coded/`) and t5 (`osf/v45/sensitivity/out/coded_t5/`), both at `v0.45-scored` (`f6827c7`); at t1 and t3 it changes exactly the erratum's cells (1 and 2) and no other; at t2 it changes none. Run after the lock and before any v1.32 statistic, as an ex ante DEVIATIONS entry (review R45: mention codes only; the outcome can only be a pass, a fix that re-applies §2's rule as written, or VOID).
- **PG3 (questions).** The six question texts per category are identical, byte for byte, at t1, t2, t3, t4 and t5. Run Sat 2026-12-05 (question texts only): **PASS** (`anchor/pg3_v1_32.json`).
- **PG4 (legacy inputs).** v1.20's published S statistics for H4 (0.7345, n 53) and H6 (0.7431, n 52) are reproduced from `unit_outcomes_v1_20.csv` with v1.11's code, after the lock and before any v1.32 statistic.
- **PG5 (records).** The re-coded tables, the U0-add record and the frozen judge record each name the SHA-256 of the files they were built from.

A failed gate stops scoring; the fix is logged in `anchor/DEVIATIONS.md` first and may only re-apply a rule as written (§13).

## 9. Predictions (before any TONE value exists)

Low confidence throughout; none is a band. **H20_Retest_Legacy** leans CONFIRMED (S held from t1 to t2 at ρ 0.7345, and TONE keeps the same unit judgements, though v1.21's prediction P2 expects TONE's retest to be lower than S's). **H20_Gen** leans MARGINAL: v0.42 found that Presence carried over the same change at 0.828 while φ carried over at 0.310, and how warmly a model writes about one brand next to another is a matter of writing style, which changes more between generations than which brands are named. **H20_Change_Naming** leans CONFIRMED (TONE is rival-adjusted). **H20_Gen_J2** follows H20_Gen. **MC_JudgeRun** leans toward no flag (v1.20's judges agreed at α 0.8735 within one run). These leans used v1.20's S aggregates and v0.42's generation results (§12).

## 10. Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study re-analyses measurements against brand registries fixed in earlier phases (v0.19–v0.23); it performs no new brand selection, and each registry carries its source-phase conflict-of-interest handling forward unchanged. Three items of record apply. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands: Harman International (audio systems), Samsung SDI (battery cells), and Samsung Display (infotainment). The source phase characterized them as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B). In the audiophile-headphones registry, AKG was substituted with Denon before the v0.19 pre-registration lock because AKG's parent, Harman International, is a Samsung subsidiary. Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. A screen of the 112 registry units, recorded in v0.62 DEVIATIONS Entry 0, Part F (November 11, 2026), found agency work for five registry brands by Cheil Worldwide, a Samsung affiliate, or by Iris, the Cheil-owned agency: Chevrolet (Cheil Worldwide, a spot for GM Korea, 2017), BMW (Iris, consumer PR for BMW Group in the UK, 2018), Bentley (Iris, experiential agency of record for Bentley Motors in the Americas, 2021), Jack Daniel's (Iris, UK digital agency, 2022, later replaced) and Eucerin (Iris with Cheil Brazil, Cheil Chile and Cheil UAE, lead search partners for Beiersdorf's skincare brands in Latin America, Brazil and MENAT, 2024). These are agency relationships, not ownership. The same screen found two automotive supply relationships beyond the v0.22 record, handled like the v0.22 supply relationships (disclosed, non-competitive, no restriction on registry composition): Samsung Electronics' $16.5 billion contract to supply semiconductors to Tesla (2025 to 2033) and Samsung SDI's seven-year battery supply agreement with Hyundai Motor Co. (2023). Agency accounts change and are not fully public, so this screen is not exhaustive. Acquisition, coding, and scoring are fully automated against the locked registries; this pre-registration is locked and deposited before any v1.32 call or statistic; and the author's affiliation played no role in registry construction, acquisition, scoring, or the resulting verdicts. Samsung Electronics had no role in the design, conduct, analysis, or reporting of this work.

(Text of v1.26 §10 at tag `v1.26-prereg-r1`, which is the v0.41 declaration sent to SSRN on Dec 3 with v1.26's study-specific changes, copied word for word at r0 by `prereg/copy_coi_v1_32.py` and carried unchanged into r1; the script prints the SHA-256 of the copied paragraph and of this one into `prereg/coi_copy_v1_32.json`. **Changes from v1.26 §10, each listed:** (1) "This study re-acquires measurements" reads "This study re-analyses measurements", because this study collects no answers; (2) "this pre-registration is locked and deposited before any v1.26 call" reads "this pre-registration is locked and deposited before any v1.32 call or statistic"; no other word of the paragraph changes. (3) Nothing is added for brands outside the five omnibus registries, because none is in this study. (4) This note replaces v1.26's note, which spoke of situation sentences. Denon and the five agency-tie brands stay in every analysis; every test is also reported without them (sensitivity S-COI, §7) and without Denon alone (SD). Brands outside the registries are not scored.)

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects.

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.

## 11. Design rules for outcome-study pre-registrations (checklist)

This study measures the stability of a score across a change of models and has no outcome, so most of the seven rules don't bite. Each row points to the line that shows it.

| Rule | Status | Where |
|---|---|---|
| 1. Outcome rates by band | Not applicable: no outcome and no bands; the study compares brand orders | §4 |
| 2. The shape, written in advance | Not applicable: no groups, lookback or holding period; the comparisons, their order and every verdict sentence are fixed in advance | §4.1, §4.3 |
| 3. Pooled and within category | Met in part: every test is a within-category statistic pooled over categories (ρ_w), with per-category values and a leave-one-category-out range beside it | §2, §7 |
| 4. Each brand once | Met: each unit enters each test once; no size weighting | §2 |
| 5. Data as it stood | Met: archived replies, unit tables and coded records fixed by SHA-256 and never edited; the added windows' replies saved as returned | §2, §3.3, §8 |
| 6. Stability before fit | Met: no threshold, floor or transformation is tuned on data; the bands are v1.26's and v1.21's, fixed before any TONE value exists; the retests are the in-study stability measures | §3.1, §4.2, §5 |
| 7. A baseline for reversion | Not applicable: no test starts from a ranked group; the analogous control is the retest benchmark ρ_B | §3.1 |

## 12. Record of what has been seen

**Read as text** (Thu 2026-12-03, 16:46 to 17:01 CST; Sat 2026-12-05 from 08:48 CST): lane C7's `c7-summary.md` and `PICK.txt` (Dec 3 and its Dec 5 update), the PICK files of lanes C4, C5 and C6 and the summaries of lanes C3b, C4, C5 and C6; the Full study list export of Nov 30 (rows #14 to #28; lane C4's copy `fsl_nov30.txt`, SHA-256 `2814197a…c8a3`, the same file as lane C6's `panel_export_nov30_tab2.txt`) and two lines of the control panel export of Nov 30 found by searching for "model version", "typolog" and "classifiers"; the pre-registrations of v1.21 (locked, whole), v1.26 (locked, whole), v1.31 draft r0 (header to §2, §4 to §5, and §7 to §15; r1 and r2 not read), v0.42 (header, §1, §2.2, §2.4 and lines naming its H_Gen tests), v1.11 (lines on waves, U0, conventions and H4), v1.13 (§8, line 143), the first 3,000 and 2,000 characters of the v1.23 and v1.24 drafts and one line of v1.23 found by searching for the Paper B rule; v1.26's DEVIATIONS at its tag; the v0.42 erratum of Nov 25 (first 5,000 characters); the AIAS 2.0 erratum of Nov 30 (lines 15 to 17) and row 7 of the corrections log of Nov 30; the start of v1.21's DEVIATIONS Entry 2; the names of functions and constants in v1.21's scorer, its `Comps`, `cat_values`, `wave_values`, `ptest`, `retest` and `stability_verdict` code, and the `_rank_avg`, `within_ranks` and `pooled_within_rho` lines of v1.10's scorer; v1.26 §10 at its tag and lane C7's `copy_coi_v126.py`; on Sat Dec 5, review R45 of r0 (whole).

**Read as data, structure only.** Column names of `units_v1_11.csv` and `unit_outcomes_v1_20.csv`; top-level keys of `u0_v1_11.json`. In `units_v1_11.csv` and v1.15's `units_v1_15.csv`, only the columns block, set, wave, category, brand, model, run_idx, answer_id, judged, j2 and selfcon, to count per wave and category the answers with a window, windows, judged windows, answers with at least two judged windows, brands named, projected rated units, models and runs, and the overlaps of §5 (scripts `struct_counts.py` and `struct_overlap.py`, logs `struct_t1t3.log`, `struct_t4.log`, `struct_overlap.log` in the lane scratch folder `r1203_ctl_C10/`; the temporary copy of `units_v1_15.csv` made there was deleted after counting). The text, question and every judge column were never read. `flips_t5_SQ.json` at `v0.45-scored`: its keys and the counts `n_cells_differ`, `by_direction`, `by_cell` and `answers_with_U2019_or_U2018` (mention flips, no valence). On Sat Dec 5, the `started_utc` and `finished_utc` fields of `t4_raw.jsonl` (990 rows, all 2026-11-11) and `t5_raw.jsonl` (876 rows, all 2026-12-03), counted by day, and the commit times of the tags `v0.41-acquisition-locked`, `v0.42-acquisition-locked` and `v0.45-acquisition-locked`. An attempt to count the judge-run days in the two frozen judge records found no record list at the top level and stopped there, with nothing printed; the judge-run days of §0 are review R45's read. SHA-256 of the archived inputs (§8, §15) and the commits of the tags cited. Branch and file listings of v1.21's branches: no U0, judge or Stage J output of v1.21 exists on `sentiment-redesign`, `v1.21-u0` or `rehearsal-v1.21` (checked Dec 3, 16:58 CST, and Dec 5, 08:49 CST; newest commits Nov 24 and Nov 30).

**Known from published or circulated aggregates** (not computed here): v1.20's S statistics at t1 to t3 (as v1.21 §0.1 quotes them); v0.42's H_Gen_Presence and H_Gen_Phi with their corrected values (erratum); a lane summary's report of v0.45's t5 Presence results (lane C6, Dec 3; Presence only). §9's leans used the first two. **v1.26** was collected and scored on the morning of Sat 2026-12-05 (commit `400495f` on `coverage-wording-prereg`, committed 08:18:20 CST); its outputs exist and were not opened (Coverage only; this study doesn't use them). **v1.31** is at r2 on `sentiment-priming-prereg` (`e680902`, committed Dec 5, 08:54:16 CST; r1 was `cebae98`); neither was read. **Review R45** read header fields, key names, request-side hashes, model ids, timestamps and reserved costs of the judge files, the columns block, wave, run_idx, judged and j2 of the unit tables, and timestamp fields of the t4 and t5 raw answers, and no judge reply, valence, S, TONE or v1.26 output (its blinding statement).

**Read for r1b** (Sat Dec 5, from 09:20 CST): review R45's recheck section; the Phase B `prompt` fields of the v0.42 and v0.45 probe files and the `question` column of the F rows of the two unit tables (question texts, for PG3); the refs on origin matching `v1.32*` (tags) and `*1.32*`, `*1_32*`, `*version-prereg*` (heads), none found; the public vendor pages of both judges.

**Synthetic only.** The kit's tests, its dry run (`dryrun/dry_run_v1_32.json`) and the precision simulation's smoke run use synthetic rows only; their numbers are about the code, never about the data.

**Not read or computed:** any judge reply, valence, S, TONE, contrast, Presence or Consistency value per unit at any wave; any answer or window text; any v1.21 output (none exists); any v1.26 output; any t5 answer.

**Rule for what is seen before the lock** (§3.4). Under choice 3 the lock precedes every TONE value, and DEVIATIONS Entry 0 records that. Under the fallback, Entry 0 records which v1.21 outputs exist at the lock, who opened which, and the coordinator's record that no correlation of TONE between two waves other than v1.21's H4 was computed or opened; without that record, every hypothesis of this study is reported as exploratory (§4.3).

**Limitations carried by this record.** (1) t1 to t3 were seen as S, from the same valences, and v1.21 used TONE on them as a description only (§3.2). (2) The judge-run difference of §3.2 can be measured on a sample (MC_JudgeRun) but not removed. (3) The 97 t4 windows the cap removed have no judgement and stay missing. (4) One change of models, one market, search off, about 50 brands.

## 13. DEVIATIONS policy, change log and lock procedure

**DEVIATIONS policy** (v1.21 §14 and v1.26, unchanged in substance). `anchor/DEVIATIONS.md` opens with **Entry 0 (ex ante, before the lock)**: what was read before this draft (§12), the conflict-of-interest handling (§10), the lock timing chosen (choice 3 or the fallback) and the state of v1.21's outputs at the lock, and the PG2 and PG3 results. A draft of Entry 0 is in `anchor/DEVIATIONS.md`; it's dated and completed at the lock, with review R45's eight items (its Part F). **Entry 1** records the lock. After the lock:

- every change gets a dated entry (id; date and time read from the clock; ex ante or ex post; what; why; effect on inference), written **before** the step it changes;
- a frozen-input hash mismatch halts; a code fix may only re-apply a rule as written, with results before and after the fix in the entry;
- the measure (TONE), the waves, judges, judge parameters, extraction rule, matcher rule (§2), tie rule (§2), benchmark, bands, floors, seeds and hypotheses don't change;
- a judge replacement, a window move or a price change is an entry before the first affected call;
- anything added after the lock is exploratory and labelled so, and never changes a verdict;
- FALSIFIED, UNDETERMINED, NOT RUN and VOID are published with the prominence of a pass;
- the locked text never changes; a correction found later is a dated note beside it and a corrections-log row the same day.

**Change log.**

- **2026-12-03 and 2026-12-05, r0** (lane C10 of the control chat; Thu Dec 3 from 16:46 CST, paused at 17:01 CST by the coordinator, resumed Sat Dec 5 at 08:48 CST). Drafted from v1.26's structure on v1.21's measure. Written: this file, `anchor/DEVIATIONS.md` (Entry 0 draft), `prereg/copy_coi_v1_32.py` with `coi_copy_v1_32.json`, `prereg/cost_v1_32.py` with `cost_v1_32.json`, `scripts/score_v1_32.py` (stub: verdict rules, benchmark, tie step) with `scripts/tests/test_v1_32.py` (synthetic data only). No paid call; no tag; no push; no OSF deposit; nothing computed on any judgement or score.

- **2026-12-05, r1** (lane C10, from 09:05 CST, after review R45). Every blocking item, the should-fix items and the nits are applied as `CHANGES_r0_to_r1.md` maps them: the FALSIFIED path and the guard (B1), the judge runs (B2), the precision criterion and the simulation's scenarios (B3), the blinding wording and Entry 0 (B4), the cap (B5), the kit (B6), t5's and t4's dates (S1). r0 unchanged. No paid call; no tag; no push; nothing computed on any judgement or score.

- **2026-12-05, r1b** (lane C10, from 09:20 CST, after review R45's recheck and Pablo's approval of choice 3 at 9:08 am CT). R1: §5 names the simulation's settings and reports leg medians and unit counts. R2: one judge-run offset vector per run, unscaled. R3: the simulation runs on the real answer structure (structural columns only). PG3 run (PASS); PG2 moved after the lock as an ex ante entry (§8, §14.1, Entry 0); origin number check, vendor pages, draft lock manifest; the full simulation started. r0 and r1 unchanged. No paid call; nothing computed on any judgement or score.

- **2026-12-05, lock (r1)** (lane C10, from 11:46 CST, on the coordinator's order after the simulation finished). This file is draft r1b's text with only these changes: the status lines (subtitle, header, §0 Status row), the simulation's result in §5, the closing note on §14.1's list, this entry and §15's file list. No hypothesis, band, floor, seed, cap, sample rule, verdict sentence or Declaration changes. Authority: Pablo, Sat 2026-12-05, 9:08 am CT ("Ok"), on "v1.32: lock before Stage J if r1 passes the recheck"; review R45's recheck found r1 lockable as r1b. Then Entry 0 completed (Part H) and Entry 1 written, `prereg/LOCK_MANIFEST_v1_32.sha256` written last and verified, lock commit. Tag `v1.32-prereg-r1` and push by the runner before Sun 2026-12-06, 11:00 pm CT; OSF deposit by the control chat before any v1.32 call or statistic.

**Lock procedure.** When the items of §14.1 are closed: on Pablo's ok through the control chat (explicit for choice 3), or, under the fallback, his ok or 24 hours after the final draft reaches him if he says nothing, whichever comes first: write `prereg/LOCK_MANIFEST_v1_32.sha256` (this file, cost and COI files, simulation and dry-run records, PG2 and PG3 records, re-coding, U0-add, judge and scoring scripts, tests, and every imported file they read); commit; tag `v1.32-prereg-r1`; push; deposit `prereg/` and `anchor/` at OSF and verify their SHA-256; record the anchor; only then any v1.32 call or statistic.

## 14. Before the lock: open items and open questions

### 14.1 Open items

**Done by r1b's commit (Sat 2026-12-05).** The kit of r1 (scorer, 20 synthetic tests, dry run). **PG3: PASS** (`prereg/pg3_v1_32.py`, record `anchor/pg3_v1_32.json`): in every category the six question texts are the same at t1, t2, t3 and t4 in the unit tables and at t4 and t5 as sent (the probe files of v0.42 and v0.45, both SHA-256 `7aa246ee1b28a9bf4f55b8a5c124f099a75bb4ca029c0e42bf2ba1459c6323aa`). **Number on origin:** `git ls-remote --tags origin 'v1.32*'` and `git ls-remote --heads origin '*1.32*' '*1_32*' '*version-prereg*'` returned nothing (Sat Dec 5, 09:22 CST). **Vendor pages** for both judges (`prereg/model_verification_v1_32.json`, read about 09:23 CST): J1 `claude-opus-5-5` Active, retirement not sooner than September 22, 2027, batch US$2 / US$10 per million tokens; J2 `gpt-6.1-sol` with no deprecation or shutdown date, batch at 50% of US$2 / US$10; no change from v1.15's record. **Draft lock manifest** (`prereg/LOCK_MANIFEST_v1_32_DRAFT.sha256`, by `prereg/write_lock_manifest_v1_32.py --draft`). **The full simulation** is running (§5).

**Before the lock (no exception; closed at the lock: items 1 and 2 in Entry 0, Part H, and item 3 up to the lock commit, with the tag, push and OSF anchor to follow by the runner and the control chat):**

1. The full simulation finished, A1 to A3 read, and the file's SHA-256 written into Entry 0 (Part F, item 6). If A1 to A3 fail, H20_Gen is UNDETERMINED by design (§5) and the lock goes ahead with that rule.
2. Entry 0 completed: the coordinator's attestation (Part F, item 1), the state of v1.21's files (item 3), the lock time against v1.21's first judge-batch submission (item 7), and the judge-run days re-read (item 8).
3. Number re-check on origin; the final manifest (`write_lock_manifest_v1_32.py`, which refuses until the precision file is complete); commit; tag `v1.32-prereg-r1`; push, all before Sun 2026-12-06, 11:00 pm CT; the OSF anchor before any v1.32 call or statistic.

**After the lock, each as an ex ante DEVIATIONS entry written before it runs** (review R45's list; none reads a judgement before the lock or leaves a choice a result could steer): the loaders (tested on synthetic fixtures only, and bound by PG1 and PG4); the re-coding with PG2 and the check of the erratum's t1 and t3 cells (mention codes only; the outcome is a pass, a fix that re-applies §2's rule, or VOID); S-CAP5's selection rule (a sensitivity); U0-add, the judge fork and the 60-window re-judge check (inside the batch, with §3.3's fixed sample rule).

### 14.2 Open questions for Pablo (default in bold, from review R45's answers; silence = the default)

| # | Question | Default | Alternative |
|---|---|---|---|
| Q1 | Study number | **v1.32** | none proposed (C11 has v1.33) |
| Q2 | Run condition | **only if v1.21's gate is PASS, with the selection on ρ_N stated (§3.1) and sized (§5)** | run after MARGINAL as a description (no component claim); or close #20 now |
| Q3 | Lock timing | **Decided: lock before v1.21's Stage J writes any TONE value** (Pablo, Sat 2026-12-05, 9:08 am CT: "Ok", conditional on review R45's recheck, which found r1b lockable); tagged and pushed before Sun Dec 6, 11:00 pm CT; run only after PASS | (the fallback of §3.4 applies only if the lock can't be made in time) |
| Q4 | Benchmark | **√(ρ_L · ρ_N), with S-SPLIT beside it and the judge-run layout disclosed** | ρ_N alone (v1.26's form) or ρ_L alone, both kept as sensitivities either way |
| Q5 | Bands | **0.10, 0.25 and the 0.30 floor, with v1.21 H4's two nulls; a chance-level ρ_G within 0.25 of the benchmark reads UNDETERMINED** | v0.42's absolute bar for Presence (ρ_G ≥ 0.70) |
| Q6 | The judge batch | **yes: the 65 added windows plus the 60-window judge-run check, planning $0.61, cap $15, pause $12** | no batch, $0: TONE equals S-APOS's, the correction reaches only n_named, and the judge runs go unmeasured |
| Q7 | t5 windows shared with v1.31 | **each study judges its own copy** | share a frozen record, J1 only, with its SHA-256 pinned before scoring |
| Q8 | Batch window | **Wed Dec 9 to Fri Dec 18, v1.32's batch before v1.31's collection; fallback Jan 4 to 8** | none proposed |
| Q9 | Packaging | **its own pre-registration** | one Sentiment Paper B bundle with v1.23, v1.24 and rows #19 and #24 |

## 15. Files (branch `sentiment-version-prereg`)

At the lock, under `osf/methodology/v1_32/`: `prereg/PRE_REGISTRATION_v1_32.md` (this file, locked); `prereg/LOCK_MANIFEST_v1_32.sha256`; `prereg/PRE_REGISTRATION_v1_32_DRAFT_r1b.md` (draft r1b, unchanged); drafts r0 and r1 and their change maps (`CHANGES_r0_to_r1.md`, `CHANGES_r1_to_r1b.md`), unchanged; `prereg/copy_coi_v1_32.py` and `prereg/coi_copy_v1_32.json` (§10); `prereg/cost_v1_32.py` and `prereg/cost_v1_32.json` (§6); `prereg/pg3_v1_32.py` and `anchor/pg3_v1_32.json` (PG3); `prereg/model_verification_v1_32.json` (vendor pages); `prereg/write_lock_manifest_v1_32.py` and `prereg/LOCK_MANIFEST_v1_32_DRAFT.sha256`; `anchor/DEVIATIONS.md` (Entry 0 draft); `scripts/score_v1_32.py`; `scripts/dryrun_v1_32.py` and `dryrun/dry_run_v1_32.json`; `scripts/simulate_precision_v1_32.py` with its output `dryrun/precision_v1_32.json` and log `dryrun/precision_v1_32.log` (finished 2026-12-05 17:32:26 UTC); `scripts/tests/test_v1_32.py` (20 tests, synthetic data only). The manifest lists every file under `osf/methodology/v1_32/` except caches, the log and the manifests themselves (the log's SHA-256 is in Entry 0, Part H), plus the imported scorers and v1.20's config. Run every script from the repository root.

**Archived inputs (read at scoring; SHA-256 pinned now):**

| File | Where | SHA-256 |
|---|---|---|
| `osf/methodology/v1_11/prereg/units_v1_11.csv` | this branch (from v1.11's lock) | `1243e8e15e2dc6afc894197de9819d149d934e3883bc9f504e8fdfbbbb9c08b8` |
| `osf/methodology/v1_11/outputs/judge_outputs_frozen_v1_11.json` | this branch | `8f81b23b997694aef43cc0007ec8989285c283562049f37e506535bac81a1238` |
| `osf/methodology/v1_20/outputs/unit_outcomes_v1_20.csv` | this branch | `710bcc1bea06c5175928c6f21bddfa1e9f36e6c800cd591ec23e42cb76bb0950` |
| `osf/methodology/v1_20/outputs/v1_20_verdicts.json` | this branch | `042ea8435c98e0579b29aa527568cf7078b503d686b8dd8254122fa523fc7ed6` |
| `osf/methodology/v1_15/prereg/units_v1_15.csv` | branch `v1.15` (`e50a8d1`), git blob `623110ee` | `2fb080fb982256265657244938a0c9c3e2eda09115f20ea3394b1b03bfa6e1ce` |
| `osf/methodology/v1_15/outputs/judge_outputs_frozen_v1_15.json` | branch `v1.15`, git blob `1a54429b` | `637b8c1d62d7df6c051c5db232360cbf9b00eba53b6c2cc21fa5d4434558e197` |
| `osf/methodology/v1_15/data/judge_raw_v1_15.jsonl` | branch `v1.15`, git blob `8a6393cd` | `926ed9b0505608a273a089d6395fc63b4d235f142247b00718191c4f9a9db01a` |
| v1.21's t5 unit table, U0 record and frozen judge record | v1.21's Stage J input (not yet written) | pinned from v1.21's own records when they exist |
