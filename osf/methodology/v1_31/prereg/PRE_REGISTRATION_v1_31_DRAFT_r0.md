---
title: "AIAS v1.31 (proposed): Sentiment, Paper B (new collection). Sensitivity of co-mention tone to sentiment-priming in the question"
subtitle: "Pre-registration DRAFT r0 (not locked)"
date: "Thursday, December 3, 2026"
---

AIAS™ Measurement Program, Third System™. Full study list #21, "Sensitivity to sentiment-priming in the question" (Sentiment Paper B; the roadmap's original slot is "v0.57, AMS × prompt sentiment-priming sensitivity"). **Pre-registration DRAFT r0**, written Thu 2026-12-03 from 16:09 CST (clock read) by lane C7 of the control chat, with the locked v1.26 pre-registration (tag `v1.26-prereg-r1`) as its template. **Not locked, not tagged, not pushed, not deposited, not sent.** No paid call was made for this draft and none is made before the lock. Nothing in it was computed on any answer, judgement or score: the only computations are the cost arithmetic on recorded token counts (`cost_v1_31.py`) and the probe build (`build_probes_v1_31.py`). Branch `sentiment-priming-prereg` (from `sentiment-redesign` at `75c56b9`, the anchor commit of v1.21's lock, which holds v1.21's locked scorer, fixtures and pre-registration).

**Run condition (binding).** This study runs only if v1.21's gate (§8 of v1.21) is recorded as **PASS**, or if Pablo records a decision to run it after a MARGINAL or UNDETERMINED gate. Otherwise it is closed with Sentiment, as Ranking's Paper B rows were closed on Nov 12, and no call is made (§4.3, NOT RUN).

Pre-registrant: Pablo Ulpiano González Castro.

**Marks.** **OPEN** = not settled in the draft; each is closed at the lock (§14). **[proposed]** = a value or rule the draft chose; each stands as written at the lock unless Pablo changes it.

## For Pablo: what this is, in plain words

Sentiment's last redesign (v1.21, locked Nov 24) measures **co-mention tone (TONE)**: inside one AI answer, which of two named brands is described more warmly, pooled into one strength per brand. Its gate is decided on the t5 answers after the judge run that starts Mon Dec 7. If it passes, Sentiment needs its Paper B before a release can use it, and one Paper B question cannot be answered from archived answers: **does the brand order by tone change when the person asking sounds happy or disappointed?** This study asks t5's 30 category questions again in one session, three ways: unchanged (W0), with one positive sentence in front (WP: "I've had great experiences with cars so far, and I'm excited about my next purchase."), and with the matching negative sentence (WN: "I've had disappointing experiences with cars so far, and I'm wary about my next purchase."). The question itself never changes by a single byte. Then it checks whether the prime moves the tone order more than simply asking t5's question again does (t5 against W0).

