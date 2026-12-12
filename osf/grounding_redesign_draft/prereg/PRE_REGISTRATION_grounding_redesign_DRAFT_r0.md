# AIAS Grounding redesign (provisional number [PABLO]): one redesigned Grounding instrument, the cited own-site share G\*_cite, tested once on the t₆ wave

AIAS™ Measurement Program — Third System™. **DRAFT r0 — not locked.** Written Sat 2026-12-12 by a lane of the AIAS research runner, from the control panel's row 55 ("AIAS 4.0, option A"): Pablo's decision of **Thu 2026-12-10, 12:03 am CT**, "(a) one Grounding redesign, pre-registered and locked before t6's answers exist, tested once on t6 (PASS → AIAS 4.0; anything else closes Grounding beside Presence)". The same decision is recorded in `osf/aias_4_0/anchor/DEVIATIONS.md` Entry 2 (commit `c7322d9c`, branch `aias-4.0-gb-notes`): "Grounding gets one redesign, pre-registered and locked before the t6 wave's answers exist and tested once on t6; a PASS makes it AIAS 4.0, anything else closes Grounding. That redesign will have its own pre-registration; this one stays locked and unrun." This file is that pre-registration, in draft.

**Not locked. Not tagged. Not sent to OSF Registries or Zenodo. Not published.** No t₆ answer exists (t₆'s first call is not before Fri 2027-02-12 06:00 UTC; t₆ draft r1 header, branch `t6-prep-r2`). No model was called, nothing was spent, and no statistic of this study was computed for this draft. Every open choice that needs Pablo is marked **[PABLO]** with the recommended default; every fact that must be re-read at lock is marked **[VERIFY AT LOCK]**.

**Base.** Branch `grounding-redesign-prereg`, from `v1.22-paper` @ `976972f6` (Grounding Paper B final; it holds v1.22's locked pre-registration, scorer `osf/methodology/v1_22/scripts/score_v1_22.py`, SHA-256 `f2afe835…b31b8ee` as read at that commit, and Stage 1 outputs). Worktree `~/aias/_worktrees/grounding-redesign-prereg`.

---

## For Pablo: what this is, in plain words

Grounding's score G\* is the share of a brand's search-on AI answers whose **retrieved** sources include the brand's own website (v1.13). It passed every gate condition except one: its link with search-on Presence sat just above the 0.30 bar twice (0.307 at t₄, 0.322 at t₅). Under the locked rule that is MARGINAL, and the AIAS 4.0 calibration was recorded as not run.

The one redesign proposed here changes **one thing**: which sources count. Instead of every page the search tool brought back, G\*_cite counts only the pages the answer **cites** to the reader. Everything else (the answers, the own-domain lists, the floor, the statistics and the bands) stays as v1.13 locked it. The cited set was already defined, coded and run as v1.13's pre-registered sensitivity S2, so the redesign adds no new free setting.

It is tested once, on t₆'s fresh answers, against the same bars Paper A used: separable from Presence (both legs at or below 0.30), separable from Consistency, and stable from t₅ to t₆. A PASS makes Grounding (as G\*_cite) the part that AIAS 4.0 adds; any other result, UNDETERMINED included, closes Grounding as a separate part, with no further redesign.

**Why this choice is honest but not free of risk.** The choice was made after seeing two things, and both are declared (§1.3): on t₄ the cited set gave legs of 0.196 and 0.315 (MARGINAL, Paper A §3.7), and on t₅ it gave a CONFIRMED Presence leg and a gate that would have read PASS (Paper B §3.11, sensitivity only). So the cited set has been on both sides of the bar. t₆ is the only test that has not been seen, and the consequence clause (§6) is what keeps a choice informed by earlier data from becoming a second chance.

### Choices for Pablo (each with the recommended default)

| # | Choice | Recommended default | Why (short; §16 has more) |
|---|---|---|---|
| P1 | The one redesign | **G\*_cite: v1.13's G\* computed on the cited set (`citations`) in place of the retrieved set (`sources`)**, nothing else changed (§2) | The only change with a construct reason in the locked record (Paper A §5: the retrieved set "includes results an answer did not use"; "the cited set (S2) is what the answer attributes") that adds no new setting |
| P2 | Study number | **Next free v1.N at r1** (git, 2026-12-12: tags up to `v1.33-*` exist, none for v1.31 or v1.34; the Full study list and OSF Registries were not checked) | Programme convention (methodology numbers) |
| P3 | Reading of "closes Grounding beside Presence" | **Grounding is not a separate AIAS part; G\* and G\*_cite stay available as descriptions reported beside Presence; no further Grounding redesign, no new Grounding statistic** (wording modelled on v1.16 §8) | Mirrors Ranking's close (v1.16 §8) |
| P4 | Reliability leg | **Retest G\*_cite t₅ → t₆** (v0.45 §2.6 statistic and bands), primary; t₆ per-run reliability reported only | Per-run reliability was UNDETERMINED at both t₄ and t₅ (floors), so it cannot decide |
| P5 | Coverage separability (AIAS 3.0's released part) | **Secondary, downgrade-only, as Paper A's H4–H6** (a FALSIFIED leg turns PASS into MARGINAL) | Paper A's gate structure; Coverage is not re-asked at t₆ (t₆ draft r1 §6) |
| P6 | Contingent completion of t₆'s search-on runs 2–3 if t₆'s budget guard stops them | **Yes, under this study's own $100 cap, pause $80**, as v1.22 C5 | t₆ draft r1 §4.5: at its high estimate the projection rule pauses before search-on runs 2–3 |
| P7 | Search-on calls for t₆'s extra arms | **No** (G\*_cite on the models t₆ collects with search on) | t₆'s own high estimate ($161.45) is already above its cap |
| P8 | AIAS 4.0 calibration after a PASS | **A new AIAS 4.0 calibration pre-registration, locked before t₆'s answers exist** (the locked `aias-4-0-prereg-r1` stays unrun, per its Entry 2) | Keeps the calibration blind too |
| P9 | Lock date | **24 h after Pablo receives r1; target the week of Mon 2027-01-11; hard latest before 2027-02-12 06:00 UTC** | Leaves time for the r1 checks (§13) and the new deposit route (§14) |

---

## 0. Status, scope and lineage

| Field | Value |
|---|---|
| PHASE_ID | provisional; next free v1.N **[PABLO, P2]** |
| PHASE_TYPE | methodology study: one redesigned Grounding instrument scored once on t₆ (third newest-models wave, provisional v0.47), with t₅ (v0.45) archived as the retest's first wave; **no paid model call of its own** (P6 is the only contingent spend) |
| Branch / worktree | `grounding-redesign-prereg` from `v1.22-paper` @ `976972f6` / `~/aias/_worktrees/grounding-redesign-prereg` |
| Status | DRAFT r0 (this text). Not locked |
| Decision record | Pablo, Thu 2026-12-10, 12:03 am CT (control panel row 55; `STATUS.md`, entry "Thu 2026-12-10, 12:05 am CST": "AIAS 4.0 = option A (Grounding gets one redesign, locked before t6 and tested once on t6 …)"); AIAS 4.0 DEVIATIONS Entry 2 (`c7322d9c`) |
| In scope | One instrument (G\*_cite), its gate (HG1–HG3, HG4 secondary), its consequence clause |
| Not in scope | Structure studies (#44–#48 belong to v1.22); v1.22 Stage 2 (HB45 on G\*, separate, unchanged); t₆'s own component legs (on G\*, separate); any second candidate instrument |

**Lineage.** v1.13 (Grounding Paper A; gate MARGINAL: H1 MARGINAL, H2 CONFIRMED, H3 UNDETERMINED) → v1.22 (Paper B; tag `v1.22-prereg-r1`; Stage 1 at tag `v1.22-stage1-scored` = `c0b92d2d`; GB = MARGINAL) → AIAS 4.0 (`aias-4-0-prereg-r1`) recorded not run (Entry 2) → this redesign. The v0.43 Grounding amendment is void (`osf/v43/prereg/NOTE_v0_43_grounding_amendment_void.md`).

## 1. Why Grounding did not pass (facts from the locked records only)

### 1.1 Paper A (v1.13, t₄)

The gate rule (v1.13 pre-registration §3, "Gate rule"): PASS iff H1, H2 and H3 are all CONFIRMED; FAIL if any is FALSIFIED; UNDETERMINED if H1 or H2 is UNDETERMINED; otherwise MARGINAL. Result as quoted in v1.22's locked pre-registration ("For Pablo" and §1, reading `osf/methodology/v1_13/v1_13_verdicts.json`): H1 MARGINAL (ρ_w 0.307 with P_S1 and 0.395 with P_S0; bar ≤ 0.30 on both), H2 CONFIRMED, H3 UNDETERMINED ("0 of 3 run pairs reached 30 brands"); gate MARGINAL.

### 1.2 Paper B (v1.22, t₅)

Completion rule GB (v1.22 pre-registration §3.5): FAIL if HB1 FALSIFIED, R FAILED or HB4 FALSIFIED; PASS if HB1 CONFIRMED and R MET; UNDETERMINED if HB1 UNDETERMINED or R OPEN with HB2 and HB3 both UNDETERMINED; otherwise MARGINAL. Stage 1 (`osf/methodology/v1_22/outputs/stage1/v122_stage1.json` at `c0b92d2d`, written 2026-12-03 14:27:44 UTC; Paper B §3.6 table):

| Test | Units | Statistic | p | Verdict |
|---|---:|---|---:|---|
| HB1, P_S1 leg | 44 | ρ_w = 0.322 | 0.060 | |
| HB1, P_S0 leg | 44 | ρ_w = 0.193 | 0.262 | MARGINAL |
| HB2 (retest t₄ → t₅) | 38 | ρ_pw = 0.760 | 0.0001 (one-sided) | CONFIRMED |
| HB3 (per-run, t₅) | 1 pair at ≥ 30 | rel3 = 0.827 (not read) | | UNDETERMINED |
| HB4, C\*_S1 / C\*_S0 | 44 / 42 | 0.032 / 0.028 | 0.867 / 0.878 | CONFIRMED |
| R | | | | MET |
| **GB** | | | | **MARGINAL** |

So at t₅ the single unmet condition was **one leg**: G\*'s correlation with search-on Presence, 0.322 (it was 0.307 at t₄), while the search-off leg fell inside the bar (0.193; it was 0.395 at t₄). Paper B §4: "The t₅ interval of the search-on leg (0.026 to 0.551) spans the bar, so these data can't place the leg on either side of it." Reliability (as retest) and Consistency separability were met. The AIAS 4.0 interface check on that output read GB = MARGINAL and was REFUSED (`osf/methodology/v1_22/outputs_aias4_check.log`; AIAS 4.0 DEVIATIONS Entry 2).

### 1.3 What the record shows about the choice of redesign (seen before this draft; declared)

- **Retrieved vs cited.** Paper A §5 (Limitations): "The retrieved set includes results an answer did not use, and what it holds differs by provider, so model differences mix model and tool; the cited set (S2) is what the answer attributes." v1.13 pre-registration §2.1 defines both fields per provider (Anthropic: `citations` = URLs attached to text blocks; OpenAI: `url_citation` annotations; Google: the chunks referenced by `grounding_supports`). MQ8 at t₄ (Paper A, appendix table): answers with ≥ 1 citation, Anthropic 75 of 90 (83.3%), OpenAI 86 of 90 (95.6%), Google 16 of 90 (17.8%); cited URLs also in `sources`: 100.0%, 98.6%, 100.0%.
- **Cited set on t₄** (v1.13 S2, Paper A §3.7 table): H1 legs 0.196 (P_S1) and 0.315 (P_S0); H2 legs −0.039 and −0.075; gate MARGINAL. The search-off leg, not the search-on one, was above the bar.
- **Cited set on t₅** (v1.22 S-Cited, `v122_stage1.json` `sensitivities.S-Cited`; Paper B §3.11): HB1 CONFIRMED, HB2 CONFIRMED, HB3 UNDETERMINED, HB4 CONFIRMED, GB would read PASS. Stage 1 recorded the verdicts only; the leg values under S-Cited are not in the output file and were not computed for this draft.
- **Other sensitivities that moved the gate at t₅** (Paper B §3.11): leaving out skincare or spirits (HB1 CONFIRMED, GB PASS); leaving out cosmetics (HB1 CONFIRMED, HB2 below floor, GB UNDETERMINED); floor 10 (every gate test UNDETERMINED). At t₄: floor 3 gave FAIL (H1 legs 0.489 and 0.516), floor 10 UNDETERMINED (Paper A §3.7).
- **Exploratory cited-share definitions** (v1.18, reported in Paper A §3.8): under definition K (own share of cited domains per answer–brand pair) the pair-weighted programme share was 0.73% (90% interval 0.32 to 1.20) over 754 pairs, so a K-based score would be almost all zeros.

## 2. The redesigned instrument: G\*_cite (one primary design)

### 2.1 The one change

**Evidence field.** For every provider, the answer's **cited set** (`search.citations` in the raw record) replaces the retrieved set (`search.sources`). This is exactly v1.13's pre-registered sensitivity S2 ("S2 cited set (`search.citations`) instead of `sources`, de-duplicated by U6", v1.13 pre-registration §7), implemented in v1.13's locked scorer as `CITED_FIELD` and called by v1.22's scorer for S-Cited (`score_v1_22.py`, `build_answers(…, A.CITED_FIELD)`). Nothing else changes.

### 2.2 Definitions (v1.13 §2.4, with the cited set)

Over the category answers of b's substrate on the panel collected with search on at t₆ (all runs pooled):

| Symbol | Definition |
|---|---|
| m_b | answered search-on (S1) Phase B category answers naming b |
| c_b | of those, answers with ≥ 1 **cited** URL that resolves to a class other than `unresolved` ("cited-grounded answers naming b") |
| o_b | of those, answers whose resolved **cited** domains include a domain in D_b |
| **G\*_cite** | 100 · o_b / c_b, **rated iff c_b ≥ 6** (v1.13's floor) and b has a D_b; otherwise NOT RATED |

Imported unchanged, by hash, from v1.13's lock (`osf/methodology/v1_13/scripts/score_v1_13.py`, `source_classes_v1_13.md`, `brand_domains_v1_13.csv`, as v1.22 §2 imports them; hashes to be re-checked at r1 **[VERIFY AT LOCK]**): URL normalisation and registrable domains (U1–U6; Google redirect URLs take the domain from `title`, never by following the redirect), source classes, own-domain lists D_b, the naming rule for "answers naming b", de-duplication, ρ_w (within-category average ranks centred on the category mean, Pearson on the pooled centred ranks; categories with ≥ 5 units; n floor 30), permutation and bootstrap conventions.

### 2.3 Why this is the one design (and the alternatives not taken)

- **Construct.** Grounding asks what an answer rests on. The cited set is what the answer shows the reader as its basis; the retrieved set mixes that with results the answer did not use, and its content differs by provider's tool (§1.3). G\*_cite therefore measures a narrower, more answer-level thing than G\*, and the paper must say so: it is a new estimand, not G\* re-tested.
- **No new free setting.** Field, floor, classes, D_b, statistics and bands are all already locked in v1.13. The only decision is the field, and that field was pre-registered (as S2) before t₄'s answers existed.
- **Not taken:** (a) a Presence-residualised G\* (separable from Presence by construction, so the gate would test nothing); (b) dropping a category (the t₅ sensitivities that passed did so by leaving out skincare or spirits, a selection made after seeing them); (c) another rating floor (floor 3 FAILED at t₄; floor 10 left every gate test UNDETERMINED at t₄ and t₅); (d) v1.18's per-pair cited shares (K is almost all zeros, §1.3, which MQ5 would flag). None of these is run as a second primary.
- **Known risks, stated now.** (i) On t₄ the cited set's search-off leg was 0.315, above the bar (§1.3), so G\*_cite can fail the same gate on the other leg. (ii) Google's answers carried citations in 17.8% of t₄ category answers (MQ8), so G\*_cite rests mainly on two providers (§3.4, MQ-C). (iii) Fewer units may reach c_b ≥ 6 than reached g_b ≥ 6; how many units G\*_cite rated at t₄ and t₅ is not in the record read for this draft and is a pre-lock check (§13, L3). If t₆ rates fewer than 30, HG1 is UNDETERMINED and the consequence clause closes Grounding.

## 3. Data, sample and models

### 3.1 Data: t₆ answers only (collected after this lock)

- **Confirmatory data.** t₆'s raw record at its acquisition-locked tag and its coded tables and brand table at its scored commit, under t₆'s own pre-registration (provisional v0.47; draft r1 on branch `t6-prep-r2`, not locked). Every gate statistic uses t₆'s answers; the only other input is the archived t₅ wave as the first wave of the retest (HG3) and the released Coverage score (HG4).
- **What t₆ collects (as drafted, t₆ r1 §4.2; [VERIFY AT LOCK] against t₆'s locked text).** Window from Fri 2027-02-12 06:00 UTC, every call within 72 hours, no new request after 2027-02-15 05:59:59 UTC. Blocks 5–7: Phase B (30 category questions), search on (S1), runs 1–3, panel N3: 270 calls. The probe file is a byte copy of t₄'s and t₅'s (SHA-256 `7aa246ee…6323aa`, t₆ r1 §4.1). Search-off blocks 1–4 give P and C\* at t₆. The extra arms (block 4x) are S0 only, so they yield no G\*_cite **[PABLO, P7]**.
- **Units.** The 112 brand units of the five omnibus registries (v0.19 headphones, v0.20 skincare, v0.21 cosmetics, v0.22 automotive, v0.23 spirits), as v1.13 and v1.22. No new brand selection.
- **Comparators at t₆.** P_S0,t₆, P_S1,t₆, C\*_S0,t₆ and C\*_S1,t₆ by v1.13 §2.2's formulas on t₆'s brand table (as v1.22 §2 for t₅).
- **Retest's first wave.** G\*_cite,t₅ computed with the same imported functions from t₅'s raw record at `v0.45-acquisition-locked` and coded tables at v0.45's scored commit. Its verdict-level reading under S-Cited is already seen (§1.3); its per-unit values become part of the record at Stage 0 (§9), before t₆ exists.

### 3.2 Sample size and precision

Not chosen by this study: t₆ fixes the answers (3 runs × 30 questions × the S1 panel). Expected rated units are unknown until L3 (§13). v1.22 §8's simulation (bivariate normal, Pearson r, one leg, 8,000 draws per cell; a rank statistic on real ranks will differ) applies unchanged and is quoted, not re-run: at n = 42, P(|r| ≤ 0.30) is 0.95 / 0.83 / 0.50 / 0.23 at a true ρ of 0.00 / 0.15 / 0.30 / 0.40; for the retest at n = 42, P(r ≥ 0.50) is 0.22 / 0.52 / 0.83 / 0.98 at a true ρ of 0.4 / 0.5 / 0.6 / 0.7. HG1 needs both legs ≤ 0.30, so a G\*_cite whose true association with Presence is near 0.30 will usually not pass. The test is fair, not generous.

### 3.3 Models

**Rule (programme; t₆ r1 §4.3, "decided for t₆").** The newest generally available flagship of each provider, plus the current arm; restricted and pre-release models out. This study calls no model, so its panel is **whatever t₆ collects with search on**, under t₆'s locked panel, its availability record (2027-02-11) and its replacement rule (v0.45 §4.3, carried by t₆).

| Provider | Model and ID in t₆'s S1 panel | Source to read at lock |
|---|---|---|
| Anthropic | **[VERIFY AT LOCK]** (t₆'s locked panel; vendor models and deprecations pages) | platform.claude.com models overview and model-deprecations pages |
| OpenAI | **[VERIFY AT LOCK]** | developers.openai.com models, changelog and deprecations pages |
| Google | **[VERIFY AT LOCK]** (note: the runner's handoff of Thu 2026-12-10 lists a Gemini 4 Argon → Gemini 4 Carbon replacement under v0.45 §4.3 for v1.29 after 12/15; whether this reaches t₆ is unverified here) | ai.google.dev models, changelog, deprecations; Vertex AI model pages |

At lock, each row records the ID, the page, the time read and the quoted status, and whether a newer GA flagship exists that t₆ does not collect with search on (a limitation, never a substitution in this study). If t₆'s S1 model of a provider differs from t₅'s, every HG3 comparison involving that provider is labelled "model changed" and HG3 runs on the common panel (≥ 2 models), as v1.22 §4.

### 3.4 Exclusions (all fixed now)

- Unanswered calls; a model dropped from t₆'s S1 by t₆'s own drop rule (v0.42 §5.4: fewer than 90% of its S1 calls answered). Tests then run on the remaining models, labelled "reduced panel"; fewer than two models → every test NOT MEASURED, read as UNDETERMINED by the gate.
- **MQ-C (cited-field use, v1.13 MQ2 applied to `citations`).** Per model, the share of answered S1 category answers with ≥ 1 cited URL: below 0.25 flagged "citations rarely used"; below 0.10 the model leaves G\*_cite. v1.13 MQ4 (unresolved Google domains above 0.20 → Gemini leaves) applies to the cited set.
- Units without a D_b (the five defunct automotive brands) are never rated; units with c_b < 6 are NOT RATED.
- Cited entries without a URL are `unresolved` (v1.13 clarification (k)); unresolved entries do not count toward c_b.
- **MQ5** (v1.13 §4, imported unchanged: more than 80% of rated units at G\*_cite = 0, or v1.13 §4's within-category condition) makes HG1 and HG2 UNDETERMINED.

## 4. Hypotheses, exact tests and decision rules

α = 0.05 per test; no multiplicity correction (programme convention); every verdict is reported. Seeds: one per test, assigned at r1 and fixed at lock (none is chosen in r0). Values are compared unrounded.

### 4.1 HG1_Sep_Presence_t6 — PRIMARY (the unmet condition)

- **Statement.** On t₆'s answers, G\*_cite is separable from Presence in both conditions.
- **Statistic.** ρ_w(G\*_cite,t₆, P_S1,t₆) and ρ_w(G\*_cite,t₆, P_S0,t₆) over G\*_cite-rated units; two-sided permutation p (G\*_cite permuted within category, 10,000 draws); 90% bootstrap intervals (2,000 draws, report only). Imported: v1.13 `sep_leg` / `sep_verdict`.
- **Verdict (v1.13 §3 H1 rule, in this order).** MQ5 failed → UNDETERMINED; a leg with ≥ 30 units and |ρ_w| ≥ 0.50 → FALSIFIED; a leg below 30 units → UNDETERMINED; both |ρ_w| ≤ 0.30 → CONFIRMED; otherwise MARGINAL.
- **Prediction.** None is claimed with confidence: the cited set gave 0.196 / 0.315 at t₄ (MARGINAL) and a CONFIRMED reading at t₅ (§1.3).

### 4.2 HG2_Sep_Consistency_t6 — PRIMARY

ρ_w(G\*_cite,t₆, C\*_S1,t₆) and ρ_w(G\*_cite,t₆, C\*_S0,t₆) over units rated on both; v1.13 §3 H2 rule (identical order and bands to HG1). Prediction: CONFIRMED (G\* and Consistency were near zero at t₄ and t₅; the cited set gave −0.039 / −0.075 at t₄).

### 4.3 HG3_Retest_t5t6 — PRIMARY (reliability) **[PABLO, P4]**

- **Statistic.** ρ_pw(G\*_cite,t₅, G\*_cite,t₆) over units rated at both waves (v0.45 §2.1 / v0.42's `rho_pw` on centred within-substrate ranks); one-sided permutation p (t₆ values shuffled within substrate, 10,000 draws); bootstrap 95% interval (10,000 resamples, report only). Implemented by calling v0.45's `component_leg` from tag `v0.45-prereg-r1` (bytes checked against the tag's blob), as v1.22 §2 does for HB2, with this study's seed.
- **Verdict (v0.45 §2.6 bands, as v1.22 HB2).** UNDETERMINED if n < 30 · CONFIRMED if ρ ≥ 0.50 and p < 0.05 · FALSIFIED if ρ < 0.30 · MARGINAL otherwise.
- **Interval.** About 71 days (t₅'s first window day 2026-12-03 to 2027-02-12; t₆ r1 §2.8 MC_Gap), so HG3 measures stability over about ten weeks of model and web together, longer than HB2's three weeks.
- **Reported beside it, no verdict.** Per-run reliability of G\*_cite on t₆ (v1.13 H3 statistic, floor c_{b,r} ≥ 3) and the t₄ → t₆ retest of G\*_cite.

### 4.4 HG4_Sep_Coverage — SECONDARY (downgrade only) **[PABLO, P5]**

ρ_w(G\*_cite,t₆, Cov\*), Cov\* = the Coverage score as released in AIAS 3.0 (tag `aias-3-0-data-locked`; file and column **[VERIFY AT LOCK]**), used exactly as locked (its own units, floor and rated set); two-sided permutation. Single-estimate bands of v1.13 H4–H6: CONFIRMED |ρ_w| ≤ 0.30; FALSIFIED |ρ_w| ≥ 0.50; MARGINAL otherwise; UNDETERMINED below 30 units. Cross-time (Coverage comes from its own collection, not from t₆), labelled so. **Other components:** Ranking is reported as part of Presence (v1.16 §8), so it has no leg; Sentiment has no locked score on t₆'s answers, so its leg is INACTIVE (no verdict).

### 4.5 Quality checks (no verdict unless stated)

v1.13 §4's MQ1–MQ8 on t₆, applied to the cited set where they read a source field (MQ1 parser on every answered S1 record; MQ2 → MQ-C; MQ3 class coverage, label only; MQ4; MQ5 as in §3.4; MQ8 citations vs sources, reported). Added: **MQ-S** served model IDs at t₆ vs t₅ per provider (t₆'s MC_Served carried); **MQ-R** units rated by G\*_cite vs by G\* at t₆ (reported).

## 5. Gate (GR), evaluated top to bottom

| Gate | Rule |
|---|---|
| **FAIL** | any of HG1, HG2, HG3 is FALSIFIED |
| **UNDETERMINED** | otherwise, any of HG1, HG2, HG3 is UNDETERMINED (below a unit floor, MQ5, NOT MEASURED, or t₆ not collected) |
| **PASS** | otherwise, HG1, HG2 and HG3 all CONFIRMED **and** HG4 not FALSIFIED |
| **MARGINAL** | otherwise (including all three CONFIRMED with HG4 FALSIFIED) |

This is v1.16 §8's gate order (Paper A's legs, v1.22's retest as the reliability leg). Secondary results, descriptives, exploratory analyses and sensitivities never change GR. MQ flags are printed next to it.

## 6. Consequence clause (fixed now; Pablo's decision of Thu 2026-12-10, 12:03 am CT)

| GR | What follows |
|---|---|
| **PASS** | G\*_cite is Grounding's score and Grounding is the part AIAS 4.0 adds. The calibration runs under a new AIAS 4.0 calibration pre-registration **[PABLO, P8]** (the locked `aias-4-0-prereg-r1` stays unrun and reads only v1.22's GB, per its Entry 2). Before any calibration that combines Grounding with another part, that part's separability from the frozen G\*_cite values is computed on the same units under the single-estimate bands; a FALSIFIED result there turns the PASS into FAIL and the row below applies (as v1.16 §8). A Grounding Paper B on G\*_cite may be pre-registered later. |
| **FAIL, MARGINAL or UNDETERMINED** | Grounding is closed as a separate AIAS part: it is reported beside Presence **[PABLO, P3: reading]**, G\* and G\*_cite remain available as descriptions, and there is **no further Grounding redesign**: no new Grounding statistic, no re-run of this study with other settings, and no sensitivity, secondary result or later wave turns this verdict into a PASS. The result is published with the prominence of a pass (v1.16 §8 wording). |

UNDETERMINED is not a reprieve: a floor shortfall at t₆ closes Grounding exactly as a FAIL does.

## 7. Sensitivities (reported beside each verdict; never change one; every differing verdict is listed)

Labelled "sensitivity" wherever they appear. **S-Sources** (the retrieved set, i.e. v1.13's G\* on t₆; this shows what the redesign changed) · S-COI (without Denon and the five agency-tie brands: Chevrolet, BMW, Bentley, Jack Daniel's, Eucerin) · S-House (without Dior Beauty, Chanel Beauty, Lagavulin) · S-Floor3 and S-Floor10 · S-m (denominator m_b) · S-NoGoogle (the Google model out) · S-Uncentred · S-LOCO (each category left out) · S-Text (URLs written in the answer text added, v1.13 S9) · S-C5 (without the P6 arm, if used) · S-ModelChanged (HG3 on providers whose S1 model is unchanged from t₅, if any changed).

## 8. Scorer, tests and dry run (all written and green before the lock, before t₆)

- **Scorer** `scripts/score_grounding_redesign.py` (name provisional): imports v1.13's locked functions and files by hash (B-P0 as v1.22 §9) and v0.45's `component_leg` from `v0.45-prereg-r1`; writes `outputs/stage1/gr_verdicts.json` with every statistic, verdict, MQ flag, label, input SHA-256 and its own SHA-256. No LLM judge is used, so no JSON-extraction rule is needed.
- **Guards.** Refuses unless: this study's lock tag is on origin and its anchor names the commit; t₆'s acquisition-locked tag and scored commit exist; Stage 0's output exists with its recorded SHA-256; `outputs/stage1/` is empty. Runs once.
- **Parity gates before any t₆ statistic.** RP0: imported files hash to v1.13's lock manifest. RP1: G\*_cite recomputed on t₄ and t₅ gives the same per-unit values and the same verdicts as v1.13 S2 (t₄) and v1.22 S-Cited (t₅: HB1, HB2, HB4) **[VERIFY AT r1]** that both records carry per-unit values or that the verdicts suffice. RP2: t₆'s probe file equals t₅'s byte for byte; t₆'s S1 records parse in both fields (MQ1).
- **Unit tests.** GR table exhaustive over all verdict combinations; HG3 equals v0.45's component leg on the same inputs; G\*_cite arithmetic on fixtures (cited vs retrieved differ); MQ-C drop rule; refusal guards; consequence routing (PASS vs everything else).
- **Dry run (synthetic only, no network, no key).** Worlds with t₄'s real design: null (no association), separable-and-stable (expects PASS), Presence-tied (expects FAIL or MARGINAL), thin citations (Google below 0.10; expects reduced panel), floor shortfall (expects UNDETERMINED → closed). Pass conditions: each world returns its built verdict.

## 9. Stages, order and no peeking

| Stage | When | Computes |
|---|---|---|
| Lock | before 2027-02-12 06:00 UTC (§14) | nothing |
| **Stage 0** (once, archived data only) | after the lock, before t₆'s first call | G\*_cite,t₅ per unit (HG3's first wave), written with its SHA-256; RP0–RP1. No t₆ input exists |
| P6 arm (contingent) | inside t₆'s window, only after t₆'s own collection has stopped | collection only |
| **Stage 1** (once) | after t₆'s acquisition-locked tag and scored commit | HG1–HG4, GR, MQ, sensitivities, descriptives |

**Ex ante state.** At lock no t₆ answer exists. Everything about t₄ and t₅ in §1 has been seen, including the cited set's verdicts at both waves; only t₆ is unseen. If the lock slips past t₆'s first call, this study does not run (there is no later wave on which it could be tested once under the decision), and the consequence clause is read as UNDETERMINED **[PABLO: confirm; default as written]**.

## 10. Budget, cap and stop rules

- **Own paid model calls: none. $0.** t₆'s answers are paid under t₆'s own $100 cap (t₆ r1 §4.5: $77.62 central, $161.45 high, including a $2.50 judge reserve; at the high estimate the projection rule pauses before search-on runs 2–3).
- **P6 contingent arm [PABLO].** Only if t₆'s guard stops search-on runs 2–3: the same 90 S1 questions × the missing runs on t₆'s S1 panel (at most 180 calls), inside t₆'s window, after t₆'s collection has stopped (one paid collection at a time), with t₆'s acquisition code and call policy unchanged and its own ledger. Estimate from t₆ r1 §4.5's table: blocks 6 and 7 = $18.05 + $18.72 = **$36.77 central**, **$40.10 + $40.10 at the high estimate** (prices as t₆ r1 read them on 2026-11-30; **[VERIFY AT LOCK]**). Pause at $80, hard stop at $100, computed from actual recorded usage; worst case reserved before each request. These answers enter only this study, labelled "P6 arm" (S-C5).
- No other spend; anything else needs a dated amendment before it happens.

## 11. Relation to other studies (one test, one owner)

- **v1.22 Stage 2** (HB45_t5t6, HB45_t4t6 on G\*) and **t₆'s own Grounding component leg** (t₆ r1 §2.7, on G\*, seed 470046) test the old instrument. They run under their own records, cannot change GR, and GR cannot change them.
- **v1.22's GB stays MARGINAL**; this study does not re-read it.
- **t₆'s pre-registration** should name this study in its §6 ("What t₆ provides") once this study's number is fixed **[VERIFY AT LOCK]**; t₆'s block order (its §11 choice 3) decides whether a budget stop can cut search-on runs.

## 12. Limitations (stated now)

1. Chosen after seeing the cited set at t₄ and t₅ (§1.3); only t₆ is unseen. The one-shot consequence clause bounds the risk of serial redesign; it does not remove the selection.
2. G\*_cite is a new estimand (cited, not retrieved); a PASS says nothing about G\*.
3. Google answers carried few citations at t₄ (17.8%); G\*_cite may rest on two providers (MQ-C, S-NoGoogle).
4. HG3 spans about ten weeks and may span a model change; it measures stability of model and web together.
5. HG4 is cross-time (Coverage from its own collection).
6. Five categories, one market, one language (US English); own-domain citation depends on sites being indexed and open to crawlers.
7. t₆'s window ends on Valentine's Day (t₆ r1 §7 item 5); seasonal change in what the web says about skincare, cosmetics and spirits can enter the search-on answers.
8. No multiplicity correction.

## 13. Open items for r1 (before the lock; none computed in r0)

| # | Item | Rule |
|---|---|---|
| L1 | Pablo's answers to P1–P9 | recorded with date and words |
| L2 | Study number (P2): git tags and branches, the Full study list, OSF Registries | next free number |
| L3 | **Units G\*_cite rates at t₄ and t₅** (c_b ≥ 6), and the S-Cited leg values at t₅, from archived data with the locked functions, $0, no network; declared "seen" | if fewer than 30 at both waves, Pablo is told before the lock that UNDETERMINED (and so closure) is likely; no setting changes because of it except by Pablo's dated decision before the lock |
| L4 | Scorer, unit tests, dry run (§8) | all green |
| L5 | Models (§3.3) and prices (§10) re-read from vendor pages | quoted with page and time |
| L6 | Coverage file and column (HG4) | path and SHA-256 |
| L7 | t₆'s locked text: window, S1 blocks, panel, replacement rule, block order | conformed; any difference listed |
| L8 | COI wording conformed to the latest locked Declarations (v1.26's fuller agency and supply wording, as Paper B r1 did) | quoted from the source record |
| L9 | Independent AI check of the draft (a model of another provider than the drafter, blind to the drafter's notes; what is compared: every number and citation against its source file; disagreements resolved by the source file, no human tiebreak; $0 if run through an existing subscription, otherwise inside this study's cap) | listed in §19 |
| L10 | "Economist input" named in the runner handoff of Thu 2026-12-10 ("include the Economist input"): **not found** in r0 (searched: top-level and nested .md files in `Try system book`, the research repo's docs, methodology, kickoffs, papers, `osf/methodology`, `osf/aias_4_0`, `osf/t6_draft`, git commit messages on all branches, and the claude.ai project's knowledge base). Nothing from it is in this draft | Pablo or the coordinator names the source; r1 adds it only if it bears on the design, as a cited input |

## 14. Lock and deposit

- **Earliest:** 24 hours after Pablo receives r1 (programme rule; he may waive it). **Recommended:** the week of Mon 2027-01-11 **[PABLO, P9]**. **Latest:** tag pushed and the registration verified before **Fri 2027-02-12 06:00 UTC**; start the lock steps by Thu 2027-02-11, 6 pm CT, before t₆'s availability record that day.
- **Steps:** L1–L10 done → `prereg/LOCK_MANIFEST_*.sha256` → commit → tag `<number>-prereg-r1` → push → registration.
- **Where it is deposited (CLAUDE.md, "Deposit convention from January 2027", Pablo, Wed 2026-11-25, 7:31 pm):** from January 2027 and for t₆, each new pre-registration goes to **OSF Registries** (its own DOI and timestamp); data, code, papers, briefs and reports go to **Zenodo**, linked from the registration. The Zenodo token and test deposit were planned for December **[VERIFY AT LOCK]**. If the route is not ready by the lock, Pablo decides (not the runner) where the lock is anchored.

## 15. Deviations procedure

`anchor/DEVIATIONS.md` (Entry 0 at lock: the COI handling carried forward, §16) and, after the lock, `postlock/DEVIATIONS_continued.md`. Entries are appended, never edited, each dated (CT and UTC) and marked ex ante (before any t₆ statistic of this study) or ex post. Before the lock, a change that alters no hypothesis, statistic, band, floor, seed, exclusion or decision rule is a clarification logged in §19; any other change restarts the 24 hours. After the lock nothing in §2–§6 changes; a needed change is a dated deviation with its reason, the result is reported both ways where both can be computed, and the paper lists every deviation. A failed parity gate (RP0–RP2) stops the run; the fix is logged before re-running. A deviation can never turn a non-PASS into a PASS (§6).

## 16. Declarations

### Conflict of interest

The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study performs no new brand selection: it re-uses the 112 units of the five omnibus registries (v0.19–v0.23) used by v1.13 and v1.22 and carries forward each registry's source-phase COI handling unchanged. It fetches no web page, contacts no brand and buys nothing. The items of record are quoted from v1.22's locked pre-registration (§14, tag `v1.22-prereg-r1`), which quotes them from their source records (to be conformed at lock to the latest locked Declarations, L8):

- *v0.19 audiophile headphones* — `osf/v19/PRE_REGISTRATION_v0_19.md` §2.3: "**AKG removed from Cell A short-list; Denon substituted.** AKG is Samsung-owned since 2016. The author's COI declaration names Samsung; including AKG would invite the kind of reviewer suspicion AIAS™ 1.0 does not need to absorb. Denon carries comparable heritage stature (founded 1910; AH-D7000 → D9200 audiophile line) and removes the question. Decision rationale recorded here for audit trail." Declaration of the same file: "Note: AKG (Samsung-owned since 2016) was considered for Cell A inclusion on substantive heritage-audiophile grounds and substituted with Denon to avoid any appearance of conflict; substitution rationale recorded in §2.3 above." (Also recorded as Entry 1 of the DEVIATIONS section of the v0.19 paper, `papers/v0_19/v0_19_ssrn_paper_draft.md` §5.)
- *v0.22 automotive* — `papers/v0_22/v0_22_ssrn_paper_draft.md`, Declarations §COI: "Samsung subsidiaries hold tier-2/3 component supply relationships with several brands in the v0.22 registry: Harman International (audio systems) supplies Mercedes-Benz, BMW, and other premium automotive OEMs; Samsung SDI (battery cells) supplies BMW (i-series), Volkswagen Group brands including Bentley and Porsche (Stellantis-adjacent platforms), and others; Samsung Display (infotainment) supplies Mercedes-Benz and BMW. Tesla and Polestar also have tangential Samsung-component exposure at the parts level. These are non-competitive supply relationships; Samsung Electronics America does not produce or market passenger car brands and has no brand-level competitive overlap with any v0.22 registry entry. The COI was screened and documented in DEVIATIONS Entry 0 (Part B) of the pre-registration module; no operational restriction on registry composition was imposed."
- *Agency work* — v0.62 DEVIATIONS Entry 0, Part F (screen of all 112 units, 2026-11-11; handling decided by the pre-registrant on 2026-11-12): Cheil Worldwide, a Samsung Group company, or its Iris agency ("the Cheil-owned agency") has worked for five registry brands — Chevrolet (a Chevrolet Spark spot for GM Korea, 2017), BMW (Iris retained as consumer PR agency for BMW Group in the UK, 2018), Bentley (Iris named Experiential Agency of Record of Bentley Motors, Inc., Americas, 2021), Jack Daniel's (Iris hired as UK digital agency, 2022; since replaced) and Eucerin (Iris with Cheil agencies appointed lead search partners for Beiersdorf's skincare brands including Eucerin in LATAM, Brazil and MENAT, 2024). The same screen recorded, as disclosed but not flagged, Tesla and Hyundai (supply) and Hotel Shilla (retail).

Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. Source: HARMAN press release, Business Wire, September 23, 2025 (https://www.businesswire.com/news/home/20250923135384/en/HARMAN-Completes-Sound-United-Acquisition-to-Expand-Premium-Audio-Leadership).

Handling in this study: Denon and the five agency-tie brands stay in every analysis (no brand selection is made here); every verdict-bearing test is also reported without those six units (sensitivity S-COI), with any verdict change listed next to the verdict. Samsung Electronics had no role in the design, conduct, analysis or reporting of this work.

### Funding and ethics

Self-funded; no paid model call of its own (P6 contingent, capped at $100). No human subjects; no web fetch.

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.

## 17. Reasons for the defaults (short)

- **P1.** Of the changes that moved the gate in the record (cited set, leaving out a category, floors), only the cited set has a construct reason in the locked text and was pre-registered before any of the data; the others are post-hoc selections or already failed. Residualising on Presence would make the gate empty.
- **P3.** "Closes Grounding beside Presence" is read as Ranking's close (v1.16 §8): not a separate part, results kept as descriptions. If Pablo means something else (for example, Grounding folded into Presence's reporting), r1 rewrites §6's second row only.
- **P4.** Per-run reliability was UNDETERMINED twice because of floors, not evidence; the retest decided at t₅ (HB2 CONFIRMED). A t₅ → t₆ retest on the new instrument is the reliability test with a chance to decide.
- **P5.** Coverage is now a released part (AIAS 3.0); Paper A's structure (secondary, downgrade only) keeps the gate comparable with the other Paper A's. Making it a primary leg would add a cross-time test as a gate condition.
- **P6.** Without search-on runs 2–3, fewer units reach c_b ≥ 6 and HG3 thins; the cost falls only if t₆'s guard stops those runs.
- **P7.** Adding search-on calls for the extra arms would raise t₆'s cost beyond what its cap already struggles to hold at the high estimate.
- **P8.** A calibration locked after the gate's verdict is known would not be blind.
- **P9.** January leaves room for L3, L4 and the new deposit route, and keeps the lock away from t₆'s own lock and availability record.

## 18. What was read while drafting (ex ante record)

`Try system book/CLAUDE.md`; `Try system book/STATUS.md` (entries of Thu 2026-12-10); the claude.ai project doc `claude/aias-runner-handoff.md` (Thu 2026-12-10, ~9:20 pm); `osf/methodology/v1_22/prereg/PRE_REGISTRATION_v1_22.md` at `v1.22-prereg-r1`; `osf/methodology/v1_22/outputs/stage1/v122_stage1.json` at `v1.22-stage1-scored` (verdicts, HB1–HB4 statistics, sensitivity verdicts); `papers/v1_22/v1_22_paper_draft.md` at `v1.22-paper` (§3.6, §3.11, §4–§6, Declarations); `osf/aias_4_0/anchor/DEVIATIONS.md` Entry 2 and `osf/v43/prereg/NOTE_v0_43_grounding_amendment_void.md` (`c7322d9c`); `osf/methodology/v1_13/prereg/PRE_REGISTRATION_v1_13.md` and `papers/v1_13/v1_13_paper_draft.md` at `32b85a5` (§2.1, §2.4, §3, §4, §7; paper §3.7, §3.8, §5, MQ8 table); `osf/methodology/v1_16/prereg/PRE_REGISTRATION_v1_16.md` at `v1.16-prereg-r1` (§8); `osf/t6_draft/prereg/PRE_REGISTRATION_t6_r1.md` at `t6-prep-r2` (header, §4.1–§4.6, §6, §7, §11); `score_v1_22.py` (S-Cited path only). No t₆ data exist; no model, vendor page or API was called.

## 19. Change log

- **r0** (Sat 2026-12-12, this text): first draft by a runner lane; branch `grounding-redesign-prereg` from `v1.22-paper` @ `976972f6`. Nothing locked, tagged, deposited or published; $0; no model or API call.
