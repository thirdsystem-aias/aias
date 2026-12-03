---
title: "AIAS v1.30: Score-change split and transition tables on archived waves"
subtitle: "Pre-registration DRAFT r0 (two method notes, one registration)"
date: "Thursday, December 3, 2026"
---

AIAS™ Measurement Program, Third System™. Two method notes from the S&P lessons work order: **Note A, score-change split** (work order section 4; control panel Next list row 43; still_needs_aias5.md row A4) and **Note B, transition tables** (work order section 5, step 1; row 44; row A5). Pre-registration **DRAFT r0**, written Thursday 2026-12-03 in the afternoon (US Central) by lane C6 of the control chat, for Pablo's review. Nothing is locked, tagged, pushed or deposited. No model was called for this draft, and the study calls none: both notes read archived waves only. Branch `sp-change-notes-prereg`, from `v0.45-scored` at `f6827c7` (the commit that holds t5's scored files and its apostrophe sensitivity).

**Lock rule** [proposed, as v1.26's of Thu 12/3 8:18 am]: this pre-registration locks on Pablo's ok through the control chat, or 24 hours after the final draft reaches him if he says nothing, whichever comes first. The lock is tag `v1.30-prereg-r1` on origin, and the external anchor is deposited before the run.

Pre-registrant: Pablo Ulpiano González Castro.

**Marks.** **OPEN** = not settled in this draft; each is closed at the lock (§19). **[proposed]** = a value or rule this draft chose; each stands as written at the lock unless Pablo changes it.

## For Pablo: what this is, in plain words

The S&P lessons asked for two tools before the Index shows changes over time. This study builds both on answers the program already has and runs them once.

- **Note A (score-change split)** explains a brand's Presence change between two waves. Part of a change moves the whole category (every brand in it); the rest belongs to the brand. When the model panel itself changed, the category-wide part is the new panel's effect and the brand's own part is the new panel's view of that brand. The note also shows which provider's models carry each part, and how much of the brand's own part answer-to-answer noise would produce anyway.
- **Note B (transition tables)** counts how brands move between Presence bands from one wave to the next, in which direction and by how many bands, and how often the top and bottom quarter of each category stay there. Every table sits beside what noise alone would produce.

**Inputs:** the five waves of the five-category omnibus (112 brand units): t1 (May 20 to 26), t2 (Jun 10) and t3 (Nov 9) on the six 2024 and 2025 models; t4 (Nov 11) and t5 (Dec 3) on the three 2026 flagships. **Cost:** $0 in model calls. **When:** lock as soon as you approve r1 (December); run in the week of Mon Jan 11, the slot you approved on Nov 23 ((e): "January, archived data, no API").

### Choices for Pablo (each has a recommendation; silence = the recommendation)

1. **One pre-registration for both notes** (v1.30, Notes A and B), with two separate outputs and write-ups. Recommended: yes (reasons in §0.1).
2. **Study number v1.30**, the next free one (§0). Recommended: yes.
3. **Coding:** the apostrophe-corrected coding (S-Q) in all five waves as the primary; the published coding as sensitivity S-PUB (§3.5). Recommended: yes, because a change between a corrected and an uncorrected wave is a coding error.
4. **Presence bands** on recall Presence π̂ with edges at 0, 1/6, 1/2 and 5/6 (B0 to B4, §5.1). Recommended: yes. Public names wait for item (f).
5. **Inputs t1 to t5 only.** Row 43 also named v0.32; t1 to t5 already hold v0.34 (t1 to t2) and the AIAS 2.0 waves (§1.2). Recommended: t1 to t5.
6. **Search off (S0) as primary** at t4 and t5, because t1 to t3 had no tools; search on (S1) as a sensitivity on t4 to t5. Recommended: yes.
7. **Presence only.** Consistency (φ) is left out; the Presence score P (recognition with recall) enters only as a t4 to t5 sensitivity of Note A. Recommended: yes.
8. **Timing:** lock on your ok of r1 (December); run in the week of Jan 11; an earlier run only on your go. Recommended: yes. Row 43 already says the split "locks at once" because its data are archived, and an early lock leaves fewer chances for other work to touch these statistics first.
9. **Deliverables** as rows 43 and 44: Note A, a methodology note and a brief (not SSRN); Note B, a brief with one chart and a methodology appendix; both through the full gate. Recommended: yes.
10. **"Not scored" floor for these notes:** fewer than 90% of a unit's expected answers in a wave (§5.2). It binds nothing in t1 to t5; the Index's own floor stays open (index rules, OPEN 6). Recommended: yes.

## 0. Status, scope and lineage

| Field | Value |
|---|---|
| Status | **DRAFT r0**, Thu 2026-12-03; not locked, not tagged, not deposited |
| PHASE_ID | **v1.30** [proposed]. Checked Thu 2026-12-03 about 16:00 CT: no local or origin tag `v1.30*`, no branch naming v1.30, no `osf/methodology/v1_30` on any branch, and the roadmap file names no v1.30. Taken that day: v1.27 (`predictive-past-prereg`), v1.28 (`il-coverage-followup-prereg`), v1.29 (lane C4, `coverage-set-prereg`); lane C5's #62 draft is v0.50. Re-checked at the lock. |
| Plan rows | still_needs_aias5.md A4 and A5 (branch `aias-5.0-draft`, `papers/aias_5_0/STILL_NEEDS_aias_5_0.md`, written Nov 26); control panel Next list rows 43 and 44 (Nov 30 export, §1.1) |
| PHASE_TYPE | methodology study; re-analysis of archived waves; no acquisition, no model call, no network |
| Inherits, unchanged | the omnibus registries (v0.19 to v0.23); the certified mention matchers; k and recall Presence π̂ as defined in v0.42 §2.1 and v0.45 §2.1; the S-Q recoding rule (v0.42 erratum of Nov 25; v0.45 DEVIATIONS Entry 2) |
| Design rules | the seven rules for outcome-study pre-registrations (standing rule 6), applied where relevant (§15) |

### 0.1 One pre-registration or two

One. The two notes are separate tools with separate outputs and write-ups, labelled **v1.30-A** and **v1.30-B**, under one registration, for four reasons.

1. **Same inputs.** Both read the same five waves at the same commits, the same 112 units and the same corrections. One input manifest and one set of parity gates (§7) guarantee that both notes read identical numbers.
2. **Blindness.** Note A's per-unit changes decide Note B's band moves. Locked one after the other, the second note would be written after the first note's outputs exist. One lock before either runs keeps both blind to their own statistics.
3. **One noise baseline.** The same null draws (§4.4) give Note A's noise labels and Note B's noise tables, so a brand called "within noise" in A and the tables of B rest on the same draws.
4. **Precedent.** v1.6 carried three increments in one methodology pre-registration and one paper.

Two registrations would let each note be cited on its own; the labels v1.30-A and v1.30-B and their separate output files serve that. Pablo's call (e) approved "slots for the two method notes"; one registration fills both slots (choice 1).

## 1. Background: what S&P lessons (e) asked for

### 1.1 The record, quoted

- **Call (e)** of "S&P lessons: seventeen calls" (control chat, Sun 11/22, 10:54 pm; updated to the work order's v1.2 on Mon 11/23, 7:50 am). Source: the control panel as exported on Nov 30 (branch `continuity-exports`, commit `4201d0f`, `exports/2026-11-30/panel/tab1-control-panel.md`, line 444): "(e) Slots for the two method notes (score-change split, transition tables): January, archived data, no API. Recommended." The same entry ends: "'ok to all' takes every recommendation and suggestion above." Pablo answered "Ok to all" on Mon 11/23 at 7:58 am (CLAUDE.md, "S&P lessons: standing rules"); rows 43 and 44 carry "(e) approved Mon 11/23".
- **Row 43** (same export, line 635): "S&P lesson 4, explain every score change (claude/runner-sp-lessons-nov22.md §4): a method note that splits a Presence change into panel, category, brand and interaction effects on per-model rates, tested on v0.32, v0.34 and the AIAS 2.0 rounds; archived data, so it locks at once; methodology paper and brief, not SSRN; full gate." Timing: "January (on Pablo's go)".
- **Row 44** (line 636): "S&P lesson 5, transition tables, "(prelim)", Watch and Outlook (claude/runner-sp-lessons-nov22.md §5): band-to-band transition tables from archived data first (a brief with one chart and a methodology appendix, full gate), then the "(prelim)" label, a rule-based Watch and an Outlook defined from data only, written into the Tracking and Navigator specs. v1.1 additions: a persistence view in step 1 (top and bottom quartiles by category over two non-overlapping spans, a closed-or-renamed outcome column, a baseline from sampling noise; later a named series on a fixed cadence), a short "no change" note when a re-measure closes a Watch, severity beside direction each round (average band move, risers-to-fallers ratio), "not scored" below a stated answer floor, and no advance notice to brands before public rounds (Pablo's go)." Timing: "Tue 12/1 sweep may look (exploratory); step 1 in January".
- **Plan rows** (still_needs_aias5.md, Nov 26): "A4 | Score-change split method note (S&P lessons (e), Pablo "ok to all" Mon 11/23: "January, archived data, no API") | omnibus waves t1–t3 (v0.41 three-wave table), t4, t5 | ~Mon 1/11 | week of 1/11"; "A5 | Transition tables method note (same decision) | same as A4 | ~Mon 1/11 | week of 1/11".
- **Index rules v1.0 draft** (`docs/sp/01-index-rules-v1.0.md`, branch `corrections-nov30`): "Bands come in January (work order section 5, step 1), and their names wait for item (f)"; "A brand keeps its band, or its place in a category's top list, until it crosses the edge by more than the noise width measured from the data"; "Outlook (positive, stable or negative) stays out of version 1.0. It comes only after the transition tables give base rates (section 5, step 4)"; "Movement per round. Each round reports, per category, the average band movement, the ratio of risers to fallers and the share of brands trending down"; open item 6, "The 'not scored' floor for Presence. The work order gives none."

The work order itself (project doc `claude/runner-sp-lessons-nov22.md` v1.2) could not be read by this lane (no copy on the Mac; the project docs are not reachable from here). Its sections 4 and 5 are known here through the rows above. Before the lock, the control chat checks this draft against them (§19, item 2).

### 1.2 Scope decisions taken from the record

- **Step 1 only.** Row 44's later steps ("(prelim)" label, Watch, Outlook, the "no change" note, the named series) are not part of this study. Note B gives them base rates; Outlook still needs Pablo's go on its definition.
- **Inputs.** Row 43 named "v0.32, v0.34 and the AIAS 2.0 rounds"; the Nov 26 plan names t1 to t5. v0.34 is the t1 to t2 wave and the AIAS 2.0 release rests on the omnibus waves through t3 (v1.9), so both are inside t1 to t5. v0.32 (the two-arm cross-generation test) is left out at r0: its panel and registry were not checked by this lane, and the decomposition below is identified without it (§3.6). Choice 5.
- **Bands.** No band definition exists yet (index rules: "Bands come in January"). This study proposes one (§5.1), fixed before any band is computed.

## 2. Research questions

- **RQ-A (Note A).** For each brand unit and each step between consecutive waves, how much of its Presence change is category-wide and how much is its own; at the panel switch, how much comes from the new panel as a whole and how much from the new panel's view of that brand? Which providers' models carry each part? How much of the brand's own part would answer-to-answer noise produce on its own?
- **RQ-B (Note B).** How often do brand units move between Presence bands from one wave to the next, in which direction and by how many bands, pooled and within category? How often do the top and bottom quartiles of a category stay there over two non-overlapping spans? How much of that movement would noise alone produce?

## 3. Inputs, waves and definitions

### 3.1 Waves

| Wave | Study | Collected (UTC) | Panel | Condition | Runs | Phase B answers per model, substrate and run |
|---|---|---|---|---|---|---|
| t1 | v0.19 to v0.23 (t1 rows of v0.41's table) | 2026-05-20 to 05-26 (v0.19 05-20, v0.20 05-21, v0.21 05-22, v0.22 05-25, v0.23 05-26; `score_v41.py` T1_DATE) | L6 | no tools | 1 | 6 |
| t2 | v0.34 | 2026-06-10 | L6 | no tools | 1 | 6 |
| t3 | v0.41 (prereg `f515fb6`, scored `119a8b9`) | 2026-11-09 | L6 | no tools | 1 | 6 |
| t4 | v0.42 (prereg `58d1891`, scored `31c64c6`) | 2026-11-11, 02:57 to 09:50 | N3 | S0 and S1 | 3 | 6 per condition |
| t5 | v0.45 (prereg `f827d9d`, acquisition `f8c1c76`, scored `2d83c30`, S-Q `f6827c7`) | 2026-12-03, from 06:07 | N3 | S0 and S1 | 3 | 6 per condition |

L6 = Claude Opus 4.5, Claude Sonnet 4.5, GPT-4o, GPT-4o mini, Gemini 2.5 Flash, Gemini 2.5 Flash-Lite (two models per provider). N3 = Claude Fable 5.2, GPT-6 Astra, Gemini 4 Argon (one per provider). Six Phase B questions per substrate, 30 in all, worded identically in every wave (v0.42 §4.1, v0.45 MC_Probe_Parity).

### 3.2 Pinned files

Every file is read from git objects at the commit shown, never from a working tree. Full SHA-256 values, blob ids and byte sizes for all 35 pinned files, the 2 coding notes and the 3 tie-errata drafts are in `prereg/inputs_v1_30.json`, written by `prereg/inputs_v1_30.py` (hashes and counts only).

| Input | Commit (ref) | Path | SHA-256 (first 16) |
|---|---|---|---|
| t1 to t3 table (`k_per_model`, `pi_hat`, `C_P` per wave) | `119a8b9` (`v0.41-scoring-locked`) | `osf/v41/v41_three_wave_table.csv` | `dd239926886f24f3` |
| t1 to t3 loading and coding path | `119a8b9` | `osf/v41/scripts/score_v41.py` | `c4231b6805896a07` |
| t4 brand table, published | `31c64c6` (`v0.42-scoring-locked`) | `osf/v42/v42_brand_table.csv` | `792e14addb7ad1ef` |
| t4 brand table, corrected | `b3eb526` (branch `v0.42`) | `osf/v42/v42_brand_table_corrected_2026-11-25.csv` | `de8559cbe21db91e` |
| t4 erratum | `b3eb526` | `osf/v42/ERRATUM_2026-11-25.md` | `786f23c42240a5c3` |
| t4 coded Phase B, published (5 files) | `31c64c6` | `osf/v42/data/coded/v{19..23}_phase_b.csv` | in the JSON |
| t4 coded Phase B, S-Q (5 files) | `f6827c7` (`v0.45-scored`) | `osf/v45/sensitivity/t4_SQ/coded/v{19..23}_phase_b.csv` | in the JSON |
| t4 coder and scorer | `31c64c6` | `osf/v42/scripts/code_t4_v0_42.py`, `score_v0_42.py` | `d0e4e685b5e3e1d9`, `21ce0c355a428762` |
| t5 unit table, published | `2d83c30` (`v0.45-scoring-locked`) | `osf/v45/v45_unit_table.csv` | `764503bfa1dff2e6` |
| t5 coded Phase B, published (5 files) | `2d83c30` | `osf/v45/data/coded/v{19..23}_phase_b.csv` | in the JSON |
| t5 unit table, S-Q | `f6827c7` | `osf/v45/sensitivity/out/v45_unit_table_SQ.csv` | `dbe3d00ca6f12ed1` |
| t5 coded Phase B, S-Q (5 files) | `f6827c7` | `osf/v45/sensitivity/out/coded_t5/v{19..23}_phase_b.csv` | in the JSON |
| S-Q cell lists | `f6827c7` | `osf/v45/sensitivity/out/flips_t5_SQ.json`, `t4_SQ/flips_t4_SQ.json` | `1c337b71002b5dce`, `7f1c1dc7661cb96d` |
| S-Q recoder | `f6827c7` | `osf/v45/sensitivity/quotes_v0_45.py` | `267f9c85b0075837` |
| Coding notes of Nov 25 (v0.41, v0.20) | outside git; the runner's staging copies | `_runner_tmp/r1125/stage_note_v41/`, `stage_note_v20/CODING_NOTE_2026-11-25.md` | `1a099e186c8f8f01`, `5e34b35245c06bd3` |
| Tie errata of Nov 30 (drafts) | `0874027` (branch `audit-phase-nov30`) | `papers/phase_audit_2026-11-30/osf/v41/paper/ERRATUM_2026-11-30.md`, `.../methodology/v1_8/ERRATUM_TIES_2026-11-30.md`, `corrections_log_rows_12-17_DRAFT.md` | `ac116299c6315039`, `bff22d0827c09360`, `66a8e5f682baced6` |

Still to pin before the lock (§19, item 5): the t1 to t3 raw Phase B files that the locked v0.41 loading path reads, which Note A's and Note B's answer-level null needs (§4.4).

### 3.3 Units and counts (counted at r0; no value read)

112 brand units: v0.19 audiophile headphones 16, v0.20 skincare 24, v0.21 cosmetics 24, v0.22 automotive 24, v0.23 premium spirits 24. `inputs_v1_30.py` (45 checks, all pass) finds the same 112 (substrate, brand) units at t1, t2 and t3 (336 rows, 112 per wave, six per-model counts per row), in both t4 brand tables, in both t5 unit tables and in all 20 coded Phase B files; each coded file has 3 models, conditions S0 and S1, runs 1 to 3 and 6 answers per model, condition and run; the S-Q files have exactly the published files' cells. One brand, Rare Beauty, is two units in two categories; each unit counts once (sensitivity S-ONCE drops its second unit, §8).

### 3.4 Quantities

- **k_{b,m,r,t}:** the number of the six Phase B questions of unit b's substrate whose answer by model m in run r at wave t names b (v0.42 §2.1). At t1 to t3, R = 1 and k is the locked `k_per_model`.
- **Per-model rate** r_{b,m,t} = Σ_r k_{b,m,r,t} ÷ (6 · R_t), with answered calls as the denominator (every call of t1 to t5 was answered; gate G5).
- **Recall Presence** π̂_{b,t} = mean of r_{b,m,t} over the models of the wave's panel. With equal denominators this equals v0.42's pooled π̂ exactly (gate G5).
- **Provider rate** q_{b,p,t} = mean of r_{b,m,t} over provider p's models in the panel (two on L6, one on N3). Because L6 has exactly two models per provider, π̂_{b,t} = (1/3) Σ_p q_{b,p,t} on both panels, exactly.
- **Category level** C_{c,t} = mean of π̂_{b,t} over the n_c units of category c. **Brand position** D_{b,t} = π̂_{b,t} − C_{c,t}. **Provider category level** Q_{c,p,t} = mean of q_{b,p,t} over the units of c.
- Primary condition: S0 at t4 and t5 (t1 to t3 had no tools). S1 enters only through sensitivity S-S1 (§8).

### 3.5 The two corrections

**(a) The apostrophe (v0.42 erratum of 2026-11-25, `b3eb526`; coding notes for v0.20 and v0.41 of the same date; v0.45 DEVIATIONS Entry 2, `47f1748`).** The matchers missed "Paula's Choice" and "L'Oréal Paris" when a model wrote them with a typographic apostrophe (U+2019). The erratum states the rule for comparisons: "The miss has to be corrected in both waves of a comparison together." Every output of both notes compares waves, so one coding is used in all five waves.

- **Primary: S-Q.** U+2019 and U+2018 are read as U+0027 before matching, in the v0.20 and v0.21 matchers (v0.23's matcher already accepts both; no other registry name has an apostrophe). Sources: t1 to t3 re-coded through the locked v0.41 loading path with that replacement, as the coding note did (3 cells change: at t1, Paula's Choice, GPT-4o, q3; at t3, Paula's Choice, GPT-4o mini, q6, and L'Oréal Paris, GPT-4o, q1; none at t2); t4 from v0.45's `sensitivity/t4_SQ/coded/` (46 cells, the corrected brand table's values); t5 from v0.45's `sensitivity/out/coded_t5/` (cells listed in `flips_t5_SQ.json`).
- **Sensitivity S-PUB:** the published coding in all five waves. Every unit and step whose split label (§4.4) or band move (§5) differs between S-Q and S-PUB is listed.
- **Why S-Q leads.** These notes explain changes. Under the published coding the miss is 1 cell at t1, 2 at t3 and 46 at t4, so a step into t4 would show a coding error as a change (the erratum gives Paula's Choice on N3, S0 at t4: π̂ 0.315 published, 0.759 corrected). No output ever compares a corrected wave with an uncorrected one.

**(b) Ties (Nov 30 errata, drafts on `audit-phase-nov30` at `0874027`; corrections log rows 12 to 17, draft, not posted at r0).** φ was computed in floating point, so exactly equal values were ranked by rounding noise; the fix ranks ties as ties using exact fractions. These notes use no φ, but they compare values with band edges and rank units within categories, where the same fault could occur. Rules:

1. Every rate, mean, change, effect and sum of squares is computed in exact rational arithmetic (Python `fractions.Fraction` from integer counts). Floats appear only in display columns, beside the exact value written as "numerator/denominator".
2. Band membership compares exact values with exact edges; a value equal to an edge goes to the upper band, by rule.
3. Quartile membership and every rank keep tied units together (§5.5).
4. Null p-values are ratios of integer counts.

The v0.41 tie erratum and the v0.41 coding note were never computed together (the tie erratum: "the combined effect of the two was not computed"). These notes recompute no v0.41 statistic, so they neither need nor supply that combination.

### 3.6 Steps, spans and the one identifying assumption

| Label | From, to | Panel | Kind | Gap |
|---|---|---|---|---|
| S12 | t1 to t2 | L6 | fixed panel | 15 to 21 days |
| S23 | t2 to t3 | L6 | fixed panel | 152 days |
| S34 | t3 to t4 | L6 to N3 | panel switch | about 2 days |
| S45 | t4 to t5 | N3 | fixed panel | 22 days |
| L13 | t1 to t3 | L6 | fixed-panel span (S12 + S23) | about 5.5 months |
| X35 | t3 to t5 | L6 to N3 | cross-panel span (S34 + S45) | about 3.5 weeks |
| X15 | t1 to t5 | L6 to N3 | cross-panel span (all four steps) | about 6.5 months |

**Identifying assumption (stated before any computation).** The two days between t3 and t4 add nothing beyond noise, so the whole S34 change is credited to the panel switch. v0.42 §2.2 used the same reading ("a value below 0.70 across a few days is attributable to the change of model generation, not to time"). No wave asks both panels at once, so the assumption cannot be tested inside t1 to t5; §16 lists it first.

## 4. Note A (v1.30-A): the score-change split

### 4.1 The split

For unit b in category c and a step from wave t to wave t′, the change ΔP_b = π̂_{b,t′} − π̂_{b,t} is written as the sum of four named effects. Since π̂_{b,t} = C_{c,t} + D_{b,t} at every wave, ΔP_b = ΔC_c + ΔD_b exactly, and the step's kind (§3.6) decides which names the two parts carry:

| Step kind | ΔC_c (shared by every unit of the category) | ΔD_b (this unit's own part) | The other two |
|---|---|---|---|
| Fixed panel (S12, S23, S45) | **CATEGORY** effect | **BRAND** effect | PANEL = INTERACTION = 0 |
| Panel switch (S34) | **PANEL** effect: the new panel names this category's registry brands more or less often overall | **INTERACTION** effect (panel × brand): the new panel's view of this unit relative to its category | CATEGORY = BRAND = 0 (assumption, §3.6) |

For a span, each effect is the exact sum of its steps' effects. For X15: PANEL = ΔC_c(S34); CATEGORY = ΔC_c(S12) + ΔC_c(S23) + ΔC_c(S45); BRAND = ΔD_b(S12) + ΔD_b(S23) + ΔD_b(S45); INTERACTION = ΔD_b(S34). The four sum to π̂_{b,t5} − π̂_{b,t1} exactly; the residual (ΔP_b minus the four effects, as a fraction) must be 0 for every unit, step and span.

**Squared movement per step.** Within a category the D values average to zero at every wave, so Σ_{b∈c} ΔD_b = 0 and the squared movement splits with no cross term: Σ_{b∈c} (ΔP_b)² = n_c (ΔC_c)² + Σ_{b∈c} (ΔD_b)², exactly. Per step and category, and pooled by summing over categories: SS_C (category-wide), SS_D (unit-specific), and the share SS_C ÷ (SS_C + SS_D). This is reported per step only; on cross-panel spans PANEL and CATEGORY are both category-wide and their squares do not separate.

### 4.2 Per-provider contributions ("on per-model rates")

Because π̂ = (1/3) Σ_p q_{b,p} on both panels, ΔP_b = Σ_p (1/3) Δq_{b,p}, and each provider's term splits into its category-wide part (1/3) ΔQ_{c,p} and its unit-specific part (1/3)(Δq_{b,p} − ΔQ_{c,p}). Summed over the three providers, the category-wide parts give ΔC_c and the unit-specific parts give ΔD_b, exactly. On S34 a provider's term compares its N3 model with the mean of its two L6 models, as v0.42's per-provider generation pairs did. On L6 steps the two models of each provider are also shown one by one (descriptive).

### 4.3 The explanation line (what the Index would print)

For each unit and step, one line built by rule from the exact values [proposed]:

"Presence {±x.xxx}: category-wide {±y.yyy} ({CATEGORY or PANEL}); this brand {±z.zzz} ({BRAND or INTERACTION}, {beyond noise | within noise | no noise test}){; mostly {provider}}."

Numbers are rounded half to even to three decimals from the exact values. A provider is named only when its unit-specific part has the same sign as ΔD_b and at least half of its absolute size; otherwise no provider is named. On S34 the noise field reads "no noise test" (§4.4).

### 4.4 Noise baseline: the swap null (fixed-panel steps)

**Idea.** If nothing changed between two waves beyond answer-to-answer noise, the two answers given to the same question by the same model (and, at t4 and t5, in the same run number) are exchangeable between the waves. One null draw flips a fair coin for each such cell and, where it lands heads, swaps the two answers, each with every registry brand it names. All quantities are then recomputed from the swapped answers, in exact arithmetic.

- **Cells per draw.** L6 pairs (S12, S23, L13): 6 models × 30 questions = 180 (L13 pairs t1 and t3 answers directly). S45: 3 models × 30 questions × 3 runs = 270 in S0, and the same in S1 for S-S1. Cell counts follow from the design and the counts in §3.3.
- **Draws.** 10,000 per pair (seeds §10). The same draws serve Note A, Note B and every sensitivity of that pair.
- **What it keeps and what it cannot do.** The swap keeps each question's own pull and which brands an answer names together. It cannot be built for S34, whose two waves have different models; S34 is reported with no noise test, and the fixed-panel pairs' null ranges are printed beside it as a reference scale, labelled as such.

**Labels.** For each unit and fixed-panel pair, p_D = (1 + number of draws with |ΔD\*_b| ≥ |ΔD_b|) ÷ 10,001; for each category, p_C likewise on ΔC_c. A part is **beyond noise** iff p < 0.05, else **within noise**. Noise alone would mark at most about 5.6 of the 112 units beyond noise on a pair (0.05 × 112 = 5.6); the note prints that figure beside the observed count. Per pair it also prints the null mean and 95th percentile of SS_D beside the observed SS_D.

### 4.5 Outputs

- `outputs/v130_note_a_units.csv`: one row per unit and step or span: ΔP_b and the four effects (exact and display), the six provider parts, p_D, p_C, the labels and the explanation line.
- `outputs/v130_note_a_summary.json`: per step, category and pooled: SS_C, SS_D and the share; the null mean and 95th percentile of SS_D; the observed and expected counts of units beyond noise; the largest absolute residual (must be 0).
- The same two files for each sensitivity (§8), with the sensitivity's tag in the file name.

### 4.6 Usable result and reading rules (Note A is descriptive)

Note A tests no hypothesis and carries no verdict words. **Usable** iff (1) gates G0 to G7 pass (§7); (2) every one of the 112 units has all four effects for every step and span with a residual of exactly 0; (3) the swap null ran with 10,000 draws for S12, S23, L13 and S45. A residual other than 0 is a code fault: the run stops, and a DEVIATIONS entry comes before any fix.

**Reading rules** [proposed]:

1. On a fixed-panel pair, if the observed SS_D is at or below the 95th percentile of its null draws, the note says that unit-specific movement on that pair is not distinguishable from noise as a whole, and every explanation line of that pair carries that caution.
2. A unit's own part is called a change only when it is beyond noise; within noise it is called "no change beyond noise", whatever its sign.
3. The split describes where a change sits, never why it happened. Nothing in Note A speaks to sales, markets or brand quality.
4. S34 lines describe the panel switch under the assumption of §3.6 and carry no noise label.

## 5. Note B (v1.30-B): transition tables

### 5.1 Presence bands [proposed; names wait for item (f)]

| Band | Rule on π̂ (exact) | In a model's six answers, on average |
|---|---|---|
| B0 | π̂ = 0 | named in none of the panel's answers |
| B1 | 0 < π̂ < 1/6 | fewer than 1 (below the recall floor) |
| B2 | 1/6 ≤ π̂ < 1/2 | 1 to fewer than 3 |
| B3 | 1/2 ≤ π̂ < 5/6 | 3 to fewer than 5 |
| B4 | π̂ ≥ 5/6 | 5 or more |

Why these edges:

1. They are written in the unit the program already uses, the mean number of a model's six answers that name the unit (6π̂). The edge at 1/6 is the recall floor of v0.41, v0.42 §2.7 (item 3) and v0.45 §2.8 (item 3), set before t4 and t5 existed.
2. Every edge is reached exactly on both grids (L6, one run: π̂ moves in steps of 1/36; N3, three runs: steps of 1/54), so no value falls between grid points and an edge.
3. Fixed edges show level shifts: a panel that names more brands moves units up. Bands cut at each wave's quantiles would hide that. Quantiles are used where the work order asks for them (the persistence view, §5.5) and as sensitivity S-REL.

### 5.2 "Not scored" and "closed or renamed"

- **Not scored** [proposed for this note]: a unit is not scored at a wave if fewer than 90% of its expected Phase B answers were answered on the wave's panel (L6: 36 per unit; N3, S0: 54), or if the wave's own drop rule removed a panel model. Every call of t1 to t5 was answered (gate G5), so the rule is expected to bind nothing; the tables still carry the row and column, so the format is ready for the Index. The Index's own floor stays open (index rules, OPEN 6).
- **Closed or renamed** (the work order's outcome column): for each unit and pair, "recorded" with the record, or "none recorded", from the program's own records only (the five registries, the DEVIATIONS entries, and the brand master v1.0 draft if it records status). No outside lookup and no model call. "None recorded" means the program holds no record, which is weaker than a check (§16).

### 5.3 The transition tables

For each pair in **S12, S23, S34, S45 and L13** (primary) and **X35 and X15** (cross-panel, descriptive): a 6 × 6 table of counts of units by band at the start wave (rows B0 to B4, not scored) against band at the end wave (columns), **pooled** over the five categories and **per category**. Each unit counts once per table. Row shares are printed only for rows holding at least 5 units; smaller rows show counts only. Pooled tables sum to 112 units and category tables to n_c (a check).

### 5.4 Severity beside direction

Per pair, pooled and per category:

- risers (band up), fallers (band down) and unchanged; the risers-to-fallers ratio printed as "r : f" with both counts (no division, so f = 0 needs no rule);
- the average band move (mean of end band minus start band, signed) and the mean absolute band move;
- the share of units moving two bands or more;
- on L6 over t1, t2, t3: the share of units **trending down** (band fell at least once and never rose) and **trending up** (rose at least once and never fell) [proposed definitions].

### 5.5 Persistence view (work order v1.1 addition)

Two non-overlapping spans, each on one panel: **L13** (t1 to t3, L6) and **N45** (t4 to t5, N3; the S45 pair).

- **Quartiles, ties kept together.** Within each category at a wave, a unit is in the **top quartile** iff fewer than n_c/4 units of its category have a strictly higher π̂ (fewer than 4 of 16, fewer than 6 of 24), and in the **bottom quartile** iff fewer than n_c/4 have a strictly lower π̂. Tied units stay together, so a quartile can hold more than a quarter of its category; its size is printed, and so is the number of units at π̂ = 0 in a bottom quartile.
- **Persistence** = the share of the start wave's top-quartile units that are in the top quartile at the end wave, by the same rule there; the same for the bottom quartile. Per category and pooled (counts summed over categories), with the closed-or-renamed column beside.
- A named series on a fixed cadence comes later (row 44), outside this study.

### 5.6 Noise and reversion baseline

For the fixed-panel pairs S12, S23, L13 and S45, the swap null of §4.4 (the same draws) gives the expected transition table under no change: the mean count per cell over 10,000 draws, printed beside the observed counts with observed minus expected. For risers, fallers, units changing band, the average band move and both persistence shares, the note prints the null's 2.5th and 97.5th percentiles. Each draw measures both waves again from swapped answers, so units near an edge or at an extreme cross edges by noise in the null just as in the data. That is the reversion baseline design rule 7 asks for (§15). S34, X35 and X15 have no null.

### 5.7 Sticky bands (secondary)

The index rules let a brand keep its band "until it crosses the edge by more than the noise width measured from the data". For each fixed-panel pair, the noise width w is the 95th percentile of |Δπ̂\*_b| over all units and all 10,000 null draws of that pair (exact values). Under the sticky rule a unit keeps its start band at the end wave unless its end value lies more than w beyond an edge of that band; then it takes the plain band of its end value. The sticky tables and their severity figures are printed beside the plain ones. No sticky table is made for S34, X35 or X15 (no null, so no measured width).

### 5.8 Usable result and reading rules (Note B is descriptive)

Note B tests no hypothesis and carries no verdict words. **Usable** iff gates G0 to G7 pass, every primary table places all 112 units (pooled) and n_c units (per category), and the null tables exist for S12, S23, L13 and S45.

**Reading rules** [proposed]:

1. On a fixed-panel pair, movement is called **more than noise** only when the observed number of units changing band lies above the 97.5th percentile of its null draws; **within noise** inside the null's central 95%; **less than noise** below it (possible if the two waves were more alike than two independent answers usually are).
2. A row share is a **base rate** only on a fixed-panel pair and only for a row with at least 5 units; S34 rows describe the panel switch and are never called base rates.
3. Base rates from these waves describe one omnibus over about six months; the brief says so beside every rate it prints (§16).

## 6. Hypotheses

None. Both notes are descriptive method notes: they define two reporting tools and run them once on archived waves. No output carries CONFIRMED, MARGINAL, FALSIFIED or UNDETERMINED. What counts as a usable result is fixed in §4.6 and §5.8, and the reading rules there fix how each output may be worded.

Why no hypotheses: the work order asks for tools and base rates, and the main stability questions on these waves are already tested in locked studies (v0.34, v0.41, v0.42, v0.45). A new hypothesis on the same waves would test them again after their results are known.

## 7. Parity gates (before any v1.30 statistic)

A failed gate stops the run; the fix is logged in `anchor/DEVIATIONS.md` first. Gates print pass or fail and the number of mismatches, never a value.

- **G0.** Every pinned input has the SHA-256 recorded in `inputs_v1_30.json` and the lock manifest.
- **G1.** t1 to t3, published coding: the per-model counts built through the locked v0.41 loading path equal `k_per_model` of `v41_three_wave_table.csv` for all 336 rows, and π̂ equals `pi_hat` at the table's printed precision.
- **G2.** t4: per-model rates from v0.42's coded tables reproduce the `pi_<model>_S0`, `pi_<model>_S1`, `pi_N3_S0` and `pi_N3_S1` columns of `v42_brand_table.csv` for all 112 rows at the tables' printed precision (published coding) and of the corrected table (S-Q coding); the `t3_k_per_model` and `t3_pi_hat` columns of both tables equal the v0.41 t3 rows.
- **G3.** t5: per-model rates from v0.45's coded tables reproduce `pi_t4_S0`, `pi_t4_S1`, `pi_t5_S0` and `pi_t5_S1` of `v45_unit_table.csv` (published) and of `v45_unit_table_SQ.csv` (S-Q), at the tables' printed precision.
- **G4.** S-Q changes exactly the cells on record and no others, each from "not named" to "named": t1, 1 cell; t2, none; t3, 2 cells (with t1's cell, the three cells of the coding note, §3.5); t4, 46 cells (the erratum's table); t5, the cells of `flips_t5_SQ.json`.
- **G5.** Every model's answered Phase B count per unit and wave equals the design count (6 per run), so π̂ equals the mean of per-model rates exactly. If a wave fails, its π̂ uses answered-count weights (pre-specified fallback), the identity of §4.1 is restated with those weights, and the outputs say so.
- **G6.** The same 112 (substrate, brand) units in every wave and table. Passes at r0 (`inputs_v1_30.py`, 45 checks).
- **G7 (code).** On synthetic counts only: the four effects sum to ΔP exactly for every unit, step and span; a swap draw with every coin on tails reproduces the observed values; a draw with every coin on heads exchanges the two waves. At r0, `prereg/identities_check_v1_30.py` already checks the algebra this text asserts (the split's exact sum on steps and on X15, the zero cross term, the provider parts, the two swap cases and the band edges on both grids) on synthetic counts only (test-only seed 130099); it reads no archived file.

## 8. Sensitivities (reported beside; they never change a usable-result call)

- **S-PUB:** the published coding in all five waves (§3.5).
- **S-COI:** without Denon and the five agency-tie brands of §14 (Chevrolet, BMW, Bentley, Jack Daniel's, Eucerin): 106 units.
- **S-ONCE:** Rare Beauty's second unit left out of the pooled tables and sums (111 units).
- **S-REL:** Note B's tables, severity and noise baseline on within-category quartile bands (§5.5's tie rule) in place of the fixed bands.
- **S-S1:** S45 with search on (S1) at both waves, for both notes.
- **S-P (Note A only, S45 only):** the split of the Presence score P = 100 · (C_P/3 + 2π̂)/3 (v0.45 §2.2), which is a mean of per-model terms like π̂, so the same identity holds; the recognition part and the recall part are shown separately. The v0.23 recognition judge changed between t4 and t5 (v0.45's successor judge J1), so the spirits recognition part mixes a coding change; v0.45's judge parity record is cited beside it.

Each sensitivity re-uses the primary null draws of its pair. Every unit and pair whose label, band move or persistence status differs from the primary is listed.

## 9. Analysis plan; run exactly once

1. **Build** (`score_v1_30.py --build`): read every pinned file from git objects; re-code t1 to t3 under S-Q through the locked v0.41 path with U+2019 and U+2018 replaced before matching (the method of the coding note and `quotes_v0_45.py`); write one long table of answer-level indicators (wave, panel, condition, run, substrate, model, question, unit, named) for both codings.
2. **Gates** G0 to G7 (§7).
3. **Note A** (§4), **Note B** (§5), then the sensitivities (§8).
4. **Write** the outputs of §4.5 and `outputs/v130_note_b_tables.csv` (every table, observed and null expected, plain and sticky, pooled and per category) and `outputs/v130_note_b_summary.json` (severity, persistence, null percentiles, not-scored and closed-or-renamed counts).
5. **Exactly once.** `score_v1_30.py --run` refuses unless tag `v1.30-prereg-r1` is on origin and the external anchor is recorded, and refuses if `outputs/SCORED_ONCE_v1_30.json` or any output exists. It writes the SCORED_ONCE record (commit, start time, every input SHA-256) before any statistic. A crash after that is a DEVIATIONS entry, never a silent re-run.
6. **Write-ups** (rows 43 and 44), built only from the locked outputs: Note A, a methodology note and a brief; Note B, a brief with one chart and a methodology appendix. The briefs are in the managerial register and follow the book voice guide.

## 10. Seeds

Swap null draws, one seed per pair and condition: **130011** (S12), **130012** (S23), **130013** (L13), **130015** (S45, S0), **130016** (S45, S1, for S-S1). Each seeds `numpy.random.default_rng`; a draw is one coin per cell, cells in a fixed order (substrate, model, question, run); 10,000 draws per seed. The same draws serve both notes and every sensitivity of the pair. No other random step exists.

## 11. Cost and compute

**$0 in model calls.** Archived files only; no network, no API, no paid step. Compute runs on the Mac. The runtime of the null draws in exact arithmetic is measured in the synthetic dry run before the lock and stated in r1; this draft states no runtime estimate.

## 12. What the program has already seen of these waves

These notes are blind to their own statistics only. The waves themselves are well known to the program:

1. **Public, t1 to t4.** Per-unit π̂, φ, C_P and per-model counts at t1 to t3 (`v41_three_wave_table.csv`, OSF v41, with v0.41's paper) and v0.34's and v0.41's stability tests (for example v0.41's `H_Presence_LongHorizon`, per-substrate ρ 0.927 to 0.976 from t2 to t3, a range the coding note leaves unchanged). Per-model π̂ per unit at t4 (`v42_brand_table.csv` and the corrected table, OSF v42) and v0.42's tests. Two published t4 figures are summaries of this study's outputs:
   - v0.42's **level shift** Δ of π̂ from t3 (L6) to t4 (N3, S0), +0.046 published and +0.051 corrected (erratum of Nov 25), is the mean over the 112 units of ΔP_b on S34. Since ΔD_b averages to zero within each category, it equals Σ_c n_c ΔC_c ÷ 112, the unit-weighted mean of Note A's S34 PANEL effect.
   - v0.42's **floor persistence**, 43 of 58 published and 42 of 58 corrected (units below the recall floor at t3 still below it at t4), is the cell "B0 or B1 to B0 or B1" of Note B's pooled S34 table with B0 and B1 merged. The edge at 1/6 is the recall floor fixed in v0.41 and v0.42 before t4 existed; this draft keeps it knowing that this one merged cell is public.
2. **Computed on Dec 3, not public as far as this lane knows.** t5 was collected from 06:07 UTC and scored once at 08:09 CT (tag `v0.45-scoring-locked`, `2d83c30`), with the S-Q sensitivity at 08:10 (`v0.45-scored`, `f6827c7`). Its locked statistics include t4 to t5 rank stability, the level shift Δ (the unit-weighted mean of Note A's S45 CATEGORY effect), floor persistence from t4 to t5 (one merged cell of Note B's S45 table), run-pair reliability and the run-exchangeability test `H_Stab_Drift`. The runner has seen them; this lane has not opened them.
3. **Other studies that read these waves** (AIAS 2.0 on t1 to t3; AIAS 3.0 and 4.0 calibrations; the AIAS 6.0 Preview's structure tests; v1.14's Ranking retest; v1.21 and v1.22 on t5) compute calibrations, component scores and their stability. None is known to this lane to compute a score-change split or a band transition table; the control chat confirms this before the lock (§19).
4. **The Dec 1 discovery sweep.** Row 44 allowed the sweep to "look (exploratory)". Its record (project doc `claude/discovery-sweep-2026-12.md`) could not be read from this lane: there is no copy in the Mac's repository or in the runner's scratch folders (searched Dec 3, about 15:50 CT). Before the lock the control chat reads it and records in DEVIATIONS Entry 0 whether it computed any band transition, persistence share or score-change split on t1 to t5. Any such figure is listed there, and the matching v1.30 output is labelled "seen before the lock".
5. **This lane (C6, Dec 3).** It read the headers and row counts of every input table, the published erratum and coding notes (with the published figures quoted in this draft), the v0.41, v0.42 and v0.45 pre-registrations and the Nov 30 tie-errata drafts. It opened no value column of any input table and computed no statistic of either note, not even to check feasibility. It counted units and waves only (`inputs_v1_30.py`, §3.3).

Design choices that could have been tuned to known results are few, and each is fixed here with its reason: the band edges (the existing floor and the six-answer unit, §5.1), the pairs and spans (the wave calendar and the work order, §3.6, §5.5), and the null (the data's own replicate structure, §4.4).

## 13. Expectations from published records (no verdict)

- On S34 the PANEL effect averages +0.051 per unit (the corrected level shift), so the panel switch raises categories on average; its split across the five categories is not known here.
- On L6, the rank stability of π̂ was high from t2 to t3 (per-substrate ρ 0.927 to 0.976 over 152 days, v0.41), which suggests small unit-specific movement on S23 against the spread of π̂. No published π̂ figure of this kind for t1 to t2 is quoted here (CLAUDE.md's registry note reports v0.34's Presence stability test on C_P, the recognition count). Whether any fixed-panel step exceeds the swap null is not known.
- With fixed edges and a positive S34 shift, S34 leans toward more risers than fallers.

## 14. Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study re-analyses measurements made against brand registries fixed in earlier phases (v0.19–v0.23); it performs no new brand selection and no new acquisition, and each registry carries its source-phase conflict-of-interest handling forward unchanged. Three items of record apply. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands: Harman International (audio systems), Samsung SDI (battery cells), and Samsung Display (infotainment). The source phase characterized them as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B). In the audiophile-headphones registry, AKG was substituted with Denon before the v0.19 pre-registration lock because AKG's parent, Harman International, is a Samsung subsidiary. Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. A screen of the 112 registry units, recorded in v0.62 DEVIATIONS Entry 0, Part F (November 11, 2026), found agency work for five registry brands by Cheil Worldwide, a Samsung affiliate, or by Iris, the Cheil-owned agency: Chevrolet (Cheil Worldwide, a spot for GM Korea, 2017), BMW (Iris, consumer PR for BMW Group in the UK, 2018), Bentley (Iris, experiential agency of record for Bentley Motors in the Americas, 2021), Jack Daniel's (Iris, UK digital agency, 2022, later replaced) and Eucerin (Iris with Cheil Brazil, Cheil Chile and Cheil UAE, lead search partners for Beiersdorf's skincare brands in Latin America, Brazil and MENAT, 2024). These are agency relationships, not ownership. The same screen found two automotive supply relationships beyond the v0.22 record, handled like the v0.22 supply relationships (disclosed, non-competitive, no restriction on registry composition): Samsung Electronics' $16.5 billion contract to supply semiconductors to Tesla (2025 to 2033) and Samsung SDI's seven-year battery supply agreement with Hyundai Motor Co. (2023). Agency accounts change and are not fully public, so this screen is not exhaustive. Acquisition, coding, and scoring of the archived waves were fully automated against the locked registries, and this study's computation is fully automated; this pre-registration is locked and deposited before any v1.30 computation on the archived waves; and the author's affiliation played no role in registry construction, acquisition, scoring, or the resulting outputs. Samsung Electronics had no role in the design, conduct, analysis, or reporting of this work.

(Text of v1.26 §10 at tag `v1.26-prereg-r1`, itself the v0.41 declaration sent to SSRN on Dec 3, copied by script (`_runner_tmp/r1203_ctl_C6/copy_coi_v126.py`, which asserts each replaced phrase occurs exactly once), with three study-specific changes: (1) "This study re-acquires measurements against brand registries fixed in earlier phases (v0.19–v0.23); it performs no new brand selection," reads "This study re-analyses measurements made against brand registries fixed in earlier phases (v0.19–v0.23); it performs no new brand selection and no new acquisition,"; (2) "Acquisition, coding, and scoring are fully automated against the locked registries; this pre-registration is locked and deposited before any v1.26 call;" reads "Acquisition, coding, and scoring of the archived waves were fully automated against the locked registries, and this study's computation is fully automated; this pre-registration is locked and deposited before any v1.30 computation on the archived waves;"; (3) "or the resulting verdicts." reads "or the resulting outputs.", since this study gives no verdicts. v1.26's closing parenthesis about its own probes (headphone situations, question sentences) does not apply and is left out. Denon and the five agency-tie brands stay in every analysis; every output is also reported without them (sensitivity S-COI, §8).)

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects.

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.

## 15. Design rules for outcome-study pre-registrations (checklist)

These notes have no outside outcome, so standing rule 6 does not bind them; the checklist is kept as in v1.26.

| Rule | Status | Where |
|---|---|---|
| 1. Outcome rates by band | Met in form: Note B reports movement rates by starting band; there is no outside outcome | §5.3, §5.4 |
| 2. The shape, written in advance | Met: bands, pairs, spans, tables, quartile rule, null and every summary are fixed here | §3.6, §4, §5 |
| 3. Pooled and within category | Met: every table and summary is pooled and per category; Note A's split is within category by construction | §4.1, §5.3 |
| 4. Each brand once and weighted by size | Each unit once per table; Rare Beauty's two units handled by S-ONCE; no size weights, since the archived data hold no size measure and adding one would need an outside series | §3.3, §8 |
| 5. Data as it stood | Met: the waves as locked at their tags; corrections only through the published erratum and notes (S-Q), with the published coding kept as S-PUB; no outside series | §3.2, §3.5 |
| 6. Stability before fit | Met: nothing is fitted; edges and rules are fixed before any computation; the noise baseline comes from the data's own replicate structure | §4.4, §5.1 |
| 7. A baseline for reversion | Met: the swap null measures both waves again, so it carries regression to the mean, and it is printed beside every fixed-panel table and persistence share | §5.6 |

## 16. Limitations

1. **The panel switch is confounded with about two days of time** (§3.6). No wave in t1 to t5 asks both panels, so the assumption cannot be tested here.
2. **Alias drift on L6.** The legacy models were called by alias; a silent update behind an alias between t1 and t3 counts as "time" on L6 (v0.34: t1 recorded aliases only; t2 recorded the served dated IDs).
3. **One run per L6 wave.** A unit's L6 rate rests on 36 answers (6 models × 6 questions) against 54 on N3, S0 (3 × 6 × 3), so L6 pairs are noisier and their null ranges wider.
4. **Gemini 2.5 Flash's counts are a floor.** It ended 36 of its 142 scored t3 calls at the token limit (v0.41 erratum draft of Nov 30, item 2, not posted at r0); a change in its truncation between waves shows as part of Google's contribution.
5. **The swap null** treats the two answers in a cell as exchangeable and keeps question effects and co-mentions, but treats cells as independent; it does not exist for S34, X35 or X15.
6. **Base rates from one omnibus** (five categories, 112 units, five waves over about six and a half months) are a first look; the Index's own categories and cadence may move differently.
7. **Fixed band edges are a choice** (§5.1); S-REL shows the relative alternative.
8. **"None recorded"** in the closed-or-renamed column is not a check.
9. **S1** answers depend on the web on the day (S-S1 only).
10. **The work order itself** was read here only through the panel's summary rows (§1.1).

## 17. DEVIATIONS policy

`anchor/DEVIATIONS.md`, as in v1.26:

- **Entry 0** (ex ante, written before the lock). Part A: the conflict-of-interest handling carried from the source phases (the §14 text and its sources). Part B: what the program has seen (§12), with the control chat's reading of the discovery sweep and its confirmation of item 3. Part C: the ID check at the lock.
- **Entry 1:** the lock.
- **After the lock.** Any change to an input, gate, rule or output definition is a dated entry written before the step it affects. A failed gate stops the run and its fix is an entry first. A crash after the SCORED_ONCE record is an entry, never a silent re-run. Nothing in this text changes after the lock; a new idea becomes a declared exploratory analysis or a later study (CLAUDE.md, "New insights go into the plan").

## 18. Change log and lock procedure

- **2026-12-03, r0** (lane C6 of the control chat, Thursday afternoon, US Central). This draft; `prereg/inputs_v1_30.py` and `prereg/inputs_v1_30.json` (hashes and counts only); `prereg/identities_check_v1_30.py` (synthetic counts only). No model call; no tag; no push; no OSF deposit.
- **r1** [proposed]: Pablo's answers to the choices; the scorer kit with synthetic tests; gates G0 to G7 run (they print pass or fail only); the dry run with its measured runtime; DEVIATIONS Entry 0.
- **Lock procedure** [proposed]: on Pablo's ok through the control chat, or 24 hours after r1 reaches him if he says nothing: refresh `LOCK_MANIFEST_v1_30.sha256` (this file, the input manifest and its script, the scorer, the tests, the imported locked files); commit; tag `v1.30-prereg-r1`; push; deposit the anchor; record it; only then `--run`. **Where the anchor goes** (deposit convention of Nov 25): a lock in December goes to OSF `ec6wh` (`methodology/v1_30/`); a lock in January or later goes to OSF Registries, with the files on Zenodo linked from the registration.

## 19. Open items before the lock

1. Pablo's answers to choices 1 to 10 (silence = the recommendation).
2. The control chat checks this draft against the work order's sections 4 and 5 (`claude/runner-sp-lessons-nov22.md` v1.2), which this lane could not read.
3. The control chat reads the Dec 1 discovery sweep record and writes DEVIATIONS Entry 0, Part B (§12, item 4).
4. The control chat confirms that no other analysis has computed a score-change split or a band transition table on t1 to t5 (§12, item 3).
5. Pin the t1 to t3 raw Phase B files read by the locked v0.41 loading path (paths and SHA-256 into `inputs_v1_30.json` and the lock manifest).
6. Build `scripts/score_v1_30.py` (build step with S-Q re-coding of t1 to t3, Note A, Note B, the swap null, the sensitivities) with unit tests on synthetic counts only; run gates G0 to G7; dry-run the whole path on synthetic data and state its runtime.
7. Closed-or-renamed source: check whether the brand master v1.0 draft (`docs/sp/04-category-list-brand-master-v1.0.md`) records status for the 112 units; otherwise the registries and DEVIATIONS entries only.
8. Re-check the ID v1.30 at the lock (tags, branches, `osf/` folders, the roadmap).
9. If the Nov 30 tie errata are posted with different wording before the lock, cite the posted versions.
10. DEVIATIONS Entry 0 and the lock manifest.

## 20. Files (branch `sp-change-notes-prereg`)

All under `osf/methodology/v1_30/`. In `prereg/`: this draft, `inputs_v1_30.py`, `inputs_v1_30.json` and `identities_check_v1_30.py`. To come at r1: `scripts/score_v1_30.py` and `scripts/tests/`, `anchor/DEVIATIONS.md`, `prereg/LOCK_MANIFEST_v1_30.sha256` and the PDF.
