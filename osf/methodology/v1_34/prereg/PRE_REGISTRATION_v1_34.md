# AIAS Grounding redesign (study v1.34): one redesigned Grounding instrument, the cited own-site share G\*_cite, tested once on the t₆ wave

AIAS™ Measurement Program, Third System™.

**r6 DRAFT.**
Not locked.

Written as r0 on Sat 2026-12-12 (about 06:15 CT) from the pre-registrant's decision of Thu 2026-12-10, 12:03 am CT, "(a) one Grounding redesign, pre-registered and locked before t6's answers exist, tested once on t6 (PASS → AIAS 4.0; anything else closes Grounding beside Presence)". The same decision is recorded in AIAS 4.0 DEVIATIONS Entry 2 (commit `c7322d9c`, branch `aias-4.0-gb-notes`): "Grounding gets one redesign, pre-registered and locked before the t6 wave's answers exist and tested once on t6; a PASS makes it AIAS 4.0, anything else closes Grounding. That redesign will have its own pre-registration; this one stays locked and unrun." This file is that pre-registration. Revised to r1 on Sat 2026-12-12 by applying the independent review of r0 (4 blocking items, 16 to fix before the lock, 13 nits) and the pre-registrant's decisions on it of 2026-12-12, 08:03 CT (§17), and by closing, from archived data and the locked functions, the open items of r0 that need no collection (§18).

Revised to r2 on Sat 2026-12-12 by building the scorer, its tests, the dry run, the calibration batch and a rehearsal of Stage 0 from §9, and by reconciling §7, §9, §14 and §18 with that code (§20 lists each change). The code follows r1 in every threshold, bar, seed, count, test and decision. Amended the same day after the pre-registrant's decisions of 11:40 am CT on L11 to L13: §8 is restated from the scorer's own statistic, the code check of RP1 and RP2 on archived t₅ data runs, and §3.5 and §3.6 stand as coded (§17, §20). The calibration batch then runs at 400 worlds per cell by the decision of 12:02 pm CT, and all eight cells fall within the tolerance (§9.6).

Amended within r3 on Sat 2026-12-12 at 4:42 pm CT (§20, last r3 entry). Revised to r3 on Sat 2026-12-12 by applying the independent lock-gate review of r2 on the pre-registrant's go of 2:01 pm CT ("Ok", §17) and t₆'s decision R2-D of 1:59 pm CT (t₆ collects no Google search-on call). The scorer now computes P and C\* itself from t₆'s coded tables (§2.3, §9.2); the P6 arm is restored as a contributor to G\*_cite, which r1 had turned into a descriptive without a recorded decision (§9.7, §11, §20); the lock order, the Stage 1 guards, the Stage 0 and Stage 1 slip rules, the declarations of §16 and the status text are reconciled; and Stage 0 and Stage 1 each write a per-unit table. No threshold, bar, band, seed, count, test or verdict rule changed beyond what §20 lists.

Revised to r4 on Sun 2026-12-13 by applying the independent final check of r3 (5 blocking items, 11 to fix before the lock, 9 nits) and the pre-registrant's four decisions of that day (§17, §20; `CHANGES_r3_r4.md` lists every item). The P6 arm's trigger is now one wording in §9.7, §11 and the spec and covers t₆'s projection pause, its budget stops, a guard stop of one model and the close of its window; the arm's own $80 approval is recorded in advance; the lock-slip rule keys to t₆'s first call and lets t₆'s start-of-collection check decide; Stage 1 pins t₆'s scored tag in place of a commit; the S0 comparators leave out t₆'s block 4x arms; the corrected v0.19 record is carried into §16; a descriptive like-for-like retest of G\* (seed 134007) is added; and the lock order is stated: t₆, then this study, then the AIAS 4.0 calibration. No threshold, bar, band, test, verdict rule or consequence clause changed.

Revised to r5 on Sun 2026-12-13 by applying the independent re-check of r4 (1 blocking item, 1 item to fix before the lock, 8 nits; `CHANGES_r4_r5.md` lists every item). The P6 arm's coded tables are now checked at their own tag, `v1.34-p6-coding-locked`, and its raw file at `v1.34-p6-acquisition-locked`; the lock-slip reading takes the last successful entry of t₆'s start-of-collection check before t₆'s first call, with the anchor's time as the fallback and the check read at t₆'s acquisition-locked tag or else at its scored tag. No threshold, bar, band, test, verdict rule or consequence clause changed.

Revised to r6 on Sun 2026-12-13 by applying the independent re-check of r5 (4 nits; `CHANGES_r5_r6.md` lists each). The lock-day check now names the line it refuses on, §14 item 1 no longer repeats the header's status word, and two wording and reference slips are fixed. No threshold, bar, band, test, verdict rule or consequence clause changed, and the scorer and every committed record are unchanged.