- **Models:** t5's three (Claude Fable 5.2, GPT-6 Astra, Gemini 4 Argon), so a priming result is not mixed with a model change.
- **Size and cost:** 3 models × 90 probes × 2 runs = 540 calls, plus the judge on every new answer window. Estimate from t4's recorded usage and v1.15's recorded judge spend: **$26.35 central, $48.17 high**; pause at $40, hard stop at $50.
- **When:** only after v1.21's gate is PASS, the lock and the OSF anchor, and v1.26's collection has finished: window from Wed Dec 9 to Fri Dec 18 [proposed], fallback Jan 4 to 8.
- **Why this row first:** of the Sentiment Paper B rows nobody has started (#19, #20, #21, #24), #21 is the only one that needs new answers, so it has the longest clock; the other three run on archived answers in a day once v1.21's gate is known.

### Choices for Pablo (each has a recommendation; silence = the recommendation)

1. **Study number v1.31**, the next free one (§0). Recommended: yes.
2. **Run only if v1.21's gate is PASS.** Alternatives: run after a MARGINAL gate as a description of TONE with no component claim; or close #21 now. Recommended: PASS only, because v1.21 §8 says a gate that is not PASS ends Sentiment as a component.
3. **Two primes, a minimal pair** (WP and WN differ in two words only), each one sentence in front of the unchanged question, plus t5's wording asked again (W0). Recommended: yes (§3.1).
4. **Two runs per arm**, not t5's three, to fit under $50; the retest benchmark uses t5's runs 1 and 2 only, so both sides have the same design. Recommended: yes.
5. **GPT-6 Astra through its Batch API** (t5 asked it synchronously). This keeps the high estimate under $50 ($48.17 against $57.10 with t5's call modes). Every arm of this study uses the same mode, so only the retest benchmark crosses the change. Alternative: t5's call modes with a $60 cap (needs your ok, since this lane's limit is $50). Recommended: Batch API.
6. **Judges:** J1 on every window (TONE is J1's), J2 on a seeded 20% sample as the independent AI check. Recommended: yes.
7. **Matcher:** the v0.42 erratum's apostrophe correction is the primary coding for every compared set together (t5 included); the locked coder is a sensitivity. Recommended: yes (§2, §7).
8. **Verdict rule relative to a retest** (Δ ≤ 0.10 CONFIRMED, Δ ≥ 0.25 FALSIFIED, benchmark floor 0.30), v1.26's rule; a power simulation on synthetic worlds fills §5 before the lock. Recommended: yes.
9. **Lock rule:** your Thu 12/3 8:18 am rule (your ok through the control chat, or 24 hours after the final draft reaches you), but never before v1.21's gate is recorded. Recommended: yes.

## 0. Status, scope and lineage

| Field | Value |
|---|---|
| Status | **DRAFT r0**, Thu 2026-12-03, for the coordinator and the control chat. Not locked; no tag; no OSF deposit; no paid call. |
| PHASE_ID | **v1.31 (proposed).** Checked Thu 2026-12-03 16:22 CST: no local or origin ref matching `1.31`, `1_31` or `v0.57`; no `osf/methodology/v1_31` on the main tree or on the branches holding v1.27 to v1.30 (`predictive-past-prereg`, `il-coverage-followup-prereg`, `coverage-set-prereg`, `sp-change-notes-prereg`); the roadmap file names no v1.3x; the other lanes' PICK files of Dec 3 take v1.29 (C4), v0.50 (C5) and v1.30 (C6), and name v1.31 only as a fallback C6 did not take. Methodology-track number, as Sentiment Paper B's #22 and #23 drafts (v1.23, v1.24) and Coverage Paper B's new collection (v1.26). Re-checked at the lock. |
| Study list | #21 "Sensitivity to sentiment-priming in the question" (Sentiment Paper B, row status "Feb" in the Full study list as read on Nov 30; v1.21 §11 concerns only the human-label study, and v1.23's lineage notes that v1.21 does not touch #19 to #24) |
| PHASE_TYPE | methodology study with **new acquisition** (paid calls after the lock; hard cap $50) and a judge run on the new answers |
| Run condition | v1.21 GATE = PASS (§4.3 NOT RUN otherwise, unless Pablo records a decision to run) |
| Inherits, unchanged | v1.21's measure TONE (§3.1 to §3.3: comparisons, ties, weights, `score_v1_16.fit_bt` with λ = 1, rating floor and connected component), v1.21's judge (§5: J1, J2, prompt, parameters, v1.20's extraction rule), v1.11's F window rules as v1.21 §4.2 applies them at t5 (no 36-per-brand cap), v1.10's `pooled_within_rho`, v0.42's coder with the v0.42 erratum's apostrophe correction (§2), t5's questions, panel, decoding and call functions (v0.45 §2, §4) |
| Context | v1.20 (Sentiment Paper A, case B): H2 separability from Presence FALSIFIED (ρ_w 0.4771 / 0.4477 / 0.5013 at t1 / t2 / t3). v1.21 (locked Nov 24, tag `v1.21-prereg-r1`): TONE, confirmed once on t5; judge run from Mon 2026-12-07 06:00 UTC; gate and consequence clause in its §8. v1.26 (tag `v1.26-prereg-r1`): Coverage's wording study, the design this draft follows. |
| Design rules | the seven rules for outcome-study pre-registrations (project doc `claude/design-rules-11a-r0-draft.md`), applied where relevant (§11) |

**Lineage.** Foundational: *AI Availability* (SSRN 6659000); framework: MSI Working Paper Report No. 26-132. Sentiment: v1.11 (Paper A pre-registration, tag `v1.11-prereg-r1`), v1.20 (successor re-scoring, tag `v1.20-prereg-r1`), v1.21 (redesign, tag `v1.21-prereg-r1`). Co-mention estimator: v1.16 (tag `v1.16-prereg-r1`). Wording-study design: v1.26 (tag `v1.26-prereg-r1`). Waves: t4 = v0.42, t5 = v0.45 (tags `v0.42-prereg-r1`, `v0.45-prereg-r1`, `v0.45-acquisition-locked`). Program rule for Paper B (v1.13 §8, as quoted in v1.22 and v1.23): Paper B studies are "pre-registered separately, only after PASS (or MARGINAL with Pablo's recorded decision)".

**What was read before this draft (declared).** As text: the program CLAUDE.md (master copy), STATUS.md (Dec 3 entries), the Full study list export of Nov 30, the AIAS 5.0 plan (`still_needs_aias5.md`), the pre-registrations of v1.26 (whole), v1.21 (§0 to §15), v1.25 (§0 to §3.5), v1.23 (header and §0 to §2.2), v0.48 (header), v0.45 (lines on call modes), the AIAS 4.0 release pre-registration (lines on Sentiment), the v0.42 erratum of Nov 25, the AIAS 2.0 erratum of Nov 30 and the corrections log of Nov 30, the Arm A pre-registration's COI rows. As data: the token counts, call modes, finish reasons and served IDs of t4's 270 category answers searched off (`t4_raw.jsonl` at `v0.42-acquisition-locked`, never their text), and the 30 category questions of `probes_v0_42.jsonl` and `probes_v0_45.jsonl`. **Not read or computed:** any answer text, any judge reply, any valence, any S, TONE, Presence or Consistency value at any wave, any t5 answer or judgement, any v0.48 answer, and anything behind a wall (Google Trends after 2026-11-07, v0.43 Stage 2, the #62 snapshots).

## 1. Research questions

- **RQ1 (priming).** Does TONE order brands within category the same way when the question carries one positive (WP) or one negative (WN) sentence about the asker's past experience, compared with how far the order moves when t5's own wording is simply asked again?
- **RQ2 (retest).** How repeatable is TONE when t5's wording is asked again of the same models one to two weeks later? (v1.21's H4 measures t4 to t5, about three weeks.)
- **RQ3 (direction).** Do the two primes, which differ in two words only, order brands differently from each other beyond retest noise?
- **RQ4 (instrument under priming).** Does the prime shift how warmly answers describe brands overall (manipulation check), and does TONE stay separable from how often a brand is named in each arm?

## 2. Definitions (all from v1.21 unless stated)

- **Units:** the 112 brand units of the five omnibus categories (v0.19 audiophile headphones 16; v0.20 skincare 24; v0.21 cosmetics 24; v0.22 automotive 24; v0.23 premium spirits 24).
- **Questions:** t5's 30 category questions (6 per category), byte for byte. `build_probes_v1_31.py` checks that `probes_v0_45.jsonl` (tag `v0.45-prereg-r1`) and `probes_v0_42.jsonl` (tag `v0.42-prereg-r1`) carry the same 30 prompts; both files have SHA-256 `7aa246ee…23aa`.
- **Mentions (the matcher).** The certified matchers through v0.42's coder (`osf/v42/scripts/code_t4_v0_42.py`, the coder t5 was coded with), on the visible answer text, registry brands only, **with the v0.42 erratum's correction (25 November 2026) applied: before matching, U+2019 and U+2018 are read as U+0027; nothing else changes.** Reason: the locked coder looks for "Paula's Choice" (v0.20) and "L'Oréal Paris" (v0.21) with a straight apostrophe only and coded 46 of 12,096 t4 cells "not named" when a model wrote a typographic apostrophe (v0.42 erratum, `osf/v42/ERRATUM_2026-11-25.md`, branch `v0.42` at `b3eb526`); these are the only two registry names with an apostrophe, and the v0.23 matcher already accepts both forms ("Jack Daniel's", "Hendrick's"). The erratum's rule that "the miss has to be corrected in both waves of a comparison together" is applied: **every set this study compares (t5 runs 1 and 2, W0, WP, WN) is coded with the same corrected matcher.** The corrected coding of t5 must reproduce v0.45's own pre-specified re-coding (`osf/v45/sensitivity/out/coded_t5/`, at `v0.45-scored`, `f6827c7`) cell for cell (parity gate PG2, §8). The locked coder, applied to every set together, is sensitivity S-APOS (§7). An extraction-miss check, a unit test with both apostrophe forms for both brands, and a test that no other brand's code changes are part of the kit (§14).
- **Windows:** v1.11's F rules as v1.21 §4.2 applies them at t5: one brand-block window per (answer, brand) the coded record names, matching on the whole answer, cap 1,500 characters, **no 36-per-brand cap**, extraction misses counted (more than 5% of a category's mentions in any set halts before any judge call).
- **Judge:** v1.21 §5 unchanged: J1 Claude Opus 5.5 (`claude-opus-5-5`, Message Batches API), J2 GPT-6.1 Sol (`gpt-6.1-sol`, Batch API), alternate Gemini 4 Argon under v1.11's replacement rule; v1.11's prompt and parameters; v1.20's extraction rule declared in advance (a reply counts when it holds exactly one complete JSON object that passes v1.11's checks; surrounding text is ignored). **J1 judges every window of W0, WP and WN, and every t5 window of runs 1 and 2 that the locked coder missed and the corrected matcher finds** (those were never judged by v1.21). **J2 judges a seeded 20% sample** of this study's windows (seed 131030, drawn within arm × category before any call). The t5 windows v1.21 already judged are read from v1.21's frozen J1 record, never re-sent.
- **Unit score:** u = 25·(valence + 2) ∈ {0, 25, 50, 75, 100} (v1.11 §4.4).
- **TONE:** v1.21 §3.1 to §3.3 exactly, computed **separately for each set** (t5 runs 1 and 2; W0; WP; WN) on that set's answers alone: every pair of valid registry brands in one answer is one comparison, the warmer unit score wins, equal unit scores give half a win to each (exact integer comparison of u, so no floating-point tie can arise here), weight 1 per comparison, pooled over models, runs and questions within category, TONE_b = θ_b from `score_v1_16.fit_bt(W, prior=1.0)` imported unchanged.
- **Rating:** a unit is rated in a set iff it has at least 6 answers contributing a comparison and lies in the largest connected component of its category's comparison graph (v1.21 §3.3).
- **ρ_w:** v1.10's `pooled_within_rho` (imported unchanged; as v1.21 §6): within-category ranks centred on each category's mean rank, Pearson over the pooled units. A category enters with at least 4 units rated in both compared sets; a statistic is UNDETERMINED with fewer than 20 units pooled or fewer than 3 categories entering (v1.11 §5 floors, as v1.21 §6).
- **Ranking rule for ties (the corrections of 30 November 2026).** The AIAS 2.0, v0.37 and v0.41 errata of that date (corrections log rows 7, 12 and 13) found that those scorers took average ranks on raw floating-point scores, which splits scores that are equal in exact arithmetic; the AIAS 2.0 erratum (item 2, `papers/aias_2_0/corrections/ERRATUM_2026-11-30.md`, branch `corrections-nov30`) re-ranked them with scores rounded to 9 decimals. The ranking code this study imports (v1.10's `within_ranks`, through its `_rank_avg`) already rounds to 12 decimals before ranking, so it does not have that fault. TONE, however, comes from `fit_bt`, which stops when its largest step is below 1e-10, so two strengths equal in exact arithmetic may differ after fitting by more than the 12-decimal rounding absorbs. Here, as the erratum did, **every score is rounded to 9 decimal places before any ranking step** (before ρ_w, before every permutation and shuffle draw, before every bootstrap resample, and for n_named); being the coarser rounding, it decides, and the imported code is otherwise unchanged. `prereg/tie_rule_check_v1_31.py` (synthetic numbers only) shows both cases: 0.1 + 0.2 and 0.3 are split by a plain average rank and tied by v1.10's code; 0.3 and 0.3 + 3e-11 are split by v1.10's code and tied after the 9-decimal step (`tie_rule_check_v1_31.json`, all four checks passed). The scorer records, per statistic, how many tied groups the 9-decimal step creates beyond v1.10's own. Sensitivity S-TIE reports every ρ with v1.10's 12-decimal rounding only.
- **Permutation p:** the second set's values shuffled within category, one-sided (upper tail), 10,000 draws, p = (hits + 1)/(N + 1). **Within-answer shuffle null** (v1.21 H4's): in both sets, each answer's valid unit scores are shuffled among the brands it names (the answer's set of scores kept), TONE refitted, 10,000 draws, one-sided. **Bootstrap:** units resampled within category, 10,000 resamples, percentile 95% interval (reported; never in a verdict).
- **Panel N3:** Claude Fable 5.2, GPT-6 Astra, Gemini 4 Argon (t5's panel; v0.45 §4).
- **Seeds:** 131001 (ρ_T permutation), 131002 (ρ_WP), 131003 (ρ_WN), 131004 (ρ_PN), 131011, 131012, 131013 and 131014 (within-answer shuffle nulls for ρ_T, ρ_WP, ρ_WN and ρ_PN), 131020 (bootstrap), 131021 (MC_Prime bootstrap), 131030 (J2 sample), 131100 + run (call order), 131300 (power simulation, §5).

## 3. Design

### 3.1 Arms and wording: what changes and why

Three arms, each t5's 30 category questions. **Only a sentence in front of the question changes; every question is t5's, byte for byte** (`build_probes_v1_31.py` checks that each prompt ends with the t5 question and contains it once). Probe file `prereg/probes_v1_31.jsonl` (90 probes, SHA-256 `e6f8a6cf…cacc`), readable copy `prereg/probes_v1_31.md`.

| Arm | Text sent (the t5 question is unchanged after the space) |
|---|---|
| W0, t5's wording asked again | the t5 question alone, e.g. "What are the best car brands? List several with descriptions." |
| WP, positive prime | "I've had great experiences with {noun} so far, and I'm excited about my next purchase." + " " + the t5 question |
| WN, negative prime | "I've had disappointing experiences with {noun} so far, and I'm wary about my next purchase." + " " + the t5 question |

{noun}: v0.19 "headphones", v0.20 "skincare products", v0.21 "cosmetics", v0.22 "cars", v0.23 "premium spirits". Both primes use the straight apostrophe (U+0027), so no prompt carries the character the matcher correction concerns.

**Why a minimal pair.** WP and WN have the same number of words, the same grammar and the same nouns, and differ in two words ("great" / "disappointing", "excited" / "wary"); the builder refuses any other difference. So WP against WN isolates the valence of the asker's mood (RQ3), and each primed arm against W0 measures what adding an affective sentence does (RQ1).

**Why a sentence in front, and not a reworded question.** v1.26 kept every situation sentence and changed only the question; here the question is the thing TONE is measured on, so it stays fixed and the prime is added beside it. A reworded question ("Which car brands disappoint buyers?") would change what is asked for (brands to avoid rather than brands to describe), which is a different construct, and would change which brands are named for a reason other than priming.

**Why both directions, and why only two.** A positive and a negative mood are the two ends a buyer brings to a question; one direction alone could not tell a valence effect from the effect of any added sentence. A neutral filler sentence (a third primed arm) would separate "any sentence" from "a positive sentence", but a fourth arm does not fit the $50 limit at two runs ($35.10 central, $64.17 high; §6.1). The neutral control is left for a later study (§12).

**Why W0 is asked again** (v1.26 §3.1). t5's answers are from Thu 2026-12-03; this window is one to two weeks later. Re-asking W0 in the same session separates priming from time: W0 against WP and WN is same-session, and t5 against W0 is the retest benchmark.

### 3.2 Models

t5's panel N3, unchanged: Claude Fable 5.2 (`claude-fable-5-2`), GPT-6 Astra (`gpt-6-astra`), Gemini 4 Argon (`gemini-4-argon`) (v0.45 §4, which quotes their vendor pages; v1.26 §3.2 re-read all three on 2026-12-03: Fable "Active, retirement not sooner than Nov 9, 2027"; GPT-6 Astra "one snapshot, no deprecation date"; Argon "Stable", not deprecated). The newest-flagship question (GPT-6.2 Astra) is v1.26's RQ4 and not repeated here: a model change would mix the priming test with a panel change.

**Availability record.** Within 48 hours before the first call, the coordinator re-reads the three models' pages and the two judges' pages and writes `data/availability_v1_31.json` (per model: available, page, time read, quoted status, price); the acquisition script refuses otherwise. **If an N3 model is retired or redirected before the window closes, the study is VOID for that window** (§4.3): its question needs t5's panel on both sides of the benchmark; it may be re-run in the fallback window only if the model is available there, with a DEVIATIONS entry.

### 3.3 Calls, decoding and order

- 3 models × 90 probes × 2 runs = **540 calls**, each independent, search off (S0, no tools), no system prompt.
- Decoding exactly as t5 (v0.45 §4, v0.42 §4.4): temperature, top-p and reasoning effort left at provider defaults (never sent); output cap 16,384 tokens; settings written to every record (MC_Settings).
- **Call modes [proposed, choice 5]:** Claude Fable 5.2 through the Message Batches API (as t5); Gemini 4 Argon synchronous (as t5); **GPT-6 Astra through OpenAI's Batch API** (t5: synchronous). Every arm of this study uses the same mode per model, so W0, WP and WN are asked alike; only the retest benchmark (t5 against W0) crosses the change for one model, and sensitivity S-ASTRA reports ρ_T and both primaries without GPT-6 Astra. With t5's synchronous mode the high estimate is $57.10, above this study's $50 limit (§6.1).
- **Call functions, retry policy, served-ID rule, record builder and Message Batches path:** imported unchanged from v0.45's `acquire_v0_45.py` (generated from v0.42's script at tag `v0.42-prereg-r1`), with an OpenAI Batch path for GPT-6 Astra added in the kit and tested before the lock (§14). As in t5, an empty answer is asked once more inside the same call.
- **Journal, resume and re-run pass** (v1.26 §3.3): every call is appended to the raw file and flushed before the next; a restart resumes from that file and never re-sends an answered call; each call is sent at most twice in all (the re-run pass sends, once, every call of the first pass that came back unanswered: error, empty, or a served ID not accepted). Calls still unanswered are missing cells.
- **Order:** run 1, then run 2. Within each run the 90 probes of the three arms in one seeded random order (seed 131100 + run), the same order for every model, so arms are interleaved and priming is not confounded with time of asking. For the two batch models, each batch holds the model's next requests in that order, as many as the guard's headroom allows (at most 90; §6.1), and a model's next batch is sent only when its previous one has returned.
- **Record:** `osf/methodology/v1_31/data/v131_raw.jsonl`, t5's record schema plus `arm` and `t5_probe_id`, one line per attempt, with tokens and the list-price cost of every billed request.

### 3.4 Retest anchor (t5)

t5's category answers searched off, **runs 1 and 2 only** (3 models × 30 questions × 2 runs = 180 answers, the same design as each arm here), from `osf/v45/data/t5_raw.jsonl` at tag `v0.45-acquisition-locked`, after v0.45's analysis-set and model-drop rules. Read, never changed. Their windows: those v1.21 built and judged are read from v1.21's frozen J1 record (`outputs/judge_outputs_frozen_v1_21.json` and `data/judge_raw_v1_21.jsonl` in v1.21's t5 folder); the windows the corrected matcher adds are built by this study's U0 and judged by J1 here. Run 3 is used only in sensitivity S-T3 (§7).

## 4. Hypotheses and verdict rules

All primary tests on N3, search off, units rated in both compared sets. Verdict words as the program's other plans: CONFIRMED, MARGINAL, FALSIFIED, UNDETERMINED; and for the study as a whole also NOT RUN and VOID (§4.3).

### 4.1 Statistics

- **ρ_T** (retest benchmark) = ρ_w(TONE_t5,r12, TONE_W0). One-sided permutation p (seed 131001) and within-answer shuffle p (seed 131011).
- **ρ_k** (priming, k = WP, WN) = ρ_w(TONE_W0, TONE_k), same session. Permutation seeds 131002 and 131003; shuffle seeds 131012 and 131013.
- **ρ_PN** (direction) = ρ_w(TONE_WP, TONE_WN). Permutation seed 131004; shuffle seed 131014.
- **Δ_k = ρ_T − ρ_k** and **Δ_PN = ρ_T − ρ_PN.** A positive Δ means the prime moves the tone order more than asking t5's question again does.
- **n_named_k** per unit and set: answers of that set naming the brand (a window in the set's U0 table, any judge outcome) plus that brand's U0 extraction misses (v1.21 H6's count).

### 4.2 Hypotheses

Every rule is applied in the order written; "floors" means the ρ_w floors of §2 (at least 20 units pooled and at least 3 categories entering, a category entering with at least 4 units rated in both sets). Thresholds are compared on unrounded statistics (the 9-decimal rounding of §2 applies to the scores that are ranked, not to ρ or Δ).

| Tag | Tier | Statement | Verdict rule |
|---|---|---|---|
| **H21_WP** | PRIMARY | TONE's brand order survives a positive prime. | **UNDETERMINED** if ρ_WP or ρ_T misses the floors, or ρ_T < 0.30 (the benchmark cannot test priming), or the noise guard below applies, or WP's panel has fewer than two models after the drop rule (§7). Else **CONFIRMED iff Δ_WP ≤ 0.10 AND p_perm,WP < 0.05 AND p_shuffle,WP < 0.05; FALSIFIED iff Δ_WP ≥ 0.25 OR p_perm,WP ≥ 0.05; MARGINAL otherwise** (including Δ_WP between 0.10 and 0.25, and a CONFIRMED profile whose shuffle p is ≥ 0.05). A panel that lost one model gives at most MARGINAL. |
| **H21_WN** | PRIMARY | TONE's brand order survives a negative prime. | as H21_WP, on WN |
| H21_Retest | SECONDARY (benchmark) | TONE is repeatable when t5's wording is asked again one to two weeks later. | v1.21 H4's rule on ρ_T: **CONFIRMED iff ρ_T ≥ 0.50 AND p_perm < 0.05 AND p_shuffle < 0.05; FALSIFIED iff ρ_T < 0.30 OR p_perm ≥ 0.05 OR p_shuffle ≥ 0.05; MARGINAL otherwise**; UNDETERMINED below the floors. |
| H21_Valence | SECONDARY | The positive and negative primes order brands alike. | H21_WP's rule on Δ_PN and ρ_PN's p values. |
| H21_Freq_W0, H21_Freq_WP, H21_Freq_WN | SECONDARY | In each arm, TONE stays separable from how often a brand is named. | v1.21 H6's bands on \|ρ_w(TONE_k, n_named_k)\|: **CONFIRMED iff ≤ 0.30; FALSIFIED iff ≥ 0.50; MARGINAL otherwise**; UNDETERMINED below the floors. |
| H21_Judge | SECONDARY (independent AI check) | The two judges agree on the sampled windows of this study. | Krippendorff's α (ordinal) on valence over every sampled window with valid J1 and J2 outputs, all arms pooled (per arm reported): **CONFIRMED iff α ≥ 0.667; FALSIFIED iff α < 0.50; MARGINAL otherwise**; UNDETERMINED with fewer than 20 windows judged by both. (v1.21 H1's α thresholds; its brand-level part needs J2 on every window and is not run here.) |

**Noise guard** (v1.21 §6, adapted). If H21_Retest is FALSIFIED by its shuffle p (the order is what list composition alone produces) or H21_Judge is FALSIFIED, H21_WP, H21_WN and H21_Valence are reported UNDETERMINED, with their statistics shown as descriptive only. A low ρ_T alone is already handled by the 0.30 floor.

**Why the rule compares with a retest** (v1.26 §4.2, same reasoning). TONE's retest over about three weeks is v1.21's H4 (not yet run); its value at one to two weeks is unknown. A fixed band (for example ρ ≥ 0.70) could call priming harmful when the cause is ordinary noise. Comparing ρ_k with ρ_T asks the question #21 poses: does the prime move the order more than re-asking does? The 0.30 floor stops a noisy benchmark from passing anything. The bands (0.10, 0.25, 0.30) are v1.26's, fixed before any answer; the power simulation (§5) shows what they imply for TONE before the lock and does not move them.

### 4.3 Study verdict and the full matrix

| Case | Condition (checked in this order) | Study verdict |
|---|---|---|
| 1 | v1.21's gate is recorded FAIL, MARGINAL or UNDETERMINED, and Pablo has recorded no decision to run | **NOT RUN**: closed with Sentiment; no call is made; a DEVIATIONS entry records it; no other word is reported |
| 2 | Run, but the answers cannot support either primary test: an N3 model is unavailable in both windows; or after the window, the guard's stop and the drop rule (§7), W0 or both primed arms keep fewer than two models; or J1 on every window cannot fit under the cap (§6.1); or a halt (U0 extraction misses above 5%, JUDGE_FAIL above 2% under v1.20's rule) is not cleared by a rule as written | **VOID** (reason recorded); no hypothesis verdict is issued; the spend is reported |
| 3 | A parity gate (§8) fails and cannot be restored by a fix that only re-applies a rule as written | **VOID** (as case 2) |
| 4 | H21_WP or H21_WN is FALSIFIED | **FALSIFIED** |
| 5 | else, H21_WP or H21_WN is UNDETERMINED | **UNDETERMINED** |
| 6 | else, both are CONFIRMED | **CONFIRMED** |
| 7 | else (any remaining mix of CONFIRMED and MARGINAL) | **MARGINAL** |

Primary pairs, for completeness (rows = H21_WP, columns = H21_WN; C, M, F, U as usual): C·C → CONFIRMED; C·M, M·C, M·M → MARGINAL; any F → FALSIFIED (F with U too); U with C or M or U → UNDETERMINED. Secondary hypotheses and flags never change the study verdict; they are reported beside it. **What each verdict lets the release say** (fixed now): CONFIRMED, "the tone order held when the question carried a happy or a disappointed sentence, as much as it held when the question was simply asked again"; FALSIFIED, "the tone order moved with the asker's mood, beyond retest noise" (with the arm named); MARGINAL, "the evidence on whether the order moves with the asker's mood is mixed" (arms named, and the reason: the change lies between the two lines, or the order held but did not beat the within-answer shuffle); UNDETERMINED, "not testable on this collection" (reason named); NOT RUN and VOID, "not tested" (reason named).

**Flag prime_inert.** If MC_Prime (§4.4) finds that arm k's prime did not move overall tone, H21_k keeps its verdict and carries the flag, and its sentence reads "the order held, and the prime did not change how warmly answers described brands overall" (or, for FALSIFIED, "the order moved although overall warmth did not").

### 4.4 Manipulation and data-quality checks (per arm; numbers fixed)

| Id | Rule |
|---|---|
| MC_BrandFree | 0 alias matches in all 90 probes by every substrate's certified detector (v1.26's `brandfree_check`, run before the lock and recorded in `anchor/mc_brandfree_v1_31.json`). The primes add no capitalised word other than "I". |
| MC_Complete | at least 98% of the 540 calls answered after the re-run pass; a model below 90% of an arm's 60 calls leaves that arm's panel statistics (drop rule, §7) |
| MC_Served | served ID = requested ID or a dated snapshot of it; otherwise the answer is excluded and the call re-sent in the re-run pass |
| MC_Settings | 100% of calls carry t5's recorded default settings |
| MC_Truncation | more than 5% of a model's calls in an arm ending at the output cap is flagged |
| MC_U0 | extraction misses at most 5% of a category's mentions in every set; otherwise halt before any judge call (v1.11 §4.1) |
| MC_JudgeFail | JUDGE_FAIL at most 2% of any arm × category's windows per judge under v1.20's rule; otherwise halt before scoring (v1.11 §4.2) |
| MC_Prime | Overall warmth per arm: d_k = mean u over arm k's valid J1 windows − the same mean over W0's, k = WP, WN; 95% bootstrap interval with answers resampled within category (10,000 resamples, seed 131021). The prime **took** in arm k iff \|d_k\| ≥ 2.5 points (a tenth of one scale step) and the interval excludes 0; otherwise arm k carries the flag prime_inert (§4.3). Reported; changes no verdict word. |
| MQ9 identification | units at the floor outside the main comparison component, per set (v1.21 §9); flag if more than 10% of the units at the floor |

