
# AIAS™ Presence Measurement Protocol: Pre-Registration of the t₆ wave (provisional number v0.47), revision r2, DRAFT for the coordinator

**Study:** The t₆ wave. The t₄ wave on the newest models (v0.42), repeated three months later on the same probes, the same design and the same scorer as t₄ and t₅ (v0.45): stability of the parts of AIAS over three months (t₄ → t₆), over the whole newest-models series (t₄, t₅, t₆), and, as descriptives, against the legacy waves t₁–t₃. Google's slot in the series panel changes at t₆: Gemini 4 Argon is deprecated and its requests route to Gemini 4 Carbon from 2026-12-15 (§4.3). Two extra arms sit beside the series panel: OpenAI's newest flagship and the current arm's Anthropic model.
**Design:** t₅'s locked design (pre-registration v0.45 r1, tag `v0.45-prereg-r1`) repeated: the 142 probes of the five-substrate omnibus (112 brand units), in a probe file byte-identical to t₄'s and t₅'s; the series panel N3 (Claude Fable 5.2 `claude-fable-5-2`, GPT-6 Astra `gpt-6-astra`, and in Google's slot Gemini 4 Carbon `gemini-4-carbon`) asked 3 × (90 + 112 + 90) = 876 calls in t₅'s block order. Added, collected last (block 4x, after block 7): GPT-6.2 Astra (`gpt-6.2-astra`) and Claude Opus 5.5 (`claude-opus-5-5`) on the 30 category questions without search, three runs each (180 calls). Total 1,056 calls.
**Budget:** at most US$100 of paid model calls, hard cap, re-sends and the judge included; $80 pause as in t₅. Estimate (r2; `osf/t6_draft/scripts/cost_t6_r2.py`): **$82.49 central and $169.43 high** with the $2.50 judge reserve, both above the $80 pause and the high figure above the cap. §4.5 lays out the options and a default. r1's $77.62 / $161.45 priced Google's slot at Argon's rates.
**Programme position:** third wave on the newest-models panel (t₄ = v0.42, Nov 11, 2026; t₅ = v0.45, from Dec 3, 2026; t₆ = this study, from Feb 12, 2027). It is (i) the data of the three-month stability paper; (ii) the last wave of the t₄–t₆ series that v0.42 §6 declares; (iii) a stored corpus for the studies that read t₆ (§1.1).
**Protocol version:** as v0.42 and v0.45: recall Presence (π̂), recognition and Consistency (φ, Methodology v1.8) computed by v0.42's own functions, imported unchanged through `osf/v45/scripts/score_v0_45.py`.
**Lock target (provisional):** tag `v0.47-prereg-r1` on branch `v0.47`, pushed to `origin`, with an OSF deposit at `ec6wh` → `v47/` before any t₆ call. The number is provisional and takes the next free number when scaffolded. Seeds (§2.1) stay fixed if the number changes.
**Pre-registrant:** Pablo Ulpiano González Castro
**Status:** r2 draft for the coordinator, written on 2026-12-12 by the AIAS runner (lane W52) on branch `t6-prep-r2`. It carries the decisions of 2026-12-12 (Gemini 4 Carbon in Google's slot; block 4x last, requested by study v1.34; cost re-estimate with Carbon; the list of dependents) and the open decisions of r1. Nothing is locked, tagged, deposited or published; no model was called and no paid request was made. t₅ is now collected and scored (tags in "Depends on"); the §9.1 placeholders for t₅'s values are still unfilled and wait for the filled revision that locks. Text and scripts were reconciled in r2 (§9, "Text changed to follow the code", "Code changed to follow the text"). Under the programme rule for new collections, the filled text that reaches the pre-registrant locks 24 hours later unless he holds.
**Collection window:** first call not before Fri 2027-02-12 06:00 UTC (00:00 US Central); every call within 72 hours of the first; no new request after Sun 2027-02-14 23:59:59 US Central (2027-02-15 05:59:59 UTC).
**Depends on:** t₄ (v0.42) locked, collected, coded and scored (tags `v0.42-prereg-r1`, `v0.42-acquisition-locked`, `v0.42-scoring-locked`); t₅ (v0.45) locked (tag `v0.45-prereg-r1`, 2026-11-12), J1 passed (DEVIATIONS Entry 1: Claude Sonnet 5.5, 216 of 216), collected and scored (tags `v0.45-acquisition-locked`, `v0.45-scored`, `v0.45-scoring-locked`).

---

## §1 Context

v0.42 §6 declares the series: "t₅ (target 2026-12-03) and t₆ (target 2027-02-12) re-ask the same probes to the same three model IDs with the same design (§4.2), conditions, runs, call modes, call policy and budget guard, each under its own pre-registration and its own $100 budget". It adds: "A newer flagship released before t₅ or t₆ is added as an extra arm only if the wave still fits its $100 budget, and is never substituted. If a model is retired or changed, the series continues on the remaining models and says so." This document is t₆'s pre-registration.

Four facts shape r2 (§4.3):

1. Google released Gemini 4 Argon on October 13, 2026 and announced its deprecation on December 1, 2026: from December 15, 2026 requests to `gemini-4-argon` route to `gemini-4-carbon` at Carbon's rates. Gemini 4 Carbon has been generally available on the Gemini API since November 10, 2026. Google's slot in t₆ is therefore Gemini 4 Carbon, under v0.45 §4.3 rule 2. This corrects r1, which read Carbon as restricted from a Google Cloud page and excluded it.
2. Under v0.45 §4.3 rule 3 the replacement enters no t₄ → t₆ test. The common panel of the t₄ → t₆ tests is Claude Fable 5.2 plus GPT-6 Astra (§2.1), and `H_Stab3m_Consistency` is UNDETERMINED by its own rule (§2.3).
3. OpenAI's models page lists GPT-6.2 Astra first under "Flagship models" and no longer lists GPT-6 Astra; the GPT-6 Astra page, price and API ID remain (read 2026-11-30; re-read at the lock).
4. The v0.23 recognition judge for t₄ and t₅ is Claude Sonnet 5.5 (J1 PASS, v0.45 DEVIATIONS Entry 1), retirement not sooner than 2027-09-28, so t₆ keeps it with no new parity run.

### §1.1 Dependents: what each study that reads t₆ needs from it

Each locked dependent binds t₆'s design; r2 designs around the table, and no locked study is changed. Blocks are numbered as in §4.2.

| Dependent | State | Reads from t₆ | Blocks | Providers | What it means for t₆'s design |
|---|---|---|---|---|---|
| Study v1.34 (Grounding redesign), branch `grounding-redesign-prereg`, r2 tip 96c8d040 | not locked | S1 Phase B answers with provider, model, sources, citations, call time and served ID; coded tables and the brand table of blocks 1–4 for its P and C* comparators | 5–7 (answers); 1–4 (tables) | Anthropic and OpenAI answers analysed. It analyses none of Google's grounded answers (its reading of the Gemini API Additional Terms, v1.34 §3.3). Google's search-off answers (block 1–4, Carbon) enter its P and C* comparators | Keep the S1 blocks and their fields (provider, model, sources, citations, call time, served ID). Block 4x not read. v1.34 asked for 4x after block 7 (its decision D6); done in r2 |
| Study v1.22 Stage 2 (locked, tag `v1.22-prereg-r1`, `d62c711b`), legs `HB45_t5t6` (seed 122451), `HB45_t4t6` (122452), D45 | locked | t₆ raw file at `v0.47-acquisition-locked`; coded tables and brand table at t₆'s scored commit; S1 Phase B `sources` | 5–7 (S1 answers); 1–4 (tables) | Panel taken from the answered S1 records: Anthropic, OpenAI and Google, with Google labelled "model changed" at t₆. With fewer than two models having S1 answers, the leg is NOT MEASURED; it refuses to run unless t₆'s tags are on `origin` and v1.22 Stage 1 exists | Google's S1 answers are preferred and not essential: two models still measure, on a reduced panel. Extra arms are S0 only and never enter. Locked code names `gemini-4-argon` (`A.GEM4`), so its rule MQ4 (unresolved Google domains) does not apply to Carbon; it cannot be changed and is listed for Pablo (§11 item 10) |
| t₆'s own component legs (§2.7) | this study | Grounding leg (seed 470046, t₄ → t₆) needs a locked G*_t6 from v1.22 Stage 2; Coverage and Sentiment NOT MEASURED; Ranking stored (S0) | 5–7; 1–3 | as v1.22 | **Overlap, flagged and not resolved:** v1.22's `HB45_t4t6` and t₆'s Grounding leg are the same test (t₄ → t₆, G*, seed 470046 versus 122452). "One test, one owner" is stated for the Grounding leg at t₅ (v0.45 §2.6: "if Grounding Paper B pre-registers the same retest before t₅'s answers exist, its verdict is carried instead"). Precedent says carry v1.22's verdict. r2 text and scripts do not apply the carry (§11 item 2) |
| Study v0.49 (locked r1, tag `v0.49-prereg-r1`, `40628432`; r4 draft) | locked | only t₆'s completion record; its own window Feb 15 to Mar 5, 2027 | none | Gemini 4 Carbon itself | No design need; t₆'s window ends Feb 15, 05:59:59 UTC, before v0.49's |
| Arm A (locked, tag `arm-a-prereg-r1`) | locked | `H_A7` (t₄ → t₆ ΔP, 18 cars, SECONDARY) requires "t₆ uses t₄'s panel" and collection by 2027-03-31 | 1–4 | the t₄ panel | With Carbon in Google's slot the condition is not met on its plain reading: `H_A7` would be UNDETERMINED, with the t₄ → t₅ result as its exploratory fallback. Locked, so listed for Pablo (§11 item 9) |
| AIAS 5.0 (r0, tag `aias-5.0-prereg-r0`) | not locked | P and C* of t₆ by t₆'s scorer; `H_Stab3m_Presence` as issued; G*_t6 from v1.22 Stage 2; TONE not measured | 1–7 | N3 | Its r0 text says N3 includes Argon at t₆ and needs Carbon wording. C* at t₆ exists only as the labelled slot-panel columns (φ on Fable, GPT-6 Astra and Carbon), because `H_Stab3m_Consistency` is UNDETERMINED (§2.3, §2.9 item 4) |
| AIAS 4.0 (locked; DEVIATIONS Entry 2) | locked | the Grounding redesign is tested once on t₆, through v1.34 | 5–7 | as v1.34 | No design need beyond v1.34's |
| Three-month stability paper | planned | `H_Stab3m_*` | 1–7 | N3 | The paper reads the reduced-panel results (§2.1) |
| Studies v0.50 and v1.25 (locked) | locked | v0.50: a schedule row (t₆ Feb 12 to 14); v1.25: lists the #45 Stage 2 only | none | none | No interaction |
| Studies v1.12 and v1.13 Paper B | planned | no t₆ data beyond v1.22's | none | none | none |

---

## §2 Pre-registered hypotheses

### §2.1 Definitions

Everything in v0.45 §2.1 applies unchanged, with t₆ in place of t₅ where a test names the later wave: the 112 brand units; Phase A and Phase B; π̂ with the answered calls as denominator; φ by the v1.8 formula and the 2-of-3 rule; S0 and S1; ρ_pw (v0.42 clarification C25); α = 0.05 per test, no multiplicity correction; permutation p (one-sided, y shuffled within substrate, 10,000 draws); bootstrap (brands within substrate, 10,000 resamples, percentile 95% interval); verdict labels CONFIRMED, PARTIAL, FALSIFIED, UNDETERMINED. In addition:

- **Waves.** t₄ = v0.42's answers; t₅ = v0.45's answers; t₆ = this study's answers. All are coded by the same coder and judge (§5.1) and scored by the same functions.
- **Series panel and slot.** N3 at t₄ and t₅ is Claude Fable 5.2, GPT-6 Astra and Gemini 4 Argon. At t₆ Google's slot is Gemini 4 Carbon (v0.45 §4.3 rule 2), so t₆'s N3 is Fable, GPT-6 Astra and Carbon.
- **Common panel.** For a test on waves W, the N3 models retained (v0.42 §5.4 drop rule) in the condition at every wave in W, where a model that changed in the slot (v0.45 §4.3 rule 3) does not count as the same model. The common panel of every t₄ → t₆ and t₅ → t₆ test is therefore Fable and GPT-6 Astra ("reduced panel"), and every verdict computed on it carries the label "reduced panel: Google's slot changed". The extra arms (§4.3) never enter a common panel.
- **Seeds.** 470041 (`H_Stab3m_Presence`), 470043 (`H_Stab3m_Consistency`), 470044 (`H_Stab3m_Search_Presence`), 470045 (descriptives), 470046 (component legs), 470047 (`H_Series_Presence`). 470042 is not used. `H_Stab3m_Drift` uses exact enumeration.

### §2.2 PRIMARY: `H_Stab3m_Presence`: recall Presence holds over three months

**Statement.** On the same two models and the same questions, recall Presence orders brands at t₆ as it did at t₄.
**Operationalisation.** x = π̂_{b,S0} at t₄; y = π̂_{b,S0} at t₆; all 112 brands; common panel (Fable and GPT-6 Astra) in S0. The x values at t₄ are recomputed on that two-model panel; the three-model π̂ of v0.42 is not used for this test.
**Test.** ρ = ρ_pw(x, y); permutation p (seed 470041); bootstrap interval.
**Verdict rule.** CONFIRMED if ρ ≥ 0.70 and p < 0.05 · FALSIFIED if ρ < 0.50 · PARTIAL otherwise · UNDETERMINED if fewer than two N3 models are retained in S0 at both waves. The label "reduced panel: Google's slot changed" is attached to the verdict.
**Rationale.** The thresholds are v0.45's (`H_Stab_Presence`), so the three-week and three-month results are read on one scale. Two models is the least the rule allows; the reduced panel is a consequence of v0.45 §4.3 rule 3, which t₆ inherits.
**Reported alongside.** As v0.45 §2.2: per-substrate Spearman ρ; per-model ρ_pw; level shift Δ with bootstrap interval; P_S0 at both waves (v0.23 codes from Claude Sonnet 5.5 at both waves). The slot reading (§2.9 item 4) sets the three-model values beside these, with no verdict.

### §2.3 SECONDARY: `H_Stab3m_Consistency`

As v0.45 §2.3 with t₆ in place of t₅ (x = φ at t₄, y = φ at t₆; seed 470043): UNDETERMINED if n < 40 or an N3 model is dropped in S0 at either wave · CONFIRMED if ρ ≥ 0.50 and p < 0.05 · FALSIFIED if ρ < 0.30 · PARTIAL otherwise. φ needs all three models (the 2-of-3 rule); with Google's slot changed at t₆ there is no common three-model panel, so the verdict is **UNDETERMINED by its own rule**, stated here before any t₆ answer exists. The labelled slot-panel φ columns (§2.9 item 4) are descriptive. The alternative reading, which treats the slot as the test panel, is a decision for Pablo (§11 item 3); r2 text and scripts follow rule 3 as written.

### §2.4 SECONDARY: `H_Stab3m_Drift`

As v0.45 §2.4 with t₆ in place of t₅, for each model on the common panel (Fable and GPT-6 Astra): six runs (three at t₄, three at t₆), W_m, X_m, D_m, SR; exact enumeration of the 20³ = 8,000 splits; the same UNDETERMINED, CONFIRMED (p_exact ≥ 0.05 and SR ≥ 0.90) and FALSIFIED (p_exact < 0.05 and SR < 0.75) rules. Carbon's six runs are not a drift series (a different model from Argon) and appear only in §2.9 item 4.

### §2.5 SECONDARY: `H_Stab3m_Search_Presence`

As §2.2 with S1 in place of S0 (seed 470044), on the common panel. It never changes §2.2's verdict.

### §2.6 SECONDARY: `H_Series_Presence`: the three waves agree pairwise

**Statement.** On the common panel of all three waves, recall Presence orders brands alike at t₄, t₅ and t₆.
**Test.** The three pairwise ρ_pw of π̂_{b,S0} on the three-wave common panel (Fable and GPT-6 Astra): ρ₄₅, ρ₄₆, ρ₅₆, each with a permutation p. One test, one owner (as v0.45 §2.6): ρ₄₅ is carried from v0.45's `H_Stab_Presence` only when v0.45's common panel equals this one. It does not: v0.45's panel is the three N3 models, so **ρ₄₅ is recomputed here on the two-model panel with seed 470047 and labelled so**. ρ₄₆ and its p come from §2.2; ρ₅₆ is computed here (seed 470047).
**Verdict rule.** UNDETERMINED if t₅ was not collected or scored, or fewer than two N3 models are retained in S0 at all three waves · CONFIRMED if all three ρ ≥ 0.70 and all three p < 0.05 · FALSIFIED if any ρ < 0.50 · PARTIAL otherwise.
**Reported alongside.** The decay contrast ρ₄₅ − ρ₄₆ with a paired bootstrap interval (seed 470045); its value is descriptive.

### §2.7 The six parts

As v0.45 §2.6 with t₄ → t₆ in place of t₄ → t₅: Presence and Consistency from this study (Consistency UNDETERMINED, §2.3); Ranking: no confirmatory retest at t₆, the S0 category answers are stored; Grounding, Coverage and Sentiment: component legs with v0.45's rules (seed 470046) when a locked score exists at t₄ and t₆; otherwise NOT MEASURED. The Grounding leg's ownership is open (§1.1, §11 item 2). No composite.

### §2.8 Manipulation checks

As v0.45 §2.7, on t₆ (876 expected N3 calls, 292 per model; 180 extra-arm calls checked separately), with: **MC_Gap:** median S0 call time at t₆ minus that at t₄ expected between 75 and 110 days, and t₆ minus t₅ between 55 and 90 days (from t₄'s collection day, 2026-11-11, and t₅'s first window day, 2026-12-03, to 2027-02-12: 93 and 71 days); outside, flagged. **MC_Served:** served IDs compared with t₄'s and t₅'s; Google's slot must be served as the requested `gemini-4-carbon` (any served ID that differs from the requested one is flagged). **MC_Complete_t6_panel:** 876 expected N3 calls on the t₆ panel (flag only). **MC_Available:** the availability record (§4.3) marks Fable, GPT-6 Astra, Gemini 4 Carbon and both extra arms; Argon marked available does not stand in for Carbon. **MC_Judge:** Claude Sonnet 5.5 is still active on Anthropic's deprecations page on the availability date.

### §2.9 Pre-registered descriptives (no verdicts)

1. v0.45 §2.8 items 1–6, on t₄ → t₆ and t₅ → t₆, on the common panel.
2. **Extra arms.** Provider continuity: ρ_pw of GPT-6.2 Astra's π̂ at t₆ with GPT-6 Astra's at t₆ and at t₄; ρ_pw of Claude Opus 5.5's π̂ at t₆ with Claude Fable 5.2's at t₆; run-pair reliability of each arm.
3. **Legacy waves t₁–t₃.** ρ_pw of π̂ at t₆ (S0) with the legacy panel's π̂ at t₁, t₂ and t₃ (`osf/v41/v41_three_wave_table.csv`), beside v0.42's t₃ → t₄ generation contrast. Different models: descriptive only.
4. **Slot reading (Google's slot).** Gemini 4 Carbon's π̂ and run-pair reliability at t₆ and its ρ_pw with Argon's at t₄ and t₅, as provider continuity (v0.45 §4.3 rule 3); the three-model π̂ and φ at t₆ (Fable, GPT-6 Astra, Carbon) set beside t₄'s and t₅'s three-model values under the label "model changed (Google slot)"; the unit table carries the columns `pi_t6_slotpanel_S0`, `pi_t6_slotpanel_S1`, `phi_t6_slotpanel_S0` and `phi_partition_t6_slotpanel_S0`. Seed 470045. No verdict, and no number of this item enters a hypothesis.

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
| 1–3 | B (30 category questions) | S0 | 1, 2, 3 | N3 | 270 |
| 4 | A (112 brand questions) | S0 | 1 | N3 | 336 |
| 5–7 | B | S1 | 1, 2, 3 | N3 | 270 |
| 4x (4x-1 to 4x-3) | B | S0 | 1, 2, 3 | GPT-6.2 Astra, Claude Opus 5.5 | 180 |
| **Total** | | | | | **1,056** |

Blocks 1–7 are t₅'s blocks unchanged. Block 4x runs last, after block 7, as study v1.34 requested (its decision D6): the S1 runs that v1.34 and v1.22 read are complete before any extra-arm call, and a budget stop cuts the extra arms first. Blocks are identified by a panel tag as well as by phase, condition and run, because block 4x repeats the (phase, condition, run) of blocks 1–3 (§9, "Code changed to follow the text").

### §4.3 Panel, verification and the replacement rule

**Panel rule (decided for t₆).** The newest generally available flagship of each provider, plus the current arm; restricted and pre-release models out. Sources: the programme plan of Nov 9, 2026 (roadmap line: "latest-models wave t4 now (newest generally available flagship per provider + the current arm; t5 at +3 weeks, t6 at +3 months)"), stated as decided for t₆ in the coordinator's brief for r0 (2026-11-30; approved by the pre-registrant that morning). The series panel N3 is kept for every stability test (v0.42 §6: an extra arm is "never substituted"); Google's slot is filled by the vendor-named replacement (rule 2 below). The two models outside N3 are the extra arms. Before collection, a free models-list request on each programme account confirms that `gpt-6.2-astra`, `claude-opus-5-5` and `gemini-4-carbon` are served (as t₅ did on 2026-11-11 for its judge); no such request was made for r2.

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

**Availability record.** On 2027-02-11 the coordinator re-reads these pages and writes the availability record (per model: available or not, page, time read, quoted status). The acquisition script refuses unless every N3 model, with Gemini 4 Carbon in Google's slot, is marked available; an extra arm marked unavailable is dropped and logged.

**Replacement rule applied** (v0.45 §4.3):

- Rule 2. The vendor-named replacement fills the slot: Google names `gemini-4-carbon` as `gemini-4-argon`'s replacement, so Google's slot at t₆ is Gemini 4 Carbon. All t₆ calls use the requested ID `gemini-4-carbon`; none uses `gemini-4-argon`, so no t₆ call depends on the automatic routing of December 15.
- Rule 3. The replacement enters no t₄ → t₆ test and is reported as provider continuity, descriptively (§2.9 item 4). Consequence: the common panel is Fable and GPT-6 Astra; `H_Stab3m_Consistency` is UNDETERMINED; `H_Series_Presence`'s ρ₄₅ is recomputed (§2.6).
- Rule 4. Carbon's price is added to the budget table (§4.5).
- Rule 5. The replacement is recorded as an entry in the t₆ DEVIATIONS file at the lock, written from §12 D12.

GPT-6 Astra's absence from OpenAI's models page is no retirement. If OpenAI retires it before t₆, rule 2 fills OpenAI's slot with the named replacement or the newest GA flagship, which is GPT-6.2 Astra today, and block 4x's GPT-6.2 Astra arm then becomes OpenAI's N3 slot in the full design.

### §4.4 Conditions, decoding and call policy

Exactly v0.45 §4.4 (t₄'s code at `58d1891` with C26–C28). N3 call modes as at t₅: Claude Fable 5.2 through the Message Batches API, GPT-6 Astra and Gemini 4 Carbon synchronous. The extra arms use the call mode of their provider's N3 model: GPT-6.2 Astra synchronous (standard), Claude Opus 5.5 through the Message Batches API; S0 only; provider-default decoding; output cap 16,384 tokens. Carbon's thinking tokens are billed as output and recorded per call. The acquisition script is generated from `acquire_v0_45.py` at tag `v0.45-prereg-r1` by `_fork_v0_47.py`; a test checks that the generated file reproduces byte for byte. Only paths, tag, window, batch request IDs, the panel entries, the block order and the price table change.

### §4.5 Budget

**Cap.** $100 of paid model calls, including re-sends and the judge. **Pause.** $80, then `--approve-past-80`.

**Prices** (US$ per 1M tokens in / out; Google's row read 2026-12-12, the others 2026-11-30):

| Model | Standard | Batch | Search | Source |
|---|---|---|---|---|
| Claude Fable 5.2 | 8 / 40 | 4 / 20 (used) | $10 per 1,000 | https://platform.claude.com/docs/about-claude/pricing |
| Claude Opus 5.5 | 4 / 20 | 2 / 10 (used) | (S0 only) | same |
| Claude Sonnet 5.5 (judge) | 2 / 10 | 1 / 5 | n/a | same |
| GPT-6 Astra | 10 / 50 | 5 / 25 | $10 per 1,000 calls | https://developers.openai.com/api/docs/pricing |
| GPT-6.2 Astra | 8 / 40 (used) | 4 / 20 | (S0 only) | same |
| Gemini 4 Carbon | 4 / 20 (used; thinking billed as output) | 2 / 10 | $14 per 1,000 grounding queries beyond 5,000 free a month | https://aistudio.google.com/docs/pricing |

Carbon's standard rates equal Argon's (4 / 20), so the price table does not change a rate; the cost rises through the number of tokens Carbon uses (below). The budget ledger ignores the free monthly search tier and charges $0.014 a query, a ceiling.

**Estimate (r2).** `osf/t6_draft/scripts/cost_t6_r2.py` → `cost_estimate_t6_r2.json` / `.txt`. N3's Anthropic and OpenAI lines: t₄'s recorded usage re-priced on 2027-02-12 by t₅'s own `reestimate_t4_v0_45.estimate()` (it reproduces t₄'s recorded $67.4551 line by line). Google's line: t₄'s Argon usage multiplied by the Carbon-to-Argon cost ratio measured by study v0.49 r4 (central 1.827, high 1.895), applied to the token part only, with the search fee unchanged (Method B). GPT-6.2 Astra: a proxy, t₄'s GPT-6 Astra usage priced at GPT-6.2 Astra's list price. Claude Opus 5.5: the basis t₅ r0 used. The ratios were measured on search-off calls only; the search-on ratio is unmeasured until the lock-day checks (§11 item 11), so the S1 blocks use the S0 ratios.

| Block | Calls | Central / high | Cumulative central / high (with $2.50 reserve) |
|---|---|---|---|
| 1 B-S0 run 1 | 90 | 3.45 / 7.57 | 5.95 / 10.07 |
| 2 B-S0 run 2 | 90 | 3.42 / 7.57 | 9.37 / 17.64 |
| 3 B-S0 run 3 | 90 | 3.53 / 7.57 | 12.91 / 25.21 |
| 4 A-S0 run 1 | 336 | 8.51 / 10.80 | 21.42 / 36.02 |
| 5 B-S1 run 1 | 90 | 18.17 / 41.33 | 39.58 / 77.34 |
| 6 B-S1 run 2 | 90 | 18.75 / 41.32 | 58.33 / 118.66 |
| 7 B-S1 run 3 | 90 | 19.43 / 41.37 | 77.76 / 160.03 |
| 4x extra arms, B-S0 × 3 | 180 | 4.73 / 9.40 | 82.49 / 169.43 |

**Reproduction.** The script reproduces r1's $77.62 / $161.45 at Argon's rates with block 4x before block 5. Study v1.34's Carbon figure ($82.91 central, $170.15 high) is reproduced to within a cent ($82.90 / $170.16) by applying the ratio to Google's whole line, search fee included (Method A). r2 uses Method B, which leaves the search fee unscaled: $82.49 / $169.43. The order of the blocks changes no total.

**Where the pauses fall.** Central: the $80 pause falls inside block 4x (the last block), after all seven N3 blocks ($77.76); after block 5 the projection is $39.58 + 2 × $18.17 = $75.92, so the projection rule does not pause. High: after block 5 the projection is $159.99, so the projection pause stops the wave before S1 run 2 and the $80 and $100 lines are reached inside block 6. Google's line at Argon's rates is $6.39 (S0 $3.29, S1 $3.09 with $0.50 of search fees, 36 grounding queries); at Carbon's it is $11.25 central and $17.70 high. Sensitivity to the unmeasured search-on ratio (S1 token ratio at 1.0, 1.5 and 2.0 times the measured value): $82.49 / $169.43, $84.85 / $173.38 and $87.21 / $177.33.

**The estimate exceeds the pause and, at the high bound, the cap.** Central is $2.49 over the $80 pause and $17.51 under the cap. High is over the cap in every option ($69.43 over in R2-A), because the N3 blocks alone reach $160.03 at the high bound (R2-C); the high figure is an outer bound that the guard turns into a stop (§4.5 Guard). Options, central / high with the reserve (Method B, block 4x last):

| Option | What changes | Calls | Central / high | $80 pause at central |
|---|---|---|---|---|
| R2-A (default) | keep the design; pause $80, cap $100; block priority 1–7 then 4x | 1,056 | $82.49 / $169.43 | inside block 4x |
| R2-B | drop GPT-6.2 Astra's arm, keep Claude Opus 5.5's | 966 | $79.45 / $162.27 | none |
| R2-C | drop both extra arms (t₅'s design on the t₆ panel) | 876 | $77.76 / $160.03 | none |
| R2-D | drop Google's search-on calls (blocks 5–7, 90 Carbon calls); saves $5.23 central, $8.71 high | 966 | $77.25 / $160.73 | none |
| R2-E | R2-C and R2-D together | 786 | $72.53 / $151.32 | none |

R2-D is allowed only if no locked dependent needs Google's S1 calls. §1.1 shows none does: v1.34 analyses none, and v1.22 Stage 2 measures on two models. **Recommended default: R2-A.** Block 4x runs last, so the extra arms are the first calls cut if spend runs ahead; central stays $17.51 under the cap; the $80 pause is an approval step that Pablo can take at that point, with at most $4.73 of arm calls still to run. The choice is Pablo's (§11 item 1).

**Judge.** The $2.50 reserve of `budget_v0_45.py` is kept. t₆ needs 72 judge calls (the N3 v0.23 Phase A answers) and no parity run; t₅ §4.5 bounds 288 such calls on Claude Sonnet 5.5 at $0.89.

**Guard.** v0.45's `Ledger`: $80 pause, $100 hard stop, projection pause after block B-S1 run 1 (spend plus twice that block's cost above $100). In r2 the projection is read after block 5, before blocks 6 and 7, and a resumed run applies it once; with block 4x last, the extra arms are the first calls that a stop withholds (tests cover the order, the projection and the resume).

**[T5-PENDING] re-estimate.** Before sending, §4.5 is re-estimated from t₅'s recorded usage (as t₅ r1 did from t₄'s), figures only, with Carbon's search-on ratio if the lock-day check (§11 item 11) measured one.

### §4.6 Window, order and dependencies

- **Lock first**, 24 hours after the filled text reaches the pre-registrant unless he holds; before 2027-02-12.
- **Window** as in the header; enforced by the script. One paid collection at a time.
- **If t₅ is missing:** not applicable now (t₅ is collected and scored); if its record were unusable, `H_Series_Presence` and the t₅ → t₆ descriptives are UNDETERMINED and G4 is skipped; the t₄ → t₆ tests are unaffected. If t₅'s last call falls less than 55 days before the window, MC_Gap flags it.
- **Order after the lock:** (1) the free models-list check and the availability record (2027-02-11); (2) from 2027-02-12, collection under `caffeinate -w`; (3) tag `<number>-acquisition-locked`, pushed; (4) coding (§5.1); (5) scoring once. Study v1.22 Stage 2 refuses to run until the tags of (3) and the scoring tag are on `origin`.

---

## §5 Analysis plan

### §5.1 Coding

- **Mentions, URL removal, v0.19–v0.22 recognition:** v0.42's certified coder (`code_t4_v0_42.py`, blob `2d36735d512cf9e13b74010ba5a7f655fc7de0bc`), unchanged, for every wave, Carbon and both extra arms.
- **v0.23 recognition (Phase A, N3 only):** Claude Sonnet 5.5, the J1 winner of v0.45 (DEVIATIONS Entry 1: 216 of 216 binary agreements with Claude Sonnet 4.5; t₄ 72 of 72), with v0.45's request settings. The judge is the same at t₄, t₅ and t₆; no new parity run. If Claude Sonnet 5.5 is unavailable at t₆, v0.45's J1 rule is run again on its fallback before any t₆ answer is coded.
- **S-Q sensitivity:** v0.45 DEVIATIONS Entry 2's S-Q (typographic quotes normalised) is run on t₆ as on t₄ and t₅, as a sensitivity beside the primary coding.

### §5.2 Computation

By a t₆ scorer (`score_v0_47.py`, draft) that imports `score_v0_45.py` (and through it v0.42's functions) unchanged, tested on synthetic data before the lock, run once. It computes the common panel from the models whose slot did not change, labels every verdict computed on it, computes the slot reading of §2.9 item 4, and requires an availability record that names Gemini 4 Carbon. The scorer's draft status line reads "DRAFT scorer (r2); not locked".

### §5.3 Gates

G1 probe parity, G2 call parity, G3 t₄ parity (as v0.45 §5.3), and **G4 t₅ parity [T5-PENDING]:** π̂ and φ recomputed from v0.45's coded t₅ tables equal v0.45's scored values exactly.

### §5.4 Model drop rule and missing data

v0.45 §5.4 at each wave. A model that changed in the slot is outside the drop rule's common panel and is reported in the slot reading.

### §5.5 Reporting

Every test and descriptive, including failures and undetermined results.

---

## §6 What t₆ provides to other studies

Grounding Paper B and study v1.34: the S1 answers with their search records and served IDs. Study v1.22 Stage 2: the raw file at the acquisition tag and the coded tables at the scored commit. Coverage Paper B: nothing (a re-ask is its own collection). Sentiment and Ranking: the S0 answers, stored. The extra arms' answers: the first wave of a possible next panel.

---

## §7 Limitations

1. Same model IDs do not prove the same models (undated IDs `gpt-6-astra`, `gemini-4-carbon`); MC_Served sees only served IDs.
2. Google's slot changed from Argon to Carbon. The t₄ → t₆ tests run on two models; Consistency cannot be tested; Carbon's own level and Argon-to-Carbon continuity are descriptive.
3. GPT-6 Astra is no longer on OpenAI's models page; it may be retired before or during t₆ (replacement rule, §4.3).
4. Three runs per wave; the drift test's smallest p is 0.001.
5. S1 answers depend on the web on the day.
6. t₆'s window (Fri Feb 12 to Sun Feb 14, 2027) ends on Valentine's Day; seasonal change in what the web says about skincare, cosmetics and spirits can enter S1, and t₆ cannot separate season from drift.
7. One market and language (US English).
8. The extra arms have one wave only; their cost is a proxy (GPT-6.2 Astra) or rests on t₅ r0's basis (Claude Opus 5.5).
9. Carbon's cost rests on a ratio measured on search-off calls in study v0.49's check (thinking tokens recorded, 591 to 1,665 a call); the search-on cost of Carbon is unmeasured, and the cost estimate rests on t₄'s usage until the t₅ re-estimate **[T5-PENDING]**.
10. t₁–t₃ were asked of a different panel; comparisons with them are descriptive.

---

## §8 Declarations

**Conflict of interest.** As v0.45 §8 and v0.64 §9 (tag `v0.64-prereg-r3`), carried forward in their locked wording and not conformed from memory. The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. No brand selection is new in t₆; the registries are t₁–t₅'s. Items of record in those registries:

- **Automotive (v0.22).** Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands: Harman International (audio systems), Samsung SDI (battery cells) and Samsung Display (infotainment). They are characterised as non-competitive with no brand-level overlap, and no operational restriction on registry composition was imposed (v0.22 locked Declarations; v0.22 DEVIATIONS Entry 0, Part B). Samsung Electronics's semiconductor contract with Tesla (2025) and Samsung SDI's battery supply to Hyundai (2023) are recorded in v0.46 DEVIATIONS Entry 0.
- **Audiophile headphones (v0.19).** AKG was substituted with Denon before the v0.19 pre-registration lock because AKG's parent, Harman International, has been a Samsung subsidiary since 2016. Correction of November 10, 2026: Denon has been owned by Harman, a wholly owned Samsung Electronics subsidiary, since September 23, 2025 (Sound United, acquired from Masimo), so the substitution did not achieve its purpose.
- **Agency work.** Cheil Worldwide and Iris, Samsung affiliates, have worked for five registry brands (Chevrolet, BMW, Bentley, Jack Daniel's and Eucerin; v0.62 DEVIATIONS Entry 0, Part F).
- **Panel developers.** Samsung has commercial relationships with panel developers: Google (Gemini in Galaxy devices, February 25, 2026), OpenAI (letter of intent, October 1, 2025) and Anthropic (reported foundry talks, July 2026, SamMobile, July 4, 2026, citing The Information). The Google slot's change to Carbon changes no part of this relationship.

Samsung Electronics had no role in the design, conduct, analysis or reporting of this work. Sensitivity for the five agency brands is not run as a new test (§11 item 8). The sentence on financial interests that v0.64 §9 carries is not copied here; its wording is for the pre-registrant to confirm at the lock (§11 item 8).
**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects.

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.

---

## §9 Lock procedure and change log

- **r0** (2026-11-30, commit `de5be87` on branch `t6-prereg-draft`): first draft, before t₅'s collection; unsent, unlocked, undeposited.
- **r1** (2026-11-30, commit `58163339`): r0 after a self-review against t₅'s lock; `CHANGES_r0_r1.md`.
- **r2** (2026-12-12, this text, branch `t6-prep-r2`): the decisions of 2026-12-12 and the reconciliation of text and scripts. Changes, listed in `CHANGES_r1_r2.md`: Google's slot is Gemini 4 Carbon (§4.3, §2.1); the reduced panel and the UNDETERMINED Consistency verdict follow from v0.45 §4.3 rule 3 (§2.2–§2.6); block 4x after block 7 (§4.2); costs re-estimated with Carbon (§4.5); dependents table (§1.1); budget options with a default (§4.5); r1's open decisions carried with defaults (§11); deviations D4 and D12 to D14 (§12). No hypothesis threshold, seed, design cell or decision rule of r1 changed.

**Text changed to follow the code** (the code was written first and the text states what it does):

- §2.8 `MC_Complete_t6_panel` and the served-ID rule (any served ID that differs from the requested one is flagged) are what `score_v0_47.py` computes.
- §2.9 item 4 and the four unit-table columns `pi_t6_slotpanel_S0`, `pi_t6_slotpanel_S1`, `phi_t6_slotpanel_S0`, `phi_partition_t6_slotpanel_S0` are the scorer's slot reading.
- §2.6 states that ρ₄₅ is recomputed on the two-model panel, as the scorer does (seed 470047).
- §4.5 states the guard's behaviour with block 4x last (a pause at the projection cuts the extra arms and no search-on run).

**Code changed to follow the text:**

- Block order: `_fork_v0_47.py` regenerates `acquire_v0_47.py` and `budget_v0_47.py` with block 4x after block 7; the dry run prints the ten blocks in that order.
- Block identity: with block 4x after block 7, the (phase, condition, run) triple of blocks 4x-1 to 4x-3 repeats blocks 1–3's, so a resumed run could have skipped the projection rule. Blocks now carry a panel tag (`BLOCK_KEYS`, a panel-aware `blocks_started`), with three tests.
- Model IDs: `gemini-4-carbon` in Google's slot, with its price ($4 / $20) and provider, and the served ID required to equal the requested ID; Argon's price stays in the table to re-price t₄.
- Scorer constants: `T6_N3` (Fable, GPT-6 Astra, Carbon) from an explicit replacement map (an inverted map found in review was corrected), `SLOT_EXPECTED_CALLS = 292`, the slot label on every verdict, and an availability check that requires Carbon and does not accept Argon in its place.
- `cost_t6_r2.py` replaces `cost_t6_draft.py` for the r2 estimate (the draft script is unchanged and still reproduces r1).

**Conflicts between text and code on a rule:** none stopped the work. Two consequences of the text, not conflicts, are put to the pre-registrant: Consistency is UNDETERMINED by rule 3 (§11 item 3), and the Grounding leg overlaps v1.22's `HB45_t4t6` (§11 item 2). The code follows the text on both and resolves neither.

- **Before sending (r3):** fill every §9.1 item from t₅'s locked outputs; re-estimate §4.5 from t₅'s usage; write DEVIATIONS Entry 0 and the Carbon replacement entry (D12), LOCK_STEPS and the lock manifest; re-read every vendor page of §4.3 and §4.5; settle §11.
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

`osf/t6_draft/prereg/`: `PRE_REGISTRATION_t6_r0.md`, `PRE_REGISTRATION_t6_r1.md`, `PRE_REGISTRATION_t6_r2.md` (this file), `CHANGES_r0_r1.md`, `CHANGES_r1_r2.md`, `vendor_pages_t6_r2.txt`, `cost_estimate_t6_draft.json` and `.txt` (r1), `cost_estimate_t6_r2.json` and `.txt`, `dry_run_t6_r2.txt`.
`osf/t6_draft/scripts/`: `_fork_v0_47.py`, `acquire_v0_47.py` and `budget_v0_47.py` (generated), `score_v0_47.py`, `cost_t6_draft.py`, `cost_t6_r2.py`, `tests/` (with `run_all_v0_47.py`). They import `osf/v45/scripts/` and `osf/v42/scripts/` unchanged; a test checks that neither directory differs from its locked state.
Not yet written (§9): DEVIATIONS, LOCK_STEPS, lock manifest.

---

## §11 Choices for the pre-registrant (each has a default; none is decided here)

1. **Budget (§4.5).** Central $82.49 is above the $80 pause and high $169.43 is above the $100 cap. Options R2-A to R2-E with costs are in §4.5. Default: R2-A (keep the design and the pause and cap; block priority 1–7 then 4x; the extra arms go first). Alternatives: R2-B ($79.45 / $162.27, drops GPT-6.2 Astra's arm), R2-C ($77.76 / $160.03, no extra arms), R2-D ($77.25 / $160.73, no Google S1 calls), R2-E ($72.53 / $151.32).
2. **Grounding-leg ownership.** v1.22's `HB45_t4t6` and t₆'s Grounding leg are one test. Default if Pablo is silent: the v0.45 §2.6 precedent, that v1.22's verdict is carried and t₆ computes none. Not applied in this text or the scripts, which still compute the leg (seed 470046) when G*_t6 exists. Alternative: t₆ owns the leg and v1.22 carries t₆'s verdict (v1.22 is locked, so this needs a deviation entry on v1.22's side).
3. **Rule 3 as written or the slot as the test panel.** Default: as written (Consistency UNDETERMINED; Carbon in no t₄ → t₆ test; the slot reading descriptive). Alternative: read the provider slot as the test panel, labelled "model changed", as v1.22's `HB45` and v1.34's `HG3` do; this makes Consistency measurable and weakens "same models" in the stability claim. It needs a change to v0.45's rule 3 in t₆'s text and the scorer.
4. **Carbon's call mode.** Default: synchronous (as the series, the code and the estimate). Alternative: Batch for S0 calls ($2 / $10; a small saving, not estimated in r2; Google's pricing page shows no grounding row on the Batch tab, so S1 stays synchronous).
5. **Extra-arm scope** (r1 item 2). Default: S0 category questions × 3, no judge calls. Alternative: GPT-6.2 Astra on the brand questions too (r1's estimate at Argon's rates: $79.66 / $163.88 for GPT-6.2 Astra alone on blocks 1–4); not re-estimated in r2.
6. **Block order** (r1 item 3): resolved. Block 4x after block 7, requested by study v1.34 (D6).
7. **Gemini 4 Carbon** (r1 item 4): resolved. Generally available on the Gemini API and the slot's replacement; the earlier restricted reading held for Google Cloud only.
8. **Declarations.** Default: the declaration as in §8, with no new sensitivity test for the five agency brands (Chevrolet, BMW, Bentley, Jack Daniel's, Eucerin) and without the "financial interests" sentence of v0.64 §9; the pre-registrant confirms the wording at the lock.
9. **Arm A `H_A7`.** Its condition "t₆ uses t₄'s panel" is not met on its plain reading with Carbon in Google's slot; `H_A7` would be UNDETERMINED, with the t₄ → t₅ result as its exploratory fallback. Arm A is locked; default: record it, change nothing. Alternative: a deviation entry on Arm A's side saying the slot replacement satisfies the condition.
10. **Study v1.22's rule MQ4** (unresolved Google domains) is keyed to `gemini-4-argon` in locked code and does not apply to Carbon. Default: record it; the leg still runs, and MQ4's effect on G*_t6 is reported as not applied.
11. **Lock-day Carbon search-on check.** Before the lock, one free-tier or small paid check measures Carbon's search-on tokens and billed queries on a few Phase B questions, to replace the unmeasured S1 ratio (§4.5). Default: yes, small, with Pablo's go (it is a model call and a paid request, so it needs approval; none was made).
12. **Study v1.34's P6-arm precondition** (t₆'s running total after block 7 at most $40 on the Anthropic and OpenAI lines) reads as unreachable at about $64 central for those two lines. v1.34 is not locked; default: report it to v1.34's owner, no change in t₆. Two further notes for v1.34: its §3.1 and §3.3 differ on whether Google's S1 answers are analysed, and its hard-coded Argon functions see two models at t₆ (the reduced panel).
13. **Carried unchanged from r1** (items 5 to 9): version number v0.47 (seeds 470041–470047 stay if it changes); window Fri 2027-02-12 00:00 US Central, at most 72 hours, hard end Sun 2027-02-14 23:59:59 US Central; MC_Gap ranges 75–110 days from t₄ and 55–90 days from t₅; S-Q sensitivity on t₆ (yes); thresholds as t₅ (Presence 0.70 / 0.50; Consistency 0.50 / 0.30, n ≥ 40; components 0.50 / 0.30, n ≥ 30, and the same bars for `H_Series_Presence`).

---

## §12 Deviations from t₅'s lock (v0.45 r1, tag `v0.45-prereg-r1`), each with its reason

| # | t₅ (locked) | t₆ (this draft) | Reason |
|---|---|---|---|
| D1 | Hypotheses on t₄ → t₅ (`H_Stab_*`, seeds 450041–450046) | The same tests on t₄ → t₆ (`H_Stab3m_*`, seeds 470041–470046) plus `H_Series_Presence` (seed 470047) | the three-month question and the series; thresholds unchanged |
| D2 | Panel N3 only; rule 6: a newer flagship "is not added" | N3 plus GPT-6.2 Astra and Claude Opus 5.5 (S0 category questions) | the t₆ panel rule; v0.42 §6 allows an extra arm if the wave fits its $100 budget; extra arms never enter a stability test |
| D3 | 876 calls, blocks 1–7 | 1,056 calls, block 4x added | D2 |
| D4 | At the high estimate only the projection pause applies (after block 5) | Block 4x runs last, so at the central estimate the $80 pause falls inside block 4x and at the high estimate the projection pauses after block 5; $80 and $100 are reached inside block 6 | Carbon's cost (§4.5) and block order (§4.2); r1 had the $80 pause inside block 5 |
| D5 | J1 parity run before collection; judge reserve covers parity and coding | No parity run (J1 passed, Entry 1); same judge at three waves; reserve unchanged at $2.50 | Claude Sonnet 5.5 is active until at least 2027-09-28 |
| D6 | t₄ dependency: window moves if t₄ is late | Window anchored to t₄; t₅ absence would make the t₅ tests UNDETERMINED | t₆ is the +3-month wave of v0.42 §6 |
| D7 | MC_Gap 14–35 days | 75–110 days (t₄), 55–90 days (t₅) | wave spacing |
| D8 | Price table: three panel models and two judges | adds GPT-6.2 Astra ($8 / $40) and Gemini 4 Carbon ($4 / $20) | D2, D12 |
| D9 | Cost from t₄'s usage at t₅ prices | the same method at t₆ prices; Carbon by the v0.49 r4 ratios; GPT-6.2 Astra by proxy; re-estimate from t₅'s usage before sending | t₅ data not yet read into the estimate |
| D10 | S-Q a deviation entry (Entry 2) after the lock | S-Q declared in the pre-registration | carried from t₅ |
| D11 | G1–G3 | adds G4 (t₅ parity) | three waves |
| D12 | Google's slot: Gemini 4 Argon | Gemini 4 Carbon in the slot, by v0.45 §4.3 rule 2; the common panel is two models; Consistency UNDETERMINED; slot reading descriptive | Argon deprecated, routed to Carbon from 2026-12-15 (§4.3) |
| D13 | Block 4x does not exist; blocks identified by (phase, condition, run) | Block 4x after block 7; blocks identified with a panel tag | study v1.34's request (D6 of that study); the identity fix (§9) |
| D14 | `MC_Complete` on the full N3 panel | adds `MC_Complete_t6_panel` (flag only) and a served-ID rule | D12 |

Unchanged: probes (byte-identical), registries, conditions, decoding, call modes of N3, call policy, retry, guard rules ($80, $100, projection after block 5), coder pin, scorer functions, drop rule, verdict labels and thresholds.