No revision locks by itself. r6 locks only on the pre-registrant's explicit go with no open item (§14, §17), as v0.64's lock did. No clause of this text starts a lock after an interval. No t₆ answer exists (t₆'s first call is not before Fri 2027-02-12 06:00 UTC; t₆ r5, branch `t6-prep-r2`, commit `52cd05fd`, not locked). No model was called for any revision, nothing was spent, and nothing was tagged, deposited or published. The archived-data computations of §1.5 and §8 cost $0 and used no network.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

**Study:** One redesigned Grounding instrument, G\*_cite, scored once on t₆. G\*_cite is v1.13's own-site share G\* computed on the sources an answer cites in place of the sources the search tool retrieved, on the Anthropic and OpenAI models' search-on answers only (§2, §3). It is tested against the bars of v1.13 (separable from Presence and from Consistency) and v1.22's retest bands (stable from t₅ to t₆), with per-run reliability and separability from Coverage as downgrade-only checks (§4).
**Design:** no collection of its own. The data are t₆'s search-on category answers (blocks 5 to 7, Anthropic and OpenAI models), t₅'s archived answers as the retest's first wave, and the released Coverage score. One contingent collection, the P6 arm (§11), sends the search-on block 5 to 7 calls that t₆ left unsent for one of the reasons listed in §11 (its projection pause, its budget stops, a guard stop of one model, or the close of its window), on Anthropic and OpenAI models only. Its answers enter G\*_cite for HG1 to HG3b.
**What it measures:** whether a brand's own website appears among the sources that a search-on answer cites for the brand, and whether that share carries information beyond Presence and Consistency and holds over about ten weeks.
**What it cannot measure** (§13): Google's grounded answers (excluded under the vendor's terms; this study parses no Google search-on record, and t₆ collects none, §3.3), what a user sees in a chat interface, and the causes of a brand's own-site citation.
**Budget:** own paid model calls none ($0). Contingent P6 arm: at most 180 calls (two providers, 30 questions, three runs), about $35.02 central and $80.01 high for runs 2 and 3 and $53.58 central and $120.02 high for all three runs, on t₅'s recorded usage at t₆'s prices (t₆ r5's estimate, §11); the arm has its own cap of $100, records its approval of its own $80 line before its first call, as t₆ does (decision P4), keeps its $100 stop, and runs after t₆'s window closes.
**Programme position:** the one Grounding redesign that the decision of 2026-12-10 allows, after Paper A (v1.13, MARGINAL) and Paper B (v1.22, GB MARGINAL).
**Protocol version:** v1.13's locked scorer and frozen files, v1.22's locked scorer functions, v0.45's retest statistic, all imported by hash (§2.2).
**Lock target:** git tag `v1.34-prereg-rN` (N = the revision that locks) on branch `grounding-redesign-prereg`, pushed to `origin`, with a registration and an anchor file (§14). Target the week of Mon 2027-01-11, after t₆'s lock. The lock steps start no later than Thu 2027-02-11, 6 pm CT. Lock order: t₆, then this study, then the AIAS 4.0 calibration.
**Pre-registrant:** Pablo Ulpiano González Castro
**Version number:** v1.34, subject to the Full study list (checked 2026-12-12 in the repository and on `origin`: tags run to `v1.33-*`, none exists for v1.34, and no branch or folder `osf/methodology/v1_34` existed before this branch; drafts already hold v1.31, v1.27, v1.24 and v1.23).
**Collection window:** none of its own. t₆'s window is Fri 2027-02-12 06:00 UTC to 2027-02-15 05:59:59 UTC (t₆ r5 header and §4.6). The P6 arm, if used, runs after it closes (§11).

---

## §0 Plain summary

Grounding's score G\* is the share of a brand's search-on AI answers whose retrieved sources include the brand's own website (v1.13). At t₅ it passed every gate condition except one: its link with search-on Presence sat just above the 0.30 bar, at 0.322 (0.307 at t₄). At t₄ the search-off leg (0.395) was also above the bar, and per-run reliability was UNDETERMINED. Under the locked rule that reads MARGINAL, and the AIAS 4.0 calibration was recorded as not run.

This study changes one thing, which sources count. G\*_cite counts only the pages an answer cites to the reader, where G\* counted every page the search tool brought back. It is computed on the Anthropic and OpenAI models' answers only. The Gemini API Additional Terms, section "Grounding with Google Search" (effective 2026-03-23), say that developers won't analyse Grounded Results or collect Links by automated means, so Google's grounded answers are not analysed here (§3.3). This study parses no Google search-on record, and t₆ collects none.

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
| Status | r6 DRAFT. Not locked (§14) |
| Decision record | The pre-registrant, Thu 2026-12-10, 12:03 am CT; AIAS 4.0 DEVIATIONS Entry 2 (`c7322d9c`); anchor file `osf/methodology/v1_34/anchor/pablo_decision_grounding_redesign.json`; decisions of 2026-12-12 and 2026-12-13 in §17 |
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

Brands already act on what AI answers draw on. The Economist (2026, December 3) reports that attention is moving from search-engine optimisation to what the trade calls generative-engine optimisation, where brands try to persuade chatbots to recommend their products. It describes a beauty company that hired a start-up to see and improve how leading models perceive its brands. The article quotes David Tiltman of the World Advertising Research Centre. It has "The models are looking for signals of trust and authority", and it reads the consequence as more effort on material that independent reviewers and online forums pick up.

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

At t₄ and t₅ the S1 comparators behind the HG1-type and HG2-type legs, and the S1 columns of Stage 0's per-unit table, are read from v0.42's and v1.22's brand tables, which those studies built from all three models' search-on answers, Google's included. This study parses no Google record; those values are archived, seen and enter no verdict. At t₆ the S1 comparators rest on the Anthropic and OpenAI models only (§2.3, choice 4).

Two readings matter for the design. First, the number of answers per brand is the same under both sets: c_b equals g_b for every unit with named answers at both waves, because every answer that carried a source also carried a citation for these two providers (answers with a source and with a citation: 75 and 86 at t₄, 78 and 84 at t₅). G\*_cite and G\* count the same answers and differ only in which domains count. Second, the per-run test had no qualifying run pair at either wave, so its UNDETERMINED history is likely to repeat.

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
2. **Panel and served IDs.** The panel is defined from t₆'s answered S1 Phase B records, the way v1.22 Stage 2 defines t₆'s panel (`load_wave_real(panel="from_records")`), restricted to the records whose provider is Anthropic or OpenAI, before any source field is parsed. Each model is selected by the ID it was requested under, and a served ID is accepted when it equals the requested ID or its dated snapshot (v1.13 N1). A replacement model under t₆'s replacement rule is handled by the slot rule of §3.2 (the model that answered at least 81 of its 90 calls, else both pooled under the slot).
3. **Seeds and draws.** One seed per test (§3.7), 10,000 permutation draws, and v1.13's report-only bootstrap (2,000 draws, its fixed seed 113008) for separability intervals. The retest uses v0.45's statistic with 10,000 permutation and 10,000 bootstrap draws under this study's HG3 seed. S2 ran with seed 113009 and no bootstrap, and S-Cited with v1.22's seeds; those runs are not reproduced here.
4. **Comparators at t₆ (P and C\*).** The scorer computes P and C\* from t₆'s coded tables, with v0.42's `pi_hat` and `phi_panel` (the functions behind v1.13's `p_t4` and `c_star_t4`; bytes pinned at `v0.42-prereg-r1`): P = 100 (C_P/M + 2π̂)/3, where C_P/M is the recognised share over the search-off Phase A answers of the condition's M models, and C\* = 100 (1 − φ/φ_max) with φ_max = F·M/(M − 1) and F = 6 (9 for M = 3, 12 for M = 2). C\* is 100 where v0.42's partition is saturated and is rated only with at least 6 mentions. The S0 comparators use t₆'s three series slots (Claude Fable 5.2, GPT-6 Astra and the model in Google's slot, Gemini 4 Carbon), the models with an answered search-off Phase A record, Google's included, because a search-off answer is not a grounded result. The models of t₆'s block 4x (GPT-6.3 Astra and Claude Opus 5.5, asked search-off on the category questions only) enter neither P nor C\*, since they enter no common panel in t₆ (t₆ r5 §2.1). The S1 comparators use the Anthropic and OpenAI models only, because this study parses no Google search-on record and t₆ collects none (t₆'s decision R2-D, 2026-12-12, 1:59 pm CT), and every result carries the label "reduced panel". On t₄ the computed π̂, φ and partition columns equal `v42_brand_table.csv` exactly, and on t₅ they equal `t5_brand_table_v1_22.csv` (tests, §9.3). A missing input, or fewer than 30 units rated on G\*_cite with a finite comparator in any condition, is a schema failure and no result (§9.2). S-TwoModelPC (§7) gives P and C\* on the same two models for both conditions.
5. **Coding.** The locked coder with its straight-apostrophe matching is primary on both waves, as in v1.13 and v1.22 and as t₆ r5 §5.1 fixes. The typographic-quote variant (S-Q; v0.45 DEVIATIONS Entry 2) is a sensitivity, with names and comparators mapped on both sides from the S-Q tables of t₅ and t₆ (§7).
6. **Answer set.** Answered S1 Phase B answers (30 category questions, three runs) of the panel models, de-duplicated by v1.13's `dedupe_calls`.
7. **Unit floors and the category rule.** Each test states whether units are counted after v1.22's five-units-per-category drop (v1.22 DEVIATIONS Entry 4); §4.5 lists them.
8. **Text URLs.** URLs written in the answer text do not join the cited set in the primary. Sensitivity S-Text uses text URLs only where the answer's cited list is empty (§7).
9. **Google, written out** (consequences of the decision of 2026-12-12; §3.3):
    - P and C\* follow t₆'s locked definitions on t₆'s panel, and Google's search-off answers are not grounded results (choice 4).
    - Sensitivity S-TwoModelPC computes P and C\* on the same two models (§7).
    - MQ4 and the Google-slot parts of §3.4 apply only where Google still enters, which is P and C\* through t₆'s panel. MQ4 reads a source field and therefore has nothing to read there.
    - The P6 arm has no Google calls (§11).
    - This study parses no Google search-on record, and t₆ collects none (§3.3).
    - A vendor-terms record for the Anthropic and OpenAI web-search tools is a lock condition (§3.3, §14).

### 2.4 Why this is the one design, and what was not taken

- **Construct.** Grounding asks what an answer rests on. The cited set is what the answer shows the reader as its basis. The retrieved set mixes that with results the answer did not use, and its content differs by provider's tool (§1.5). G\*_cite therefore reads a narrower, answer-level quantity and needs a new name, because it is a new estimand and a PASS says nothing about G\*.
- **No new free setting.** Field, floor, classes, D_b, statistics and bands are all locked in v1.13. The field was pre-registered, as S2, before t₄'s answers existed. The choices of §2.3 fix what that pre-registration left to the code.
- **Not taken.** A Presence-residualised G\* (separable from Presence by construction, so the gate would test nothing). Dropping a category (the t₅ sensitivities that passed left out skincare or spirits, a selection made after seeing them). Another rating floor (floor 3 FAILED at t₄; floor 10 left every gate test UNDETERMINED at both waves). v1.18's per-pair cited shares (K is almost all zeros, §1.5, which MQ5 would flag). None is run as a second primary.
- **Known risks, stated now.** On t₄, G\*_cite's search-off leg is 0.322, above the bar, so it can fail the gate on that leg (§1.5). It rests on two providers. Its MQ5 margin is thin: 0.636 of rated units sit at zero at t₅ against a 0.80 limit. HG4's input has 30 or fewer overlapping units, so HG4 may read UNDETERMINED, and its t₅ value of −0.389 shows it could read FALSIFIED (§4.4).

---

## §3 Data, sample, models and vendor terms

### 3.1 Data: t₆ answers only (collected after this lock)

- **Confirmatory data.** t₆'s raw record at its acquisition-locked tag, and its coded tables at its scored tag (both tag names are pinned in the config in the locking commit, §14 item 8), under t₆'s own pre-registration (provisional v0.47; r5 on branch `t6-prep-r2`, commit `52cd05fd`, not locked). Every gate statistic uses t₆'s answers. The other inputs are the archived t₅ wave as the first wave of the retest (HG3) and the released Coverage score (HG4).
- **What t₆ collects (as t₆ r5 §4.2 and §4.6 fix it; [VERIFY AT LOCK] against t₆'s locked text).** Window from Fri 2027-02-12 06:00 UTC, every call within 72 hours, no new request after 2027-02-15 05:59:59 UTC. Blocks 5 to 7 are Phase B (30 category questions) with search on (S1), runs 1 to 3, on the Anthropic and OpenAI models of the series panel, 180 calls, all of which enter G\*_cite. The probe file is a byte copy of t₄'s and t₅'s (SHA-256 `7aa246ee1b28a9bf4f55b8a5c124f099a75bb4ca029c0e42bf2ba1459c6323aa`). Search-off blocks 1 to 4 give P_S0 and C\*_S0 at t₆, and the search-on blocks 5 to 7 give P_S1 and C\*_S1 (recognition comes from the search-off Phase A answers in every condition, v1.13 `p_t4`). t₆ collects no Google search-on call (decision R2-D, 2026-12-12, 1:59 pm CT). The extra arms (block 4x) are search-off only and enter neither G\*_cite nor P and C\* (P7, §17; §2.3, choice 4).
- **Units.** The 112 brand units of the five omnibus registries (v0.19 headphones, v0.20 skincare, v0.21 cosmetics, v0.22 automotive, v0.23 spirits), as v1.13 and v1.22. No new brand selection. The five defunct automotive brands have no D_b and are never rated.
- **Retest's first wave.** G\*_cite,t₅ per unit, computed at Stage 0 (§10) by the same imported functions from t₅'s raw record at tag `v0.45-acquisition-locked` (commit `f8c1c76b`) and its coded tables at tag `v0.45-scoring-locked`, on the two providers' answers. The L3 values of §1.5 are the seen version of this computation; Stage 0 must reproduce them (gate RP1).
- **Coverage.** The score of §4.4, as released.

### 3.2 Panel

The panel is the Anthropic and OpenAI models found in t₆'s answered S1 Phase B records, one model per provider slot, under t₆'s locked panel and replacement rule (v0.45 §4.3, carried by t₆). Records of any other provider are never selected, parsed or scored by this study.

| Provider slot | Model in t₆'s S1 panel as t₆ r5 fixes it | Read at lock |
|---|---|---|
| Anthropic | Claude Fable 5.2, `claude-fable-5-2` | **[VERIFY AT LOCK]**: ID, page, time read and quoted status, from Anthropic's models overview and deprecations pages |
| OpenAI | GPT-6 Astra, `gpt-6-astra` (off OpenAI's models page since 2026-11-30, with its page, price and API ID still in place; if OpenAI retires it, t₆ puts GPT-6.3 Astra, `gpt-6.3-astra`, in OpenAI's slot, in its locking revision before t₆'s lock or by a new locked revision and tag before 2027-02-12 after it, t₆ r5 §4.3; t₆ asks one model per slot for the whole window, so HG3 then runs as the provider-slot retest labelled "model changed", §3.5) | **[VERIFY AT LOCK]**: ID, page, time read and quoted status, from OpenAI's models, changelog and deprecations pages |

At lock the record also says whether a newer generally available flagship exists that t₆ does not collect with search on. That is a limitation, and no substitution is made. t₅'s models were `claude-fable-5-2` and `gpt-6-astra`, both kept by MQ2 (shares 0.867 and 0.933).

**Two models in one slot.** A safeguard only: t₆ r5 asks one model ID per slot for the whole window and replaces none inside it (t₆ r5 §1.2 item 1), so this rule is not expected to fire. If t₆'s window serves two models of one provider (a replacement), the one that answered at least 81 of the slot's 90 calls is used. If both or neither did, their answers are pooled under the slot and every result carries the label "model changed".

### 3.3 Google, and the vendor terms of the search tools

Google's search-on answers are not analysed in this study, because the Gemini API Additional Terms, section "Grounding with Google Search" (effective 2026-03-23), say that developers won't analyse Grounded Results or collect Links by automated means. The study makes no legal reading of that sentence. It applies to G\*_cite on t₆ and on t₅ (Stage 0), and the scorer selects records by provider before it reads any other field. This study parses no Google search-on record, and t₆ collects none (t₆'s decision R2-D, 2026-12-12, 1:59 pm CT). Earlier waves and earlier deposits are left as they are.

A vendor-terms record, `osf/methodology/v1_34/prereg/vendor_terms_v1_34.txt`, is a lock condition, as v0.64's was (v0.64 §4.7 and §9). For each page it lists the URL, the time read, the HTTP status, the byte count and the SHA-256, and the clauses relied on. The pages are the Gemini API Additional Terms (the reason for the exclusion), Anthropic's web-search tool page and OpenAI's web-search guide with the terms that govern its search tool. For the review of r0, read on 2026-12-12, the Anthropic and OpenAI pages set display rules for citations shown to end users. The lock-day record repeats that reading, and the raw page copies stay in a private folder and are not redistributed.

### 3.4 Gemini 4 Argon is deprecated (what the Google slot means for t₆)

Google's deprecations page (https://aistudio.google.com/docs/deprecations, table "Gemini 4 models") lists `gemini-4-argon` with release date October 13, 2026, shutdown date December 15, 2026 and recommended replacement `gemini-4-carbon`: "API requests to `gemini-4-argon` will automatically route to `gemini-4-carbon` at Gemini 4 Carbon rates" (changelog entry of December 1, 2026). v1.28's availability record, read 2026-12-06 06:07:43 UTC, quotes these pages (`osf/methodology/v1_28/data/availability_v1_28.json`, branch `v1.28-paper`, commit `a57eb3c3`; v1.28 DEVIATIONS Entry 1 gives the dates). t₆'s window opens 2027-02-12, after Argon's shutdown, so t₆ r5 puts Gemini 4 Carbon (`gemini-4-carbon`) in Google's slot and asks it search-off only (t₆ r5 §4.3, decision R2-D).

What this means here:

- G\*_cite never reads a Google record, so the change of model ID leaves the instrument as defined. The v1.13 functions that hard-code the series panel (`select_calls`, `p_t4`, `c_star_t4` and `mq4_google`, which name `gemini-4-argon`) are not used on Google's S1 records. The scorer's P and C\* step takes the panel from t₆'s records, and a unit test uses a `gemini-4-carbon` fixture (§9.3).
- P and C\*, which enter HG1 and HG2 as comparators, are computed from t₆'s coded tables on the models of §2.3, choice 4 (S0 on the models with a search-off Phase A answer, the three series slots, S1 on the Anthropic and OpenAI models).
- HG3's common panel loses nothing from Google, which is out. The OpenAI slot is the one at risk (§3.5).
- Costs are re-estimated for Carbon where Google still enters (§11): t₆'s own total, because the P6 arm has no Google calls.

### 3.5 HG3's panel: common models, and the provider-slot fallback

HG3 compares G\*_cite at t₅ and t₆ on the **common panel**: the models whose IDs are in both waves' kept panels (§3.2). With two common models, HG3 runs as written in §4.3 with no label. With fewer than two, HG3 runs as the **provider-slot retest** labelled "model changed": G\*_cite,t₅ on t₅'s panel against G\*_cite,t₆ on t₆'s panel, each provider slot filled by whichever model that wave served (v1.22 HB45's rule: a t₆ model outside the series panel is used as t₆ collects it and every verdict carries the label). A shortage of common models for a vendor reason alone never produces NOT MEASURED. A label is a reporting label and changes no band. The "model changed" label is added only when a slot's model differs between the waves.

### 3.6 Exclusions (all fixed now)

- Unanswered calls; a model dropped by §2.3, choice 1. If one provider slot has no model left, the tests run on the remaining provider and are labelled "one provider", and a GR of PASS is then reported as MARGINAL with that label (drafted default; §17). If both slots are empty, every test is UNDETERMINED.
- **MQ-C** (v1.13 MQ2 applied to `citations`): per model, the share of answered S1 category answers with at least one cited URL. Below 0.25 flags "citations rarely used". It drops no model.
- Units without a D_b are never rated. Units with c_b below 6 are NOT RATED. Cited entries without a URL are `unresolved` (v1.13 clarification (k)) and do not count toward c_b.
- **MQ5** (v1.13 §4, imported: more than 80% of rated units at G\*_cite = 0, or three or more categories carrying at most one distinct value) makes HG1 and HG2 UNDETERMINED. At t₅, 0.636 of the rated units sat at zero (§1.5), so the margin to the limit is about 0.16.

### 3.7 Seeds

One seed per test, fixed at r1. The seed check reads: the integer is not used as a seed or constant in the code, configuration or seed records of another ref, and coincidences in data files are listed (§18):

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
| Calibration batch, world w of cell c (400 worlds per cell, r2 amended at 12:02 pm CT) | `SeedSequence(134600, spawn_key=(c, w))`, c = 0 to 7 and w = 0 to 399; 134600 passed the seed check |
| First calibration batch (40 worlds per cell, kept on record, §9.6) | 134200 + 40c + w, c = 0 to 7 and w = 0 to 39 |
| t₄ → t₆ retest of G\*_cite (descriptive, §4.3) | 134006 |
| t₄ → t₆ retest of G\* on `sources` (descriptive, §4.3; decision of 2026-12-13) | 134007 |
| Reserved, unused | 134008 to 134009 |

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
- **Interval.** About 71 days is a planning figure (t₅'s first window day, 2026-12-03, to 2027-02-12). Stage 0 records the median S1 call time of t₅ (and of t₄), Stage 1 records t₆'s, and Stage 1 prints both intervals in days, as t₆'s MC_Gap does. v1.25 DEVIATIONS Entry 3 shows how a stated interval can drift from the record.
- **Reported beside it, no verdict.** Two descriptive retests from t₄ to t₆, with t₄'s values frozen at Stage 0, on the panel of §3.5. (i) G\*_cite, at reserved seed 134006. (ii) G\* on the retrieved sources (`sources`), at reserved seed 134007, with t₄'s `sources` counts frozen at Stage 0 beside the cited ones (decision of 2026-12-13). The second is the like-for-like two-model retest of G\* that t₆ asks of this study (t₆ r5 §2.7, decision D5), and G\*_cite's retest is not its answer. t₄'s frozen values are already computed on Claude Fable 5.2 and GPT-6 Astra, the two models of t₆'s kept panel, so with those two models at t₆ each is a like-for-like two-model retest, and the output says so (`like_for_like_two_model`). v1.22's carried Grounding verdict compares G\* on three models at t₄ with two at t₆; these retests do not. When a slot changed, a retest carries the label "model changed" and then reads as a plain descriptive retest. Neither has a verdict, and neither enters a gate, a sensitivity or the consequence of §6. The L3 value of the t₄ → t₅ retest of G\*_cite is 0.632 on 38 units (§1.5).

### 4.3b HG3b_Run_Reliability_t6: SECONDARY (downgrade only)

v1.13's H3 per-run reliability on t₆'s cited answers: per-run maps with the floor c_{b,r} of at least 3, the run pairs with at least 30 units after the five-units drop, rel3 by Spearman-Brown, a joint one-sided permutation p (10,000 draws, seed 134005), and v1.13's `reliability_verdict` (CONFIRMED if rel3 is at least 0.50 and p is below 0.05; FALSIFIED if rel3 is below 0.30; UNDETERMINED below two qualifying pairs; MARGINAL otherwise). It is a downgrade-only check: a FALSIFIED result turns a PASS into MARGINAL, and every other result changes nothing. Paper B's reading of per-run reliability (a FALSIFIED per-run test blocks a PASS) is therefore kept and not relaxed after seeing data. Neither wave reached a qualifying pair on the two-provider cited set (§1.5), so UNDETERMINED is the likely result.

### 4.4 HG4_Sep_Coverage: SECONDARY (downgrade only)

- **Input, fixed now.** The Coverage score that v1.13's H6 read: column `cov_star_N3` (N3, S0; its own floor and rated set) of `osf/methodology/v1_12/v112_unit_table.csv` at commit `711d2007aefa4cbc6925037f4312ddfaed1dd0f2` (branch `v1.12`), SHA-256 `06b7875042ee5f5c17676cab604a9d58ffd1a15102f1edc5d5f075bfd16e97b0`, with `v112_verdicts.json` beside it (SHA-256 `0c70bde10c7cbd79209f791e1447e8508d7bae66d911dae3bb12808ffa87c992`). It is read by v1.13's `read_v112_cov`, which refuses a file whose scorer is not `score_v1_12.py` at tag `v1.12-prereg-r1` (commit `49efc473a63f415b9ae3eaa86811ca62fd81b91a`; scorer SHA-256 `f7689898fdc68715f207ffc0c1e335a0264aefcce0b2836d1fd5e79624709d20`) or whose parity gate P1 did not pass. It has 51 rated units of 112. AIAS 3.0's released profile (`osf/aias_3_0/outputs/aias_3_0_profile.csv` at `aias-3-0-data-locked`, commit `9b1bd3b4`, SHA-256 `4dfbc915a229ef3a43313577dd111999c28252385d8db50e2f849e09d7fb77af`, column `Cov_star`) carries the same measure for the released part and is not read here.
- **H6's value, seen.** v1.13's H6 on G\* at t₄: ρ_w −0.304, 33 units, p 0.164, MARGINAL (`stage_C2`, v1.13 verdicts).
- **Statistic.** ρ_w(G\*_cite,t₆, Cov\*), two-sided permutation (seed 134004), after the five-units drop. Bands of v1.13 H4 to H6: CONFIRMED |ρ_w| at most 0.30; FALSIFIED |ρ_w| of 0.50 or more; MARGINAL otherwise; UNDETERMINED below 30 units, and UNDETERMINED when MQ5 fails. The leg is cross-time, because Coverage comes from its own collection, and is labelled so.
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

v1.13 §4's MQ1 to MQ8 on t₆, applied to the cited set where they read a source field: MQ1 parser on every answered Anthropic and OpenAI S1 record; MQ2 on `sources` for the drop and MQ-C on `citations` for the flag; MQ3 class coverage (label only); MQ5 as in §3.6; MQ8 citations against sources (reported). MQ4 has no input (§3.4). Added: **MQ-S** served model IDs at t₆ compared with the IDs Stage 0 recorded for t₅, per provider (t₆'s MC_Served carried); **MQ-R** units rated by G\*_cite against G\* on the same two models at t₆ (reported).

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

## §6 Consequence clause (fixed now; the pre-registrant's decision of Thu 2026-12-10, 12:03 am CT, and of 2026-12-12 on D5)

| GR | What follows |
|---|---|
| **PASS** | G\*_cite becomes eligible for AIAS 4.0 under its calibration pre-registration. That calibration runs under a new AIAS 4.0 calibration pre-registration (P8): the locked `aias-4-0-prereg-r1` stays unrun and reads only v1.22's GB, per its Entry 2. Before any calibration that combines Grounding with another part, that part's separability from the frozen G\*_cite values is computed on the same units under the single-estimate bands. A FALSIFIED result there turns the PASS into FAIL and the next row applies (as v1.16 §8). A Grounding Paper B on G\*_cite may be pre-registered later. |
| **FAIL, MARGINAL or UNDETERMINED** | Grounding is closed as a separate AIAS part. It is reported beside Presence (P3), G\* and G\*_cite remain available as descriptions, and there is no further Grounding redesign: no new Grounding statistic, no re-run of this study with other settings, and no sensitivity, secondary result or later wave that turns this verdict into a PASS. The result is published with the prominence of a pass (v1.16 §8 wording). |
| **NOT RUN** (t₆ never collected) | Nothing closes. The study records NOT RUN with the date, and the pre-registrant decides what follows. Every verdict already computed on t₆ binds. |

UNDETERMINED closes Grounding in the same way as FAIL: a floor shortfall at t₆ is a result.

**The calibration pre-registration of P8.** A PASS needs a second lock, the AIAS 4.0 calibration pre-registration, before t₆'s answers exist, so the second lock must also land before 2027-02-12 06:00 UTC, which adds one lock to the January work. If it cannot be locked by Thu 2027-02-11, 6 pm CT, the fallback is the following. This study runs as locked, GR is unchanged, and the calibration pre-registration locks after GR is known and says so in its header. The calibration then knows GR, which is its input in any case, and it cannot be tuned to its own outcome.

---

## §7 Sensitivities (descriptive; none changes GR)

| ID | What it computes |
|---|---|
| S-Sources | HG1 to HG3 with G\* on `sources` for the same two models (the v1.13 and v1.22 instrument), to show what the cited set changes |
| S-COI | HG1 to HG3 leaving out v1.22's six units (Denon and the five agency-tie brands of §16), to show the result without the declared relationships |
| S-House | HG1 to HG3 with the three house-portal units left out (v1.13's `HOUSE_PORTAL_UNITS`, v1.22's S-House rule). The primary already counts house-domain matches as own-site hits, so the sensitivity removes the units where that rule bites |
| S-Floor3, S-Floor10 | the floor c_b at 3 and at 10 instead of 6 |
| S-m | G\*_cite with the denominator m_b (answers that name the brand) in place of c_b (answers whose cited set resolves for the brand), v1.22's S-m rule |
| S-TwoModelPC | P and C\* recomputed on the same two models as G\*_cite. v1.13's constants (C_STAR_DIVISOR = 9.0 and C_P/3, which assume three models) are rescaled to two models, and the result carries the label "reduced panel". Needed because P and C\* follow t₆'s locked definitions on t₆'s panel, which may hold Google's search-off answers (§2.3, choice 4) |
| S-Uncentred | HG1, HG2, HG3 and HG3b on raw ρ, without centring. Its HG3 reading is a band with no p-value and is not listed as a verdict change |
| S-LOCO | HG1 and HG2 leaving each category out in turn |
| S-Text | G\*_cite on the cited text of the answer instead of the URL list (N4), only where the URL field is empty; report only |
| S-P6arm | HG1 to HG3b without the P6 arm's answers, t₆'s own runs only (§11). Absent if the arm did not run |
| S-Q | HG1 and HG2 with the brand names coded from the answer text with typographic quotes (§2.3, choice 5), the names and the comparators P and C\* both taken from the S-Q tables on both sides of the unit join (S11). The categories are mapped on both sides. Not computed when the P6 arm ran, because the arm's answers carry no S-Q coding. **[VERIFY AT LOCK]** name the path where t₆'s `quotes_v0_47.py` writes its S-Q tables |

---

## §8 Power of GR (what the planned sample can and cannot show)

The sample is fixed by the archive: 44 units rated on G\*_cite at t₅ and 38 rated at both t₄ and t₅, so t₆ is expected to give about 41 to 44 rated units and about 38 in the retest. The calculation is synthetic and uses no study data. It was restated at r2 (amended 2026-12-12) with the study's own scoring functions: `osf/methodology/v1_34/prereg/power_note/power_sim_scorer_v1_34_r2.py`, 400 worlds per cell, 1,000 permutation draws, 44 rated units with t₅'s category composition and 38 in the overlap, streams spawned from the registered seed 134080. Each world goes through the scorer's `evaluate`, so HG1 to HG3 are v0.42's within-category centred rank correlation ρ_w with permutation p-values, as they will be scored. The first form of the simulation (`joint_pass_sim_v1_34.py`, kept beside it for lineage) used Pearson correlations. The r1 figures came from that Pearson approximation, which overstated the power of the rank statistic.

With a true retest ρ of 0.76, the probability of GR = PASS is 0.70, 0.73, 0.57 and 0.37 when the true ρ with Presence is 0, 0.10, 0.20 and 0.30. With a true retest ρ of 0.60 the figures are 0.48, 0.46, 0.40 and 0.21. Each figure carries a Monte Carlo standard error of about 0.025, so the small rise from 0 to 0.10 is noise. The probability of FAIL is 0.01, 0.02, 0.06 and 0.12 at a retest ρ of 0.76, and 0.10, 0.08, 0.07 and 0.17 at 0.60. The remainder is MARGINAL (0.26 to 0.62). The figures are for n = 44 with 38 units in the retest; r1's figures for n = 41 are dropped, since L3 fixes the sample. The one-sided permutation p-value for ρ = 0.50 at n = 30 is 0.0022, so the p < 0.05 condition of CONFIRMED binds little once the unit floor is met; the band of 0.50 is what binds.

Reading: a true separation of 0.20 or less gives a PASS about half of the time or more when the retest is strong, and less than half when it is 0.60. A MARGINAL result is likely when the true ρ with Presence is 0.20 to 0.30, and it closes Grounding under §6 even though no test falsified separability. The design accepts that: the bands and the closure rule were fixed by Paper A and Paper B, and the study does not widen them after seeing the L3 values.

---

## §9 Scorer, tests, parity gates and dry run (built in r2, extended in r3 and r4)

r2 built the scorer, its tests and the dry run from this section, and r3 and r4 extended them. Nothing is locked, tagged, deposited or published, no model was called, and no t₆ record exists. Everything below ran offline on archived data and synthetic files.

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
| `p6_arm_v1_34.py`, `p6_arm_spec_v1_34.txt` | the P6 arm: a specification, two tested rules (the call list and the approval record) and a collection-script stub that refuses to run (§9.7) |
| `tests/test_v1_34.py` | the tests of §9.3 and §9.4 |
| `dryrun_v1_34.py --independent` | the independent implementation check of §9.6 |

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

Stage 0 and Stage 1 each write a per-unit table beside their JSON file: `stage0/stage0_t5_units_v1_34.csv` (t₅) and `stage1/stage1_units_v1_34.csv` (t₆). For each of the 112 units it holds G\*_cite, c_b (answers with a resolved cited source that name the unit), o_b (those whose cited domains include one of the unit's own), the rated flag, and the comparators P and C\* in S0 and S1 as the scorer computed them (columns `substrate, unit, G_star_cite, c_b, o_b, rated, P_S0, P_S1, Cstar_S0, Cstar_S1`). The tables add no test and change no bar or verdict. They are written so that the AIAS 4.0 calibration pre-registration can read per-unit values. Stage 0's table carries P and C\* as t₅'s archive gives them, and its SHA-256 is recorded beside the Stage 0 file's. Each stage writes its table first and then its JSON file, and the JSON file records the table's SHA-256 as `units_sha256`, so a reader can check the table against the file that names it. The AIAS 4.0 calibration pre-registration refuses a Stage 1 file without `units_sha256`.

Some functions are this study's own copies with the panel as a parameter. `excluded_calls` is v1.13's `t4_excluded` with the panel passed in, since v1.13's hard-codes the series panel and its Gemini 4 Argon ID (§3.4). `pc_from_coded` computes P and C\* from the coded tables of a wave with v0.42's `pi_hat` and `phi_panel` (loaded through v0.45, bytes checked against the pinned blob), C_P/M and the constant φ_max = F M / (M − 1) with F = 6, which is 9 for M = 3 and 12 for M = 2 (§2.3, choice 4). `two_model_pc` is its call for S-TwoModelPC. `schema_guard` and `check_columns` raise the schema failure of §9.2.

### 9.2 Guards and the schema check

- **Stage 0** refuses if a t₆ raw file exists in any checkout of this repository (the scan covers every path that `git worktree list` names, the main checkout included: `osf/v47/data/*raw*`, `osf/t6/data/*raw*`, `osf/t6_*/data/*raw*`), or if a ref on origin or locally matches `^(v0\.47|t6)[-_].*(acquisition|collected|raw|scored)`. The refs `t6-prep-r2` and `t6-prereg-draft` do not match. An unreachable origin refuses. It refuses at or after 2027-02-12 06:00 UTC unless it runs as the labelled late Stage 0 (§10). Outside a rehearsal it also refuses unless the pre-registration tag is on origin and the anchor file names its commit.
- **Stage 1** refuses, before any t₆ file is opened: before the lock; unless t₆'s acquisition-locked tag and its scored tag, both pinned by name in the config, are on origin and the first is the tag named on the command line; unless Stage 0's file is the official one (`rehearsal` is false), sits at `stage0/stage0_t5_gcite_v1_34.json`, was written by the locked scorer (its recorded `score_v1_34_sha256` equals the scorer's at the lock commit), and is committed at a named commit that comes after the lock commit (`git merge-base --is-ancestor`) and is an ancestor of origin's branch head, with its recorded SHA-256; and if its output folder holds a file. After those checks it verifies that each t₆ input equals the git object (the raw record at t₆'s acquisition-locked tag, the coded tables at t₆'s scored tag, each at the repository path named in the config, and the P6 arm's raw file at `v1.34-p6-acquisition-locked` and its coded tables at `v1.34-p6-coding-locked`), that the lock was in time (t₆'s first call is read from t₆'s raw file; the last successful entry of t₆'s start-of-collection check before that call lists the tag that `PREREG_TAG` names, the check being read at t₆'s acquisition-locked tag or else at its scored tag; and the anchor's `recorded_utc` is earlier than that call), that Stage 0's commit time is earlier than the first t₆ call (`started_utc`; both times are reported; a Stage 0 labelled late that reproduced the L3 file is the one exception), and that every required column exists.
- **Schema check.** A missing input, a missing column of the coded tables or the raw records (`CODED_A_COLUMNS`, `CODED_B_COLUMNS` and `RAW_COLUMNS` in the config), or fewer than 30 units rated on G\*_cite with a finite comparator in any of P_S0, P_S1, C\*_S0 and C\*_S1, is a schema failure. It stops Stage 1 and is no result (§10 says what follows).
- **Frozen inputs.** Stage 0 first checks that its archived inputs equal the git objects at their tags and refuses on any difference: t₅'s raw file and its 20 coded tables (the ten of `v0.45-scoring-locked` and the ten S-Q tables; 21 objects), and t₄'s raw file with its ten coded tables (11 objects). v1.12's unit table, verdicts and scorer are checked by `read_cov` at Stage 1 and by the L3 reproduction at Stage 0. The lists are `FROZEN_INPUTS` and `FROZEN_INPUTS_T4` in the config.

### 9.3 Tests

`tests/test_v1_34.py` holds 118 tests, all green, with none skipped when the archived v0.42 and v0.45 folders are given (`AIAS_V42_DIR`, `AIAS_V45_DIR`); the tests that read those folders skip without them. The tests cover:

1. The pins of §9.1 all match, and the config constants equal the imported ones (permutations, floor, seeds, the S2 seed 113009).
2. S1: v0.45's `hb2_retest`, called at its gate, equals v1.22's `retest_leg` at seed 450046 on n, ρ_pw, the permutation p, the interval and the seed, and at seed 134003 `retest_leg` returns this study's seed.
3. A Google record is never read: a fixture whose `search` access raises passes through the loader untouched, and a `gemini-4-carbon` fixture, where Google still enters the S0 comparators and never G\*_cite, scores with zero reads.
4. The panel logic and its labels ("model changed", "one provider"), the constant "reduced panel" label on every primary result, and the no-panel case.
5. The unit floors and the category rule on hand-built fixtures: a category with 4 paired units is dropped from HG1 and HG2, 29 units read UNDETERMINED, and HG3 keeps a 4-unit category; the NOT RATED rules; `g_from_counts` equals v1.22's `gstar` to 12 places on a synthetic world.
6. The gate of §5 over every combination of the five verdicts. Each verdict takes four values (CONFIRMED, MARGINAL, FALSIFIED, UNDETERMINED), so the table has 4⁵ = 1,024 rows, compared with an oracle written independently of the code, plus hand-written spot rows.
7. The consequence clause of §6: each returned row is found verbatim in this text, and a missing row refuses.
8. The one-provider rule of §3.6 (PASS reads MARGINAL, every other value is unchanged).
9. The guards of §9.2: Stage 0 with a planted t₆ file in a second worktree, a planted v0.47 file and planted refs, with the real refs and tree, and at the clock limit and after it; Stage 1 with a rehearsal file, a wrong path, a wrong scorer hash, a Stage 0 committed after t₆'s first call, a late Stage 0 that did not reproduce L3, an unpinned or wrong t₆ tag, and an edited t₆ input (checked against a temporary git repository); the NOT RUN command before and after its date and with a t₆ tag present.
10. B1: on t₄ the computed π̂, φ and partition columns equal `v42_brand_table.csv` exactly (over 300 values, with the table before the 2026-11-25 erratum), and on t₅ they equal `t5_brand_table_v1_22.csv`; P and C\* equal v1.13's `p_t4` and `c_star_t4` to 9 places; S-TwoModelPC at M = 3 reproduces them; `excluded_calls` equals v1.13's `t4_excluded` on archived t₄.
11. S-TwoModelPC at M = 2: φ_max is 12, C\* stays between 0 and 100, and the result carries the label.
12. The schema check: the count of units rated with a finite comparator, a fixture with t₆'s draft column names, and a missing input.
13. The slot rule of §3.2: one model with at least 81 of 90 answered calls is used; both complete, or neither, are pooled under the slot with the label "model changed"; the label appears only when a slot's model differs.
14. The descriptive outputs: the median call time, the t₄ → t₆ retest at seed 134006, the served-ID comparison and the frozen t₄ values.
15. The per-unit tables of Stage 0 and Stage 1: 112 rows with G\*_cite, c_b, o_b, the rated flag and the comparators, on a synthetic world and on the archived t₄ and t₅ data. The table is written before the JSON file, and the JSON file's `units_sha256` equals the table's SHA-256 (a rehearsal run with a spy on the two writes, a source-order check on Stage 1, and the committed rehearsal file).
15a. The t₄ → t₆ retest is labelled a like-for-like two-model retest when the same two models stand at both waves, and carries no such label when a slot changed.
16. The lock manifest: `--check-upload` on clean and dirty folders, the refusal to write without the vendor-terms and model-slot records, the t₄ frozen inputs in its header, and the P6 stub's refusal.
17. The labels of §3.5 and §3.6 against the gate (the confirmation of 2026-12-12, 11:40 am CT): "model changed" leaves a PASS a PASS, and "one provider" reads MARGINAL.
18. RP1 (t₅ half) and RP2, as a code check (§9.4).
19. The decision record holds `redesign_go` and an unset `lock_go` and no key `go`, and no deposited file names an internal process.
20. B3 and S5 (r4): t₆'s scored tag is pinned in place of a commit, and Stage 1 refuses unless both t₆ tags are on origin (a throwaway origin with both tags, and with the scored tag missing) and, in the lock reading, a failed origin check counts for neither side, the last successful entry before t₆'s first call decides, the anchor's time is the fallback and must be earlier than that call, and a check missing at both of t₆'s tags refuses with a message that names the file.
21. B4 (r4): records of two search-off Phase B models, as t₆'s block 4x arms would write them, leave the S0 comparators' models, P and C\* unchanged.
22. Decision 1 (r4): the P6 arm's call list holds the calls left unsent by t₆'s projection pause, a guard-stopped model and the close of t₆'s window, and the budget cases; it holds no call that t₆ sent and no Google call.
23. Decision 2 (r4): the arm's approval record is written once and before its first call, and the arm's budget action reads $80 with and without the record and the $100 stop.
24. Decision 3 (r4): the t₄ → t₆ retest of G\* on `sources` at seed 134007 is like for like, reads the frozen `sources` counts, differs from the G\*_cite retest and enters no evaluation; Stage 0 freezes the `sources` counts.
25. S4 (r4): the UNDETERMINED record for a refusal and for a lock slip, written once, with no table and no `units_sha256`.
26. S6, S7 and S11 (r4): whole runs and HG3b under the arm; the arm's raw file at its acquisition tag and its coded tables at its coding tag; the comparison of files with git objects by named repository path.
27. N8 and decision 4 (r4): the manifest writer's lock-day check of the tag, the header and t₆'s pins; t₆'s locked text as a frozen input once pinned.
28. R1 (r5): in a throwaway origin the arm's raw file is read at its acquisition tag and its coded tables, committed later, at their coding tag; a missing coding tag, an edited table and the coded tables compared at the first tag each refuse; one of the two arm arguments alone refuses cleanly.
29. R2, R7 and R8 (r5): the lock reading (a failed origin check counts for neither, the last successful entry before t₆'s first call decides, an entry after the call changes nothing, a late anchor is a slip, a check missing at both tags refuses naming the file, the check is read at the scored tag when it is not at the acquisition tag); the scanner for internal names, tested on neutral tokens; the lock-day check reads the whole text before the change log.

### 9.4 Parity gates

- **RP0 and the t₄ half of RP1.** On the t₄ three-provider data, through v1.22's `load_wave_real` and v1.13's `gate_statistics` at seed 113009 with no bootstrap, the four ρ_w of v1.13's S2 (cited field, search on) are reproduced to 1e-12: Presence 0.19615339478231963 and 0.31517271024981486, Consistency −0.0390199486285854 and −0.07513306359768175.
- **RP1 on the L3 counts.** Stage 0's rehearsal reproduces the L3 output file `osf/methodology/v1_34/prereg/l3/l3_archived_counts_v1_34_out.json` bit for bit (SHA-256 `25b10f172d8abf18e1efa9b22996512f83fda4d4157a158d1c2015c64d5dcae1`), and its MQ2, MQ-C and MQ5 values and its two HG1-like and HG2-like legs equal L3's (§9.6a).
- **RP2 and the t₅ half of RP1, run as a code check.** By the pre-registrant's decision of 2026-12-12, 11:40 am CT, `parity_t5_v1_34.py` reruns v1.22's own imported functions on the archived t₄ and t₅ data of the three-provider panel and compares the verdict labels with the ones v1.22 published. They reproduce v1.22's published S-Cited verdicts (HB1, HB2 and HB4 CONFIRMED, HB3 UNDETERMINED, GB PASS) and its published Stage 1 verdicts (HB1 MARGINAL, HB2 CONFIRMED, HB3 UNDETERMINED, HB4 CONFIRMED, GB MARGINAL, and the others), with 10,000 permutation draws and the published seeds, on inputs whose SHA-256 equal the published ones. The check is of the code only. Apart from the archived t₄ and t₅ S1 comparators named in §1.5, which v0.42 and v1.22 built, no number in this study draws on Google's grounded answers: the record `prereg/dry_run/rp_parity_t5_v1_34.json` holds verdict labels and nothing computed there enters any v1.34 verdict, sensitivity or table, which is consistent with §3.3 and with decision D2 (no three-provider S-Cited value is analysed or reported at t₅).

### 9.5 Dry run: thirteen synthetic worlds

Each world is a set of synthetic t₅ and t₆ records and coded tables built in `world_v1_34.py` from its seed, run through the scorer's own loader, its own P and C\* computation from the coded tables (§2.3, choice 4) and `evaluate`, with 10,000 permutation draws. Google's search-on records are `GoogleRecord` objects whose `search` field raises when read. Each world had one expected verdict, written in r1 and unchanged. All thirteen match. The record is in `prereg/dry_run/` (`dry_run_v1_34.json` and one file per world; it carries no wall-clock field, so a rerun with unchanged code gives the same bytes).

| Seed | World | Expected GR | Got |
|---|---|---|---|
| 134101 | null: G\*_cite unrelated to P and C\*, retest ρ near 0.75 | PASS | PASS |
| 134102 | G\*_cite tied to Presence (latent ρ 0.97) | FAIL | FAIL (HG1 FALSIFIED) |
| 134103 | G\*_cite tied to Consistency (latent ρ 0.99, stronger consistency signal) | FAIL | FAIL (HG2 FALSIFIED) |
| 134104 | weak retest (ρ near 0.1) | FAIL | FAIL (HG3 FALSIFIED) |
| 134105 | retest ρ near 0.40, others separable | MARGINAL | MARGINAL |
| 134106 | fewer than 30 units rated | UNDETERMINED | UNDETERMINED (HG1 UNDETERMINED; HG2 UNDETERMINED; HG3 UNDETERMINED) |
| 134107 | MQ5 fails | UNDETERMINED | UNDETERMINED (HG1 UNDETERMINED; HG2 UNDETERMINED) |
| 134108 | Gemini 4 Carbon slot: Google S1 records present and never read | PASS, zero reads | PASS (0 reads) |
| 134109 | OpenAI slot replaced by GPT-6.3 Astra (one common model, provider-slot retest) | PASS, label "model changed" | PASS (label "model changed") |
| 134110 | one provider only | MARGINAL (PASS lowered by the one-provider rule) | MARGINAL (label "one provider" (GR was PASS before the label)) |
| 134111 | P6 arm run (one S1 run plus the arm) | PASS, S-P6arm differing from the primary | PASS (label "P6 arm"; S-P6arm differs) |
| 134112 | HG4 FALSIFIED, others pass | MARGINAL | MARGINAL (HG4 FALSIFIED) |
| 134113 | HG3b FALSIFIED, others pass | MARGINAL | MARGINAL (HG3b FALSIFIED) |

Three points about how the worlds are built. World 134111 builds "one S1 run plus the arm" as t₆'s own run 1 and the arm's runs 2 and 3 for the Anthropic and OpenAI models. The primary pools them (90 answered calls per model, 60 units rated); without the arm each model has 30 answered calls, below the answered-90% rule, so the S-P6arm evaluation reads UNDETERMINED on every test, and S-P6arm differs from the primary. At r3 the worlds carry coded tables, so P and C\* come out of the scorer's own computation instead of being written beside the records. The mention rate of each brand-model pair is tilted around the brand's rate, with a tilt that shrinks where the brand is consistent across models, so that a world can be tied to Consistency. To keep each world's expected verdict with the new comparators, four world parameters were retuned at r3 (the latent tie to Presence from 0.85 to 0.97, the tie to Consistency from 0.85 to 0.99 with a larger tilt of 2.0, the second retest world from 0.55 to 0.50) and the noise of the mention rates against Presence was lowered from 0.5 to 0.2 for every world. World seeds and expected verdicts are as at r1.

### 9.6 Calibration batch and the independent check

Eight cells (HG1's true ρ with Presence at 0, 0.15, 0.30 and 0.40, each crossed with retest ρ of 0.4 and 0.7), 400 worlds per cell, world streams `SeedSequence(134600, spawn_key=(c, w))` (seed 134600 recorded in the config; it passed the seed check), 1,000 permutation draws per test, 44 rated units with t₅'s category composition and 38 in the overlap. Each world is built at the level of the unit map (G\*_cite at both waves) with the cell's true correlations, scored by `evaluate`, and the PASS share per cell is compared with the PASS share of §8's simulation at the same parameters, as restated at r2 from the scorer's own statistic (400 worlds per cell, `power_sim_scorer_v1_34_r2_out.json`). HG3b and HG4 are not simulated, as in §8 (PASS here means HG1 to HG3 all CONFIRMED). The tolerance of 0.10 and the restated §8 are unchanged. The record is `prereg/dry_run/calibration_v1_34.json`.

| Cell | ρ with P | retest ρ | Observed PASS share | Restated §8 share | Difference | Within 0.10 |
|---|---|---|---|---|---|---|
| 0 | 0.00 | 0.4 | 0.128 | 0.172 | -0.045 | yes |
| 1 | 0.00 | 0.7 | 0.632 | 0.640 | -0.008 | yes |
| 2 | 0.15 | 0.4 | 0.138 | 0.110 | +0.028 | yes |
| 3 | 0.15 | 0.7 | 0.570 | 0.547 | +0.022 | yes |
| 4 | 0.30 | 0.4 | 0.048 | 0.077 | -0.030 | yes |
| 5 | 0.30 | 0.7 | 0.307 | 0.320 | -0.013 | yes |
| 6 | 0.40 | 0.4 | 0.050 | 0.025 | +0.025 | yes |
| 7 | 0.40 | 0.7 | 0.200 | 0.177 | +0.023 | yes |

All eight cells are within the tolerance, so the batch does not stop the lock.

**What the batch checks.** The restated §8 and the batch share the same generator and the same scorer, so the batch checks reproducibility (that the scorer, run through the lock-day path, returns the shares the restated §8 gives) and is not an independent check. The independent check is separate. For each of the 3,200 calibration worlds, the within-category ranks are recomputed with `scipy.stats.rankdata` (average ranks, centred on each category's mean, categories of fewer than 5 paired units dropped) and the pooled Pearson correlation is taken, with no function of v1.13. The separability bands (|ρ| of 0.50 or more FALSIFIED, the 30-unit floor, |ρ| of 0.30 or less CONFIRMED) are re-coded; for the retest band the scorer's p is used. The retest ρ (no category dropped, as in v0.45) agree with the scorer's to within 0.0e+00, the separability ρ to within 5.0e-05 (the scorer reports those legs to four decimals), and the verdicts agree in every world (0 differences). The record is `prereg/dry_run/independent_check_v1_34.json`; the command is `dryrun_v1_34.py --independent`.

**The first batch, kept on record.** A first batch ran 40 worlds per cell (seeds 134200 + 40c + w, record `prereg/dry_run/calibration_40worlds_v1_34.json`). Against r1's Pearson figures three cells were outside 0.10; against the restated §8 seven cells were within 0.10 and cell 5 was outside (observed 0.450, restated 0.320, difference +0.130). The 40-world batch was replaced by the 400-world batch on the pre-registrant's decision of 2026-12-12, 12:02 pm CT, for one reason: with 40 worlds per cell the standard error is about 0.07, so a 0.10 tolerance over 8 cells fails by chance about three times in five (0.63). The tolerance, the restated §8 and the pass rule did not change.

### 9.6a Stage 0 rehearsal

Stage 0 ran as a rehearsal on the archived t₅ wave (`prereg/stage0_rehearsal/`, labelled as a rehearsal in its own file; not the official Stage 0, which is a lock step run after the tag), with t₄'s raw record and coded tables frozen beside it. Kept panel: Claude Fable 5.2 (Anthropic) and GPT-6 Astra (OpenAI), none dropped, 90 answered S1 category calls each. Rated units: 44 on G\*_cite (44 on `sources`, 44 on the cited text, 45 on the S-Q coding). MQ5 on G\*_cite: 0.6364 of rated units at zero, not failed. The comparator panel for P and C\* is the three models of the archive. The cross-check against L3 is equal on every item, the L3 output file is reproduced bit for bit, and 32 frozen inputs (21 of t₅ and 11 of t₄) were checked against their git objects. The median S1 call times are 2026-12-03T07:58:47Z for t₅ and 2026-11-11T05:00:05Z for t₄. The run also wrote the per-unit table `stage0_t5_units_v1_34.csv` (112 units). At r4 the file also freezes t₄'s `sources` counts beside the cited ones, for the descriptive retest of G\* at seed 134007 (§4.3); the per-unit table is byte-identical to r3's. The rehearsal file's SHA-256 is `b775bac9d471bf9ca8b3817548cb8cda6599f2862188c46a43b73dd7b4742fd4`; it changes whenever a script changes, so the official Stage 0 will carry its own.

### 9.7 The P6 arm

The arm sends the block 5 to 7 calls that t₆ left unsent for one of the reasons that §11 lists. The arm uses the Anthropic and OpenAI models only and has no Google call. It has its own cap of $100, a hard stop, and records its approval of its own $80 line before its first call, as t₆ does (decision P4; decision of 2026-12-13), and it runs after t₆'s window closes. Its raw answers are coded by v0.42's coder, as t₆'s are, before Stage 1. Its answers enter G\*_cite for HG1 to HG3b like t₆'s own, with P and C\* computed as in §2.3, choice 4 from t₆'s coded tables together with the arm's coded rows, and a result that used the arm carries the label "P6 arm". Sensitivity S-P6arm is the same evaluation without the arm's answers. `p6_arm_spec_v1_34.txt` records what the arm must do. `p6_arm_v1_34.py` holds two tested rules, the call list (`unsent_calls`) and the approval record (`record_approval`, `budget_action`), and a collection-script stub that refuses to run. The arm's collection script is written once t₆'s pre-registration locks, because its file names, call identifiers and run counts come from that lock. It is a fork of t₆'s locked `acquire_v0_47.py` at t₆'s lock tag, with only the call list, the file names and the ledger changed (calls, decoding and guards as t₆'s). It is tested and recorded in a dated DEVIATIONS entry before its first call, and its raw file is committed and tagged `v1.34-p6-acquisition-locked` before coding, and its coded tables are committed and tagged `v1.34-p6-coding-locked` before Stage 1 (both names outside `v1.34-prereg-r*`). Stage 1 reads the arm's records through the `--p6-arm-raw` and `--p6-arm-coded` arguments when both are given, checks the raw file at the first tag and the coded tables at the second, as it checks t₆'s files at t₆'s two tags, marks them as the arm's, and reads none when neither is given. If the arm stops before a run is whole, the answers it collected still enter G\*_cite under the 90% rule of §2.3, choice 1, and HG3b reads only the runs that are whole for every kept model.

At r1 the arm was described as descriptive, entering only through S-P6arm. No decision of the pre-registrant recorded that change. The pre-registrant had accepted P6 on 2026-12-12 at 8:03 am CT with the arm's answers entering G\*_cite, and r3 restores that (§17, §20).

---

## §10 Stages and the order of events

1. **Lock.** The steps of §14, with the pre-registrant's explicit go, after t₆'s lock. Target the week of Mon 2027-01-11. The lock steps start no later than Thu 2027-02-11, 6 pm CT, so that steps 1 to 7 end before t₆'s first call.
2. **Stage 0 (before t₆'s first call).** Run on archived data only. It produces G\*_cite at t₅ for the common panel's units and the L3 output again. Its output file, with SHA-256, is pushed and deposited before 2027-02-12 06:00 UTC.
3. **P6 arm (optional, §11).** After t₆'s window closes, under §11's rules, and coded by v0.42's coder before Stage 1.
4. **t₆ collects** under its own pre-registration. This study makes no call.
5. **Stage 1.** The scorer reads t₆'s record at t₆'s acquisition-locked tag and writes the verdicts, MQ record and sensitivities to a file in this study's folder. Stage 1's JSON file and per-unit table are committed and pushed to origin before any study reads them.
6. **Report.** Paper and managerial report follow after Stage 1, in the programme's usual sequence, and, for NOT RUN, after the pre-registrant's decision on what follows.

**Lock slip (carried from v1.22 §9).** The lock is in time when the tag that `PREREG_TAG` names in the locking commit is on origin and the anchor file is written (steps 1 to 7 of §14's order) before t₆'s first call (not before 2027-02-12 06:00 UTC). If it is not, the study does not run, and its consequence is read as UNDETERMINED. The anchor file records when it was written (`recorded_utc`), and its writer refuses once a t₆ raw file or acquisition tag exists. For the tag, t₆ keeps two records, both record only, so t₆ collects on schedule either way (t₆ r5 §1.2 item 6, decision D1): its availability record of 2027-02-11 (field `v1_34_prereg`: every tag on origin that matches `refs/tags/v1.34-prereg-r*`, and `on_origin`), written after 6 pm CT where possible, and its start-of-collection check (`t6_v1_34_start_check_v0_47.json`, cited by t₆'s completion record), taken with the same matching rule when the collection starts and before the first call. The start-of-collection check decides for the tag. The entry that counts is the last one written before t₆'s first call whose origin check succeeded (`origin_check_ok` true): the lock is in time if that entry lists the tag and has slipped if it does not. An entry whose origin check failed counts for neither, and with no entry that counts, the anchor's own check of the tag on origin stands. The anchor's `recorded_utc` must be earlier than t₆'s first call in every case. An `on_origin` of false in the availability record does not by itself make the lock slip. Because t₆ counts any matching tag, this study pushes no other tag that matches `v1.34-prereg-r*`. The deposit (steps 8 to 10) and Stage 0 may follow t₆'s first call; Stage 0 then runs under the Stage 0 slip rule. Stage 1 takes t₆'s first call from t₆'s raw file at its acquisition-locked tag, reads the check at that tag (or, if it is not there, at t₆'s scored tag), and refuses, and so reads UNDETERMINED (Refusals, below), when this reading is a slip. A check missing at both tags is an input to correct.

**Stage 0 slip.** If Stage 0 is late (at or after 2027-02-12 06:00 UTC), it runs late from the archived t₅ and t₄ data with the locked code. It must reproduce the L3 file bit for bit, and its results are labelled "Stage 0 late".

**Never collected.** t₆ is never collected if no t₆ acquisition-locked tag is on origin by 2027-03-31. The study is then NOT RUN, and `score_v1_34.py --stage 1 --not-run` writes that record. The scorer refuses to write it before that date or when such a tag exists.

**Refusals.** A refusal that is fixed by correcting an input reruns once, with an entry in `DEVIATIONS.md` that names the correction. Any other refusal reads UNDETERMINED. A schema failure (§9.2) is a refusal. Each refused Stage 1 is logged, and `score_v1_34.py --stage 1 --undetermined refused` writes the UNDETERMINED record once, from a logged refusal; `--undetermined lock-slip` (with `--t6-raw`) writes it when the lock reading of the lock-slip rule above is a slip. The record holds `GR` UNDETERMINED, its `status` (`REFUSED` or `LOCK SLIP`), the refusal text, the tag and the scorer's SHA-256, and no per-unit table and no `units_sha256`, as the NOT RUN record holds none. The log is committed and pushed with the record.

---

## §11 Budget and the P6 arm

This study makes no model call of its own except the optional P6 arm. t₆'s spending is t₆'s own budget ($100 cap; its $80 line approved before its first call, decision P4; its projection pause after block 5 ends its run, decision P1). The arm's spending is separate: its own $100 cap (a hard stop) and its own $80 line, approved in advance, after t₆'s window, and never in t₆'s ledger.

**Costs (t₆'s own estimate: t₆ r5 §4.5, `cost_t6_r4.py` at commit `52cd05fd`, t₅'s recorded usage re-priced by v0.45's `reestimate_t4_v0_45` at t₆'s price date 2027-02-12; t₆'s totals include its $2.50 judge reserve; figures on t₄'s usage in brackets).**

| Item | Central | High |
|---|---|---|
| P6 arm, Anthropic and OpenAI only, per run (blocks 5 / 6 / 7) | $18.56 / $17.33 / $17.70 ($16.37 / $17.02 / $17.72) | $40.01 each ($38.44) |
| P6 arm, runs 2 and 3 | $35.02 ($34.74) | $80.01 ($76.87); the arm's $80 line is approved in advance, so no pause cuts the run |
| P6 arm, all three runs | $53.58 ($51.11) | $120.02, above the cap ($115.31) |
| t₆ total (Gemini 4 Carbon in Google's slot, asked search-off only; block 4x last) | $79.29 ($76.72) | $165.92 ($161.96) |

Gemini 4 Carbon enters only t₆'s search-off blocks, at the Carbon-to-Argon ratio measured on search-off calls, because t₆ makes no Google search-on call. At central no $80 pause falls in t₆'s wave: t₆'s running total is $57.33 after block 6, $75.03 after block 7 and $79.29 after block 4x. At high, t₆'s projection pause after block 5 ($75.09 spent, $155.10 projected) ends t₆'s run after block 5 (t₆ decision P1), so neither the $80 nor the $100 line is reached and blocks 6 and 7 are left for the P6 arm. The projection pauses whenever block 5 costs more than about $26.20, 41% over its central $18.56 (t₆ r5 §4.5). GPT-6.3 Astra (`gpt-6.3-astra`), if it replaced GPT-6 Astra in OpenAI's slot, has token prices 0.8 of GPT-6 Astra's (USD 8 and 40 per million tokens against 10 and 50, t₆ r5 §4.5); its web-search fee is read at lock **[VERIFY AT LOCK]**.

**The P6 arm.** The arm (§9.7) sends the search-on calls of blocks 5 to 7 that t₆ left unsent, for the Anthropic and OpenAI models, 180 calls at most. A call counts as unsent when t₆'s design holds it and t₆'s raw file at its acquisition-locked tag holds no record of it. The arm sends it when t₆ left it unsent for one of these reasons: (a) t₆'s projection pause after block 5, which t₆ never releases and which ends t₆'s run there (t₆ r5 §4.5, decision P1); (b) t₆'s $80 pause, if it stayed in place (t₆ records its $80 approval before the first call, decision P4, so this case is not expected); (c) t₆'s $100 stop; (d) a stop of one model by one of t₆'s collection guards that was not cleared within t₆'s window (t₆ r5 §4.4, decision P2); (e) the close of t₆'s window. In case (d) the arm asks that model under the same guards, and a guard that trips in the arm stops that model for the rest of the arm. Calls that t₆ sent and that stayed unanswered, and calls that t₆'s guards made final, are not sent again. The arm has no Google calls. It has its own cap of $100, a hard stop, and records its approval of its own $80 line before its first call, as t₆ does (decision P4), so its $80 line pauses nothing; its spend is counted apart from t₆'s, and it runs after t₆'s window closes. Its spending never counts in t₆'s ledger or t₆'s cap. Its answers enter G\*_cite and so HG1 to HG3b, with the label "P6 arm", and S-P6arm shows the result without them. If the arm stops before a run is whole, the answers it collected still enter G\*_cite under the 90% rule of §2.3, choice 1, and HG3b reads only the runs that are whole for every kept model.

---

## §12 Relation to other studies

- **t₆ (provisional v0.47).** Supplies all the answers here. t₆ r5 meets this study's three requests: (a) it keeps the search-on blocks 5 to 7 and the record fields this study reads (`provider`, `model_requested`, `served_model`, `search.sources`, `search.citations`, `started_utc`; t₆ r5 §1.2 item 2); (b) it records the served model ID of every call (§1.2 items 1 and 2); (c) it runs block 4x after block 7 (§4.2; this study's D6). Block order is t₆'s decision, and nothing here sets it. **[VERIFY AT LOCK]** against t₆'s locked text.
- **t₆'s Grounding leg and HB45.** t₆ computes no Grounding leg of its own. It carries v1.22 Stage 2's `HB45_t4t6` verdict (G\* on the retrieved set, t₄ → t₆), labelled "reduced panel at t₆" because t₆'s G\* rests on two models where t₄'s rests on three (t₆ r5 §2.7, decision D5). That is one test with one owner, on a different quantity and pairing from HG3 (G\*_cite, t₅ → t₆). t₆ asks this study for a like-for-like two-model retest of G\* as a descriptive; §4.3 says what this study reports for that request: a t₄ → t₆ retest of G\* on `sources` for the same two models at reserved seed 134007, with no verdict.
- **v1.25 (SDRI retest).** Outside this study's scope (§1.1).
- **AIAS 4.0.** The consequence clause (§6) and its P8 timeline.
- **v1.22 Paper B.** The instrument's earlier verdict on G\*; this study does not reopen it.

---

## §13 Limitations

1. Google's grounded answers are not analysed (§3.3). The cited-source measure rests on two providers, so a model-specific citation habit moves it more than it moved the three-provider G\*.
2. The S0 comparators P and C\* include Google's search-off answers, and the S1 comparators rest on two providers and carry the label "reduced panel". The S-TwoModelPC sensitivity reports both conditions on the same two models. At t₄ and t₅ the S1 comparators behind the HG1-type and HG2-type legs of §1.5, and the S1 columns of Stage 0's per-unit table, are read from v0.42's and v1.22's brand tables, which those studies built from all three models' search-on answers, Google's included. This study parses no Google record; those values are archived, seen and enter no verdict.
3. The units are the 112 brands of the five omnibus registries. The sample is fixed and small, and the power note of §8 gives its consequence.
4. G\*_cite is nearly identical to G\* on the same two models at both archived waves (c_b equals g_b in 84 of 84 and 80 of 80 named answers), so the redesign may change the verdict little. The record says so in advance.
5. The retest interval and the model labels can differ from the plan (§4.3).
6. HG4's Coverage input is a cross-time score with 51 rated units.
7. A PASS makes G\*_cite eligible only. It does not establish validity against a behavioural outcome (construct-validity and behavioural-correlate work stays future work, as in AIAS 1.0).
8. Search tools and vendor terms change. The record is a snapshot taken at lock.
9. The redesign was chosen after the t₄ and t₅ data were seen, and the L3 values were computed at r1 before this text was fixed (§1.5). The consequence clause of §6 is what limits the use of that knowledge, and t₆ is the one wave not yet seen.

---

## §14 Lock procedure (nothing here has been done)

The lock follows v0.64-prereg-r3 §10 and §11. It starts only on the pre-registrant's explicit go with no open item (v0.64 §11 item 3). No clause locks the study by the passing of time.

**Lock order (decision of 2026-12-13).** t₆ locks first, then this study, then the AIAS 4.0 calibration. This study's locking commit pins t₆'s final tag names and includes t₆'s locked pre-registration, as a git object at t₆'s lock tag, among the frozen inputs of the manifest (item 8, and the dependencies below).

**Files that must exist and be committed before the tag:**

1. This file at its final revision, with the header and the Status row of §1.1 naming the locked revision.
2. `scripts/score_v1_34.py` and the other files of §9.1, its tests, and the dry-run, calibration and independent-check records (§9), all passing. The lock manifest `prereg/LOCK_MANIFEST_v1_34.sha256` is written by `scripts/lock_manifest_v1_34.py`, which refuses to write unless the vendor-terms record and the model-slot record exist, and unless `PREREG_TAG`, the revision named in this file's header and t₆'s three pins (`T6_ACQ_TAG`, `T6_SCORED_TAG`, `T6_LOCK_TAG`) are set and agree. It lists every file of `prereg/` except itself (with the dry-run and Stage 0 rehearsal records), the scripts and tests, the decision record, and the files of `dependencies_v1_34.txt`: the four file pins of §9.1 (v1.13's and v1.22's scorers, the source-class file and the brand-domains file) and the other files of earlier studies that the scripts read. Its header carries 3 `# pinned_blob` lines (the tag pins of §9.1: v0.45's scorer, v0.42's coder and v0.42's scorer) and one `# frozen_input` line per archived input (`FROZEN_INPUTS` and `FROZEN_INPUTS_T4`: t₅'s and t₄'s raw files and coded tables, the S-Q tables, and v1.12's unit table, verdicts and scorer) and one for t₆'s locked pre-registration (`T6_LOCK_TAG`). `--check` rebuilds it and compares; `--check-upload DIR` refuses a folder that holds a design-notes file, a vendor-pages folder, a held-study name, a local user-folder path or a key-like string. A second tool, `scripts/write_anchor_v1_34.py`, refuses unless the tag is on origin with the same object and commit, every manifested file matches on disk and at the tag, every pinned blob matches, and no t₆ record exists in any checkout.
3. The seed check: each seed of §3.7 is not used as a seed or constant in the code, configuration or seed records of another ref (`git grep -I -w` over all refs), and coincidences in data files are listed. It is recorded in the lock note.
4. `osf/methodology/v1_34/prereg/vendor_terms_v1_34.txt` (§3.3).
5. The model-slot record `osf/methodology/v1_34/prereg/model_slots_v1_34.txt` (§3.2: model IDs, pages, times read), named `MODEL_SLOTS` in the config.
6. `osf/methodology/v1_34/anchor/pablo_decision_grounding_redesign.json` with the dated decision of the lock and the lock-day go (`lock_go`; `redesign_go` is the go of the redesign itself, 2026-12-10).
7. A manifest listing every file above with its SHA-256.
8. In the locking commit, which comes after t₆'s lock, the config's tag name and t₆'s two tag names as t₆'s locked text gives them: its acquisition-locked tag and the tag of its scored commit (`PREREG_TAG`, `T6_ACQ_TAG`, `T6_SCORED_TAG`; `v0.47-acquisition-locked` and `v0.47-scoring-locked` in t₆ r5 §1.2 item 3). Stage 1 refuses while either t₆ name is unset, and unless both tags are on origin.

**Dependencies, with exact blobs.** The imported scorers and files of §9.1, v0.45's `component_leg`, `rho_pw`, `perm_p_within` and `bootstrap` at `v0.45-prereg-r1` (`f827d9d7`), the released Coverage file (§4.4), and t₆'s locked pre-registration, which joins the manifest as a frozen input (a git object at t₆'s lock tag, `T6_LOCK_TAG`, set in the locking commit). Each is named with its blob in the manifest, and the lock stops if a dependency's hash differs. The config names the tag `v1.34-prereg-rN` (N = the revision that locks); the config is set in the locking commit.

**Order** (v0.64 §10):

1. Seeds checked.
2. Vendor-terms and model-slot records written.
3. Tests, dry run, calibration and the independent check passed.
4. The lock-day go recorded in the decision record.
5. Manifest written, and `--check` passes.
6. Commit, then tag `v1.34-prereg-rN`, then push the branch and the tag.
7. `write_anchor_v1_34.py --registration URL` writes `osf/methodology/v1_34/anchor/osf_anchor_v1_34.json`. It runs after the push, because it names the pushed tag and its commit, and before t₆'s first call: the anchor is part of the lock (§10), and its writer refuses once a t₆ record exists.
8. `lock_manifest_v1_34.py --check-upload` on each folder to be deposited.
9. Deposit `prereg/`, `scripts/` and `anchor/`, with the pre-registrant's go for each upload, and check the SHA-256 of every file against the manifest after upload.
10. Commit and push the anchor and the deposit record.
11. Only then, Stage 0.

No model call runs between the first step and the last.

**Deposit route (D9).** The pre-registration, the anchor and Stage 0 go to OSF project `ec6wh`. Stage 1 goes to `ec6wh` before 2027-02-19, when the project turns read-only, and to Zenodo after that (the programme convention recorded 2026-11-25, 7:31 pm CT; a private-draft test passed, record 24624703). The anchor records the registration address (`--registration`). One live registration is still to be confirmed on the day **[VERIFY AT LOCK]**.

**Timeline.** Lock in the week of Mon 2027-01-11, after t₆'s lock. A second lock, the calibration pre-registration of P8 (§6), follows before 2027-02-12. The lock steps start no later than Thu 2027-02-11, 6 pm CT, so that steps 1 to 7 end before t₆'s first call at midnight CT; §10's lock-slip rule says what follows if they do not.

---

## §15 Deviations

After the lock, a change to any test, band, seed, input or clause needs a new revision of this file and a new explicit go from the pre-registrant. A change made after t₆'s first call is a deviation recorded in `DEVIATIONS.md` of this study with its date, its reason and its effect on each verdict. Nothing is restarted by the passing of time. A deviation never changes a verdict that was already computed.

---

## §16 Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America, and the employment is disclosed here and nowhere else in this document. This study re-reads brand registries fixed in earlier phases (v0.19 to v0.23) and makes no new brand selection. Each registry carries its source-phase handling forward unchanged. Samsung Electronics had no role in the design, conduct, analysis or reporting of this work. The relationships, conformed to the source records:

- **Headphones (v0.19).** AKG was substituted with Denon before the v0.19 pre-registration lock because AKG's parent, Harman International, has been part of the author's employer's group since 2017. Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. Sources: v0.19 pre-registration §2.3 and Declaration and v0.19 DEVIATIONS Entry 1; the corrected v0.19 record, the December 2026 revision of the v0.19 paper (§2.2, §5 Entry 1 and the Declaration of interest, with its correction of November 10, 2026), which supersedes the year given in the v0.19 pre-registration; HARMAN press release, Business Wire, September 23, 2025.
- **Automotive (v0.22).** Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands: Harman International (audio systems), Samsung SDI (battery cells) and Samsung Display (infotainment). They were characterised as non-competitive with no brand-level overlap, and no operational restriction on registry composition was imposed. Source: v0.22's locked Declarations; v0.22 DEVIATIONS Entry 0, Part B. The screen of v0.62 DEVIATIONS Entry 0, Part F, found two supply relationships beyond that record, as the v1.22 Paper B final describes them: Samsung Electronics' USD 16.5 billion contract to supply semiconductors to Tesla (2025 to 2033) and Samsung SDI's seven-year battery supply agreement with Hyundai Motor Co. (2023). They are handled like the v0.22 relationships: disclosed, non-competitive, with no restriction on registry composition.
- **Agency work.** The same screen found agency work by Cheil Worldwide, a Samsung affiliate, or by Iris, the Cheil-owned agency, for five registry brands: Chevrolet, BMW, Bentley, Jack Daniel's and Eucerin. These are agency relationships with no ownership tie. Agency accounts change and are not fully public, so the screen is not exhaustive.

This study's sensitivity S-COI (§7) leaves out v1.22's six units: Denon and the five agency-tie brands.

**Financial interests.** Apart from the employment declared above, at the lock the author holds no shares, paid position or patent in any entity whose interests the results could affect. He plans to form a company, Third System, that would offer paid brand diagnostics based on the AIAS measure from 2027; if it is formed before this study's paper, the paper will declare it. A PASS adds a part to the measure that company would sell, and the author declares that interest. The consequence clause of §6 was fixed before t₆'s answers exist for that reason. **[VERIFY AT LOCK]**: confirm this paragraph, or declare the Third System company instead if it exists by then.

**Model developers.** Samsung Electronics has commercial relationships with, or has been reported in talks with, the developers of the models in this study's panel, as recorded in v0.64 §9 with its sources: Google (Gemini in Galaxy devices; Google, February 25, 2026, https://blog.google/products-and-platforms/platforms/android/samsung-unpacked-2026/), OpenAI (a letter of intent of October 1, 2025 that names Samsung Electronics as a strategic memory partner; Samsung Newsroom, https://news.samsung.com/global/samsung-and-openai-announce-strategic-partnership-to-accelerate-advancements-in-global-ai-infrastructure) and Anthropic (reported foundry talks, July 2026; SamMobile, July 4, 2026, citing The Information, https://www.sammobile.com/2026/07/04/samsung-talks-make-2nm-ai-chips-anthropic-meta/). The author has no role in any of these relationships. Google's models enter only through their search-off answers, as comparators for P and C\* (§3.3).

**Funding.** Self-funded.

**Ethics.** Not applicable; no human subjects.

**Vendor terms.** The Gemini API Additional Terms, section "Grounding with Google Search" (effective 2026-03-23), are the reason Google's grounded answers are not analysed (§3.3). The terms of the Anthropic and OpenAI search tools are recorded at lock (§3.3).

**AI-use statement.** During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it. *[Copied from v0.64 and the v1.22 Paper B final. The lock-day check compares the text byte for byte.]*

---

## §17 Record of choices and decisions

| Date and time | Decision | Source |
|---|---|---|
| 2026-12-10, 12:03 am CT | Grounding gets one redesign study (G\*_cite, this study). PASS makes it eligible for AIAS 4.0 under a calibration pre-registration; a non-PASS result closes Grounding as a separate part; a study never run leaves the question open. | AIAS 4.0 DEVIATIONS Entry 2, commit `c7322d9c` |
| 2026-12-12, 8:03 am CT | r0 never locks by the passing of time; the lock needs an explicit go (D1). Google's grounded answers are not analysed (D2). A shortage of common models gives the provider-slot retest, labelled (D3). The lock-slip rule is kept, with the availability-record check (D4). NOT RUN closes nothing (D5). Block order is t₆'s decision, recorded as a request (D6). L9 dropped (D7). Economist article identified (D8). Deposit route per the programme's convention (D9). L3 informs only the go (D10). G\*_cite with every choice written out, and the sources-based model drop (P1). Version number v1.34 (P2). Retest t₅ → t₆ is primary; per-run reliability is downgrade only (P4). HG4's input is pinned (P5). The P6 arm is Anthropic and OpenAI only, re-estimated (P6). P3, P7 and P8 accepted. | The pre-registrant's decisions of that date, recorded in `osf/methodology/v1_34/anchor/pablo_decision_grounding_redesign.json` |
| 2026-12-12, 8:38 am CT | "As you suggest" on the three proposals of r1. (1) If only one provider's model is common to t₅ and t₆ for HG3, run on that one, label the result, and read a PASS as MARGINAL (§3.6; superseded in part by L13, 11:40 am CT, below). (2) If the calibration pre-registration cannot lock by 2027-02-11, it locks after GR is known and says so, and GR stays unchanged (§6). (3) No three-provider S-Cited value is computed at t₅ and Google's grounded answers are not analysed (D2). | Recorded in `osf/methodology/v1_34/anchor/pablo_decision_grounding_redesign.json`, with the three consequence rows of §6 |
| 2026-12-12, 11:40 am CT | "As suggested" on L11 to L13. §8 is restated from the scorer's own statistic and the tolerance of §9.6 stays at 0.10 (L11). RP1 (t₅ half) and RP2 run as a code check on archived data, with no Google statistic reported (L12). §3.5 and §3.6 stand as coded: one common model gives the provider-slot retest labelled "model changed" with a PASS kept, and one usable provider at t₆ gives "one provider" with a PASS read as MARGINAL (L13). | Recorded in `osf/methodology/v1_34/anchor/pablo_decision_grounding_redesign.json` |
| 2026-12-12, 12:02 pm CT | "As suggested" on L11. The §9.6 calibration batch runs at 400 worlds per cell with a fresh seed (134600) recorded in the config and checked unused in every ref. The tolerance stays 0.10 and the restated §8 stays as it is. The 40-world result stays on record, because with 40 worlds per cell the standard error is about 0.07, so a 0.10 tolerance over 8 cells fails by chance about three times in five (0.63). | Recorded in `osf/methodology/v1_34/anchor/pablo_decision_grounding_redesign.json` |
| 2026-12-12, 1:59 pm CT | t₆'s decision R2-D: t₆ collects no Google search-on call. In this study the S1 comparators are built from the Anthropic and OpenAI models and labelled "reduced panel", and the S0 comparators use t₆'s full panel, Google's search-off answers included. This study parses no Google search-on record. | t₆'s decision record (R2-D), recorded in `osf/methodology/v1_34/anchor/pablo_decision_grounding_redesign.json` |
| 2026-12-12, 2:01 pm CT | "Ok": the independent lock-gate review of r2 is applied with its defaults. B1: P and C\* are computed in the scorer from t₆'s coded tables with v0.42's functions, with a schema guard. B2: resolved by R2-D. B3: the P6 arm is restored as the pre-registrant accepted it at 8:03 am CT; its answers enter G\*_cite for HG1 to HG3b, S-P6arm reads "without the arm", the arm has its own $100 cap and its own pause at $80, runs after t₆'s window closes and is coded by v0.42's coder before Stage 1; r1 had made the arm descriptive without a recorded decision. B4: the lock order of v0.64 §10, with the anchor written after the push. S1 to S13 and N1 to N15 as listed in §20. Defaults: two models in one slot, the one with at least 81 of 90 answered calls, else pooled and labelled "model changed"; a late Stage 0 runs from the archived data with the locked code, reproduces the L3 file and is labelled "Stage 0 late"; "never collected" means no t₆ acquisition-locked tag on origin by 2027-03-31; a refusal fixed by correcting an input reruns once with a DEVIATIONS entry, and any other refusal reads UNDETERMINED. Calibration batch described as a reproducibility check, with an independent implementation check added (§9.6). Seed 134003 stays, with the seed check defined in §3.7 and its coincidences listed in §18. | Recorded in `osf/methodology/v1_34/anchor/pablo_decision_grounding_redesign.json` |
| 2026-12-13 | Four decisions on the independent final check of r3. (1) The P6 arm also sends the calls of a model stopped by one of t₆'s guards (t₆'s P2) and the calls left unsent when t₆'s window closed, under t₆'s own guards. (2) The arm's $80 approval is recorded in advance, as t₆ does with its P4, and the arm keeps its $100 stop. (3) The like-for-like two-model retest of G\* (t₄ to t₆) that t₆'s D5 asks for is added at reserved seed 134007; it is descriptive and enters no verdict. (4) Lock order: t₆, then this study, then the calibration; this study's locking commit pins t₆'s final tag names and includes t₆'s locked pre-registration as a frozen input in the manifest. | Recorded in `osf/methodology/v1_34/anchor/pablo_decision_grounding_redesign.json` (the time of day is not recorded) |
| r3 | The changes listed in §20. They apply the decisions above and reconcile text and code, with no change of threshold, bar, band, seed, count, test or verdict rule beyond §20. | §20 |
| r4, this revision | The changes listed in §20 and in `CHANGES_r3_r4.md`. They apply the final check of r3 and the four decisions of 2026-12-13, with no change of threshold, bar, band, test, verdict rule or consequence clause. Seed 134007 is the one seed taken from the reserve. | §20 |

---

## §18 Open items and checks (L1 to L13)

| Item | Status at r4 |
|---|---|
| L1 decisions | Recorded (§17) |
| L2 version number | v1.34. No tag or branch of that name exists locally or on origin (checked 2026-12-12; the tags run to v1.33) |
| L3 archived counts | Closed, seen (§1.5; computed by `osf/methodology/v1_34/prereg/l3/l3_archived_counts_v1_34.py`) |
| L4 scorer, tests, dry run, calibration | Closed in r3 and rerun at r5: the scorer, the tests (118), the dry run (13 of 13), the Stage 0 rehearsal, the calibration batch (all eight cells within 0.10) and the independent implementation check (§9) |
| L5 vendor pages and prices | Open; lock-day reads (§3.3, §11) |
| L6 HG4 input | Closed (§4.4) |
| L7 t₆'s locked text | Open until t₆ locks. Synced to t₆ r5 (branch `t6-prep-r2`, commit `52cd05fd`); every quoted t₆ clause is checked against t₆'s locked text, and t₆'s locked pre-registration joins the manifest as a frozen input (§14) |
| L8 declarations | Conformed to v1.22 Paper B and v0.64 §9 (§16); AI-use text checked at lock |
| L9 | Dropped (D7) |
| L11 calibration batch | Closed. §8 restated from the scorer's own statistic (§8); the batch at 400 worlds per cell has all eight cells within 0.10 (§9.6); the 40-world batch is kept on record |
| L12 RP2 and the t₅ half of RP1 | Closed. Run as a code check on archived data and equal to v1.22's published verdicts (§9.4) |
| L13 reading of decision 1 | Closed by the confirmation of 2026-12-12, 11:40 am CT: §3.5 and §3.6 stand as coded (§17) |
| L10 Economist input | Closed (§1.4) |
| Not computed | The S-Cited legs at t₅ on the three-provider set, which D2 puts out of this study. The S-TwoModelPC function is tested at M = 3 on the t₄ data (§9.3); its values for t₆ need t₆'s records |

**Seed check (S8).** The seeds of §3.7 were checked at r1 and r3 with `git grep -I -w` over all refs, as defined in §3.7; the lock repeats the check. Seed 134003 stays. The coincidences found, all in data files and none a seed or constant of another ref: 134003 appears in arm A's raw SEO pulls (`osf/arm_a/data/raw/pull1/*.json` on `arma-seo-prereg` and `arma-pull1-parser-fix`, commit `12d72fcb`); 134375 appears in v1.30's outputs (`sp-change-notes-prereg`, `89e03d54`); twelve more values in the 134200 to 134519 range appear in the same raw files. The independent final check of r3 also found, in the AIAS 4.0 calibration branch (local and on origin), prose in its DEVIATIONS file and in its r2 and r3 texts that names this study's seeds (134001, 134006, 134080, 134101, 134113, 134600) to say that the calibration does not use them; none is a seed use. The r2, r3 and r4 files use the seeds of §3.7 as written in the config and add no integer; 134006, reserved at r1, is the seed of the descriptive t₄ → t₆ retest of G\*_cite, and 134007, reserved, is the seed of the descriptive t₄ → t₆ retest of G\* (r4); the lock repeats the scan with both.

---

## §19 What was read (repository records only)

v0.64-prereg-r3 (§9 to §11); v1.13 pre-registration, scorer and verdicts; v1.16 §8; v1.22 pre-registration, scorer, Stage 1 output and Paper B; v0.45 pre-registration, scorer and records; v0.42 records; v1.12 unit table and verdicts; v1.28's availability record; t₆'s r5 on branch `t6-prep-r2` (commit `52cd05fd`); AIAS 4.0 pre-registration and DEVIATIONS Entry 2; the independent review of r0, the independent lock-gate review of r2 and the dated decisions of 2026-12-12; v0.64-prereg-r3 §9 and the v1.22 Paper B final for the declarations and the AI-use statement. No vendor page was fetched for r1.

---

## §20 Change log

- **r0** (commit `3072ea12`; old path `osf/grounding_redesign_draft/prereg/PRE_REGISTRATION_grounding_redesign_DRAFT_r0.md`). First draft.
- **r1** (commit `0cabca58`). Applies the independent review of r0 and the pre-registrant's decisions of 2026-12-12: no automatic lock; Google excluded from analysis with the consequences of §3 and §7; Gemini 4 Argon deprecation recorded; G\*_cite with every choice written out; HG3 through `retest_leg` with a unit test; HG3b and HG4 as downgrade-only checks; HG4's input pinned; the P6 arm widened and re-costed; the power paragraph of §8; the thirteen dry-run worlds of §9.5; the lock procedure of §14; declarations conformed to §16's sources; L3 computed and declared seen. The path moved to `osf/methodology/v1_34/prereg/PRE_REGISTRATION_v1_34.md`.
- **r2** (superseded by r3). Builds the scorer, tests, dry run, calibration batch and Stage 0 rehearsal of §9 and closes L4 for those parts. No threshold, bar, seed, count, test, verdict rule or decision of r1 changed.
  - *Added:* §9.1 file and pin tables, §9.2 guards in detail, §9.3 test list, §9.4 parity results, §9.5 results column, §9.6 calibration table, §9.6a rehearsal values, §9.7 P6 arm; the decision of 2026-12-12, 8:38 am CT in §17; open items L11 to L13.
  - *Text changed to follow the code:* (1) §7 S-House now says what the code does, the three house-portal units left out, where r1 said house matches counted as own-site hits, which the primary already does. (2) §7 S-m now names the denominator m_b, where r1 said "m smoothing". (3) §7 S-Q now describes the typographic-quote coding with the S-Q tables on both sides, which is §2.3 choice 5 and the review's S11, where r1's row said "units at the question level". (4) §9.3 item 5 counted 3⁵ = 243 rows; verdicts take four values, so the gate test has 4⁵ = 1,024 rows. (5) §9.5 states how world 134111 builds "one S1 run plus the arm". (6) §9.1 names the HG1 to HG3 functions as v1.22's `sep_test` and `retest_leg` and adds the pins of v1.13's source-class and brand-domain files and of the v0.42 coder and scorer. (7) §14 adds the manifest, anchor and dependencies tools.
  - *Open for the pre-registrant at r2 as first written:* the calibration tolerance against §8 (L11), the t₅ three-provider parity (L12) and the reading of decision 1 (L13). The next entry settles L12 and L13 and part of L11.
- **r2 amended (2026-12-12): L11 to L13 per the pre-registrant's decisions.** (L11) §8 restated from the scorer's own statistic with 400 worlds per cell (new `power_sim_scorer_v1_34_r2.py`, old script kept); the sentence on the Pearson approximation added; r1's n = 41 figures dropped. §9.6's tolerance of 0.10 unchanged; the batch rerun against the restated §8 shows cell 5 outside by 0.130, so L11 stays open. (L12) `parity_t5_v1_34.py` added and the held-back test turned on as a code check; RP1 (t₅ half) and RP2 reproduce v1.22's published verdicts; §9.4 says no Google statistic is reported. (L13) §3.5 and §3.6 unchanged; the confirmation recorded in §17 and in the decision record; one test added. Dry run (13 of 13) and tests (43) rerun. No threshold, bar, seed, count, test or verdict rule changed.
- **r2 amended (2026-12-12, 12:02 CT): calibration batch at 400 worlds per cell.** The §9.6 batch reruns at 400 worlds per cell with the fresh seed 134600 (world streams `SeedSequence(134600, spawn_key=(c, w))`, checked unused in every ref, recorded in the config). Tolerance 0.10 and the restated §8 unchanged. All eight cells are within the tolerance. The 40-world batch stays on record in its own file and in §9.6. Decision recorded in §17 and in the decision record. L11 closed.
- **r3** (2026-12-12, on the pre-registrant's "Ok" of 2:01 pm CT and t₆'s decision R2-D of 1:59 pm CT). Applies the independent lock-gate review of r2. No threshold, bar, band, seed, count, test or verdict rule changed, except where a line below says so.
  - *Blocking items.* B1: P and C\* are computed in the scorer from t₆'s coded tables with v0.42's `pi_hat` and `phi_panel`, with a schema guard (§2.3, §9.2); tests on t₄ and t₅ and a draft-column fixture (§9.3). B2: R2-D, S1 comparators on the Anthropic and OpenAI models labelled "reduced panel", S0 comparators on t₆'s full panel, no Google search-on record parsed (header, §0, §2.3, §3.3, §13, §16). B3: the P6 arm restored. r1 had made the arm descriptive, entering only through S-P6arm, without a decision of the pre-registrant recorded for it; the pre-registrant had accepted P6 on 2026-12-12 at 8:03 am CT with the arm's answers entering G\*_cite. r3 restores that: the arm enters HG1 to HG3b, S-P6arm reads "without the arm", the arm has its own $100 cap and its own pause at $80, runs after t₆'s window closes, and is coded by v0.42's coder before Stage 1; world 134111 is rebuilt as r1 worded it, one S1 run plus the arm. B4: the lock order of v0.64 §10 (§14), with the anchor after the push.
  - *Should-fix items.* S1: Stage 1's guards, the pinned t₆ tag, t₆'s inputs against git objects, `t6_hits` over every worktree, the clock refusal and the late Stage 0 (§9.2, §10). S2: the slot rule, the late Stage 0, "never collected", and the refusal rule (§3.2, §10). S3: median call times and intervals, the frozen t₄ values, the t₄ → t₆ retest at seed 134006, the served-ID comparison (§3.7, §4.3, §4.6). S4: the `hb2_retest` test, hand-built fixtures for the unit floor and the category drop, the `excluded_calls` test on archived t₄. S5: "about three times in five (0.63)", the statement that the batch checks reproducibility, and the independent implementation check (§9.6). S6: §16 conformed to the source records. S7: dependencies, the manifest wording, the model-slot record and the t₄ frozen inputs. S8: the seed check and its coincidences (§3.7, §18). S9: the text fixes of §7, §2.3 choice 8, §3.5 and §9.2. S10: the sentence of §0. S11: `redesign_go` and `lock_go` in the decision record. S12: the tag text. S13: the deposit route and the `--registration` argument.
  - *Nits.* N1 to N15: stale statuses, S-ModelChanged dropped, HG4 and MQ5, the S-Uncentred band, the commit references of §3.1 and §11, the supersession note of §17, §10 item 6, the Economist wording, the voice rewrites, internal process names removed from the text, the decision record and the scripts, the anchor writer, the dry-run records without wall-clock fields, the NOT RUN command, the constant "reduced panel" label, and the M = 2 fixture for S-TwoModelPC.
  - *Added after r2 was reviewed.* A per-unit table for Stage 0 (t₅) and for Stage 1 (t₆), §9.1. It adds no bar or verdict.
  - *Dry-run worlds.* The worlds now carry coded tables, so P and C\* come from the scorer's own computation (§9.5). To keep each world's expected verdict, the parameters of four worlds were retuned (G\*_cite tied to Presence at 0.97, tied to Consistency at 0.99 with a stronger consistency signal, the second retest world at 0.50) and the Presence noise of the generator was lowered from 0.5 to 0.2 for all worlds. Expected verdicts and world seeds are unchanged.

- **r3 amendment (2026-12-12, on the pre-registrant's approval of 4:42 pm CT).** (1) Stage 0 and Stage 1 write the per-unit table before the JSON file, and the JSON file records the table's SHA-256 as `units_sha256` (§9.1, §9.3 item 15); the AIAS 4.0 calibration pre-registration refuses a Stage 1 file without it. (2) The seed-134006 t₄ → t₆ retest was checked: t₄'s frozen values are already on Claude Fable 5.2 and GPT-6 Astra, so it is the like-for-like two-model retest and now says so (§4.3, §9.3 item 15a). (3) The P6 arm runs after t₆'s window with its own cap and never counts in t₆'s ledger (§9.7, §11). (4) The Lock slip rule states that t₆ still collects and records `on_origin` false when this study's tag is not on origin on 2027-02-11 (§10). (5) The GPT-6.2 Astra mention is now GPT-6.3 Astra, t₆'s replacement for GPT-6 Astra (§3.2, §9.5, world 134109); the kept panel stays Claude Fable 5.2 and GPT-6 Astra. No threshold, bar, band, seed, count, verdict rule or consequence clause changed. Tests rose from 74 to 77. A follow-up edit made the GPT-6.3 Astra price sentence of §11 match, marked the pause-placement figures of §11 [VERIFY AT LOCK] against t₆'s locked cost estimate, and renamed a synthetic model ID in two tests.

- **r4** (2026-12-13, on the independent final check of r3 and the pre-registrant's four decisions of that day; `CHANGES_r3_r4.md` lists every item). No threshold, bar, band, test, verdict rule or consequence clause changed; the output files that the AIAS 4.0 calibration reads keep their names, columns and keys.
  - *Blocking items.* B1: the P6 arm's trigger is one wording in §9.7, §11 and the spec, with the projection pause, the budget stops, a guard stop of one model and the close of t₆'s window as its reasons. B2: the lock-slip rule is keyed to t₆'s first call, t₆'s start-of-collection check decides and the anchor counts as part of the lock (§10, §14). B3: t₆'s scored tag is pinned in place of a commit (§3.1, §9.2, §14). B4: the S0 comparators leave out t₆'s block 4x arms (§2.3, choice 4). B5: the v0.19 bullet of §16 follows the corrected record.
  - *Items to fix before the lock.* S1: costs and the pause sentence synced to t₆ r5's estimate. S2: references to t₆ r5. S3: the lock order and t₆'s locked text as a frozen input of the manifest. S4: the UNDETERMINED record for a refusal or a lock slip. S5: the lock-slip check in the code. S6: the arm's partial runs. S7: the arm's script, DEVIATIONS entry, tag and Stage 1 check. S8: the financial-interests paragraph. S9: the archived S1 comparators at t₄ and t₅ named in §1.5 and §13. S10: no internal process names in deposited files. S11: t₆'s files compared with git objects by named path.
  - *Nits.* N1 to N9 as in `CHANGES_r3_r4.md`.
  - *Decisions of 2026-12-13.* (1) The arm also sends the calls of a model stopped by one of t₆'s guards and the calls left unsent when t₆'s window closed, under t₆'s own guards. (2) The arm's $80 approval is recorded in advance and its $100 stop stays. (3) The descriptive like-for-like two-model retest of G\* (t₄ to t₆) at seed 134007. (4) Lock order t₆, this study, the calibration.
  - *Reruns.* The tests (104), the dry run (13 of 13), the 400-world calibration batch (8 of 8 within 0.10), the independent check, the RP parity check and the Stage 0 rehearsal were rerun on the r4 scorer. Their records carry the new scorer SHA-256 and are otherwise as at r3.
- **r5** (2026-12-13, on the independent re-check of r4; `CHANGES_r4_r5.md` lists every item). No threshold, bar, band, test, verdict rule or consequence clause changed; the output files that the AIAS 4.0 calibration reads keep their names, columns and keys.
  - *Blocking item.* R1: the P6 arm's coded tables are checked at their own tag, `v1.34-p6-coding-locked`, and its raw file at `v1.34-p6-acquisition-locked` (§9.7, §9.3 item 26, spec rule 7); a call with only one of the two arm arguments refuses cleanly.
  - *Item to fix before the lock.* R2: the lock reading takes the last successful entry of t₆'s start-of-collection check before t₆'s first call, with the anchor's `recorded_utc` as the fallback; the check is read at t₆'s acquisition-locked tag or else at its scored tag (§10, §9.3 item 20).
  - *Nits.* R3 to R10 as in `CHANGES_r4_r5.md`.
  - *Reruns.* The tests (118), the dry run (13 of 13), the 400-world calibration batch (8 of 8 within 0.10), the independent check, the RP parity check and the Stage 0 rehearsal were rerun on the r5 scorer. Their records carry the new scorer SHA-256 and are otherwise as at r4.
- **r6** (2026-12-13, on the independent re-check of r5; `CHANGES_r5_r6.md` lists each item). No threshold, bar, band, test, verdict rule or consequence clause changed. The scorer and the committed records are unchanged.
  - *Nits.* Q1: a scanner test token is split so the phrase never stands whole in a committed file. Q2: §14 item 1 reads "with the header and the Status row of §1.1 naming the locked revision", and `lock_day_problems` names the line it refuses on (the header, the Status row or §14 item 1). Q3: a line reference in `CHANGES_r4_r5.md` points at `run_stage1`. Q4: `CHANGES_r5_r6.md` is added.
  - *Reruns.* The tests (118), the dry run (13 of 13), the 400-world calibration batch (8 of 8 within 0.10), the independent check, the RP parity check and the Stage 0 rehearsal were rerun and reproduce the committed records exactly.

**Reference.** The Economist (2026, December 3). Marketers are rethinking advertising for the AI age.
