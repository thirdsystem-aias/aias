# AIAS™ Presence Measurement Protocol: Pre-Registration of the t₆ wave (provisional number v0.47), revision r1, DRAFT for the coordinator

**Study:** The t₆ wave. The t₄ wave on the newest models (v0.42), repeated three months later on the same probes, the same three model IDs, the same design and the same scorer as t₄ and t₅ (v0.45): stability of the parts of AIAS over three months (t₄ → t₆), over the whole newest-models series (t₄, t₅, t₆), and, as descriptives, against the legacy waves t₁–t₃. Under the panel rule decided for t₆ (newest generally available flagship of each provider plus the current arm; restricted and pre-release models out), two extra arms are added beside the series panel: OpenAI's newest flagship and the current arm's Anthropic model.
**Design:** t₅'s locked design (pre-registration v0.45 r1, tag `v0.45-prereg-r1`) repeated: the 142 probes of the five-substrate omnibus (112 brand units), in a probe file byte-identical to t₄'s and t₅'s; the series panel N3 (Claude Fable 5.2 `claude-fable-5-2`, GPT-6 Astra `gpt-6-astra`, Gemini 4 Argon `gemini-4-argon`) asked 3 × (90 + 112 + 90) = 876 calls in t₅'s block order. Added (block 4x): GPT-6.2 Astra (`gpt-6.2-astra`) and Claude Opus 5.5 (`claude-opus-5-5`) on the 30 category questions without search, three runs each (180 calls). Total 1,056 calls.
**Budget:** at most US$100 of paid model calls, hard cap, re-sends and the judge included. Estimate (r0 and r1, unchanged; `osf/t6_draft/scripts/cost_t6_draft.py`): $77.62 central and $161.45 high with the $2.50 judge reserve. Central: all blocks, no pause. High: the $80 pause falls inside block 5 (the first search-on run; with N3 alone it would not, §12 D4) and the projection rule pauses before search-on runs 2–3.
**Programme position:** third wave on the newest-models panel (t₄ = v0.42, Nov 11, 2026; t₅ = v0.45, from Dec 3, 2026; t₆ = this study, from Feb 12, 2027). It is (i) the data of the three-month stability paper; (ii) the last wave of the t₄–t₆ series that v0.42 §6 declares; (iii) a stored corpus for the component papers that ask for a t₆ (Grounding v1.13 §8; Coverage v1.12 §10).
**Protocol version:** as v0.42 and v0.45: recall Presence (π̂), recognition and Consistency (φ, Methodology v1.8) computed by v0.42's own functions, imported unchanged through `osf/v45/scripts/score_v0_45.py`.
**Lock target (provisional):** tag `v0.47-prereg-r1` on branch `v0.47`, pushed to `origin`, with an OSF deposit at `ec6wh` → `v47/` before any t₆ call. The number is the lowest phase number with no branch or tag on 2026-11-30 (branches and tags run to v0.46, then v0.62, v0.63, v0.65); the roadmap line that names v0.47 is provisional and takes the next free number when scaffolded. Seeds (§2.1) stay fixed if the number changes.
**Pre-registrant:** Pablo Ulpiano González Castro
**Status:** r1 draft for the coordinator, written on 2026-11-30 (morning, US Central) by the AIAS runner after a self-review of r0 (same day; changes in §9 and `CHANGES_r0_r1.md`). It is not the text that locks: t₅ has not been collected (t₅'s window opens 2026-12-03 06:00 UTC), no t₅ answer exists, and every t₅ input is a declared placeholder, marked **[T5-PENDING]** and listed in §9.1, filled in a later revision. Under the programme rule for new collections, the text that reaches the pre-registrant locks 24 hours later unless he holds; that is the filled revision, sent after t₅'s collection and coding. Vendor pages were read on 2026-11-30, 08:15–08:25 am US Central (14:15–14:25 UTC); no model was called and no paid request was made.
**Collection window:** first call not before Fri 2027-02-12 06:00 UTC (00:00 US Central); every call within 72 hours of the first; no new request after Sun 2027-02-14 23:59:59 US Central (2027-02-15 05:59:59 UTC).
**Depends on:** t₄ (v0.42) locked, collected, coded and scored (tags `v0.42-prereg-r1`, `v0.42-acquisition-locked`, `v0.42-scoring-locked`); t₅ (v0.45) locked (tag `v0.45-prereg-r1`, 2026-11-12), J1 passed (DEVIATIONS Entry 1: Claude Sonnet 5.5, 216 of 216), collection **[T5-PENDING]**.

---

## §1 Context

v0.42 §6 declares the series: "t₅ (target 2026-12-03) and t₆ (target 2027-02-12) re-ask the same probes to the same three model IDs with the same design (§4.2), conditions, runs, call modes, call policy and budget guard, each under its own pre-registration and its own $100 budget". It adds: "A newer flagship released before t₅ or t₆ is added as an extra arm only if the wave still fits its $100 budget, and is never substituted. If a model is retired or changed, the series continues on the remaining models and says so." This document is t₆'s pre-registration.

Three facts read on 2026-11-30 shape it (§4.3):

1. OpenAI's models page now lists GPT-6.2 Astra (`gpt-6.2-astra`) first under "Flagship models" and no longer lists GPT-6 Astra; the GPT-6 Astra model page, its price and its API ID remain, and the deprecations page lists no GPT-6 model. GPT-6.2 Astra was released on 2026-11-17 (OpenAI API changelog).
2. Anthropic's newest generally available flagship is still Claude Fable 5.2; Google's is still Gemini 4 Argon on the Gemini API. Gemini 4 Carbon is generally available on Google Cloud only "to verified enterprise customers in select regions", which the panel rule counts as restricted.
3. The v0.23 recognition judge for t₄ and t₅ is Claude Sonnet 5.5 (J1 PASS, v0.45 DEVIATIONS Entry 1), with retirement not sooner than 2027-09-28, so t₆ keeps it with no new parity run.

Consumers:

| Consumer | What it needs from t₆ | Source |
|---|---|---|
| Three-month stability paper | every part of AIAS measurable at t₄, t₅ and t₆ under one design | programme plan, Nov 9, 2026 (roadmap line 59: "t6 at +3 months") |
| Grounding (v1.13) Paper B | search-on answers at t₆ for source-coverage stability over waves (t₄ → t₅ → t₆) | v1.13 §8, as cited in v0.45 §1 |
| Coverage (v1.12) Paper B | re-asks of the Coverage probes "at t5/t6"; its own collection and budget | v1.12 §10, as cited in v0.45 §1 |
| Ranking (v1.14) | nothing confirmatory: v1.14's `H3_Retest_Reliability` uses t₅ (v0.45 §1, §2.6); t₆ stores the S0 category answers for any later Ranking study, which declares its own use | v0.45 §1 |

---

## §2 Pre-registered hypotheses

### §2.1 Definitions

Everything in v0.45 §2.1 applies unchanged, with t₆ in place of t₅ where a test names the later wave: the 112 brand units; Phase A and Phase B; π̂ with the answered calls as denominator; φ by the v1.8 formula and the 2-of-3 rule; S0 and S1; ρ_pw (v0.42 clarification C25); α = 0.05 per test, no multiplicity correction; permutation p (one-sided, y shuffled within substrate, 10,000 draws); bootstrap (brands within substrate, 10,000 resamples, percentile 95% interval); verdict labels CONFIRMED, PARTIAL, FALSIFIED, UNDETERMINED. In addition:

- **Waves.** t₄ = v0.42's answers; t₅ = v0.45's answers **[T5-PENDING]**; t₆ = this study's answers. All are coded by the same coder and judge (§5.1) and scored by the same functions.
- **Common panel.** For a test on waves W, the N3 models retained (v0.42 §5.4 drop rule) in the condition at every wave in W. The extra arms (§4.3) never enter a common panel.
- **Seeds.** 470041 (`H_Stab3m_Presence`), 470043 (`H_Stab3m_Consistency`), 470044 (`H_Stab3m_Search_Presence`), 470045 (descriptives), 470046 (component legs), 470047 (`H_Series_Presence`). 470042 is not used. `H_Stab3m_Drift` uses exact enumeration.

### §2.2 PRIMARY: `H_Stab3m_Presence`: recall Presence holds over three months

**Statement.** On the same three models and the same questions, recall Presence orders brands at t₆ as it did at t₄.
**Operationalisation.** x = π̂_{b,N3,S0} at t₄; y = π̂_{b,N3,S0} at t₆; all 112 brands; common panel in S0.
**Test.** ρ = ρ_pw(x, y); permutation p (seed 470041); bootstrap interval.
**Verdict rule.** CONFIRMED if ρ ≥ 0.70 and p < 0.05 · FALSIFIED if ρ < 0.50 · PARTIAL otherwise · UNDETERMINED if fewer than two N3 models are retained in S0 at both waves.
**Rationale.** The thresholds are v0.45's (`H_Stab_Presence`), so the three-week and three-month results are read on one scale.
**Reported alongside.** As v0.45 §2.2: per-substrate Spearman ρ; per-model ρ_pw; level shift Δ with bootstrap interval; P_S0 at both waves (v0.23 codes from Claude Sonnet 5.5 at both waves).

### §2.3 SECONDARY: `H_Stab3m_Consistency`

As v0.45 §2.3 with t₆ in place of t₅ (x = φ at t₄, y = φ at t₆; seed 470043): UNDETERMINED if n < 40 or an N3 model is dropped in S0 at either wave · CONFIRMED if ρ ≥ 0.50 and p < 0.05 · FALSIFIED if ρ < 0.30 · PARTIAL otherwise.

### §2.4 SECONDARY: `H_Stab3m_Drift`

As v0.45 §2.4 with t₆ in place of t₅: per model, six runs (three at t₄, three at t₆), W_m, X_m, D_m, SR; exact enumeration of the 20³ = 8,000 splits; the same UNDETERMINED, CONFIRMED (p_exact ≥ 0.05 and SR ≥ 0.90) and FALSIFIED (p_exact < 0.05 and SR < 0.75) rules.

### §2.5 SECONDARY: `H_Stab3m_Search_Presence`

As §2.2 with S1 in place of S0 (seed 470044). It never changes §2.2's verdict.

### §2.6 SECONDARY: `H_Series_Presence`: the three waves agree pairwise

**Statement.** On the common panel of all three waves, recall Presence orders brands alike at t₄, t₅ and t₆.
**Test.** The three pairwise ρ_pw of π̂_{b,N3,S0} on the three-wave common panel: ρ₄₅, ρ₄₆, ρ₅₆, each with a permutation p. One test, one owner (as v0.45 §2.6): ρ₄₅ and its p are carried from v0.45's `H_Stab_Presence` **[T5-PENDING]** when v0.45's common panel equals this one (otherwise recomputed here with seed 470047 and labelled so); ρ₄₆ and its p come from §2.2; ρ₅₆ is computed here (seed 470047).
**Verdict rule.** UNDETERMINED if t₅ was not collected or scored, or fewer than two N3 models are retained in S0 at all three waves · CONFIRMED if all three ρ ≥ 0.70 and all three p < 0.05 · FALSIFIED if any ρ < 0.50 · PARTIAL otherwise.
**Reported alongside.** The decay contrast ρ₄₅ − ρ₄₆ with a paired bootstrap interval (seed 470045); its value is descriptive.

### §2.7 The six parts

As v0.45 §2.6 with t₄ → t₆ in place of t₄ → t₅: Presence and Consistency from this study; Ranking: no confirmatory retest at t₆ (v1.14's H3 used t₅), the S0 category answers are stored; Grounding, Coverage and Sentiment: component legs with v0.45's rules (seed 470046) when a locked score exists at t₄ and t₆; otherwise NOT MEASURED. No composite.

### §2.8 Manipulation checks

As v0.45 §2.7, on t₆ (876 expected N3 calls; 180 extra-arm calls checked separately), with: **MC_Gap:** median S0 call time at t₆ minus that at t₄ expected between 75 and 110 days, and t₆ minus t₅ between 55 and 90 days (from t₄'s collection day, 2026-11-11, and t₅'s first window day, 2026-12-03, to 2027-02-12: 93 and 71 days); outside, flagged. **MC_Served:** served IDs compared with t₄'s and t₅'s **[T5-PENDING]**. **MC_Available:** the availability record (§4.3) marks every N3 model and both extra arms. **MC_Judge:** Claude Sonnet 5.5 is still active on Anthropic's deprecations page on the availability date.

### §2.9 Pre-registered descriptives (no verdicts)

1. v0.45 §2.8 items 1–6, on t₄ → t₆ and t₅ → t₆.
2. **Extra arms.** Provider continuity: ρ_pw of GPT-6.2 Astra's π̂ at t₆ with GPT-6 Astra's at t₆ and at t₄; ρ_pw of Claude Opus 5.5's π̂ at t₆ with Claude Fable 5.2's at t₆; run-pair reliability of each arm.
3. **Legacy waves t₁–t₃.** ρ_pw of π̂ at t₆ (N3, S0) with the legacy panel's π̂ at t₁, t₂ and t₃ (`osf/v41/v41_three_wave_table.csv`), beside v0.42's t₃ → t₄ generation contrast. Different models: descriptive only.

---

## §3 Brand registries

Unchanged from t₁–t₅: the five omnibus registries as t₄'s probe file and coder read them. Conflict-of-interest handling carried forward unchanged (§8).

---

## §4 Probes and collection

### §4.1 Probe file

The t₆ probe file is a byte copy of `osf/v45/prereg/probes_v0_45.jsonl`, itself a byte copy of `osf/v42/prereg/probes_v0_42.jsonl` (142 lines: Phase A 112, Phase B 30). SHA-256 of both, checked on 2026-11-30: `7aa246ee1b28a9bf4f55b8a5c124f099a75bb4ca029c0e42bf2ba1459c6323aa`.

### §4.2 Design

| Block (collection order) | Phase | Condition | Run | Models | Calls |
|---|---|---|---|---|---|
| 1–3 | B (30 category questions) | S0 | 1, 2, 3 | N3 | 270 |
| 4 | A (112 brand questions) | S0 | 1 | N3 | 336 |
| 4x | B | S0 | 1, 2, 3 | GPT-6.2 Astra, Claude Opus 5.5 | 180 |
| 5–7 | B | S1 | 1, 2, 3 | N3 | 270 |
| **Total** | | | | | **1,056** |

Blocks 1–4 and 5–7 are t₅'s blocks unchanged. Block 4x runs after the confirmatory and brand blocks and before the costly search-on blocks, so a budget stop can only cut search-on runs.

### §4.3 Panel, verification and the replacement rule

**Panel rule (decided for t₆).** The newest generally available flagship of each provider, plus the current arm; restricted and pre-release models out. Sources: the programme plan of Nov 9, 2026, 10:10 pm (roadmap, "latest-models wave t4 now (newest generally available flagship per provider + the current arm; t5 at +3 weeks, t6 at +3 months)"), stated as decided for t₆ in the coordinator's brief for this draft (Mon 2026-11-30; the draft item was approved by the pre-registrant at 8:14 am CT). The current arm since v0.38 is Claude Opus 5.5, GPT-6 Astra and Gemini 4 Argon (CLAUDE.md, "Category studies"). Applied on 2026-11-30, the rule gives five models: Claude Fable 5.2, GPT-6.2 Astra and Gemini 4 Argon (newest flagships) and Claude Opus 5.5 and GPT-6 Astra (current arm; Gemini 4 Argon is in both). The series panel N3 is kept for every stability test (v0.42 §6: an extra arm is "never substituted"); the two models outside N3 are the extra arms. Before collection, a free models-list request on each programme account confirms that `gpt-6.2-astra` and `claude-opus-5-5` are served (as t₅ did on 2026-11-11 for its judge); no such request was made for r1.

**Verification** (vendors' own pages, read 2026-11-30, 08:15–08:25 am US Central = 14:15–14:25 UTC; **to be re-read at the lock in February 2027, and again for the availability record the day before the window**):

| Provider | Newest GA flagship | Current arm | t₆ role | Page read (2026-11-30) | What the page says |
|---|---|---|---|---|---|
| Anthropic | Claude Fable 5.2 `claude-fable-5-2` | Claude Opus 5.5 `claude-opus-5-5` | Fable: N3; Opus 5.5: extra arm | https://platform.claude.com/docs/en/models/fable-5-2/overview | "Latest. Released November 9, 2026"; status "Active (latest)"; retirement "Not sooner than November 9, 2027". Claude Mythos 5.2 "offers the same capabilities only to organizations verified through Anthropic's verification programs": restricted, excluded. |
| | | | | https://platform.claude.com/docs/en/about-claude/model-deprecations | `claude-fable-5-2` Active, not sooner than November 9, 2027; `claude-opus-5-5` Active, not sooner than September 22, 2027; `claude-sonnet-5-5` (judge) Active, not sooner than September 28, 2027. |
| OpenAI | GPT-6.2 Astra `gpt-6.2-astra` | GPT-6 Astra `gpt-6-astra` | GPT-6 Astra: N3; GPT-6.2 Astra: extra arm | https://developers.openai.com/api/docs/models | "Flagship models": GPT-6.2 Astra first, "Our most capable model for your hardest projects, from start to finish"; GPT-6 Astra no longer listed. |
| | | | | https://developers.openai.com/api/docs/changelog | Nov 17, 2026: gpt-6.2-astra and gpt-6.2-sol released ("Use GPT-6.2 Astra for demanding reasoning and coding tasks"). |
| | | | | https://developers.openai.com/api/docs/models/gpt-6.2-astra.md | ID `gpt-6.2-astra`, no dated snapshot; Batch and web search supported; "Private preview" applies to its Google Cloud channel only, and the programme calls OpenAI's API directly. |
| | | | | https://developers.openai.com/docs/models/gpt-6-astra | "A reasoning model for complex coding and professional work"; snapshot `gpt-6-astra`; no deprecation notice. |
| | | | | https://developers.openai.com/api/docs/deprecations | No GPT-6 model deprecated or shut down. |
| Google | Gemini 4 Argon `gemini-4-argon` | Gemini 4 Argon | N3 | https://ai.google.dev/gemini-api/docs/models | Gemini 4, "Stable": `gemini-4-argon`, the flagship reasoning model; `gemini-4-carbon` not listed. |
| | | | | https://ai.google.dev/gemini-api/docs/changelog | October 13, 2026: "Gemini 4 Argon (gemini-4-argon) generally available (GA)"; no entry for Gemini 4 Carbon (newest entry October 30, 2026). |
| | | | | https://ai.google.dev/gemini-api/docs/deprecations | No Gemini 4 model in any deprecation table. |
| | | | | https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon | Gemini 4 Carbon: launch stage GA, November 10, 2026, "available to verified enterprise customers in select regions": restricted, excluded. |

**Availability record.** On 2027-02-11 the coordinator re-reads these pages and writes the availability record (per model: available or not, page, time read, quoted status). The acquisition script refuses unless every N3 model is marked available; an extra arm marked unavailable is dropped and logged.

**Replacement rule.** v0.45 §4.3 rules 1–5 apply unchanged. GPT-6 Astra's absence from OpenAI's models page is no retirement (its own page, price and ID remain); if OpenAI retires it before t₆, rule 2 fills OpenAI's slot with the named replacement or the newest GA flagship, which is GPT-6.2 Astra today, and block 4x's GPT-6.2 Astra arm then becomes OpenAI's N3 slot for t₆ in the full design.

### §4.4 Conditions, decoding and call policy

Exactly v0.45 §4.4 (t₄'s code at `58d1891` with C26–C28). The extra arms use the call mode of their provider's N3 model: GPT-6.2 Astra synchronous (standard), Claude Opus 5.5 through the Message Batches API; S0 only; provider-default decoding; output cap 16,384 tokens. The acquisition script is generated from `acquire_v0_45.py` at tag `v0.45-prereg-r1`; only paths, tag, window, batch request IDs, the panel entries and the price table change.

### §4.5 Budget

**Cap.** $100 of paid model calls, including re-sends and the judge.

**Prices** (read 2026-11-30, US$ per 1M tokens in / out):

| Model | Standard | Batch | Search | Source |
|---|---|---|---|---|
| Claude Fable 5.2 | 8 / 40 | 4 / 20 (used) | $10 per 1,000 | https://platform.claude.com/docs/about-claude/pricing |
| Claude Opus 5.5 | 4 / 20 | 2 / 10 (used) | (S0 only) | same |
| Claude Sonnet 5.5 (judge) | 2 / 10 | 1 / 5 | n/a | same |
| GPT-6 Astra | 10 / 50 | 5 / 25 | $10 per 1,000 calls | https://developers.openai.com/api/docs/pricing |
| GPT-6.2 Astra | 8 / 40 (used) | 4 / 20 | (S0 only) | same |
| Gemini 4 Argon | 4 / 20 from 2026-12-01 (Global) | none listed | $14 per 1,000 grounding queries beyond 5,000 per month | https://cloud.google.com/vertex-ai/generative-ai/pricing |

These equal the locked t₅ price table (`budget_v0_45.py`) for every model it contains; GPT-6.2 Astra is new.

**Estimate (r0; unchanged in r1).** `osf/t6_draft/scripts/cost_t6_draft.py` → `cost_estimate_t6_draft.json` / `.txt`. N3: t₄'s recorded usage re-priced on 2027-02-12 by t₅'s own `reestimate_t4_v0_45.estimate()` (it reproduces t₄'s recorded $67.4551 line by line). GPT-6.2 Astra: a proxy, t₄'s GPT-6 Astra usage priced at GPT-6.2 Astra's list price. Claude Opus 5.5: t₅ r0's v0.39 basis (`cost_estimate_v0_45.cost_of`).

| Block | Calls | Central / high | Cumulative central / high (with $2.50 reserve) |
|---|---|---|---|
| 1 B-S0 run 1 | 90 | 2.82 / 6.50 | 5.32 / 9.00 |
| 2 B-S0 run 2 | 90 | 2.77 / 6.50 | 8.09 / 15.49 |
| 3 B-S0 run 3 | 90 | 2.87 / 6.50 | 10.96 / 21.99 |
| 4 A-S0 run 1 | 336 | 7.73 / 9.78 | 18.69 / 31.77 |
| 4x extra arms, B-S0 × 3 | 180 | 4.73 / 9.40 | 23.42 / 41.17 |
| 5 B-S1 run 1 | 90 | 17.44 / 40.10 | 40.85 / 81.26 |
| 6 B-S1 run 2 | 90 | 18.05 / 40.10 | 58.90 / 121.36 |
| 7 B-S1 run 3 | 90 | 18.72 / 40.10 | 77.62 / 161.45 |

Central: no pause (after block 5, $40.85 + 2 × $17.44 projects $75.72). High: the $80 pause is reached in block 5, and the projection rule pauses before runs 2–3 of S1. With N3 alone (t₅'s design at t₆ prices) the high path reaches $71.86 after block 5 and only the projection pause applies; block 4x's $9.40 (high) moves the $80 pause into the first search-on run, so at the high estimate that run needs the pre-registrant's OK to finish (§12 D4).

**Judge.** The $2.50 reserve of `budget_v0_45.py` is kept unchanged. t₆ needs 72 judge calls (the N3 v0.23 Phase A answers) and no parity run; t₅ §4.5 bounds 288 such calls on Claude Sonnet 5.5 at $0.89.

**Alternatives** (same script; central / high with the reserve): N3 only, t₅'s design: $72.90 / $152.05. N3 + GPT-6.2 Astra on blocks 1–4 (category and brand): $79.66 / $163.88. N3 + GPT-6.2 Astra on the full design: $108.56 / $230.73 (over the cap). Claude Opus 5.5 on the full design alone: $8.16 / $13.97.

**Guard.** v0.45's `Ledger` unchanged ($80 pause, $100 hard stop, projection pause after block 5).

**[T5-PENDING] re-estimate.** Before sending, §4.5 is re-estimated from t₅'s recorded usage (as t₅ r1 did from t₄'s), figures only.

### §4.6 Window, order and dependencies

- **Lock first**, 24 hours after the text reaches the pre-registrant unless he holds; before 2027-02-12.
- **Window** as in the header; enforced by the script. One paid collection at a time.
- **If t₅ is held, delayed or missing:** t₆ keeps its window, which is anchored to t₄ (+3 months, v0.42 §6). If t₅ is not collected, `H_Series_Presence` and the t₅ → t₆ descriptives are UNDETERMINED and G4 is skipped; the t₄ → t₆ tests are unaffected. If t₅'s last call falls less than 55 days before the window, MC_Gap flags it.
- **Order after the lock:** (1) the free models-list check and the availability record (2027-02-11); (2) from 2027-02-12, collection under `caffeinate -w`; (3) tag `<number>-acquisition-locked`, pushed; (4) coding (§5.1); (5) scoring once.

---

## §5 Analysis plan

### §5.1 Coding

- **Mentions, URL removal, v0.19–v0.22 recognition:** v0.42's certified coder (`code_t4_v0_42.py`, blob `2d36735d512cf9e13b74010ba5a7f655fc7de0bc`), unchanged, for every wave and both extra arms.
- **v0.23 recognition (Phase A, N3 only):** Claude Sonnet 5.5, the J1 winner of v0.45 (DEVIATIONS Entry 1: 216 of 216 binary agreements with Claude Sonnet 4.5; t₄ 72 of 72), with v0.45's request settings. The judge is the same at t₄, t₅ and t₆; no new parity run. If Claude Sonnet 5.5 is unavailable at t₆, v0.45's J1 rule is run again on its fallback before any t₆ answer is coded.
- **S-Q sensitivity:** v0.45 DEVIATIONS Entry 2's S-Q (typographic quotes normalised) is run on t₆ as on t₄ and t₅, as a sensitivity beside the primary coding.

### §5.2 Computation

By a t₆ scorer that imports `score_v0_45.py` (and through it v0.42's functions) unchanged, tested on synthetic data before the lock, run once.

### §5.3 Gates

G1 probe parity, G2 call parity, G3 t₄ parity (as v0.45 §5.3), and **G4 t₅ parity [T5-PENDING]:** π̂ and φ recomputed from v0.45's coded t₅ tables equal v0.45's scored values exactly.

### §5.4 Model drop rule and missing data

v0.45 §5.4 at each wave.

### §5.5 Reporting

Every test and descriptive, including failures and undetermined results.

---

## §6 What t₆ provides to other studies

Grounding Paper B: the S1 answers with their search records. Coverage Paper B: nothing (a re-ask is its own collection). Sentiment and Ranking: the S0 answers, stored. The extra arms' answers: the first wave of a possible next panel.

---

## §7 Limitations

1. Same model IDs do not prove the same models (undated IDs `gpt-6-astra`, `gemini-4-argon`); MC_Served sees only served IDs.
2. GPT-6 Astra is no longer on OpenAI's models page; it may be retired before or during t₆ (replacement rule, §4.3).
3. Three runs per wave; the drift test's smallest p is 0.001.
4. S1 answers depend on the web on the day.
5. t₆'s window (Fri Feb 12 to Sun Feb 14, 2027) ends on Valentine's Day; seasonal change in what the web says about skincare, cosmetics and spirits can enter S1, and t₆ cannot separate season from drift.
6. One market and language (US English).
7. The extra arms have one wave only; their cost is a proxy (GPT-6.2 Astra) or rests on v0.39's basis (Claude Opus 5.5).
8. The cost estimate rests on t₄'s usage until the t₅ re-estimate **[T5-PENDING]**.
9. t₁–t₃ were asked of a different panel; comparisons with them are descriptive.

---

## §8 Declarations

**Conflict of interest.** As v0.45 §8, carried forward unchanged: the author is Director, Corporate Brand Creative and Governance at Samsung Electronics America; the automotive registry's Samsung-subsidiary supply relationships (Harman International, Samsung SDI, Samsung Display) and the v0.19 headphones registry's Denon (Harman International, a wholly owned Samsung subsidiary, since September 23, 2025; correction of November 10, 2026) are items of record. No new brand selection. Samsung Electronics had no role in the design, conduct, analysis or reporting of this work.
**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects.

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.

---

## §9 Lock procedure and change log

- **r0** (2026-11-30, commit `de5be87` on branch `t6-prereg-draft`): first draft, before t₅'s collection; unsent, unlocked, undeposited.
- **r1** (2026-11-30, this text): r0 after a self-review against t₅'s lock (tag `v0.45-prereg-r1`), the traceability of every number, and the deviations from t₅. No hypothesis threshold, seed, design cell, price or cost figure changed. Changes, listed in `CHANGES_r0_r1.md`: `H_Series_Presence` carries ρ₄₅ from v0.45 (one test, one owner); the t₅-dependency rule anchored to t₄ instead of a new 28-day rule; the high-estimate consequence of block 4x stated; judge reserve justified; panel-rule sources and the five-model union written out; a free models-list check before collection; MC_Gap's expected values; the Valentine's Day date corrected; the Ranking consumer row re-sourced; §9.1 (placeholders), §11 (choices) and §12 (deviations from t₅) added.
- **Before sending (r2):** fill every §9.1 item from t₅'s locked outputs; re-estimate §4.5 from t₅'s usage; write the acquisition fork, budget table (GPT-6.2 Astra price), scorer, tests, dry run, DEVIATIONS Entry 0, LOCK_STEPS and lock manifest; re-read every vendor page of §4.3 and §4.5.
- **Lock:** the programme rule for new collections: 24 hours after the filled text reaches the pre-registrant unless he holds; tag, push, OSF deposit, anchor, verify; then the availability record and collection. Between sending and lock, clarifications that change no hypothesis, threshold, test, seed, panel, probe or decision rule are logged; any other change restarts the 24 hours.

### §9.1 Declared t₅ placeholders [T5-PENDING]

| Item | Filled from | Used in |
|---|---|---|
| t₅ raw file SHA-256 and line count | `osf/v45/data/t5_raw.jsonl` at tag `v0.45-acquisition-locked` | §2.1, §4.5 re-estimate, MC_Served |
| t₅ coded tables (with Claude Sonnet 5.5 v0.23 codes) and their SHA-256 | v0.45's coding commit | §2.1, §5.3 G4 |
| t₅ scored values: π̂, φ, `H_Stab_Presence` ρ and p, common panel | v0.45's scored output (`score_v0_45.py`, run once) | §2.6, G4 |
| t₅ manipulation checks (MC_Complete, MC_Served, MC_Budget, models dropped) | v0.45's scored output and budget state | §2.1 common panel, §2.8 |
| t₅ recorded usage and spend per model × block | t₅ raw file, usage fields only (as t₅ r1 read t₄'s) | §4.5 re-estimate |
| t₅ S-Q outputs | v0.45 DEVIATIONS Entry 2 outputs | §5.1 |
| t₅ collection dates (first and last call) | t₅ raw file | MC_Gap, §4.6 |

---

## §10 Files

`osf/t6_draft/prereg/`: `PRE_REGISTRATION_t6_r0.md`, `PRE_REGISTRATION_t6_r1.md` (this file), `CHANGES_r0_r1.md`, `cost_estimate_t6_draft.json` and `.txt`. `osf/t6_draft/scripts/cost_t6_draft.py` (imports `osf/v45/scripts/reestimate_t4_v0_45.py`, `cost_estimate_v0_45.py` and `budget_v0_45.py` unchanged; reads t₄'s raw file at tag `v0.42-acquisition-locked` and `osf/v39/data/v39_raw.json`). Not yet written (§9): the acquisition fork, scorer, tests, dry run, DEVIATIONS, LOCK_STEPS, lock manifest.

---

## §11 Choices made in drafting (for the pre-registrant; each has a default)

1. **Panel.** Default: N3 repeated for every test, plus GPT-6.2 Astra and Claude Opus 5.5 on the S0 category questions × 3 (block 4x): $77.62 central / $161.45 high. Alternative: N3 only, t₅'s design ($72.90 / $152.05), which drops the panel rule's two extra models.
2. **Extra-arm scope.** Default: S0 category questions × 3 (π̂ and φ for the extra arms; no judge calls). Alternative: GPT-6.2 Astra also on the brand questions, without the Opus arm ($79.66 / $163.88); or both arms on the brand questions ($82.56 / $167.88, central above the $80 pause).
3. **Block order.** Default: block 4x before the search-on blocks (the arms are collected in every budget case; at the high estimate the $80 pause then falls inside search-on run 1). Alternative: 4x after block 7 (search-on run 1 complete at every estimate; the arms are cut first).
4. **Gemini 4 Carbon.** Default: excluded as restricted ("available to verified enterprise customers in select regions"). Note: v0.46 (#76) put `gemini-4-carbon` in its panel as generally available (STATUS, v0.46 pre-collection notes); the two studies read Google's status differently, and the coordinator may want one programme reading.
5. **Version number.** Default: v0.47 (lowest free on 2026-11-30); seeds 470041–470047 stay if the number changes.
6. **Window.** Default: Fri 2027-02-12 00:00 US Central, at most 72 hours, hard end Sun 2027-02-14 23:59:59 US Central.
7. **MC_Gap ranges.** Default: 75–110 days from t₄, 55–90 days from t₅.
8. **S-Q sensitivity on t₆.** Default: yes, as at t₄ and t₅ (v0.45 DEVIATIONS Entry 2).
9. **Thresholds.** Default: t₅'s (Presence 0.70 / 0.50; Consistency 0.50 / 0.30, n ≥ 40; components 0.50 / 0.30, n ≥ 30), and the same bars for `H_Series_Presence`.

---

## §12 Deviations from t₅'s lock (v0.45 r1, tag `v0.45-prereg-r1`), each with its reason

| # | t₅ (locked) | t₆ (this draft) | Reason |
|---|---|---|---|
| D1 | Hypotheses on t₄ → t₅ (`H_Stab_*`, seeds 450041–450046) | The same tests on t₄ → t₆ (`H_Stab3m_*`, seeds 470041–470046) plus `H_Series_Presence` (seed 470047) | the three-month question and the series; thresholds unchanged |
| D2 | Panel N3 only; rule 6: a newer flagship "is not added" | N3 plus GPT-6.2 Astra and Claude Opus 5.5 (S0 category questions) | the t₆ panel rule (newest GA flagship plus the current arm); v0.42 §6 allows an extra arm if the wave fits its $100 budget, which it does at the central estimate ($77.62); extra arms never enter a stability test |
| D3 | 876 calls, blocks 1–7 | 1,056 calls, block 4x added | D2 |
| D4 | At the high estimate only the projection pause applies (after block 5) | At the high estimate the $80 pause falls inside block 5 | block 4x's cost (§4.5) |
| D5 | J1 parity run before collection; judge reserve covers parity and coding | No parity run (J1 passed, Entry 1); same judge at three waves; reserve unchanged at $2.50 | Claude Sonnet 5.5 is active until at least 2027-09-28 |
| D6 | t₄ dependency: window moves if t₄ is late | Window anchored to t₄; t₅ absence makes the t₅ tests UNDETERMINED | t₆ is the +3-month wave of v0.42 §6 |
| D7 | MC_Gap 14–35 days | 75–110 days (t₄), 55–90 days (t₅) | wave spacing |
| D8 | Price table: three panel models and two judges | adds GPT-6.2 Astra ($8 / $40) | D2 |
| D9 | Cost from t₄'s usage at t₅ prices | the same method at t₆ prices; GPT-6.2 Astra by proxy; re-estimate from t₅'s usage before sending | t₅ data not yet collected |
| D10 | S-Q a deviation entry (Entry 2) after the lock | S-Q declared in the pre-registration | carried from t₅ |
| D11 | G1–G3 | adds G4 (t₅ parity) | three waves |

Unchanged: probes (byte-identical), registries, conditions, decoding, call modes of N3, call policy, retry, guard rules, coder pin, scorer functions, drop rule, verdict labels and thresholds, declarations.
