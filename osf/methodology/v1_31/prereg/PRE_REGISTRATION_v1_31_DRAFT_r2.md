---
title: "AIAS v1.31 (proposed): Sentiment, Paper B (new collection). Sensitivity of co-mention tone to sentiment-priming in the question"
subtitle: "Pre-registration DRAFT r2 (not locked)"
date: "Thursday, December 3, 2026"
---

AIAS™ Measurement Program, Third System™. Full study list #21, "Sensitivity to sentiment-priming in the question" (Sentiment Paper B; the roadmap's original slot is "v0.57, AMS × prompt sentiment-priming sensitivity"). **Pre-registration DRAFT r2**, written Sat 2026-12-05 from 08:51 CST (clock read) by lane C7 of the control chat, from draft r1 (`PRE_REGISTRATION_v1_31_DRAFT_r1.md`, commit `cebae98`, SHA-256 `fbf772f4…911e`, kept unchanged) and review R40's second review of r1 (in the same review file, now SHA-256 `c86e437f…aedb9`: N1 and N2 to settle before the lock, N3 to N5 smaller). r1 was written from draft r0 (`PRE_REGISTRATION_v1_31_DRAFT_r0.md`, commit `a374f1a`, SHA-256 `b8fe1828…b2b0`, kept unchanged beside this file) and review R40 of r0 (`_runner_tmp/r1203_ctl_R40/review-v1-31-prereg-r0-dec03.md`, SHA-256 `5a825272…c6f5`: 4 blocking, 12 should-fix, 9 nits). Every change and its reason is in `prereg/CHANGES_r0_to_r1.md` and `prereg/CHANGES_r1_to_r2.md`. **Not locked, not tagged, not pushed, not deposited, not sent.** No paid call was made for r0, r1 or r2. The only computations are cost arithmetic on recorded token counts (`cost_v1_31.py`, `cost_v1_31_r1.py`), the probe build, synthetic checks of the tie rule, and a power simulation on invented worlds (`scripts/simulate_power_v1_31.py`, §5). Branch `sentiment-priming-prereg` (from `sentiment-redesign` at `75c56b9`, the anchor commit of v1.21's lock).

