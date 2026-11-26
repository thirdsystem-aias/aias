# AIAS™ 4.0 — the fourth component released: calibration of four scores, four-score dissociation and reporting rules: pre-registration (analysis plan)

AIAS™ Measurement Program — Third System™. Pre-registration **r0, DRAFT** (written Thu 2026-11-26 on branch `aias-4.0-draft`, from `aias-3.0-prereg` @ `1072cdc`, so that it builds on AIAS 3.0's score set). **Not locked, not sent, not deposited.** It is to reach the pre-registrant, as r1, **the day the part in line returns PASS on its own gate**: Grounding, by v1.22's completion rule GB (v1.22 r2 §3.5), expected about Sun 2026-12-06 (Pablo, Thu 2026-11-26, 7:11 am). r1 changes only what r0 marks `[r1]` (the gate's values written in, keys re-pointed from draft commits to locked tags, the precision note of §17 choice 4). The lock comes 24 hours after r1 reaches him unless he holds it (programme rule for new pre-registrations, CLAUDE.md "Current state"), at git tag `aias-4-0-prereg-r1`, deposited on OSF (`osf.io/ec6wh`, folder `aias_4_0/prereg/` with `aias_4_0/anchor/`) **before any statistic of the release's own analyses (§4, §5, §10.2) exists.** None exists today: no release scorer has been written or run.

**Pre-registrant:** Pablo Ulpiano González Castro

Every number below is copied from a locked or published record opened for this draft; each carries its file and commit. Two sources are drafts and are marked so (v1.22 r2 at `d17dc92`, which locks today as r3 at tag `v1.22-prereg-r1`; AIAS 3.0 r0 at `1072cdc`, which locks as `aias-3-0-prereg-r1`); r1 re-reads both at their tags. `[OPEN]` marks what is not known yet or needs the pre-registrant's decision (collected in §17).

## 0. Status, scope and lineage

| Field | Value |
|---|---|
| PHASE_ID | AIAS 4.0 (release; the second part to pass its gate after Coverage) |
| PHASE_TYPE | Release synthesis of locked records plus two pre-registered re-analyses (calibration of four scores, §4; four-score dissociation, §5). **No collection, no model call, no spend** (§12). |
| Decisions of record | Pablo, Thu Nov 12, 2026, 6:57 am (roadmap `aias_roadmap_ssot.md`, "Release names"): "AIAS 3.0 = the next part that passes its gate (Coverage first in line), AIAS 4.0 = the second, AIAS 5.0 = the third and the final validated release". Pablo, Thu Nov 26, 2026, 6:54 am: AIAS 4.0 pre-built on branches `aias-4.0-draft` and `site-aias-4.0-draft`; **Grounding (v1.22) is the part in line, written so that Sentiment's redesign (v1.21) can take its place if Grounding does not pass**; four-score calibration P, C\*, Cov\*, G\* on 3.0's score set; four-score dissociation reading the AIAS 6.0 Preview's locked tests; predictive-validity leg registered with its result pending (as 3.0's D3; Amazon sales rank only via one Keepa month in March 2027, which needs his separate go); outcome-contingent headline wording for every class; target ship about Wed 2026-12-30 instead of Fri 2027-02-19. Pablo, Thu Nov 26, 7:11 am: v1.22's brand-site re-audit moves to right after t5's last call (est. Dec 3–5), so the Grounding gate lands about Sun 2026-12-06. |
| Status | r0 draft. Not locked. Target release Wed 2026-12-30 if GB = PASS (§11.5); otherwise the Fri 2027-02-19 slot for the next part that passes (§1.4). |
| Locks on | GB = PASS → r1 the same day → pre-registrant → 24 hours → content lock → `prereg/LOCK_MANIFEST_aias_4_0.sha256` → commit → tag `aias-4-0-prereg-r1` → push → `anchor/git_anchor_aias_4_0.json` → OSF deposit of `prereg/` and `anchor/`, SHA-256 verified; Appendix A deposited to `v43/prereg/` as v0.43's dated amendment in the same session. A lock in 2026 deposits to OSF `ec6wh` (CLAUDE.md, "Deposit convention from January 2027", rules 1–2). |
| Consumes | AIAS 3.0's data lock (its score set P, C\*, Cov\* on N3 in the t4 week, its class and calibration; tag `aias-3-0-data-locked`); Grounding Paper A (v1.13) as scored and re-issued at Stage C2; Grounding Paper B (v1.22) Stage 1 (GB and HB1–HB4); the AIAS 6.0 Preview's outputs (its rows for Grounding, as its locked rules print them); v0.45 (t5) scored P and C\* for the calibration's selection (§4.5); v0.43 §2.6 (predictive amendment). In the Sentiment case (Appendix B): v1.21 Stage C instead of v1.13/v1.22. Each is used exactly as its own lock defines it. |
| Feeds forward | The AIAS 4.0 paper and Third System™ report (template and content on `aias-4.0-draft`, 41 placeholders, 10 future inputs and 23 part-wording keys per part, each filled from an output named here, for either part); the AIAS 5.0 release. |

### 0.1 Records read for this draft (file and commit)

| Record | Commit (tag) | Files read |
|---|---|---|
| AIAS 3.0 release pre-registration r0 (DRAFT) | `1072cdc` | `osf/aias_3_0/prereg/PRE_REGISTRATION_aias_3_0.md` (whole) |
| AIAS 3.0 pre-build | `6f27101` | `papers/aias_3_0/STILL_NEEDS_aias_3_0.md`, `sources_aias3.py`, `tokens_aias3.py`, `build_aias3.py`, the template, `tests/test_tokens_aias3.py`, `reports/aias3_release_report_content.py`, `site/aias-3-0.json` |
| AIAS 3.0 site pre-build | `1dc2d86` (website repo, `site-aias-3.0-draft`) | `content/pending/aias-3-0.json` |
| Grounding Paper A, verdicts (Stage C1 + C2 re-issue, 2026-11-22 18:09 UTC) | `07d0e6c` | `osf/methodology/v1_13/v1_13_verdicts.json` (gate, legs, H3 pairs, MQ, units, `stage_C2`) |
| Grounding Paper A, paper (published 2026-11-22) | `32b85a5` (`v1.13-paper`) | `papers/v1_13/v1_13_paper_draft.md` (title, Method, Declarations), `reports/figs/v113/chart_07_legs_bands.pdf` |
| Grounding Paper B, pre-registration DRAFT r2 | `d17dc92` (branch `v1.22`; not touched) | `osf/methodology/v1_22/prereg/PRE_REGISTRATION_v1_22_DRAFT_r2.md` (whole) |
| Sentiment Paper A result (v1.20, scored once) | `d8efc4e` | `osf/methodology/v1_20/outputs/v1_20_verdicts.json` (`VERDICTS`, `H2_Sep_Presence`) |
| Sentiment redesign, locked | `2b39fc5` (`v1.21-prereg-r1`) | `osf/methodology/v1_21/prereg/PRE_REGISTRATION_v1_21.md` (§0, §6–§8, §13) |
| AIAS 6.0 Preview pre-registration | `598990b` (`aias-6-0-preview-prereg-r1`) | `osf/aias_6_0_preview/prereg/PRE_REGISTRATION_aias_6_0_preview.md` (§2–§6), `osf/aias_6_0_preview/scripts/score_aias_6_0_preview.py` (`structure`, `ORDER`) |
| Coverage Paper A, paper (Cheil revision) | `86b929a` | `papers/v1_12/v1_12_ssrn_paper_draft.md` (Declarations COI, through the pre-build's source reader) |
| Programme rules | working copy, read-only | `Try system book/CLAUDE.md` (deposit convention of Nov 25, AI-use statement of Nov 10 7:27 am, Amazon data), `aias_roadmap_ssot.md` ("Release names") |

**Lineage.** Foundational: *AI Availability* (SSRN 6659000); framework: MSI Working Paper Report No. 26-132. Presence: AIAS 1.0 (SSRN 6817841). Consistency: AIAS 2.0 (published 2026-11-10; no composite). Coverage: v1.12 (gate PASS), v1.19, AIAS 3.0 (release pre-registration r0, `1072cdc`). Ranking: reported within Presence (v1.16, gate MARGINAL). Grounding: v1.13 Paper A (gate MARGINAL; Paper B on Pablo's recorded decision of Wed 2026-11-25, 7:15 am CT, "Ok to all", v1.22 r2 §19) and v1.22 Paper B (completion rule GB). Sentiment: v1.11 → v1.20 (separability from Presence FALSIFIED) → v1.21 (redesign, locked; "the last Sentiment redesign", v1.21 §8). The release follows AIAS 3.0 r0's structure (calibration, joint I-test, classes A/B/C/U, fixed sentences) with one part added.

### 0.2 What is already known (and therefore not tested blind here)

Carried, not re-tested (values from `papers/aias_4_0/sources_aias4.py`, run on 2026-11-26 against the commits shown):

- **Grounding Paper A (v1.13, `07d0e6c`, `v1_13_verdicts.json`): gate MARGINAL.** H1_Sep_Presence MARGINAL (ρ_w = 0.307 and 0.395, the search-on and search-off Presence legs, n = 42); H2_Sep_Consistency CONFIRMED (ρ_w = −0.087, n = 42, and 0.049, n = 40); H3_Run_Reliability UNDETERMINED (23, 27 and 24 units in the three run pairs, none reaching 30); H4_Sep_Ranking CONFIRMED (ρ_w = 0.292); **H6_Sep_Coverage MARGINAL at Stage C2 (ρ_w = −0.304, n = 33; per category 10 / 5 / 8 / 5 / 5 in v0.19 / v0.20 / v0.21 / v0.22 / v0.23; `stage_C2.coverage.leg`)**; H7 UNDETERMINED (n = 26). 42 of 112 units rated on G\* (`units[].rated`). MQ2: Gemini 4 Argon returned sources in 0.178 of its category answers ("search rarely used"); MQ3: 0.718 of distinct (answer, domain) pairs other or unresolved ("low coverage").
- **Grounding Paper B (v1.22 r2, `d17dc92`, DRAFT):** GB (§3.5): FAIL if HB1 FALSIFIED, or R FAILED, or HB4 FALSIFIED; PASS if HB1 CONFIRMED and R MET; UNDETERMINED if HB1 UNDETERMINED, or R OPEN with HB2 and HB3 both UNDETERMINED; MARGINAL otherwise. "PASS (completed) … Grounding becomes eligible for the next release calibration in the roadmap's order … under that release's own pre-registration." v1.22 does not re-test H6 ("Coverage separability stays at Paper A's MARGINAL"). HB2 is v0.45's Grounding leg, seed 450046. Every v1.22 verdict carries "conditional on a MARGINAL Paper A gate (H1 MARGINAL, H3 UNDETERMINED)" (§1). Its own prediction: HB1 MARGINAL "the most likely single outcome" (§3.1); "the binding risk is n, not power" (§8).
- **AIAS 3.0 r0 (`1072cdc`, DRAFT):** H3_Cov_Joint (R_adj of Cov\* on P and C\*, j = 2), U3 expected n = 47, classes A/B/C/U, W2 bridge sentence (ρ = 0.828 / 0.310; 0.827 / 0.304 corrected), seeds 330001–330036 and 430051, data lock target Sat 2026-12-12.
- **The AIAS 6.0 Preview (`598990b`):** reads Grounding by "v1.13's GATE as last issued before the data lock (a Stage C2 re-issue can only downgrade it)" (§4.1); MARGINAL → "shown in a separate band below the profile … computed and printed as descriptive; not counted in any verdict" (§4.2). Its locked scorer prints a MARGINAL part's S-tests against each member of K under `descriptive_marginal_pairs` with no permutation and no bootstrap, and computes **no I-test** for it (`structure()`, `score_aias_6_0_preview.py` at the tag). Programme order for its I-tests: P → C → R → S → Cov → G (§4.5, `ORDER`). I-test precision (synthetic, five predecessors): CONFIRMED with probability 0.821 at n = 40 and 0.903 at n = 55 under no overlap (§6.7).
- **Sentiment (Appendix B):** v1.20 H2_Sep_Presence FALSIFIED (ρ_w = 0.477, 0.448, 0.501 at t1–t3; `d8efc4e`); v1.21 locked Tue 2026-11-24 (`2b39fc5`), co-mention tone (TONE), judge run from Mon 2026-12-07 06:00 UTC (§13), gate §8.

**Not computed by anyone, to the drafter's knowledge:** G\* against P, C\* and Cov\* taken together; any four-score calibration; the size of U4 (§5.1). r0 does **not** count U4 (a join of rated flags across three studies): the only bound used is the locked one above, U4 ≤ 33.

## 1. Purpose and claims

### 1.1 What AIAS 4.0 will claim (each tied to the verdict that governs it)

- **C1 Four-score profile.** For each of the 112 omnibus brand units, P, C\*, Cov\* and G\* on N3 in the t4 week, side by side, each with its rating rule. Governing: §3.
- **C2 Grounding is a separate reading.** Separable from Presence and Consistency (governing: GB = PASS, which requires HB1 CONFIRMED on t5 and HB4 not FALSIFIED); adds information beyond P, C\* and Cov\* together (governing: H4_G_Joint, §5.2); and its relation to Coverage stated as measured (G3, §5.3). Wording: §6.
- **C3 Combined score.** Whether any combination of the four passes v1.9's constraints extended to four parts (§4). Default: a passing candidate is reported, not adopted (§4.6).
- **C4 Continuity.** AIAS 3.0's score set, its class and its bridge sentence are carried unchanged (W2, W11).
- **C5 Predictive validity: registered, pending.** Grounding's predictive test is registered in v0.43's prospective stage (Appendix A). Its result is not part of AIAS 4.0.

### 1.2 What AIAS 4.0 will not claim

Not stability over months for Grounding (t5 is three weeks after t4; t6's legs of v1.22 are Stage 2). Not predictive or behavioural validity. Not a Grounding typology, phantom-brand signature, structured-data effect or identity-load effect (v1.22's structure studies #44–#48 are reported in Paper B, not here). Not panel-general (N3; G\* search on, the rest search off). No model ranking. Not Sentiment as a released part (unless Appendix B applies). No level comparison of C\* with AIAS 2.0.

### 1.3 Research questions

- **RQ1 (dissociation).** On N3 in the t4 week, among brands rated on all four scores, is G\* separable from P, C\* and Cov\* taken together?
- **RQ2 (the Coverage pair).** Is G\* separable from Cov\* on the same brands? (No gate governs this pair: v1.13 H6 MARGINAL, not re-tested by v1.22.)
- **RQ3 (calibration).** Does any 0–100 combination of the four both add information to P and keep each part separate, without windfall for one or two mentions?

### 1.4 Which part AIAS 4.0 adds, and the switch to Sentiment

AIAS 4.0 adds **the second part to pass its gate** (roadmap, Nov 12). The rule, fixed now:

| Grounding's GB (v1.22 Stage 1, ~Sun 12/6) | Sentiment's GATE (v1.21 §8, after its judge run from Mon 12/7) | AIAS 4.0 | Slot |
|---|---|---|---|
| **PASS** | any | **Grounding** (this text) | Wed 2026-12-30 (§11.5) |
| FAIL, MARGINAL or UNDETERMINED | **PASS** (and the v1.21 §8 pre-check of Appendix B, step 1, not FALSIFIED) | **Sentiment** (Appendix B substitutions) | Fri 2027-02-19 |
| FAIL, MARGINAL or UNDETERMINED | FAIL, MARGINAL or UNDETERMINED | **none now**: no part is eligible. Grounding UNDETERMINED can still be decided by t6 only through a dated amendment before t6's answers exist (v1.22 r2 §3.5; t6 target 2027-02-12, `f827d9d`); Grounding MARGINAL goes to Pablo under v1.13 §3; Sentiment has no further redesign (v1.21 §8). Claude writes a one-page options memo; Pablo decides. | 2/19 held open |

If both pass, Grounding's gate is issued first (about 12/6 against a judge run that starts 12/7), so Grounding is AIAS 4.0 and Sentiment becomes the AIAS 5.0 candidate. The pre-build carries both wordings (`papers/aias_4_0/tokens_aias4.py`, `PARTS`), and every build names its part (`--part grounding | sentiment`); Appendix B lists every substitution in this text.

## 2. Units, panel, wave and conventions

- **Units.** The 112 brand units of the five omnibus registries (v0.19 16; v0.20–v0.23 24 each), unchanged; key (substrate, brand) as `v112_unit_table.csv` writes it; v1.13's keys mapped through its `coder_key` (as the Preview, §2 there). No brand added, removed or renamed.
- **Panel.** N3 = Claude Fable 5.2, GPT-6 Astra, Gemini 4 Argon (`v1_13_verdicts.json` `panel_models`, `07d0e6c`; no model dropped from G\*).
- **Wave.** "The t4 week", as AIAS 3.0 r0 §2: t4 (v0.42) answers and v1.12's Coverage collection on the same models. G\* is read from t4's search-on (S1) category answers (v1.13 §2.1); P, C\*, Cov\* search off. The condition difference is a limitation (§13).
- **ρ_w, floors, permutation, bootstrap, bands.** As AIAS 3.0 r0 §2 (v1.12's pooled within-category Spearman, ranks centred on each category's mean rank, function imported unchanged; a category enters with ≥ 5 units; UNDETERMINED below 30 units pooled or 3 categories; 10,000 permutations within category; 10,000 bootstrap resamples, 95% percentile interval, report only; |ρ_w| ≤ 0.30 CONFIRMED, ≥ 0.50 FALSIFIED, MARGINAL between).
- **Seeds.** 404001 (H4_G_Joint), 404002 (H4_G_P_U4), 404003 (H4_G_C_U4), 404004 (H4_G_Cov_U4), 404010 (calibration bootstrap), 404011 (calibration selection bootstrap), 404020 (dissociation bootstrap), 404030–404039 (sensitivities, in §10.1's order), 430052 (Appendix A). **Checked 2026-11-26:** `git grep -I -w` over all 233 local branches and tags finds 404000–404099 and 430052–430059 only inside raw answer files (`osf/v40/data/v40_raw.jsonl`, `osf/v44/data/v44_raw.jsonl`, `osf/v62/data/…`), never as a seed. A parallel branch `aias-5.0-draft` exists at `1072cdc` with no commit of its own; its lane must avoid these seeds `[OPEN]`.
- **Orientation.** Higher G\* = answers rest more on the brand's own domain (Preview §2). Signs reported; verdicts use |ρ_w| and R_adj.

## 3. The four scores (read, not recomputed, except as parity checks)

| Score | Definition (locked) | Read from |
|---|---|---|
| **P, C\*, Cov\*** | as AIAS 3.0 r0 §3, with Cov\* under the rule AIAS 3.0's calibration selects (`selected.rule`) | AIAS 3.0's data lock (`osf/aias_3_0/outputs/`, tag `aias-3-0-data-locked`) `[r1: paths]` |
| **G\*** (G\*_t4) | 100 × own-domain share of the brand's grounded S1 answers; rated iff g_b ≥ 6 and the brand has an own domain D_b (v1.13 §2.4) | `osf/methodology/v1_13/v1_13_verdicts.json` at `07d0e6c`, `units[key].G_star`, `.rated`, `.g`, `.o` (42 rated) |

**Parity (MQ_Parity).** Before any release statistic: G\*_t4 recomputed with v1.13's imported functions from t4's files equals `units[]` for all 112 units (as v1.22's gate B-P1 did on 2026-11-25: 0 mismatches, r2 §9), and v1.13's H6 ρ_w (−0.304, n = 33) reproduces within 10⁻⁹ from G\*_t4 and Cov\*_N3; P, C\*, Cov\* equal AIAS 3.0's data-lock files. Any difference halts and is logged first.

**Why G\*_t4 and not v1.22's pooled G\* (default; §17 choice 3).** Pablo's instruction puts the calibration "on 3.0's score set", one week. G\*_pool (t4 + t5, v1.22 C7) would rate more units but is "a new estimand" and "partly seen" (v1.22 r2 §2, §9); it enters sensitivity SG.

## 4. Calibration of four scores (the N → N+1 step)

### 4.1 Status

A declared calibration, not a hypothesis test (as v1.9 Stage 1 and AIAS 3.0 r0 §4.1). Run once (`score_aias_4_0.py --calibration`), after the lock and after AIAS 3.0's data lock.

### 4.2 Grounding's scale and rating rule (CAL_RULE)

G\* keeps v1.13's definition, scale (0–100) and floor (g_b ≥ 6, D_b recorded). The floor is not re-selected (v1.13 published S-Floor3 and S-Floor10 sensitivities; v1.22 §7). `selected.share_rated_112` = rated / 112 (expected 42/112 from `07d0e6c`; parity confirms).

### 4.3 Candidates (eight; all computed, none dropped)

P and C\* as locked; Cov\* as AIAS 3.0 selected. 2 × 2 × 2 = 8:

- **Low-count rule for Grounding:** FLOOR (G\* as rated) or SHRINK: G\*_shr = w · G\*_u + (1 − w) · Ḡ_c, w = g_b / (g_b + κ), κ = 6 (the floor's own count), G\*_u = 100 · o_b / g_b without the floor, defined for every unit with g_b ≥ 1 and a D_b; Ḡ_c = 100 · Σo / Σg over the category's units with a D_b (no information = the category's average own-site share; G\* has no neutral midpoint, unlike Cov\*'s 50).
- **Coverage input:** Cov\* as AIAS 3.0 selected, or AIAS 3.0's SHRINK variant Cov\*_shr (3.0 r0 §4.3) if 3.0 selected FLOOR, else its FLOOR variant (the other member of the pair).
- **Composite form:** ADD4 (mean of the rated scores among P, C\*, Cov\*, G\*; P always present) or MOD4 (P · Π over C\*, Cov\*, G\* of (0.5 + 0.5 · X/100), factor 0.5 for a part not rated).

### 4.4 Constraints (every candidate must pass all three)

- **K1_4 (separation).** |ρ_w(G\*_cand, P)|, |ρ_w(G\*_cand, C\*)| and |ρ_w(G\*_cand, Cov\*_cand)| each ≤ 0.50 on its pairwise-complete set; AIAS 3.0's K1_3 for the Coverage member as 3.0 defines it.
- **K2_4 (adds information).** |ρ_w(A, P)| ≤ 0.95 over all 112 units.
- **K3_4 (no windfall).** mean A over units with 1–2 N3 S0 recall mentions − mean A over units with none ≤ [the same difference in P] + 5 points.

### 4.5 Selection (CAL_COMPOSITE_SENTENCE, CAL_RHO_AP)

**Default: partial retest reliability.** Grounding, Presence and Consistency are re-measured at t5 (v1.22 G\*_t5; v0.45 P_S0,t5 and C\*_S0,t5); Coverage is not (t5 carries "no Coverage block", `f827d9d`). For each candidate, A_t5† is computed with P, C\*, G\* at t5 and Cov\* held at its t4 value; the criterion is ρ_w(A_t4, A_t5†) over the 112 units (bootstrap seed 404011, report only). Because Cov\* is held, the criterion overstates reliability for candidates that weight Coverage more; this is stated beside the table. Ties within 0.01 go to the simpler choice: FLOOR over SHRINK, AIAS 3.0's Cov\* rule over its alternative, ADD4 over MOD4. (Alternative, §17 choice 4: AIAS 3.0's split-half over situation halves.)

- No candidate passes → **NO COMPOSITE**; four scores side by side; the smallest |ρ_w(A, P)| printed with its candidate.
- One or more pass → **CANDIDATE COMPOSITE**, reported with its table; **not adopted** (§4.6).

The 8-row table is written to `osf/aias_4_0/outputs/aias_4_0_calibration.json` and printed in the paper whatever the outcome.

### 4.6 Why a passing candidate is not adopted in 4.0 (default; §17 choice 2)

Coverage has no second wave (AIAS 3.0 r0 §7), so no candidate that contains it can be confirmed on re-measured data; v1.9 adopted nothing without a blind confirmation wave. A passing candidate is published as a candidate, named, "not adopted until a wave that re-measures every part confirms it".

## 5. Four scores on the same brands (dissociation)

### 5.1 Unit sets

- **U4 (complete-profile set):** units with P defined and C\*, Cov\*, G\* rated. **Bound (locked):** U4 ⊆ the 33 units rated on both G\* and Cov\* (v1.13 H6 set, `07d0e6c`), of which three categories hold exactly 5 (v0.20, v0.22, v0.23). Any of those units not rated on C\* removes its category from every U4 statistic. **U4 may therefore fall below the floor (30 units, 3 categories), making H4_G_Joint UNDETERMINED by construction** (class U, §6.2). Not counted in r0; counted read-only at r1 from the locked rated flags (no statistic) and printed beside the bound.
- **Pairwise sets:** each pair's complete set.

### 5.2 H4_G_Joint — PRIMARY (the release's own test)

**Statement.** Grounding adds information beyond Presence, Consistency and Coverage taken together.

**Statistic (the Preview's I-test form, §6.3 there, with j = 3).** On U4: within each category with ≥ 5 units in U4, ranks of G\*, P, C\*, Cov\* recomputed within U4 and centred on the category's mean rank; c = categories entering, n = units entering. G\*'s centred ranks regressed by least squares on those of P, C\* and Cov\* (no intercept). R² = 1 − SSR/SST; **R²_adj = 1 − (1 − R²) · (n − c) / (n − c − 3)**; **R_adj = √max(0, R²_adj)**. One-sided permutation p on R² (G\* ranks permuted within category; 10,000 draws; seed 404001), reported.

**Verdict.** CONFIRMED iff R_adj ≤ 0.30; FALSIFIED iff R_adj ≥ 0.50; MARGINAL otherwise; UNDETERMINED below the floor. (`joint.statistic`, `joint.n` = DIS_JOINT, DIS_N.)

**Why the Preview does not supply this test.** The Preview's own I-test of G\* would regress it on every included part before it in its order P → C → R → S → Cov → G, but the Preview includes Grounding only if v1.13's gate passes, which it did not (MARGINAL; the Preview reads v1.13's gate, not v1.22's GB). Its locked scorer therefore prints G\*'s pairs as descriptive rows and computes no I-test for G\* (§0.2). H4_G_Joint is the release's own test, in the Preview's form, on the released set {P, C\*, Cov\*} (Ranking is reported within Presence; Sentiment is not released).

**Precision.** Not simulated for j = 3 at n ≈ 30. The nearest record is the Preview's synthetic note (five predecessors; 0.821 CONFIRMED at n = 40 under no overlap). `[r1: synthetic-only precision note for j = 3, n = 30 and 33; §17 choice 5]`.

### 5.3 Pairwise rows on U4

- **H4_G_Cov_U4 — SECONDARY, class-bearing (G3):** ρ_w(G\*, Cov\*) on U4; seed 404004; bands of §2. No gate governs this pair (v1.13 H6 MARGINAL at −0.304, n = 33; not re-tested by v1.22), so its reading enters the class (§6.2). v1.13's H6 value is printed beside it. If U4 equals H6's set, the value equals H6's (parity) and is carried.
- **H4_G_P_U4, H4_G_C_U4 — SECONDARY, never set the class alone:** ρ_w(G\*, P) and ρ_w(G\*, C\*) on U4; seeds 404002, 404003. Governed by GB (HB1 on t5 against both Presence legs; HB4 against Consistency).

### 5.4 The Preview's rows for Grounding (G4; read as issued)

If the Preview's outputs exist at the release's data lock (Preview data lock Fri 2026-12-11; public Tue 2026-12-15; AIAS 3.0 STILL_NEEDS at `6f27101`), AIAS 4.0 reads from `osf/aias_6_0_preview/outputs/results_aias_6_0_preview.json` the rows `descriptive_marginal_pairs` that involve G (G against each member of the Preview's K) and prints them beside §5.2–5.3 (DIS_PREVIEW_SENTENCE), labelled "descriptive in the Preview". They enter the class only by the rule of §6.2 (a row at |ρ| ≥ 0.50 against P, C\* or Cov\*). If they do not exist at the data lock, the release proceeds without them and adds them by dated addendum before the paper lock (§11.4). `[OPEN: confirm at r1 that the Preview's runner does not treat v1.22's GB as a §4.4 addendum that moves Grounding into its K; if it does, its G\* I-test and status are read instead, as AIAS 3.0 r0 §5.4 reads Coverage's.]`

### 5.5 AIAS 3.0's class (G5)

AIAS 4.0 carries AIAS 3.0's class and headline as published (W11). If AIAS 3.0 is class C (drafting paused), AIAS 4.0's data lock waits for the pre-registrant's decision on 3.0; nothing in §4–§5 is computed with a Coverage score 3.0 did not release.

## 6. Outcome-contingent wording (locked before the release's analyses)

### 6.1 Governing verdicts

- **G1 Grounding's gate:** GB = PASS (v1.22 Stage 1), fixed at r1. Governs pairwise separability from P and C\*. Every Grounding sentence carries W10.
- **G2 H4_G_Joint** (§5.2).
- **G3 H4_G_Cov_U4** (§5.3).
- **G4 the Preview's Grounding rows** (§5.4), when they exist.
- **G5 AIAS 3.0's class** (§5.5).
- **G6 the calibration outcome** (§4.5): sets W1, not the class.

### 6.2 Classes (CLASS, HEADLINE, REPORT_HEADLINE)

Computed mechanically at the data lock, top to bottom:

| Class | Condition | HEADLINE (paper) | REPORT_HEADLINE (report) | What changes |
|---|---|---|---|---|
| **C** | G2 FALSIFIED, or G3 FALSIFIED, or a G4 row against P, C\* or Cov\* at |ρ| ≥ 0.50 | none: **drafting pauses** | none | Claude writes a one-page options memo (for example: release Grounding with the overlap stated, hold 4.0 for t6, or return G\* to redesign); a change of direction, so Pablo decides |
| **U** | G2 UNDETERMINED (n or category floor) | "On the newest models, AI Availability is measured on four components; Grounding is separable from Presence and Consistency on a second wave of answers, and whether it adds to the three released components together could not be determined: [cause]." | "Grounding adds a fourth reading of a brand; how far it overlaps the other three together is not yet known." | Claim 3 rests on GB alone, stated so; G3 printed with its label |
| **B** | G2 MARGINAL, or G3 MARGINAL or UNDETERMINED (and not C or U) | "On the newest models, AI Availability is measured on four components; Grounding is separable from Presence and Consistency on a second wave of answers and only partly separable from [Coverage (ρ = …) / the three together (R_adj = …)], from one week of answers." | "Grounding adds a fourth reading of a brand, with some overlap with the other three." | the overlap and its size in the abstract; Claim 3 carries "partly" |
| **A** | G2 CONFIRMED and G3 CONFIRMED (and not C) | "On the newest models, AI Availability is measured on four separable components — Presence, Consistency, Coverage and Grounding — reported side by side, from one week of answers." | "Being named, being named evenly, being named across buying situations and being found on a brand's own website are four different readings of a brand." | full claim set |

Where a G4 row exists and is MARGINAL while G2 and G3 are CONFIRMED, the class stays A and the row is printed with its label. Known before any release statistic: the only locked reading of the Coverage pair is MARGINAL (−0.304), so class B is a likely outcome even when G2 is CONFIRMED; the class rule is fixed now so that this cannot be argued after the fact.

### 6.3 Rules in every class

- **W1 Composite sentence.** NO COMPOSITE: "No combination of the four scores both adds information to Presence and keeps each part separate, so AIAS 4.0 reports four scores side by side." CANDIDATE COMPOSITE: "One combined score ([candidate]) passed the calibration's constraints on one week of answers; it is reported as a candidate and is not adopted until a wave that re-measures every part confirms it." The best |ρ_w(A, P)| is printed against 0.95 and AIAS 2.0's 0.969.
- **W2 Bridge sentence.** AIAS 3.0's W2, verbatim as 3.0 publishes it.
- **W4 Predictive validity (PRED_SENTENCE).** "Grounding's predictive test, against the later change in US search interest, is registered in the programme's prospective predictive-validity study (v0.43, amendment deposited [PRED_AMENDMENT_DATE]); its result is due no earlier than 12 March 2027 and is not part of this release." (Date: v0.43 §4.5 first pull Wed 2027-03-10, three pulls ≥ 24 h apart, `8c96d9c`.)
- **W5 Coding sensitivity (APOS_SENTENCE).** From §10.2, as AIAS 3.0 r0 W5.
- **W6 Grounding over time (PART_RETEST_SENTENCE).** HB2's verdict, ρ and n (t4 → t5, three weeks), with HB3's; "stability over months is tested when t6 exists (Paper B, Stage 2)".
- **W7 Status words.** Grounding is a "released component"; never "validated".
- **W8** No unregistered statistic in a confirmatory sentence (AIAS 2.0 outline R7). **W9** Sensitivities and descriptives never change the class.
- **W10 Conditional label.** Every Grounding sentence that states separability carries "Grounding's first gate was MARGINAL (Presence between the bands; reliability not computable) and was completed on a second wave of answers by a rule fixed in advance" (v1.22 §1, §3.5).
- **W11 Coverage (COV_CLASS_SENTENCE).** AIAS 3.0's headline, verbatim, with its class.

## 7. Grounding over time

Carried from v1.22 (HB2 = v0.45's Grounding leg; HB3 = Paper A's H3 on t5). Not re-tested. t6's legs (HB45) are v1.22 Stage 2 (t6 target 2027-02-12) and not part of AIAS 4.0.

## 8. Predictive validity: the Grounding leg, registered now, result pending

Under v0.43 §2.6 (tag `v0.43-prereg-r1`, `8c96d9c`; "A component that failed its Paper A separability gate is not added"): Grounding's Paper A gate was MARGINAL, not failed, and GB = PASS completes it, so it may be added. The amendment is Appendix A, deposited to `v43/prereg/` with this lock. Minimum n 30 (v0.43's floor for its rated-only tests; G\* rates 42 of 112). Result not before Fri 2027-03-12; reported in v0.43's Stage 2 report and the first AIAS release after it `[OPEN: AIAS 5.0 by date]`, never added to 4.0 after its paper lock.

**Sales rank.** Not registered. Amazon sales rank comes only from a licensed source, never from scripted browsing of Amazon (CLAUDE.md, "Amazon data"). The plan of record is one licensed Keepa month in March 2027, which **needs the pre-registrant's separate go** (spend and account); if given, a separate dated v0.43 amendment (hypotheses, outcome, brand-to-product mapping, categories with Amazon listings `[OPEN]`, cost under the $100 rule) is deposited before the Keepa pull.

## 9. Scope and exclusions

Data: the 112 units on N3 in the t4 week (P, C\*, Cov\* search off; G\* search on), t5 values for the selection only (§4.5), the Preview's Grounding rows. Not used: v1.22's structure studies, G\*_pool (except SG), v0.40's search-on arm, Sentiment and Ranking scores, the continuity and four-model panels except as AIAS 3.0 uses them. Units: none excluded; NOT RATED is never imputed; the five defunct automotive brands have no D_b and are never rated on G\* (v1.13 §2.3). COI-flagged units stay in, with sensitivities SA and S-COI.

## 10. Sensitivities, the coding sensitivity S-Q, and descriptives

### 10.1 Sensitivities (reported beside every verdict; never change one; every label change listed)

SA without Denon; S-COI without the six COI-flagged units; SB uncentred ranks; SC leave one category out; SG G\*_pool (v1.22 C7) in place of G\*_t4; SH without Gemini 4 Argon's answers in G\* (v1.13 MQ2 flag; v1.22 S-NoGemini); SI G\* floors 3 and 10 (v1.13 S4); SJ AIAS 3.0's alternative Cov\* rule; SK without the three house / portal-domain units (v1.22 S-House). Seeds 404030–404038 in this order.

### 10.2 S-Q (the typographic apostrophe)

As AIAS 3.0 r0 §10.2 (locked coding primary; S-Q a pre-specified sensitivity; never changes a verdict or the class). For G\*: if v0.45's t4 S-Q coded tables (`47f1748`, `osf/v45/sensitivity/t4_SQ/coded/`) include the S1 category answers, G\*_t4 is recomputed from them with v1.13's functions; if not, a read-only count of S1 answers naming Paula's Choice or L'Oréal Paris only with U+2019 or U+2018 is reported and G\*'s S-Q is "not computed" `[OPEN: checked at r1]`.

### 10.3 Descriptives (no verdicts)

D1 per-unit profile (P, C\*, Cov\*, G\*, rated flags). D2 rated counts per category and the share of U4 among the 112. D3 G\*_t4 against G\*_t5 (from v1.22, carried). D4 joint distribution on U4. D5 the calibration table.

## 11. Order of operations, checks and dates

### 11.1 Before any release statistic

1. GB = PASS (v1.22 Stage 1 committed and deposited). 2. r1 → 24 hours → lock and anchor (§0), with Appendix A deposited in the same session. 3. AIAS 3.0's data lock exists (Sat 2026-12-12, 3.0 r0 §11.4). 4. `score_aias_4_0.py` written to this text and tested on synthetic data only (recommended: written and tested before 12/6, so that the runs follow the lock).

### 11.2 Checks (each halts unless stated)

MQ_Lock (tag, anchor, manifest unchanged); MQ_Blind (the tag's date precedes every output under `osf/aias_4_0/outputs/`; else exploratory label, DEVIATIONS entry, Pablo told); MQ_Inputs (every input read with `git show` at its commit, blob and SHA-256 logged); MQ_Join (112 keys 1:1 across AIAS 3.0's tables and v1.13's `units`); MQ_Parity (§3); MQ_Gate (GB read from v1.22's Stage 1 output equals PASS; otherwise the run refuses).

### 11.3 Runs (each once; each refuses to overwrite)

`--calibration` → `outputs/aias_4_0_calibration.json`; `--dissociation` → `outputs/aias_4_0_dissociation.json` (primary, sensitivities and S-Q in one run).

### 11.4 Data lock and addenda

Tag `aias-4-0-data-locked` (target Sun 2026-12-13): the class (§6.2) computed mechanically and written before any chart or text. Late Preview rows: dated addendum before the paper lock only; both classes kept on record.

### 11.5 Dates (fixed dates cited; the rest derived)

| Date | Step | Source / condition |
|---|---|---|
| Thu 11/26 | r0 committed on `aias-4.0-draft` (this file) | — |
| Thu 11/26 (~10 am) | v1.22 locks as r3 (`v1.22-prereg-r1`) | Pablo's instruction; r1 re-points `gb.*` keys |
| Thu 12/3 06:00 UTC | t5's first call | v1.22 r2 header; v0.45 §4.6 |
| Dec 3–5 (est.) | v1.22 brand-site re-audit, right after t5's last call | Pablo, 7:11 am |
| ~Sun 12/6 | **GB issued** (v1.22 Stage 1) | Pablo, 7:11 am (estimate) |
| same day | **r1 reaches Pablo** (GB values, U4 count, precision note, tags) | this text |
| ~Mon 12/7 | **lock** `aias-4-0-prereg-r1` + v0.43 amendment, OSF ec6wh | 24 h |
| Mon 12/7 06:00 UTC → | v1.21 judge run (paid; one paid job at a time) | v1.21 §13 |
| Fri 12/11 | Preview data lock | AIAS 3.0 STILL_NEEDS (`6f27101`) |
| Sat 12/12 | AIAS 3.0 data lock | AIAS 3.0 r0 §11.4 |
| ~Sun 12/13 | AIAS 4.0 runs once each; **data lock** `aias-4-0-data-locked` | §11.4 |
| Mon 12/14, Tue 12/15 | v0.40 launch; Preview public | AIAS 3.0 STILL_NEEDS |
| Tue 12/22 | AIAS 3.0 ships | AIAS 3.0 r0 schedule |
| Wed 12/23 – Sat 12/26 | charts, paper (`build_aias4.py --mode final --part grounding`), report, page-by-page pre-flight | — |
| Sat 12/26 – Tue 12/29 | Fable review of the full draft; fixes | milestone rule |
| **Wed 12/30** | **ship**: OSF `ec6wh/aias_4_0/`, website, GitHub | Pablo's target |
| (switch) Fri 2027-02-19 | AIAS 4.0 on the next part that passes (Appendix B or a later Grounding PASS) | Pablo; from January, pre-registrations to OSF Registries and data/paper to Zenodo; ec6wh read-only from 2027-02-19 (CLAUDE.md, Nov 25) |

## 12. Cost

No paid model call, no new collection: $0; the $100 rule is not engaged. v0.43's Stage 2 pulls are v0.43's; the amendment adds no request. A Keepa month (§8) needs its own go.

## 13. Limitations

1. **Two conditions in one profile:** G\* search on, the others search off. 2. **One week for the four-score tests;** Grounding's three-week stability is carried from v1.22; months untested. 3. **Small complete-profile set:** U4 ≤ 33 by a locked bound; H4_G_Joint may be UNDETERMINED. 4. **The Coverage pair** has only a MARGINAL locked reading and no gate. 5. **Grounding's first gate was MARGINAL;** its completion rests on one fresh wave on the same models (v1.22 r2 §13 item 2). 6. **Search use and source classes:** Gemini 4 Argon returned sources in 0.178 of its answers; 0.718 of distinct (answer, domain) pairs were other or unresolved (v1.13 MQ2, MQ3). 7. **The t5 OpenAI model is not OpenAI's newest flagship** (v1.22 r2 §13 item 10). 8. **Public inputs:** every pairwise statistic but the U4 rows is published; only the joint test and the calibration are new. 9. **No behavioural validity** (§8). 10. Effect-size bands, no multiplicity correction; R_adj's bands calibrated on synthetic data only.

## 14. Deviations policy

As AIAS 3.0 r0 §14: `anchor/DEVIATIONS.md` opens with Entry 0 (ex ante record); after the lock every change is a dated entry; tests, bands, floors, seeds, candidates, constraints, selection rule, class rule and wording rules do not change; an unfavourable class is published with the same prominence as a favourable one; a published correction gets a corrections-log row the same day.

## 15. Declarations

### Conflict of interest {-}

This release selects no brands and makes no collection; it reads the records of the studies it synthesises. The declaration of Coverage Paper A (Methodology v1.12, revision of November 2026; `papers/v1_12/v1_12_ssrn_paper_draft.md` at `86b929a`) covers all five registries and every item of record, including the agency ties screened in v0.62, and is reproduced here unchanged; Grounding Paper A's declaration (`papers/v1_13/v1_13_paper_draft.md` at `32b85a5`) states the same registry items for the same registries.

> The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. Samsung does not market brands in skincare, cosmetics, passenger cars or premium spirits. In audiophile headphones, Samsung's subsidiary Harman International owns brands in the category; v0.19 substituted Denon for AKG before its pre-registration lock because AKG's parent, Harman International, is a Samsung subsidiary. This study performs no new brand selection: it uses the registries fixed in v0.19--v0.23, and each keeps its source-phase handling. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands --- Harman International (audio systems), Samsung SDI (battery cells) and Samsung Display (infotainment) --- characterized in the source phase as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B). Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. Source: HARMAN press release, Business Wire, September 23, 2025. Every gate statistic is also reported without Denon (sensitivity S10). Cheil Worldwide, a marketing company of the Samsung group in which Samsung Electronics holds 28.43%, or its agency Iris has done advertising, public-relations or search-marketing work for five registry brands: Chevrolet (for GM Korea, 2017), BMW (UK consumer public relations, 2018), Bentley (experiential agency of record in the Americas from 2021), Jack Daniel's (UK digital agency from 2022, since replaced) and Eucerin (search marketing for Beiersdorf from 2024) (conflict-of-interest screen of v0.62, DEVIATIONS Entry 0, Part F). These five brands stay in every analysis as locked. The situation questions name no brand; headphone situations stay inside audiophile listening, because consumer, sport and true-wireless uses are where Samsung-owned brands compete. Brands outside the registries named in answers, which may include Samsung-owned brands, are not scored and their mentions are not counted. Acquisition, coding and scoring are automated against the locked registries, and the pre-registration was locked and deposited before any v1.12 call. Samsung Electronics had no role in the design, conduct, analysis or reporting of this work.

In this release Denon and the five agency-tie brands stay in every analysis; every statistic is also reported without Denon (SA) and without all six (S-COI). All statistics are computed automatically from locked inputs under this pre-registration.

### Funding {-}

Self-funded. No external funding supported this research.

### Ethics {-}

Not applicable; no human subjects. The release analyses scores computed from responses of large language models queried under their public interfaces.

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.

## 16. Files and lock steps

**In r0 (2026-11-26):** this file (with Appendices A and B); `osf/aias_4_0/anchor/DEVIATIONS.md` (Entry 0, draft); the pre-build under `papers/aias_4_0/` and `reports/aias4_release_report_content.py`. **At r1:** GB's values and Stage 1 commit; `gb.*` and `r3.*` source keys re-pointed to `v1.22-prereg-r1` and `aias-3-0-prereg-r1`; the U4 count (read-only); `prereg/precision_aias_4_0.json` (choice 5). **At the lock:** lock manifest; commit; tag; push; anchor; OSF `ec6wh/aias_4_0/`; Appendix A to `v43/prereg/` (`[OPEN: file name per v0.43's convention]`). **After the lock:** `osf/aias_4_0/scripts/score_aias_4_0.py` and tests; outputs under `osf/aias_4_0/outputs/`.

## 17. Choices and open items for the pre-registrant (each with a default; silence = default)

1. **When r1 reaches him.** The day GB = PASS (~Sun 12/6), lock 24 hours later (**default**).
2. **A passing composite.** Reported as a candidate, not adopted (**default**); or adopted as provisional.
3. **Grounding score.** G\*_t4, Paper A's, same week as the score set (**default**); or G\*_pool (more units; new estimand, partly seen).
4. **Calibration selection.** Partial t4 → t5 retest (**default**, §4.5); or AIAS 3.0's split-half over situation halves; or no selection (report the eight rows).
5. **Precision note for H4_G_Joint** (j = 3, n = 30 and 33, five categories, the Preview's generator and bands), synthetic only, in r1 (**default**); or lock without it.
6. **Minimum n of the predictive Grounding test.** 30 (**default**); or v0.43's general floor of 60 (UNDETERMINED by construction with 42 rated).
7. **Tier of H_Pred_Grounding_Confirm in v0.43.** SECONDARY (**default**, as 3.0's Coverage leg); or PRIMARY.
8. **v1.22 Paper B's paper before AIAS 4.0?** The programme order is Paper A → Paper B → release; for Coverage, Paper B (v1.19) was published before 3.0. **Default:** v1.22's Stage 1 output (committed, deposited) is what 4.0 reads; the Paper B paper publishes before or with 4.0 `[OPEN: its date]`.

**`[OPEN]` items:** GB's outcome and date (~12/6, estimate); U4's size (bound 33); whether the Preview's runner moves Grounding into K on GB (§5.4); whether t4's S-Q tables cover S1 (§10.2); the v0.43 amendment file name; the release that reports the predictive result; Amazon categories for any Keepa amendment; v1.21's gate date (Appendix B); seeds for the parallel `aias-5.0-draft` lane.

---

## Appendix A. Draft amendment to v0.43 (§2.6): Grounding in Stage 2

*To be deposited as v0.43's dated amendment with the AIAS 4.0 lock, before the first Stage 2 outcome pull (no earlier than Wed 2027-03-10). It changes no locked text of v0.43.*

**Amendment, dated [date of deposit]: Grounding (v1.13, completed by v1.22) added to Stage 2.** Under §2.6, a component whose Paper A gate did not fail is added: v1.13's gate was MARGINAL (`v1_13_verdicts.json`, `07d0e6c`), completed to PASS by v1.22's rule GB `[r1: Stage 1 commit and date]`.

- **`H_Pred_Grounding_Confirm` (SECONDARY).** X = G\*_t4 (N3, search on; v1.13 §2.4; `units[].G_star` at `07d0e6c`; rated units only); Y = the change from W(2026-11-07) to W(2027-03-06) (§2.4); Z = {L at W(2026-11-07), P_new at t4} (§2.1); ρ_pw|Z; one-sided permutation p, 10,000 draws, seed 430052; bootstrap intervals as §2.1; verdict rule of §2.1 unchanged, including REVERSED; minimum n 30 units with a defined outcome.
- **Reported beside it (no verdict):** per substrate (§2.8 item 1); G\*_pool in place of G\*_t4; S-Q as §10.2 of the AIAS 4.0 pre-registration.
- **Data.** Stage 2's three outcome pulls as §4.5 fixes them; no request added; no sales-rank outcome added.
- **Effect on the locked text.** None.

## Appendix B. If Sentiment (v1.21) takes Grounding's place

Applies only under §1.4's second row (GB not PASS; v1.21 GATE PASS). The structure of §2–§17 is unchanged; these substitutions are made at r1 of the Sentiment version (the pre-build switches with `--part sentiment`; every Grounding-only sentence lives in `PARTS["grounding"]`):

1. **Pre-check (v1.21 §8, binding).** "Before any calibration that combines Sentiment with another component, ρ_w(TONE, that component) is computed on the same units under the same bands; FALSIFIED there turns PASS into FAIL." AIAS 4.0 computes ρ_w(TONE_t4, P), ρ_w(TONE_t4, C\*), ρ_w(TONE_t4, Cov\*) on each pair's complete set, first, as v1.21's check. Any FALSIFIED → Sentiment's PASS becomes FAIL, AIAS 4.0 is not Sentiment, and §1.4's third row applies.
2. **Score.** X = TONE_t4 (v1.21 Stage J, t4 re-scored; search off, so §13 item 1 drops), rated by v1.21 §3.3's rule `[r1: path and column]`. G1 = v1.21 GATE PASS (H1_t5, H2_t5, H3_t5, H4 CONFIRMED; H5_t4 not FALSIFIED).
3. **Calibration.** SHRINK uses κ = v1.21's rating floor and the scale's neutral point as v1.21 §3.2 defines it `[r1]`; the selection uses TONE_t5 (v1.21) in A_t5†.
4. **Dissociation.** H4_S_Joint (R_adj of TONE on P, C\*, Cov\*, j = 3, seed 404001); H4_S_Cov_U4 class-bearing as G3 (its pre-check value from step 1 carried if U4 equals that set). **G4 does not exist:** the Preview's Sentiment is v1.11's score applied to t4, not v1.21's tone (Preview §3.4), so it prints no row for TONE; the class rests on G2 and G3. Programme order differs from the Preview's (P → C → R → S → Cov → G): the released order is P → C → Cov → S, so TONE's I-test predecessors are P, C\* and Cov\*.
5. **Wording.** "Grounding" → "Sentiment"; W10 → "Sentiment is AI-judged and provisional until the human-label check (v1.21 LABEL)"; W6 → v1.21 H4 (t4 → t5 retest with the within-answer shuffle null); headlines as §6.2 with "on answers its test had not seen" in place of "on a second wave of answers".
6. **Predictive leg.** `H_Pred_Sentiment_Confirm`, X = TONE_t4, seed 430053, otherwise as Appendix A (v1.20's FALSIFIED was Sentiment Paper A's separability result on the earlier measure; the redesign's PASS is the gate §2.6 reads `[OPEN: confirm this reading of §2.6 at r1]`).
7. **Dates and deposit.** Lock 24 hours after r1 (the day v1.21's GATE = PASS, date `[OPEN]`); ship Fri 2027-02-19. A lock in 2026 deposits to ec6wh; from January 2027 the pre-registration goes to OSF Registries and data, code, paper and report to Zenodo (CLAUDE.md, Nov 25; needs Pablo's Zenodo token and the December test deposit).
