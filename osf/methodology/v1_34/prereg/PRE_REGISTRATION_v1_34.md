# AIAS Grounding redesign (study v1.34): one redesigned Grounding instrument, the cited own-site share G\*_cite, tested once on the t₆ wave

AIAS™ Measurement Program, Third System™.

**r2 DRAFT.**
Not locked.

Written as r0 on Sat 2026-12-12 (about 06:15 CT) by the AIAS runner from the pre-registrant's decision of Thu 2026-12-10, 12:03 am CT, "(a) one Grounding redesign, pre-registered and locked before t6's answers exist, tested once on t6 (PASS → AIAS 4.0; anything else closes Grounding beside Presence)". The same decision is recorded in AIAS 4.0 DEVIATIONS Entry 2 (commit `c7322d9c`, branch `aias-4.0-gb-notes`): "Grounding gets one redesign, pre-registered and locked before the t6 wave's answers exist and tested once on t6; a PASS makes it AIAS 4.0, anything else closes Grounding. That redesign will have its own pre-registration; this one stays locked and unrun." This file is that pre-registration. Revised to r1 on Sat 2026-12-12 (lane W50) by applying the independent review of r0 (lane W49: 4 blocking items, 16 to fix before the lock, 13 nits) and the pre-registrant's decisions on it of 2026-12-12, 08:03 CT (§17), and by closing, from archived data and the locked functions, the open items of r0 that need no collection (§18).

Revised to r2 on Sat 2026-12-12 (lane W51) by building the scorer, its tests, the dry run, the calibration batch and a rehearsal of Stage 0 from §9, and by reconciling §7, §9, §14 and §18 with that code (§20 lists each change). The code follows r1 in every threshold, bar, seed, count, test and decision. Amended the same day after the pre-registrant's decisions of 11:40 am CT on L11 to L13: §8 is restated from the scorer's own statistic, the code check of RP1 and RP2 on archived t₅ data runs, and §3.5 and §3.6 stand as coded (§17, §20). The calibration batch then runs at 400 worlds per cell by the decision of 12:02 pm CT, and all eight cells fall within the tolerance (§9.6).

r0 cannot lock. r2 locks only on the pre-registrant's explicit go with no open item (§14, §17), as v0.64's lock did. No clause of this text starts a lock after an interval. No t₆ answer exists (t₆'s first call is not before Fri 2027-02-12 06:00 UTC; t₆ draft r1, tag `t6-prep-r2`, commit `1fc2a4b0`). No model was called for r0 or r1, nothing was spent, and nothing was tagged, deposited or published. The archived-data computations of §1.5 and §8 cost $0 and used no network.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

**Study:** One redesigned Grounding instrument, G\*_cite, scored once on t₆. G\*_cite is v1.13's own-site share G\* computed on the sources an answer cites in place of the sources the search tool retrieved, on the Anthropic and OpenAI models' search-on answers only (§2, §3). It is tested against the bars of v1.13 (separable from Presence and from Consistency) and v1.22's retest bands (stable from t₅ to t₆), with per-run reliability and separability from Coverage as downgrade-only checks (§4).
**Design:** no collection of its own. The data are t₆'s search-on category answers (blocks 5 to 7, Anthropic and OpenAI models), t₅'s archived answers as the retest's first wave, and the released Coverage score. One contingent collection, the P6 arm (§11), completes search-on runs that t₆'s budget guard leaves unsent, on Anthropic and OpenAI models only.
**What it measures:** whether a brand's own website appears among the sources that a search-on answer cites for the brand, and whether that share carries information beyond Presence and Consistency and holds over about ten weeks.
**What it cannot measure** (§13): Google's grounded answers (excluded under the vendor's terms, §3.3), what a user sees in a chat interface, and the causes of a brand's own-site citation.
**Budget:** own paid model calls none ($0). Contingent P6 arm: at most 180 calls (two providers, 30 questions, three runs), about $34.74 central and $76.88 high for runs 2 and 3 and $51.11 central and $115.32 high for all three runs, at the prices of t₆ r1 (§11); pause at $80, hard stop at $100.
**Programme position:** the one Grounding redesign that the decision of 2026-12-10 allows, after Paper A (v1.13, MARGINAL) and Paper B (v1.22, GB MARGINAL).
**Protocol version:** v1.13's locked scorer and frozen files, v1.22's locked scorer functions, v0.45's retest statistic, all imported by hash (§2.2).
**Lock target:** git tag `v1.34-prereg-r1` on branch `grounding-redesign-prereg`, pushed to `origin`, with a registration and an anchor file (§14). Target the week of Mon 2027-01-11. The lock steps start no later than Thu 2027-02-11, 6 pm CT.
**Pre-registrant:** Pablo Ulpiano González Castro
**Version number:** v1.34, subject to the Full study list (checked 2026-12-12 in the repository and on `origin`: tags run to `v1.33-*`, none exists for v1.34, and no branch or folder `osf/methodology/v1_34` existed before this branch; drafts already hold v1.31, v1.27, v1.24 and v1.23).
**Collection window:** none of its own. t₆'s window is Fri 2027-02-12 06:00 UTC to 2027-02-15 05:59:59 UTC (t₆ r1 §4.3 and header). The P6 arm, if used, runs inside it.

---

## §0 Plain summary

Grounding's score G\* is the share of a brand's search-on AI answers whose retrieved sources include the brand's own website (v1.13). In two waves it passed every gate condition except one. Its link with search-on Presence sat just above the 0.30 bar, at 0.307 in t₄ and 0.322 in t₅. Under the locked rule that reads MARGINAL, and the AIAS 4.0 calibration was recorded as not run.

This study changes one thing, which sources count. G\*_cite counts only the pages an answer cites to the reader, where G\* counted every page the search tool brought back. It is computed on the Anthropic and OpenAI models' answers only. The Gemini API Additional Terms, section "Grounding with Google Search" (effective 2026-03-23), say that developers won't analyse Grounded Results or collect Links by automated means, so Google's grounded answers are not analysed here (§3.3).

G\*_cite is tested once, on t₆'s new answers, against the bars Paper A used. It must be separable from Presence (both legs at or below 0.30), separable from Consistency, and stable from t₅ to t₆. A PASS makes Grounding, as G\*_cite, eligible for AIAS 4.0 under that study's own calibration pre-registration. Any other result, UNDETERMINED included, closes Grounding as a separate part, with no further redesign. If t₆ is never collected, the study is NOT RUN, nothing closes, and the pre-registrant decides what follows (§6).

The choice was made after seeing data, and §1.5 declares what was seen. Computed on the two providers' answers, the cited set read MARGINAL at t₄ and CONFIRMED at t₅ on the Presence leg. So the instrument has stood on both sides of the bar. t₆ is the only wave not yet seen, and the consequence clause (§6) is what keeps a choice informed by earlier data from becoming a second chance.

---

## §1 Context and lineage

### 1.1 Status, scope and lineage