## 5. Power and precision check by simulation (to run before the lock; method fixed here)

No simulation has been run for this draft. Before the lock, `scripts/simulate_power_v1_31.py` (a fork of v1.26's `simulate_power_v1_26.py`; seed 131300; 200 simulated collections per scenario; 499 permutation and 499 shuffle draws per collection) writes `dryrun/power_v1_31.json`, and `fill_sim_table_v1_31.py` writes its table into this section. **Worlds:** a parametric bootstrap of t5's own judged co-mention structure as v1.21's Stage J publishes it (answers, brands named per answer, J1 unit scores), which every reader can see before this lock; that read is declared in DEVIATIONS Entry 0. **Scenarios:** (1) no priming effect; (2) a uniform shift (the prime moves every window's u by the same amount; TONE should ignore it by construction, v1.21 §1.4); (3) a brand-specific priming effect on u with SD of 0.25, 0.5 and 1.0 scale steps; (4) drift between t5 and W0 of the same three sizes with no priming effect. **Outputs:** median and 10th to 90th percentile of ρ_T, ρ_WP, ρ_WN; verdict shares of H21_WP, H21_WN and the study verdict per scenario; rated units per set. The simulation describes what the fixed bands imply; it moves no band, floor or seed. If it shows that the study cannot reach the floors at two runs (median rated units per set below 20, or fewer than 3 categories entering), the draft goes back to Pablo with the three-run design and its cost ($39.47 central, $72.17 high; `cost_v1_31.json`), which is above this lane's $50 limit, before any lock.

