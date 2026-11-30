# AIAS™ Phase 3 construct-validity synthesis (Full study list #64): convergent, discriminant, predictive and test-retest validity of the six parts of AI Availability: pre-registration (analysis plan), DRAFT r0

AIAS™ Measurement Program, Third System™. Pre-registration **DRAFT r0** (Mon 2026-11-30, US Central; branch `phase3-prereg-r0`, cut from `rehearsal-aias-5.0` at `229ac2c`, which holds the Phase 3 rehearsal scaffolding of commit `c6c8ba6`). **Not locked, not tagged, not deposited.** No statistic of this text has been computed on real data, no model was called, no outcome data was requested or read, and nothing was spent. Under the deposit convention from January 2027 (CLAUDE.md, Pablo, Wed 2026-11-25, 7:31 pm) this pre-registration locks on **OSF Registries**, with its data, code and outputs on Zenodo linked from the registration. When it locks is open question Q2 (default: before t6's first call).

**Pre-registrant:** Pablo Ulpiano González Castro

## Open questions for Pablo (r0; each with the recommended default; silence = default)

1. **Q1 Which release the synthesis follows, and when it runs.** The roadmap's PHASE S places the final synthesis "post-6.0". Under the release names of Thu 2026-11-12, 6:57 am (roadmap, "Release names"), the final validated release is **AIAS 5.0**, and the Full study list rows written before that note still say "Validated AIAS 6.0" (#49 to #51). **Default:** this text runs after the final validated release (called FVR below; AIAS 5.0 under the Nov 12 names) has its data lock and its final confirmation on t6, and after v0.43 Stage 2 has issued its verdicts. Start date follows the control panel's milestone row 20 (start Mon 2027-03-29, about Fri 2027-04-02, as read into `papers/aias_5_0/STILL_NEEDS_aias_5_0.md`, row 28); whether it moves up with 5.0 is your decision D6 there. Alternative: rename to "after AIAS 6.0" if the release names change again.
2. **Q2 When this text locks.** **Default:** before t6's first call (proposed window: not before Fri 2027-02-12 06:00 UTC; t6 DRAFT r0, header), so that every leg that reads t6 (§6, §9) and v0.43 Stage 2 (§8) is blind. Alternative: before v0.43 Stage 2's first pull (no earlier than Wed 2027-03-10, v0.43 §4.5), with every t6-based leg labelled "registered after t6 was collected".
3. **Q3 Measures of Mental and Physical Availability (#63; D3 in STILL_NEEDS).** **Default:** the external discriminant leg (§5.3) reads whatever measures #63's own pre-registration locks; if #63 has no locked measure at this text's data lock, those cells are PENDING and the overall class cannot be A (§12). Alternative: the archived candidates named in the record (v0.26 Amazon sales rank, v0.28 BRAND norms) as labelled stand-ins on their own earlier panels and categories.
4. **Q4 Keepa (Amazon sales rank).** Keepa spending is **not approved**. **Default:** no Keepa month; the sales-rank leg of §8 is "not measured", stated so in every class. Alternative: your go for one licensed Keepa month in March 2027 (account and spend, under the $100 rule, cost TBD), added to v0.43 by a dated amendment with its own hypotheses before the first Keepa pull; its result enters §8 as SECONDARY.
5. **Q5 Multiplicity.** **Default:** Holm step-down at family-wise α = 0.05 over the synthesis's own family of tests in which significance supports the claim (§11); carried source verdicts keep their words, with the adjusted p printed beside them. Alternative: no correction (the programme's practice in v0.43 and the release pre-registrations), with the number of tests printed.
6. **Q6 MTMM convergence band.** **Default:** the same trait read by two methods converges (CONFIRMED) at ρ_w ≥ 0.50 with one-sided p below its Holm threshold, fails (FALSIFIED) at ρ_w ≤ 0.30, MARGINAL between: the programme's separability bands read in the other direction (§5.2). Alternative: no verdict on the validity diagonal; values printed only.
7. **Q7 Parts that did not pass their gates in the class counts.** **Default:** every such part is shown in every table with its gate status and the same precision as a released part, and it is left out of the counts that set the overall class; sensitivity S-All6 recounts the class with all six parts (§10, §13). Alternative: count all six parts in the primary class.
8. **Q8 Coverage over three months (T6-D3 in the t6 draft).** **Default:** t6 has no Coverage block, so Coverage's three-month retest is UNDETERMINED by design and stated so (§9). Alternative: decide T6-D3 in favour of a Coverage re-ask (cost per the t6 draft).

Every number below is copied from a locked or published record opened for this draft, with its file and commit, or from the programme's master documents (CLAUDE.md, the roadmap SSOT), named as such. Dates that are not fixed by a record are "TBD" or carry the word *proposed* and their source. `[OPEN]` marks what is not known yet (§20).

## 0. Status, scope and lineage

| Field | Value |
|---|---|
| PHASE_ID | Phase 3 construct-validity final synthesis; Full study list #64 (project doc `claude/venue-plan.md`, manuscript M4: "Phase 3 synthesis (#64)"). Phase number `[OPEN]`: the next free v0.NN at the lock, as for t6. |
| PHASE_TYPE | Synthesis of locked records plus pre-registered re-analyses of unit-level scores the source studies have already written (§5, §9). **No collection, no model call, no spend** (§15). |
| Decisions of record | Roadmap SSOT v2.1, PHASE S: "Predictive validity with full six-component AIAS composite"; "Discriminant validity vs. Mental Availability and Physical Availability (the third-system claim defended at full instrument)"; "Phase 3 Construct Validity final synthesis paper". Roadmap, "Release names" (Pablo, Thu 2026-11-12, 6:57 am): Ranking did not pass its separability gate (v1.16, GATE MARGINAL) and is reported as part of Presence; AIAS 5.0 is "the third and the final validated release (not 6.0)". CLAUDE.md, "Plan for speed" (Pablo, Nov 9, 2026, 10:30 pm): "A component that fails its gate is reported and redesigned"; "final confirmation with t6 and discriminant validity". CLAUDE.md, "Amazon data" (Pablo, Nov 10, 2026): Amazon sales rank only from a licensed source (Keepa, pending his go and account) or left out. |
| Status | DRAFT r0, unlocked, written before any of these exist: the FVR's pre-registration (not drafted; STILL_NEEDS row 13), #62's and #63's pre-registrations, t6's lock and data, v0.43 Stage 2, v1.21's and v1.22's gates. |
| Locks on | `[OPEN]` (Q2). Steps at the lock: content lock, lock manifest, commit, tag `phase3-cv-prereg-r1` (name proposed), push, OSF Registries entry with its timestamp, Zenodo link for any file the entry does not hold. |
| Consumes | The locked records of §3, each read exactly as its own lock defines it, at the commit or tag named there (MQ_Inputs, §14.2). |
| Feeds forward | The Phase 3 construct-validity final synthesis paper (#64; manuscript M4 in `claude/venue-plan.md`) and its Third System™ report (Tier 1 Flagship, report design system v2). |

### 0.1 Records read for this draft

| Record | Commit or tag | What was read |
|---|---|---|
| Roadmap SSOT v2.1 and CLAUDE.md (master copies) | working copy `~/aias/Try system book/`, read-only | PHASE S; "Release names"; "Plan for speed"; "Amazon data"; deposit convention; registry table; Declarations rules |
| AIAS 3.0 release pre-registration, **locked** | `aias-3-0-prereg-r1` (`2545427`) | section list and §2 conventions, through AIAS 4.0's text |
| AIAS 4.0 release pre-registration, **locked**, conditional on v1.22 GB = PASS | `aias-4-0-prereg-r1` (`fffb9f8`) | whole text: structure, style, §2 conventions, §2.1 R1 to R5, §5.2 joint test, §6 classes, §8, §13 to §15 |
| AIAS 6.0 Preview pre-registration, locked | `aias-6-0-preview-prereg-r1` (`598990b`) | §3 to §6: the six scores, gate-state rules, S-tests, I-tests, component status, H_Structure, programme order |
| v0.43 pre-registration, locked 2026-11-11 | `v0.43-prereg-r1` | header, §2.1 to §2.7, §4.5, §4.6 |
| v0.29 scorer | `osf/v29/scripts/score_v29.py` at branch `v0.43` | verdict rule (C1, C2 ceiling 0.20, α 0.05, C3) |
| Phase 3 rehearsal (SYNTHETIC only) | `rehearsal-aias-5.0` (`c6c8ba6`) | `rehearsal/RUNBOOK_phase3_synthesis.md`, `rehearsal/scripts/rehearse_phase3_synthesis.py`, `rehearsal/RUNBOOK_final_confirmation_t6.md` |
| AIAS 5.0 still-needs list | `rehearsal-aias-5.0` (`229ac2c`) | `papers/aias_5_0/STILL_NEEDS_aias_5_0.md` (rows 13 to 28, A1 to A6, D1 to D6) |
| t6 pre-registration DRAFT r0 | `rehearsal-aias-5.0` | `osf/t6/prereg/PRE_REGISTRATION_t6_DRAFT_r0.md` (header, §1, §2.1) |
| Tag subjects of the component studies | tags `v0.42-prereg-r1` to `v1.22-prereg-r1` | one line each (§3) |
| Venue plan | project doc `claude/venue-plan.md` | Full study list numbers of M1 to M4 |

**Lineage.** Foundational: *AI Availability* (SSRN 6659000); framework: MSI Working Paper Report No. 26-132. Presence: AIAS 1.0 (SSRN 6817841), protocol v1.2 to v1.6; construct-validity baseline v0.29 (SSRN 6870778). Consistency: v0.30 to v0.37, v1.7, v1.8 (SSRN 6963359), v1.9, AIAS 2.0. Ranking: v1.10, v1.14, v1.16 (reported within Presence). Sentiment: v1.11, v1.15, v1.20, v1.21. Coverage: v1.12, v1.19, AIAS 3.0. Grounding: v1.13, v1.22, AIAS 4.0 (conditional). The release pre-registrations' structure (claims, unit sets, conventions, outcome classes fixed before the analyses, deviations policy) is followed here, with one leg per kind of validity.

### 0.2 What is already known (and therefore not tested blind here)

Carried, never re-tested (values as printed in the records named):

- **Presence, external validity (v0.29, CLAUDE.md registry):** convergent leg Presence × Google Trends ρ = 0.7411, p = 3.4e-05, n = 24 (v0.25); discriminant leg Presence × Amazon sales rank ρ = −0.0002, p = 0.998, n = 88 (v0.26); C3 = 0.7409 > 0; H_CV_Baseline CONFIRMED. v0.27 (convergent, HubSpot): H_CV3_Primary FALSIFIED (ρ = 0.29). v0.28 (discriminant, BRAND database, n = 24): H_Disc_Recognition CONFIRMED (ρ = 0.379), H_Disc_Familiarity UNDETERMINED (ρ = 0.593). Predictive validity was not claimed by v0.29 (its DEVIATIONS Entry 0).
- **Presence and Consistency on the retiring panel (AIAS 2.0, as quoted in the Preview §3.2):** ρ(C\*, P) = 0.073, 0.082, 0.189 at t1, t2, t3 (n = 55, 54, 54).
- **Ranking (Preview §3.3; roadmap):** v1.10 gate MARGINAL, ρ_w(R\*, P) = 0.275, 0.366, 0.307 at t1, t2, t3; v1.16 GATE MARGINAL; Ranking reported within Presence.
- **Sentiment (AIAS 4.0 §0.2):** v1.20 H2_Sep_Presence FALSIFIED (ρ_w = 0.477, 0.448, 0.501 at t1 to t3); v1.21 locked Tue 2026-11-24, result `[OPEN]` (about Dec 6 to 7, STILL_NEEDS row 4).
- **Coverage (AIAS 4.0 §0.2):** v1.12 gate PASS; AIAS 3.0 runs of Sat 2026-11-28 (`776099b`): H3_Cov_Joint CONFIRMED (R_adj = 0.0, n = 47), class A; data lock tag not yet made.
- **Grounding (AIAS 4.0 §0.2):** v1.13 gate MARGINAL; v1.22 GB `[OPEN]` (about Sun 2026-12-06).
- **Predictive validity:** v0.43 Stage 1 verdicts exist (`osf/v43/v43_stage1_verdicts.json` at branch `v0.43`, per the rehearsal runbook); their values were not opened for this draft and are read at the data lock.

**Not computed by anyone, to the drafter's knowledge:** a multitrait-multimethod matrix of the AIAS parts; any AIAS part other than Presence against an outside convergent or discriminant measure on the omnibus brands; any three-month retest on the newest models (t6 does not exist).

## 1. Purpose and claims

### 1.1 What the synthesis will claim (each tied to the reading that governs it)

- **K1 Convergent and discriminant validity across methods.** For each part read by two or more measurement methods, whether it agrees with itself across methods more than it agrees with other parts (Campbell–Fiske, §5.2). Governing: MTMM (§5.2).
- **K2 Validity against outside measures.** Presence converges with concurrent US search interest and every released part is distinct from Mental and Physical Availability (§5.3). Governing: EXT.
- **K3 Separate parts.** The released parts stay separable from each other on the final confirmation wave (§6). Governing: SEP (read from the FVR).
- **K4 Dissociation record.** Every pre-registered dissociation result of the programme, side by side (§7). Descriptive; no verdict of its own.
- **K5 Predictive validity.** Presence measured in November 2026 predicts the change in US search interest to March 2027, and each registered part's Stage 2 leg, as v0.43 issues them (§8). Governing: PRED.
- **K6 Stability.** Each part's test-retest record over t1 to t6, within panel, and the three-month retest on the newest models (§9). Governing: STAB.
- **K7 Parts that did not pass their gates.** Every statistic of every such part is printed with its status (§10).
- **K8 Overall.** One class, computed mechanically from EXT, MTMM, SEP, PRED and STAB (§12).

### 1.2 What the synthesis will not claim

No new score, composite or calibration (the FVR owns calibration). No statistic beyond those registered here in a confirmatory sentence (AIAS 2.0 outline R7). No causal claim about sales or market share. No sales-rank result unless Q4 is answered yes and v0.43 is amended before the Keepa pull. No generalisation beyond the five omnibus categories and the panels measured (v0.44 and v0.62 enter as descriptive breadth, §13.3). No ranking of models. No level comparison across panels (C\* on N3 is scaled with φ_max = 9, the legacy C\* with 7.2; Preview §3.2).

### 1.3 Research questions

- **RQ1 (MTMM).** Does each part read by more than one method agree with itself across methods more than with the other parts?
- **RQ2 (outside measures).** Does Presence converge with search interest, and is each released part distinct from Mental and Physical Availability?
- **RQ3 (structure).** Do the released parts stay separate on the confirmation wave?
- **RQ4 (prediction).** Do the parts predict the later change in search interest, beyond the level of search and beyond Presence?
- **RQ5 (stability).** How stable is each part over three weeks, three months and (legacy panel) five months?
- **RQ6 (failed gates).** What do the parts that did not pass their gates show on every leg above?

## 2. Units, panels, waves and conventions

- **Units.** The 112 brand units of the five omnibus registries (v0.19 audiophile headphones 16; v0.20 skincare, v0.21 cosmetics, v0.22 automotive, v0.23 premium spirits 24 each; v0.43 §2.1), keys as each source writes them, mapped through the source's own key table. No unit added, removed or renamed. NOT RATED is never imputed.
- **Panels.** Legacy six-model panel (fixed since v0.17; retiring) for t1 to t3; **N3** = Claude Fable 5.2, GPT-6 Astra, Gemini 4 Argon (AIAS 4.0 §2) for t4 to t6. Conditions S0 (no search) and S1 (the provider's own web search).
- **Waves.** t1: the omnibus categories' own collections (v0.19 to v0.23; May 2026). t2: v0.34 (June 2026). t3: v0.41 (collected 2026-11-09, v0.43 §2.1). t4: v0.42 (from 2026-11-11). t5: v0.45 (first call not before 2026-12-03 06:00 UTC). t6: phase number `[OPEN]`, target 2027-02-12 (v0.42 §6, as quoted in the t6 draft).
- **ρ_w, floors, permutation, bootstrap, bands.** As AIAS 3.0 §2 and AIAS 4.0 §2 (locked): v1.12's pooled within-category Spearman, ranks centred on each category's mean rank, function imported unchanged; a category enters with ≥ 5 units; UNDETERMINED below 30 units pooled or 3 categories; 10,000 permutations within category; 10,000 bootstrap resamples, 95% percentile interval, report only, with AIAS 4.0 §2.1 R2's rules for non-finite draws. Separability bands: |ρ_w| ≤ 0.30 CONFIRMED, ≥ 0.50 FALSIFIED, MARGINAL between.
- **Predictive statistic.** v0.43's ρ_pw|Z and verdict rule, unchanged (§8).
- **Reproduction tolerances.** AIAS 4.0 §2.1 R1 (keys, flags, labels and n exact; unit scores within 10⁻⁹; re-computed statistics within 0.01, strict).
- **Seeds.** 640001 to 640020 (MTMM, §5.2, in the order of the cells listed at the data lock), 640021 to 640040 (outside measures, §5.3), 640041 to 640060 (descriptive retests, §9.3), 640061 to 640080 (sensitivities, §13.1, in that order), 640090 (bootstrap). **Checked Mon 2026-11-30:** `git grep -I -w -E "6400[0-9]{2}"` over every local branch and tag finds such numbers only inside two raw answer files (`osf/methodology/v1_12/data/v112_raw.jsonl`, `osf/v40/data/v40_raw.jsonl`), never as a seed.
- **Orientation.** Each score keeps its source's orientation; signs reported; verdicts use |ρ_w| unless a rule states a direction.

## 3. Input studies (every one by its code)

Codes are the roadmap's where it names them; the others come from CLAUDE.md's registry, the tag list, `STILL_NEEDS_aias_5_0.md` and `claude/venue-plan.md` (Full study list numbers), named in the Source column. Nothing is added that these records do not name. A study listed here is read only through its own locked outputs; "exists" means at r0.

### 3.1 Construct-validity legs (Presence baseline and outside measures)

| Code | What it supplies | Leg | Exists at r0 | Source of the code |
|---|---|---|---|---|
| v0.25 | Presence × Google Trends (convergent; `osf/v25/v25_verdicts.json`, only on branch `v0.36`) | §5.3, §7 | yes | roadmap |
| v0.26 | Presence × Amazon sales rank (discriminant; archived, scripted browsing, method not repeated) | §5.3 (carried only) | yes | roadmap |
| v0.27 | Presence × HubSpot (convergent; FALSIFIED) | §5.3 (carried) | yes | roadmap |
| v0.28 | Presence × BRAND database (discriminant) | §5.3 (carried) | yes | roadmap |
| v0.29 | Campbell–Fiske baseline binding v0.25 and v0.26; its scorer is the per-cell rule of §5.3 | §5.3 | yes | roadmap |
| #67 | Combined v0.27 + v0.28 paper (`origin/v0.27-28-combined`, drafted) | §5.3 (carried) | drafted | venue plan; rehearsal runbook |
| #63 | Discriminant validity against Mental and Physical Availability | §5.3 | **no** (not pre-registered; measures `[OPEN]`, D3) | roadmap PHASE S; STILL_NEEDS A3 |

### 3.2 Parts: instruments, gates and releases

| Part | Codes | Gate as recorded at r0 | Status for this text (§4) |
|---|---|---|---|
| Presence | AIAS 1.0; protocol v1.2 to v1.6 | published component | anchor |
| Consistency | v0.30 to v0.37; v1.7 (CV-CPC, negative result); v1.8 (φ); v1.9 (C\*; two-component calibration, dissociation gate); AIAS 2.0 (#65) | AIAS 2.0 outcome class A (Preview §4.1) | released |
| Ranking | v1.10 (Paper A, #1 to #5); v1.14 (modal position); v1.16 (co-mention precedence, "the last measure"); Paper B #6 to #11 recorded as closed | v1.16 GATE MARGINAL | reported within Presence (did not pass) |
| Sentiment | v1.11 (Paper A); v1.11 Paper B (human labels, tag `v1.11-paperB-prereg-r1`; labels on hold, STILL_NEEDS row 4); v1.15 (Sentiment on t4); v1.20 (separability from Presence FALSIFIED); v1.21 (redesign, co-mention tone, confirmed blind on t5) | v1.21 `[OPEN]` | pending |
| Coverage | v1.12 (Paper A, #29 to #31); v1.19 (Paper B); AIAS 3.0 (#12, #13) | v1.12 PASS | released (AIAS 3.0) |
| Grounding | v1.13 (Paper A, #41 to #43); v1.22 (Paper B, #44 to #48); AIAS 4.0 (#25, #27; conditional on GB = PASS) | v1.13 MARGINAL; v1.22 GB `[OPEN]` | pending |
| Six-part structure | AIAS 6.0 Preview (#68); four- and five-score dissociation (#26, #38); FVR (AIAS 5.0: #37, #39; #49 to #51 in the Full study list's pre-Nov-12 wording) | Preview data lock TBD (about Dec 4 to 5) | §6 |

### 3.3 Waves, predictive validity and breadth

| Code | What it supplies | Leg | Exists at r0 |
|---|---|---|---|
| v0.19 to v0.23 (t1) | the omnibus registries and first wave | §9 | yes |
| v0.34 (t2) | first two-wave retest on the legacy panel | §9 | yes |
| v0.41 (t3) | five-month retest; last legacy wave | §9 | yes |
| v0.42 (t4, #58) | baseline on N3; bridge tests H_Gen_Presence, H_Gen_Phi (t3 to t4) | §5.2, §9 | yes |
| v0.45 (t5, #59) | three-week retest on N3 | §9 | locked; collects from 2026-12-03 |
| t6 (#61) | three-month retest on N3; FVR confirmation wave | §6, §9 | DRAFT r0; phase number `[OPEN]` |
| v0.43 (#60; Presence and Consistency part of #62) | Stage 1 (past data) and Stage 2 (prospective) predictive validity against search interest; component amendments (Coverage: AIAS 3.0 Appendix A; Grounding: AIAS 4.0 Appendix A, conditional) | §8 | Stage 1 yes; Stage 2 pulls from 2027-03-10 |
| #62 | predictive validity on the monthly snapshots | §8 | **no** (pre-registration proposed by about Fri 2026-12-18, STILL_NEEDS row 21) |
| #14, #40 | predictive-validity updates with three and five scores | §8 | `[OPEN]`: whether they are separate studies or the v0.43 amendments |
| Keepa month | Amazon sales rank, one licensed month in March 2027 | §8 | **no; spending not approved** (Q4) |
| v0.44 (#57), v0.62 (#52, #53), v0.63 (#54), v0.65 (#55), v1.17 | industry breadth, non-English, panel construction, cross-cultural identity load, runs needed | §13.3 (descriptive) | locked (tags) |
| v0.40 (#66) | flagship categories; search-on arm for Grounding (STILL_NEEDS A6) | §13.3 (descriptive) | collected |

## 4. Status of each part at the synthesis's data lock

Each part's status is read, never decided here, from the last record issued before this text's data lock:

| Status | Rule | In tables | In class counts (§12) |
|---|---|---|---|
| **ANCHOR** | Presence (AIAS 1.0) | every table | yes |
| **RELEASED** | in the score set of a published release (AIAS 2.0, 3.0, 4.0 or the FVR) | every table | yes |
| **DID NOT PASS** | its last gate is FAIL, FALSIFIED or MARGINAL with no later completion (Ranking today; Sentiment if v1.21 does not pass; Grounding if GB is not PASS and nothing later completes it) | every table, same precision, with its gate and paper named (§10) | no (sensitivity S-All6 counts it) |
| **PENDING** | no gate issued by the data lock | named with "pending"; no statistic computed for it | no |

Released parts keep the release's own labels (for example "provisional" or "AI-judged; human-label check pending" where that release prints them). A part released with a conditional label (AIAS 4.0 W10 for Grounding) carries that label in every sentence of this synthesis.

## 5. Convergent and discriminant validity

### 5.1 The matrix

**Traits.** The six parts: P, C\*, R\*, S, Cov\*, G\*, each the unit-level score its own source writes (Preview §3 for definitions).

**Methods inside the programme.** M_L: the legacy six-model panel without search at t3 (collected 2026-11-09). M_N0: N3 without search at t4 (from 2026-11-11). M_N1: N3 with search at t4. The two panels were read two days apart, so M_L against M_N0 is close to concurrent; the time gap is a limitation (§16), and the cross-panel agreement of P and C\* is the subject of v0.42's bridge tests (H_Gen_Presence, H_Gen_Phi), whose verdicts are carried beside the cells.

**A cell exists** only where a locked source has written a unit-level score for that trait under that method (for example: P and C\* under M_L and M_N0; R\* under M_N0 and M_N1, v1.13 H4; G\* under M_N1 only; Cov\* under its own S0 collection on N3, treated as M_N0; S under M_L from v1.11 and under M_N0 only if v1.15 or v1.21 writes one). The synthesis computes no score. A trait with one method is "single method" in every MTMM row, and its MTMM reading is UNDETERMINED by construction. The list of existing cells is written to `outputs/` before any correlation is computed, and the family of §11 is fixed from it.

### 5.2 Campbell–Fiske criteria on the matrix (MTMM; Q6)

For each trait T with two or more methods, on each method pair (m1, m2):

- **CF1 Validity diagonal.** ρ_w(T_m1, T_m2) on the units rated under both. **CONFIRMED** iff ρ_w ≥ 0.50 and its one-sided permutation p is below its Holm threshold (§11); **FALSIFIED** iff ρ_w ≤ 0.30; **MARGINAL** otherwise; **UNDETERMINED** below the floor.
- **CF2 Heterotrait-heteromethod.** |ρ_w(T_m1, T_m2)| exceeds |ρ_w(U_m1, T_m2)| and |ρ_w(T_m1, U_m2)| for every other trait U with a cell in both methods. Pass iff no violation; violations are listed with their values.
- **CF3 Heterotrait-monomethod.** |ρ_w(T_m1, T_m2)| exceeds |ρ_w(T_m, U_m)| for every other trait U within m1 and within m2. Pass iff no violation; violations listed.
- **CF4 Same pattern across methods.** The heterotrait correlations within each method, as vectors over the same trait pairs, printed side by side with their Spearman correlation. Descriptive only: with at most six traits the vectors are too short for a verdict.

**Per-trait MTMM reading.** CONFIRMED iff CF1 is CONFIRMED on every method pair and CF2 and CF3 pass. FALSIFIED iff CF1 is FALSIFIED on any method pair, or CF3 fails (another part agrees with T within one method more than T agrees with itself across methods). UNDETERMINED iff a CF1 is UNDETERMINED and nothing is FALSIFIED. MARGINAL otherwise. **MTMM (overall)** is CONFIRMED iff every ANCHOR or RELEASED trait with two or more methods is CONFIRMED; FALSIFIED iff Presence's reading is FALSIFIED; UNDETERMINED iff Presence's reading is UNDETERMINED; MARGINAL otherwise.

### 5.3 Outside measures (v0.29's frame extended to every part)

**Measures.** Convergent: concurrent US search interest, the level L at W(2026-11-07) from v0.43's Stage 2 pulls (v0.43 §2.1; the same quantity as its check MC_Concurrent). Discriminant: one Mental Availability measure (MA) and one Physical Availability measure (PA), as #63 locks them (Q3). Each part is read under the method of its own released score (P, C\*, Cov\* under M_N0 at t4; G\* under M_N1).

**Per-cell rule.** Presence: v0.29's locked rule, applied by its own `score()` imported unchanged, once with MA and once with PA as the discriminant referent: CONFIRMED iff C1 (ρ_w(P, L) significant at its Holm threshold) and C2 (|ρ_w(P, MA or PA)| < 0.20 and p ≥ 0.05) and C3 = |ρ_conv| − |ρ_disc| > 0; FALSIFIED iff C3 ≤ 0; PARTIAL otherwise. Every other part: no convergent direction is predicted (none is registered in the programme), so ρ_w(part, L) is printed as descriptive; its discriminant cells read **CONFIRMED** iff |ρ_w| < 0.20 and p ≥ 0.05, **FALSIFIED** iff |ρ_w| ≥ 0.50, **MARGINAL** otherwise, UNDETERMINED below the floor. The discriminant condition is not Holm-corrected (§11): a correction would make it easier to pass.

**EXT (overall).** PENDING iff #63 has no locked measure at the data lock (then only C1 for Presence is read, and EXT cannot be CONFIRMED). CONFIRMED iff both Presence cells are CONFIRMED and every RELEASED part's MA and PA cells are CONFIRMED. FALSIFIED iff a Presence cell is FALSIFIED (Campbell–Fiske inversion) or any RELEASED part is FALSIFIED against MA or PA. UNDETERMINED iff Presence's C1 is undefined. PARTIAL otherwise. The archived legs (v0.25 to v0.29, #67) are printed beside EXT as the earlier record on other panels and categories; they do not enter EXT.

## 6. Separability across the parts (read from the final confirmation)

The FVR owns the five-score (or four-score, its D1) dissociation and its confirmation on t6 (STILL_NEEDS rows 13 and 19, A2 and B5). This text computes no new structure test; it reads:

- **SEP1** each release's own joint test, as last issued: AIAS 3.0 H3_Cov_Joint; AIAS 4.0 H4_G_Joint (if run); the FVR's joint test of its added part and its t6 confirmation, under the names its pre-registration gives them (`[OPEN]`: not drafted);
- **SEP2** the Preview's H_Structure and component statuses (Preview §6.4, §6.5), as issued, with every addendum;
- **SEP3** the pairwise S-tests between released parts on the confirmation wave, as the FVR prints them.

**SEP (overall).** CONFIRMED iff every released part's joint test on the final confirmation wave is CONFIRMED; FALSIFIED iff any is FALSIFIED; UNDETERMINED iff any is UNDETERMINED and none FALSIFIED; MARGINAL otherwise. If the FVR's pre-registration names no confirmation-wave joint test for a released part, that part's last issued joint test is read, labelled "one week of answers". The Preview's verdict is printed beside SEP and never sets it (the Preview is provisional by its own §5).

**Parts that did not pass.** Their S-test rows against the released parts, as printed by the Preview (`descriptive_marginal_pairs` and its appendix table) and by their own papers, are printed in the same table, labelled with their gate (§10).

## 7. Dissociation record (descriptive)

One table, one row per pre-registered dissociation result, with its code, statistic, n, verdict and paper, in programme order (Presence → Consistency → Ranking → Sentiment → Coverage → Grounding; Preview §4.5). Rows at r0 (values read at the data lock from each source): v1.7 (CV-CPC not independent of Presence); v1.8 (H_MeanIndependent); v1.9's dissociation gate; AIAS 2.0's ρ(C\*, P) at t1 to t3; v0.33 and v0.34 (saturation results); v0.35 (gate UNDETERMINED); v0.37 (identity load does not moderate Consistency); v1.10 and v1.16 (Ranking gates); v1.20 and v1.21 (Sentiment); v1.12 and v1.19 (Coverage); v1.13 and v1.22 (Grounding); #26 and #38 (multi-score dissociation); AIAS 3.0, AIAS 4.0, the Preview and the FVR (joint tests). No verdict of its own; it sets nothing in §12. Its purpose is that a reader sees every separation result in one place, failures included.

## 8. Predictive validity

**Inputs, each read as its own lock defines it.**

- **PRED1 (PRIMARY for this leg).** v0.43 `H_Pred_Presence_Confirm`: Presence at t3 predicts the change in search interest from W(2026-11-07) to W(2027-03-06), controlling the November level (v0.43 §2.4). Result not before Fri 2027-03-12 (three pulls, the first no earlier than Wed 2027-03-10; v0.43 §4.5).
- **PRED2 (SECONDARY).** v0.43 `H_Pred_Presence_Confirm_SA`, `H_Pred_Presence_NewPanel`, `H_Pred_Consistency_Confirm` (§2.5 there); the component legs added by dated amendment (§2.6 there): Coverage (AIAS 3.0 Appendix A), Grounding (AIAS 4.0 Appendix A, void unless GB = PASS), Sentiment only if eligible (`[OPEN]`, STILL_NEEDS row 22). Each component leg has Z = {L, P_new}, so it asks whether the part predicts beyond search level and Presence.
- **PRED3 (record).** v0.43 Stage 1 (#60): `H_Pred_Presence`, `H_Pred_Presence_SA`, `H_Pred_Presence_Momentum`, `H_Pred_Consistency`, retrospective, printed as issued.
- **PRED4.** #62 (monthly snapshots), only under its own pre-registration, locked before the snapshot it analyses; if it is not locked by this text's lock, PRED4 is "not registered" and absent.
- **PRED5 Sales rank.** Only through a licensed Keepa month (Q4), which needs Pablo's go for the account and the spend and a dated v0.43 amendment before the pull (v0.43 §4.6; AIAS 4.0 §8). Without that go: "not measured", printed in every class. Archived v0.26 values are never re-used as a predictive outcome.

**Verdicts.** v0.43's rule, unchanged: CONFIRMED if ρ_pw|Z ≥ 0.15 and p < 0.05; FALSIFIED if the upper end of the 90% bootstrap interval is below 0.10; MARGINAL if ρ_pw|Z > 0 and p < 0.10 and neither of the above; UNDETERMINED otherwise; REVERSED added when ρ is negative with two-sided p < 0.05. Flags of v0.43 §2.7 ("criterion doubtful", "outcome unreliable", "mostly plain search terms") travel with every verdict.

**PRED (overall)** = PRED1's verdict, with Holm (§11) applied to PRED1's one-sided p: a CONFIRMED whose adjusted p is ≥ 0.05 reads MARGINAL in this synthesis, and v0.43's own word is printed beside it. PRED2 to PRED5 are reported beside PRED and never set it.

## 9. Test-retest across t1 to t6

### 9.1 Pairs

The panel changed between t3 and t4, so retests are read within panel; the t3 to t4 pair is a bridge across panels.

| Pair | Interval | Panel | Registered test (carried) |
|---|---|---|---|
| t1 → t2 | about three weeks | legacy | v0.34 (CV-CPC temporal stability; Presence temporal stability) |
| t2 → t3, t1 → t3 | about five months | legacy | v0.41 (co-primary tests on φ and recall Presence) |
| t3 ↔ t4 | two days, two panels | bridge | v0.42 H_Gen_Presence, H_Gen_Phi |
| t4 → t5 | about three weeks | N3 | v0.45's component legs; v1.21 H4 (Sentiment); v1.22 HB2 (Grounding) |
| t4 → t6, t5 → t6 | about three months | N3 | the t6 pre-registration (#61; DRAFT r0); v1.22 HB45 (Grounding, Stage 2) |

### 9.2 Readings

Each registered test is carried with its word, statistic and n. **STAB per part** (ANCHOR and RELEASED parts; DID NOT PASS parts printed the same way, §10): **STABLE** iff its three-month N3 retest (t4 → t6) is CONFIRMED in its source; **SHORT-TERM ONLY** iff t4 → t5 is CONFIRMED and t4 → t6 is not CONFIRMED and not FALSIFIED; **NOT STABLE** iff t4 → t5 or t4 → t6 is FALSIFIED; **UNDETERMINED** otherwise, including a part that t6 does not measure (Coverage under T6-D3's default; Q8). The legacy five-month record (t1 → t3) of P and C\* is printed beside STAB as history on the retiring panel and does not set it. **STAB (overall)** is CONFIRMED iff every ANCHOR or RELEASED part that t6 measures is STABLE; FALSIFIED iff Presence is NOT STABLE; MARGINAL otherwise; UNDETERMINED iff Presence is UNDETERMINED.

### 9.3 Descriptive retests

Where a pair has no registered test for a part but both waves carry its written unit scores, ρ_w is printed (seeds 640041 to 640060), labelled "descriptive; no registered test", and never enters a reading.

## 10. Parts that did not pass their gates

The programme rule is that a part that fails its gate is reported and redesigned (CLAUDE.md, "Plan for speed"). In this synthesis such a part:

1. appears in every table of §5 to §9 that holds a cell for it, with the same statistics, precision and seeds as a released part, and with its gate word and paper beside its name (for Ranking: "reported within Presence; v1.16 GATE MARGINAL");
2. keeps its own negative papers cited where its rows appear (v1.7 for CV-CPC; v1.10 and v1.16 for Ranking; v1.20 and, if it does not pass, v1.21 for Sentiment; v1.13 and v1.22 for Grounding if GB is not PASS);
3. gets no verdict that its own studies did not register, and no promotion: a favourable statistic here is labelled "descriptive" and is a lead for a future pre-registered study;
4. is left out of the counts that set EXT, MTMM, SEP and STAB and the class (Q7 default), and is counted in sensitivity S-All6 (§13.1), whose class is printed beside the primary one with the same prominence;
5. is named in the paper's abstract with its status when the class is computed without it.

Ranking's six Paper B studies (#6 to #11) are listed as closed with the roadmap's note of Thu 2026-11-12; none is run for this synthesis.

## 11. Multiplicity (Q5)

**Family.** Every test computed by this synthesis in which significance supports the claim: each CF1 cell (§5.2), Presence's C1 against L (§5.3), and PRED1 (§8). The family is listed and frozen in `outputs/` from the cells that exist (§5.1) before any p is read; its size m is printed.

**Correction.** Holm step-down at family-wise α = 0.05 on the one-sided p-values. A test passes its significance condition only at its Holm threshold. v0.29's `score()` is called with the Holm-adjusted p of C1 in place of the raw p.

**Not corrected.** (a) Discriminant conditions (p ≥ 0.05): correcting them would make a discriminant claim easier to pass, so they use the raw p. (b) Band verdicts based on effect size alone (separability, R_adj): as in the release pre-registrations (AIAS 4.0 §13 item 10). (c) Carried source verdicts: printed with their own words; where a carried test is also in the family (PRED1), both its source word and its adjusted reading are printed.

**Reporting.** Every raw and adjusted p, every test, every cell, whatever the outcome.

## 12. Overall class, decision rules and what each outcome would mean

### 12.1 Governing readings

EXT (§5.3), MTMM (§5.2), SEP (§6), PRED (§8), STAB (§9.2). K4 (dissociation record) and §10's rows set nothing.

### 12.2 Classes (CLASS, HEADLINE), computed mechanically at the data lock, top to bottom

| Class | Condition | HEADLINE (paper) | What it would mean | What follows |
|---|---|---|---|---|
| **C** | EXT FALSIFIED, or SEP FALSIFIED, or MTMM FALSIFIED | none: **drafting pauses** | A core part of the construct claim fails on the full instrument: Presence agrees with an outside measure of Mental or Physical Availability at least as much as with search interest, or a released part overlaps an outside measure or another released part at the falsification band, or Presence does not agree with itself across panels and conditions. The third-system claim would then rest on fewer parts, or on none, at the full instrument. | Claude writes a one-page options memo (for example: publish the synthesis with the failure as its headline; return the overlapping part to redesign; a further wave); a change of direction, so Pablo decides. Publication of the result with the same prominence is not optional (§17). |
| **U** | EXT is PENDING or UNDETERMINED **and** PRED is UNDETERMINED | "The parts of AI Availability are [k] separable readings on the newest models; their validity against outside measures could not yet be determined: [cause]." | The programme has evidence about the parts' internal structure and stability and little about how they relate to the world outside the answers. | The paper states the missing legs and their dates; #63 or #62 becomes the next study. |
| **B** | not C or U, and at least one of EXT, MTMM, SEP, PRED, STAB is not CONFIRMED | "AI Availability's [k] released parts meet [the legs that are CONFIRMED]; [each other leg] is [MARGINAL / PARTIAL / UNDETERMINED / PENDING] ([statistic])." | The construct claim holds on the named legs and is partial or open on the others; the paper says which, with values, so that a small shortfall can be told from a large one. | Every non-CONFIRMED leg becomes a named limitation and a candidate for a follow-up study; the claim carries "partly" where SEP or EXT is not CONFIRMED. |
| **A** | EXT, MTMM, SEP, PRED and STAB all CONFIRMED | "AI Availability's [k] released parts are separate readings of a brand that agree with themselves across panels and over three months, stand apart from Mental and Physical Availability, and November Presence predicted the change in search interest to March." | The full Phase 3 claim on the full instrument: the parts measure what they claim, separately from each other and from the two established kinds of availability, and Presence carries information about later search behaviour. | Full claim set; the synthesis supports the third-system claim as defended at the full instrument (roadmap PHASE S). |

[k] is the number of ANCHOR and RELEASED parts at the data lock. The likely outcome, stated now so that it cannot be argued after the fact: with #63's measures open, Keepa not approved and Coverage absent from t6, **class B or U is more likely than A** at r0's state of the record.

### 12.3 Rules in every class

- **W1** Every part that did not pass is named in the abstract with its status (§10, item 5).
- **W2** Predictive sentences name the outcome ("the later change in US search interest"); the sales-rank leg is named as "not measured" unless Q4 is answered yes.
- **W3** Status words follow each release (Presence and released parts as the releases word them; never "validated" for a part whose release did not call it so).
- **W4** Sensitivities and descriptives never change a reading or the class.
- **W5** No unregistered statistic in a confirmatory sentence; anything else is labelled exploratory and listed in the data lock before it is computed.
- **W6** S-All6's class is printed beside the primary class in the abstract when they differ.
- **W7** The legacy record (t1 to t3; v0.25 to v0.29) is described as on the retiring panel and earlier categories.

## 13. Sensitivities and descriptives

### 13.1 Sensitivities (reported beside every reading; never change one; every label change listed)

SA without Denon; S-COI without the six COI-flagged units (as AIAS 4.0 §10.1); SC leave one category out; S-Defunct without the five defunct automotive brands (v0.43 §2.8 item 2); S-Q the straight-quote coding where the source provides it (AIAS 3.0 §10.2); S-All6 every part counted in EXT, MTMM, SEP, STAB and the class (§10); S-NoLegacy MTMM without method M_L. Seeds 640061 to 640067 in this order. Floors as the primary; below a floor the value is printed, labelled "below the floor, descriptive", with verdict UNDETERMINED (AIAS 4.0 §2.1 R5).

### 13.2 Descriptives (no verdicts)

D1 the full MTMM matrix with n per cell; D2 the status table of §4; D3 rated counts per part and category; D4 the dissociation record (§7); D5 every retest pair per part (§9); D6 the predictive table (§8) with v0.43's flags.

### 13.3 Breadth (descriptive)

Results of v0.44 (industry breadth), v0.62 (non-English), v0.63 (panel construction), v0.65 (cross-cultural identity load), v1.17 (runs needed) and v0.40 (flagship categories) are summarised with their own words and papers, as evidence of how far the omnibus results travel. They enter no reading.

## 14. Order of operations, checks and dates

### 14.1 Before any synthesis statistic

1. This text locked and registered (Q2). 2. Every input of §3 that a reading needs exists at its own lock or data-lock tag, or is declared PENDING. 3. The FVR's data lock exists (`aias-5-0-data-locked` under the Nov 12 names; about Sat 2027-03-13, *proposed*, STILL_NEEDS row 24). 4. v0.43 Stage 2 verdicts exist (not before Fri 2027-03-12). 5. A scorer `score_phase3_cv.py` written to the locked text and tested on synthetic data only; the rehearsal's stand-in (`rehearsal/scripts/rehearse_phase3_synthesis.py`) is a starting point and is not this text's scorer (its overall rule was a stand-in).

### 14.2 Checks (each halts unless stated)

MQ_Lock (tag, registration and manifest unchanged); MQ_Blind (the registration's timestamp precedes t6's first call under the Q2 default, else the t6 legs carry the label of Q2's alternative and a DEVIATIONS entry is written; does not halt); MQ_Inputs (every input read with `git show` at its commit, blob and SHA-256 logged; v0.25's verdict file read from branch `v0.36`); MQ_Parity (every carried statistic that this text re-computes reproduces under AIAS 4.0 §2.1 R1); MQ_Cells (the list of existing MTMM cells written before any correlation); MQ_Family (the Holm family frozen before any p is read); MQ_Concurrent (AIAS 4.0 §2.1 R4: no run beside a collection, a paid judge run or another release scorer).

### 14.3 Runs and data lock

`--mtmm`, `--external`, `--retest`, `--read` (carried readings) and `--class`, each once, each refusing to overwrite its output. Tag `phase3-cv-data-locked` (name proposed): the class computed mechanically and written before any chart or text. A source verdict issued after the data lock enters only by dated addendum before the paper lock; both classes stay on record.

### 14.4 Dates (fixed dates cited; the rest derived or TBD)

| Date | Step | Source |
|---|---|---|
| Mon 2026-11-30 | DRAFT r0 (this file) | this branch |
| about Fri 2026-12-18 (*proposed*) | #62 pre-registration | STILL_NEEDS row 21 |
| about Fri 2027-01-08 (*proposed*) | #63 pre-registration | STILL_NEEDS A3 |
| TBD, before t6's first call (Q2 default) | **lock** on OSF Registries | Q2 |
| not before Fri 2027-02-12 06:00 UTC (*proposed* window) | t6 collection | t6 DRAFT r0 header |
| Wed 2027-03-10 to Fri 2027-03-12 | v0.43 Stage 2 pulls; result not before Fri 3/12 | v0.43 §4.5 |
| TBD (Q4) | Keepa month, only on Pablo's go | CLAUDE.md, "Amazon data"; STILL_NEEDS row 20 |
| about Fri 2027-03-19 (Pablo's target) | FVR ships | STILL_NEEDS header and row 27 |
| start Mon 2027-03-29, about Fri 2027-04-02 | synthesis data lock and paper | control panel milestone row 20, as read into STILL_NEEDS row 28; D6 open |
| ~2027-05-14 | the Full study list's date for #64 (pre-Nov-12) | STILL_NEEDS, "Program dates" |

## 15. Cost

No paid model call and no collection: $0; the $100 rule is not engaged. v0.43's SerpAPI pulls belong to v0.43. A Keepa month (Q4) is not approved; if approved, its cost (TBD) sits under the $100 rule with a pause at $80, in its own amendment.

## 16. Limitations

1. **Few methods per part.** Grounding is read only with search on and Coverage only in its own collection, so their MTMM readings are UNDETERMINED by construction. 2. **Panel and time move together** between t3 and t4 (two days apart). 3. **Outside measures are open** (#63) and may sit on other brands or dates than the omnibus. 4. **One predictive outcome** (search interest), one prospective window, about 105 units in five strata; v0.43 states about 80% power for ρ = 0.25 and about 40% for ρ = 0.15. 5. **No sales outcome** without Keepa. 6. **Five categories, US English, three providers** for the confirmatory legs. 7. **Parts at different maturity:** some released with conditional labels; Sentiment's human-label check is on hold. 8. **Inputs already public:** most carried statistics are published; only the MTMM matrix, the parts' outside-measure cells and the class are new. 9. **The FVR is not pre-registered** at r0, so SEP's exact inputs are fixed by reference to it. 10. **Holm is conservative** for a family of correlated tests.

## 17. Deviations policy

As AIAS 4.0 §14: `anchor/DEVIATIONS.md` opens with Entry 0 (ex ante record); after the lock every change is a dated entry; tests, bands, floors, seeds, family, readings, class rule and wording rules do not change; an unfavourable class is published with the same prominence as a favourable one; a published correction gets a corrections-log row the same day.

## 18. Declarations

### Conflict of interest {-}

This synthesis selects no brands and makes no collection; it reads the records of the studies it synthesises. The declaration of Coverage Paper A (Methodology v1.12, revision of November 2026; `papers/v1_12/v1_12_ssrn_paper_draft.md` at `86b929a`), as reproduced in the locked AIAS 4.0 pre-registration (§15 there, tag `aias-4-0-prereg-r1`), covers all five registries and every item of record, and is reproduced here unchanged. Any outside measure locked by #63 and any Keepa product mapping get their own COI screen (DEVIATIONS Entry 0) before use.

> The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. Samsung does not market brands in skincare, cosmetics, passenger cars or premium spirits. In audiophile headphones, Samsung's subsidiary Harman International owns brands in the category; v0.19 substituted Denon for AKG before its pre-registration lock because AKG's parent, Harman International, is a Samsung subsidiary. This study performs no new brand selection: it uses the registries fixed in v0.19--v0.23, and each keeps its source-phase handling. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands --- Harman International (audio systems), Samsung SDI (battery cells) and Samsung Display (infotainment) --- characterized in the source phase as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B). Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. Source: HARMAN press release, Business Wire, September 23, 2025. Every gate statistic is also reported without Denon (sensitivity S10). Cheil Worldwide, a marketing company of the Samsung group in which Samsung Electronics holds 28.43%, or its agency Iris has done advertising, public-relations or search-marketing work for five registry brands: Chevrolet (for GM Korea, 2017), BMW (UK consumer public relations, 2018), Bentley (experiential agency of record in the Americas from 2021), Jack Daniel's (UK digital agency from 2022, since replaced) and Eucerin (search marketing for Beiersdorf from 2024) (conflict-of-interest screen of v0.62, DEVIATIONS Entry 0, Part F). These five brands stay in every analysis as locked. The situation questions name no brand; headphone situations stay inside audiophile listening, because consumer, sport and true-wireless uses are where Samsung-owned brands compete. Brands outside the registries named in answers, which may include Samsung-owned brands, are not scored and their mentions are not counted. Acquisition, coding and scoring are automated against the locked registries, and the pre-registration was locked and deposited before any v1.12 call. Samsung Electronics had no role in the design, conduct, analysis or reporting of this work.

In this synthesis Denon and the five agency-tie brands stay in every analysis; every reading is also reported without Denon (SA) and without all six (S-COI). All statistics are computed automatically from locked inputs under this pre-registration.

### Funding {-}

Self-funded. No external funding supported this research.

### Ethics {-}

Not applicable; no human subjects. The synthesis analyses scores computed from responses of large language models queried under their public interfaces, and published outside measures.

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.

## 19. Files and lock steps

**In r0 (Mon 2026-11-30):** this file only, at `osf/phase3_cv/prereg/PRE_REGISTRATION_phase3_cv_DRAFT_r0.md` on branch `phase3-prereg-r0`. No scorer, no outputs, no DEVIATIONS file, no tag, no deposit. **Before the lock:** r1 after Pablo's answers to Q1 to Q8 and after the FVR's pre-registration exists (SEP's inputs re-pointed to its names); `anchor/DEVIATIONS.md` Entry 0; a synthetic precision note for CF1 at the expected cell sizes (seed 640090), as AIAS 4.0 §5.2 did for its joint test. **At the lock:** lock manifest, commit, tag, push, OSF Registries entry. **After the lock:** `scripts/score_phase3_cv.py` and tests on synthetic data; outputs under `osf/phase3_cv/outputs/`.

## 20. Open items and gaps at r0

- **Naming.** The FVR is AIAS 5.0 under the Nov 12 release names; the roadmap's PHASE S and the Full study list still say "post-6.0" and "Validated AIAS 6.0" (Q1).
- **Not yet pre-registered:** the FVR (STILL_NEEDS row 13), #62, #63, t6 (DRAFT r0; phase number `[OPEN]`). SEP, PRED4 and EXT's discriminant cells depend on them.
- **Pending gates:** v1.21 (Sentiment, about Dec 6 to 7), v1.22 GB (Grounding, about Dec 6); they decide which parts are RELEASED, DID NOT PASS or PENDING.
- **#14 and #40** (predictive updates): whether they are the v0.43 amendments or separate studies.
- **Keepa:** not approved (Q4).
- **Coverage at t6:** T6-D3 (Q8).
- **v0.25's verdict file** exists only on branch `v0.36`; MQ_Inputs names that ref.
- **v0.43 Stage 1 values** were not opened for r0.
- **Dates:** synthesis start follows D6; the lock date is TBD (Q2).