| Field | Value |
|---|---|
| PHASE_ID | v1.34, subject to the Full study list |
| PHASE_TYPE | methodology study: one redesigned Grounding instrument scored once on t₆ (provisional v0.47), with t₅ (v0.45) archived as the retest's first wave; no paid model call of its own (the P6 arm is the one contingent spend) |
| Branch | `grounding-redesign-prereg`, from `v1.22-paper` at `976972f6` (Grounding Paper B final; holds v1.22's locked pre-registration, its scorer with SHA-256 `f2afe835…b31b8ee`, and its Stage 1 outputs) |
| Status | r1 DRAFT. Not locked (r0 cannot lock; §14) |
| Decision record | Pablo, Thu 2026-12-10, 12:03 am CT; AIAS 4.0 DEVIATIONS Entry 2 (`c7322d9c`); anchor file `osf/methodology/v1_34/anchor/pablo_decision_grounding_redesign.json`; decisions of 2026-12-12 in §17 |
| In scope | One instrument (G\*_cite), its gate (HG1 to HG3, with HG3b and HG4 as downgrade-only checks), its consequence clause |
| Not in scope | The structure studies #44 to #48 (v1.22); v1.22 Stage 2 (HB45 on G\*, separate and unchanged); t₆'s own component legs (on G\*, separate); any second candidate instrument; v1.25 (the SDRI retest, CONFIRMED at ρ_w 0.987 on 77 units; v1.25 DEVIATIONS Entry 3), which feeds no test here |

**Lineage.** v1.13 (Grounding Paper A; gate MARGINAL: H1 MARGINAL, H2 CONFIRMED, H3 UNDETERMINED) → v1.22 (Paper B; tag `v1.22-prereg-r1`; Stage 1 at tag `v1.22-stage1-scored`, commit `c0b92d2d`; GB MARGINAL) → AIAS 4.0 (`aias-4-0-prereg-r1`) recorded not run (Entry 2) → this redesign. The v0.43 Grounding amendment is void (`osf/v43/prereg/NOTE_v0_43_grounding_amendment_void.md`).

### 1.2 Paper A (v1.13, t₄)

The gate rule (v1.13 pre-registration §3, "Gate rule"): PASS iff H1, H2 and H3 are all CONFIRMED; FAIL if any is FALSIFIED; UNDETERMINED if H1 or H2 is UNDETERMINED; otherwise MARGINAL. Result as quoted in v1.22's locked pre-registration (reading `osf/methodology/v1_13/v1_13_verdicts.json`): H1 MARGINAL (ρ_w 0.307 with P_S1 and 0.395 with P_S0; bar at most 0.30 on both), H2 CONFIRMED, H3 UNDETERMINED ("0 of 3 run pairs reached 30 brands"); gate MARGINAL.

### 1.3 Paper B (v1.22, t₅)

Completion rule GB (v1.22 pre-registration §3.5): FAIL if HB1 FALSIFIED, R FAILED or HB4 FALSIFIED; PASS if HB1 CONFIRMED and R MET; UNDETERMINED if HB1 UNDETERMINED or R OPEN with HB2 and HB3 both UNDETERMINED; otherwise MARGINAL. Stage 1 (`osf/methodology/v1_22/outputs/stage1/v122_stage1.json` at `c0b92d2d`, written 2026-12-03 14:27:44 UTC; Paper B §3.6):

| Test | Units | Statistic | p | Verdict |
|---|---:|---|---:|---|
| HB1, P_S1 leg | 44 | ρ_w = 0.322 | 0.060 | |
| HB1, P_S0 leg | 44 | ρ_w = 0.193 | 0.262 | MARGINAL |
| HB2 (retest t₄ → t₅) | 38 | ρ_pw = 0.760 | 0.0001 (one-sided) | CONFIRMED |
| HB3 (per-run, t₅) | 1 pair at 30 units or more | rel3 = 0.827 (not read) | | UNDETERMINED |
| HB4, C\*_S1 / C\*_S0 | 44 / 42 | 0.032 / 0.028 | 0.867 / 0.878 | CONFIRMED |
| R | | | | MET |
| **GB** | | | | **MARGINAL** |

At t₅ the one unmet condition was one leg: G\*'s correlation with search-on Presence, 0.322 (0.307 at t₄), while the search-off leg fell inside the bar (0.193; 0.395 at t₄). Paper B §4: "The t₅ interval of the search-on leg (0.026 to 0.551) spans the bar, so these data can't place the leg on either side of it." The AIAS 4.0 interface check on that output read GB = MARGINAL and was REFUSED (`osf/methodology/v1_22/outputs_aias4_check.log`; AIAS 4.0 DEVIATIONS Entry 2).

### 1.4 Why a brand's own-site citation is worth a score

Brands already act on what AI answers draw on. The Economist (2026, December 3) reports that attention is moving from search-engine optimisation to what the trade calls generative-engine optimisation, where brands try to persuade chatbots to recommend their products. It describes a beauty company that hired a start-up to see and improve how leading models perceive its brands. A research director quoted there says "The models are looking for signals of trust and authority", and the article reads the consequence as more effort on material that independent reviewers and online forums pick up, besides a brand's own pages.

Two points follow for Grounding. Own-site citation is one route among several by which a brand shapes what an answer rests on, so G\*_cite reads one route. The effort the article describes is aimed at the sources that answers rely on, which is the object a cited-set score reads. The article sets no bar and no test, and nothing in §2 to §6 depends on it.

### 1.5 What the record shows about the choice of redesign (seen before this draft, declared)

- **Retrieved and cited.** Paper A §5 (Limitations): "The retrieved set includes results an answer did not use, and what it holds differs by provider, so model differences mix model and tool; the cited set (S2) is what the answer attributes." v1.13 pre-registration §2.1 defines both fields per provider (Anthropic: `citations`, the URLs attached to text blocks; OpenAI: `url_citation` annotations; Google: the chunks referenced by `grounding_supports`). MQ8 at t₄ (Paper A appendix): answers with at least one citation, Anthropic 75 of 90, OpenAI 86 of 90, Google 16 of 90; cited URLs 557, 516 and 122. Cited URLs also in `sources`: 100.0% (Anthropic), 98.6% (OpenAI) and 100.0% (Google).
- **Cited set on t₄ (v1.13 S2, three providers; Paper A §3.7).** H1 legs 0.196 (P_S1) and 0.315 (P_S0); H2 legs −0.039 and −0.075; gate MARGINAL. The search-off leg was above the bar. Google had a source in 16 of 90 answers at t₄ and 14 of 90 at t₅ (MQ2), so most of the evidence in both sets came from two providers.
- **Cited set on t₅ (v1.22 S-Cited, three providers; `v122_stage1.json`, `sensitivities.S-Cited`; Paper B §3.11).** HB1 CONFIRMED, HB2 CONFIRMED, HB3 UNDETERMINED, HB4 CONFIRMED; GB would read PASS. Stage 1 stored verdicts only. No per-unit record of S2 or S-Cited exists.
- **Other sensitivities that moved the gate at t₅** (Paper B §3.11): leaving out skincare or spirits (HB1 CONFIRMED, GB PASS); leaving out cosmetics (HB1 CONFIRMED, HB2 below floor, GB UNDETERMINED); floor 10 (every gate test UNDETERMINED). At t₄: floor 3 gave FAIL (H1 legs 0.489 and 0.516), floor 10 UNDETERMINED (Paper A §3.7).
- **Exploratory cited-share definitions** (v1.18, Paper A §3.8): under definition K (own share of cited domains per answer-brand pair) the pair-weighted programme share was 0.73% (90% interval 0.32 to 1.20) over 754 pairs, so a K-based score would be almost all zeros.
- **Computed at r1 on the two providers' archived answers (L3, seen; §18).** The script `osf/methodology/v1_34/prereg/l3/l3_archived_counts_v1_34.py` and its output `l3_archived_counts_v1_34_out.json` (same folder) apply v1.13's and v1.22's locked functions to t₄ and t₅, selecting Anthropic and OpenAI records before any source field is read. Every value is declared seen and changes nothing in §2 to §6.

| Quantity (two providers, cited set) | t₄ | t₅ |
|---|---:|---:|
| Units rated on G\*_cite (c_b of at least 6) | 41 | 44 |
| Units rated on the retrieved set, same two models | 41 | 44 |
| Units whose c_b equals g_b, of units with named answers | 84 of 84 | 80 of 80 |
| Units rated at both waves | 38 | 38 |
| MQ5, share of rated units at zero; flat categories | 0.659; none | 0.636; v22 |
| MQ-C, share of answers with a cited URL, Anthropic / OpenAI | 0.833 / 0.956 | 0.867 / 0.933 |
| HG1-type legs, P_S1 / P_S0 (n) | 0.215 / 0.322 (41) MARGINAL | 0.082 / 0.018 (44) CONFIRMED |
| HG2-type legs, C\*_S1 / C\*_S0 (n) | −0.079 / −0.080 (41 / 39) CONFIRMED | 0.118 / 0.114 (44 / 42) CONFIRMED |
| Retest t₄ → t₅, ρ_pw (n; one-sided p) | 0.632 (38; 0.0005) CONFIRMED | |
| Per-run reliability, qualifying run pairs | 0 (pair n 22 to 23) | 0 (pair n 21 to 26) |
| HG4-type leg against Cov\*, ρ_w (n) | −0.306 (28) below the unit floor | −0.389 (30) MARGINAL |

Two readings matter for the design. First, the number of answers per brand is the same under both sets: c_b equals g_b for every unit with named answers at both waves, because every answer that carried a source also carried a citation for these two providers (answers with a source and with a citation: 75 and 86 at t₄, 78 and 84 at t₅). G\*_cite and G\* differ only in which domains count, never in which answers count. Second, the per-run test had no qualifying run pair at either wave, so its UNDETERMINED history is likely to repeat.

---

## §2 The redesigned instrument: G\*_cite

### 2.1 The one change

**Evidence field.** For each answer, the cited set (`search.citations` in the raw record) replaces the retrieved set (`search.sources`). This is v1.13's pre-registered sensitivity S2 ("S2 cited set (`search.citations`) instead of `sources`, de-duplicated by U6", v1.13 pre-registration §7), implemented as `CITED_FIELD` in v1.13's locked scorer and called by v1.22's scorer for S-Cited. The model set differs from S2's: only the Anthropic and OpenAI models enter (§3.3).

### 2.2 Definitions (v1.13 §2.4, with the cited set)

Over the search-on (S1) category answers of the brand's category, on the two-provider panel of §3.2, all runs pooled:

| Symbol | Definition |
|---|---|
| m_b | answered S1 Phase B category answers naming b |
| c_b | of those, answers with at least one **cited** URL that resolves to a class other than `unresolved` |
| o_b | of those, answers whose resolved **cited** domains include a domain in D_b |
| **G\*_cite** | 100 · o_b / c_b, **rated iff c_b is at least 6** (v1.13's floor) and b has a D_b; otherwise NOT RATED |

Imported unchanged, by hash, from v1.13's lock: `osf/methodology/v1_13/scripts/score_v1_13.py` (SHA-256 `fee2e5530030730ca964bb080840db4ca3b66b68b8c1d1ae3bb988dbd17a8641`), `source_classes_v1_13.md` and `brand_domains_v1_13.csv` (hashes in v1.13's lock manifest, checked at Stage 0 as gate RP0). They hold URL normalisation and registrable domains (U1 to U6), source classes, the own-domain lists D_b, the naming rule for "answers naming b", de-duplication, ρ_w (within-category average ranks centred on the category mean, Pearson on the pooled centred ranks), and the permutation and bootstrap conventions. v1.22's scorer (SHA-256 `f2afe835fc4d731e0c84fc3156d7571bc5785a8d756b983d44c5ac83ff31b8ee`) supplies `retest_leg`, `retest_verdict`, `sep_test` and `hb3_reliability`, and loads v0.45's `rho_pw`, `perm_p_within` and `bootstrap` from tag `v0.45-prereg-r1` (bytes checked against the tag's blob).

### 2.3 Every choice behind "G\*_cite", written out

r0 described the instrument as v1.13's S2 with nothing else changed. That description left these choices open. Each is fixed here.

1. **Model drop rule.** S2 and S-Cited drop a model by v1.13's MQ2 computed on `sources`: a model leaves when it answered fewer than 90% of its 90 S1 calls (v0.42 §5.4) or when fewer than 10% of its answers carry a retrieved source. G\*_cite uses the same rule on `sources`, for parity. The share of answers with a cited URL (MQ-C) is reported as a flag per model (below 0.25 "citations rarely used") and drops no model. v1.13's MQ4 (unresolved Google domains above 0.20) has nothing to read here, because no Google source field is read.
2. **Panel and served IDs.** The panel is defined from t₆'s answered S1 Phase B records, the way v1.22 Stage 2 defines t₆'s panel (`load_wave_real(panel="from_records")`), restricted to the records whose provider is Anthropic or OpenAI, before any source field is parsed. Each model is selected by the ID it was requested under, and a served ID is accepted when it equals the requested ID or its dated snapshot (v1.13 N1). A replacement model under t₆'s replacement rule enters under its own ID.
3. **Seeds and draws.** One seed per test (§3.7), 10,000 permutation draws, and v1.13's report-only bootstrap (2,000 draws, its fixed seed 113008) for separability intervals. The retest uses v0.45's statistic with 10,000 permutation and 10,000 bootstrap draws under this study's HG3 seed. S2 ran with seed 113009 and no bootstrap, and S-Cited with v1.22's seeds; those runs are not reproduced here.
4. **Comparators at t₆ (P and C\*).** P and C\* follow t₆'s locked definitions on t₆'s panel, read from t₆'s coded tables and brand table with v1.13's `p_t4` and `c_star_t4`. Google's search-off answers enter them, because a search-off answer is not a grounded result. The constants of those functions (C_P/3 and φ_max = 9) assume three models and are not changed here. If t₆ retains another number of models, the panel is labelled "reduced panel", and S-TwoModelPC (§7) gives the same two models' values.
5. **Coding.** The locked coder with its straight-apostrophe matching is primary on both waves, as in v1.13 and v1.22 and as t₆ r1 §5.1 fixes. The typographic-quote variant (S-Q; v0.45 DEVIATIONS Entry 2) is a sensitivity, with names and comparators mapped on both sides from the S-Q tables of t₅ and t₆ (§7).
6. **Answer set.** Answered S1 Phase B answers (30 category questions, three runs) of the panel models, de-duplicated by v1.13's `dedupe_calls`.
7. **Unit floors and the category rule.** Each test states whether units are counted after v1.22's five-units-per-category drop (v1.22 DEVIATIONS Entry 4); §4.5 lists them.
8. **Text URLs.** URLs written in the answer text do not join the cited set in the primary. Sensitivity S-Text adds them, as v1.13's S9 added them to `sources` (§7).
9. **Google, written out** (consequences of the decision of 2026-12-12; §3.3):
    - P and C\* follow t₆'s locked definitions on t₆'s panel, and Google's search-off answers are not grounded results (choice 4).
    - Sensitivity S-TwoModelPC computes P and C\* on the same two models (§7).
    - MQ4 and the Google-slot parts of §3.4 apply only where Google still enters, which is P and C\* through t₆'s panel. MQ4 reads a source field and therefore has nothing to read there.
    - The P6 arm has no Google calls (§11).
    - A vendor-terms record for the Anthropic and OpenAI web-search tools is a lock condition (§3.3, §14).

### 2.4 Why this is the one design, and what was not taken

- **Construct.** Grounding asks what an answer rests on. The cited set is what the answer shows the reader as its basis. The retrieved set mixes that with results the answer did not use, and its content differs by provider's tool (§1.5). G\*_cite therefore reads a narrower, answer-level quantity and needs a new name, because it is a new estimand and a PASS says nothing about G\*.
- **No new free setting.** Field, floor, classes, D_b, statistics and bands are all locked in v1.13. The field was pre-registered, as S2, before t₄'s answers existed. The choices of §2.3 fix what that pre-registration left to the code.
- **Not taken.** A Presence-residualised G\* (separable from Presence by construction, so the gate would test nothing). Dropping a category (the t₅ sensitivities that passed left out skincare or spirits, a selection made after seeing them). Another rating floor (floor 3 FAILED at t₄; floor 10 left every gate test UNDETERMINED at both waves). v1.18's per-pair cited shares (K is almost all zeros, §1.5, which MQ5 would flag). None is run as a second primary.
- **Known risks, stated now.** On t₄, G\*_cite's search-off leg is 0.322, above the bar, so it can fail the gate on that leg (§1.5). It rests on two providers. Its MQ5 margin is thin: 0.636 of rated units sit at zero at t₅ against a 0.80 limit. HG4's input has 30 or fewer overlapping units, so HG4 may read UNDETERMINED, and its t₅ value of −0.389 shows it could read FALSIFIED (§4.4).

---

## §3 Data, sample, models and vendor terms

### 3.1 Data: t₆ answers only (collected after this lock)

- **Confirmatory data.** t₆'s raw record at its acquisition-locked tag, and its coded tables and brand table at its scored commit, under t₆'s own pre-registration (provisional v0.47; draft r1 at tag `t6-prep-r2`, not locked). Every gate statistic uses t₆'s answers. The other inputs are the archived t₅ wave as the first wave of the retest (HG3) and the released Coverage score (HG4).
- **What t₆ collects (as drafted in t₆ r1 §4.2 and §4.3; [VERIFY AT LOCK] against t₆'s locked text).** Window from Fri 2027-02-12 06:00 UTC, every call within 72 hours, no new request after 2027-02-15 05:59:59 UTC. Blocks 5 to 7 are Phase B (30 category questions) with search on (S1), runs 1 to 3, on the series panel N3, 270 calls, of which 180 are Anthropic and OpenAI calls and enter G\*_cite. The probe file is a byte copy of t₄'s and t₅'s (SHA-256 `7aa246ee1b28a9bf4f55b8a5c124f099a75bb4ca029c0e42bf2ba1459c6323aa`). Search-off blocks 1 to 4 give P_S0 and C\*_S0 at t₆, and the search-on blocks 5 to 7 give P_S1 and C\*_S1 (recognition comes from the search-off Phase A answers in every condition, v1.13 `p_t4`). The extra arms (block 4x) are search-off only and yield no G\*_cite (P7, §17).
- **Units.** The 112 brand units of the five omnibus registries (v0.19 headphones, v0.20 skincare, v0.21 cosmetics, v0.22 automotive, v0.23 spirits), as v1.13 and v1.22. No new brand selection. The five defunct automotive brands have no D_b and are never rated.
- **Retest's first wave.** G\*_cite,t₅ per unit, computed at Stage 0 (§10) by the same imported functions from t₅'s raw record at tag `v0.45-acquisition-locked` (commit `f8c1c76b`) and its coded tables at v0.45's scored commit `f6827c71`, on the two providers' answers. The L3 values of §1.5 are the seen version of this computation; Stage 0 must reproduce them (gate RP1).
- **Coverage.** The score of §4.4, as released.

### 3.2 Panel

The panel is the Anthropic and OpenAI models found in t₆'s answered S1 Phase B records, one model per provider slot, under t₆'s locked panel and replacement rule (v0.45 §4.3, carried by t₆). Records of any other provider are never selected, parsed or scored by this study.

| Provider slot | Model in t₆'s S1 panel as t₆ r1 drafts it | Read at lock |
|---|---|---|
| Anthropic | Claude Fable 5.2, `claude-fable-5-2` | **[VERIFY AT LOCK]**: ID, page, time read and quoted status, from Anthropic's models overview and deprecations pages |
| OpenAI | GPT-6 Astra, `gpt-6-astra` (absent from OpenAI's models page since 2026-11-30 and priced; at risk of retirement before t₆) | **[VERIFY AT LOCK]**: ID, page, time read and quoted status, from OpenAI's models, changelog and deprecations pages |

At lock the record also says whether a newer generally available flagship exists that t₆ does not collect with search on. That is a limitation and never a substitution. t₅'s models were `claude-fable-5-2` and `gpt-6-astra`, both kept by MQ2 (shares 0.867 and 0.933).

### 3.3 Google, and the vendor terms of the search tools

Google's search-on answers are not analysed in this study, because the Gemini API Additional Terms, section "Grounding with Google Search" (effective 2026-03-23), say that developers won't analyse Grounded Results or collect Links by automated means. The study makes no legal reading of that sentence. It applies to G\*_cite on t₆ and on t₅ (Stage 0). Earlier waves and earlier deposits are left as they are.

A vendor-terms record, `osf/methodology/v1_34/prereg/vendor_terms_v1_34.txt`, is a lock condition, as v0.64's was (v0.64 §4.7 and §9). For each page it lists the URL, the time read, the HTTP status, the byte count and the SHA-256, and the clauses relied on. The pages are the Gemini API Additional Terms (the reason for the exclusion), Anthropic's web-search tool page and OpenAI's web-search guide with the terms that govern its search tool. For the review of r0, read on 2026-12-12, the Anthropic and OpenAI pages set display rules for citations shown to end users. The lock-day record repeats that reading, and the raw page copies stay in a private folder and are not redistributed.

### 3.4 Gemini 4 Argon is deprecated (what the Google slot means for t₆)

Google's deprecations page (https://aistudio.google.com/docs/deprecations, table "Gemini 4 models") lists `gemini-4-argon` with release date October 13, 2026, shutdown date December 15, 2026 and recommended replacement `gemini-4-carbon`: "API requests to `gemini-4-argon` will automatically route to `gemini-4-carbon` at Gemini 4 Carbon rates" (changelog entry of December 1, 2026). v1.28's availability record, read 2026-12-06 06:07:43 UTC, quotes these pages (`osf/methodology/v1_28/data/availability_v1_28.json`, branch `v1.28-paper`, commit `a57eb3c3`; v1.28 DEVIATIONS Entry 1 gives the dates). t₆'s window opens 2027-02-12, so t₆'s Google slot will be served by Gemini 4 Carbon, or filled under v0.45 §4.3 rules 1 and 2, and t₆ r1's Gemini 4 Argon ID will not hold.

What this means here:

- G\*_cite never reads a Google record, so the change of model ID leaves the instrument as defined. The v1.13 functions that hard-code the series panel (`select_calls`, `p_t4`, `c_star_t4` and `mq4_google`, which name `gemini-4-argon`) are not used on Google's S1 records. The scorer's P and C\* step takes the panel from t₆'s records, and a unit test uses a `gemini-4-carbon` fixture (§9.3).
- P and C\*, which enter HG1 and HG2 as comparators, come from t₆'s tables for whichever panel t₆ retains (§2.3, choice 4).
- HG3's common panel loses nothing from Google, which is out. The OpenAI slot is the one at risk (§3.5).
- Costs are re-estimated for Carbon where Google still enters (§11): t₆'s own total, because the P6 arm has no Google calls.

### 3.5 HG3's panel: common models, and the provider-slot fallback

HG3 compares G\*_cite at t₅ and t₆ on the **common panel**: the models whose IDs are in both waves' kept panels (§3.2). With two common models, HG3 runs as written in §4.3 with no label. With fewer than two, HG3 runs as the **provider-slot retest** labelled "model changed": G\*_cite,t₅ on t₅'s panel against G\*_cite,t₆ on t₆'s panel, each provider slot filled by whichever model that wave served (v1.22 HB45's rule: a t₆ model outside the series panel is used as t₆ collects it and every verdict carries the label). A shortage of common models for a vendor reason alone never produces NOT MEASURED. A label is a reporting label and changes no band.

### 3.6 Exclusions (all fixed now)

- Unanswered calls; a model dropped by §2.3, choice 1. If one provider slot has no model left, the tests run on the remaining provider and are labelled "one provider", and a GR of PASS is then reported as MARGINAL with that label (drafted default; §17). If both slots are empty, every test is UNDETERMINED.
- **MQ-C** (v1.13 MQ2 applied to `citations`): per model, the share of answered S1 category answers with at least one cited URL. Below 0.25 flags "citations rarely used". It drops no model.
- Units without a D_b are never rated. Units with c_b below 6 are NOT RATED. Cited entries without a URL are `unresolved` (v1.13 clarification (k)) and do not count toward c_b.
- **MQ5** (v1.13 §4, imported: more than 80% of rated units at G\*_cite = 0, or three or more categories carrying at most one distinct value) makes HG1 and HG2 UNDETERMINED. At t₅, 0.636 of the rated units sat at zero (§1.5), so the margin to the limit is about 0.16.

### 3.7 Seeds

One seed per test, fixed at r1, checked unused as an integer in every ref of the repository (§18, L3 record):

| Use | Seed |
|---|---|
| HG1_Sep_Presence_t6 permutation | 134001 |
| HG2_Sep_Consistency_t6 permutation | 134002 |
| HG3_Retest_t5t6 permutation and bootstrap | 134003 |
| HG4_Sep_Coverage permutation | 134004 |
| HG3b_Run_Reliability_t6 permutation | 134005 |
| Separability bootstrap intervals (report only) | 113008, imported from v1.13 (2,000 draws) |
| Power note | 134080 |
| Dry-run worlds, one each (§9.5) | 134101 to 134113 |
| Calibration batch, world w of cell c (400 worlds per cell, r2 amended at 12:02 pm CT) | `SeedSequence(134600, spawn_key=(c, w))`, c = 0 to 7 and w = 0 to 399; 134600 is checked unused in every ref |
| First calibration batch (40 worlds per cell, kept on record, §9.6) | 134200 + 40c + w, c = 0 to 7 and w = 0 to 39 |
| Reserved, unused | 134006 to 134009 |

---

## §4 Hypotheses, exact tests and decision rules

α = 0.05 per test; no multiplicity correction (programme convention); every verdict is reported. Values are compared unrounded.

### 4.1 HG1_Sep_Presence_t6: PRIMARY (the unmet condition)

- **Statement.** On t₆'s answers, G\*_cite is separable from Presence in both conditions.
- **Unit set.** Units rated on G\*_cite with P defined in the condition of the leg, after the five-units-per-category drop (v1.13 N5). `sep_leg` keeps the units that carry both values.
- **Statistic.** ρ_w(G\*_cite,t₆, P_S1,t₆) and ρ_w(G\*_cite,t₆, P_S0,t₆); two-sided permutation p (G\*_cite permuted within category, 10,000 draws, seed 134001); 90% bootstrap intervals (report only). Imported: v1.13 `sep_leg` and `sep_verdict`, called through v1.22's `sep_test`.
- **Verdict (v1.13 H1 rule, in this order).** MQ5 failed → UNDETERMINED. A leg with 30 units or more and |ρ_w| of 0.50 or more → FALSIFIED. A leg below 30 units → UNDETERMINED. Both |ρ_w| at most 0.30 → CONFIRMED. Otherwise MARGINAL.
- **Prediction.** None is claimed with confidence. The two-provider cited set read 0.215 and 0.322 at t₄ (MARGINAL) and 0.082 and 0.018 at t₅ (CONFIRMED) (§1.5).

### 4.2 HG2_Sep_Consistency_t6: PRIMARY

ρ_w(G\*_cite,t₆, C\*_S1,t₆) and ρ_w(G\*_cite,t₆, C\*_S0,t₆) over units rated on both, same unit set rule, seed 134002, and v1.13's H2 rule (same order and bands as HG1). Prediction: CONFIRMED. The two-provider cited set read −0.079 and −0.080 at t₄ and 0.118 and 0.114 at t₅.

### 4.3 HG3_Retest_t5t6: PRIMARY (reliability)

- **Statistic.** ρ_pw(G\*_cite,t₅, G\*_cite,t₆) over units rated at both waves (v0.45's `rho_pw` on centred within-substrate ranks); one-sided permutation p (t₆ values shuffled within substrate, 10,000 draws, seed 134003); bootstrap 95% interval (10,000 resamples, report only). It is computed by v1.22's `retest_leg`, which calls v0.45's `rho_pw`, `perm_p_within` and `bootstrap` from `v0.45-prereg-r1` with this study's seed, in v0.45's brand order and over every category (no five-units drop, as v0.45). v0.45's `component_leg` is not used, because it fixes its seed at 450046 and reports DESCRIPTIVE unless its gate is PASS or MARGINAL.
- **Verdict (v1.22 `retest_verdict`; v0.45 §2.6 bands, PARTIAL read as MARGINAL).** UNDETERMINED if fewer than 30 units are rated at both waves · CONFIRMED if ρ is at least 0.50 and p is below 0.05 · FALSIFIED if ρ is below 0.30 · MARGINAL otherwise.
- **Panel.** The common panel, or the provider-slot retest labelled "model changed" (§3.5).
- **Interval.** About 71 days is a planning figure (t₅'s first window day, 2026-12-03, to 2027-02-12). Stage 1 computes the interval from the median S1 call times of the two waves, as t₆'s MC_Gap does, and reports it. v1.25 DEVIATIONS Entry 3 shows how a stated interval can drift from the record.
- **Reported beside it, no verdict.** The t₄ → t₆ retest of G\*_cite, and the L3 value of the t₄ → t₅ retest (0.632 on 38 units; §1.5).

### 4.3b HG3b_Run_Reliability_t6: SECONDARY (downgrade only)

v1.13's H3 per-run reliability on t₆'s cited answers: per-run maps with the floor c_{b,r} of at least 3, the run pairs with at least 30 units after the five-units drop, rel3 by Spearman-Brown, a joint one-sided permutation p (10,000 draws, seed 134005), and v1.13's `reliability_verdict` (CONFIRMED if rel3 is at least 0.50 and p is below 0.05; FALSIFIED if rel3 is below 0.30; UNDETERMINED below two qualifying pairs; MARGINAL otherwise). It is a downgrade-only check: a FALSIFIED result turns a PASS into MARGINAL, and every other result changes nothing. Paper B's reading of per-run reliability (a FALSIFIED per-run test blocks a PASS) is therefore kept and not relaxed after seeing data. Neither wave reached a qualifying pair on the two-provider cited set (§1.5), so UNDETERMINED is the likely result.

### 4.4 HG4_Sep_Coverage: SECONDARY (downgrade only)

- **Input, fixed now.** The Coverage score that v1.13's H6 read: column `cov_star_N3` (N3, S0; its own floor and rated set) of `osf/methodology/v1_12/v112_unit_table.csv` at commit `711d2007aefa4cbc6925037f4312ddfaed1dd0f2` (branch `v1.12`), SHA-256 `06b7875042ee5f5c17676cab604a9d58ffd1a15102f1edc5d5f075bfd16e97b0`, with `v112_verdicts.json` beside it (SHA-256 `0c70bde10c7cbd79209f791e1447e8508d7bae66d911dae3bb12808ffa87c992`). It is read by v1.13's `read_v112_cov`, which refuses a file whose scorer is not `score_v1_12.py` at tag `v1.12-prereg-r1` (commit `49efc473a63f415b9ae3eaa86811ca62fd81b91a`; scorer SHA-256 `f7689898fdc68715f207ffc0c1e335a0264aefcce0b2836d1fd5e79624709d20`) or whose parity gate P1 did not pass. It has 51 rated units of 112. AIAS 3.0's released profile (`osf/aias_3_0/outputs/aias_3_0_profile.csv` at `aias-3-0-data-locked`, commit `9b1bd3b4`, SHA-256 `4dfbc915a229ef3a43313577dd111999c28252385d8db50e2f849e09d7fb77af`, column `Cov_star`) carries the same measure for the released part and is not read here.
- **H6's value, seen.** v1.13's H6 on G\* at t₄: ρ_w −0.304, 33 units, p 0.164, MARGINAL (`stage_C2`, v1.13 verdicts).
- **Statistic.** ρ_w(G\*_cite,t₆, Cov\*), two-sided permutation (seed 134004), after the five-units drop. Bands of v1.13 H4 to H6: CONFIRMED |ρ_w| at most 0.30; FALSIFIED |ρ_w| of 0.50 or more; MARGINAL otherwise; UNDETERMINED below 30 units. The leg is cross-time, because Coverage comes from its own collection, and is labelled so.
- **Seen at r1.** On the two-provider cited set, ρ_w with Cov\* was −0.306 on 28 units at t₄ (below the floor) and −0.389 on 30 units at t₅ (p 0.056, MARGINAL). The leg sits at the unit floor, so UNDETERMINED is possible, and a FALSIFIED result is possible too.
- **Other parts.** Ranking is reported as part of Presence (v1.16 §8), so it has no leg. Sentiment, Win rate and Accuracy have no locked score on t₆'s answers, so their legs are INACTIVE and carry no verdict.

### 4.5 Floors and the category rule, test by test

| Test | Unit floor | Units counted after the five-per-category drop |
|---|---|---|
| HG1, HG2 | 30 per leg | yes (v1.13 N5) |
| HG3 | 30 rated at both waves | no (v0.45) |
| HG3b, per-run pairs | 30 per qualifying pair | yes (v1.13 N9; Paper B §3.4) |
| HG4 | 30 | yes |

### 4.6 Quality checks (no verdict unless stated)

v1.13 §4's MQ1 to MQ8 on t₆, applied to the cited set where they read a source field: MQ1 parser on every answered Anthropic and OpenAI S1 record; MQ2 on `sources` for the drop and MQ-C on `citations` for the flag; MQ3 class coverage (label only); MQ5 as in §3.6; MQ8 citations against sources (reported). MQ4 has no input (§3.4). Added: **MQ-S** served model IDs at t₆ against t₅, per provider (t₆'s MC_Served carried); **MQ-R** units rated by G\*_cite against G\* on the same two models at t₆ (reported).

---

## §5 Gate (GR), evaluated top to bottom

| Gate | Rule |
|---|---|
| **FAIL** | any of HG1, HG2, HG3 is FALSIFIED |
| **UNDETERMINED** | otherwise, any of HG1, HG2, HG3 is UNDETERMINED (below a unit floor, MQ5 failed, or both provider slots empty) |
| **PASS** | otherwise, HG1, HG2 and HG3 all CONFIRMED and neither HG3b nor HG4 FALSIFIED |
| **MARGINAL** | otherwise (including all three CONFIRMED with HG3b or HG4 FALSIFIED) |

This is v1.16 §8's gate order, with Paper A's legs, v1.22's retest as the reliability leg, and per-run reliability and Coverage as downgrade-only checks. Secondary results, descriptives, exploratory analyses and sensitivities never change GR. MQ flags and labels ("model changed", "reduced panel", "one provider", "P6 arm") print beside it. If t₆ is never collected, GR has no value: the study is NOT RUN (§6).

---

## §6 Consequence clause (fixed now; Pablo's decision of Thu 2026-12-10, 12:03 am CT, and of 2026-12-12 on D5)

| GR | What follows |
|---|---|
| **PASS** | G\*_cite becomes eligible for AIAS 4.0 under its calibration pre-registration. That calibration runs under a new AIAS 4.0 calibration pre-registration (P8): the locked `aias-4-0-prereg-r1` stays unrun and reads only v1.22's GB, per its Entry 2. Before any calibration that combines Grounding with another part, that part's separability from the frozen G\*_cite values is computed on the same units under the single-estimate bands. A FALSIFIED result there turns the PASS into FAIL and the next row applies (as v1.16 §8). A Grounding Paper B on G\*_cite may be pre-registered later. |
| **FAIL, MARGINAL or UNDETERMINED** | Grounding is closed as a separate AIAS part. It is reported beside Presence (P3), G\* and G\*_cite remain available as descriptions, and there is no further Grounding redesign: no new Grounding statistic, no re-run of this study with other settings, and no sensitivity, secondary result or later wave that turns this verdict into a PASS. The result is published with the prominence of a pass (v1.16 §8 wording). |
| **NOT RUN** (t₆ never collected) | Nothing closes. The study records NOT RUN with the date, and the pre-registrant decides what follows. Every verdict already computed on t₆ binds. |

UNDETERMINED closes Grounding in the same way as FAIL: a floor shortfall at t₆ is a result.

**The calibration pre-registration of P8.** A PASS needs a second lock, the AIAS 4.0 calibration pre-registration, before t₆'s answers exist, so the second lock must also land before 2027-02-12 06:00 UTC, which adds one lock to the January work. If it cannot be locked by Thu 2027-02-11, 6 pm CT, the fallback is the following. This study runs as locked, GR is unchanged, and the calibration pre-registration locks after GR is known and says so in its header. The calibration is then blind to its own outcome and not blind to GR's verdict, which it needs as its input in any case.

---

## §7 Sensitivities (descriptive; none changes GR)

| ID | What it computes |
|---|---|
| S-Sources | HG1 to HG3 with G\* on `sources` for the same two models (the v1.13 and v1.22 instrument), to show what the cited set changes |
| S-COI | HG1 to HG3 with the own-site match set excluding the brands of the related groups declared in §16 (v0.22's list, carried), to show the result without the declared relationships |
| S-House | HG1 to HG3 with the three house-portal units left out (v1.13's `HOUSE_PORTAL_UNITS`, v1.22's S-House rule). The primary already counts house-domain matches as own-site hits, so the sensitivity removes the units where that rule bites |
| S-Floor3, S-Floor10 | the floor c_b at 3 and at 10 instead of 6 |
| S-m | G\*_cite with the denominator m_b (answers that name the brand) in place of c_b (answers whose cited set resolves for the brand), v1.22's S-m rule |
| S-TwoModelPC | P and C\* recomputed on the same two models as G\*_cite. v1.13's constants (C_STAR_DIVISOR = 9.0 and C_P/3, which assume three models) are rescaled to two models, and the result carries the label "reduced panel". Needed because P and C\* follow t₆'s locked definitions on t₆'s panel, which may hold Google's search-off answers (§2.3, choice 4) |
| S-Uncentred | HG3 on raw ρ over all units, without centring |
| S-LOCO | HG1 and HG2 leaving each category out in turn |
| S-Text | G\*_cite on the cited text of the answer instead of the URL list (N4), only where the URL field is empty; report only |
| S-P6arm | HG1 to HG3b with the P6 arm's extra search-on runs added (§11), for the Anthropic and OpenAI models. Absent if the arm does not run |
| S-ModelChanged | HG3 on the provider-slot retest (each wave's whole kept panel) when the common panel is complete too, to show the size of the label |
| S-Q | HG1 and HG2 with the brand names coded from the answer text with typographic quotes (§2.3, choice 5), the names and the comparators P and C\* both taken from the S-Q tables on both sides of the unit join (S11). The categories are mapped on both sides |

---

## §8 Power of GR (what the planned sample can and cannot show)

The sample is fixed by the archive: 44 units rated on G\*_cite at t₅ and 38 rated at both t₄ and t₅, so t₆ is expected to give about 41 to 44 rated units and about 38 in the retest. The calculation is synthetic and uses no study data. It was restated at r2 (amended 2026-12-12) with the study's own scoring functions: `osf/methodology/v1_34/prereg/power_note/power_sim_scorer_v1_34_r2.py`, 400 worlds per cell, 1,000 permutation draws, 44 rated units with t₅'s category composition and 38 in the overlap, streams spawned from the registered seed 134080. Each world goes through the scorer's `evaluate`, so HG1 to HG3 are v0.42's within-category centred rank correlation ρ_w with permutation p-values, as they will be scored. The first form of the simulation (`joint_pass_sim_v1_34.py`, kept beside it for lineage) used Pearson correlations. The r1 figures came from that Pearson approximation, which overstated the power of the rank statistic.

With a true retest ρ of 0.76, the probability of GR = PASS is 0.70, 0.73, 0.57 and 0.37 when the true ρ with Presence is 0, 0.10, 0.20 and 0.30. With a true retest ρ of 0.60 the figures are 0.48, 0.46, 0.40 and 0.21. Each figure carries a Monte Carlo standard error of about 0.025, so the small rise from 0 to 0.10 is noise. The probability of FAIL is 0.01, 0.02, 0.06 and 0.12 at a retest ρ of 0.76, and 0.10, 0.08, 0.07 and 0.17 at 0.60. The remainder is MARGINAL (0.26 to 0.62). The figures are for n = 44 with 38 units in the retest; r1's figures for n = 41 are dropped, since L3 fixes the sample. The one-sided permutation p-value for ρ = 0.50 at n = 30 is 0.0022, so the p < 0.05 condition of CONFIRMED binds little once the unit floor is met; the band of 0.50 is what binds.

Reading: a true separation of 0.20 or less gives a PASS about half of the time or more when the retest is strong, and less than half when it is 0.60. A MARGINAL result is likely when the true ρ with Presence is 0.20 to 0.30, and it closes Grounding under §6 even though no test falsified separability. The design accepts that: the bands and the closure rule were fixed by Paper A and Paper B, and the study does not widen them after seeing the L3 values.

---

## §9 Scorer, tests, parity gates and dry run (built and run in r2)

r2 builds the scorer, its tests and the dry run from this section. Nothing is locked, tagged, deposited or published, no model was called, and no t₆ record exists. Everything below ran offline on archived data and synthetic files.

### 9.1 Files

All under `osf/methodology/v1_34/scripts/`.

| File | Role |
|---|---|
| `config_v1_34.py` | every threshold, seed, pin, file name, the thirteen worlds with their expected GR, and the frozen archived inputs; no logic |
| `score_v1_34.py` | the scorer: loader, G\*_cite, HG1 to HG4, HG3b, GR, the consequence row, every sensitivity of §7, the quality checks, Stage 0 and Stage 1, the guards |
| `world_v1_34.py`, `dryrun_v1_34.py` | the record-level synthetic worlds, the dry run of §9.5 and the calibration batch of §9.6 |
| `parity_t5_v1_34.py` | the code check of RP1 (t₅ half) and RP2 on archived data (§9.4) |
| `lock_manifest_v1_34.py` | the manifest writer with `--check` and `--check-upload` (§14) |
| `write_anchor_v1_34.py` | the anchor writer (§14), modelled on v0.64's |
| `dependencies_v1_34.txt` | the files of earlier studies that the scripts import or read, which the manifest lists |
| `p6_arm_v1_34.py`, `p6_arm_spec_v1_34.txt` | the P6 arm: a specification and a stub that refuses to run (§9.7) |
| `tests/test_v1_34.py` | the tests of §9.3 and §9.4 |

`score_v1_34.py` verifies by git blob and SHA-256, before it imports anything, the files of earlier studies it uses, and refuses to run if any differs:

| File | Git blob | SHA-256 |
|---|---|---|
| v1.13 `score_v1_13.py` | `7ac062d998fb7f3c3c38d8138af7bab041b2ab58` | `fee2e5530030730ca964bb080840db4ca3b66b68b8c1d1ae3bb988dbd17a8641` |
| v1.22 `score_v1_22.py` | `223dc68f9b2baef3e9a3377d65770fc234c89b67` | `f2afe835fc4d731e0c84fc3156d7571bc5785a8d756b983d44c5ac83ff31b8ee` |
| v1.13 `source_classes_v1_13.md` | `8787a7d2d7014e90c76b801fb453e94e277e4148` | `dbc8b9efa1a4a4aa39e48a7249f02feccb514d22e48382b2102b551a006dd2c7` |
| v1.13 `brand_domains_v1_13.csv` | `1143a404b00861a215ae848a164d3066658ceccc` | `38198fdfa92ccff58dbba3fcc2e06930310a8df55d5933c9ca6d77646f9a855a` |
| v0.45 `score_v0_45.py` at `v0.45-prereg-r1` | `d69748ab9c3e33601a2f7c4ad5e955831b03f41a` | read from the tag |
| v0.42 `code_t4_v0_42.py` at `v0.42-prereg-r1` | `2d36735d512cf9e13b74010ba5a7f655fc7de0bc` | read from the tag |
| v0.42 `score_v0_42.py` at `v0.42-prereg-r1` | `934f09ae69300cb13bdde56c7964b7b2cc7700b9` | read from the tag |

It adds only the following: a loader that selects the Anthropic and OpenAI records by `provider` before any source field is read (a Google record's `search` field is never touched); G\*_cite as v1.22's `gstar` on `citations`; the panel from t₆'s own records; the provider-slot retest with its labels; the gate order of §5; and the guards of §9.2. HG1 and HG2 call v1.22's `sep_test` and HG3 calls v1.22's `retest_leg` (which calls v0.45's `rho_pw`, `perm_p_within` and `bootstrap`), unchanged. The code has no network call, no model call and no environment-variable read other than the folder variables of the data-dependent runs and the repository-root override. The one network action is a read-only `git ls-remote`.

Two functions are this study's own copies with the panel as a parameter. `excluded_calls` is v1.13's `t4_excluded` with the panel passed in, since v1.13's hard-codes the series panel and its Gemini 4 Argon ID (§3.4). `two_model_pc` computes S-TwoModelPC with v0.42's `pi_hat` and `phi_panel` (loaded through v0.45), C_P/M and the constant φ_max = F M / (M − 1) with F = 6, which is 9 for M = 3 and 12 for M = 2.

### 9.2 Guards

- **Stage 0** refuses if a t₆ raw file exists in this tree or in a sibling worktree (`osf/v47/data/*raw*`, `osf/t6/data/*raw*`, `osf/t6_*/data/*raw*`), or if a ref on origin or locally matches `^(v0\.47|t6)[-_].*(acquisition|collected|raw|scored)`. The refs `t6-prep-r2` and `t6-prereg-draft` do not match. An unreachable origin refuses. Outside a rehearsal it also refuses unless the pre-registration tag is on origin and the anchor file names its commit.
- **Stage 1** refuses before the lock, before t₆'s acquisition-locked tag is on origin, before Stage 0's output is committed at a named commit with its recorded SHA-256 and that commit is an ancestor of origin's branch head, and if its output folder is not empty. All of this is checked before any t₆ file is opened.
- **Frozen inputs.** Stage 0 first checks that its archived inputs (t₅'s raw file by SHA-256, the coded tables at their tags and v1.12's unit table and verdicts; the list is `FROZEN_INPUTS` in the config) equal the git objects at their tags, and refuses on any difference.

### 9.3 Tests

`tests/test_v1_34.py` holds 43 tests, all green, with none skipped when the archived v0.42 and v0.45 folders are given (`AIAS_V42_DIR`, `AIAS_V45_DIR`); four need those folders and skip without them. The tests cover:

1. The pins of §9.1 all match, and the config constants equal the imported ones (permutations, floor, seeds, the S2 seed 113009).
2. S1: v1.22's `retest_leg` at seed 450046 equals v0.45's component-leg statistic for the same inputs, and at seed 134003 it returns this study's seed.
3. A Google record is never read: a fixture whose `search` access raises passes through the loader untouched, and a `gemini-4-carbon` fixture, where Google still enters P and C\* and never G\*_cite, scores with zero reads.
4. The panel logic and its labels ("model changed", "one provider", "reduced panel"), and the no-panel case.
5. The five-per-category drop, the floors of §4.5 and the NOT RATED rules on hand-built fixtures; `g_from_counts` equals v1.22's `gstar` to 12 places on a synthetic world.
6. The gate of §5 over every combination of the five verdicts. Each verdict takes four values (CONFIRMED, MARGINAL, FALSIFIED, UNDETERMINED), so the table has 4⁵ = 1,024 rows, compared with an oracle written independently of the code, plus hand-written spot rows.
7. The consequence clause of §6: each returned row is found verbatim in this text, and a missing row refuses.
8. The one-provider rule of §3.6 (PASS reads MARGINAL, every other value is unchanged).
9. Stage 0's guard with a planted t₆ file, a planted v0.47 file and planted refs, and with the real refs and tree.
10. S-TwoModelPC at M = 3 reproduces v1.13's `p_t4` and `c_star_t4` on the t₄ data, to 9 places, on the brand table before the 2026-11-25 erratum (more than 300 values).
11. The lock manifest's `--check-upload` and the P6 stub's refusal.
12. The labels of §3.5 and §3.6 against the gate (the confirmation of 2026-12-12, 11:40 am CT): "model changed" leaves a PASS a PASS, and "one provider" reads MARGINAL.
13. RP1 (t₅ half) and RP2, as a code check (§9.4).

### 9.4 Parity gates

- **RP0 and the t₄ half of RP1.** On the t₄ three-provider data, through v1.22's `load_wave_real` and v1.13's `gate_statistics` at seed 113009 with no bootstrap, the four ρ_w of v1.13's S2 (cited field, search on) are reproduced to 1e-12: Presence 0.19615339478231963 and 0.31517271024981486, Consistency −0.0390199486285854 and −0.07513306359768175.
- **RP1 on the L3 counts.** Stage 0's rehearsal reproduces the L3 output file `osf/methodology/v1_34/prereg/l3/l3_archived_counts_v1_34_out.json` bit for bit (SHA-256 `25b10f172d8abf18e1efa9b22996512f83fda4d4157a158d1c2015c64d5dcae1`), and its MQ2, MQ-C and MQ5 values and its two HG1-like and HG2-like legs equal L3's (§9.6a).
- **RP2 and the t₅ half of RP1, run as a code check.** By the pre-registrant's decision of 2026-12-12, 11:40 am CT, `parity_t5_v1_34.py` reruns v1.22's own imported functions on the archived t₄ and t₅ data of the three-provider panel and compares the verdict labels with the ones v1.22 published. They reproduce v1.22's published S-Cited verdicts (HB1, HB2 and HB4 CONFIRMED, HB3 UNDETERMINED, GB PASS) and its published Stage 1 verdicts (HB1 MARGINAL, HB2 CONFIRMED, HB3 UNDETERMINED, HB4 CONFIRMED, GB MARGINAL, and the others), with 10,000 permutation draws and the published seeds, on inputs whose SHA-256 equal the published ones. The check is of the code only. This study reports no statistic from Google's grounded answers: the record `prereg/dry_run/rp_parity_t5_v1_34.json` holds verdict labels and nothing computed there enters any v1.34 verdict, sensitivity or table, which is consistent with §3.3 and with decision D2 (no three-provider S-Cited value is analysed or reported at t₅).

### 9.5 Dry run: thirteen synthetic worlds

Each world is a set of synthetic t₅ and t₆ records built in `world_v1_34.py` from its seed, run through the scorer's own loader and `evaluate`, with 10,000 permutation draws. Google's records are `GoogleRecord` objects whose `search` field raises when read. Each world had one expected verdict, written in r1 and unchanged. All thirteen match. The record is in `prereg/dry_run/` (`dry_run_v1_34.json` and one file per world).

| Seed | World | Expected GR | Got |
|---|---|---|---|
| 134101 | null: G\*_cite unrelated to P and C\*, retest ρ near 0.75 | PASS | PASS |
| 134102 | G\*_cite tied to Presence | FAIL | FAIL (HG1 FALSIFIED) |
| 134103 | G\*_cite tied to Consistency | FAIL | FAIL |
| 134104 | weak retest (ρ near 0.1) | FAIL | FAIL (HG3 FALSIFIED) |
| 134105 | retest ρ near 0.40, others separable | MARGINAL | MARGINAL |
| 134106 | fewer than 30 units rated | UNDETERMINED | UNDETERMINED |
| 134107 | MQ5 fails | UNDETERMINED | UNDETERMINED (HG1, HG2 UNDETERMINED, HG3 CONFIRMED) |
| 134108 | Gemini 4 Carbon slot: Google S1 records present and never read | PASS, zero reads | PASS, 0 reads |
| 134109 | OpenAI slot replaced by GPT-6.2 Astra (one common model, provider-slot retest) | PASS, label "model changed" | PASS, label "model changed" |
| 134110 | one provider only | MARGINAL (PASS lowered by the one-provider rule) | MARGINAL, label "one provider" (GR was PASS before the label) |
| 134111 | P6 arm run (one S1 run plus the arm) | PASS, S-P6arm differing from the primary | PASS, S-P6arm differs (59 rated units against 61 with the arm) |
| 134112 | HG4 FALSIFIED, others pass | MARGINAL | MARGINAL |
| 134113 | HG3b FALSIFIED, others pass | MARGINAL | MARGINAL |

Two readings fixed in the code, both inside r1's wording. World 134105 reads MARGINAL on HG2 as well as HG3 in the run, which the expected verdict allows. World 134111 builds "one S1 run plus the arm" as t₆'s own runs 1 and 2 whole and run 3 cut to 24 of 30 calls per model (84 answered, which clears the 90% rule), with the arm supplying the rest of run 3; a single-run reading would drop both models under the answered-90% rule.

### 9.6 Calibration batch

Eight cells (HG1's true ρ with Presence at 0, 0.15, 0.30 and 0.40, each crossed with retest ρ of 0.4 and 0.7), 400 worlds per cell, world streams `SeedSequence(134600, spawn_key=(c, w))` (seed 134600 recorded in the config and checked unused in every ref), 1,000 permutation draws per test, 44 rated units with t₅'s category composition and 38 in the overlap. Each world is built at the level of the unit map (G\*_cite at both waves) with the cell's true correlations, scored by `evaluate`, and the PASS share per cell is compared with the PASS share of §8's simulation at the same parameters, as restated at r2 from the scorer's own statistic (400 worlds per cell, `power_sim_scorer_v1_34_r2_out.json`). HG3b and HG4 are not simulated, as in §8 (PASS here means HG1 to HG3 all CONFIRMED). The tolerance of 0.10 and the restated §8 are unchanged. The record is `prereg/dry_run/calibration_v1_34.json`.

| Cell | ρ with P | retest ρ | Observed PASS share | Restated §8 share | Difference | Within 0.10 |
|---|---|---|---|---|---|---|
| 0 | 0.00 | 0.4 | 0.128 | 0.172 | −0.045 | yes |
| 1 | 0.00 | 0.7 | 0.632 | 0.640 | −0.008 | yes |
| 2 | 0.15 | 0.4 | 0.138 | 0.110 | +0.028 | yes |
| 3 | 0.15 | 0.7 | 0.570 | 0.547 | +0.022 | yes |
| 4 | 0.30 | 0.4 | 0.048 | 0.077 | −0.030 | yes |
| 5 | 0.30 | 0.7 | 0.307 | 0.320 | −0.013 | yes |
| 6 | 0.40 | 0.4 | 0.050 | 0.025 | +0.025 | yes |
| 7 | 0.40 | 0.7 | 0.200 | 0.177 | +0.023 | yes |

All eight cells are within the tolerance, so the batch does not stop the lock.

**The first batch, kept on record.** A first batch ran 40 worlds per cell (seeds 134200 + 40c + w, record `prereg/dry_run/calibration_40worlds_v1_34.json`). Against r1's Pearson figures three cells were outside 0.10; against the restated §8 seven cells were within 0.10 and cell 5 was outside (observed 0.450, restated 0.320, difference +0.130). The 40-world batch was replaced by the 400-world batch on the pre-registrant's decision of 2026-12-12, 12:02 pm CT, for one reason: with 40 worlds per cell the standard error is about 0.07, so a 0.10 tolerance over 8 cells fails by chance about three times in four. The tolerance, the restated §8 and the pass rule did not change.

### 9.6a Stage 0 rehearsal

Stage 0 ran once as a rehearsal on the archived t₅ wave (`prereg/stage0_rehearsal/`, labelled as a rehearsal in its own file; not the official Stage 0, which is a lock step run after the tag). Kept panel: Claude Fable 5.2 (Anthropic) and GPT-6 Astra (OpenAI), none dropped, 90 answered S1 category calls each. Rated units: 44 on G\*_cite (44 on `sources`, 44 on the cited text, 45 on the S-Q coding). MQ5 on G\*_cite: 0.6364 of rated units at zero, with the flat category v22, not failed. MQ-C: 78 and 84 of 90 answers carry a cited URL. The comparator panel for P and C\* is the three models of the archive. The cross-check against L3 is equal on every item, the L3 output file is reproduced bit for bit, and 21 frozen inputs were checked against their git objects. The rehearsal file's SHA-256 is `6ff567525fc66f22bc408236864014c9f6de48626f1de94efe823ab763754832`; it changes whenever a script changes, so the official Stage 0 will carry its own.

### 9.7 The P6 arm

The arm cannot be coded until t₆'s pre-registration locks, because its file names, run counts and record identifier come from that lock. `p6_arm_spec_v1_34.txt` records what the arm must do (the same provider selection and field as the primary, entry only through S-P6arm, no new seed, threshold or test), and `p6_arm_v1_34.py` is a stub that refuses to run. Stage 1 reports S-P6arm as NOT RUN until the arm's loader exists. The synthetic arm of world 134111 uses a loader of the dry run's own.

---

## §10 Stages and the order of events

1. **Lock.** The steps of §14, with Pablo's explicit go. Target the week of Mon 2027-01-11. The lock steps start no later than Thu 2027-02-11, 6 pm CT.
2. **Stage 0 (before t₆'s first call).** Run on archived data only. It produces G\*_cite at t₅ for the common panel's units and the L3 output again. Its output file, with SHA-256, is pushed and deposited before 2027-02-12 06:00 UTC.
3. **P6 arm (optional, §11).** Decided under §11's rules.
4. **t₆ collects** under its own pre-registration. This study makes no call.
5. **Stage 1.** The scorer reads t₆'s record at t₆'s acquisition-locked tag and writes the verdicts, MQ record and sensitivities to a file in this study's folder.
6. **Report.** Paper and managerial report follow the programme's usual sequence, not before Pablo's decision on §6's consequence.

**Lock slip (carried from v1.22 §9).** If the lock slips past t₆'s first call, the study does not run, and its consequence is read as UNDETERMINED. At t₆'s availability record (2027-02-11), a check confirms that this study's tag is on origin; a missing tag at that time is recorded in t₆'s own record.

---

## §11 Budget and the P6 arm

This study makes no model call of its own except the optional P6 arm. t₆'s spending is t₆'s own budget ($100 cap, pause at $80).

**Costs re-estimated (v0.45's `reestimate_t4_v0_45.estimate`, t₆ price date 2027-02-12).**

| Item | Central | High |
|---|---|---|
| P6 arm, Anthropic and OpenAI only, per run (blocks 5 / 6 / 7) | $16.37 / $17.02 / $17.72 | $38.44 each |
| P6 arm, runs 2 and 3 | $34.74 | $76.88 |
| P6 arm, all three runs | $51.11 | $115.32 (above the cap) |
| t₆ total with Gemini 4 Carbon at the measured S0 ratio (1.827 central, 1.895 high; `osf/v49/prereg/cost_carbon_r4_out.txt` at `v0.49-prereg-r1`, commit `781d72ea`) | $82.91 | $170.15 |
| t₆ total as drafted (Argon rates) | $77.62 | $161.45 |

The Carbon ratio was measured on search-off calls, and the search-on ratio is unmeasured. At central, t₆'s $80 pause falls inside search-on run 3, because the cumulative cost after block 6 is $63.36 and after block 7 is $82.91. At high, the pause falls in block 5 (cumulative $87.00 after block 5). GPT-6.2 Astra, if it replaced GPT-6 Astra, would price at 0.8 of it (USD 8 and 40 per million tokens against 10 and 50) **[VERIFY AT LOCK]**.

**The P6 arm.** Extra search-on runs of the Anthropic and OpenAI models, 180 calls at most, run after t₆ closes its window and inside its budget, give G\*_cite a second and third run for HG3b and the sensitivity S-P6arm. It has no Google calls. It runs only if t₆'s running total after block 7 is at or below $40 on the Anthropic and OpenAI lines, so that the arm's projected cost fits the cap. The arm pauses at $80 of t₆'s cumulative total and does not resume. If it pauses, HG3b is computed on whatever runs are whole, and a partial run is never used. The arm changes no primary test: HG1 to HG3 use the S1 runs of t₆'s own blocks 5 to 7.

---

## §12 Relation to other studies

- **t₆ (provisional v0.47).** Supplies all the answers here. This study makes three requests of t₆'s r2: (a) keep the search-on blocks and the record fields this study reads (`provider`, `model`, `sources`, `citations`, call time); (b) record served model IDs per call; (c) place block 4x after block 7, so that search-on run 1 stays whole if the window closes early (D6). Block order is t₆'s decision, and nothing here sets it.
- **t₆'s Grounding legs and HB45.** HB45_t4t6 and t₆'s own t₄ → t₆ Grounding leg at seed 470046 test the same retest as HG3 in a different pairing (t₄ as the first wave, where HG3 uses t₅). They are flagged for t₆'s r2, to keep one primary and one descriptive reading of the same quantity.
- **v1.25 (SDRI retest).** Outside this study's scope (§1.1).
- **AIAS 4.0.** The consequence clause (§6) and its P8 timeline.
- **v1.22 Paper B.** The instrument's earlier verdict on G\*; this study does not reopen it.

---

## §13 Limitations

1. Google's grounded answers are not analysed (§3.3). The cited-source measure rests on two providers, so a model-specific citation habit moves it more than it moved the three-provider G\*.
2. P and C\* are comparators from t₆'s panel, which may include Google's search-off answers, and the S-TwoModelPC sensitivity reports the reduced-panel reading.
3. The units are the 112 brands of the five omnibus registries. The sample is fixed and small, and the power note of §8 gives its consequence.
4. G\*_cite is nearly identical to G\* on the same two models at both archived waves (c_b equals g_b in 84 of 84 and 80 of 80 named answers), so the redesign may change the verdict little. The record says so in advance.
5. The retest interval and the model labels can differ from the plan (§4.3).
6. HG4's Coverage input is a cross-time score with 51 rated units.
7. A PASS makes G\*_cite eligible only. It does not establish validity against a behavioural outcome (construct-validity and behavioural-correlate work stays future work, as in AIAS 1.0).
8. Search tools and vendor terms change. The record is a snapshot taken at lock.
9. The redesign was chosen after the t₄ and t₅ data were seen, and the L3 values were computed at r1 before this text was fixed (§1.5). The consequence clause of §6 is what limits the use of that knowledge, and t₆ is the one wave not yet seen.

---

## §14 Lock procedure (nothing here has been done)

The lock follows v0.64-prereg-r3 §10 and §11. It starts only on Pablo's explicit go with no open item (v0.64 §11 item 3). No clause locks the study by the passing of time.

**Files that must exist and be committed before the tag:**

1. This file at its final revision, with the header changed from "r2 DRAFT" to the locked revision.
2. `scripts/score_v1_34.py` and the other files of §9.1, its tests, the dry-run record and the calibration record (§9), all passing. The lock manifest `prereg/LOCK_MANIFEST_v1_34.sha256` is written by `scripts/lock_manifest_v1_34.py`, which lists every file of `prereg/` except itself (with the dry-run and Stage 0 rehearsal records), the scripts and tests, the decision record and the files of `dependencies_v1_34.txt`, and carries one `# pinned_blob` line per pin of §9.1 and one `# frozen_input` line per archived input. `--check` rebuilds it and compares; `--check-upload DIR` refuses a folder that holds a design-notes file, a vendor-pages folder, a held-study name, a local user-folder path or a key-like string. A second tool, `scripts/write_anchor_v1_34.py`, refuses unless the tag is on origin with the same object and commit, every manifested file matches on disk and at the tag, every pinned blob matches, and no t₆ raw file exists.
3. The seed check: each seed of §3.7 absent as an integer from every ref (`git grep -I -w` with the strict pattern over all refs), recorded in the lock note.
4. `osf/methodology/v1_34/prereg/vendor_terms_v1_34.txt` (§3.3).
5. The model-slot record of §3.2 (model IDs, pages, times read).
6. `osf/methodology/v1_34/anchor/pablo_decision_grounding_redesign.json` with the dated decision of the lock and the lock-day go.
7. The anchor file `osf/methodology/v1_34/anchor/osf_anchor_v1_34.json`, written after the external deposit (below).
8. A manifest listing every file above with its SHA-256.

**Dependencies, with exact blobs.** The imported scorers and files of §9.1, v0.45's `component_leg`, `rho_pw`, `perm_p_within` and `bootstrap` at `v0.45-prereg-r1` (`f827d9d7`), the released Coverage file (§4.4), and t₆'s locked pre-registration with its commit. Each is named with its blob in the manifest, and the lock stops if a dependency's hash differs. The config names the tag `v1.34-prereg-r1`; if the locking revision takes another number (see Order below), the config's tag name changes in the same commit.

**Deposit and anchor (D9).** The study is anchored externally before t₆'s first call. The route follows the programme's deposit convention (recorded 2026-11-25, 7:31 pm CT): OSF project `ec6wh` until it turns read-only on 2027-02-19, and Zenodo for the Stage 0 and Stage 1 outputs after that (a private-draft test passed, record 24624703). One live registration is still to be confirmed on the day **[VERIFY AT LOCK]**. The deposit's content is checked against the manifest after upload, file by file, before the tag is pushed.

**Order.** Seeds checked; vendor-terms and model-slot records written; scorer, tests, dry run and calibration passed; manifest built; deposit uploaded and checked; anchor written; commit; tag `v1.34-prereg-r1` (a later revision takes the next number); push of branch and tag. No model call runs between the first step and the push.

**Timeline.** Lock in the week of Mon 2027-01-11. A second lock, the calibration pre-registration of P8 (§6), follows before 2027-02-12. The lock steps start no later than Thu 2027-02-11, 6 pm CT. If a step cannot be completed by then, §10's lock-slip rule applies.

---

## §15 Deviations

After the lock, a change to any test, band, seed, input or clause needs a new revision of this file and a new explicit go from Pablo. A change made after t₆'s first call is a deviation recorded in `DEVIATIONS.md` of this study with its date, its reason and its effect on each verdict. Nothing is restarted by the passing of time. A deviation never changes a verdict that was already computed.

---

## §16 Declarations

**Conflict of interest.** The author's employer, Samsung Electronics America, is disclosed here, and nowhere else in this document. The brand registries of the five omnibus studies carry the following relationships, conformed to the source records:

- **Headphones (v0.19).** AKG was substituted with Denon before the v0.19 pre-registration lock, because Harman International, a Samsung subsidiary, has owned AKG since 2016 [Paper B brackets the Harman dates as 2016 and 2017]. Source: v0.19 pre-registration §2.3 and Declaration; v0.19 DEVIATIONS Entry 1. A correction of 2026-11-10 to the Denon record cites the Business Wire release.
- **Automotive (v0.22).** Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands: Harman International (audio systems), Samsung SDI (battery cells) and Samsung Display (infotainment). They were characterised as non-competitive with no brand-level overlap, and no operational restriction on registry composition was imposed. Source: v0.22's locked Declarations; v0.22 DEVIATIONS Entry 0, Part B. Two supply agreements are named in the v1.22 Paper B final: the Tesla semiconductor contract (USD 16.5 billion, 2025 to 2033) and Samsung SDI's Hyundai battery supply agreement (2023).
- **Affiliated agency.** The v1.22 Paper B final names Cheil Worldwide, a Samsung affiliate, and Iris, the agency Cheil owns, with the five-brand item as it stands there. The screen is not exhaustive.

This study's sensitivity S-COI (§7) computes the gate without the brands of the related groups.

**Financial interests.** A Third System company is planned. A PASS adds a part to the measure that company would sell, and the author declares that interest. The consequence clause of §6 was fixed before t₆'s answers exist for that reason.

**Model developers.** The panel includes models from developers with which the author's employer or the research entity has relationships: Google, OpenAI and Anthropic. The relationships are those recorded in v0.64 §9 with its sources, carried unchanged. Google's models enter only as comparators for P and C\* (§3.3).

**Funding.** Self-funded.

**Ethics.** Not applicable; no human subjects.

**Vendor terms.** The Gemini API Additional Terms, section "Grounding with Google Search" (effective 2026-03-23), are the reason Google's grounded answers are not analysed (§3.3). The terms of the Anthropic and OpenAI search tools are recorded at lock (§3.3).

**AI-use statement.** *[Carried verbatim from v1.22 Paper B final at lock; the lock-day check compares the text byte for byte.]* **[VERIFY AT LOCK]**

---

## §17 Record of choices and decisions

| Date and time | Decision | Source |
|---|---|---|
| 2026-12-10, 12:03 am CT | Grounding gets one redesign study (G\*_cite, this study). PASS makes it eligible for AIAS 4.0 under a calibration pre-registration; a non-PASS result closes Grounding as a separate part; a study never run leaves the question open. | AIAS 4.0 DEVIATIONS Entry 2, commit `c7322d9c` |
| 2026-12-12, 8:03 am CT | r0 never locks by the passing of time; the lock needs an explicit go (D1). Google's grounded answers are not analysed (D2). A shortage of common models gives the provider-slot retest, labelled (D3). The lock-slip rule is kept, with the availability-record check (D4). NOT RUN closes nothing (D5). Block order is t₆'s decision, recorded as a request (D6). L9 dropped (D7). Economist article identified (D8). Deposit route per the programme's convention (D9). L3 informs only the go (D10). G\*_cite with every choice written out, and the sources-based model drop (P1). Version number v1.34 (P2). Retest t₅ → t₆ is primary; per-run reliability is downgrade only (P4). HG4's input is pinned (P5). The P6 arm is Anthropic and OpenAI only, re-estimated (P6). P3, P7 and P8 accepted. | Pablo's decisions of that date, recorded in `osf/methodology/v1_34/anchor/pablo_decision_grounding_redesign.json` |
| 2026-12-12, 8:38 am CT | "As you suggest" on the three proposals of r1. (1) If only one provider's model is common to t₅ and t₆ for HG3, run on that one, label the result, and read a PASS as MARGINAL (§3.6). (2) If the calibration pre-registration cannot lock by 2027-02-11, it locks after GR is known and says so, and GR stays unchanged (§6). (3) No three-provider S-Cited value is computed at t₅ and Google's grounded answers are not analysed (D2). | Recorded in `osf/methodology/v1_34/anchor/pablo_decision_grounding_redesign.json`, with the three consequence rows of §6 |
| 2026-12-12, 11:40 am CT | "As suggested" on L11 to L13. §8 is restated from the scorer's own statistic and the tolerance of §9.6 stays at 0.10 (L11). RP1 (t₅ half) and RP2 run as a code check on archived data, with no Google statistic reported (L12). §3.5 and §3.6 stand as coded: one common model gives the provider-slot retest labelled "model changed" with a PASS kept, and one usable provider at t₆ gives "one provider" with a PASS read as MARGINAL (L13). | Recorded in `osf/methodology/v1_34/anchor/pablo_decision_grounding_redesign.json` |
| 2026-12-12, 12:02 pm CT | "As suggested" on L11. The §9.6 calibration batch runs at 400 worlds per cell with a fresh seed (134600) recorded in the config and checked unused in every ref. The tolerance stays 0.10 and the restated §8 stays as it is. The 40-world result stays on record, because with 40 worlds per cell the standard error is about 0.07, so a 0.10 tolerance over 8 cells fails by chance about three times in four. | Recorded in `osf/methodology/v1_34/anchor/pablo_decision_grounding_redesign.json` |
| r2, this revision | The wording changes listed in §20 are reconciliations with the code, with no change of threshold, bar, seed, count, test or verdict rule. Three open points are recorded as L11 to L13 (§18). | §20 |

---

## §18 Open items (L1 to L10)

| Item | Status at r1 |
|---|---|
| L1 decisions | Recorded (§17) |
| L2 version number | v1.34. No tag or branch of that name exists locally or on origin (checked 2026-12-12; the tags run to v1.33) |
| L3 archived counts | Closed, seen (§1.5; computed by `osf/methodology/v1_34/prereg/l3/l3_archived_counts_v1_34.py`) |
| L4 scorer, tests, dry run, calibration | Closed in r2 for the scorer, the tests (42), the dry run (13 of 13) and the Stage 0 rehearsal (§9). The calibration batch is built and run, and three of its eight cells are outside the tolerance (L11) |
| L5 vendor pages and prices | Open; lock-day reads (§3.3, §11) |
| L6 HG4 input | Closed (§4.4) |
| L7 t₆'s locked text | Open; depends on t₆'s r2 and its lock; every quoted t₆ clause carries [VERIFY AT LOCK] |
| L8 declarations | Conformed to v1.22 Paper B and v0.64 §9 (§16); AI-use text checked at lock |
| L9 | Dropped (D7) |
| L11 calibration batch | Closed. §8 restated from the scorer's own statistic (§8); the batch at 400 worlds per cell has all eight cells within 0.10 (§9.6); the 40-world batch is kept on record |
| L12 RP2 and the t₅ half of RP1 | Closed. Run as a code check on archived data and equal to v1.22's published verdicts (§9.4) |
| L13 reading of decision 1 | Closed by the confirmation of 2026-12-12, 11:40 am CT: §3.5 and §3.6 stand as coded (§17) |
| L10 Economist input | Closed (§1.4) |
| Not computed | The S-Cited legs at t₅ on the three-provider set, which D2 puts out of this study. The S-TwoModelPC function is tested at M = 3 on the t₄ data (§9.3); its values for t₆ need t₆'s records |

Seeds of §3.7 were checked at r1 with `git grep -I -w` using the strict pattern; the lock repeats the check over all refs. The r2 files use the seeds of §3.7 as written in the config and add no integer.

---

## §19 What was read (repository records only)

v0.64-prereg-r3 (§9 to §11); v1.13 pre-registration, scorer and verdicts; v1.16 §8; v1.22 pre-registration, scorer, Stage 1 output and Paper B; v0.45 pre-registration, scorer and records; v0.42 records; v1.12 unit table and verdicts; v1.28's availability record; t₆'s draft r1 at `t6-prep-r2`; AIAS 4.0 pre-registration and DEVIATIONS Entry 2; the independent review of r0 and the dated decisions of 2026-12-12. No vendor page was fetched for r1.

---

## §20 Change log

- **r0** (runner; commit `3072ea12`; old path `osf/grounding_redesign_draft/prereg/PRE_REGISTRATION_grounding_redesign_DRAFT_r0.md`). First draft.
- **r1** (lane W50; commit `0cabca58`). Applies the independent review of r0 and Pablo's decisions of 2026-12-12: no automatic lock; Google excluded from analysis with the consequences of §3 and §7; Gemini 4 Argon deprecation recorded; G\*_cite with every choice written out; HG3 through `retest_leg` with a unit test; HG3b and HG4 as downgrade-only checks; HG4's input pinned; the P6 arm widened and re-costed; the power paragraph of §8; the thirteen dry-run worlds of §9.5; the lock procedure of §14; declarations conformed to §16's sources; L3 computed and declared seen. The path moved to `osf/methodology/v1_34/prereg/PRE_REGISTRATION_v1_34.md`.
- **r2** (this revision; lane W51). Builds the scorer, tests, dry run, calibration batch and Stage 0 rehearsal of §9 and closes L4 for those parts. No threshold, bar, seed, count, test, verdict rule or decision of r1 changed.
  - *Added:* §9.1 file and pin tables, §9.2 guards in detail, §9.3 test list, §9.4 parity results, §9.5 results column, §9.6 calibration table, §9.6a rehearsal values, §9.7 P6 arm; the decision of 2026-12-12, 8:38 am CT in §17; open items L11 to L13.
  - *Text changed to follow the code:* (1) §7 S-House now says what the code does, the three house-portal units left out, where r1 said house matches counted as own-site hits, which the primary already does. (2) §7 S-m now names the denominator m_b, where r1 said "m smoothing". (3) §7 S-Q now describes the typographic-quote coding with the S-Q tables on both sides, which is §2.3 choice 5 and the review's S11, where r1's row said "units at the question level". (4) §9.3 item 5 counted 3⁵ = 243 rows; verdicts take four values, so the gate test has 4⁵ = 1,024 rows. (5) §9.5 states how world 134111 builds "one S1 run plus the arm". (6) §9.1 names the HG1 to HG3 functions as v1.22's `sep_test` and `retest_leg` and adds the pins of v1.13's source-class and brand-domain files and of the v0.42 coder and scorer. (7) §14 adds the manifest, anchor and dependencies tools.
  - *Open for the pre-registrant at r2 as first written:* the calibration tolerance against §8 (L11), the t₅ three-provider parity (L12) and the reading of decision 1 (L13). The next entry settles L12 and L13 and part of L11.
- **r2 amended (2026-12-12): L11 to L13 per the pre-registrant's decisions.** (L11) §8 restated from the scorer's own statistic with 400 worlds per cell (new `power_sim_scorer_v1_34_r2.py`, old script kept); the sentence on the Pearson approximation added; r1's n = 41 figures dropped. §9.6's tolerance of 0.10 unchanged; the batch rerun against the restated §8 shows cell 5 outside by 0.130, so L11 stays open. (L12) `parity_t5_v1_34.py` added and the held-back test turned on as a code check; RP1 (t₅ half) and RP2 reproduce v1.22's published verdicts; §9.4 says no Google statistic is reported. (L13) §3.5 and §3.6 unchanged; the confirmation recorded in §17 and in the decision record; one test added. Dry run (13 of 13) and tests (43) rerun. No threshold, bar, seed, count, test or verdict rule changed.
- **r2 amended (2026-12-12, 12:02 CT): calibration batch at 400 worlds per cell.** The §9.6 batch reruns at 400 worlds per cell with the fresh seed 134600 (world streams `SeedSequence(134600, spawn_key=(c, w))`, checked unused in every ref, recorded in the config). Tolerance 0.10 and the restated §8 unchanged. All eight cells are within the tolerance. The 40-world batch stays on record in its own file and in §9.6. Decision recorded in §17 and in the decision record. L11 closed.


**Reference.** The Economist (2026, December 3). Marketers are rethinking advertising for the AI age.