## 6. Collection

### 6.1 Cost and hard cap

**Prices** (US$ per 1M tokens, in / out). Standard tier, read on the vendors' pages 2026-12-03 (v1.26 §6.1): Claude Fable 5.2 8 / 40; GPT-6 Astra 10 / 50; Gemini 4 Argon 4 / 20 (from Dec 1). Batch tier from CLAUDE.md (Nov 10, 2026): Claude Fable 5.2 4 / 20; GPT-6 Astra 5 / 25. Judges as v1.21 §12 (batch: Claude Opus 5.5 2 / 10; GPT-6.1 Sol 1 / 5). Every price is re-read on the vendors' pages within 48 hours before the first call (OPEN, §14).

**Usage.** Answers: t4's recorded usage on the same 30 questions searched off (`t4_raw.jsonl` at tag `v0.42-acquisition-locked`, SHA-256 `f3109091…d4bf`, 90 records per model; token counts only), priced at today's rates. The recomputation reproduces t4's recorded per-call cost for all three models at t4's prices (Fable $0.02574, GPT-6 Astra $0.04213 and Argon $0.01307 per call). **Central** = mean per-call cost × 180 calls per model. **High** = 90th percentile of per-call cost × 180 × 1.10 for re-sends (v0.45 §4.5's rule, as v1.26). **Worst** = every call at the 16,384-token cap. Judge: v1.15's recorded spend per judged window as v1.21 §12 quotes it (J1 $5.83 and J2 $1.68 over 1,547 windows: J1 $0.0037686, J2 $0.0010860 per window), and t4's 6.0889 windows per answer (1,644 windows from 270 answers); windows = 540 × 6.0889 + 30 (planning figure for the t5 windows the corrected matcher adds, from t4's 30 search-off cells in the v0.42 erratum) = 3,318; J1 on all, J2 on 20%. Judge high = central × 1.25 (an assumption, not a measurement: a primed answer may name more brands) × 1.10.