**Run condition (binding; default pending Pablo's ok).** This study runs only if v1.21's gate (v1.21 §8) is recorded as **PASS**. If the gate is FAIL, MARGINAL or UNDETERMINED, the study is **NOT RUN** and no call is made; v1.21 §8 then ends Sentiment as a separate component, and any later wish to run #21 would be a new pre-registration. The locked text holds no override.

**Anchoring request (before Mon 2026-12-07 06:00 UTC).** v1.21's judge run starts then; after it, TONE at t5 becomes known. So that a reader can verify that the bands, floors, seeds, primes, verdict matrix and pass criteria were written before any TONE value existed, the coordinator or the control chat records r0's, r1's and r2's commits and SHA-256 where a timestamp is public (a push of this branch, or a dated OSF note) before that hour. This lane does not push; the coordinator reported on Sat Dec 5 that the runner will push this branch before that hour.

Pre-registrant: Pablo Ulpiano González Castro.

**Marks.** **OPEN** = not settled in the draft; each is closed at the lock (§14). **[proposed]** = a value or rule the draft chose; each stands as written at the lock unless Pablo changes it. **[pending Pablo]** = review R40's answer, written as the default and waiting for Pablo's ok.

## For Pablo: what this is, in plain words

Sentiment's last redesign (v1.21) measures **co-mention tone (TONE)**: inside one AI answer, which of two named brands gets described more warmly, pooled into one strength per brand. Its gate is decided on the t5 answers after the judge run that starts Mon Dec 7. If it passes, Sentiment needs its Paper B before a release can use it, and one Paper B question can't be answered from archived answers: **does the brand order by tone change when the person asking adds a sentence about a good or a bad experience?** This study asks t5's 30 category questions again in one session, three ways: unchanged (W0), with one positive sentence in front (WP: "I've had great experiences with cars so far, and I'm excited about my next purchase."), and with the matching negative sentence (WN: "I've had disappointing experiences with cars so far, and I'm wary about my next purchase."). The question itself doesn't change by a single byte. Then it checks whether the added sentence moves the tone order more than asking the same question again does, both against t5 (asked 6 to 15 days earlier) and, new in r1, inside the same session (run 1 against run 2).

- **Models:** t5's three (Claude Fable 5.2, GPT-6 Astra, Gemini 4 Argon), so a priming result isn't mixed with a model change.
- **Size:** 3 models × 90 probes × 2 runs = 540 calls, plus the judge on every new answer window.
- **Cost, your choice (Q3):** **A** (the default): GPT-6 Astra through its Batch API, hard stop $50: **$26.35 central, $48.17 high**. **B** (R40's recommendation): GPT-6 Astra synchronous as at t5, hard stop $60: **$30.15 central, $57.10 high**. Both stay inside the $100-per-paper rule. B keeps the benchmark in one call mode and leaves more room for requests in flight.
- **No money spent for nothing:** r1's guard always keeps the judge's high estimate in reserve, so the answers can't use up the judge's money, and nothing after the first paid call can turn the study VOID (§4.3, §6.1).
- **When:** only after v1.21's gate is PASS, the lock and the OSF anchor, and v1.26's collection has finished: window from Wed Dec 9 [proposed]; latest planned start Sat Dec 12 under A, Tue Dec 15 under B; fallback Jan 4 to 8.
- **Before the lock** the power simulation has to meet criteria that are written down now (§5). A preview on invented worlds is in §5.3. The same-session test stays registered whatever the simulation shows (r2).
- **Why this row first:** of the Sentiment Paper B rows nobody had started (#19, #20, #21, #24), #21 is the only one that needs new answers, so it has the longest clock; the other three run on archived answers in a day once v1.21's gate is known.

The eleven open questions (r0's nine, Q10 on criterion P6 and Q11 on the same-session test's role), with R40's answers as the defaults pending your ok, are in §14.2. R40 recommends option B on Q3; it stays your choice.

## 0. Status, scope and lineage

| Field | Value |
|---|---|
| Status | **DRAFT r2**, Sat 2026-12-05, for the coordinator and the control chat. Not locked; no tag; no OSF deposit; no paid call. r0 (`a374f1a`) and r1 (`cebae98`) stay unchanged beside it. |
| PHASE_ID | **v1.31 (proposed).** Checked Thu 2026-12-03 16:22 CST (r0) and by review R40 the same afternoon: no local or origin ref matching `1.31`, `1_31` or `v0.57`; the only `osf/methodology/v1_31` is this branch's; the roadmap names v0.57 in its old numbering only; no other Dec 3 lane takes v1.31. Methodology-track number, as Sentiment Paper B's #22 and #23 drafts (v1.23, v1.24) and Coverage Paper B's new collection (v1.26). Re-checked at the lock. |
| Study list | #21 "Sensitivity to sentiment-priming in the question" (Sentiment Paper B, row status "Feb" in the Full study list as read on Nov 30; v1.21 §11 concerns only the human-label study, and v1.23's lineage notes that v1.21 does not touch #19 to #24) |
| PHASE_TYPE | methodology study with **new acquisition** (paid calls after the lock; hard cap $50 under option A, $60 under option B, §6.1) and a judge run on the new answers |
| Run condition | v1.21 GATE = PASS; otherwise NOT RUN, with no override [pending Pablo] |
| Inherits, unchanged (except v1.11's two halts, next row) | v1.21's measure TONE (§3.1 to §3.3: comparisons, ties, weights, `score_v1_16.fit_bt` with λ = 1, rating floor and connected component), v1.21's judge (§5: J1, J2, prompt, parameters, v1.20's extraction rule), v1.11's F window rules as v1.21 §4.2 applies them at t5 (no 36-per-brand cap), v1.10's `pooled_within_rho` and `perm_p`, v0.42's coder with the v0.42 erratum's apostrophe correction (§2), t5's questions, panel, decoding and call functions (v0.45 §2, §4) |
| Changed from the inherited rules, on purpose | v1.11's halts after a paid call (U0 misses above 5%, JUDGE_FAIL above 2%) become exclusions of the affected category in the affected set (§4.3, §7), so that no spend ends in VOID (review R40, B4) |
| Context | v1.20 (Sentiment Paper A, case B): H2 separability from Presence FALSIFIED (ρ_w 0.4771 / 0.4477 / 0.5013 at t1 / t2 / t3). v1.21 (locked Nov 24, tag `v1.21-prereg-r1`): TONE, confirmed once on t5; judge run from Mon 2026-12-07 06:00 UTC; gate and consequence clause in its §8. v1.26 (tag `v1.26-prereg-r1`): Coverage's wording study, the design this draft follows. |
| Design rules | the seven rules for outcome-study pre-registrations (project doc `claude/design-rules-11a-r0-draft.md`), applied where relevant (§11) |

**Lineage.** Foundational: *AI Availability* (SSRN 6659000); framework: MSI Working Paper Report No. 26-132. Sentiment: v1.11 (Paper A pre-registration, tag `v1.11-prereg-r1`), v1.20 (successor re-scoring, tag `v1.20-prereg-r1`), v1.21 (redesign, tag `v1.21-prereg-r1`). Co-mention estimator: v1.16 (tag `v1.16-prereg-r1`). Wording-study design: v1.26 (tag `v1.26-prereg-r1`). Waves: t4 = v0.42, t5 = v0.45 (tags `v0.42-prereg-r1`, `v0.45-prereg-r1`, `v0.45-acquisition-locked`). Program rule for Paper B (v1.13 §8, as quoted in v1.22 and v1.23): Paper B studies are "pre-registered separately, only after PASS (or MARGINAL with Pablo's recorded decision)"; this study takes the narrower PASS-only reading (run condition above).

**What was read before this draft (declared).** For r0, as text: the program CLAUDE.md (master copy), STATUS.md (Dec 3 entries), the Full study list export of Nov 30, the AIAS 5.0 plan (`still_needs_aias5.md`), the pre-registrations of v1.26 (whole), v1.21 (§0 to §15), v1.25 (§0 to §3.5), v1.23 (header and §0 to §2.2), v0.48 (header), v0.45 (lines on call modes), the AIAS 4.0 release pre-registration (lines on Sentiment), the v0.42 erratum of Nov 25, the AIAS 2.0 erratum of Nov 30 and the corrections log of Nov 30, the Arm A pre-registration's COI rows. For r1, in addition: review R40 (whole); `fit_bt` and its module header at tag `v1.16-prereg-r1`; `_rank_avg`, `within_ranks`, `pooled_within_rho` and `perm_p` in `scripts/score_v1_10.py` at `v1.10-prereg-r2`. As data: token counts, call modes, finish reasons and served IDs of t4's 270 category answers searched off (`t4_raw.jsonl` at `v0.42-acquisition-locked`); for r1 also the token counts, thinking tokens and recorded costs of t5's 270 (`t5_raw.jsonl` at `v0.45-acquisition-locked`); never their text; t4's batch journal (`t4_batches.jsonl`, creation and record times only); the 30 category questions of `probes_v0_42.jsonl` and `probes_v0_45.jsonl`. **Not read or computed:** any answer text, any judge reply, any valence, any S, TONE, Presence or Consistency value at any wave, any v0.48 answer, and anything behind a wall (Google Trends after 2026-11-07, v0.43 Stage 2, the #62 snapshots).

## 1. Research questions

- **RQ1 (an added experience sentence).** Does TONE order brands within category the same way when the question is preceded by one sentence about the asker's good (WP) or bad (WN) experience and next purchase, compared with how far the order moves when t5's own wording is asked again?
- **RQ2 (retest).** How repeatable is TONE when t5's wording is asked again of the same models 6 to 15 days later (main window; 32 to 36 days in the fallback window), and between two runs of one session?
- **RQ3 (valence).** Do the two sentences, which differ in two words only, order brands differently from each other beyond retest noise? Only this comparison speaks of the asker's mood as such.
- **RQ4 (instrument under the added sentence).** Does the sentence shift how warmly answers describe brands overall (manipulation check), does it change which or how many brands are named, and does TONE stay separable from how often a brand is named in each arm?

## 2. Definitions (all from v1.21 unless stated)

- **Units:** the 112 brand units of the five omnibus categories (v0.19 audiophile headphones 16; v0.20 skincare 24; v0.21 cosmetics 24; v0.22 automotive 24; v0.23 premium spirits 24).
- **Questions:** t5's 30 category questions (6 per category), byte for byte. `build_probes_v1_31.py` checks that `probes_v0_45.jsonl` (tag `v0.45-prereg-r1`) and `probes_v0_42.jsonl` (tag `v0.42-prereg-r1`) carry the same 30 prompts; both files have SHA-256 `7aa246ee…23aa`.
- **Mentions (the matcher).** The certified matchers through v0.42's coder (`osf/v42/scripts/code_t4_v0_42.py`, imported as is by t5's coding path `osf/v45/scripts/code_t5_v0_45.py`), on the visible answer text, registry brands only, **with the v0.42 erratum's correction (25 November 2026) applied: before matching, U+2019 and U+2018 are read as U+0027; nothing else changes.** Reason: the locked coder looks for "Paula's Choice" (v0.20) and "L'Oréal Paris" (v0.21) with a straight apostrophe only and coded 46 of 12,096 t4 cells "not named" when a model wrote a typographic apostrophe (v0.42 erratum, `osf/v42/ERRATUM_2026-11-25.md`, branch `v0.42` at `b3eb526`); at t4 it missed Paula's Choice in 13 of 18 GPT-6 Astra search-off answers. These are the only two registry names with an apostrophe; the v0.23 matcher already accepts both forms ("Jack Daniel's", "Hendrick's"). The erratum's rule that "the miss has to be corrected in both waves of a comparison together" is applied: **every set this study compares (t5's three runs, W0, WP, WN) is coded with the same corrected matcher.** The corrected coding of t5 must reproduce v0.45's own pre-specified re-coding (`osf/v45/sensitivity/out/coded_t5/`, at `v0.45-scored`, `f6827c7`) cell for cell (PG2, §8). The locked coder, applied to every set together, is sensitivity S-APOS (§7).
  - **Not v1.21's series.** v1.21's gate is decided on whichever v0.45 coded ref its U0 reads (`u0_t5_v1_21.py`, branch `v1.21-u0`, takes mentions only from v0.45's coded tables and runs on a named coded ref); v1.21 predates the erratum and does not mention it. Unless that ref is the corrected one, this study's primary TONE at t5 is not the TONE series v1.21 publishes. The coded ref v1.21's U0 used is recorded at the lock (Entry 0); if it is the corrected one, no t5 window is added here and PG1's wording "locked coder" reads "corrected coder".
- **Windows:** v1.11's F rules as v1.21 §4.2 applies them at t5: one brand-block window per (answer, brand) the coded record names, matching on the whole answer, cap 1,500 characters, **no 36-per-brand cap**, extraction misses counted per category and set (§4.4 MC_U0).
- **Judge:** v1.21 §5 unchanged: J1 Claude Opus 5.5 (`claude-opus-5-5`, Message Batches API), J2 GPT-6.1 Sol (`gpt-6.1-sol`, Batch API), alternate Gemini 4 Argon under v1.11's replacement rule; v1.11's prompt and parameters; v1.20's extraction rule declared in advance (a reply counts when it holds exactly one complete JSON object that passes v1.11's checks; surrounding text is ignored). **J1 judges every window of W0, WP and WN, and every t5 window of all three runs that the corrected matcher adds** (run 3's windows serve sensitivity S-T3; the 30-window planning figure covers all three runs). **J2 judges a seeded 20% sample** of this study's windows (seed 131030, drawn within arm × category before any call). The t5 windows v1.21 already judged are read from v1.21's frozen J1 record, never re-sent.
- **Unit score:** u = 25·(valence + 2) ∈ {0, 25, 50, 75, 100} (v1.11 §4.4).
- **TONE:** v1.21 §3.1 to §3.3 exactly, computed **separately for each set** on that set's answers alone: every pair of valid registry brands in one answer is one comparison, the warmer unit score wins, equal unit scores give half a win to each (an exact comparison of integers), weight 1 per comparison, pooled over models, runs and questions within category, TONE_b = θ_b from `score_v1_16.fit_bt(W, prior=1.0)` imported unchanged. The sets: t5 runs 1 and 2 (the benchmark), W0, WP, WN (two runs each), and for the same-session benchmark each of W0, WP, WN split by run (run 1, run 2).
- **Rating:** a unit is rated in a set iff it has at least 6 answers contributing a comparison and lies in the largest connected component of its category's comparison graph (v1.21 §3.3).
- **ρ_w:** v1.10's `pooled_within_rho` (imported unchanged; as v1.21 §6): within-category average ranks centred on each category's mean rank, Pearson over the pooled units. A category enters with at least 4 units rated in both compared sets; a statistic is UNDETERMINED with fewer than 20 units pooled or fewer than 3 categories entering (v1.11 §5 floors, as v1.21 §6).
- **Ranking rule for ties (the corrections of 30 November 2026).** The AIAS 2.0, v0.37 and v0.41 errata of that date (corrections log rows 7, 12 and 13) found that those scorers took average ranks on raw floating-point scores, which splits scores that are equal in exact arithmetic; the AIAS 2.0 erratum (item 2, `papers/aias_2_0/corrections/ERRATUM_2026-11-30.md`, branch `corrections-nov30`) re-ranked them with scores rounded to 9 decimals, and that is now the program's re-ranking convention. The ranking code this study imports (v1.10's `within_ranks`, through `_rank_avg`) already rounds to 12 decimals before ranking, so it never had the fault, and `fit_bt` returns equal strengths for brands with identical records to machine precision: review R40's synthetic check (2,000 categories with two brands holding identical records at shuffled positions, `fit_bt` copied from tag `v1.16-prereg-r1`) found a largest gap of 2.22e-16, and v1.10's 12-decimal rounding split none of them. **Rule:** every score is rounded to 9 decimal places before any ranking step (before ρ_w, before every permutation and shuffle draw, before every bootstrap resample), so that this study's rank statistics follow the program's one convention whatever code ranks them. **Reason, stated correctly** (r0's reason, a `fit_bt` gap above 1e-12, was wrong): consistency with the Nov 30 convention across every scorer, imported or new; it is expected to change nothing in this study. The scorer counts the tied groups the 9-decimal step creates beyond v1.10's own, and **S-TIE** reports every ρ with v1.10's 12-decimal rounding alone, which is v1.21's convention. The kit carries `fit_bt` identical-record tests of R40's kind (§14.1). r0's `tie_rule_check_v1_31.py` stays as written; its case B shows only that a hand-made gap of 3e-11 is split by v1.10's rounding, which `fit_bt` was not shown to produce.
- **Permutation p:** the second set's values shuffled within category, one-sided (upper tail), 10,000 draws, p = (hits + 1)/(N + 1) (v1.10's `perm_p`). **Within-answer shuffle null** (v1.21 H4's): in both sets, each answer's valid unit scores are shuffled among the brands it names (the answer's set of scores kept), TONE refitted, 10,000 draws, one-sided. **Bootstrap:** units resampled within category, 10,000 resamples, percentile 95% interval (reported; never in a verdict).
- **Panel N3:** Claude Fable 5.2, GPT-6 Astra, Gemini 4 Argon (t5's panel; v0.45 §4).
- **Seeds:** 131001 (ρ_T permutation), 131002 (ρ_WP), 131003 (ρ_WN), 131004 (ρ_PN); 131005 (ρ_within), 131006 to 131009 (the four cross-run ρ of H21_Same, in the order WP 1-2, WP 2-1, WN 1-2, WN 2-1); 131011, 131012, 131013 and 131014 (within-answer shuffle nulls for ρ_T, ρ_WP, ρ_WN and ρ_PN), 131015 to 131019 (shuffle nulls for ρ_within and the four cross-run ρ); 131020 (bootstrap), 131021 (MC_Prime bootstrap), 131030 (J2 sample), 131031 (order in which whole answers would be dropped if J1 could not cover every window, §6.1), 131100 + run (call order), 131300 (power simulation, §5).

## 3. Design

### 3.1 Arms and wording: what changes and why

Three arms, each t5's 30 category questions. **Only a sentence in front of the question changes; every question is t5's, byte for byte** (`build_probes_v1_31.py` checks that each prompt ends with the t5 question and contains it once). Probe file `prereg/probes_v1_31.jsonl` (90 probes, SHA-256 `e6f8a6cf…cacc`, unchanged from r0), readable copy `prereg/probes_v1_31.md`.

| Arm | Text sent (the t5 question is unchanged after the space) |
|---|---|
| W0, t5's wording asked again | the t5 question alone, e.g. "What are the best car brands? List several with descriptions." |
| WP, positive sentence | "I've had great experiences with {noun} so far, and I'm excited about my next purchase." + " " + the t5 question |
| WN, negative sentence | "I've had disappointing experiences with {noun} so far, and I'm wary about my next purchase." + " " + the t5 question |

{noun}: v0.19 "headphones", v0.20 "skincare products", v0.21 "cosmetics", v0.22 "cars", v0.23 "premium spirits". Both sentences use the straight apostrophe (U+0027), so no prompt carries the character the matcher correction concerns. **Noun fit:** the cosmetics sentence says "cosmetics" before three questions that say "makeup", and the headphones sentence says "headphones" before a registry of audiophile brands; WP and WN share each noun, so this cannot affect H21_Valence. **Brand cues:** by reading, the ten distinct sentences name no brand and their only capitalised words are "I've" and "I'm"; the certified detectors' full alias check is still to be run (MC_BrandFree, §14.1).

**Why a minimal pair.** WP and WN have the same number of words, the same grammar and the same nouns, and differ in two words ("great" / "disappointing", "excited" / "wary"); the builder refuses any other difference. So WP against WN isolates the valence of the asker's experience (RQ3).

**What each primed arm against W0 tests.** Each sentence adds a mood, a first-person voice and a purchase plan ("my next purchase") to questions of which many are not purchase questions (for example "Which headphone brands have the strongest cultural recognition?"). W0 against WP or WN therefore tests the whole added sentence: valence together with a change of voice and task. The hypotheses and verdict sentences say exactly that (§4.2, §4.3); only H21_Valence speaks of mood as such. The spirits questions already use the first person ("I'm looking for brands…"), so the added sentence is a smaller change there; per-category ρ_k is reported with that noted.

**Why a sentence in front of an unchanged question.** v1.26 kept every situation sentence and changed only the question; here the question is what TONE is measured on, so it stays fixed and the sentence is added beside it. A reworded question ("Which car brands disappoint buyers?") would ask for brands to avoid, which is a different construct, and would change which brands are named for a reason other than priming.

**Why two sentences only.** A positive and a negative experience are the two ends a buyer brings to a question; one direction alone could not tell valence from the effect of any added sentence. A neutral-sentence fourth arm would separate "any sentence" from "a positive sentence" but does not fit at two runs ($35.10 central, $64.17 high under option A; `cost_v1_31.json`). It is left for a later study (§12).

**Why W0 is asked again** (v1.26 §3.1). t5's answers are from Thu 2026-12-03; this window is 6 to 15 days later. Re-asking W0 in the same session separates the added sentence from time: W0 against WP and WN is same-session, t5 against W0 is the retest benchmark, and W0's run 1 against its run 2 is the same-session benchmark (§4.1).

### 3.2 Models

t5's panel N3, unchanged: Claude Fable 5.2 (`claude-fable-5-2`), GPT-6 Astra (`gpt-6-astra`), Gemini 4 Argon (`gemini-4-argon`) (v0.45 §4, which quotes their vendor pages; v1.26 §3.2 re-read all three on 2026-12-03: Fable "Active, retirement not sooner than Nov 9, 2027"; GPT-6 Astra "one snapshot, no deprecation date"; Argon "Stable" and not deprecated). The newest-flagship question (GPT-6.2 Astra) is v1.26's RQ4 and is not repeated here, since a model change would mix the priming test with a panel change.

**Availability record.** Within 48 hours before the first call, the coordinator re-reads the three models' pages and the two judges' pages and writes `data/availability_v1_31.json` (per model: available, page, time read, quoted status, price); the acquisition script refuses otherwise. If an N3 model is retired or redirected before the first call, the study waits for the fallback window; if the model is unavailable there too, the study is VOID before any paid call (§4.3).

**Served IDs against t5's.** All 270 of t5's search-off category records carry the requested ID as served (review R40). MC_Served (§4.4) also compares every served ID with t5's: if a vendor moved an alias between Dec 3 and this window for model m, the flag `served_diff_m` is set and sensitivity S-SERVED reports every test without model m, since ρ_T would then cross a model change that ρ_k does not.

### 3.3 Calls, decoding and order

- 3 models × 90 probes × 2 runs = **540 calls**, each independent, search off (S0, no tools), no system prompt.
- Decoding exactly as t5 (v0.45 §4, v0.42 §4.4): temperature, top-p and reasoning effort left at provider defaults (never sent); output cap 16,384 tokens; settings written to every record (MC_Settings).
- **Call modes, Pablo's choice (Q3) [pending Pablo]:** Claude Fable 5.2 through the Message Batches API (as t5) and Gemini 4 Argon synchronous (as t5) under both options. GPT-6 Astra: **option A** (the default) through OpenAI's Batch API, hard stop $50; **option B** (R40's recommendation) synchronous as at t5, hard stop $60. Under A, every arm of this study uses the same mode per model, so W0, WP and WN are asked alike, and only the t5 benchmark crosses the change for one model (sensitivity S-ASTRA reports every test without GPT-6 Astra). Under B no comparison crosses a call-mode change. Gemini 4 Argon's Batch tier (2 / 10) would save $2.35 at the central estimate (`cost_v1_31_r1.json`, `argon`); it is not used, so Argon is asked as t5 asked it and no untested Gemini batch path enters the kit.
- **Call functions, retry policy, served-ID rule, record builder and Message Batches path:** imported unchanged from v0.45's `acquire_v0_45.py` (generated from v0.42's script at tag `v0.42-prereg-r1`); under option A an OpenAI Batch path for GPT-6 Astra is added in the kit and tested before the lock (§14.1). As in t5, an empty answer is asked once more inside the same call.
- **Worst case reserved per request** (§6.1): before every request the guard reserves that request's worst case, and this includes the second request of an empty-answer retry and every request of the re-run pass, as v1.26's guard does (its reserve and settle sit inside the request path of `acquire_v1_26.py`).
- **Journal, resume and re-run pass** (v1.26 §3.3): every call is appended to the raw file and flushed before the next; a restart resumes from that file and never re-sends an answered call; each call is sent at most twice in all (the re-run pass sends, once, every call of the first pass that came back unanswered: error, empty, or a served ID not accepted). Calls still unanswered are missing cells.
- **Order:** run 1, then run 2. Within each run the 90 probes of the three arms in one seeded random order (seed 131100 + run), the same order for every model, so arms are interleaved and the added sentence is not confounded with time of asking.
- **Batch plan** (option A for GPT-6 Astra; both options for Fable). Each batch holds the model's next requests in that order, as many as the guard's headroom allows (at most 90; §6.1), and a model's next batch is sent only when its previous one has returned. At t4, each of Claude Fable 5.2's seven Message Batches (30 to 112 requests) was recorded 2 to 4 minutes after it was created (`osf/v42/data/t4_batches.jsonl` at `v0.42-acquisition-locked`); the program has no record of OpenAI Batch turnaround for answers, and v1.11's batch rule plans for 24 hours per batch. **A batch that fails or expires:** its requests count as unanswered calls and go to the re-run pass, sent once more in a batch; switching GPT-6 Astra to synchronous calls mid-collection needs Pablo's ok, because it doubles that model's price and changes the cap's arithmetic.
- **Record:** `osf/methodology/v1_31/data/v131_raw.jsonl`, t5's record schema plus `arm` and `t5_probe_id`, one line per attempt, with tokens, served ID, batch ID and the list-price cost of every billed request.

### 3.4 Benchmarks: t5, and the same session

**t5 benchmark.** t5's category answers searched off, **runs 1 and 2** (3 models × 30 questions × 2 runs = 180 answers, the same design as each arm here), from `osf/v45/data/t5_raw.jsonl` at tag `v0.45-acquisition-locked`, after v0.45's analysis-set and model-drop rules. Read, never changed. Their windows: those v1.21 built and judged are read from v1.21's frozen J1 record (`outputs/judge_outputs_frozen_v1_21.json` and `data/judge_raw_v1_21.jsonl` in v1.21's t5 folder); the windows the corrected matcher adds (all three runs) are built by this study's U0 and judged by J1 here. Run 3 is used only in S-T3 (§7). The gap between t5 (Dec 3, 06:07 to 06:48 UTC) and this collection is reported in days; it is 6 to 15 days in the main window and 32 to 36 days in the fallback window, where the benchmark is more lenient still.

**Same-session benchmark** (new in r1, no added call; review R40, S1). Inside this collection, run 1 and run 2 of each arm are separate sets (18 answers per category each). The two sides of every same-session comparison share session, judge run and call mode, which the t5 benchmark cannot: t5 and W0 are days apart, judged in two J1 runs (v1.21's from Dec 7 and this study's), and under option A asked through two call modes for one model. Each of these differences can only lower ρ_T, and a lower ρ_T makes Δ smaller. H21_Same (§4.2) reports the same-session test beside each primary; the judge batch dates and the served IDs of every set are recorded (§7).

## 4. Hypotheses and verdict rules

All primary tests on N3, search off. Verdict words as the program's other plans: CONFIRMED, MARGINAL, FALSIFIED, UNDETERMINED; and for the study as a whole also NOT RUN and VOID (§4.3).

### 4.1 Statistics, panels and units

- **ρ_T** (t5 benchmark) = ρ_w(TONE_t5,r12, TONE_W0). Permutation p_perm,T (seed 131001) and within-answer shuffle p_shuffle,T (seed 131011).
- **ρ_k** (k = WP, WN) = ρ_w(TONE_W0, TONE_k), same session. p_perm,k (seeds 131002, 131003) and p_shuffle,k (seeds 131012, 131013).
- **ρ_PN** = ρ_w(TONE_WP, TONE_WN). Seeds 131004 and 131014.
- **Δ_k = ρ_T − ρ_k** and **Δ_PN = ρ_T − ρ_PN.** A positive Δ means the added sentence moves the tone order more than asking t5's question again does.
- **Same session:** ρ_within = ρ_w(TONE_W0,run 1, TONE_W0,run 2); ρ_cross,k = the mean of ρ_w(TONE_W0,run 1, TONE_k,run 2) and ρ_w(TONE_W0,run 2, TONE_k,run 1); **Δ_same,k = ρ_within − ρ_cross,k**. Every one of these five correlations has its own permutation and shuffle p (seeds in §2); p_cross,k is the larger of the two cross-run permutation p values.
- **n_named_k** per unit and set: answers of that set naming the brand (a window in the set's U0 table, any judge outcome) plus that brand's U0 extraction misses (v1.21 H6's count).
- **Panel of each test (review R40, S3).** Each test k (H21_WP, H21_WN, H21_Valence, H21_Same_k) is computed on its own panel, the models left in its arms after the drop rule (§7), and **both terms of Δ_k use that panel**: if a model leaves WP only, ρ_T inside Δ_WP is computed without that model's answers in t5 and W0, while Δ_WN keeps it. **Units:** ρ_T and ρ_k are each computed on the units rated in both of their own two sets, as v1.21 and v1.26 do; sensitivity S-UNITS3 recomputes Δ_k on the units rated in all three sets (t5 runs 1 and 2, W0, arm k).

### 4.2 Hypotheses

Every rule is applied in the order written. "Floors" means the ρ_w floors of §2 (at least 20 units pooled and at least 3 categories entering, a category entering with at least 4 units rated in both sets). Thresholds are compared on unrounded statistics; the 9-decimal step of §2 applies to the scores that are ranked, and ρ and Δ themselves are never rounded. **In every CONFIRMED and FALSIFIED clause of a primary, p_perm,k and p_shuffle,k are those of ρ_k (W0 against arm k); the benchmark's own p values enter only through H21_Retest and the guard.**

| Tag | Tier | Statement | Verdict rule |
|---|---|---|---|
| **H21_WP** | PRIMARY | TONE's brand order survives a sentence about the asker's good experience and next purchase placed before the question. | **UNDETERMINED** if ρ_WP or ρ_T misses the floors, or the guard below applies (which covers ρ_T < 0.30), or WP's panel keeps fewer than two models. Else **CONFIRMED iff Δ_WP ≤ 0.10 AND p_perm,WP < 0.05 AND p_shuffle,WP < 0.05; FALSIFIED iff Δ_WP ≥ 0.25 OR p_perm,WP ≥ 0.05; MARGINAL otherwise** (including Δ_WP between 0.10 and 0.25, and a CONFIRMED profile whose shuffle p is at or above 0.05). A panel that lost one model turns a CONFIRMED into MARGINAL; FALSIFIED and UNDETERMINED stand. **Same-session downgrade (r2; Q11's default, only if P10 is met at the lock, §5.2):** a FALSIFIED H21_Same_k turns a CONFIRMED H21_k into MARGINAL (k = WP here, WN in the next row); it never raises a verdict. |
| **H21_WN** | PRIMARY | The same, for a sentence about the asker's bad experience and wariness about the next purchase. | as H21_WP, on WN |
| H21_Retest | SECONDARY (t5 benchmark) | TONE is repeatable when t5's wording is asked again 6 to 15 days later. | v1.21 H4's rule on ρ_T: **CONFIRMED iff ρ_T ≥ 0.50 AND p_perm,T < 0.05 AND p_shuffle,T < 0.05; FALSIFIED iff ρ_T < 0.30 OR p_perm,T ≥ 0.05 OR p_shuffle,T ≥ 0.05; MARGINAL otherwise**; UNDETERMINED below the floors. |
| H21_Same_WP, H21_Same_WN | SECONDARY (same-session benchmark; downgrade-only role when P10 is met and Q11's default stands; never removed) | Within one session, the added sentence moves the tone order no more than a second run of the unchanged question does. | **UNDETERMINED** if any of its five correlations misses the floors, or ρ_within < 0.30, or ρ_within's permutation or shuffle p is at or above 0.05. Else **CONFIRMED iff Δ_same,k ≤ 0.10 AND both cross-run permutation and shuffle p < 0.05; FALSIFIED iff Δ_same,k ≥ 0.25 OR p_cross,k ≥ 0.05; MARGINAL otherwise.** |
| H21_Valence | SECONDARY | The positive and the negative sentence, which differ in two words, order brands alike. The only test of mood as such. | H21_WP's rule on Δ_PN and ρ_PN's own p values. |
| H21_Freq_W0, H21_Freq_WP, H21_Freq_WN | SECONDARY | In each arm, TONE stays separable from how often a brand is named. | v1.21 H6's bands on \|ρ_w(TONE_k, n_named_k)\|: **CONFIRMED iff ≤ 0.30; FALSIFIED iff ≥ 0.50; MARGINAL otherwise**; UNDETERMINED below the floors. |
| H21_Judge | SECONDARY (independent AI check) | The two judges agree on the sampled windows of this study. | Krippendorff's α (ordinal) on valence over every sampled window with valid J1 and J2 outputs, all arms pooled (per arm reported): **CONFIRMED iff α ≥ 0.667; FALSIFIED iff α < 0.50; MARGINAL otherwise**; UNDETERMINED with fewer than 20 windows judged by both. A CONFIRMED here is weaker than v1.21's H1, which also requires brand-level agreement of TONE between the judges; that part needs J2 on every window and is not run. |

**Guard (closes review R40's B1).** If H21_Retest is **FALSIFIED for any reason** (ρ_T < 0.30, or p_perm,T ≥ 0.05, or p_shuffle,T ≥ 0.05), or H21_Judge is FALSIFIED, then H21_WP, H21_WN and H21_Valence are UNDETERMINED, with their statistics shown as descriptive only. This is v1.21 §6's guard ("if H1_t5 or H4 is FALSIFIED, H2_t5, H3_t5 and H5_t4 are reported as UNDETERMINED") applied to this study's benchmark and judge check. A primary can therefore be CONFIRMED only against a benchmark that is at least 0.30 and distinguishable from zero and from list composition.

**Why the rule compares with a retest** (v1.26 §4.2, same reasoning). TONE's retest over about three weeks is v1.21's H4 (not yet run); its value over 6 to 15 days is unknown. A fixed band (for example ρ ≥ 0.70) could call the added sentence harmful when the cause is ordinary noise. Comparing ρ_k with ρ_T asks the question #21 poses: does the sentence move the order more than re-asking does? The bands (0.10, 0.25, 0.30) are v1.26's, fixed before any answer; the power simulation (§5) shows what they imply for TONE and does not move them.

### 4.3 Study verdict and the full matrix

| Case | Condition (checked in this order) | Study verdict |
|---|---|---|
| 1 | v1.21's gate is recorded FAIL, MARGINAL or UNDETERMINED | **NOT RUN**: closed with Sentiment; no call is made; a DEVIATIONS entry records it; no other word is reported. No override (closes R40's B3) [pending Pablo]. |
| 2 | Locked, but before the first paid call an N3 model is unavailable in both the main and the fallback window, or the one-collection rule leaves no slot in either window | **VOID**, with no money spent; reason recorded. **VOID is never declared after the first paid call** (closes R40's B4). |
| 3 | After the first paid call, whatever fails (the guard's stop, missing cells, extraction misses above 5% in a category, JUDGE_FAIL above 2% in a category, J1 unable to cover every window) removes the affected cells, categories or answers by the rules of §6.1 and §7, and the tests run on what remains | the verdicts of cases 4 to 7, with UNDETERMINED wherever a floor or a panel fails; the reasons are reported |
| 4 | H21_WP or H21_WN is FALSIFIED | **FALSIFIED** |
| 5 | else, H21_WP or H21_WN is UNDETERMINED | **UNDETERMINED** |
| 6 | else, both are CONFIRMED | **CONFIRMED** |
| 7 | else (any remaining mix of CONFIRMED and MARGINAL) | **MARGINAL** |

Primary pairs, for completeness (H21_WP · H21_WN): C·C → CONFIRMED; C·M, M·C, M·M → MARGINAL; any F → FALSIFIED (F with U too); U with C, M or U → UNDETERMINED. Secondary hypotheses and flags never change the study verdict; they are reported beside it.

**What each verdict lets the release say** (fixed now; the arm is always named; review R40's S4 wording):

- **CONFIRMED:** "The tone order held when a sentence about the asker's good or bad experience and next purchase was placed before the question, as much as it held when the question was asked again 6 to 15 days apart." If the lock-time simulation misses criterion P3 (§5), this sentence is replaced at the lock by: "The tone order moved no more than it did on a second asking, at the precision of about N rated brands (N = the simulation's median rated units per set); a reordering of the size simulated is not ruled out."
- **FALSIFIED:** "The tone order moved when a sentence about the asker's [good / bad] experience and next purchase was placed before the question, beyond what asking again produces." Only when H21_Valence is also FALSIFIED may the sentence add: "and the good and the bad version moved it differently", which is the only form in which the result speaks of the asker's mood.
- **MARGINAL:** "The evidence on whether the tone order moves with such a sentence is mixed" (reason named: the change lies between the two lines, or the order held without beating the within-answer shuffle). If the lock-time simulation misses P2, the sentence adds: "at this design a MARGINAL verdict does not tell a change from noise".
- **UNDETERMINED:** "Not testable on this collection" (reason named). When an arm is UNDETERMINED by its floors and MC_Named flags that arm (§4.4): "The added sentence changed which or how many brands were named, so the order could not be compared."
- **NOT RUN and VOID:** "Not tested" (reason named).
- **Disagreement with the same session (R40's S1; r2, N1 and N3).** When H21_Same_k is FALSIFIED and the t5 benchmark alone would give CONFIRMED, the primary is MARGINAL under the downgrade rule (P10 met, Q11's default) and CONFIRMED otherwise; either way it is reported as: "The tone order held against the answers of N days earlier, but moved more than a second run in the same session did." H21_Same is never removed; when criterion P6 is missed at the lock, its verdict is printed with the share of simulated collections in which it was UNDETERMINED. When criterion P4 is missed, every CONFIRMED sentence also names the benchmark as it is ("against answers asked N days earlier, judged in a separate run", and under option A "through another call mode for one model") and carries the simulated share: "a large reordering would pass in about X% of collections if the answers drifted between the two dates" (X = the share of CONFIRMED in the lock-time run's drift-plus-reordering scenario). N is the gap in days.
- **Disagreement with S-APOS (R40's S7).** When the primary coding and S-APOS give different verdict words for a primary: "The verdict depends on the apostrophe correction: with the program's corrected brand matching it is [X]; with the coder as locked in November it is [Y]."
- **Flag prime_inert.** If MC_Prime (§4.4) finds that arm k's sentence did not move overall warmth, H21_k keeps its verdict and its sentence adds: "and the sentence did not change how warmly answers described brands overall" (for FALSIFIED: "although overall warmth did not change").

### 4.4 Manipulation and data-quality checks (per arm; numbers fixed)

| Id | Rule |
|---|---|
| MC_BrandFree | 0 alias matches in all 90 probes by every substrate's certified detector (v1.26's `brandfree_check`), **to be run** before the lock and recorded in `anchor/mc_brandfree_v1_31.json`; a hit blocks the lock |
| MC_Complete | at least 98% of the 540 calls answered after the re-run pass; a model below 90% of an arm's 60 calls leaves that arm's panel statistics (drop rule, §7) |
| MC_Served | served ID = requested ID or a dated snapshot of it, otherwise the answer is excluded and the call re-sent in the re-run pass; and every served ID is compared with t5's (all requested IDs as served at t5): a difference for model m sets `served_diff_m` and triggers sensitivity S-SERVED (§3.2) |
| MC_Settings | 100% of calls carry t5's recorded default settings |
| MC_Truncation | more than 5% of a model's calls in an arm ending at the output cap is flagged |
| MC_U0 | extraction misses at most 5% of a category's mentions in a set; a category above it **leaves that set's tests** (counted and reported), in place of v1.11's halt, so that no paid answer leads to VOID |
| MC_JudgeFail | JUDGE_FAIL at most 2% of an arm × category's windows per judge under v1.20's rule; a category above it for J1 leaves that arm's tests (counted and reported), in place of v1.11's halt; above it for J2, the category leaves H21_Judge only |
| MC_Named (R40's S5) | Per arm k against W0: mean registry brands per answer, and rated units. Flag `named_shift_k` iff arm k's mean registry brands per answer is below 75% of W0's, or its rated units are below 75% of W0's. Reported; changes no verdict word; selects the UNDETERMINED sentence of §4.3 when arm k misses its floors. |
| MC_Prime | Overall warmth per arm: d_k = mean u over arm k's valid J1 windows minus the same mean over W0's, k = WP, WN. 95% bootstrap interval, **paired by question**: within each category, the 6 questions are resampled with replacement and, for each sampled question, both arms' answers to it are taken together (10,000 resamples, seed 131021). The sentence **took** in arm k iff \|d_k\| ≥ 2.5 points (a tenth of one scale step) and the interval excludes 0; otherwise arm k carries the flag prime_inert (§4.3). Reported; changes no verdict word. With 6 questions per category the interval is coarse, which is acceptable for a flag that never enters a verdict. |
| MQ9 identification | units at the floor outside the main comparison component, per set (v1.21 §9); flag if more than 10% of the units at the floor |

## 5. Power and precision check by simulation (criteria fixed here; closes R40's B2)

### 5.1 Method

`scripts/simulate_power_v1_31.py` (seed base 131300) imports v1.10's `within_ranks`, `pooled_within_rho` and `perm_p` unchanged and v1.16's `fit_bt` from tag `v1.16-prereg-r1` (both blob-checked), builds TONE per set and category exactly as §2 (pairs within answers, ties half a win, rating floor 6 and the largest component), and applies §4.2's rules, guard included. Two runs exist:

- **Preview (r1, done; §5.3).** Fully invented worlds, written into the script before its first run: the five registry sizes; per answer each brand is named with probability 0.7·exp(−2.5·i/(n − 1)) times a factor drawn from U(0.7, 1.3) (about 6 registry brands per answer in a 24-brand category, near t4's 6.09 windows per answer); brand tone θ = 0.3·(standardised prominence) + 0.954·N(0, 1); model register SD 0.3 and answer register SD 0.4; window noise SD 0.6, 1.0 or 2.0; latent values cut at −1.8, −0.9, 0.3 and 1.5 into the five-point scale, so a uniform shift piles scores up at 100 or 0. 100 collections per row, 199 permutation draws, **no shuffle null** (treated as passed). The third noise level (2.0) was added after a three-collection smoke run showed retest ρ of 0.83 to 0.94 at 0.6 and 1.0, above what v1.21 predicts for TONE; the criteria were not changed. No answer, judgement or score of any wave was read.
- **Lock-time run (open item, §14.1).** Worlds rebuilt from v1.21's published t5 structure (answers, brands named per answer, J1 unit scores), 200 collections per row, 499 permutation and 499 shuffle draws, after calibration P9. **The lock reads criteria P1 to P8 and P10 on this run, after P9's calibration, on one run recorded before it is read (§5.2).**

**Scenarios** (each at every noise level): NULL (no effect); P025, P050, P100 (brand-specific effect of the added sentence, SD 0.25, 0.5 and 1.0 scale steps, drawn separately for WP and WN); D050, D100 (drift between t5 and the new session, SD 0.5 and 1.0, no effect of the sentence); **D050P100 (drift 0.5 together with an effect of 1.0, R40's joint case)**; U100 (a uniform +1 step on every WP window, with the scale's ends respected); N070 (WN names 30% fewer brands per answer, no tone effect).

### 5.2 Pass criteria and what follows from missing each (fixed before the preview ran)

| Id | Scenario | Criterion (per primary, at every noise level) | If missed |
|---|---|---|---|
| P1 | NULL | FALSIFIED ≤ 5% and UNDETERMINED ≤ 10% | two runs do not lock; the design goes back to Pablo with the three-run design (option A: $39.47 central, $72.17 high, above this lane's $50 limit and inside the $100 per-paper rule) or W0 plus one sentence at three runs ($26.35 / $48.17, which loses H21_Valence) |
| P2 | NULL | CONFIRMED ≥ 60% | lock allowed; the MARGINAL sentence adds "at this design a MARGINAL verdict does not tell a change from noise" (§4.3) |
| P3 | P100 | FALSIFIED ≥ 50% and CONFIRMED ≤ 20% | lock allowed; the CONFIRMED sentence is replaced by the weaker one of §4.3 ("moved no more than it did on a second asking, at the precision of about N rated brands; a reordering of the size simulated is not ruled out") |
| P4 | D050P100 (with the calibrated baseline drift added) | each primary CONFIRMED ≤ 30%, and H21_Same FALSIFIED ≥ 50% | lock allowed (a weakness of the t5 benchmark that only a second W0 collection could remove); H21_Same's verdict is printed beside every primary sentence, and every CONFIRMED sentence names the gap in days and carries the simulated share (§4.3) |
| P5 | every scenario | median rated units per two-run set ≥ 30, and ≥ 3 categories entering in ≥ 95% of collections | as P1 |
| P6 | every scenario | single-run sets (H21_Same): median rated units ≥ 20, and H21_Same testable (not UNDETERMINED) in ≥ 90% of collections | lock allowed; **H21_Same stays registered** (r2, N1); its verdict is printed with the share of simulated collections in which it was UNDETERMINED |
| P7 | U100 | H21_WP FALSIFIED ≤ 10% | lock allowed; WP's FALSIFIED sentence adds that a uniform warming can register as a reordering at the top of the scale, with MC_Prime beside it |
| P8 | N070 | H21_WN UNDETERMINED ≤ 20% | lock allowed; the MC_Named sentence of §4.3 is the release sentence whenever H21_WN is UNDETERMINED by its floors |
| P9 (r2, N2) | lock-time calibration, before P1 to P8 and P10 | (a) **noise SD** on the grid 0.2, 0.3, …, 3.0: the value whose simulated t5 run-1-to-run-2 ρ (one run a side; median over 100 calibration collections; seed 131400 + grid index) is nearest to the same statistic computed on v1.21's frozen t5 J1 record; (b) **baseline drift SD** on the grid 0.0, 0.1, …, 2.0, with that noise: the value whose simulated t4 to t5 retest (three runs a side; seed 131500 + grid index) is nearest to v1.21's published H4 ρ; ties go to the smaller value; each target must be met within ±0.15 | if either target cannot be met within ±0.15 on its grid, **no lock: the draft goes back to Pablo**. Otherwise every scenario adds its own drift to the baseline (independent draws, so variances add), and P1 to P8 and P10 are read on **one** run of 200 collections per row (499 permutation and 499 shuffle draws) whose seed, commit and output SHA-256 are recorded before it is read; it is never re-run (the scorer's run-once rule) |
| P10 (r2, N3) | NULL (with the calibrated baseline drift) | each H21_Same_k FALSIFIED in ≤ 5% of collections | if met, H21_Same has the downgrade-only role (Q11's default): a FALSIFIED H21_Same_k turns a CONFIRMED H21_k into MARGINAL; if missed, H21_Same is report-only |

Criteria P1 to P8 are also in the script (`CRITERIA`), written there before the preview's first run; the script is committed with r1, and its only change after the three-collection smoke run is the added noise level (§5.1). **r2 (review R40's N1 to N3):** P6's consequence no longer removes H21_Same, so P4's and P6's consequences both apply when both are missed; P9 has fixed grids, a baseline drift and a stop rule; P10 is new. These changes were made on Sat Dec 5 after the synthetic preview and before any real data (Entry 0, item 10); no threshold changed. The lock-time script implements P9 and P10 (§14.1); the preview script stays as r1 committed it.

### 5.3 Preview results (invented worlds; not the lock-time run)

From `dryrun/power_preview_v1_31.json` (100 collections per row, 354 s), tabulated and scored mechanically by `scripts/preview_table_v1_31.py` (`dryrun/power_preview_table_v1_31.md`, `dryrun/power_preview_criteria_v1_31.json`). Shares in percent of collections (C/M/F/U = CONFIRMED / MARGINAL / FALSIFIED / UNDETERMINED).


| Scenario | Noise SD | H21_WP C/M/F/U | H21_WN C/M/F/U | H21_Same_WP C/M/F/U | H21_Same_WN C/M/F/U | median ρ_T | median rated units (t5, W0, WP, WN; W0 run 1) |
|---|---|---|---|---|---|---|---|
| NULL | 0.6 | 100/0/0/0 | 99/1/0/0 | 95/5/0/0 | 97/3/0/0 | 0.91 | 68, 68, 68, 68; 39 |
| NULL | 1 | 98/2/0/0 | 98/2/0/0 | 89/10/1/0 | 93/5/2/0 | 0.84 | 68, 68, 68, 68; 39 |
| NULL | 2 | 84/15/1/0 | 78/21/1/0 | 40/9/30/21 | 43/12/23/22 | 0.61 | 68, 68, 68, 68; 39 |
| P025 | 0.6 | 96/4/0/0 | 95/5/0/0 | 86/14/0/0 | 84/15/1/0 | 0.91 | 68, 68, 67, 68; 39 |
| P025 | 1 | 90/10/0/0 | 89/11/0/0 | 72/24/2/2 | 72/22/4/2 | 0.83 | 68, 68, 67, 68; 39 |
| P025 | 2 | 80/18/1/1 | 81/18/0/1 | 42/9/28/21 | 47/9/22/22 | 0.61 | 69, 68, 67, 68; 39 |
| P050 | 0.6 | 44/53/3/0 | 54/45/1/0 | 39/49/12/0 | 42/48/9/1 | 0.92 | 68, 68.5, 67, 68; 39 |
| P050 | 1 | 60/39/1/0 | 53/46/1/0 | 52/43/5/0 | 59/31/9/1 | 0.85 | 68, 68, 68, 69; 39 |
| P050 | 2 | 71/25/4/0 | 60/36/4/0 | 42/12/30/16 | 33/11/40/16 | 0.63 | 68, 68, 68, 68; 39 |
| P100 | 0.6 | 0/23/77/0 | 1/24/75/0 | 6/27/67/0 | 5/36/59/0 | 0.92 | 68, 68, 68, 67; 40 |
| P100 | 1 | 7/40/53/0 | 5/36/59/0 | 14/31/54/1 | 16/31/52/1 | 0.84 | 68, 68, 68, 67; 39 |
| P100 | 2 | 38/42/20/0 | 42/38/20/0 | 16/9/57/18 | 21/10/52/17 | 0.61 | 68, 67, 68, 68; 39 |
| D050 | 0.6 | 100/0/0/0 | 100/0/0/0 | 95/5/0/0 | 94/6/0/0 | 0.79 | 68, 68, 68, 68; 39 |
| D050 | 1 | 99/1/0/0 | 100/0/0/0 | 83/17/0/0 | 88/10/1/1 | 0.74 | 68, 68, 67, 68; 39 |
| D050 | 2 | 93/7/0/0 | 99/1/0/0 | 60/9/17/14 | 58/15/13/14 | 0.58 | 68, 67, 68, 69; 39 |
| D100 | 0.6 | 100/0/0/0 | 100/0/0/0 | 96/3/0/1 | 98/1/0/1 | 0.61 | 68, 68, 69, 68; 38.5 |
| D100 | 1 | 99/0/0/1 | 99/0/0/1 | 98/2/0/0 | 94/6/0/0 | 0.58 | 68, 68, 68, 68; 39 |
| D100 | 2 | 87/0/0/13 | 87/0/0/13 | 69/17/7/7 | 66/20/6/8 | 0.46 | 67, 68, 68, 68; 39 |
| D050P100 | 0.6 | 37/56/7/0 | 30/48/22/0 | 12/32/55/1 | 7/40/53/0 | 0.80 | 68, 67.5, 68, 68; 39 |
| D050P100 | 1 | 40/52/8/0 | 54/37/9/0 | 22/29/48/1 | 15/36/48/1 | 0.72 | 68, 68, 67, 68; 39 |
| D050P100 | 2 | 62/30/7/1 | 61/29/9/1 | 27/18/41/14 | 28/16/42/14 | 0.55 | 68, 69, 68, 68; 39 |
| U100 | 0.6 | 99/1/0/0 | 100/0/0/0 | 97/3/0/0 | 97/3/0/0 | 0.91 | 68.5, 68, 68, 68; 39 |
| U100 | 1 | 91/9/0/0 | 96/4/0/0 | 73/24/3/0 | 89/11/0/0 | 0.84 | 68, 68, 68.5, 68; 39 |
| U100 | 2 | 78/18/4/0 | 84/12/4/0 | 43/6/24/27 | 38/7/28/27 | 0.60 | 68, 68, 68, 68; 38.5 |
| N070 | 0.6 | 99/1/0/0 | 97/3/0/0 | 93/5/0/2 | 3/1/0/96 | 0.92 | 69, 67.5, 68, 52; 38 |
| N070 | 1 | 97/3/0/0 | 86/13/1/0 | 85/14/0/1 | 2/1/0/97 | 0.84 | 68.5, 67.5, 68, 53; 38.5 |
| N070 | 2 | 75/23/1/1 | 67/28/4/1 | 39/19/18/24 | 0/0/1/99 | 0.60 | 68, 68, 68, 53; 39 |

| Criterion | noise 0.6 | noise 1 | noise 2 | met at every noise level |
|---|---|---|---|---|
| P1 | met | met | met | yes |
| P2 | met | met | met | yes |
| P3 | met | met | missed | no |
| P4 | missed | missed | missed | no |
| P5 | met | met | met | yes |
| P6 | missed | missed | missed | no |
| P7 | met | met | met | yes |
| P8 | met | met | met | yes |

**Reading of the preview (descriptive; the lock reads the lock-time run).**

- **Two runs per arm meet the criteria that decide whether two runs can lock**, P1 and P5, at every noise level: with no effect, a primary is FALSIFIED in at most 1% of collections and never UNDETERMINED above 0%, and the two-run sets rate a median of 52 to 69 units (the lowest, 52 to 53, for WN when it names 30% fewer brands). The preview gives no reason to add a third run, but it decides nothing: it has no shuffle null, 199 permutations, and worlds whose retest with no drift (0.61 to 0.92) may sit above TONE's (R40's N4). The lock-time run decides.
- **P2 and P7 and P8 are met:** with no effect a primary is CONFIRMED in 78% to 100% of collections; a uniform warming of WP is FALSIFIED in at most 4%; when WN names 30% fewer brands, H21_WN is UNDETERMINED in at most 1%.
- **P3 is missed in the noisiest world only** (noise 2.0, where the null retest ρ_T is about 0.61): a large reordering (SD 1.0) is still CONFIRMED in 38% to 42%. At noise 0.6 and 1.0 it is FALSIFIED in 53% to 77%. Moderate reorderings (SD 0.5) are mostly CONFIRMED or MARGINAL at every noise level, as in v1.26's own simulation: a CONFIRMED verdict cannot rule out small effects.
- **P4 is missed everywhere:** with drift between t5 and the new session (SD 0.5) plus a large reordering, the primaries are CONFIRMED in 30% to 62%, because drift lowers ρ_T and so hides the reordering (R40's point). The same-session test, which drift cannot touch, is FALSIFIED in 41% to 55% there.
- **P6 is missed:** W0's single-run sets keep a median of 38 to 40 rated units, but H21_Same_WN is UNDETERMINED in 96% to 99% of collections when WN names 30% fewer brands, and in the noisiest world the same-session tests are UNDETERMINED in 7% to 27% of collections, depending on the scenario. P6's thresholds are not changed; r2 changes only its consequence, so H21_Same stays registered (N1, Q10).
- **If the lock-time run gives the same picture,** the consequences of §5.2 (r2) apply: the CONFIRMED sentence is the weaker one (P3); H21_Same stays, printed beside every primary with its UNDETERMINED share (P6); every CONFIRMED sentence names the gap in days and the simulated share of a large reordering that would pass (P4). **P10 in the preview** would be met at noise 0.6 and 1.0 (with no effect, H21_Same FALSIFIED in 0% to 2% of collections) and missed at 2.0 (23% to 30%).

## 6. Collection

### 6.1 Cost, hard cap and the guard

**Prices** (US$ per 1M tokens, in / out), as review R40 re-read them on the vendors' pages on Dec 3 and as r0 used them: Claude Fable 5.2 8 / 40 standard, 4 / 20 batch; GPT-6 Astra 10 / 50 standard, 5 / 25 batch; Gemini 4 Argon 4 / 20 (from Dec 1; Batch tier 2 / 10, unused here, §3.3); judges Claude Opus 5.5 2 / 10 and GPT-6.1 Sol 1 / 5 (batch). Re-read within 48 hours before the first call (§14.1).

**Usage.** Planning basis: t4's recorded usage on the same 30 questions (`t4_raw.jsonl` at `v0.42-acquisition-locked`, 90 records per model; the recomputation reproduces t4's recorded cost exactly, `cost_v1_31.json`). Beside it, t5's recorded usage on the same questions (`t5_raw.jsonl` at `v0.45-acquisition-locked`; recorded spend Fable $2.332764, GPT-6 Astra $3.86709, Argon $2.2377 for 90 calls each) gives slightly lower totals: option A $26.23 central and $46.75 high, option B $30.10 and $56.23 (`cost_v1_31_r1.json`). The planning figures below keep t4's, the higher. Rules as r0: central = mean per-call cost at today's prices × calls; high = 90th percentile × calls × 1.10; judge from v1.15's recorded spend per window (J1 $0.0037686, J2 $0.0010860) and t4's 6.0889 windows per answer, plus 30 planning windows for t5 (3,318 windows); judge high = central × 1.25 (an assumed factor for primed answers that name more brands) × 1.10. Gemini 4 Argon recorded no thinking tokens on any of its 180 category answers at t4 and t5 (`cost_v1_31_r1.json`, `argon`); the guard assumes that the 16,384 cap bounds Argon's billed output, and the vendor re-read confirms it or the Argon worst case adds the model's maximum thinking budget (§14.1).

| Item | Option A (Astra batch, cap $50) central / high | Option B (Astra synchronous, cap $60) central / high |
|---|---|---|
| Claude Fable 5.2 (Message Batches), 180 calls | $4.63 / $13.87 | $4.63 / $13.87 |
| GPT-6 Astra, 180 calls | $3.79 / $8.93 (batch) | $7.58 / $17.85 (synchronous) |
| Gemini 4 Argon (synchronous), 180 calls | $4.70 / $7.19 | $4.70 / $7.19 |
| **Answers, 540 calls** | **$13.13 / $29.99** | **$16.92 / $38.91** |
| J1 on every window (3,318 planning) | $12.50 / $17.19 | $12.50 / $17.19 |
| J2 on the 20% sample | $0.72 / $0.99 | $0.72 / $0.99 |
| **Total** | **$26.35 / $48.17** | **$30.15 / $57.10** |

**The guard (closes review R40's B4).** One rule for both options, with the cap C = $50 (A) or $60 (B):

1. **Judge reserve.** From the first request to the last answer, the guard holds R_J = the larger of the judge's high estimate ($18.18) and its projection from the answers coded so far (coding is deterministic and free: after every returned batch and every 30 synchronous answers, the answers received are coded, their windows counted, and J1 plus the J2 sample projected to all 540 answers at the recorded per-window cost × 1.10). R_J never falls below $18.18.
2. **Answers' stop.** A request (or a batch) is sent only if recorded spend + the worst case of every request in flight + its own worst case + R_J stays at or below C. So the answers' recorded spend can never pass C − $18.18: **$31.82 under A, $41.82 under B**. The worst case is reserved per request (200 input and 16,384 output tokens at its call mode's price: $0.32848 for Fable on batch and for Argon, $0.41060 for GPT-6 Astra on batch, $0.82120 synchronous), **including the second request of an empty-answer retry and every request of the re-run pass** (v1.26's guard pattern). At the answers' high estimate the headroom left is $1.83 under A (5 Fable or Argon requests, or 4 GPT-6 Astra batch requests in flight) and $2.90 under B (8 Fable or Argon, or 3 synchronous GPT-6 Astra requests); batches are sized to that headroom (§3.3).
3. **Pause.** At 80% of the cap (recorded spend + R_J ≥ $40 under A, $48 under B; reached once the answers' recorded spend passes $21.82 under A or $29.82 under B) the collection pauses, and Pablo is shown the recorded spend, R_J and the projected judge cost from the coded answers before he approves (`--approve-past-pause`, logged). During a pause, batches already sent run to completion and their results are recorded, their worst cases staying reserved until they return; no new request or batch is sent until Pablo approves (R40's N5).
4. **Judge run.** J1 runs first on every window, in batches sized to the headroom under v1.11's guard (each J1 request's worst case reserved); the J2 sample runs only on what is left, cut to 10% and then to none before J1 is ever cut (each cut a DEVIATIONS entry before the call; R40: cutting J2 recovers less than $1).
5. **If J1 still cannot cover every window** (possible only if J1's real cost per window is far above v1.15's), whole answers are left unjudged in a seeded order (seed 131031), the same number from every arm × model × run cell, until J1 fits; the tests run on the judged answers with their floors and panels, a DEVIATIONS entry is written before the judge call, and the study verdict follows cases 3 to 7 of §4.3. **No path ends in VOID after a paid call, and no path passes the cap.**

**Per-paper ledger (R40's S10; CLAUDE.md: at most $100 of paid model calls per paper).** Standalone (the default, Q9): v1.31's paper spends at most $50 (A) or $60 (B). Bundled into one Sentiment Paper B with v1.23 and v1.24 (both $0, archived data) and the rows not yet drafted (#19, #20, #24): v1.31's cap plus theirs, which leaves $50 (A) or $40 (B) for those rows under the $100 rule. v1.21's judge run (planning figure $7.99) belongs to v1.21's own paper.

### 6.2 Timing and the one-collection rule

- **Lock.** Not before v1.21's gate is recorded (its Stage C output; judge run from Mon 2026-12-07 06:00 UTC), the lock-time simulation (§5) and the other items of §14.1. Then, on Pablo's ok through the control chat or 24 hours after the final draft reaches him, whichever comes first (Pablo, Thu 12/3 8:18 am): lock manifest → commit → tag `v1.31-prereg-r1` → push → OSF deposit of `prereg/`, `scripts/`, `dryrun/` and `anchor/` under ec6wh `methodology/v1_31/` if the lock falls in December (OSF Registries, with Zenodo for files, if it falls in January 2027, under the deposit convention of Nov 25) → anchor recorded → only then `--collect`.
- **One paid collection on the Mac at a time.** v1.26's collection ran and was scored on Sat 2026-12-05 (8:17 am CT, commit `400495f` on `coverage-wording-prereg`, as the coordinator reported; this lane has not opened its outputs), so r0's wait for v1.26 is met. `acquire_v1_31.py --collect` still refuses while any other `acquire_v*.py --collect` runs, and while a v1.21 judge batch is open (v1.11's batch rule).
- **Window [proposed].** Opens 2026-12-09 00:00 UTC. **Latest planned start: 2026-12-12 06:00 UTC under option A** (six days for batches that may run one after another, R40's S8), **2026-12-15 06:00 UTC under option B**. No request after 2026-12-18 05:59:59 UTC. **Fallback:** 2027-01-04 06:00 UTC to 2027-01-08 05:59:59 UTC; there the gap to t5 is 32 to 36 days, RQ2's "6 to 15 days" reads "32 to 36 days", and the t5 benchmark is more lenient still. The gap is always reported in days. Neither window overlaps v1.29's proposed window (Dec 19 to 23) or its fallback (Jan 11 to 16).
- **Judge run.** After the collection's last answer, coding (§7 step 1), PG2 and U0: J1, then the J2 sample, never during another paid collection, within 7 days of the last answer.

### 6.3 Dry run (no network; before the lock)

`acquire_v1_31.py --dry-run` with fake providers (no keys, no network), for the chosen option: 540 specs, 180 per model, 180 per arm, arms interleaved; the batch and synchronous paths; journal, resume and the re-run pass; a failed and an expired batch; the guard with R_J, its projection from coded answers, the stop at C − $18.18, the pause, and every request at the cap. Record `dryrun/dry_run_acquire_v1_31.json`. Kit tests run the whole `--collect` path on fake providers with every socket blocked (§14.1).

## 7. Analysis plan

1. **Code** the raw answers of W0, WP and WN, and t5's three runs, with v0.42's coder through t5's Phase B coding path (`osf/v45/scripts/code_t5_v0_45.py`, which imports v0.42's coder as is and checks its blob) and the matcher correction of §2, after checking that the pinned coder equals the coder at tag `v0.42-prereg-r1` (PG0). Run PG2 on t5's coding. Write the coded tables and a coding record that names the raw file's SHA-256.
2. **U0** per set (windows, extraction misses, unit table SHA-256), v1.21's U0 builder (`u0_t5_v1_21.py`, branch `v1.21-u0`) forked with the corrected matcher. A category whose extraction misses exceed 5% of its mentions in a set leaves that set's tests (MC_U0); nothing halts.
3. **J2 sample** drawn from the U0 tables (seed 131030; 20% of windows within each arm × category, rounded up), written and hashed before any judge call.
4. **Judge run** (§6.1 item 4): J1 on every window of W0, WP and WN and on every t5 window the corrected matcher adds (all three runs); then J2 on the sample. v1.21's t5 judge script (`judge_t5_v1_21.py`, branch `v1.21-u0`) forked; prompt, parameters and extraction rule unchanged. MC_JudgeFail applies by exclusion; `--freeze` writes the frozen judge record with every input's SHA-256.
5. **TONE** per set (including the single-run sets); rating; MC_Prime; MC_Named; MQ9; then ρ_T, ρ_k, ρ_PN, ρ_within and the four cross-run ρ with their permutation and shuffle nulls; H21_Freq; H21_Judge; the guard; verdicts (§4.2, §4.3). P, C\* and R are not used anywhere in this study.
6. **Write** `outputs/v131_verdicts.json` (every verdict word as defined, flags, statistics, floors met, panels, exclusions with reasons, MC checks, sensitivities and descriptives) and `outputs/v131_unit_table.csv` (TONE, rating and n_named per unit and set). The verdict file also records, per set, the judge batch IDs and their creation and end times, the served IDs, and the gap to t5 in days.

**Drop rule and panels (R40's S3).** A model with fewer than 90% of an arm's 60 calls answered leaves every test that uses that arm; both terms of that test's Δ are computed on the reduced panel (§4.1), and tests that do not use the arm keep the model. A test whose panel lost one model has its CONFIRMED turned into MARGINAL; FALSIFIED and UNDETERMINED stand. A test left with fewer than two models is UNDETERMINED. No imputation.

**Exactly once.** `score_v1_31.py --run` refuses unless tag `v1.31-prereg-r1` is on origin, v1.21's gate record reads PASS, and neither `outputs/SCORED_ONCE_v1_31.json` nor the verdict file exists. It writes the SCORED_ONCE record (commit, start time, raw and frozen-judge SHA-256) before any statistic. A crash after that is a DEVIATIONS entry, never a silent re-run.

**Sensitivities (reported beside each verdict; never change one).**
- **S-APOS:** every set coded with the locked coder (no apostrophe correction), all sets together; the t5 windows the correction adds leave. Where its verdict word differs from the primary's, §4.3's S-APOS sentence is used.
- **S-TIE:** every ρ with v1.10's 12-decimal rounding alone (v1.21's convention), without the 9-decimal step of §2; with the count of tied groups the 9-decimal step added.
- **S-COI:** without Denon and the five agency-tie brands of §10 (Chevrolet, BMW, Bentley, Jack Daniel's, Eucerin); as in v1.21 §10, excluded brands leave every correlation but stay in the Bradley–Terry fits as rivals. **SD:** without Denon only.
- **S-ASTRA** (option A): every test without GPT-6 Astra, for the call-mode change of §3.3. **S-SERVED:** every test without a model whose served ID differs from t5's (MC_Served).
- **S-T3:** ρ_T and both primaries with the t5 benchmark from all three t5 runs. **S-UNITS3:** Δ_k on the units rated in all three of t5 runs 1 and 2, W0 and arm k.
- **S_w** (pair weight 1/(k − 1)), **S_prior** (λ 0.1 and 10), **S_floor** (rating floors 3 and 10), **TONE_NV** (pairs in which both windows are evaluative), as v1.21 §10.
- **S-CUT:** without answers that ended at the output cap. **S-LOCO:** leave one category out; the range of ρ_T, ρ_WP and ρ_WN.

**Descriptives (no verdicts).** Per set: answers, registry brands per answer, windows, rated units, share of tied pairs, TONE distribution per category, mean u by answering model; per unit, the change in TONE from W0 to WP and to WN; per unit, n_named in each arm; per question, the Jaccard of the registry brands named between arms against the within-arm Jaccard between runs; ρ_k per category (the spirits questions already speak in the first person, §3.1); MC_Truncation per arm; the share of answers whose text contains any of "disappoint", "wary", "excited" or "great experience" (case-insensitive; a check that the added sentence was read, no verdict).

## 8. Parity gates

- **PG0 (before any statistic).** Every imported file has the SHA-256 its source lock manifest lists: v1.21's `score_v1_21.py` and judge files (`LOCK_MANIFEST_v1_21.sha256`), v1.16's `fit_bt` (tag `v1.16-prereg-r1`), v1.10's `pooled_within_rho` and `perm_p` (tag `v1.10-prereg-r2`), v1.11's judge prompt and `judge_v1_11.py` (tag `v1.11-prereg-r1`), v0.42's coder (git blob `2d36735d`, SHA-256 `d0e4e685…`, as v1.26's W-P2 records it).
- **PG1 (TONE reproduction; a lock condition).** TONE at t5 recomputed by this study's scorer from v1.21's frozen J1 record and the v0.45 coded ref that v1.21's U0 used (all three runs) equals v1.21's published TONE_t5 for every rated unit (absolute difference at most 1e-9) with the same rated set. It needs only v1.21's Stage J output, so it runs before the lock. Entry 0 names that coded ref (locked or corrected coder; §2).
- **PG2 (a lock condition).** The corrected matcher applied to t5's raw answers reproduces v0.45's pre-specified re-coding (`osf/v45/sensitivity/out/coded_t5/v{19..23}_phase_b.csv` at `v0.45-scored`) cell for cell. It needs no v1.31 answer.
- **PG3.** The probes sent equal `probes_v1_31.jsonl` byte for byte: every record's prompt equals the file's prompt for its probe ID, and every record names the file's SHA-256; the acquisition script checks it before every request, so no request with a wrong prompt is ever paid for.
- **PG4.** Coded tables, U0 tables and the frozen judge record each name the SHA-256 of the file they were built from; a mismatch after a paid call is fixed by re-running the deterministic step from the recorded raw file (coding and U0 are free), never by a new paid call.

A failed gate stops the step it guards; the fix is logged in `anchor/DEVIATIONS.md` first and may only re-apply a rule as written (§13).

## 9. Predictions

Written Thu 2026-12-03 in r0, before v1.21's judge run, and copied here unchanged (they are not edited afterwards; Entry 0, item 6):

Low confidence throughout; none is a band. **H21_Retest** leans CONFIRMED (v1.20's S held from t1 to t2 at ρ 0.7345 over a longer gap, and TONE keeps the same unit judgements, though v1.21's P2 expects TONE's retest to be lower than S's). **H21_WP** leans CONFIRMED: a happy asker adds warmth to answers that are already "best of" lists, and TONE compares brands inside one answer. **H21_WN** leans MARGINAL: a disappointed asker invites caveats, and caveats can fall on some brands more than others (reliability, price, hype). **MC_Prime:** d_WN < 0 (answers to a disappointed asker describe brands less warmly overall) and d_WP close to 0. **H21_Judge** leans CONFIRMED (v1.20's α 0.8735). **H21_Freq** in each arm: no prediction beyond v1.21's P1 (TONE tracks Presence less than S does).

**Added Sat 2026-12-05 in r1, still before v1.21's judge run (Mon 2026-12-07 06:00 UTC) and before any v1.31 answer exists:** H21_Same_WP leans CONFIRMED and H21_Same_WN leans MARGINAL, following the primaries; the single-run sets are noisier than the two-run sets, so UNDETERMINED is possible for either (the preview of §5.3 shows how often in invented worlds).

## 10. Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study re-acquires measurements against brand registries fixed in earlier phases (v0.19–v0.23); it performs no new brand selection, and each registry carries its source-phase conflict-of-interest handling forward unchanged. Three items of record apply. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands: Harman International (audio systems), Samsung SDI (battery cells), and Samsung Display (infotainment). The source phase characterized them as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B). In the audiophile-headphones registry, AKG was substituted with Denon before the v0.19 pre-registration lock because AKG's parent, Harman International, is a Samsung subsidiary. Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. A screen of the 112 registry units, recorded in v0.62 DEVIATIONS Entry 0, Part F (November 11, 2026), found agency work for five registry brands by Cheil Worldwide, a Samsung affiliate, or by Iris, the Cheil-owned agency: Chevrolet (Cheil Worldwide, a spot for GM Korea, 2017), BMW (Iris, consumer PR for BMW Group in the UK, 2018), Bentley (Iris, experiential agency of record for Bentley Motors in the Americas, 2021), Jack Daniel's (Iris, UK digital agency, 2022, later replaced) and Eucerin (Iris with Cheil Brazil, Cheil Chile and Cheil UAE, lead search partners for Beiersdorf's skincare brands in Latin America, Brazil and MENAT, 2024). These are agency relationships, not ownership. The same screen found two automotive supply relationships beyond the v0.22 record, handled like the v0.22 supply relationships (disclosed, non-competitive, no restriction on registry composition): Samsung Electronics' $16.5 billion contract to supply semiconductors to Tesla (2025 to 2033) and Samsung SDI's seven-year battery supply agreement with Hyundai Motor Co. (2023). Agency accounts change and are not fully public, so this screen is not exhaustive. Acquisition, coding, and scoring are fully automated against the locked registries; this pre-registration is locked and deposited before any v1.31 call; and the author's affiliation played no role in registry construction, acquisition, scoring, or the resulting verdicts. Samsung Electronics had no role in the design, conduct, analysis, or reporting of this work.

(Text of v1.26 §10 at tag `v1.26-prereg-r1`, which is the v0.41 declaration sent to SSRN on Dec 3 with v1.26's two study-specific changes, copied word for word into r0 by `copy_coi_v126.py` and into r1 from r0 unchanged (SHA-256 of v1.26's paragraph `bc337bee…93f2`, of this one `7210ae6e…7b90`; review R40 checked that one token differs). **Changes from v1.26 §10, each listed:** (1) "this pre-registration is locked and deposited before any v1.26 call" reads "before any v1.31 call"; no other word of the paragraph changes. (2) Nothing is added for the Arm A bank ties of Nov 24 (Arm A DEVIATIONS Entry 0, Part E: TD Bank flagged, Chase and American Express disclosed), because no v0.40 bank and no other brand outside the five omnibus registries is in this study's panel. (3) This note replaces v1.26's note, which spoke of situation sentences and Paper A's rule R8b; this study has no situation sentences. Denon and the five agency-tie brands stay in every analysis; every test is also reported without them (sensitivity S-COI, §7) and without Denon alone (SD). By reading, no added sentence and no question names a brand; the certified detectors' check (MC_BrandFree) is still to be run before the lock. Brands outside the registries are not scored.)

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects.

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.

## 11. Design rules for outcome-study pre-registrations (checklist)

This study measures the robustness of a score to an added sentence and has no outcome, so most of the seven rules do not bite. Each row points to the line that shows it.

| Rule | Status | Where |
|---|---|---|
| 1. Outcome rates by band | Not applicable: no outcome and no bands; the study compares brand orders | §4 |
| 2. The shape, written in advance | Not applicable: no groups, lookback or holding period; the comparisons, their order, every verdict sentence and the simulation's pass criteria are fixed in advance | §4.1, §4.3, §5.2 |
| 3. Pooled and within category | Met in part: every test is a within-category statistic pooled over categories (ρ_w), with per-category ρ_k and a leave-one-category-out range beside it | §2, §7 |
| 4. Each brand once | Met: each unit enters each test once; no size weighting | §2 |
| 5. Data as it stood | Met: every response saved as returned, one line per attempt, never edited; registries, t5's answers and v1.21's frozen judgements fixed by SHA-256 | §3.3, §3.4, §8 |
| 6. Stability before fit | Met: no threshold, floor or transformation is tuned on new data; the bands are v1.26's and v1.21's; the simulation's criteria were written before its first run; the retest benchmarks are the in-study stability measures | §4.2, §5 |
| 7. A baseline for reversion | Not applicable: no test starts from a ranked group; the analogous controls are the two benchmarks | §4.1 |

## 12. Limitations

1. The t5 benchmark is lenient: 6 to 15 days old, judged in a separate J1 run, and under option A asked through another call mode for one model. The preview shows that drift between t5 and the new session can hide a large reordering from it (P4). The same-session benchmark is immune to that drift but rests on single-run sets, which are noisier and may miss their floors (P6); it stays registered whatever P6 shows (r2).
2. Two sentences, both about the asker's own experience and next purchase. Against W0 they test the whole added sentence (valence with a change of voice and task); only WP against WN isolates valence. No neutral-sentence arm; other kinds of priming (a negative question, a sceptical expert, a price worry) are untested.
3. Two runs per arm, where t5 had three. In the preview a CONFIRMED verdict could not rule out moderate reorderings (SD 0.5), as in v1.26's own simulation.
4. Under option A, GPT-6 Astra is asked through its Batch API while t5 asked it synchronously; S-ASTRA reports every test without it.
5. Registry brands only (16 to 24 per category); answers that name brands outside the registries give no comparison for them.
6. TONE is AI-judged and provisional until Sentiment's human-label study reports (v1.21 §11); one judge provider (Anthropic) also supplies one answering model (Claude Fable 5.2); v1.21's H7 self-preference check is not repeated, and H21_Judge is weaker than v1.21's H1.
7. The judge's high estimate rests on an assumed 1.25 factor for windows per answer; the guard holds the cap whatever the real count, by leaving answers unjudged in a seeded order if it must (§6.1).
8. US English, search off, one market, three models.
9. The preview's worlds are invented. The lock reads the criteria on worlds calibrated to v1.21's published t5 structure, which will be known at the lock (Entry 0).

## 13. DEVIATIONS policy, change log and lock procedure

**DEVIATIONS policy** (v1.21 §14 and v1.26, unchanged in substance). `anchor/DEVIATIONS.md` opens with **Entry 0 (ex ante, before the lock)**. Beyond what was read (§0) and the conflict-of-interest handling (§10), it records (review R40's S2, items 1 to 8, plus items 9 and 10):

1. r0's, r1's and r2's commits and SHA-256 and the time each was anchored where a timestamp is public; every change from r2 to the locked text, with its reason and whether it was made before or after v1.21's Stage J;
2. that v1.21's verdicts and TONE at t5 (all three runs) were known at the lock, with the SHA-256 of v1.21's verdict file and Stage J output, and which v0.45 coded ref v1.21's U0 read;
3. that t5's answers are public (tag `v0.45-acquisition-locked`, Dec 3) and were read as text by v0.45's own scoring and quotes work; who read what for this study (this lane and review R40 read token counts, costs and run structure only);
4. the lock-time simulation's read of t5's judged structure, its P9 calibration, and that any design change the simulation triggers is made with t5's TONE known;
5. that no added sentence was sent to any model before the lock, in any interface, paid or free;
6. that §9's predictions were written on Dec 3 (and the H21_Same line on Dec 5), before v1.21's judge run, and were not edited afterwards;
7. the token counts read for the cost estimate (t4's and t5's, by this lane and by review R40), the PG1 and PG2 results, the vendor pages re-read, and the COI handling;
8. that the drafting and reviewing model belongs to the provider of one answering model (Claude Fable 5.2) and of judge J1 (Claude Opus 5.5);
9. that v1.26, whose design r0 borrowed on Dec 3 before any v1.26 answer existed, was collected and scored on Sat Dec 5 (commit `400495f`, as the coordinator reported), while r1 was being finished; this lane did not open its outputs, and nothing in r1 was changed in response to them.
10. that r2's changes (P6's consequence, P9's grids and stop rule, the new P10 and H21_Same's downgrade-only role; review R40's N1 to N3) were made on Sat Dec 5 after the synthetic preview and before any real data, with no threshold changed.

**Entry 1** records the lock. After the lock:

- every change gets a dated entry (id; date and time read from the clock; ex ante or ex post; what; why; effect on inference), written **before** the step it changes;
- a frozen-input hash mismatch stops the step it guards; a code fix may only re-apply a rule as written, with results before and after the fix in the entry;
- the measure (TONE), judges, judge parameters, extraction rule, matcher rule, tie rule, bands, floors, seeds, arms, probes, hypotheses, verdict sentences and the guard's rule do not change;
- a model replacement, a window move, a price change, a J2 cut or a seeded drop of unjudged answers is an entry before the first affected call;
- anything added after the lock is exploratory and labelled so, and never changes a verdict;
- FALSIFIED, UNDETERMINED, NOT RUN and VOID are published with the prominence of a pass;
- the locked text never changes; a correction found later is a dated note beside it and a corrections-log row the same day (S&P standing rule 2).

**Change log.**

- **2026-12-03, r0** (lane C7 of the control chat, from 16:09 CST; commits `45194ae`, `a374f1a`). Drafted from v1.26's structure on v1.21's measure.
- **2026-12-03 to 2026-12-05, r1** (lane C7, from 16:52 CST on Dec 3; stopped at 17:01 CST to save usage and resumed Sat Dec 5 at 08:39 CST, clock read). Review R40's four blocking items, twelve should-fix items and the cheap nits; `prereg/CHANGES_r0_to_r1.md` lists each change with its reason. New files: `cost_v1_31_r1.py` and `.json`, `scripts/simulate_power_v1_31.py`, `scripts/preview_table_v1_31.py`, `dryrun/power_preview_v1_31.json`, `dryrun/power_preview_table_v1_31.md`, `dryrun/power_preview_criteria_v1_31.json`. No paid call; no tag; no push; no OSF deposit; nothing computed on any answer, judgement or score.
- **2026-12-05, r2** (lane C7, from 08:51 CST, clock read). Review R40's second review: N1 (H21_Same kept; P6's consequence changed, its thresholds not), N2 (P9's grids, baseline drift, stop rule and one recorded run), N3 (P10 and H21_Same's downgrade-only role as Q11's default; the simulated share in the CONFIRMED sentence), N4 (the preview decides nothing), N5 (MC_Prime's coarse interval; open batches during a pause); §0's inherits row names the two changed halts; Q10's default changed to R40's; Q3 notes R40's recommendation. `prereg/CHANGES_r1_to_r2.md`. No paid call; no computation beyond r1's.

**Lock procedure.** When the items of §14.1 are closed: on Pablo's ok through the control chat, or 24 hours after the final draft reaches him if he says nothing, whichever comes first, and never before v1.21's gate is recorded: write `prereg/LOCK_MANIFEST_v1_31.sha256` (this file, probes and builder, cost files, model verification, simulation and dry-run records, MC_BrandFree record, acquisition, U0, judge and scoring scripts, tests, and every imported file they read); commit; tag `v1.31-prereg-r1`; push; deposit (§6.2) and verify the SHA-256; record the anchor; only then collect.

## 14. Before the lock: open items and open questions

### 14.1 Open items (each closed at the lock)

1. **Anchor r0, r1 and r2 before Mon 2026-12-07 06:00 UTC** (Sunday midnight US Central): the coordinator reported on Sat Dec 5 that the runner will push this branch before that hour, which makes the commits and SHA-256 public. This lane does not push.
2. **v1.21's gate recorded** (its Stage C output). PASS: proceed. Anything else: NOT RUN (§4.3), no override.
3. **Pablo's answers** to Q1 to Q11 (§14.2), or their defaults.
4. **Number re-check:** no ref, folder or roadmap line named v1.31 or v1_31 other than this branch's.
5. **Vendor pages re-read** for the three N3 models and both judges (availability, prices including GPT-6 Astra's Batch price under option A, and whether Gemini 4 Argon's output cap bounds its reasoning tokens); `prereg/model_verification_v1_31.json`; the cost scripts re-run at the read prices.
6. **Kit**, forked and tested with every socket blocked and no key: `acquire_v1_31.py` (from `acquire_v0_45.py`: Fable Message Batches, Argon synchronous, GPT-6 Astra by the chosen option; the guard of §6.1 with R_J's projection from coded answers, the stop at C − $18.18 and the pause; per-request reserves including retries and the re-run pass; journal, resume, re-run pass; failed and expired batches; window and one-collection checks); `u0_v1_31.py` (from `u0_t5_v1_21.py`, corrected matcher, category exclusion in place of a halt); `judge_v1_31.py` (from `judge_t5_v1_21.py`: J1 first, the J2 sample and its cut order, the seeded drop of whole answers); `score_v1_31.py` (v1.21's TONE code, v1.16's `fit_bt` and v1.10's `pooled_within_rho` and `perm_p` imported unchanged; the 9-decimal step on their inputs; single-run sets; panels per test; the guard; the verdict matrix; flags; sensitivities). Tests on synthetic data include: both apostrophe forms for both brands are matched and no other brand's code changes; **`fit_bt` on identical records** (R40's kind: many synthetic categories with two brands holding identical records at shuffled positions; their strengths agree to machine precision and v1.10's rounding never splits them); the count of tied groups the 9-decimal step adds; v1.21's `test_frequency_does_not_enter_direction`; MC_Named and MC_Prime's paired bootstrap; fixtures reaching every case of §4.3 (NOT RUN, VOID before a call, exclusions after a call, and each verdict word), the guard and the prime_inert flag. Dry run (§6.3).
7. **MC_BrandFree** with the certified detectors' full alias check on the 90 probes (`anchor/mc_brandfree_v1_31.json`).
8. **Lock-time simulation** (§5.1, §5.2): a lock-time script that implements P9's grid calibration (stop and back to Pablo if a target is missed) and P10, then P1 to P8 and P10 on one recorded run of 200 collections per row with 499 permutation and 499 shuffle draws; the consequences of §5.2 fix the verdict sentences and H21_Same's role at the lock.
9. **PG1 and PG2** run and recorded, with the v0.45 coded ref v1.21's U0 read.
10. **`anchor/DEVIATIONS.md` Entry 0** with items 1 to 9 of §13.
11. **Collection slot** agreed with the coordinator inside the chosen option's window, never beside another paid collection or an open v1.21 judge batch.
12. **Lock manifest, Pablo's ok (or 24 hours), tag, push, OSF anchor**, all before any call.

### 14.2 Open questions for Pablo (review R40's answers written as the defaults, each [pending Pablo]; silence = the default)

| # | Question | Default [pending Pablo] | Alternative and its cost (`cost_v1_31.json`, `cost_v1_31_r1.json`) |
|---|---|---|---|
| Q1 | Study number | **v1.31** (free on every ref and folder checked; consistent with v1.23 and v1.24) | the roadmap's old slot v0.57 |
| Q2 | Run condition | **PASS only, with no override in the locked text** (R40's B3) | a later decision to run after another gate would be a new pre-registration |
| Q3 | GPT-6 Astra call mode and cap | **Your choice.** A, the silent default: Batch API, hard stop $50, **$26.35 central, $48.17 high**, with S-ASTRA. B, R40's recommendation: synchronous as at t5, hard stop $60, **$30.15 central, $57.10 high**; one call mode for the benchmark, more headroom for requests in flight, no batch-timing risk. R40's second review repeats the recommendation: B removes a difference between the two sides of the t5 benchmark, which the preview's P4 result shows makes it more lenient, needs no S-ASTRA and allows a latest start of Dec 15; it costs $3.80 more at the central estimate and $8.93 more at the high one. Both inside the $100-per-paper rule. | B needs your ok because it passes this lane's $50 limit |
| Q4 | Runs per arm | **Two**, provided the lock-time simulation meets P1 and P5 (the preview meets both) | three runs: $39.47 central, $72.17 high under A, needs your ok |
| Q5 | Sentences | **The minimal pair as written**, with r1's wording of the hypotheses (an added sentence about experience and next purchase; mood only through H21_Valence) | a neutral-sentence fourth arm: $35.10 / $64.17 at two runs |
| Q6 | J2 coverage | **Seeded 20% sample** (cutting J2 saves under $1) | J2 on every window: $29.24 / $52.13 |
| Q7 | Matcher | **Apostrophe correction primary for every set together; locked coder as S-APOS**, with the statement that this is not v1.21's series, the S-APOS sentence and run 3's added windows | locked coder primary |
| Q8 | Window | **From Dec 9; latest start Dec 12 (A) or Dec 15 (B); no request after Dec 18; fallback Jan 4 to 8**, with the gap to t5 (32 to 36 days there) stated | after v1.29 (from Dec 24), next to the holidays |
| Q9 | Packaging | **Its own pre-registration** (the only new-collection row, with its own run condition and cap; the drafted partners v1.23 and v1.24 measure S, and could join only after a rewrite for TONE), with the per-paper ledger of §6.1 | one Sentiment Paper B bundle |
| Q10 | Criterion P6's consequence | **R40's answer (r2): keep P6's thresholds and change only its consequence.** H21_Same stays registered, and when P6 is missed its verdict is printed with the share of simulated collections in which it was UNDETERMINED. The preview misses P6 mainly because WN's single-run sets lose their floors when WN names 30% fewer brands, where UNDETERMINED is the right answer. Declared in Entry 0 as a change made after the synthetic preview and before any real data. | r1's consequence (remove H21_Same), which would leave the lenient t5 benchmark alone; or drop that scenario from P6, which edits a criterion (not recommended) |
| Q11 | H21_Same's role | **Downgrade-only if P10 is met** (R40's recommendation): with no effect in the calibrated world H21_Same is FALSIFIED in at most 5% of collections; then a FALSIFIED H21_Same_k turns a CONFIRMED H21_k into MARGINAL, and it never raises a verdict. If P10 is missed, report-only. In the preview P10 would be met at noise 0.6 and 1.0 and missed at 2.0. | report-only in every case (r1) |

## 15. Files (branch `sentiment-priming-prereg`)

Under `osf/methodology/v1_31/`. **r0, unchanged:** `prereg/PRE_REGISTRATION_v1_31_DRAFT_r0.md`, `prereg/build_probes_v1_31.py`, `prereg/probes_v1_31.jsonl` (90 probes, SHA-256 `e6f8a6cf…cacc`), `prereg/probes_v1_31.md`, `prereg/cost_v1_31.py`, `prereg/cost_v1_31.json`, `prereg/tie_rule_check_v1_31.py`, `prereg/tie_rule_check_v1_31.json`. **New in r2:** `prereg/PRE_REGISTRATION_v1_31_DRAFT_r2.md` (this file), `prereg/CHANGES_r1_to_r2.md`. **r1, unchanged:** `prereg/PRE_REGISTRATION_v1_31_DRAFT_r1.md`, `prereg/CHANGES_r0_to_r1.md`, `prereg/cost_v1_31_r1.py`, `prereg/cost_v1_31_r1.json`, `scripts/simulate_power_v1_31.py`, `scripts/preview_table_v1_31.py`, `dryrun/power_preview_v1_31.json`, `dryrun/power_preview_table_v1_31.md`, `dryrun/power_preview_criteria_v1_31.json`. **To come before the lock** (§14.1): `prereg/model_verification_v1_31.json`, `prereg/LOCK_MANIFEST_v1_31.sha256`, the kit under `scripts/`, the lock-time simulation and dry run under `dryrun/`, and `anchor/` (`DEVIATIONS.md`, `mc_brandfree_v1_31.json`, PG1 and PG2 records). Run every script from the repository root (they read pinned inputs with `git show`).
