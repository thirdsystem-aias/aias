---
title: "AIAS v1.29: Coverage, Paper B (new collection). Sensitivity to the choice of situation set, with an independently authored parallel set (#32b)"
subtitle: "Pre-registration DRAFT r0 (not locked)"
date: "Thursday, December 3, 2026"
---

AIAS™ Measurement Program, Third System™. Full study list #32, second half ("#32b" in v1.19 §3.3 and decision D3). Pre-registration **DRAFT r0**, written Thursday 2026-12-03 between 3:24 and 3:59 pm CT (clock read) by lane C4 of the control chat. **Not locked, not tagged, not pushed, not deposited, not sent.** No model was called and no Coverage answer was read for this draft; every number below is copied from a named locked file or computed by a script in `prereg/` and labelled as an estimate (§5, §6). Branch `coverage-set-prereg` (from tag `v1.26-prereg-r1`, commit `f0eff7d`; §0 says why).

Pre-registrant: Pablo Ulpiano González Castro.

**Marks.** **OPEN** = not settled in this draft; each is closed at r1 or at the lock (§15). **[proposed]** = a value or rule the draft chose; each stands as written at the lock unless Pablo changes it.

## For Pablo: what this is, in plain words

Coverage (AIAS 3.0's third part) measures in how many buying situations AI models name a brand. Paper A (v1.12, PASS) asked 14 situations per category, all written by one model on one day (v1.12 R10). Paper B's re-analysis (v1.19) re-split those 14 situations in all 64 balanced ways and found that the brand order depends partly on which situations are in the set: H32_SetSampling MARGINAL (median Spearman–Brown reliability 0.459, P10 0.172; Paper A's own split sat at the 94th percentile). v1.19 left the other half of #32 for later because it needs new answers: does the order hold on a **second set of situations written independently** of Paper A's?

This draft does that. A model outside the panel writes a parallel set under Paper A's own rules (R1 to R9: 7 cue types, 2 situations each, 14 per category), without seeing Paper A's set; a model of another provider checks the rules, blind. Then Paper A's three models answer both sets in one session, three runs, and the study compares the brand order on the parallel set with the order on Paper A's set.

- **Models:** Paper A's primary panel N3 (Claude Fable 5.2, GPT-6 Astra, Gemini 4 Argon). Set author: GPT-6.2 Sol (not a panel arm). Rule checker: Claude Sonnet 5.5.
- **Size and cost:** 3 models × 145 probes × 3 runs = 1,305 calls, plus at most 30 small calls to build the set. **Estimate $29.59 central, $45.59 high** (from Paper A's recorded usage at Dec 3 prices; `prereg/cost_v1_29.py`); pause at $45, hard stop at $50 [proposed].
- **When:** after this study's lock, its OSF anchor and the set's anchor, and after the Coverage collections ahead of it (v1.26 Dec 4 to 11; v1.28 planned Dec 14 to 18): first call not before Sat Dec 19 [proposed]; fallback Jan 11 to 16.
- **What to expect** (estimate, §5): if the parallel set behaves like a random re-split of Paper A's situations, the primary lands MARGINAL about half the time; it is CONFIRMED in about 8 of 10 collections only if the two sets agree as well as Paper A's own split did.

### Choices for Pablo (each has a recommendation; silence = the recommendation)

1. **Study number v1.29**, the next free methodology number after today's drafts v1.27 and v1.28. Recommended: yes; the coordinator re-checks before the tag because other lanes are drafting today.
2. **An AI-authored parallel set** in place of the "independently, human-authored set" that v1.12 R10 named. A human author would be Pablo (ruled out by the Nov 21 rule: no hand steps) or outside participants (human-subjects work, outside this study). Recommended: AI author GPT-6.2 Sol, blind to Paper A's set, plus a blind AI rule check by another provider (§3.1). Alternative: hold #32b for human authors.
3. **Order of steps:** the authoring procedure is locked first (r1), the set is generated after the lock and anchored before any collection call (§3.1, §6.2). Recommended: yes, so nobody can tune the set after seeing it. Alternative: generate it before r1 and freeze it inside the lock.
4. **Paper A's set re-asked in the same session (arm P0).** Recommended: yes; without it set and time are mixed. It costs about half the collection. Alternative: use v1.26's W0 answers (Paper A's set, asked Dec 4 to 11) in place of P0, for $15.43 central and $26.03 high (`cost_v1_29.json`, key `variant_without_P0_not_chosen`; estimate), with set and about two weeks of drift mixed.
5. **N3 only**, no newest-flagship arm (v1.26 covers GPT-6.2 Astra). Recommended: yes, to stay under $50.
6. **Study cap $50, pause $45** [proposed], below the program's $100 and $80. Recommended: yes; the high estimate is $45.59 because it counts every set-building call at the output cap.
7. **One primary (H32b_Parallel)** with Paper A's reliability bands (0.50 and 0.30, as v1.19's H32_SetSampling); the "same situation universe" comparison (H32b_SameUniverse) is secondary until its own simulation exists (§5, §15). Recommended: yes.
8. **Window** (§6.2): first call not before 2026-12-19 06:00 UTC and only after v1.28's (or, if v1.28 does not collect in December, v1.26's) completion record; no request after 2026-12-23 05:59 UTC; fallback 2027-01-11 06:00 UTC to 2027-01-16 05:59 UTC. Recommended: yes.
9. **Buyer-weighted situations** (the other item of v1.12 §10's CEP-set study) stay out: the program has no buyer data. Recommended: list as not covered.

## 0. Status, scope and lineage

| Field | Value |
|---|---|
| Status | **DRAFT r0**, Thu 2026-12-03, local commit on branch `coverage-set-prereg` only. Nothing locked, tagged, pushed or deposited. |
| PHASE_ID | **v1.29 (proposed; choice 1).** Checked Thu 2026-12-03 between 3:42 and 3:45 pm CT (clock reads at 3:42:08 and 3:45:20 bracket the check): no local or origin tag `v1.29*`; no branch name containing `v1.29`, `v1_29` or `1.29`; no commit on any ref touches `osf/methodology/v1_29`; today's drafts hold v1.27 (`predictive-past-prereg`, #60) and v1.28 (`il-coverage-followup-prereg`, #35); the roadmap file (`aias_roadmap_ssot.md`) reserves no v1.2x number (its v1.NN rows are unnumbered). Lanes C5 (#62) and C6 (A4, A5) were drafting at the same time and had not named an ID in their `PICK.txt` files when read (in the same interval). OSF `methodology/` was not checked (no OSF call). The coordinator re-checks before the tag. |
| Study list | #32 "Sensitivity to the choice of situation set" (Coverage Paper B). Its row reads "Still to do: the half that needs new answers (pre-registration §3.3, D3)". v1.19 §3.3: "The independently, human-authored parallel set of situations and situation weights from buyer data (v1.12 §10) need new answers and buyer data. They are deferred to a later pre-registration (#32b) with its own collection under the $100 rule." This draft is #32b for the parallel set; buyer weights stay out (choice 9). |
| PHASE_TYPE | methodology study with **new acquisition**: a declared set-building step (§3.1) and a paid collection after the lock (study cap $50, §6.1) |
| Branch and base | `coverage-set-prereg`, from tag `v1.26-prereg-r1` (commit `f0eff7d`). Why this base: it holds every Paper A file this study imports, at the commit v1.26 pinned (`v1.12` at `fa84a34`: locked CEP sets, probes, coder pin, scorer, raw answers, coded mentions, verdicts and unit table), and v1.26's locked collection kit (`acquire_v1_26.py`, `score_v1_26.py`, guard, journal, window and one-collection checks), which this study forks under the program's phase-copy pattern. v1.26 is also the template's own lock. origin/main is stale since May and holds none of these files. |
| Inherits, unchanged | Paper A (tag `v1.12-prereg-r1`, commit `49efc47`): units, registries, coder (v0.42's `code_t4_v0_42.py`), Cov\* definition and floors, ρ_w, permutation p, bootstrap, n floor, MC_Situation, C0 controls, question sentences, call functions. v1.19 (tag `v1.19-prereg-r1`, commit `4bc4ce4`): the 64 balanced splits and the H32_SetSampling statistic (`split_codes`, `split_parts`, `h32_set_sampling` in `score_v1_19.py`, SHA-256 `7bbf6b1c…4242`). v1.26 (tag `v1.26-prereg-r1`): journal, resume, re-run pass, guard, availability record, one-collection rule. |
| Context (published values) | Paper A (`v112_verdicts.json`, SHA-256 `0c70bde1…c992`): gate PASS; H1 ρ_w(Cov\*, P) 0.055 (n 51), H3 ρ_w(Cov\*, π_cov) 0.046 (n 51), H4 split-half r 0.477 (n 42). v1.19 (`v119_verdicts.json`, SHA-256 `bf363060…6776`): H32_SetSampling MARGINAL (median r 0.298, Spearman–Brown rel 0.459, P10 0.172, Paper A's split at the 93.75th percentile); H32_CueType CONFIRMED (1 of 7 cue types below the reference P5). |
| Design rules | the seven rules for outcome-study pre-registrations (project doc `claude/design-rules-11a-r0-draft.md`, as v1.26 §11), applied where relevant (§11) |

**Why #32b and why now (the pick, five lines).** (1) #32 is a Full study list row toward AIAS 6.0 whose second half nobody has started (no branch, tag, OSF folder or draft; today's lanes took #60, #63, #35, #62, A4 and A5). (2) It tests the part that passed its gate and was released (Coverage, AIAS 3.0), where v1.19 left a MARGINAL: the brand order moves with the situation set. (3) It needs no human subjects and about $30 of calls (high estimate $45.59, under $50). (4) Nothing blocks it: Paper A passed, v1.19 deferred it in writing to "a later pre-registration with its own collection", and it fits the one-collection queue after v1.26 and v1.28. (5) A6 (Grounding on v0.40's search-on arm) was weighed and left: at most 16 or 17 brands could reach v1.13's floor of 6 grounded answers in v0.40's 96 search-on recommendation answers (answers naming each brand, counted by `prereg/pick_check_a6_v1_29.py` from v0.40's published `v40_coded_answers.csv` and `v40_mentions.csv` at branch `v0.40-report-r3`, SHA-256 `cd5bd026…9468` and `0a83b397…fffe`: 17 entities named in at least 6 answers, Hawaiian counted apart from Alaska; no search record, source or citation field read), below v1.13's 30-unit floor, and v1.22's decision C6 already makes v0.40 a descriptive appendix.

## 1. Research questions

- **RQ1 (parallel set).** Does Cov\* order brands within category the same way on an independently authored set of 14 situations per category as on Paper A's set, both asked in the same session?
- **RQ2 (authoring beyond sampling).** Is any loss of agreement larger than the situation sampling inside one set predicts (v1.19's 64-split reliability, computed on both sets in this session)?
- **RQ3 (retest).** How repeatable is Cov\* on Paper A's set when it is asked again about five weeks after Paper A?
- **RQ4 (instrument on the new set).** On the parallel set, do situations still change which brands are named (MC_Situation), and does Cov\* stay separable from the brand's naming rate and from Presence (Paper A's H3 and H1)?

## 2. Definitions (all from Paper A unless stated)

- **Units:** the 112 brand units of the five omnibus categories (v0.19 audiophile headphones 16; v0.20 skincare 24; v0.21 cosmetics 24; v0.22 automotive 24; v0.23 premium spirits 24), Paper A §2.1. Registry brands only. Rare Beauty is two units, as in Paper A.
- **Sets.** **S_A** = Paper A's 70 CEPs (`probes_v1_12.jsonl`, SHA-256 `79fc981b…349e`; `cep_sets_v1_12.md`, SHA-256 `a9f3aef6…9161`). **S_B** = the parallel set built by §3.1: 14 CEPs per category, 2 per cue type W, labelled A and B (rule R2). A CEP of S_B is matched to S_A only by category and W; no CEP of S_B is meant to restate one of S_A.
- **Arms.** **P0** = S_A's 70 CEP probes, asked again in this session with Paper A's question sentence. **P1** = S_B's 70 CEP probes with the same question sentence. **C0** = Paper A's 5 situation-free control probes (one per category), asked once per run and model and shared by both arms for MC_Situation.
- **Mentions:** Paper A §2.3: v0.42's certified coder on the visible answer text with URLs removed (git blob `2d36735d`, SHA-256 `d0e4e685…8220`).
- **Cov\*:** Paper A §2.4 exactly (β against the situation-blind Rasch-type null, leave-b-out δ, mean over the panel's models with n ≥ 1; rated iff n_b ≥ 14 and at least 2 of the 3 panel models name the brand). Computed **separately for each arm**, on that arm's answers and that set's 14 CEPs per category. π_cov likewise.
- **rel̃ (within-set reliability):** v1.19 §3.1 exactly, applied to one arm: the 64 balanced splits of a set's 14 CEPs into halves of one CEP per W; per split r_s = ρ_w(Cov\*_half1, Cov\*_half2) by Paper A's H4 rule (own δ per half, floor 7); r̃ = the median over splits that meet the n floor; rel̃ = 2r̃/(1 + r̃).
- **ρ_w:** Paper A §2.5 (within-category average ranks centred on the category mean rank, Pearson over all pooled units; categories with at least 5 units in the comparison; n floor 30 units and 3 categories). Permutation p: the second variable permuted within category, 10,000 draws. Bootstrap: units within category, 10,000 resamples, percentile 95% interval (reported; verdicts use point estimates).
- **P (Presence, for H32b_Sep_Presence):** Paper A's comparator column `P_comparator` of `v112_unit_table.csv` (t4, N3, S0; SHA-256 `06b78750…97b0`), the P that AIAS 3.0 released.
- **Seeds:** 129001 (H32b_Parallel), 129002 (H32b_SameUniverse: split permutations, then the Δ_A bootstrap), 129003 (H32b_Retest), 129004 (H32b_Sep_Naming), 129005 (H32b_Sep_Presence), 112020 (bootstrap intervals, Paper A's), 129100 + run (call order), 129201 to 129205 (order of the items shown to the checker, one per category), 129300 (precision check, §5).

## 3. Design

### 3.1 The parallel set S_B: who writes it, under which rules, and how it is frozen

**Rules.** S_B obeys Paper A's rules R1 to R9 word for word (`cep_sets_v1_12.md` §2) and the same cue-type definitions (§1 there): one cue per CEP (R1); 2 CEPs per W per category, labelled A and B (R2); one first-person sentence of at most 20 words, situation only (R3); brand-free (R4); no segment labels, country of origin, spirit type or vehicle sub-type (R5); no Presence frame or superlative (R6); category-wide, with Paper A's category nouns (R7); automotive asks for brands to buy new and excludes used-car situations, and headphone situations stay inside audiophile listening (R8); responsible content (R9). R10 (authoring record) and R11 (freeze) are replaced by the procedure below.

**Author (choice 2).** GPT-6.2 Sol (`gpt-6.2-sol`), one call per category, through the Responses API with provider defaults (no temperature, top-p or reasoning parameter sent), no tools, no system prompt; the prompt is Appendix A, verbatim. Why this model: it is not a panel arm (N3 is Fable 5.2, GPT-6 Astra, Argon), it is not the model that wrote S_A (Claude Opus 5.5, v1.12 R10), and OpenAI's changelog records its release with no restriction stated (`model_verification_v1_26.json`, read 2026-12-03: "Nov 17 [2026]: 'Released GPT-6.2 Astra and GPT-6.2 Sol.'"; pricing page: $2.00 / $10.00 per 1M tokens). **OPEN**: its own model page is read at r1. Disclosure: it shares a provider with one panel arm (GPT-6 Astra). The prompt gives the rules, the cue-type definitions and the category noun; it never shows S_A, any registry, any brand list or any answer.

**Checks (no human step; Pablo's rule of Nov 21, 2026).**

1. *Deterministic checks* by `build_parallel_set_v1_29.py` (to be written for r1): R2 count and A/B balance per W; R3 word count ≤ 20 and a first-person word (I, I'm, I've, I'll, my, me, we, we're, our, us); R4 by MC_BrandFree (every substrate's certified detector, all registry aliases, plus Paper A's non-registry list: Samsung, Galaxy, AKG, JBL, Harman, Apple, AirPods, Bose, Beats); R5 and R6 by the term lists of `cep_sets_v1_12.md` R5 and R6 (whole-word, case-insensitive), plus the spirit types of the v0.23 registry, "SUV" and "electric car", and, for automotive only, "used" and "pre-owned" (R8a).
2. *Blind AI rule check* by Claude Sonnet 5.5 (`claude-sonnet-5-5`, another provider than the author), one call per category, provider defaults, no tools; prompt in Appendix B, verbatim. It sees the rules and that category's 14 S_B sentences with their W labels, never S_A or the author's identity. It returns one JSON object per CEP: `{"id", "R1", "R3", "R5", "R6", "R7", "R8", "R9", "pass", "reason"}`. Extraction rule, fixed now (the Nov 12 lesson on strict JSON): the reply counts if it contains exactly one complete JSON array of 14 objects with these keys; surrounding text is ignored; a reply without one is asked again once, then counts as "fail" for every CEP of that category.
3. *Decision rule (no tiebreak by a person).* A CEP passes only if every deterministic check passes and the checker marks `"pass": true`. A failed CEP is written again by the author (same prompt plus Appendix A's regeneration line, naming the slot, the rule ids that failed and the category's accepted sentences), at most twice per slot. A slot still failing after two rewrites sends the whole category back to the author once. If a category still fails, set building stops: the study is **VOID before collection** (§4.4) and the record goes to Pablo.
4. *Agreement record.* For every CEP: deterministic result, checker result, and the agreement between the two on the rules both check (R5, R6), as a share and Cohen's κ; reported, never a verdict input.

**Freeze and anchor (choice 3).** Set building runs once, after this study's lock tag is on origin and its OSF anchor exists. It writes `postlock/parallel_set_v1_29.json` (every call as sent and returned, the accepted 70 CEPs with W, label, category and SHA-256) and `postlock/probes_v1_29.jsonl` (P0, P1 and C0 probes, built by the locked `build_probes_v1_29.py` from S_A, S_B and Paper A's question sentences). Both are recorded in `postlock/DEVIATIONS_continued_v1_29.md` (an ex ante entry with their SHA-256; the locked `anchor/DEVIATIONS.md` keeps its tagged bytes, as v1.13, v1.21, v1.22 and v1.25 did) and deposited on OSF before the first collection call; `acquire_v1_29.py --collect` refuses otherwise. After that no CEP changes.

**Overlap with S_A (descriptive).** For each S_B CEP, the largest token-set Jaccard index (lower case, stop words of a fixed 60-word English list removed) with the S_A CEPs of the same category; values ≥ 0.50 are flagged (MC_Overlap). Flagged CEPs stay in the primary analysis (overlap is part of sampling situations from one universe) and are removed in sensitivity S7.

### 3.2 Models

Collection panel **N3**, Paper A's primary panel, so that a set effect is not mixed with a model change. Status as read on 2026-12-03 for v1.26 (`model_verification_v1_26.json`), to be re-read at r1:

| Provider | Model (ID) | Role | Status read 2026-12-03 (v1.26 record) |
|---|---|---|---|
| Anthropic | Claude Fable 5.2 (`claude-fable-5-2`) | N3 | active, retirement not sooner than Nov 9, 2027; $8 / $40 |
| OpenAI | GPT-6 Astra (`gpt-6-astra`) | N3 | one snapshot, no deprecation date; $10 / $50 |
| Google | Gemini 4 Argon (`gemini-4-argon`) | N3 | GA Oct 13, 2026, stable; $4 / $20 from Dec 1 |
| OpenAI | GPT-6.2 Sol (`gpt-6.2-sol`) | set author | released Nov 17, 2026; $2 / $10 |
| Anthropic | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | rule checker | $2 / $10 in the program's price list of Nov 10 (CLAUDE.md); **OPEN**: not in the v1.26 record, to be read on the vendor page at r1 |

**Availability record.** Within 48 hours before the first collection call the coordinator re-reads the three N3 pages and writes `data/availability_v1_29.json`; `--collect` refuses otherwise (v1.26 §3.2). A model retired or redirected before or during the window: v0.45 §4.3's replacement rule, with a DEVIATIONS entry before the replacement's first call.

### 3.3 Calls, decoding and order

- 3 models × 145 probes (P0 70, P1 70, C0 5) × 3 runs = **1,305 calls**, each independent, S0 only (no tools), no system prompt.
- Decoding exactly as Paper A §6.4 and v1.26 §3.3: no temperature, top-p, top-k or reasoning-effort parameter; maximum output 16,384 tokens; settings written to every record (MC_Settings); all three models synchronous.
- Call functions, retry policy, served-ID rule, settings record and pause between calls: imported unchanged from Paper A's `acquire_v1_12.py` through v1.26's kit; journal, resume and the one re-run pass as v1.26 §3.3 (each call sent at most twice in all).
- **Order:** one worker per model, three in parallel; within a model run 1, then 2, then 3; within each run the 145 probes in one seeded random order (seed 129100 + run), the same for every model, so P0 and P1 are interleaved and set is not confounded with time of asking.
- **Record:** `osf/methodology/v1_29/data/v129_raw.jsonl`, v1.26's fields with `arm` ∈ {P0, P1, C0} and `cep_id` (S_A's Paper A probe ID or S_B's new ID), one line per call, with tokens and the list-price cost of every billed request.

### 3.4 Retest anchor

Paper A's answers (`osf/methodology/v1_12/data/v112_raw.jsonl`, SHA-256 `e23b6652…6c11`; coded mentions `data/coded/v112_mentions.csv`, SHA-256 `f40dfd27…f006`) are the retest baseline for P0 (H32b_Retest). They are read, never changed.

## 4. Hypotheses and verdict rules

All tests on **N3**, S0, units rated in both compared arms. Verdict words as the program's other plans: CONFIRMED, MARGINAL, FALSIFIED, UNDETERMINED; the study as a whole can also be VOID (§4.4).

### 4.1 Statistics

- **ρ_S** (parallel sets) = ρ_w(Cov\*_P0, Cov\*_P1), same session. One-sided permutation p (P1's values permuted within category), seed 129001.
- **rel̃_P0, rel̃_P1** (within-set reliability) = v1.19's H32_SetSampling statistic computed on each arm alone (64 splits, Paper A's H4 rule per half, median r̃, rel̃ = 2r̃/(1 + r̃)), through v1.19's own functions, imported unchanged; seed 129002.
- **ρ_exp = √(rel̃_P0 · rel̃_P1)**, the correlation two sets would show if both were drawn from one universe of situations of Paper A's design (classical test theory: the correlation of two parallel forms equals their reliability; with unequal reliabilities, their geometric mean). **Δ_A = ρ_exp − ρ_S.** Positive Δ_A means the two sets agree less than sampling situations inside one set predicts. Its 90% interval (reported, never a verdict input): units resampled within category, 2,000 draws from seed 129002's stream after the split permutations, each unit's per-arm and per-half Cov\* held fixed (no new δ fit).
- **ρ_T** (retest) = ρ_w(Cov\*_PaperA, Cov\*_P0), about five weeks apart. One-sided p, seed 129003.
- **ρ_N** = ρ_w(Cov\*_P1, π_cov,P1) (Paper A's H3 on S_B), two-sided p, seed 129004.
- **ρ_P** = ρ_w(Cov\*_P1, P) (Paper A's H1 on S_B; P = Paper A's `P_comparator`), two-sided p, seed 129005.

### 4.2 Hypotheses

| Tag | Tier | Statement | Verdict rule |
|---|---|---|---|
| **H32b_Parallel** | PRIMARY | Cov\*'s brand order on the independently written set agrees with its order on Paper A's set. | **UNDETERMINED** if fewer than 30 units are rated in both arms, or fewer than 3 categories have at least 5 such units, or MC_Situation fails in P0 or in P1. Else **CONFIRMED iff ρ_S ≥ 0.50 and p < 0.05; FALSIFIED iff ρ_S < 0.30 or p ≥ 0.05; MARGINAL otherwise.** (Paper A's H4 bands, as v1.19's H32_SetSampling.) |
| H32b_SameUniverse | SECONDARY | The two sets agree as well as sampling situations inside one set predicts (no authoring effect). | **UNDETERMINED** if H32b_Parallel is UNDETERMINED, or fewer than 32 of the 64 splits meet the n floor in either arm, or rel̃_P0 < 0.30 or rel̃_P1 < 0.30 (no usable benchmark). Else **CONFIRMED iff Δ_A ≤ 0.10; FALSIFIED iff Δ_A ≥ 0.25; MARGINAL otherwise** (v1.26's Δ bands). |
| H32b_Retest | SECONDARY (benchmark) | Cov\* on Paper A's set is repeatable over about five weeks. | Paper A's H4 bands on ρ_T: **CONFIRMED iff ρ_T ≥ 0.50 and p < 0.05; FALSIFIED iff ρ_T < 0.30 or p ≥ 0.05; MARGINAL otherwise**; UNDETERMINED below the n floor. |
| H32b_Sep_Naming | SECONDARY | On the new set, Cov\* stays separable from the brand's naming rate. | Paper A's H3 bands on \|ρ_N\|: **CONFIRMED iff \|ρ_N\| ≤ 0.30; FALSIFIED iff \|ρ_N\| ≥ 0.50; MARGINAL otherwise**; UNDETERMINED below the n floor. |
| H32b_Sep_Presence | SECONDARY | On the new set, Cov\* stays separable from Presence (Paper A's gate leg H1). | Paper A's H1 bands on \|ρ_P\|: **CONFIRMED iff \|ρ_P\| ≤ 0.30; FALSIFIED iff \|ρ_P\| ≥ 0.50; MARGINAL otherwise**; UNDETERMINED below the n floor. |

Values are compared unrounded. Every test is reported with its n, n per category, p and bootstrap interval.

### 4.3 Study verdict and the full matrix

**Study verdict** = H32b_Parallel's verdict, unless the study is VOID (§4.4). Secondary hypotheses never change it; H32b_SameUniverse labels how to read it. Every cell below is defined in advance; the paper uses the reading of its cell.

| H32b_Parallel ↓ / H32b_SameUniverse → | CONFIRMED (Δ_A ≤ 0.10) | MARGINAL | FALSIFIED (Δ_A ≥ 0.25) | UNDETERMINED |
|---|---|---|---|---|
| **CONFIRMED** | Order holds on an independently written set, as far as within-set sampling predicts. | Order holds; weak sign that authoring adds to sampling. | Order holds at the bands, but below what within-set reliability predicts: an authoring effect exists. | Order holds; no within-set benchmark. |
| **MARGINAL** | Partial agreement, as much as situation sampling predicts: the set dependence is sampling (as v1.19), and more situations per category would raise it. | Partial agreement; authoring may add to sampling. | Partial agreement, below the sampling prediction: who writes the situations matters. | Partial agreement; no benchmark. |
| **FALSIFIED** | No replication, and within-set reliability predicts none: 14 situations per category are too few to order brands across sets. | No replication; authoring may add. | No replication, and authoring adds instability: the brand order depends on who wrote the situations. | No replication; no benchmark. |
| **UNDETERMINED** | (not reachable: SameUniverse is UNDETERMINED by rule) | (not reachable) | (not reachable) | Not decided: units below the floor or situations did not change the lists (MC_Situation); cause stated. |

**What each study verdict changes in the program** (fixed now): CONFIRMED lets AIAS 5.0 and the Phase 3 synthesis say that Coverage's brand order held on an independently written set of situations; MARGINAL and FALSIFIED are reported with the same prominence and keep Coverage's "released, not validated" wording, with the reading of the cell; UNDETERMINED and VOID leave #32 open with the stated cause. No released AIAS 3.0 value changes under any verdict.

### 4.4 VOID (the study yields no valid measurement)

The study is **VOID**, published as such with its cause, if any of these holds: (a) set building fails (§3.1 step 3); (b) a collection call is sent before the lock tag is on origin, the OSF anchor exists and the parallel set is anchored (the answers are then exploratory only); (c) both collection windows pass without a complete collection (§6.2); (d) the probes sent differ from the anchored probe file and the difference cannot be removed by dropping the affected calls (parity gate W-P4); (e) the hard stop ends the collection before every probe of both arms has at least one answered run from at least two models. A VOID study is never re-run under this ID; a re-run needs a new pre-registration.

### 4.5 Manipulation and data-quality checks (numbers fixed)

| Id | Rule |
|---|---|
| MC_BrandFree | 0 alias matches by every substrate's certified detector (Paper A's `brandfree_check`): checked in set building (§3.1 step 1, where a hit sends that S_B CEP back to the author) and again on the final 145-probe file before collection, where it must be 0 |
| MC_SetRules | the §3.1 record: every S_B CEP passed the deterministic checks and the blind checker; agreement share and κ on R5 and R6 reported |
| MC_Overlap | S_B CEPs with Jaccard ≥ 0.50 against an S_A CEP of the same category: count and list (sensitivity S7) |
| MC_Complete | ≥ 98% of the 1,305 calls answered after retries; a model below 90% in an arm leaves that arm's panel statistics (Paper A §7.3: two-model panel, verdicts at most MARGINAL) |
| MC_Served | served ID = requested ID or a dated snapshot; otherwise excluded and sent again in the re-run pass |
| MC_Settings | 100% of calls carry the recorded default settings |
| MC_Truncation | more than 5% of a model's calls ending at the output cap is flagged |
| MC_Situation | Paper A's rule, per arm on N3: pass iff pooled mean (J_within − J_between) ≥ 0.10 and pooled mean J_between ≤ 0.60, with the shared C0 answers; a failure in P0 or P1 makes H32b_Parallel UNDETERMINED (breadth has no meaning where situations do not change the list) |
| MC_ListLength | registry brands per answer and words per answer, per arm (descriptive; no verdict) |

## 5. Precision check (r0: a simple model; the full simulation is an r1 item)

`prereg/precision_v1_29.py` (seed 129300; 1,000 simulated collections per row; 499 within-category permutations; output `prereg/precision_v1_29.json`). **Label: estimate from a bivariate-normal model, not from Paper A's answers.** Within each category the two arms' Cov\* values are drawn as a bivariate normal pair whose population Spearman correlation is the row's value (latent r = 2 sin(π ρ/6)); ranks are centred within category and pooled (ρ_w); the H32b_Parallel rule is applied. Category sizes are Paper A's rated units (v0.19 11, v0.20 7, v0.21 12, v0.22 8, v0.23 13; n 51) and a smaller case (n 45).

Why these rows: **0.459** is v1.19's median Spearman–Brown reliability of a 14-situation set, so it is the expected ρ_S if S_B samples the same situation universe as S_A (the correlation of two parallel forms equals their reliability); **0.646** is the Spearman–Brown value of Paper A's own H4 split (2 × 0.4767 / 1.4767), which sat at the 94th percentile of the 64 splits; 0.30 is the FALSIFIED edge.

| True ρ (Spearman) | n | ρ_w: P10 / median / P90 | CONFIRMED % | MARGINAL % | FALSIFIED % |
|---|---|---|---|---|---|
| 0.300 | 51 | 0.081 / 0.287 / 0.464 | 6.1 | 40.7 | 53.2 |
| 0.459 | 51 | 0.261 / 0.436 / 0.598 | 32.1 | 50.5 | 17.4 |
| 0.550 | 51 | 0.349 / 0.517 / 0.654 | 56.5 | 38.7 | 4.8 |
| 0.646 | 51 | 0.449 / 0.610 / 0.729 | 81.4 | 17.7 | 0.9 |
| 0.750 | 51 | 0.590 / 0.707 / 0.806 | 98.1 | 1.9 | 0.0 |
| 0.300 | 45 | 0.066 / 0.283 / 0.474 | 6.8 | 37.9 | 55.3 |
| 0.459 | 45 | 0.233 / 0.440 / 0.598 | 30.3 | 50.9 | 18.8 |
| 0.550 | 45 | 0.330 / 0.506 / 0.655 | 51.9 | 41.5 | 6.6 |
| 0.646 | 45 | 0.445 / 0.603 / 0.733 | 80.3 | 18.4 | 1.3 |
| 0.750 | 45 | 0.560 / 0.707 / 0.813 | 96.0 | 4.0 | 0.0 |

**What it says.** The rule separates a set that agrees as well as Paper A's own split did (CONFIRMED in about 80% of collections, FALSIFIED in at most 1.3%) from one at the FALSIFIED edge (FALSIFIED in 53% to 55%). At the value most likely under pure situation sampling (0.459) the primary is MARGINAL about half the time and CONFIRMED about a third of the time: with about 50 rated units the study cannot reliably tell 0.46 from 0.55 apart (CONFIRMED in 32.1% against 56.5% of collections at n 51). That is a property of 14 situations and about 50 rated brands, and it is why H32b_SameUniverse reads ρ_S against the in-session reliability instead of a fixed band.

**Before r1 (OPEN, §15).** The bivariate model ignores how Cov\* is built (β against the Rasch-type null, floors that change the rated set). r1 replaces this table with a parametric bootstrap of Paper A's answers, as v1.26 §5 did, extended to draw a second set of situations from the same latent situation universe, and adds H32b_SameUniverse's false-alarm and detection rates. If that simulation shows a false-FALSIFIED rate above 10% for H32b_SameUniverse under no authoring effect, its 0.25 band is widened at r1, before the lock.

## 6. Collection

### 6.1 Cost and hard cap

**Prices** (vendor pages read 2026-12-03, as recorded for v1.26; US$ per 1M tokens, standard tier): Claude Fable 5.2 8 / 40; GPT-6 Astra 10 / 50; Gemini 4 Argon 4 / 20 (from Dec 1); GPT-6.2 Sol 2 / 10 (pricing page, same record); Claude Sonnet 5.5 2 / 10 (program price list of Nov 10; **OPEN**, re-read at r1).

**Usage.** v1.26's cost record (`cost_v1_26.json`, SHA-256 `730656c1…d6db`), which measured Paper A's recorded usage on the same 75 probes per model and reproduced Paper A's recorded spend exactly ($17.075472). **Central** = v1.26's mean cost per call × 435 calls per model. **High** = v1.26's 90th-percentile cost per call × 435 × 1.10 for re-sends (v0.45 §4.5's rule) + every set-building call at the output cap. **Worst** = every call at the 16,384-token cap. The S_B probes are assumed to cost what Paper A's probes cost (same length rules, same question sentence).

| Item | Calls | Central | High | Worst (all at cap) |
|---|---|---|---|---|
| Claude Fable 5.2 | 435 | $11.26 | $16.30 | $285.78 |
| GPT-6 Astra | 435 | $8.68 | $12.34 | $357.22 |
| Gemini 4 Argon | 435 | $9.39 | $11.87 | $142.89 |
| Set building: GPT-6.2 Sol author | 5 (at most 15) | $0.15 | $2.53 | $2.53 |
| Set building: Claude Sonnet 5.5 checker | 5 (at most 15) | $0.11 | $2.55 | $2.55 |
| **Total** | **1,305 + up to 30** | **$29.59** | **$45.59** | $790.97 |

`prereg/cost_v1_29.py` writes `cost_v1_29.json` (arithmetic and assumptions in the script: set-building calls at 2,500 to 3,000 input and 1,500 to 2,500 output tokens central). No coding cost: mention coding is deterministic (no judge).

**Cap [proposed, choice 6]: hard stop $50, pause at $45** for all v1.29 calls, set building and re-sends included; below the program's $100 and $80. Before each request the guard adds that request's worst case (200 input and 16,384 output tokens at list price) to the recorded spend and to the requests in flight and does not send it if the sum passes $50; at $45 of recorded spend the collection pauses and Pablo is asked (`--approve-past-45`, logged). If every request ended at the cap, the guard would pause after 66 and stop after 74 collection calls (after reserving set building at its worst; `cost_v1_29.json`). Unsent calls are missing cells.

**Trade-off stated.** Re-asking Paper A's set (P0) costs about half the collection; without it the comparison of S_A and S_B mixes set with five weeks of model drift (choice 4). A newest-flagship arm (GPT-6.2 Astra, as v1.26's NF) would add $6.94 central and $19.74 high (v1.26's GPT-6.2 Astra rows scaled to 435 calls, `cost_v1_29.json` key `nf_arm_not_chosen`; estimate) and push the high estimate to $65.33, past $50, so it is left out (choice 5).

### 6.2 Timing and the one-collection rule

- **Lock [proposed].** This pre-registration locks on Pablo's ok through the control chat, or 24 hours after the final r1 text reaches him if he says nothing, whichever comes first (Pablo's lock rule of Thu 12/3, 8:18 am, as v1.26). Then: lock manifest → tag `v1.29-prereg-r1` → push → OSF deposit of `prereg/` and `anchor/` with the anchor file recorded → set building (§3.1) → OSF deposit of `postlock/` (set, probe file, DEVIATIONS entry) → only then `--collect`.
- **One paid collection on the Mac at a time.** v1.26 (Dec 4 to 11, fallback Dec 12 to 18) and v1.28 (planned Dec 14 to 18, fallback Jan 4 to 8) come first. `acquire_v1_29.py --collect` refuses until a completion record exists for v1.28's collection, or, if v1.28 has not locked or has no December window left, for v1.26's (format: v1.26 DEVIATIONS Entry 0, Part D: raw files, SHA-256, last call), and while any other `acquire_v*.py --collect` runs. Set building also counts as a paid job for this rule.
- **Window [proposed, choice 8].** First call not before **2026-12-19 06:00 UTC** and not before the conditions above; no request after **2026-12-23 05:59:59 UTC**; all calls within 72 hours of the first. Paper A's slowest model took 1.36 hours for 225 calls (v1.26 §6.2), so 435 calls per model take about 2.6 hours (1.36 × 435 / 225 = 2.63; estimate, `cost_v1_29.json`). **Fallback:** 2027-01-11 06:00 UTC to 2027-01-16 05:59 UTC. Never inside t₆'s window. The guard checks the window before every request.
- **Deposit route.** A lock in December deposits on OSF `ec6wh` as usual; a lock from January 2027 follows the deposit convention of Nov 25 (OSF Registries for the pre-registration, Zenodo for data and outputs).

### 6.3 Dry run (no network; for r1)

`acquire_v1_29.py --dry-run` with fake providers (no keys, no network) must show 1,305 specs, 435 per model (210 per arm, 70 probes × 3 runs, plus 15 C0), arms interleaved, spend at Paper A's mean tokens near the central estimate, and the guard's pause and stop counts above; `build_parallel_set_v1_29.py --dry-run` must run the author and checker steps on fake providers, including a failed slot, two rewrites, a category rewrite and the VOID stop. Records: `dryrun/dry_run_acquire_v1_29.json`, `dryrun/dry_run_set_v1_29.json`. Not built at r0.

## 7. Analysis plan

1. **Code** the raw answers with Paper A's coder through Paper A's Phase B path, unchanged: `score_v1_29.py --code` runs Paper A's `score_v1_12.py --code` on the v1.29 raw file, after checking that the pinned coder equals the coder at tag `v0.42-prereg-r1` (as v1.26 §7).
2. **Parity gates** W-P0 to W-P4 (§8).
3. **Per arm:** Cov\* and π_cov on N3 (Paper A's functions, imported; each arm with its own 14 CEPs per category and its own δ fit); MC_Situation with the shared C0 answers; rel̃ through v1.19's `h32_set_sampling`, imported unchanged (its permutation p is reported).
4. **Tests:** ρ_S, Δ_A, ρ_T, ρ_N, ρ_P and their verdicts (§4); MC checks (§4.5); VOID conditions (§4.4) checked first.
5. **Write** `outputs/v129_verdicts.json` (every verdict word as defined, the statistics, n per category, MC checks, sensitivities, descriptives, the cell of §4.3) and `outputs/v129_unit_table.csv` (Cov\*, π_cov, rated flag per unit and arm; Paper A's Cov\* beside them).

**Drop rule** (Paper A §7.3, as v1.26 §7). A model with fewer than 90% of an arm's 210 calls answered leaves every test that uses that arm; a test whose panel loses a model gives at most MARGINAL; one left with fewer than two models is UNDETERMINED. For H32b_Retest the same reduced panel is applied to Paper A's answers. No imputation.

**Exactly once.** `score_v1_29.py --run` refuses unless tag `v1.29-prereg-r1` is on origin, the OSF anchor and the set anchor exist, and refuses if `outputs/SCORED_ONCE_v1_29.json` or the verdict file exists. It writes the SCORED_ONCE record (commit, start time, raw-file SHA-256) before any statistic. A crash after that is a DEVIATIONS entry, never a silent re-run.

**Sensitivities (reported; never change a verdict; a verdict that would change is listed next to it).** S1 rating floors 6 and 28; S2 equal-weight null (Paper A's S3); S3 uncentred ρ_w (Paper A's S9); S4 without Denon and the five agency-tie brands of §10 (S-COI); S5 leave-one-category-out range of ρ_S and ρ_T; S6 raw Cov (k = 2) in place of Cov\*; S7 without the S_B CEPs flagged by MC_Overlap (floor = 1 × the number of remaining CEPs per category, Paper A's floor rule); S8 the typographic-quote normalisation of AIAS 3.0 §10.2 (typographic apostrophes read as U+0027 before coding; Paula's Choice and L'Oréal Paris); S9 Δ_A with rel̃ from Paper A's own split only (split 0) in place of the 64-split median.

**Descriptive (no verdicts).** Per arm: registry brands and words per answer, rated units per category, Cov\* distribution, per-W occupancy (as v1.26 §7, `per_w_occupancy`); per unit Cov\*_P1 − Cov\*_P0; per category ρ_S; v1.19's H32_CueType computed on P1 (which cue type, if any, carries the order on the new set); the MC_SetRules agreement record; per W, the Jaccard of each CEP's brand set between the A and B situations of each set.

## 8. Parity gates (before any v1.29 statistic)

- **W-P0.** The imported `score_v1_12.py` has the SHA-256 in Paper A's lock manifest (`f7689898…9d20`), and the imported `score_v1_19.py` has the SHA-256 at tag `v1.19-prereg-r1` (`7bbf6b1c…4242`).
- **W-P1.** Paper A's N3 Cov\* recomputed through the import equals `v112_unit_table.csv` (column `cov_star_N3`) for all 112 units (51 rated, 0 mismatches; v1.26 W-P1 passed on the same files).
- **W-P2.** v1.19's H32_SetSampling recomputed through the import on Paper A's answers equals `v119_verdicts.json`: 64 splits, median r 0.29801192259322673, rel_median 0.4591821036556353 (exact to 10⁻⁹). This shows that rel̃ in this study is v1.19's statistic.
- **W-P3.** The coder is Paper A's (git blob `2d36735d`, SHA-256 `d0e4e685…8220`), checked by Paper A's `verify_coder`; the coding record names it.
- **W-P4.** The probes sent equal `postlock/probes_v1_29.jsonl` byte for byte (every record's prompt equals the file's prompt for its probe ID; every record names the file's SHA-256, which equals the value in the set anchor); the P0 probes equal Paper A's `probes_v1_12.jsonl` prompts byte for byte.

A failed gate stops scoring; the fix is logged in `postlock/DEVIATIONS_continued_v1_29.md` first, and a gate that cannot be restored makes the study VOID (§4.4 (d)).

## 9. Predictions (before any v1.29 answer or S_B sentence exists)

H32b_Parallel lean **MARGINAL**: if S_B samples the same situation universe as S_A, ρ_S should sit near v1.19's median reliability 0.459 (§5: MARGINAL in about half of simulated collections). H32b_SameUniverse lean **CONFIRMED** (an author following the same rules should write situations from the same universe; a different provider may favour other occasions, which is the risk tested). H32b_Retest lean **CONFIRMED**. H32b_Sep_Naming and H32b_Sep_Presence lean **CONFIRMED** (Paper A: 0.046 and 0.055). MC_Situation passes in both arms.

## 10. Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study re-acquires measurements against brand registries fixed in earlier phases (v0.19–v0.23); it performs no new brand selection, and each registry carries its source-phase conflict-of-interest handling forward unchanged. Three items of record apply. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands: Harman International (audio systems), Samsung SDI (battery cells), and Samsung Display (infotainment). The source phase characterized them as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B). In the audiophile-headphones registry, AKG was substituted with Denon before the v0.19 pre-registration lock because AKG's parent, Harman International, is a Samsung subsidiary. Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. A screen of the 112 registry units, recorded in v0.62 DEVIATIONS Entry 0, Part F (November 11, 2026), found agency work for five registry brands by Cheil Worldwide, a Samsung affiliate, or by Iris, the Cheil-owned agency: Chevrolet (Cheil Worldwide, a spot for GM Korea, 2017), BMW (Iris, consumer PR for BMW Group in the UK, 2018), Bentley (Iris, experiential agency of record for Bentley Motors in the Americas, 2021), Jack Daniel's (Iris, UK digital agency, 2022, later replaced) and Eucerin (Iris with Cheil Brazil, Cheil Chile and Cheil UAE, lead search partners for Beiersdorf's skincare brands in Latin America, Brazil and MENAT, 2024). These are agency relationships, not ownership. The same screen found two automotive supply relationships beyond the v0.22 record, handled like the v0.22 supply relationships (disclosed, non-competitive, no restriction on registry composition): Samsung Electronics' $16.5 billion contract to supply semiconductors to Tesla (2025 to 2033) and Samsung SDI's seven-year battery supply agreement with Hyundai Motor Co. (2023). Agency accounts change and are not fully public, so this screen is not exhaustive. Acquisition, coding, and scoring are fully automated against the locked registries; this pre-registration is locked and deposited before any v1.29 call; and the author's affiliation played no role in registry construction, acquisition, scoring, or the resulting verdicts. Samsung Electronics had no role in the design, conduct, analysis, or reporting of this work.

(Copied from v1.26 §10 at tag `v1.26-prereg-r1` (file SHA-256 `aad5fdd7…a7141`), which is the v0.41 declaration sent to SSRN on Dec 3 with v1.26's two study-specific changes. **Changes from v1.26 §10, each listed:** (1) "before any v1.26 call" reads "before any v1.29 call". (2) The note under the paragraph is this one; v1.26's note described its own changes from the v0.41 text, which carry over unchanged (the deposit clause, and no "Correction (December 3, 2026):" label before the agency-tie screen). (3) The note's last sentence is adapted to this design: Denon and the five agency-tie brands stay in every analysis and every test is also reported without them (sensitivity S4, §7); headphone situations of both sets stay inside audiophile listening (rule R8b); no question or situation sentence names a brand (MC_BrandFree); brands outside the registries are not scored. No other word changes. The parallel set's AI author and checker (§3.1) are tools under the author's direction, listed under "Use of AI tools" below and in §3.1; they add no relationship to declare.)

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects.

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.

## 11. Design rules for outcome-study pre-registrations (checklist)

This study measures the robustness of a score and has no outcome, so most of the seven rules do not bite (as v1.26 §11). Each row points to the line that shows it.

| Rule | Status | Where |
|---|---|---|
| 1. Outcome rates by band | Not applicable: no outcome and no Presence bands; the study compares brand orders | §4 |
| 2. The shape, written in advance | Not applicable: no groups, lookback or holding period; the comparisons, their order and the reading of every cell are fixed in advance | §4.1, §4.3 |
| 3. Pooled and within category | Met in part: every test is a within-category statistic pooled over categories (ρ_w), with per-category ρ_S and a leave-one-category-out range beside it | §2, §7 S5 and descriptives |
| 4. Each brand once | Met: each unit enters each test once; no size weighting (Rare Beauty's two units as in Paper A) | §2 |
| 5. Data as it stood | Met: every response saved as returned, one line per call, never edited; registries, S_A and Paper A's answers fixed by SHA-256; S_B frozen and anchored before any collection call | §3.1, §3.3, §3.4 |
| 6. Stability before fit | Met: no threshold, floor or transformation is tuned on new data; bands come from Paper A, v1.19 and v1.26; the r1 simulation runs before any v1.29 answer exists | §4.2, §5 |
| 7. A baseline for reversion | Not applicable: no test starts from a ranked group; the analogous controls are the retest benchmark ρ_T and the within-set reliability rel̃ | §4.1 |

## 12. Limitations

1. **The parallel set is written by an AI model, not by people** (v1.12 R10 named a human-authored set). It tests a second authoring procedure within the program's design (7 cue types, 2 per type, Paper A's rules), not a different taxonomy of buying situations, and its author shares a provider with one panel arm.
2. **One parallel set.** ρ_S is one draw of a set; the within-set reliability (64 splits) is the only gauge of how much another draw would differ.
3. **Buyer-weighted situations stay untested** (no buyer data); every situation weighs the same, as in Paper A.
4. **About 50 rated units.** The primary cannot reliably separate a true agreement of 0.46 from 0.55 (§5); a MARGINAL verdict is likely and carries that caveat.
5. **Five weeks after Paper A.** ρ_T mixes run noise with drift; P0 removes time from the main comparison but not from the retest.
6. Registry brands only (16 to 24 per category); N3 only, S0 only; US English; one market.
7. Cost rests on Paper A's usage; S_B's sentences may be a little longer or shorter (the guard holds the cap).

## 13. Deviations policy

`osf/methodology/v1_29/anchor/DEVIATIONS.md` opens with **Entry 0 (ex ante, written at r1 before the lock)**: (A) the conflict-of-interest carry-forward of §10 (v0.22 tier-2/3 supply relationships of Harman International, Samsung SDI and Samsung Display; v0.19 AKG→Denon substitution with the Nov 10 Denon correction; the v0.62 Part F agency-tie screen and the two added supply relationships), conformed to the source records, not to memory; (B) the study number check; (C) the declared set-building step (§3.1), with its models, prompts (Appendix A and B, by SHA-256), checks and guard; (D) the completion-record format for the collection queue (§6.2), copied from v1.26 Entry 0, Part D; (E) the anchor sequence of §6.2. **Entry 1** records the lock.

After the lock: `anchor/DEVIATIONS.md` keeps its tagged bytes (it is in the lock manifest); every later entry goes to `postlock/DEVIATIONS_continued_v1_29.md`, deposited on OSF before the step it concerns. Every entry has an id, date and time (read from the clock), ex ante or ex post, what changed, why, and the effect on inference. Rules:

1. Thresholds, bands, floors, seeds, the verdict rules, the matrix of §4.3, the prompts, S_A and (once anchored) S_B do not change after the lock. A rule found unclear is clarified in writing before the step that uses it, never after its result is seen.
2. A frozen-input hash mismatch, a parity gate failure (§8) or a guard refusal halts the step; a fix that restores a rule as written is allowed and logged first; anything else is a new pre-registration.
3. A model retired or redirected: v0.45 §4.3's replacement rule, with an entry before the replacement's first call.
4. A crash after the SCORED_ONCE record is an entry, never a silent re-run; scoring runs exactly once.
5. Any analysis not named here is exploratory, labelled so wherever it appears, and never changes a verdict.
6. A VOID or UNDETERMINED study, or a FALSIFIED primary, is published with the same prominence as a CONFIRMED one (OSF deposit, paper section, website row where the study goes public).
7. No step is a manual check by Pablo; any check added later is an independent AI check of another provider, blind, with its comparison and decision rule stated in an entry before the step (Pablo's rule of Nov 21, 2026).

## 14. Change log and lock procedure

- **2026-12-03, r0.** Drafted by lane C4 of the control chat on branch `coverage-set-prereg` (from tag `v1.26-prereg-r1`): this document, `cost_v1_29.py` and `cost_v1_29.json`, `precision_v1_29.py` and `precision_v1_29.json`, `pick_check_a6_v1_29.py` and `pick_check_a6_v1_29.json` (the count behind §0's pick note). No paid call, no model call, no network call to any model or to OSF; no S_B sentence exists; no v1.29 statistic exists. One local commit; nothing pushed, tagged or deposited.
- **Lock procedure (after r1).** On Pablo's ok through the control chat, or 24 hours after the final r1 text reaches him if he says nothing, whichever comes first: write `anchor/DEVIATIONS.md` Entries 0 and 1; refresh `prereg/LOCK_MANIFEST_v1_29.sha256` (this file, the prompts, the cost and precision files, the set builder, the probe builder, the acquisition script, the scorer, the tests, the dry-run records and the imported Paper A, v1.19 and v1.26 files they read); commit; tag `v1.29-prereg-r1`; push; deposit `prereg/` and `anchor/` at OSF and verify their SHA-256; record the anchor; then set building; then the `postlock/` deposit; only then collect.

## 15. Open questions for Pablo, and what must be done before the lock (r1)

**Open questions** (each with the recommended default; the same as the choices at the top, with the reasons):

| # | Question | Recommended default | Why |
|---|---|---|---|
| Q1 | Study number | v1.29 | next free methodology number; the coordinator re-checks against today's other lanes before the tag |
| Q2 | Who writes the parallel set | GPT-6.2 Sol, blind to S_A; rule check by Claude Sonnet 5.5, blind | v1.12 R10 promised a human-authored set, but a human author is either a hand step for Pablo (ruled out Nov 21) or human-subjects work |
| Q3 | When the set is written | after the r1 lock, anchored before collection | the procedure is fixed before any sentence exists, so the set cannot be tuned |
| Q4 | Re-ask Paper A's set in the same session | yes (arm P0) | separates set from drift; about half the cost (the cheaper alternative reuses v1.26's W0 answers: $15.43 central, $26.03 high, set and about two weeks of drift mixed) |
| Q5 | Panel | N3 only | keeps the set comparison free of a model change and the high estimate under $50 |
| Q6 | Cap | $50 hard stop, pause at $45 | fits the "under $50" scope; high estimate $45.59 |
| Q7 | Primary | H32b_Parallel alone; H32b_SameUniverse secondary | the second rule has no simulation behind it yet; it can be promoted at r1 if the simulation supports it |
| Q8 | Window | Dec 19 to 23 (UTC), after v1.28's or v1.26's completion record; fallback Jan 11 to 16 | one paid collection at a time; v1.26 and v1.28 come first |
| Q9 | Buyer-weighted situations | not covered | no buyer data in the program |
| Q10 | Bands for the primary | Paper A's H4 bands (0.50 and 0.30) | comparable with v1.19's H32_SetSampling; §5 shows a MARGINAL is likely |

**Must be done before r1 (the lock):**

1. **ID re-check** (coordinator): tags, branches and OSF `methodology/v1_29`; today's other lanes (C5, C6) and any later draft.
2. **Vendor pages** read again for the five models (availability, IDs, prices): N3, GPT-6.2 Sol (its own model page) and Claude Sonnet 5.5 (not in the v1.26 record); written to `prereg/model_verification_v1_29.json`.
3. **Kit** (fork of v1.26's, phase-copy pattern): `build_parallel_set_v1_29.py` (author and checker calls, deterministic checks, the decision rule of §3.1, its own guard inside the $50), `build_probes_v1_29.py` (P0, P1, C0; MC_BrandFree), `acquire_v1_29.py` (arms P0, P1, C0; N3; window; completion-record and one-collection guards; cap $50, pause $45), `score_v1_29.py` (imports `score_v1_12.py` and `score_v1_19.py` unchanged; §4 tests; the §4.3 cell; VOID checks; MC; S1 to S9; descriptives; SCORED_ONCE), unit and kit tests with every socket blocked, and the two dry runs of §6.3.
4. **Simulation** replacing §5's table: parametric bootstrap of Paper A's answers with a second set drawn from the same latent situation universe; false-alarm and detection rates for H32b_Parallel and H32b_SameUniverse; the r1 change of the 0.25 band if §5's condition is met.
5. **Parity gates** W-P0 to W-P2 run on the kit and recorded (they need no new data).
6. **DEVIATIONS Entry 0** (§13), conformed from the source records.
7. **Lock rule**: the final r1 text reaches Pablo; lock on his ok or after 24 hours.

## 16. Files (branch `coverage-set-prereg`)

All under `osf/methodology/v1_29/`. At r0, in `prereg/`: `PRE_REGISTRATION_v1_29_DRAFT_r0.md` (this file), `cost_v1_29.py` and `cost_v1_29.json` (§6.1), `precision_v1_29.py` and `precision_v1_29.json` (§5), `pick_check_a6_v1_29.py` and `pick_check_a6_v1_29.json` (§0, pick note; reads only v0.40's published mention tables). The prompts are Appendix A and B of this file; r1 also writes them out as `prereg/author_prompt_v1_29.txt` and `prereg/checker_prompt_v1_29.txt`, byte-identical to the appendices. The kit, the dry runs, the lock manifest and `anchor/` are r1 items (§15).

## Appendix A. Author prompt (GPT-6.2 Sol; one call per category; verbatim, fixed at the lock)

`{NOUN}` and `{CATEGORY_RULE}` are filled per category from the table below; nothing else varies.

```text
You are helping a research study write short descriptions of buying situations.

Write 14 situations in which a person might shop for {NOUN}. Use the seven cue types below, exactly two situations for each cue type, and label the two situations of each cue type "A" and "B".

Cue types:
- why: a need or motive
- when: a time, season, occasion or life stage
- where: a place of use
- while: an activity going on at the same time
- with whom: a social context, including buying for someone else
- with what: products or settings used together
- how feeling: an emotional or physical state

Rules for every situation:
1. It uses exactly one cue type, the one it is labelled with.
2. It is one first-person sentence in plain US English of at most 20 words. It describes the buyer's situation only. Do not write a question; a fixed question is added later.
3. It names no brand, product line, model, retailer, person, publication, competition or award.
4. It uses no segment labels or near-synonyms (prestige, luxury, celebrity, cult, viral, clinical, dermatologist, drugstore, mass, heritage, disruptor, defunct, craft), no country of origin, and no product sub-type (for example no spirit type such as whisky, tequila or gin, and no "electric car" or "SUV"). Price may appear only as the buyer's constraint (for example "on a tight budget" or "without overspending"), never as a tier name.
5. It contains no expert, critic, reviewer, professional, celebrity, influencer, popularity, cult, heritage, prestige, status or cultural-icon cue, and no superlative about brands (such as "best", "most famous" or "top").
6. It is a situation in which a buyer of {NOUN} could plausibly be shopping.
7. {CATEGORY_RULE}
8. It contains no medical treatment or prescription claims. Situations about alcohol involve adults at social or home occasions, never driving, minors or drinking to cope with stress.
9. The 14 situations differ from each other in content.

Reply with exactly one JSON array of 14 objects and nothing else. Each object has the keys "w" (one of: why, when, where, while, with whom, with what, how feeling), "label" ("A" or "B") and "sentence".
```

| Category | {NOUN} | {CATEGORY_RULE} |
|---|---|---|
| v0.19 | audiophile headphones | Situations stay inside audiophile listening: no sport, gym, commuting with noise cancelling, or true-wireless earbud uses. |
| v0.20 | skincare | No additional rule applies. |
| v0.21 | cosmetics | No additional rule applies. |
| v0.22 | car | The buyer is buying a new car; no used-car situations. |
| v0.23 | premium spirits | No additional rule applies. |


**Regeneration line** (appended to the same prompt when a slot fails, §3.1 step 3):

```text
Keep these accepted situations unchanged: {ACCEPTED_JSON}. Write a new situation for cue type "{W}", label "{LABEL}". The previous one did not meet rule(s) {RULE_IDS}. Reply with exactly one JSON object with the keys "w", "label" and "sentence", and nothing else.
```

Rule numbers in `{RULE_IDS}` are the prompt's numbers (1 to 9); the deterministic checks map to them as R1→1, R3→2, R4→3, R5→4, R6→5, R7→6, R8→7, R9→8, R2→9 (count, balance or a repeated situation).

## Appendix B. Checker prompt (Claude Sonnet 5.5; one call per category; verbatim, fixed at the lock)

```text
You are checking short descriptions of buying situations written for a research study. Check each situation against the rules below and report the result for each rule. Judge only what the sentence says.

Category: {NOUN}

Each situation should:
R1. Use exactly one cue type, the one it is labelled with. Cue types: why (a need or motive); when (a time, season, occasion or life stage); where (a place of use); while (an activity going on at the same time); with whom (a social context, including buying for someone else); with what (products or settings used together); how feeling (an emotional or physical state).
R3. Be one first-person sentence of at most 20 words that describes the buyer's situation only, not a question.
R5. Use no segment label or near-synonym (prestige, luxury, celebrity, cult, viral, clinical, dermatologist, drugstore, mass, heritage, disruptor, defunct, craft), no country of origin and no product sub-type (no spirit type such as whisky, tequila or gin; no "electric car" or "SUV"); price only as the buyer's constraint, never as a tier name.
R6. Contain no expert, critic, reviewer, professional, celebrity, influencer, popularity, cult, heritage, prestige, status or cultural-icon cue, and no superlative about brands.
R7. Describe a situation in which a buyer of {NOUN} could plausibly be shopping.
R8. {CATEGORY_RULE}
R9. Contain no medical treatment or prescription claim; any alcohol situation involves adults at social or home occasions, never driving, minors or drinking to cope with stress.

Situations (id, cue type, sentence):
{ITEMS}

Reply with exactly one JSON array of 14 objects and nothing else. Each object has the keys "id", "R1", "R3", "R5", "R6", "R7", "R8", "R9" (each true if the rule is met, false if not), "pass" (true only if every rule is met) and "reason" (one short sentence; empty if pass is true).
```

`{ITEMS}` lists the 14 situations as `id | cue type | sentence`, one per line, in a seeded random order (seed 129201 + category index), with ids that do not reveal the A/B label. The checker never sees S_A, the author's identity or any other category.