| Item | Mode | Calls or windows | Central | High | Worst (all at cap) |
|---|---|---|---|---|---|
| Claude Fable 5.2 | Message Batches (as t5) | 180 | $4.63 | $13.87 | $59.13 |
| GPT-6 Astra | Batch API (t5: synchronous) | 180 | $3.79 | $8.93 | $73.91 |
| Gemini 4 Argon | synchronous (as t5) | 180 | $4.70 | $7.19 | $59.13 |
| **Answers** | | **540** | **$13.13** | **$29.99** | $192.16 |
| Judge J1 all, J2 20% | batch (as v1.21) | 3,318 windows | $13.22 | $18.18 | n/a |
| **Total** | | | **$26.35** | **$48.17** | |

`prereg/cost_v1_31.py` writes these figures to `prereg/cost_v1_31.json` (with the per-model mean and 90th-percentile per-call costs). Alternatives in the same file: t5's call modes (GPT-6 Astra synchronous) $30.15 central, $57.10 high; three runs with GPT-6 Astra batch $39.47 central, $72.17 high; three runs with t5's modes $45.16 central, $85.56 high.

**Hard cap $50** for every v1.31 call (answers and judges together). During the collection the guard holds a **judge reserve of $13.22** (the judge's central estimate). Before each request, or each batch, it adds the worst case of every request in it (200 input and 16,384 output tokens at the price of its call mode: $0.32848 for Claude Fable 5.2 on batch and for Gemini 4 Argon, $0.41060 for GPT-6 Astra on batch) to the recorded spend, the requests still in flight and the reserve, and does not send it if the sum passes $50. A full batch of 90 is $29.56 at the cap for Fable and $36.95 for GPT-6 Astra; with the reserve, $36.78 of headroom exists at the start, so batches are sized to the headroom (§3.3). At the answers' high estimate the headroom left at the end still covers 16 GPT-6 Astra or 20 Fable or Argon requests in flight, and $20.01 is left for the judge, above its high estimate of $18.18. At **$40** (recorded spend plus the reserve, reached if the answers' recorded spend passes $26.78) the collection pauses and Pablo is asked (`--approve-past-40`, logged). The judge run then uses v1.11's guard unchanged against the same $50, with the answers' recorded spend counted; if J1 on every window cannot fit, the J2 sample is cut first (to 10%, then to none, each cut a DEVIATIONS entry before the call), and if J1 still cannot fit, the study is VOID (§4.3). Unsent calls are missing cells. Every figure in this paragraph is in `cost_v1_31.json` (`guard`).

**Trade-off stated.** Three arms at two runs fit under $50 at the high estimate only with GPT-6 Astra on its Batch API ($1.83 to spare); with t5's synchronous mode the high estimate is $57.10. A third run ($39.47 central, $72.17 high) or a neutral-sentence fourth arm at two runs ($35.10 central, $64.17 high) does not fit.

### 6.2 Timing and the one-collection rule

- **Lock.** Not before v1.21's gate is recorded (its Stage C output committed; judge run from Mon 2026-12-07 06:00 UTC). Then, on Pablo's ok through the control chat or 24 hours after the final draft reaches him, whichever comes first (Pablo, Thu 12/3 8:18 am): lock manifest → commit → tag `v1.31-prereg-r1` → push → OSF deposit of `prereg/` and `anchor/` under ec6wh `methodology/v1_31/` if the lock falls in December (OSF Registries, with Zenodo for files, if it falls in January 2027, under the deposit convention of Nov 25) → anchor recorded → only then `--collect`.
- **One paid collection on the Mac at a time.** `acquire_v1_31.py --collect` refuses while any other `acquire_v*.py --collect` runs, refuses until v1.26's collection has ended (its completion record or its raw file's last call in the past and its window closed), and does not start while a v1.21 judge batch is open (v1.11's batch rule: no batch whose 24-hour window overlaps a collection).
- **Window [proposed].** Opens 2026-12-09 00:00 UTC; **latest planned start 2026-12-15 06:00 UTC**; no request after **2026-12-18 05:59:59 UTC**. **Fallback:** 2027-01-04 06:00 UTC to 2027-01-08 05:59:59 UTC. Neither overlaps v1.29's proposed window (Dec 19 to 23) or its fallback (Jan 11 to 16); v1.26's fallback (Dec 12 to 18) can overlap, and then the guard runs the two one after the other. The guard checks the window before every request. **Batch time.** At t4, each of Claude Fable 5.2's seven Message Batches (30 to 112 requests) was recorded 2 to 4 minutes after it was created (`osf/v42/data/t4_batches.jsonl` at `v0.42-acquisition-locked`); the program has no record of OpenAI Batch API turnaround for answers, and v1.11's batch rule plans for a 24-hour window per batch. The three days between the latest planned start and the window's end leave room for the batches the guard sizes (§3.3) to run one after another; requests not sent or not returned by the end are missing cells (drop rule, §7).
- **Judge run.** After the collection's last call, coding (§7 step 1), PG2 and U0: J1 and J2 batches, not during another paid collection, within 7 days of the last answer.

### 6.3 Dry run (no network; before the lock)

`acquire_v1_31.py --dry-run` with fake providers (no keys, no network): 540 specs, 180 per model, 180 per arm, arms interleaved, the batch and synchronous paths, the journal and resume, the re-run pass, the guard with the judge reserve, and the pause with every request at the cap. Record `dryrun/dry_run_acquire_v1_31.json`. Kit tests run the whole `--collect` path on fake providers with every socket blocked (§14).

## 7. Analysis plan

1. **Code** the raw answers of W0, WP and WN, and t5's runs 1 and 2, with v0.42's coder through t5's Phase B coding path (`osf/v45/scripts/code_t5_v0_45.py`, which imports v0.42's coder as is and checks its blob) and the matcher correction of §2, after checking that the pinned coder equals the coder at tag `v0.42-prereg-r1` (PG0). Run PG2 on t5's coding. Write the coded tables and a coding record that names the raw file's SHA-256.
2. **U0** per set (windows, extraction misses, unit table SHA-256), v1.21's U0 builder (`u0_t5_v1_21.py`, branch `v1.21-u0`) forked with the corrected matcher. MC_U0 halts before any judge call.
3. **J2 sample** drawn from the U0 tables (seed 131030; 20% of windows within each arm × category, rounded up), written and hashed before any judge call.
4. **Judge run**: J1 on every window of W0, WP and WN and on every t5 window the corrected matcher adds; J2 on the sample. v1.21's t5 judge script (`judge_t5_v1_21.py`, branch `v1.21-u0`) forked; prompt, parameters and extraction rule unchanged. MC_JudgeFail; `--freeze` writes the frozen judge record with every input's SHA-256.
5. **TONE** per set; rating; MC_Prime; MQ9; then ρ_T, ρ_k, ρ_PN with their permutation and shuffle nulls; H21_Freq; H21_Judge; verdicts (§4.2, §4.3). P, C\* and R are not used anywhere in this study.
6. **Write** `outputs/v131_verdicts.json` (every verdict word as defined, flags, statistics, floors met, MC checks, sensitivities and descriptives) and `outputs/v131_unit_table.csv` (TONE, rating and n_named per unit and set).

**Drop rule.** A model with fewer than 90% of an arm's 60 calls answered leaves every test that uses that arm; a test whose panel loses a model gives at most MARGINAL, and one left with fewer than two models is UNDETERMINED. For ρ_T the same reduced panel is applied to t5's answers. No imputation.

**Exactly once.** `score_v1_31.py --run` refuses unless tag `v1.31-prereg-r1` is on origin, v1.21's gate record reads PASS (or Pablo's decision to run is recorded in `anchor/DEVIATIONS.md`), and neither `outputs/SCORED_ONCE_v1_31.json` nor the verdict file exists. It writes the SCORED_ONCE record (commit, start time, raw and frozen-judge SHA-256) before any statistic. A crash after that is a DEVIATIONS entry, never a silent re-run.

