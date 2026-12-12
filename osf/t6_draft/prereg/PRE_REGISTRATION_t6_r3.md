
# AIAS™ Presence Measurement Protocol: Pre-Registration of the t₆ wave (provisional number v0.47), revision r3, DRAFT for the coordinator

**Study:** The t₆ wave. The t₄ wave on the newest models (v0.42), repeated three months later on the same probes, the same design and the same scorer as t₄ and t₅ (v0.45): stability of the parts of AIAS over three months (t₄ → t₆), over the whole newest-models series (t₄, t₅, t₆), and, as descriptives, against the legacy waves t₁–t₃. Google's slot in the series panel changes at t₆: Gemini 4 Argon is deprecated and its requests route to Gemini 4 Carbon from 2026-12-15 (§4.3). The slot is compared across waves and every verdict that includes it is labelled "model changed (Google slot)" (§2.1). Google's search-on calls are not made at t₆ (§4.5). Two extra arms sit beside the series panel: OpenAI's newest flagship and the current arm's Anthropic model.
**Design:** t₅'s locked design (pre-registration v0.45 r1, tag `v0.45-prereg-r1`) repeated: the 142 probes of the five-substrate omnibus (112 brand units), in a probe file byte-identical to t₄'s and t₅'s; the series panel N3 (Claude Fable 5.2 `claude-fable-5-2`, GPT-6 Astra `gpt-6-astra`, and in Google's slot Gemini 4 Carbon `gemini-4-carbon`) in t₅'s block order, with Google's slot asked in the search-off blocks only: 3 × (90 + 112) = 606 search-off calls and 2 × 90 = 180 search-on calls (Fable and GPT-6 Astra), 786 in all. Added, collected last (block 4x, after block 7): GPT-6.2 Astra (`gpt-6.2-astra`) and Claude Opus 5.5 (`claude-opus-5-5`) on the 30 category questions without search, three runs each (180 calls). Total 966 calls.
**Budget:** at most US$100 of paid model calls, hard cap, re-sends and the judge included; $80 pause as in t₅. Estimate (r3; `osf/t6_draft/scripts/cost_t6_r2.py`): **$77.25 central and $160.73 high** with the $2.50 judge reserve. Central stays under the $80 pause. High is a bound above the cap in every design that keeps t₅'s search-on blocks; the guard limits real spend (§4.5). r2's $82.49 / $169.43 included Google's search-on calls.
**Programme position:** third wave on the newest-models panel (t₄ = v0.42, Nov 11, 2026; t₅ = v0.45, from Dec 3, 2026; t₆ = this study, from Feb 12, 2027). It is (i) the data of the three-month stability paper; (ii) the last wave of the t₄–t₆ series that v0.42 §6 declares; (iii) a stored corpus for the studies that read t₆ (§1.1).
**Protocol version:** as v0.42 and v0.45: recall Presence (π̂), recognition and Consistency (φ, Methodology v1.8) computed by v0.42's own functions, imported unchanged through `osf/v45/scripts/score_v0_45.py`.
**Lock target (provisional):** tag `v0.47-prereg-rN` (N = the revision that locks) on branch `v0.47`, pushed to `origin`, with an OSF deposit at `ec6wh` → `v47/` before any t₆ call. The number is provisional and takes the next free number when scaffolded. Seeds (§2.1) stay fixed if the number changes.
**Pre-registrant:** Pablo Ulpiano González Castro
**Status:** r3 draft for the coordinator, written on 2026-12-12 by the AIAS runner on branch `t6-prep-r2`. It applies the six decisions the pre-registrant approved on 2026-12-12 at 1:59 pm US Central ("Ok") on r2's recommendations (§9, §11) and carries study v1.34's requests of t₆ (§1.2). Nothing is locked, tagged, deposited or published; no model was called and no paid request was made. t₅ is collected and scored (tags in "Depends on"); the §9.1 placeholders for t₅'s values are still unfilled and wait for the filled revision that locks. Under the programme rule for new collections, the filled text that reaches the pre-registrant locks 24 hours later unless he holds.
**Collection window:** first call not before Fri 2027-02-12 06:00 UTC (00:00 US Central); every call within 72 hours of the first; no new request after Sun 2027-02-14 23:59:59 US Central (2027-02-15 05:59:59 UTC).
**Depends on:** t₄ (v0.42) locked, collected, coded and scored (tags `v0.42-prereg-r1`, `v0.42-acquisition-locked`, `v0.42-scoring-locked`); t₅ (v0.45) locked (tag `v0.45-prereg-r1`, 2026-11-12), J1 passed (DEVIATIONS Entry 1: Claude Sonnet 5.5, 216 of 216), collected and scored (tags `v0.45-acquisition-locked`, `v0.45-scored`, `v0.45-scoring-locked`).

---

## §1 Context

v0.42 §6 declares the series: "t₅ (target 2026-12-03) and t₆ (target 2027-02-12) re-ask the same probes to the same three model IDs with the same design (§4.2), conditions, runs, call modes, call policy and budget guard, each under its own pre-registration and its own $100 budget". It adds: "A newer flagship released before t₅ or t₆ is added as an extra arm only if the wave still fits its $100 budget, and is never substituted. If a model is retired or changed, the series continues on the remaining models and says so." This document is t₆'s pre-registration.

Four facts shape r3 (§4.3):

1. Google released Gemini 4 Argon on October 13, 2026 and announced its deprecation on December 1, 2026: from December 15, 2026 requests to `gemini-4-argon` route to `gemini-4-carbon` at Carbon's rates. Gemini 4 Carbon has been generally available on the Gemini API since November 10, 2026. Google's slot in t₆ is therefore Gemini 4 Carbon, under v0.45 §4.3 rule 2. This corrects r1, which read Carbon as restricted from a Google Cloud page and excluded it.
2. v0.45 §4.3 rule 3 would keep the replacement out of every t₄ → t₆ test. The pre-registrant decided on 2026-12-12 to read the provider slot as the model of the test: Google's slot is compared across waves (Argon at t₄ and t₅, Carbon at t₆) and every verdict that includes it is labelled "model changed (Google slot)", the rule of study v1.34's D3. This departs from rule 3 and is recorded as D12 (§12). `H_Stab3m_Consistency` is therefore measurable (§2.3).
3. OpenAI's models page lists GPT-6.2 Astra first under "Flagship models" and no longer lists GPT-6 Astra; the GPT-6 Astra page, price and API ID remain (read 2026-11-30; re-read at the lock).
4. The v0.23 recognition judge for t₄ and t₅ is Claude Sonnet 5.5 (J1 PASS, v0.45 DEVIATIONS Entry 1), retirement not sooner than 2027-09-28, so t₆ keeps it with no new parity run.

### §1.1 Dependents: what each study that reads t₆ needs from it

Each locked dependent binds t₆'s design; r3 designs around the table, and no locked study is changed. Blocks are numbered as in §4.2. Because Google's search-on calls are not made (§4.5), no study reads a Google search-on answer from t₆.