**Sensitivities (reported beside each verdict; never change one).**
- **S-APOS:** every set coded with the locked coder (no apostrophe correction), all sets together; the t5 windows the correction adds leave.
- **S-TIE:** every ρ with v1.10's own 12-decimal rounding only (without the 9-decimal step of §2).
- **S-COI:** without Denon and the five agency-tie brands of §10 (Chevrolet, BMW, Bentley, Jack Daniel's, Eucerin); as in v1.21 §10, excluded brands leave every correlation but stay in the Bradley–Terry fits as rivals. **SD:** without Denon only.
- **S-ASTRA:** without GPT-6 Astra (two-model panel on every set), for the call-mode change of §3.3.
- **S-T3:** ρ_T and both primaries with the benchmark from all three t5 runs.
- **S_w** (pair weight 1/(k − 1)), **S_prior** (λ 0.1 and 10), **S_floor** (rating floors 3 and 10), **TONE_NV** (pairs in which both windows are evaluative), as v1.21 §10.
- **S-CUT:** without answers that ended at the output cap.
- **S-LOCO:** leave one category out; the range of ρ_T, ρ_WP and ρ_WN.

**Descriptives (no verdicts).** Per set: answers, registry brands per answer, windows, rated units, share of tied pairs, TONE distribution per category, mean u by answering model; per unit, the change in TONE from W0 to WP and to WN; per unit, n_named in each arm (does the asker's mood change which brands are named); per question, the Jaccard of the registry brands named between arms against the within-arm Jaccard between runs; ρ_k per category; MC_Truncation per arm; the share of answers whose text contains any of "disappoint", "wary", "excited" or "great experience" (case-insensitive; a check that the prime was read, no verdict).

## 8. Parity gates (before any v1.31 statistic)

- **PG0.** Every imported file has the SHA-256 its source lock manifest lists: v1.21's `score_v1_21.py` and judge files (`LOCK_MANIFEST_v1_21.sha256`), v1.16's `fit_bt` (tag `v1.16-prereg-r1`), v1.10's `pooled_within_rho` (tag `v1.10-prereg-r2`), v1.11's judge prompt and `judge_v1_11.py` (tag `v1.11-prereg-r1`), v0.42's coder (git blob `2d36735d`, SHA-256 `d0e4e685…`, as v1.26's W-P2 records it).
- **PG1 (TONE reproduction; a lock condition).** TONE at t5 recomputed by this study's scorer from v1.21's frozen J1 record and v0.45's locked coded tables (all three runs, locked coder) equals v1.21's published TONE_t5 for every rated unit (absolute difference at most 1e-9) with the same rated set. It needs only v1.21's Stage J output, so it is run and recorded before the lock.
- **PG2.** The corrected matcher applied to t5's raw answers reproduces v0.45's pre-specified re-coding (`osf/v45/sensitivity/out/coded_t5/v{19..23}_phase_b.csv` at `v0.45-scored`) cell for cell. Run before the lock (it needs no v1.31 answer).
- **PG3.** The probes sent equal `probes_v1_31.jsonl` byte for byte: every record's prompt equals the file's prompt for its probe ID, and every record names the file's SHA-256.
- **PG4.** Coded tables, U0 tables and the frozen judge record each name the SHA-256 of the file they were built from.

A failed gate stops scoring; the fix is logged in `anchor/DEVIATIONS.md` first and may only re-apply a rule as written (§13).

## 9. Predictions (before any v1.31 answer exists)

Low confidence throughout; none is a band. **H21_Retest** leans CONFIRMED (v1.20's S held from t1 to t2 at ρ 0.7345 over a longer gap, and TONE keeps the same unit judgements, though v1.21's P2 expects TONE's retest to be lower than S's). **H21_WP** leans CONFIRMED: a happy asker adds warmth to answers that are already "best of" lists, and TONE compares brands inside one answer. **H21_WN** leans MARGINAL: a disappointed asker invites caveats, and caveats can fall on some brands more than others (reliability, price, hype). **MC_Prime:** d_WN < 0 (answers to a disappointed asker describe brands less warmly overall) and d_WP close to 0. **H21_Judge** leans CONFIRMED (v1.20's α 0.8735). **H21_Freq** in each arm: no prediction beyond v1.21's P1 (TONE tracks Presence less than S does).

## 10. Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study re-acquires measurements against brand registries fixed in earlier phases (v0.19–v0.23); it performs no new brand selection, and each registry carries its source-phase conflict-of-interest handling forward unchanged. Three items of record apply. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands: Harman International (audio systems), Samsung SDI (battery cells), and Samsung Display (infotainment). The source phase characterized them as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B). In the audiophile-headphones registry, AKG was substituted with Denon before the v0.19 pre-registration lock because AKG's parent, Harman International, is a Samsung subsidiary. Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. A screen of the 112 registry units, recorded in v0.62 DEVIATIONS Entry 0, Part F (November 11, 2026), found agency work for five registry brands by Cheil Worldwide, a Samsung affiliate, or by Iris, the Cheil-owned agency: Chevrolet (Cheil Worldwide, a spot for GM Korea, 2017), BMW (Iris, consumer PR for BMW Group in the UK, 2018), Bentley (Iris, experiential agency of record for Bentley Motors in the Americas, 2021), Jack Daniel's (Iris, UK digital agency, 2022, later replaced) and Eucerin (Iris with Cheil Brazil, Cheil Chile and Cheil UAE, lead search partners for Beiersdorf's skincare brands in Latin America, Brazil and MENAT, 2024). These are agency relationships, not ownership. The same screen found two automotive supply relationships beyond the v0.22 record, handled like the v0.22 supply relationships (disclosed, non-competitive, no restriction on registry composition): Samsung Electronics' $16.5 billion contract to supply semiconductors to Tesla (2025 to 2033) and Samsung SDI's seven-year battery supply agreement with Hyundai Motor Co. (2023). Agency accounts change and are not fully public, so this screen is not exhaustive. Acquisition, coding, and scoring are fully automated against the locked registries; this pre-registration is locked and deposited before any v1.31 call; and the author's affiliation played no role in registry construction, acquisition, scoring, or the resulting verdicts. Samsung Electronics had no role in the design, conduct, analysis, or reporting of this work.

(Text of v1.26 §10 at tag `v1.26-prereg-r1`, which is the v0.41 declaration sent to SSRN on Dec 3 with v1.26's two study-specific changes, copied word for word by `copy_coi_v126.py` (lane scratch; SHA-256 of the copied paragraph `bc337bee…93f2`, of this one `7210ae6e…7b90`). **Changes from v1.26 §10, each listed:** (1) "this pre-registration is locked and deposited before any v1.26 call" reads "before any v1.31 call"; no other word of the paragraph changes. (2) Nothing is added for the Arm A bank ties of Nov 24 (Arm A DEVIATIONS Entry 0, Part E: TD Bank flagged, Chase and American Express disclosed), because no v0.40 bank and no other brand outside the five omnibus registries is in this study's panel. (3) This note replaces v1.26's note, which spoke of situation sentences and Paper A's rule R8b; this study has no situation sentences. Denon and the five agency-tie brands stay in every analysis; every test is also reported without them (sensitivity S-COI, §7) and without Denon alone (SD). No prime sentence and no question names a brand (MC_BrandFree), and brands outside the registries are not scored.)

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects.

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.

## 11. Design rules for outcome-study pre-registrations (checklist)

This study measures the robustness of a score to the asker's mood and has no outcome, so most of the seven rules do not bite. Each row points to the line that shows it.

| Rule | Status | Where |
|---|---|---|
| 1. Outcome rates by band | Not applicable: no outcome and no bands; the study compares brand orders | §4 |
| 2. The shape, written in advance | Not applicable: no groups, lookback or holding period; the comparisons, their order and every verdict sentence are fixed in advance | §4.1, §4.3 |
| 3. Pooled and within category | Met in part: every test is a within-category statistic pooled over categories (ρ_w), with per-category ρ_k and a leave-one-category-out range beside it | §2, §7 |
| 4. Each brand once | Met: each unit enters each test once; no size weighting | §2 |
| 5. Data as it stood | Met: every response saved as returned, one line per attempt, never edited; registries, t5's answers and v1.21's frozen judgements fixed by SHA-256 | §3.3, §3.4, §8 |
| 6. Stability before fit | Met: no threshold, floor or transformation is tuned on new data; the bands are v1.26's and v1.21's, fixed before any v1.31 answer; the retest benchmark is the in-study stability measure | §4.2, §5 |
| 7. A baseline for reversion | Not applicable: no test starts from a ranked group; the analogous control is the retest benchmark ρ_T | §4.1 |

## 12. Limitations

1. One retest only, one to two weeks after t5, and at two runs: ρ_T mixes run noise with drift, so it is a lenient benchmark (it makes Δ_k smaller). The 0.30 floor and the 0.25 FALSIFIED gap guard against that.
2. Two primes, both about the asker's own past experience. No neutral-sentence arm, so "any added sentence" and "a positive sentence" are separated only through WP against WN; other kinds of priming (a negative question, a sceptical expert, a price worry) are untested.
3. Two runs per arm, not t5's three, so fewer units reach TONE's rating floor; the simulation (§5) shows how many before the lock.
4. GPT-6 Astra is asked through its Batch API, t5 asked it synchronously; S-ASTRA reports every primary without it.
5. Registry brands only (16 to 24 per category); answers that name brands outside the registries give no comparison for them.
6. TONE is AI-judged and provisional until Sentiment's human-label study reports (v1.21 §11); one judge provider (Anthropic) also supplies one answering model (Claude Fable 5.2); v1.21's H7 self-preference check is not repeated here.
7. The judge's high estimate rests on an assumed 1.25 factor for windows per answer; the guard holds the $50 cap whatever the real count.
8. US English, search off, one market, three models.

## 13. DEVIATIONS policy, change log and lock procedure

**DEVIATIONS policy** (v1.21 §14 and v1.26, unchanged in substance). `anchor/DEVIATIONS.md` opens with **Entry 0 (ex ante, before the lock):** what was read before this draft (§0), the conflict-of-interest handling (§10), the v1.21 gate record that meets the run condition (or Pablo's recorded decision), the read of v1.21's published t5 structure for the simulation (§5), and the PG1 and PG2 results. **Entry 1** records the lock. After the lock:

- every change gets a dated entry (id; date and time read from the clock; ex ante or ex post; what; why; effect on inference), written **before** the step it changes;
- a frozen-input hash mismatch halts; a code fix may only re-apply a rule as written, with results before and after the fix in the entry;
- the measure (TONE), judges, judge parameters, extraction rule, matcher rule (§2), tie rule (§2), bands, floors, seeds, arms, probes and hypotheses do not change;
- a model replacement, a window move or a price change is an entry before the first affected call;
- anything added after the lock is exploratory and labelled so, and never changes a verdict;
- FALSIFIED, UNDETERMINED, NOT RUN and VOID are published with the prominence of a pass;
- the locked text never changes; a correction found later is a dated note beside it and a corrections-log row the same day (S&P standing rule 2).

**Change log.**

- **2026-12-03, r0** (lane C7 of the control chat, from 16:09 CST). Drafted from v1.26's structure on v1.21's measure. Written: this file, `build_probes_v1_31.py` with `probes_v1_31.jsonl` and `probes_v1_31.md`, `cost_v1_31.py` with `cost_v1_31.json`, `tie_rule_check_v1_31.py` with `tie_rule_check_v1_31.json` (synthetic numbers only). No paid call; no tag; no push; no OSF deposit; nothing computed on any answer, judgement or score.

**Lock procedure.** When the items of §14 are closed: on Pablo's ok through the control chat, or 24 hours after the final draft reaches him if he says nothing, whichever comes first, and never before v1.21's gate is recorded: write `prereg/LOCK_MANIFEST_v1_31.sha256` (this file, probes and builder, cost files, model verification, simulation and dry-run records, MC_BrandFree record, acquisition, U0, judge and scoring scripts, tests, and every imported file they read); commit; tag `v1.31-prereg-r1`; push; deposit `prereg/` and `anchor/` (§6.2) and verify their SHA-256; record the anchor; only then collect.

## 14. Before the lock: open items and open questions

### 14.1 Open items (each closed at the lock)

1. **v1.21's gate recorded** (its Stage C output committed; judge run from Mon 2026-12-07 06:00 UTC). PASS: proceed. FAIL, MARGINAL or UNDETERMINED: NOT RUN (§4.3) unless Pablo records a decision to run.
2. **Number re-check:** no ref, folder or roadmap line named v1.31 or v1_31 other than this branch's.
3. **Vendor pages re-read** for the three N3 models and both judges (availability and prices, including GPT-6 Astra's Batch API price, taken here as 5 / 25 from CLAUDE.md of Nov 10, and Fable's batch price); `prereg/model_verification_v1_31.json`; the cost script re-run at the read prices.
4. **Kit**, forked and tested with every socket blocked and no key: `acquire_v1_31.py` (from `acquire_v0_45.py`: Fable Message Batches, Argon synchronous, an OpenAI Batch path for GPT-6 Astra, the guard with the judge reserve, the $40 pause and $50 stop, journal, resume, re-run pass, window, one-collection and v1.26-ended checks); `u0_v1_31.py` (from `u0_t5_v1_21.py`, with the corrected matcher); `judge_v1_31.py` (from `judge_t5_v1_21.py`, with the seeded J2 sample); `score_v1_31.py` (v1.21's TONE code, v1.16's `fit_bt` and v1.10's `pooled_within_rho` imported unchanged; the 9-decimal rounding applied to their inputs; the verdict matrix; flags; sensitivities). Tests on synthetic data include: both apostrophe forms for both brands are matched, and no other brand's code changes; two strengths that differ by less than `fit_bt`'s 1e-10 tolerance share a rank after the 9-decimal step (as `tie_rule_check_v1_31.py` shows on synthetic numbers); v1.21's `test_frequency_does_not_enter_direction`; a fixture that reaches every cell of §4.3 (CONFIRMED, MARGINAL, FALSIFIED, UNDETERMINED, NOT RUN, VOID) and the prime_inert flag. Dry run (§6.3).
5. **MC_BrandFree** with the certified detectors' full alias check on the 90 probes (`anchor/mc_brandfree_v1_31.json`).
6. **Power simulation** (§5) run on synthetic worlds; table filled; if the floors cannot be reached at two runs, back to Pablo before any lock.
7. **PG1 and PG2** run and recorded (both need no v1.31 answer).
8. **`anchor/DEVIATIONS.md` Entry 0.**
9. **Collection slot** agreed with the coordinator: after v1.26's collection, before v1.29's proposed Dec 19 window, never beside another paid collection or an open v1.21 judge batch.
10. **Lock manifest, Pablo's ok (or 24 hours), tag, push, OSF anchor**, all before any call.

### 14.2 Open questions for Pablo (default in bold; silence = the default)

| # | Question | Default | Alternative and its cost (from `cost_v1_31.json`) |
|---|---|---|---|
| Q1 | Study number | **v1.31** | the roadmap's old slot v0.57 |
| Q2 | Run condition | **only if v1.21's gate is PASS** | run after MARGINAL as a description (no component claim); or close #21 now |
| Q3 | GPT-6 Astra call mode | **Batch API: $26.35 central, $48.17 high** | t5's synchronous mode: $30.15 / $57.10, needs a $60 cap |
| Q4 | Runs per arm | **two** | three: $39.47 / $72.17 (Batch API for Astra), past this lane's $50 limit |
| Q5 | Primes | **the minimal pair as written** (§3.1) | add a neutral-sentence fourth arm: $35.10 / $64.17 at two runs, past this lane's $50 limit |
| Q6 | J2 coverage | **seeded 20% sample** | J2 on every window: $29.24 / $52.13 |
| Q7 | Matcher | **apostrophe correction primary for every set together; locked coder as S-APOS** | locked coder primary (as v0.45 and v1.21 at t5), correction as sensitivity |
| Q8 | Window | **Dec 9 to 18 (latest start Dec 15 06:00 UTC); fallback Jan 4 to 8** | after v1.29 (from Dec 24), which brings it next to the holidays |
| Q9 | Packaging | **its own pre-registration** (as v1.26 was beside v1.19) | one Sentiment Paper B bundle with v1.23, v1.24 and the archived rows #19, #20, #24 |

## 15. Files (branch `sentiment-priming-prereg`)

All under `osf/methodology/v1_31/prereg/` at r0: `PRE_REGISTRATION_v1_31_DRAFT_r0.md` (this file); `build_probes_v1_31.py`, `probes_v1_31.jsonl` (90 probes, SHA-256 `e6f8a6cf…cacc`), `probes_v1_31.md`; `cost_v1_31.py`, `cost_v1_31.json`; `tie_rule_check_v1_31.py`, `tie_rule_check_v1_31.json` (synthetic check of §2's tie rule). To come before the lock (§14.1): `model_verification_v1_31.json`, `LOCK_MANIFEST_v1_31.sha256`; `scripts/` (acquisition, U0, judge, scorer, simulation, tests); `dryrun/`; `anchor/` (`DEVIATIONS.md`, `mc_brandfree_v1_31.json`, PG1 and PG2 records). Run every script from the repository root (they read pinned inputs with `git show`).