| Dependent | State | Reads from t₆ | Blocks | Providers | What it means for t₆'s design |
|---|---|---|---|---|---|
| Study v1.34 (Grounding redesign), branch `grounding-redesign-prereg`, r2 tip 96c8d040 | not locked | S1 Phase B answers with provider, model, sources, citations, call time and served ID; coded tables and the brand table of blocks 1–4 for its P and C* comparators (it computes them itself) | 5–7 (answers); 1–4 (tables) | Anthropic and OpenAI answers analysed. Google's search-off answers (blocks 1–4, Carbon in the slot) enter its comparators | Keep the S1 blocks and their fields; block 4x not read; 4x after block 7 (its D6) and the other requests are met in §1.2. Its comparators at t₆ are built on a two-model S1 panel (Fable and GPT-6 Astra) because Google's search-on calls do not exist |
| Study v1.22 Stage 2 (locked, tag `v1.22-prereg-r1`, `d62c711b`), legs `HB45_t5t6` (seed 122451), `HB45_t4t6` (122452), D45 | locked | t₆ raw file at `v0.47-acquisition-locked`; coded tables and brand table at t₆'s scored commit; S1 Phase B `sources` | 5–7 (S1 answers); 1–4 (tables) | Panel taken from the answered S1 records: at t₆ Anthropic and OpenAI. With fewer than two models having S1 answers the leg is NOT MEASURED; it refuses to run unless t₆'s tags are on `origin` and v1.22 Stage 1 exists | Two models still measure, on a panel of two where t₄ and t₅ had three (listed for the independent review, §11 item 7). Extra arms are S0 only and never enter. Locked code names `gemini-4-argon` (`A.GEM4`), so its rule MQ4 (unresolved Google domains) does not apply to Carbon in S0; it cannot be changed (§11 item 9) |
| t₆'s own component legs (§2.7) | this study | Grounding: none computed; v1.22's `HB45_t4t6` verdict is carried. Coverage and Sentiment NOT MEASURED; Ranking stored (S0) | 5–7; 1–3 | as v1.22 | One test, one owner: v1.22's `HB45_t4t6` and a t₆ Grounding leg would be the same test (t₄ → t₆, G*). t₆ carries v1.22's verdict, as at t₅ (v0.45 §2.6: "if Grounding Paper B pre-registers the same retest before t₅'s answers exist, its verdict is carried instead"). Applied in §2.7 and in the scorer |
| Study v0.49 (locked r1, tag `v0.49-prereg-r1`, `40628432`; r4 draft) | locked | only t₆'s completion record; its own window Feb 15 to Mar 5, 2027 | none | Gemini 4 Carbon itself | No design need; t₆'s window ends Feb 15, 05:59:59 UTC, before v0.49's |
| Arm A (locked, tag `arm-a-prereg-r1`) | locked | `H_A7` (t₄ → t₆ ΔP, 18 cars, SECONDARY) requires "t₆ uses t₄'s panel" and collection by 2027-03-31 | 1–4 | the t₄ panel | With the provider-slot reading the panel is t₄'s by slot and labelled "model changed". Whether that meets Arm A's condition is Arm A's text to decide; locked, so listed for Pablo (§11 item 8) |
| AIAS 5.0 (r0, tag `aias-5.0-prereg-r0`) | not locked | P and C* of t₆ by t₆'s scorer; `H_Stab3m_Presence` as issued; G*_t6 from v1.22 Stage 2; TONE not measured | 1–7 | N3 | Its r0 text says N3 includes Argon at t₆ and needs Carbon wording. C* at t₆ exists (φ on the three slots, labelled) |
| AIAS 4.0 (locked; DEVIATIONS Entry 2) | locked | the Grounding redesign is tested once on t₆, through v1.34 | 5–7 | as v1.34 | No design need beyond v1.34's |
| Three-month stability paper | planned | `H_Stab3m_*` | 1–7 | N3 | The paper reads results labelled "model changed (Google slot)" |
| Studies v0.50 and v1.25 (locked) | locked | v0.50: a schedule row (t₆ Feb 12 to 14); v1.25: lists the #45 Stage 2 only | none | none | No interaction |
| Studies v1.12 and v1.13 Paper B | planned | no t₆ data beyond v1.22's | none | none | none |

### §1.2 Requests of study v1.34 and how t₆ meets them

From the lock-gate check of v1.34 r2 (lock-day item L7) and v1.34's decisions D4 and D6. Each is a statement about t₆ that v1.34 checks against t₆'s locked text.

1. **Panel and replacement rule, including a mid-window replacement.** The series panel is Claude Fable 5.2 (`claude-fable-5-2`), GPT-6 Astra (`gpt-6-astra`) and, in Google's slot, Gemini 4 Carbon (`gemini-4-carbon`); the replacement rule is v0.45 §4.3 as applied in §4.3. Nothing is replaced inside the window. The script asks one model ID per slot for the whole window and has no fallback model. If a model's requests keep failing after the retry policy, its remaining calls stay unanswered, no other ID is asked in its place, and v0.42's 90% drop rule decides whether the model is retained. A call whose served ID differs from the requested ID is excluded by v0.42's served-ID rule. So a slot never holds two models inside t₆ (v1.34 S2a); a replacement happens only before the window, at the lock or the availability record, and is recorded in DEVIATIONS.
2. **Record fields.** Every raw record carries `provider`, `model_requested`, `served_model`, `condition`, `phase`, `run`, `search` (with `search.citations` and `search.sources` in the S1 condition) and the call times `started_utc` and `finished_utc`, one JSON line per attempt, as t₅'s records do (the record builder is t₅'s, unchanged).
3. **Raw path and acquisition tag.** Raw file `osf/v47/data/t6_raw.jsonl`; acquisition tag `v0.47-acquisition-locked` (provisional number; both change together if the number changes at the scaffold, and the lock text names the final names).
4. **MC_Gap (the median S1 call time).** The scorer reports the median S1 call time of each wave (t₄, t₅ and t₆; at t₆ from Fable and GPT-6 Astra, the models that have S1 calls) under `MC_Gap.S1_median_call_time_utc`, next to the S0 gap check.
5. **Block 4x after block 7.** Done (§4.2, v1.34 D6).
6. **Availability record.** The record of 2027-02-11 carries `v1_34_prereg` with the tag name and `on_origin: true`; the acquisition script refuses without it, and the scorer reports it under `MC_Available.v1_34_tag_on_origin` (v1.34 D4). If v1.34 is not locked by then, t₆'s availability record cannot be completed and the collection waits for a decision (§11 item 10).

v1.34 computes its comparators from t₆'s coded tables and brand table itself, so t₆'s brand-table schema does not change for it.

---

## §2 Pre-registered hypotheses

### §2.1 Definitions

Everything in v0.45 §2.1 applies unchanged, with t₆ in place of t₅ where a test names the later wave: the 112 brand units; Phase A and Phase B; π̂ with the answered calls as denominator; φ by the v1.8 formula and the 2-of-3 rule; S0 and S1; ρ_pw (v0.42 clarification C25); α = 0.05 per test, no multiplicity correction; permutation p (one-sided, y shuffled within substrate, 10,000 draws); bootstrap (brands within substrate, 10,000 resamples, percentile 95% interval); verdict labels CONFIRMED, PARTIAL, FALSIFIED, UNDETERMINED. In addition:

- **Waves.** t₄ = v0.42's answers; t₅ = v0.45's answers; t₆ = this study's answers. All are coded by the same coder and judge (§5.1) and scored by the same functions.
- **Series panel and the Google slot.** N3 at t₄ and t₅ is Claude Fable 5.2, GPT-6 Astra and Gemini 4 Argon. At t₆ Google's slot is Gemini 4 Carbon (v0.45 §4.3 rule 2). The three slots are the unit of the series: Google's slot is compared across waves with Argon at t₄ and t₅ and Carbon at t₆, and every verdict that includes the slot carries the label "model changed (Google slot)" (study v1.34's D3). In the scorer, Carbon's records are read as the slot's model after the served ID is checked to be Carbon's own; the original IDs are kept in the records and in the descriptives.
- **Common panel.** For a test on waves W, the N3 slots retained (v0.42 §5.4 drop rule) in the condition at every wave in W. In S0 that is the three slots at every wave. In S1 Google's search-on calls are not made at t₆ (§4.5), so the slot is short in S1 and v0.42's 90% rule retains Fable and GPT-6 Astra: S1 tests run on two models and carry the label "reduced panel". The extra arms (§4.3) never enter a common panel.
- **Seeds.** 470041 (`H_Stab3m_Presence`), 470043 (`H_Stab3m_Consistency`), 470044 (`H_Stab3m_Search_Presence`), 470045 (descriptives), 470046 (component legs), 470047 (`H_Series_Presence`). 470042 is not used. `H_Stab3m_Drift` uses exact enumeration.

### §2.2 PRIMARY: `H_Stab3m_Presence`: recall Presence holds over three months

**Statement.** On the same three provider slots and the same questions, recall Presence orders brands at t₆ as it did at t₄.
**Operationalisation.** x = π̂_{b,N3,S0} at t₄; y = π̂_{b,N3,S0} at t₆; all 112 brands; the three slots in S0 (Google's slot: Argon at t₄, Carbon at t₆).
**Test.** ρ = ρ_pw(x, y); permutation p (seed 470041); bootstrap interval.
**Verdict rule.** CONFIRMED if ρ ≥ 0.70 and p < 0.05 · FALSIFIED if ρ < 0.50 · PARTIAL otherwise · UNDETERMINED if fewer than two N3 slots are retained in S0 at both waves. The label "model changed (Google slot)" is attached to the verdict.
**Rationale.** The thresholds are v0.45's (`H_Stab_Presence`), so the three-week and three-month results are read on one scale. The slot is read as a provider slot because the question is whether a provider's flagship answers the same questions alike over time; the label keeps the model change in view.
**Reported alongside.** As v0.45 §2.2: per-substrate Spearman ρ; per-model ρ_pw; level shift Δ with bootstrap interval; P_S0 at both waves (v0.23 codes from Claude Sonnet 5.5 at both waves). The sensitivity without the slot (§2.9 item 4) sets the two models that did not change beside these, with no verdict.

### §2.3 SECONDARY: `H_Stab3m_Consistency`

As v0.45 §2.3 with t₆ in place of t₅ (x = φ at t₄, y = φ at t₆; seed 470043; φ on the three slots): UNDETERMINED if n < 40 or an N3 slot is dropped in S0 at either wave · CONFIRMED if ρ ≥ 0.50 and p < 0.05 · FALSIFIED if ρ < 0.30 · PARTIAL otherwise. The verdict carries the label "model changed (Google slot)". Under v0.45 §4.3 rule 3 read literally this test would be UNDETERMINED; the decision of 2026-12-12 reads the slot as the unit, so the test is measured (§12 D12).

### §2.4 SECONDARY: `H_Stab3m_Drift`

As v0.45 §2.4 with t₆ in place of t₅, per slot: six runs (three at t₄, three at t₆), W_m, X_m, D_m, SR; exact enumeration of the 20³ = 8,000 splits; the same UNDETERMINED, CONFIRMED (p_exact ≥ 0.05 and SR ≥ 0.90) and FALSIFIED (p_exact < 0.05 and SR < 0.75) rules. Google's six runs are Argon three times at t₄ and Carbon three times at t₆; the verdict carries the label "model changed (Google slot)", and a drift in Google's slot reads as drift of the slot's model across a model change.

### §2.5 SECONDARY: `H_Stab3m_Search_Presence`

As §2.2 with S1 in place of S0 (seed 470044), on the models with S1 answers at both waves: Fable and GPT-6 Astra, label "reduced panel". The slot has no S1 answers at t₆, because Google's search-on calls are left out. Its result leaves §2.2's verdict as it is. UNDETERMINED if fewer than two models are retained.

### §2.6 SECONDARY: `H_Series_Presence`: the three waves agree pairwise

**Statement.** On the common panel of all three waves, recall Presence orders brands alike at t₄, t₅ and t₆.
**Test.** The three pairwise ρ_pw of π̂_{b,N3,S0} on the three slots: ρ₄₅, ρ₄₆, ρ₅₆, each with a permutation p. One test, one owner (as v0.45 §2.6): ρ₄₅ and its p are carried from v0.45's `H_Stab_Presence` when v0.45's common panel equals this one (the three slots, so normally it does; otherwise recomputed here with seed 470047 and labelled so); ρ₄₆ and its p come from §2.2; ρ₅₆ is computed here (seed 470047). The verdict carries the label "model changed (Google slot)".
**Verdict rule.** UNDETERMINED if t₅ was not collected or scored, or fewer than two N3 slots are retained in S0 at all three waves · CONFIRMED if all three ρ ≥ 0.70 and all three p < 0.05 · FALSIFIED if any ρ < 0.50 · PARTIAL otherwise.
**Reported alongside.** The decay contrast ρ₄₅ − ρ₄₆ with a paired bootstrap interval (seed 470045); its value is descriptive.

### §2.7 The six parts

As v0.45 §2.6 with t₄ → t₆ in place of t₄ → t₅: Presence and Consistency from this study; Ranking: no confirmatory retest at t₆ (v1.14's H3 used t₅), the S0 category answers are stored; **Grounding: no test is computed in t₆.** Study v1.22 Stage 2's `HB45_t4t6` is the same test, and t₆ carries v1.22's verdict, as t₅ carried v1.22's HB2 (v0.45 §2.6; decision of 2026-12-12). The scorer stores the carried verdict with the SHA-256 of the file it was read from, or reports NOT MEASURED when v1.22's verdict is not supplied; a locked Grounding score given to the t₆ scorer is ignored. Coverage and Sentiment: component legs with v0.45's rules (seed 470046) when a locked score exists at t₄ and t₆; otherwise NOT MEASURED. No composite.

### §2.8 Manipulation checks

As v0.45 §2.7, on t₆ (786 expected N3 calls: 202 per slot in S0 and 90 per model in S1 for Fable and GPT-6 Astra; 180 extra-arm calls checked separately), with: **MC_Gap:** median S0 call time at t₆ minus that at t₄ expected between 75 and 110 days, and t₆ minus t₅ between 55 and 90 days (from t₄'s collection day, 2026-11-11, and t₅'s first window day, 2026-12-03, to 2027-02-12: 93 and 71 days); outside, flagged; the median S1 call time of each wave is reported beside it (study v1.34's request). **MC_Served:** served IDs compared with t₄'s and t₅'s; Google's slot must be served as the requested `gemini-4-carbon` (any served ID that differs from the requested one is flagged and the call excluded), and its change from Argon is flagged by construction and labelled "model changed". **MC_Complete_t6_panel:** 786 expected N3 calls on the t₆ panel (flag only; v0.42's own MC_Complete counts Google's search-on calls, which are not made, so it is read beside this one). **MC_Available:** the availability record (§4.3) marks Fable, GPT-6 Astra, Gemini 4 Carbon and both extra arms, and records study v1.34's tag on origin; Argon marked available does not stand in for Carbon. **MC_Judge:** Claude Sonnet 5.5 is still active on Anthropic's deprecations page on the availability date.

### §2.9 Pre-registered descriptives (no verdicts)

1. v0.45 §2.8 items 1–6, on t₄ → t₆ and t₅ → t₆, on the common panel.
2. **Extra arms.** Provider continuity: ρ_pw of GPT-6.2 Astra's π̂ at t₆ with GPT-6 Astra's at t₆ and at t₄; ρ_pw of Claude Opus 5.5's π̂ at t₆ with Claude Fable 5.2's at t₆; run-pair reliability of each arm.
3. **Legacy waves t₁–t₃.** ρ_pw of π̂ at t₆ (S0) with the legacy panel's π̂ at t₁, t₂ and t₃ (`osf/v41/v41_three_wave_table.csv`), beside v0.42's t₃ → t₄ generation contrast. Different models: descriptive only.
4. **Google's slot.** Gemini 4 Carbon's π̂ and run-pair reliability at t₆, with its answered share of 202 and its served IDs, and its ρ_pw with Argon's π̂ at t₄ and at t₅ as provider continuity (v0.45 §4.3 rule 3); and a sensitivity without the slot: `H_Stab3m_Presence`'s ρ on Fable and GPT-6 Astra alone (seed 470045). No verdict, and no number of this item enters a hypothesis.

---

## §3 Brand registries

Unchanged from t₁–t₅: the five omnibus registries as t₄'s probe file and coder read them. Conflict-of-interest handling carried forward unchanged (§8).

---

## §4 Probes and collection

### §4.1 Probe file

The t₆ probe file is a byte copy of `osf/v45/prereg/probes_v0_45.jsonl`, itself a byte copy of `osf/v42/prereg/probes_v0_42.jsonl` (142 lines: Phase A 112, Phase B 30). SHA-256 of both: `7aa246ee1b28a9bf4f55b8a5c124f099a75bb4ca029c0e42bf2ba1459c6323aa`.

### §4.2 Design

| Block (collection order) | Phase | Condition | Run | Models | Calls |
|---|---|---|---|---|---|
| 1–3 | B (30 category questions) | S0 | 1, 2, 3 | N3 (three slots) | 270 |
| 4 | A (112 brand questions) | S0 | 1 | N3 (three slots) | 336 |
| 5–7 | B | S1 | 1, 2, 3 | Claude Fable 5.2, GPT-6 Astra | 180 |
| 4x (4x-1 to 4x-3) | B | S0 | 1, 2, 3 | GPT-6.2 Astra, Claude Opus 5.5 | 180 |
| **Total** | | | | | **966** |

Blocks 1–7 are t₅'s blocks, with Google's slot left out of the search-on blocks 5–7 (decision R2-D, §4.5): 876 − 90 = 786 N3 calls. Block 4x runs last, after block 7, as study v1.34 requested (its decision D6): the S1 runs that v1.34 and v1.22 read are complete before any extra-arm call, and a budget stop cuts the extra arms first. Blocks are identified by a panel tag as well as by phase, condition and run, because block 4x repeats the (phase, condition, run) of blocks 1–3 (§9, "Code changed to follow the text").

### §4.3 Panel, verification and the replacement rule

**Panel rule (decided for t₆).** The newest generally available flagship of each provider, plus the current arm; restricted and pre-release models out. Sources: the programme plan of Nov 9, 2026 (roadmap line: "latest-models wave t4 now (newest generally available flagship per provider + the current arm; t5 at +3 weeks, t6 at +3 months)"), stated as decided for t₆ in the coordinator's brief for r0 (2026-11-30; approved by the pre-registrant that morning). The series panel N3 is kept for every stability test (v0.42 §6: an extra arm is "never substituted"); Google's slot is filled by the vendor-named replacement (rule 2 below). The two models outside N3 are the extra arms. Before collection, a free models-list request on each programme account confirms that `gpt-6.2-astra`, `claude-opus-5-5` and `gemini-4-carbon` are served (as t₅ did on 2026-11-11 for its judge); no such request was made for r3.

**Verification of Google's slot** (Google's own pages on the Gemini API host, read 2026-12-12 at about 19:22 UTC, HTTP 200; URL, byte count and SHA-256 of each page are in `vendor_pages_t6_r2.txt`; to be re-read at the lock and again for the availability record the day before the window):

| Page | What it says |
|---|---|
| https://aistudio.google.com/docs/deprecations | "`gemini-4-argon` is deprecated. Effective December 15, 2026 ... API requests to `gemini-4-argon` will automatically route to `gemini-4-carbon` at Gemini 4 Carbon rates." Table row: `gemini-4-argon`, October 13, 2026, December 15, 2026, replacement `gemini-4-carbon`. `gemini-4-carbon`: November 10, 2026, "No shutdown date announced". |
| https://aistudio.google.com/docs/changelog | November 10, 2026: "Gemini 4 Carbon (`gemini-4-carbon`) generally available (GA)". December 1, 2026: the Argon deprecation entry; "Both models share the same API schema and rate limits"; introductory pricing ended November 30; Standard $4.00 input and $20.00 output (thinking tokens included) per 1M. |
| https://aistudio.google.com/docs/models/gemini-4-carbon | "Stable: `gemini-4-carbon`"; Batch API and Grounding with Google Search supported. |
| https://aistudio.google.com/docs/models/gemini-4-argon | "deprecated ... Starting December 15, 2026, API requests automatically route to Gemini 4 Carbon." |
| https://aistudio.google.com/docs/pricing | Carbon Standard $4.00 / $20.00; Batch $2.00 / $10.00; Grounding with Google Search 5,000 free requests a month (shared across Gemini 3 and newer models), then $14 per 1,000, 1,500 a day cap. |
| https://aistudio.google.com/docs/whats-new-gemini-4-carbon | "Migrate from Gemini 4 Argon": requests to Argon route to Carbon from December 15, 2026; rates match; no schema change. |

Corroboration: study v1.28's availability record (read 2026-12-06, 06:07 UTC) quotes the same deprecation row; study v0.49's pre-lock length check (2026-12-08, 12 Carbon calls) recorded the served model as `gemini-4-carbon` and thinking tokens of 591 to 1,665 per call (largest output plus thinking 2,741 tokens, 0.167 of the 16,384 cap). r1's reading of Carbon as restricted rested on a Google Cloud page ("available to verified enterprise customers in select regions") and holds for that channel only; the Gemini API lists Carbon as generally available, and study v0.46 read it so (r1 §11 item 4 is resolved).

**Other providers** (vendors' own pages, read 2026-11-30, 14:15–14:25 UTC; to be re-read at the lock and for the availability record):

| Provider | Model | t₆ role | What the page says |
|---|---|---|---|
| Anthropic | Claude Fable 5.2 `claude-fable-5-2` | N3 | "Latest. Released November 9, 2026"; Active (latest); retirement not sooner than November 9, 2027 (https://platform.claude.com/docs/en/models/fable-5-2/overview). Claude Mythos 5.2 is offered only to verified organizations: restricted, excluded. |
| | Claude Opus 5.5 `claude-opus-5-5` | extra arm | Active, not sooner than September 22, 2027; Claude Sonnet 5.5 (judge) Active, not sooner than September 28, 2027 (https://platform.claude.com/docs/en/about-claude/model-deprecations). |
| OpenAI | GPT-6 Astra `gpt-6-astra` | N3 | Model page, price and snapshot `gpt-6-astra` remain; no deprecation notice (https://developers.openai.com/docs/models/gpt-6-astra, https://developers.openai.com/api/docs/deprecations). No longer listed on the models page. |
| | GPT-6.2 Astra `gpt-6.2-astra` | extra arm | First under "Flagship models" (https://developers.openai.com/api/docs/models); released 2026-11-17 (https://developers.openai.com/api/docs/changelog); no dated snapshot; its "Private preview" note applies to the Google Cloud channel only, and the programme calls OpenAI's API directly. |

**Availability record.** On 2027-02-11 the coordinator re-reads these pages and writes the availability record (per model: available or not, page, time read, quoted status), and adds `v1_34_prereg` with the tag name and `on_origin: true` for study v1.34's pre-registration tag (v1.34 decision D4). The acquisition script refuses unless every N3 model, with Gemini 4 Carbon in Google's slot, is marked available and the v1.34 tag is recorded on origin; an extra arm marked unavailable is dropped and logged.

**Replacement rule applied** (v0.45 §4.3):

- Rule 2. The vendor-named replacement fills the slot: Google names `gemini-4-carbon` as `gemini-4-argon`'s replacement, so Google's slot at t₆ is Gemini 4 Carbon. All t₆ calls use the requested ID `gemini-4-carbon`; none uses `gemini-4-argon`, so no t₆ call depends on the automatic routing of December 15.
- Rule 3. As written, the replacement enters no t₄ → t₆ test and is reported as provider continuity. **Deviation (D12), decided 2026-12-12:** the provider slot is the unit of the test, Google's slot is compared across waves and labelled "model changed (Google slot)", the rule of study v1.34's D3. Carbon's continuity with Argon is also reported as a descriptive (§2.9 item 4), with a sensitivity that leaves the slot out.
- Rule 4. Carbon's price is added to the budget table (§4.5).
- Rule 5. The replacement and the deviation from rule 3 are recorded as entries in the t₆ DEVIATIONS file at the lock, written from §12 D12.
- **No replacement inside the window.** If a model becomes unavailable or is served under another ID during the window, the script asks no other model in its place (§1.2 item 1). A replacement happens before the window only, at the lock or at the availability record.

GPT-6 Astra's absence from OpenAI's models page is no retirement. If OpenAI retires it before t₆, rule 2 fills OpenAI's slot with the named replacement or the newest GA flagship, which is GPT-6.2 Astra today, and block 4x's GPT-6.2 Astra arm then becomes OpenAI's N3 slot in the full design.

### §4.4 Conditions, decoding and call policy

Exactly v0.45 §4.4 (t₄'s code at `58d1891` with C26–C28). N3 call modes as at t₅: Claude Fable 5.2 through the Message Batches API, GPT-6 Astra and Gemini 4 Carbon synchronous (decision of 2026-12-12: Carbon is called synchronously, as Argon was, and not through Google's Batch API). The extra arms use the call mode of their provider's N3 model: GPT-6.2 Astra synchronous (standard), Claude Opus 5.5 through the Message Batches API; S0 only; provider-default decoding; output cap 16,384 tokens. Carbon's thinking tokens are billed as output and recorded per call. The acquisition script is generated from `acquire_v0_45.py` at tag `v0.45-prereg-r1` by `_fork_v0_47.py`; a test checks that the generated file reproduces byte for byte. Only paths, tag, window, batch request IDs, the panel entries (Carbon in Google's slot, which is asked in S0 only), the block order and the price table change.

### §4.5 Budget

**Cap.** $100 of paid model calls, including re-sends and the judge. **Pause.** $80, then `--approve-past-80`.

**Decision (2026-12-12): option R2-D.** Google's search-on (S1) calls are dropped and Google's search-off calls stay. As a result no study reads a Google search-on answer from t₆. The S1 blocks 5–7 ask Fable and GPT-6 Astra only.

**Prices** (US$ per 1M tokens in / out; Google's row read 2026-12-12, the others 2026-11-30):

| Model | Standard | Batch | Search | Source |
|---|---|---|---|---|
| Claude Fable 5.2 | 8 / 40 | 4 / 20 (used) | $10 per 1,000 | https://platform.claude.com/docs/about-claude/pricing |
| Claude Opus 5.5 | 4 / 20 | 2 / 10 (used) | (S0 only) | same |
| Claude Sonnet 5.5 (judge) | 2 / 10 | 1 / 5 | n/a | same |
| GPT-6 Astra | 10 / 50 | 5 / 25 | $10 per 1,000 calls | https://developers.openai.com/api/docs/pricing |
| GPT-6.2 Astra | 8 / 40 (used) | 4 / 20 | (S0 only) | same |
| Gemini 4 Carbon | 4 / 20 (used; thinking billed as output) | 2 / 10 (not used) | none (no search-on call) | https://aistudio.google.com/docs/pricing |

Carbon's standard rates equal Argon's (4 / 20), so the table changes no rate; the cost rises through the number of tokens Carbon uses (below).

**Estimate (r3).** `osf/t6_draft/scripts/cost_t6_r2.py` → `cost_estimate_t6_r3.json` / `.txt` (the script keeps its r2 name; its first design is r3's). N3's Anthropic and OpenAI lines: t₄'s recorded usage re-priced on 2027-02-12 by t₅'s own `reestimate_t4_v0_45.estimate()` (it reproduces t₄'s recorded $67.4551 line by line). Google's line: t₄'s Argon search-off usage multiplied by the Carbon-to-Argon cost ratio measured by study v0.49 r4 on search-off calls (central 1.827, high 1.895). That is the measured case: r3 has no Carbon search-on call, so the unmeasured search-on ratio of r2 no longer enters. GPT-6.2 Astra: a proxy, t₄'s GPT-6 Astra usage priced at GPT-6.2 Astra's list price. Claude Opus 5.5: the basis t₅ r0 used.

| Block | Calls | Central / high | Cumulative central / high (with $2.50 reserve) |
|---|---|---|---|
| 1 B-S0 run 1 | 90 | 3.45 / 7.57 | 5.95 / 10.07 |
| 2 B-S0 run 2 | 90 | 3.42 / 7.57 | 9.37 / 17.64 |
| 3 B-S0 run 3 | 90 | 3.53 / 7.57 | 12.91 / 25.21 |
| 4 A-S0 run 1 | 336 | 8.51 / 10.80 | 21.42 / 36.02 |
| 5 B-S1 run 1 (Fable, GPT-6 Astra) | 60 | 16.37 / 38.44 | 37.79 / 74.45 |
| 6 B-S1 run 2 | 60 | 17.02 / 38.44 | 54.81 / 112.89 |
| 7 B-S1 run 3 | 60 | 17.72 / 38.44 | 72.53 / 151.32 |
| 4x extra arms, B-S0 × 3 | 180 | 4.73 / 9.40 | 77.25 / 160.73 |

**Result.** Central $77.25 (r2: $82.49), high $160.73 (r2: $169.43). Central stays $2.75 under the $80 pause and $22.75 under the cap. After block 5 the projection is $37.79 + 2 × $16.37 = $70.53 at central, so the projection rule does not pause. At the high bound the projection is $151.32 after block 5 and pauses the wave before S1 run 2; the $80 and $100 lines are reached inside block 6. The high figure exceeds the cap in every design that keeps t₅'s search-on blocks (the N3 blocks alone reach $151.32 at the high bound, without the extra arms), so it is an outer bound that the guard turns into a stop. Savings against r2: $5.23 central and $8.71 high. Reproductions: r1's $77.62 / $161.45 at Argon's rates and study v1.34's $82.91 / $170.15 (to within a cent, by applying the ratio to Google's whole line) are reproduced by the same script.

**Judge.** The $2.50 reserve of `budget_v0_45.py` is kept. t₆ needs 72 judge calls (the N3 v0.23 Phase A answers) and no parity run; t₅ §4.5 bounds 288 such calls on Claude Sonnet 5.5 at $0.89.

**Guard.** v0.45's `Ledger`: $80 pause, $100 hard stop, projection pause after block B-S1 run 1 (spend plus twice that block's cost above $100). The projection is read after block 5, before blocks 6 and 7, and a resumed run applies it once; with block 4x last, the extra arms are the first calls that a stop withholds (tests cover the order, the projection and the resume).

**Carbon search-on check.** Not needed. The lock-day paid check of Carbon's search-on tokens that r2 proposed measured a quantity that t₆ no longer uses, because t₆ makes no Carbon search-on call. If Google's search-on calls are restored in a later revision, the check returns as a lock-day item that needs the pre-registrant's go.

**[T5-PENDING] re-estimate.** Before sending, §4.5 is re-estimated from t₅'s recorded usage (as t₅ r1 did from t₄'s), figures only.

### §4.6 Window, order and dependencies

- **Lock first**, 24 hours after the filled text reaches the pre-registrant unless he holds; before 2027-02-12.
- **Window** as in the header; enforced by the script. One paid collection at a time.
- **If t₅ is missing:** not applicable now (t₅ is collected and scored); if its record were unusable, `H_Series_Presence` and the t₅ → t₆ descriptives are UNDETERMINED and G4 is skipped; the t₄ → t₆ tests are unaffected. If t₅'s last call falls less than 55 days before the window, MC_Gap flags it.
- **Order after the lock:** (1) the free models-list check and the availability record (2027-02-11); (2) from 2027-02-12, collection under `caffeinate -w`; (3) tag `<number>-acquisition-locked`, pushed; (4) coding (§5.1); (5) scoring once. The scorer takes v1.22 Stage 2's `HB45_t4t6` verdict by path (`--v122-grounding`) when it exists. Study v1.22 Stage 2 refuses to run until the tags of (3) and the scoring tag are on `origin`; study v1.34's tag is checked in (1).

---

## §5 Analysis plan

### §5.1 Coding

- **Mentions, URL removal, v0.19–v0.22 recognition:** v0.42's certified coder (`code_t4_v0_42.py`, blob `2d36735d512cf9e13b74010ba5a7f655fc7de0bc`), unchanged, for every wave, Carbon and both extra arms.
- **v0.23 recognition (Phase A, N3 only):** Claude Sonnet 5.5, the J1 winner of v0.45 (DEVIATIONS Entry 1: 216 of 216 binary agreements with Claude Sonnet 4.5; t₄ 72 of 72), with v0.45's request settings. The judge is the same at t₄, t₅ and t₆; no new parity run. If Claude Sonnet 5.5 is unavailable at t₆, v0.45's J1 rule is run again on its fallback before any t₆ answer is coded.
- **S-Q sensitivity:** v0.45 DEVIATIONS Entry 2's S-Q (typographic quotes normalised) is run on t₆ as on t₄ and t₅, as a sensitivity beside the primary coding.

### §5.2 Computation

By a t₆ scorer (`score_v0_47.py`, draft) that imports `score_v0_45.py` (and through it v0.42's functions) unchanged, tested on synthetic data before the lock, run once. It reads Carbon's records as Google's slot (after checking the served ID is Carbon's own), labels every verdict that includes the slot "model changed (Google slot)", carries v1.22's Grounding verdict, computes the slot descriptives of §2.9 item 4, reports the median S1 call times, and requires an availability record that names Gemini 4 Carbon and study v1.34's tag. The scorer's draft status line reads "DRAFT scorer (r3); not locked".

### §5.3 Gates

G1 probe parity, G2 call parity, G3 t₄ parity (as v0.45 §5.3), and **G4 t₅ parity [T5-PENDING]:** π̂ and φ recomputed from v0.45's coded t₅ tables equal v0.45's scored values exactly.

### §5.4 Model drop rule and missing data

v0.45 §5.4 at each wave, on the slots. Google's slot has no S1 calls at t₆ by design, so the drop rule leaves it out of every S1 test.

### §5.5 Reporting

Every test and descriptive, including failures and undetermined results.

---

## §6 What t₆ provides to other studies

Grounding Paper B and study v1.34: the S1 answers of Fable and GPT-6 Astra with their search records and served IDs (no Google search-on answer exists). Study v1.22 Stage 2: the raw file at the acquisition tag and the coded tables at the scored commit. Coverage Paper B: nothing (a re-ask is its own collection). Sentiment and Ranking: the S0 answers, stored. The extra arms' answers: the first wave of a possible next panel.

---

## §7 Limitations

1. Same model IDs do not prove the same models (undated IDs `gpt-6-astra`, `gemini-4-carbon`); MC_Served sees only served IDs.
2. Google's slot changed from Argon to Carbon. The t₄ → t₆ tests treat the slot as the unit and label it "model changed (Google slot)", so a change in Google's slot between t₄ and t₆ mixes drift with a model change; the sensitivity without the slot and Carbon's continuity with Argon are descriptive.
3. GPT-6 Astra is no longer on OpenAI's models page; it may be retired before or during t₆ (replacement rule, §4.3).
4. Three runs per wave; the drift test's smallest p is 0.001.
5. S1 answers depend on the web on the day.
6. t₆'s window (Fri Feb 12 to Sun Feb 14, 2027) ends on Valentine's Day; seasonal change in what the web says about skincare, cosmetics and spirits can enter S1, and t₆ cannot separate season from drift.
7. One market and language (US English).
8. The extra arms have one wave only; their cost is a proxy (GPT-6.2 Astra) or rests on t₅ r0's basis (Claude Opus 5.5).
9. Carbon's cost rests on a ratio measured on search-off calls in study v0.49's check (thinking tokens recorded, 591 to 1,665 a call); t₆ makes no Carbon search-on call, and the cost estimate rests on t₄'s usage until the t₅ re-estimate **[T5-PENDING]**.
10. Google's search-on answers are not collected at t₆, so the S1 tests, v1.22's Grounding leg and v1.34's comparators at t₆ run on two models (Fable and GPT-6 Astra) where t₄ and t₅ had three.
11. t₁–t₃ were asked of a different panel; comparisons with them are descriptive.

---

## §8 Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study re-asks questions against brand registries fixed in earlier phases (v0.19–v0.23); it performs no new brand selection, and each registry carries its source-phase conflict-of-interest handling forward unchanged (source records: v0.22 Declarations and v0.22 DEVIATIONS Entry 0, Part B; v0.19 pre-registration §2.3 and Declaration of interest, and the v0.19 paper's §5 and DEVIATIONS Entry 1 (panel composition); v0.45 §8; v0.46 Declarations and DEVIATIONS Entry 0, as locked; wording as in v0.64 §9, tag `v0.64-prereg-r3`). In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands: Harman International (audio systems), Samsung SDI (battery cells) and Samsung Display (infotainment), characterized in the source phase as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B). Two supply ties of the same kind found since, with Tesla (Samsung Electronics semiconductor contract, 2025) and Hyundai (Samsung SDI battery supply agreement, 2023), are likewise non-competitive, with no brand-level overlap, and impose no restriction on registry composition (v0.46 DEVIATIONS Entry 0). In the audiophile-headphones registry, AKG was substituted with Denon before the v0.19 pre-registration lock because AKG's parent, Harman International, is a Samsung subsidiary. Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. Samsung's affiliate Cheil Worldwide, or its Iris agency, has done agency work for five registry brands used here (Chevrolet, BMW, Bentley, Jack Daniel's, Eucerin; v0.62 DEVIATIONS Entry 0, Part F); these are agency relationships with no ownership tie. Acquisition, coding and scoring are fully automated against the locked registries, and this pre-registration is locked and deposited before any study call. Samsung Electronics had no role in the design, conduct, analysis or reporting of this work.

**Financial interests.** Apart from the employment declared above, at the lock the author holds no shares, paid position or patent in any entity whose interests the results could affect; he plans to form a company, Third System, that would offer paid brand diagnostics based on the AIAS measure from 2027, and if it is formed before this study's paper, the paper will declare it. (Wording of v0.64 §9; the pre-registrant confirms it at the lock.)

**Model developers compared.** Samsung Electronics has commercial relationships with, or has been reported in talks with, the developers of the panel's models: Google (Gemini in Galaxy devices; Google, February 25, 2026, https://blog.google/products-and-platforms/platforms/android/samsung-unpacked-2026/), OpenAI (a letter of intent of October 1, 2025 that names Samsung Electronics as a strategic memory partner; Samsung Newsroom, https://news.samsung.com/global/samsung-and-openai-announce-strategic-partnership-to-accelerate-advancements-in-global-ai-infrastructure) and Anthropic (reported foundry talks, July 2026; SamMobile, July 4, 2026, citing The Information, https://www.sammobile.com/2026/07/04/samsung-talks-make-2nm-ai-chips-anthropic-meta/). The author has no role in any of these relationships. The change of Google's slot from Argon to Carbon alters none of them.
**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects.

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.

---

## §9 Lock procedure and change log

- **r0** (2026-11-30, commit `de5be87` on branch `t6-prereg-draft`): first draft, before t₅'s collection; unsent, unlocked, undeposited.
- **r1** (2026-11-30, commit `58163339`): r0 after a self-review against t₅'s lock; `CHANGES_r0_r1.md`.
- **r2** (2026-12-12, commit `d4aca911`, branch `t6-prep-r2`): Gemini 4 Carbon in Google's slot, block 4x after block 7, Carbon cost re-estimate, dependents table, budget options, r1's open decisions carried; `CHANGES_r1_r2.md`.
- **r3** (2026-12-12, this text, branch `t6-prep-r2`): the six decisions approved on 2026-12-12 ("Ok", 1:59 pm US Central) and study v1.34's requests. Changes, listed in `CHANGES_r2_r3.md`: Google's search-on calls dropped (R2-D; §4.2, §4.5); the provider-slot reading in place of rule 3's literal reading (§2.1–§2.6, D12); Grounding leg carried from v1.22 (§2.7, D16); Carbon called synchronously (§4.4); v0.64 §9's financial-interests sentence and the source records' wording added (§8); the lock-day Carbon search-on check not needed (§4.5); v1.34's requests (§1.2, D17). No hypothesis threshold or seed changed.

**Text changed to follow the code:**

- §1.2 items 2 and 4: the record fields are those of t₅'s record builder (unchanged), and the scorer reports `MC_Gap.S1_median_call_time_utc` (code added for v1.34's request).
- §2.8: `MC_Complete_t6_panel` expects 786 calls, `MC_Available.v1_34_tag_on_origin` and the served-ID rule are what `score_v0_47.py` computes.
- §2.9 item 4 and the slot descriptives are what the scorer computes (continuity in `extra_arms`, sensitivity without the slot in `slot_reading`).
- §2.7: the scorer stores the carried Grounding verdict with its SHA-256 and ignores a Grounding component score.

**Code changed to follow the text:**

- `_fork_v0_47.py` (and the generated `acquire_v0_47.py`): Google's slot is not asked in S1 (`NO_S1`), so the matrix is 966 calls; the availability guard refuses without study v1.34's tag recorded on origin (`v1_34_prereg`); the dry run reads the r3 estimate.
- `score_v0_47.py`: `slot_view` reads Carbon's records as Google's slot; verdicts that include the slot carry "model changed (Google slot)"; the r2 reduced-panel logic and the slot-panel unit-table columns are removed; `grounding_carried`; `MC_Gap.S1_median_call_time_utc`; `MC_Complete_t6_panel` expects 786; `--v122-grounding`; status line r3.
- Tests: 59 tests (acquire 32, scorer 27), including the Carbon slot view, the labels, the carried Grounding verdict, the v1.34 tag guard and the 966-call matrix.
- From r2 and unchanged: block identity by panel tag (`BLOCK_KEYS`).

**Conflicts between text and code on a rule:** none stopped the work. Two points are open for t₆'s independent review (§11 items 7 and 10).

- **Before sending (r4):** fill every §9.1 item from t₅'s locked outputs; re-estimate §4.5 from t₅'s usage; write DEVIATIONS Entry 0 and the Carbon and slot-reading entries (D12), LOCK_STEPS and the lock manifest; re-read every vendor page of §4.3 and §4.5; settle §11 items 7 to 11.
- **Lock:** the programme rule for new collections: 24 hours after the filled text reaches the pre-registrant unless he holds; tag, push, OSF deposit, anchor, verify; then the availability record and collection. Between sending and lock, clarifications that change no hypothesis, threshold, test, seed, panel, probe or decision rule are logged; any other change restarts the 24 hours.

### §9.1 Declared t₅ placeholders [T5-PENDING]

t₅ is now collected and scored (tags in the header); the values below are not yet read into this text.

| Item | Filled from | Used in |
|---|---|---|
| t₅ raw file SHA-256 and line count | `osf/v45/data/t5_raw.jsonl` at tag `v0.45-acquisition-locked` | §2.1, §4.5 re-estimate, MC_Served |
| t₅ coded tables (with Claude Sonnet 5.5 v0.23 codes) and their SHA-256 | v0.45's coding commit | §2.1, §5.3 G4 |
| t₅ scored values: π̂, φ, `H_Stab_Presence` ρ and p, common panel | v0.45's scored output (`score_v0_45.py`, run once) at tag `v0.45-scored` | §2.6, G4 |
| t₅ manipulation checks (MC_Complete, MC_Served, MC_Budget, models dropped) | v0.45's scored output and budget state | §2.1 common panel, §2.8 |
| t₅ recorded usage and spend per model × block | t₅ raw file, usage fields only (as t₅ r1 read t₄'s) | §4.5 re-estimate |
| t₅ S-Q outputs | v0.45 DEVIATIONS Entry 2 outputs | §5.1 |
| t₅ collection dates (first and last call) | t₅ raw file | MC_Gap, §4.6 |

---

## §10 Files

`osf/t6_draft/prereg/`: `PRE_REGISTRATION_t6_r0.md`, `PRE_REGISTRATION_t6_r1.md`, `PRE_REGISTRATION_t6_r2.md`, `PRE_REGISTRATION_t6_r3.md` (this file), `CHANGES_r0_r1.md`, `CHANGES_r1_r2.md`, `CHANGES_r2_r3.md`, `vendor_pages_t6_r2.txt`, `cost_estimate_t6_draft.json` and `.txt` (r1), `cost_estimate_t6_r2.json` and `.txt`, `cost_estimate_t6_r3.json` and `.txt`, `dry_run_t6_r2.txt`, `dry_run_t6_r3.txt`.
`osf/t6_draft/scripts/`: `_fork_v0_47.py`, `acquire_v0_47.py` and `budget_v0_47.py` (generated), `score_v0_47.py`, `cost_t6_draft.py`, `cost_t6_r2.py`, `tests/` (with `run_all_v0_47.py`). They import `osf/v45/scripts/` and `osf/v42/scripts/` unchanged; a test checks that neither directory differs from its locked state.
Not yet written (§9): DEVIATIONS, LOCK_STEPS, lock manifest.

---

## §11 Decisions and open items

**Decided on 2026-12-12 (the pre-registrant, "Ok" at 1:59 pm US Central, on r2's six recommendations); applied in r3.**

1. **Budget: R2-D.** Google's search-on calls are dropped, Google's search-off calls stay. Central $77.25, high $160.73 (§4.5). No study reads a Google search-on answer from t₆.
2. **Rule 3: the provider-slot reading.** Google's slot is compared across waves (Argon at t₄ and t₅, Carbon at t₆) and labelled "model changed (Google slot)", the rule of study v1.34's D3. The literal reading (Consistency UNDETERMINED) is not used (§2.1–§2.6, D12).
3. **Grounding leg: carried.** t₆ carries v1.22 Stage 2's `HB45_t4t6` verdict and computes none, as at t₅ (§2.7, D16).
4. **Carbon's call mode: synchronous**, as in earlier waves, no Batch (§4.4).
5. **Declarations.** v0.64 §9's financial-interests sentence is added, with the source records' wording (§8). The pre-registrant confirms the sentence at the lock.
6. **Lock-day paid Carbon search-on check.** Not needed: with decision 1 there is no Carbon search-on call (§4.5). It returns as a lock-day item that needs the pre-registrant's go only if Google's search-on calls are restored.

**Open items for t₆'s own independent review and for the pre-registrant.**

7. **v1.22's panel at t₆ is two models.** With no Google search-on answers, v1.22's `HB45_t4t6` and `HB45_t5t6` read S1 answers of Anthropic and OpenAI only, while t₄ and t₅ had three models. The carried Grounding verdict is v1.22's, on v1.22's own panel rule; whether a two-model G*_t6 against a three-model G*_t4 is a fair comparison is for the review. Default: no change in t₆.
8. **Arm A `H_A7`.** Its condition "t₆ uses t₄'s panel" is met by slot and labelled "model changed" under the provider-slot reading; whether that satisfies Arm A's text is Arm A's to say. Arm A is locked. Default: record it, change nothing.
9. **Study v1.22's rule MQ4** (unresolved Google domains) is keyed to `gemini-4-argon` in locked code and does not apply to Carbon's search-off answers. Default: record it.
10. **Study v1.34.** (a) v1.34's D4 makes t₆'s availability record carry v1.34's tag on origin and the acquisition script refuses without it (§1.2 item 6); if v1.34 is not locked by 2027-02-11, t₆'s collection waits for the pre-registrant's decision to drop the gate. (b) v1.34's P6-arm precondition (t₆'s running total after block 7 at most $40 on the Anthropic and OpenAI lines) reads as unreachable at about $64 central for those two lines, and its §3.1 and §3.3 differ on whether Google's S1 answers are analysed; both are for v1.34's owner. (c) v1.34's B2 asked whether Google's search-on answers enter its comparators; at t₆ they do not exist, so its S1 comparators are two-model at t₆.
11. **Carried unchanged from r1:** extra-arm scope (S0 category questions × 3, no judge calls; alternative: GPT-6.2 Astra also on the brand questions, r1's estimate $79.66 / $163.88 at Argon's rates, not re-estimated); version number v0.47 (seeds 470041–470047 stay if it changes); window Fri 2027-02-12 00:00 US Central, at most 72 hours, hard end Sun 2027-02-14 23:59:59 US Central; MC_Gap ranges 75–110 days from t₄ and 55–90 days from t₅; S-Q sensitivity on t₆ (yes); thresholds as t₅ (Presence 0.70 / 0.50; Consistency 0.50 / 0.30, n ≥ 40; components 0.50 / 0.30, n ≥ 30, and the same bars for `H_Series_Presence`).

Resolved earlier: block order (4x after block 7, v1.34's D6) and Gemini 4 Carbon's availability (generally available on the Gemini API; r1's restricted reading held for Google Cloud only).

---

## §12 Deviations from t₅'s lock (v0.45 r1, tag `v0.45-prereg-r1`), each with its reason

| # | t₅ (locked) | t₆ (this draft) | Reason |
|---|---|---|---|
| D1 | Hypotheses on t₄ → t₅ (`H_Stab_*`, seeds 450041–450046) | The same tests on t₄ → t₆ (`H_Stab3m_*`, seeds 470041–470046) plus `H_Series_Presence` (seed 470047) | the three-month question and the series; thresholds unchanged |
| D2 | Panel N3 only; rule 6: a newer flagship "is not added" | N3 plus GPT-6.2 Astra and Claude Opus 5.5 (S0 category questions) | the t₆ panel rule; v0.42 §6 allows an extra arm if the wave fits its $100 budget; extra arms never enter a stability test |
| D3 | 876 calls, blocks 1–7 | 966 calls: 786 N3 (Google's slot asked in S0 only) + 180 in block 4x | D2, D15 |
| D4 | At the high estimate only the projection pause applies (after block 5) | Block 4x runs last; at the central estimate no pause falls before block 4x ends ($77.25 in all); at the high estimate the projection pauses after block 5 and $80 and $100 are reached inside block 6 | Carbon's cost and the dropped Google search-on calls (§4.5), block order (§4.2); r1 had the $80 pause inside block 5 |
| D5 | J1 parity run before collection; judge reserve covers parity and coding | No parity run (J1 passed, Entry 1); same judge at three waves; reserve unchanged at $2.50 | Claude Sonnet 5.5 is active until at least 2027-09-28 |
| D6 | t₄ dependency: window moves if t₄ is late | Window anchored to t₄; t₅ absence would make the t₅ tests UNDETERMINED | t₆ is the +3-month wave of v0.42 §6 |
| D7 | MC_Gap 14–35 days | 75–110 days (t₄), 55–90 days (t₅) | wave spacing |
| D8 | Price table: three panel models and two judges | adds GPT-6.2 Astra ($8 / $40) and Gemini 4 Carbon ($4 / $20) | D2, D12 |
| D9 | Cost from t₄'s usage at t₅ prices | the same method at t₆ prices; Carbon by the v0.49 r4 ratios; GPT-6.2 Astra by proxy; re-estimate from t₅'s usage before sending | t₅ data not yet read into the estimate |
| D10 | S-Q a deviation entry (Entry 2) after the lock | S-Q declared in the pre-registration | carried from t₅ |
| D11 | G1–G3 | adds G4 (t₅ parity) | three waves |
| D12 | Google's slot: Gemini 4 Argon. Rule 3: the replacement enters no t₄ → t₆ test | Gemini 4 Carbon in the slot, by v0.45 §4.3 rule 2; the slot is the unit of the t₄ → t₆ tests and labelled "model changed (Google slot)" (departs from rule 3, as study v1.34's D3); Consistency measurable; a sensitivity without the slot is descriptive | Argon deprecated, routed to Carbon from 2026-12-15 (§4.3); pre-registrant's decision of 2026-12-12 |
| D13 | Block 4x does not exist; blocks identified by (phase, condition, run) | Block 4x after block 7; blocks identified with a panel tag | study v1.34's request (D6 of that study); the identity fix (§9) |
| D14 | `MC_Complete` on the full N3 panel | adds `MC_Complete_t6_panel` (786 calls, flag only) and a served-ID rule | D12, D15 |
| D15 | Google's slot asked in S0 and S1 (292 calls) | Google's slot asked in S0 only (202 calls); S1 tests on Fable and GPT-6 Astra, label "reduced panel" | budget decision R2-D (2026-12-12) |
| D16 | Grounding leg: v0.45 §2.6, carried when v1.22's retest exists | the same rule; t₆ computes none and carries v1.22 Stage 2's `HB45_t4t6` | one test, one owner (2026-12-12) |
| D17 | Availability record: models only | adds `v1_34_prereg` (tag on origin); the acquisition script refuses without it | study v1.34's decision D4 |

Unchanged: probes (byte-identical), registries, conditions, decoding, call modes of N3 (Carbon synchronous), call policy, retry, guard rules ($80, $100, projection after block 5), coder pin, scorer functions, drop rule, verdict labels and thresholds.
