---
title: "AIAS™ v1.30: Score-change split and transition tables on archived waves"
subtitle: "Pre-registration r1, LOCKED (two method notes, one registration)"
date: "Saturday, December 5, 2026"
---

AIAS Measurement Program, Third System™. Two method notes from the S&P lessons work order: **Note A, score-change split** (work order section 4; control panel Next list row 43; still_needs_aias5.md row A4) and **Note B, transition tables** (work order section 5, step 1; row 44; row A5). Pre-registration **r1, LOCKED** Saturday 2026-12-05 (tag `v1.30-prereg-r1`). Text of DRAFT r4 (commit `85df61a`, written that morning by lane C6b of the control chat from r3 and review R44's recheck), approved by Pablo on Sat 12/5 at 9:08 am CT ("Ok") with the defaults of choices 1 to 20; the lock changes status lines only (DEVIATIONS Entry 1). Drafts r0 to r4 stay unchanged beside this file, with `CHANGES_r0_to_r1.md` to `CHANGES_r3_to_r4.md`. The tag, the push and the OSF deposit follow this text. No model was called, and the study calls none. Branch `sp-change-notes-prereg`, from `v0.45-scored` at `f6827c7`.

**Lock rule** [proposed, as v1.26's of Thu 12/3 8:18 am]: the lockable revision locks on Pablo's ok through the control chat, or 24 hours after it reaches him if he says nothing, whichever comes first. The lock is tag `v1.30-prereg-r1` on origin; the external anchor is deposited before the run. Applied: Pablo's ok of Sat 12/5, 9:08 am CT.

Pre-registrant: Pablo Ulpiano González Castro.

**Marks.** **OPEN** = not settled; each is closed before the lock (§19). **[proposed]** = a value or rule this draft chose, standing at the lock unless Pablo changes it. **(pending Pablo's ok)** = a default taken from review R30's recommendations.

## Status at the lock (read first)

Locked Saturday 2026-12-05 on Pablo's ok of 9:08 am CT, which approved the defaults of choices 1 to 20 below. The blind gate pass on the real files (choice 12) ran once at 09:17 CST, by review lane R44 from a copy of commit `85df61a`: the build (the locked v0.41 loader on t1 to t3 under both codings; t4, t5 and V32) and gates G0 to G8 all pass with 0 mismatches, and only pass flags and counts were seen (DEVIATIONS Entry 0, Part B; record `prereg/gates_values_real_lock_v1_30.json`). The ID v1.30 is free at the lock (Entry 0, Part C). The control chat's checks of §19 items 3, 4 and 5 weren't with this lane at the lock; their answers go into DEVIATIONS as entries before the run, and none of them changes a rule.

## For Pablo: what this is, in plain words

The S&P lessons asked for two tools before the Index shows changes over time. This study builds both on answers the program already has and runs them once.

- **Note A (score-change split)** explains a brand's Presence change between two waves in two parts: the average change of the listed brands in its category, and the brand's own part beside that average. When the model panel changed, the first part is the new panel's average effect on the category and the second is the new panel's view of that brand. The note shows which provider's models carry each part and whether the brand's own part stands out from answer-to-answer variation. Brands named in no answer at either wave, and on the steps with a noise test any brand whose Presence is the same at both waves, get a fixed "no change" line instead of a split.
- **Note B (transition tables)** counts how brands move between recall bands from one wave to the next, in which direction and by how many bands, and how often the top and bottom quarter of each category stay there. Each table sits beside an exchangeability baseline (what reshuffling the two waves' answers produces) and, for the newest panel, beside run-to-run variation inside each wave.

**Inputs:** the five omnibus waves (112 brand units): t1 (May 20 to 26), t2 (Jun 10) and t3 (Nov 9) on the six 2024 and 2025 models; t4 (Nov 11) and t5 (Dec 3) on the three 2026 flagships. **Secondary:** v0.32's two panels asked minutes apart on Jun 5 (the 24 automotive units), the only data in hand where the panel changes while time stands still. **Cost:** $0 in model calls. **When (pending your ok):** lock in December once the open items close; run right after the lock; write-ups in the week of Jan 11.

### Choices for Pablo (every default approved by Pablo, Sat 12/5, 9:08 am CT)

1. **One pre-registration for both notes** (v1.30, Notes A and B), two outputs and write-ups. Default: yes (§0.1).
2. **Study number v1.30.** Default: yes; free at 16:15 CT (review R30), re-checked at the lock.
3. **Coding:** the apostrophe-corrected coding (S-Q), defined once for all waves (§3.5), as primary; the published coding as sensitivity S-PUB. Default: yes.
4. **Recall bands** on π̂ with edges at 0, 1/6, 1/2 and 5/6, a coarse three-band table per category, and the boundary rule; the Index's own bands on the Presence score P stay open. Default: yes. Public names wait for item (f).
5. **Inputs:** t1 to t5 as the core, and v0.32 as a secondary same-time panel arm (V32), so nothing the work order named is dropped. Default: yes.
6. **S0 primary** at t4 and t5; S1 as a sensitivity carrying the "search rarely used" flag. Default: yes.
7. **Presence only**; Consistency (φ) left out; the Presence score P as sensitivity S-P on every pair of both notes. Default: yes.
8. **Timing:** lock in December once the open items close; run right after the lock ($0); write-ups in the week of Jan 11. Default: yes. If you keep January for the run, the control panel carries a note that no lane computes band moves or score-change splits on t1 to t5 before then.
9. **Deliverables** as rows 43 and 44: Note A, a methodology note and a brief (not SSRN); Note B, a brief with one chart and a methodology appendix; both through the full gate. Default: yes.
10. **"Not scored" floor** for these notes, per substrate and wave: at least 33 of 36 answers (L6, V32) or 49 of 54 (N3, S0); answers cut at the token limit count as answered. The Index's own floor stays open (index rules, OPEN 6). Default: yes.
11. **Multiplicity:** per-unit labels in the printed lines use Benjamini and Hochberg at 5% within each pair; unadjusted p and labels sit beside them (§4.7). Default: yes.

New in r2: choices the build had to make that r1 didn't settle. In r3 the defaults became review R44's answers; Pablo approved them with the rest.

12. **Gates that read values** (G1, G2, G3, the cell part of G4, G8): a blind gate-only pass on the real files before the lock (`--gates-values`, §7), printing only pass or fail and counts; the same gates stay as step 2 of the run. If a gate fails, the fix comes before the lock, and looking at the failing cells needs the control chat to lift the blinding for that gate alone, with a note in §12.2. The pass is blind on every path, failures included (r4, §7). Default: the pass before the lock, after Pablo's ok.
13. **Quartile bands for S-REL and S-P:** three bands per category and wave from §5.5's rule: top (fewer than n_c/4 strictly higher), bottom (fewer than n_c/4 strictly lower) and middle. A unit that is both top and bottom, which happens only when more than half its category ties with it, goes to the middle. Each band's size per category and wave is printed. Default: yes.
14. **S-P details:** (a) the recognition part stays as observed in the swap draws, so S-P's noise labels test the recall part only and the recognition part prints "no noise test"; (b) the boundary rule and the unchanged-unit rule of §4.3 apply to P itself; (c) recognition follows each source: C_P/6 on L6 with a missing code counted 0 (v0.41), the share of coded N3 models at S0 run 1 (v0.45), and "yes" = 1 on V32 (how the v0.41 path reads the same raw format); (d) a unit without a P at some wave leaves S-P and is listed; (e) S-P has no sticky tables and no replicate baseline. G1 also checks C_P at t1 to t3 against the published table. Default: yes.
15. **Unchanged units:** item 4 of §4.3 (ΔP_b = 0 gets the fixed "no change" line and no label on S12, S23, L13 and S45). The minimal alternative applies the line only to units with the same answer in every paired cell. Default: item 4 as written.
16. **Line details (§4.4):** when two providers qualify, both are named, larger first; when ΔD_b = 0, none is; on X35 and X15 the line reads "category average y (PANEL p and CATEGORY c); this brand beside it z (INTERACTION i and BRAND b, no noise test)"; a negative number carries the ASCII hyphen-minus ("-"), a value that rounds to zero keeps the sign of its exact value ("+0.000" or "-0.000"), and an exact zero prints "0.000". Default: yes.
17. **Sticky rule at the floor (§5.8):** 0 lies on B1's lower edge and never beyond it, so a unit starting in B1 never moves to B0 in the sticky tables. Each pair prints how many units end at π̂ = 0 and are held in B1. Default: keep the rule.
18. **Source of S-S1's search flag:** the two verdict files are pinned again for `MC_Search`, the only key the scorer reads from them. Default: yes.
19. **v0.23 recognition at t4 under S-P:** keep r1's single t4 coding for S34, X35 and X15, so the spans stay exact sums, and add **S-P-J1** for S45 alone: the 24 spirits units with the judge held constant (J1's `t4_codes` at t4, J1's codes at t5), as v0.45 did for its own P (§8). Default: yes.
20. **When the 24-hour clock starts:** when r4 reaches Pablo. r4 replaces r3 before any lock, and by review R44's rule a lock by silence covers only a text that needs no further edit of its code. His answers, the gate-only pass, the §19 checks, Entry 0 and the lock manifest go in before the tag. Default: r4.

## 0. Status, scope and lineage

| Field | Value |
|---|---|
| Status | **r1, LOCKED**, Sat 2026-12-05 (tag `v1.30-prereg-r1`); text of DRAFT r4 |
| PHASE_ID | **v1.30** [proposed]. Checked Thu 2026-12-03 at 15:54 CT by this lane and at 16:15 CT by review R30: no local or origin tag `v1.30*`, no branch naming v1.30, no `osf/methodology/v1_30` at the base, no v1.30 in the roadmap file. Taken that day: v1.27 (`predictive-past-prereg`), v1.28 (`il-coverage-followup-prereg`), v1.29 (lane C4, `coverage-set-prereg`); lane C5's #62 draft is v0.50. Re-checked at the lock. |
| Plan rows | still_needs_aias5.md A4 and A5 (branch `aias-5.0-draft`, written Nov 26); control panel Next list rows 43 and 44 (Nov 30 export, §1.1) |
| PHASE_TYPE | methodology study; re-analysis of archived waves; no acquisition, no model call, no network except one `git ls-remote` at the run |
| Inherits, unchanged | the omnibus registries (v0.19 to v0.23); the certified mention matchers; k and recall Presence π̂ (v0.42 §2.1, v0.45 §2.1); the Presence score P (v1.9, AIAS 2.0; v0.45 §2.2); the S-Q recoding (v0.42 erratum of Nov 25; v0.45 DEVIATIONS Entry 2; `quotes_v0_45.py`) |
| Design rules | the seven rules for outcome-study pre-registrations (standing rule 6), applied where relevant (§15) |

### 0.1 One pre-registration or two

One, with two separate tools, outputs and write-ups labelled **v1.30-A** and **v1.30-B**:

1. **Same inputs.** Both read the same waves at the same commits, the same units and the same corrections, through one input manifest and one set of parity gates (§7).
2. **Blindness.** Note A's per-unit changes decide Note B's band moves. Locked one after the other, the second would be written after the first's outputs exist. One lock before either runs keeps both blind to their own statistics.
3. **One baseline.** The same exchangeability draws (§4.5) serve Note A's labels and Note B's tables.
4. **Precedent.** v1.6 carried three increments in one methodology pre-registration and one paper.

Two registrations would let each note be cited alone; the labels v1.30-A and v1.30-B and their separate output files serve that. Call (e) approved "slots for the two method notes"; one registration fills both.

## 1. Background: what S&P lessons (e) asked for

### 1.1 The record, quoted

- **Call (e)** of "S&P lessons: seventeen calls" (control chat, Sun 11/22, 10:54 pm; updated to the work order's v1.2 on Mon 11/23, 7:50 am), in the control panel as exported on Nov 30 (branch `continuity-exports`, commit `4201d0f`, `exports/2026-11-30/panel/tab1-control-panel.md`, line 444): "(e) Slots for the two method notes (score-change split, transition tables): January, archived data, no API. Recommended." The entry ends: "'ok to all' takes every recommendation and suggestion above." Pablo answered "Ok to all" on Mon 11/23 at 7:58 am (CLAUDE.md, "S&P lessons: standing rules"); rows 43 and 44 carry "(e) approved Mon 11/23".
- **Row 43** (line 635): "S&P lesson 4, explain every score change (claude/runner-sp-lessons-nov22.md §4): a method note that splits a Presence change into panel, category, brand and interaction effects on per-model rates, tested on v0.32, v0.34 and the AIAS 2.0 rounds; archived data, so it locks at once; methodology paper and brief, not SSRN; full gate."
- **Row 44** (line 636): "S&P lesson 5, transition tables, "(prelim)", Watch and Outlook (claude/runner-sp-lessons-nov22.md §5): band-to-band transition tables from archived data first (a brief with one chart and a methodology appendix, full gate), then the "(prelim)" label, a rule-based Watch and an Outlook defined from data only, written into the Tracking and Navigator specs. v1.1 additions: a persistence view in step 1 (top and bottom quartiles by category over two non-overlapping spans, a closed-or-renamed outcome column, a baseline from sampling noise; later a named series on a fixed cadence), a short "no change" note when a re-measure closes a Watch, severity beside direction each round (average band move, risers-to-fallers ratio), "not scored" below a stated answer floor, and no advance notice to brands before public rounds (Pablo's go)."
- **Work order section 4**, as supplied by the control chat to review R30 (this lane has not read the project doc itself): "Test it on data already in hand: v0.32 (version snapshots, for the panel effect), v0.34 (longitudinal, for category and brand effects) and the three AIAS 2.0 rounds", and "say which effects each comparison can identify".
- **Plan rows** (still_needs_aias5.md, Nov 26): "A4 | Score-change split method note (S&P lessons (e), Pablo "ok to all" Mon 11/23: "January, archived data, no API") | omnibus waves t1–t3 (v0.41 three-wave table), t4, t5 | ~Mon 1/11 | week of 1/11"; "A5 | Transition tables method note (same decision) | same as A4 | ~Mon 1/11 | week of 1/11".
- **Index rules v1.0 draft** (`docs/sp/01-index-rules-v1.0.md`, branch `corrections-nov30`): "Bands come in January (work order section 5, step 1), and their names wait for item (f)"; "A brand keeps its band, or its place in a category's top list, until it crosses the edge by more than the noise width measured from the data"; "Outlook (positive, stable or negative) stays out of version 1.0. It comes only after the transition tables give base rates (section 5, step 4)"; "Movement per round. Each round reports, per category, the average band movement, the ratio of risers to fallers and the share of brands trending down"; open item 6, "The 'not scored' floor for Presence. The work order gives none."

### 1.2 Scope decisions taken from the record

- **Step 1 only.** Row 44's later steps ("(prelim)" label, Watch, Outlook, the "no change" note, the named series) are outside this study; Note B gives them base rates, and Outlook still needs Pablo's go on its definition.
- **Every dataset the work order named is used, and each comparison is labelled with the effects it can identify:**

| Work order's test data | Used here as | Effects it can identify |
|---|---|---|
| v0.34 (longitudinal) | step **S12** (t1 to t2, six legacy models, L6) | CATEGORY and BRAND (time on a fixed panel) |
| the three AIAS 2.0 rounds | waves **t1, t2, t3** (AIAS 2.0: "Five Product Categories, Three Waves"), giving S12, S23 and the span L13 | CATEGORY and BRAND |
| v0.32 (version snapshots) | secondary arm **V32**: arm A (six legacy models by dated snapshot) to arm B (six newer models in the same provider slots), asked minutes apart on 2026-06-05, 24 automotive units | PANEL and INTERACTION with time held fixed; no noise test (one run per arm, different models) |
| (added) t4 and t5 | **S34**, the real switch from L6 to the 2026 panel N3, on all 112 units; **S45**, the current panel's own step | S34: PANEL and INTERACTION, identified only under the assumption of §3.6; S45: CATEGORY and BRAND |

  t1 to t5 is the core because it holds v0.34 and the three AIAS 2.0 rounds, covers all 112 units, and includes the panel switch the Index actually faces. V32 is the same-time panel contrast the work order named for the panel effect; beside S34's automotive rows it shows how a panel change with no time gap looks on the same 24 units. It does not test the §3.6 assumption, because its new panel differs from N3.
- **Bands.** No band definition exists yet ("Bands come in January"); this study proposes recall bands (§5.1), fixed before any band is computed.

## 2. Research questions

- **RQ-A (Note A).** For each brand unit and each step, how much of its Presence change is the category's average change and how much its own; at a panel change (S34, V32), how much is the new panel's average effect on the category and how much its view of that unit? Which providers carry each part? Does the unit's own part stand out from the exchangeability baseline?
- **RQ-B (Note B).** How often do brand units move between recall bands from one wave to the next, in which direction and by how many bands, pooled and within category? How often do the top and bottom quartiles of a category stay there over non-overlapping spans? How does that movement compare with the exchangeability baseline and, on the current panel, with run-to-run variation inside each wave?

## 3. Inputs, waves and definitions

### 3.1 Waves and the secondary arm

| Label | Study | Collected (UTC) | Panel | Condition | Runs | Phase B answers per model (slot), substrate and run |
|---|---|---|---|---|---|---|
| t1 | v0.19 to v0.23 (t1 rows of v0.41's table) | 2026-05-20 to 05-26 (v0.19 05-20, v0.20 05-21, v0.21 05-22, v0.22 05-25, v0.23 05-26; `score_v41.py` T1_DATE) | L6 | no tools | 1 | 6 |
| t2 | v0.34 | 2026-06-10 | L6 | no tools | 1 | 6 |
| t3 | v0.41 (prereg `f515fb6`, scored `119a8b9`) | 2026-11-09 | L6 | no tools | 1 | 6 |
| t4 | v0.42 (prereg `58d1891`, scored `31c64c6`) | 2026-11-11, 02:57 to 09:50 | N3 | S0 and S1 | 3 | 6 per condition |
| t5 | v0.45 (prereg `f827d9d`, acquisition `f8c1c76`, scored `2d83c30`, S-Q `f6827c7`) | 2026-12-03, from 06:07 | N3 | S0 and S1 | 3 | 6 per condition |
| V32 arm A | v0.32 (prereg `v0.32-prereg-r2` = `7dbf2f2`; acquisition `e28c456`; scoring `e500894`) | 2026-06-05, 18:50 to 18:55 | V32-A | no tools | 1 | 6 (automotive only) |
| V32 arm B | v0.32, same commits | 2026-06-05, 18:59 to 19:14 | V32-B | no tools | 1 | 6 (automotive only) |

- **L6** = Claude Opus 4.5, Claude Sonnet 4.5, GPT-4o, GPT-4o mini, Gemini 2.5 Flash, Gemini 2.5 Flash-Lite. **N3** = Claude Fable 5.2, GPT-6 Astra, Gemini 4 Argon.
- **V32-A** = `claude-opus-4-5-20251101`, `claude-sonnet-4-5-20250929`, `gpt-4o-2024-11-20`, `gpt-4o-mini-2024-07-18`, `gemini-2.5-flash`, `gemini-2.5-flash-lite` (the Gemini pair as floating aliases). **V32-B** = `claude-opus-4-8`, `claude-sonnet-4-6`, `gpt-5.5-2026-04-23`, `gpt-5.4-mini-2026-03-17`, `gemini-3.5-flash`, `gemini-3.1-flash-lite` (v0.32 pre-registration, `MODEL_PANEL_ARMS`). Both arms have two slots per provider.
- Six Phase B questions per substrate, 30 in all, worded identically in every wave (v0.42 §4.1, v0.45 MC_Probe_Parity); v0.32 reuses v0.22's six questions verbatim ("identical registry/probes/frames").

### 3.2 Pinned files

Every file is read from git objects at the commit shown, or from its byte-identical copy in `prereg/imported/`. `prereg/inputs_v1_30.py` (r1) writes `prereg/inputs_v1_30.json` with the full SHA-256, blob id and size of every file and checks every imported copy byte for byte (41 checks at r1, all pass). r2 adds `prereg/inputs_t1_t3_v1_30.py`, which writes `prereg/inputs_t1_t3_v1_30.json` (rows 40 to 102 below; 32 checks, all pass) and re-verifies r1's manifest. Gate G0 re-hashes both manifests and every imported copy.

| # | Input | Commit (ref) | Path | SHA-256 (first 16) |
|---|---|---|---|---|
| 1 | t1 to t3 table (`k_per_model`, `pi_hat`, `C_P` per wave) | `119a8b9` (`v0.41-scoring-locked`) | `osf/v41/v41_three_wave_table.csv` | `dd239926886f24f3` |
| 2 | t1 to t3 loading and coding path | `119a8b9` | `osf/v41/scripts/score_v41.py` | `c4231b6805896a07` |
| 3 | t4 brand table, published | `31c64c6` (`v0.42-scoring-locked`) | `osf/v42/v42_brand_table.csv` | `792e14addb7ad1ef` |
| 4 | t4 brand table, corrected (imported) | `b3eb526` (branch `v0.42`, untagged) | `osf/v42/v42_brand_table_corrected_2026-11-25.csv` | `de8559cbe21db91e` |
| 5 | t4 erratum (imported) | `b3eb526` | `osf/v42/ERRATUM_2026-11-25.md` | `786f23c42240a5c3` |
| 6, 7 | t4 scorer and coder | `31c64c6` | `osf/v42/scripts/score_v0_42.py`, `code_t4_v0_42.py` | `21ce0c355a428762`, `d0e4e685b5e3e1d9` |
| 8 | t5 unit table, published | `2d83c30` (`v0.45-scoring-locked`) | `osf/v45/v45_unit_table.csv` | `764503bfa1dff2e6` |
| 9 | t5 unit table, S-Q | `f6827c7` (`v0.45-scored`) | `osf/v45/sensitivity/out/v45_unit_table_SQ.csv` | `dbe3d00ca6f12ed1` |
| 10, 11 | S-Q cell lists, t5 and t4 | `f6827c7` | `osf/v45/sensitivity/out/flips_t5_SQ.json`, `t4_SQ/flips_t4_SQ.json` | `1c337b71002b5dce`, `7f1c1dc7661cb96d` |
| 12 | S-Q recoder | `f6827c7` | `osf/v45/sensitivity/quotes_v0_45.py` | `267f9c85b0075837` |
| 13 | v0.45 DEVIATIONS (record of the S-Q entry; the scorer does not read it) | `f6827c7` | `osf/v45/anchor/DEVIATIONS.md` | `68f1a2c3223c544e` |
| 14 | v0.32 pre-registration content | `7dbf2f2` (`v0.32-prereg-r2`) | `prereg/v0_32_cpc_version_stability_content.py` | `8482785df13eabe8` |
| 15 to 18 | v0.32 Phase A and B, arms A and B (imported) | `e28c456` (branch `v0.32`, untagged) | `osf/v32/data/phase_a_A.csv`, `phase_a_B.csv`, `phase_b_A.csv`, `phase_b_B.csv` | `53c7144af93d88e1`, `0f3e87c0470b5900`, `65d88842d5e01c6a`, `db9f1a90f5775c00` |
| 19 | v0.32 verdict file (imported), read only for `per_brand_cpc.*.counts_A`, `counts_B` and `cell` (gate G8 and the V32 arm) | `e500894` (untagged) | `osf/v32/v32_verdicts.json` | `d8591fb8f16a391e` |
| 20 to 24 | t4 coded Phase B, published | `31c64c6` | `osf/v42/data/coded/v19` to `v23_phase_b.csv` | `347b740b23526dc6`, `4e431c5a114d7e3f`, `2f24958d8ebd1a24`, `eb0eb4ca4997fd87`, `1cb1b3c204e470be` |
| 25 to 29 | t4 coded Phase B, S-Q | `f6827c7` | `osf/v45/sensitivity/t4_SQ/coded/v19` to `v23_phase_b.csv` | `347b740b23526dc6`, `cb1ce3e622d0f9f5`, `dce842329236a56d`, `eb0eb4ca4997fd87`, `1cb1b3c204e470be` |
| 30 to 34 | t5 coded Phase B, published | `2d83c30` | `osf/v45/data/coded/v19` to `v23_phase_b.csv` | `fe38797484a30906`, `dfd87d5d12c39c4f`, `8d2db644f1a94963`, `7149b88ed2eaad73`, `5b97dc60444fcf72` |
| 35 to 39 | t5 coded Phase B, S-Q | `f6827c7` | `osf/v45/sensitivity/out/coded_t5/v19` to `v23_phase_b.csv` | `fe38797484a30906`, `4ced98fa9e9d0998`, `3cc0a8e5b0691768`, `7149b88ed2eaad73`, `5b97dc60444fcf72` |
| records | tie errata of Nov 30 (drafts, imported) | `0874027` (branch `audit-phase-nov30`, untagged) | `.../osf/v41/paper/ERRATUM_2026-11-30.md`, `.../methodology/v1_8/ERRATUM_TIES_2026-11-30.md`, `corrections_log_rows_12-17_DRAFT.md` | `ac116299c6315039`, `bff22d0827c09360`, `66a8e5f682baced6` |
| records | coding notes of Nov 25, v0.41 and v0.20 (imported) | outside git (the runner's staging copies) | `_runner_tmp/r1125/stage_note_v41/` and `stage_note_v20/CODING_NOTE_2026-11-25.md` | `1a099e186c8f8f01`, `5e34b35245c06bd3` |
| 40 to 75 | t1, t2 and t3 raw files the locked v0.41 path reads, 12 per wave: v0.19 `phase_a_results.csv`, `phase_b_results.csv`, `phase_b_responses.jsonl` (G5); v0.20 to v0.22 `phase_a_results.csv`, `phase_b_results.csv`; v0.23 `v23_phase_a_scored.json`, `v23_phase_b_scored.json`, `v23_phase_b_raw.json` (G5) | `119a8b9`; the same blobs at `342171d` (v0.34; t1 and t2), `v0.41-acquisition-locked` (t3) and `aias-2-0-data-locked` (all three) | t1 under `osf/v19` to `osf/v22` and `osf/v23/data`; t2 under `osf/v34/data`; t3 under `osf/v41/data` | in `inputs_t1_t3_v1_30.json` |
| 76 to 86 | the loader's code and registries: `osf/v41/scripts/score_v41.py`; `scripts/score_v0_31.py`, `score_v33.py`, `score_v20.py`, `score_v21.py`, `score_v22.py` (the v0.22 matcher of G8); `prereg/v0_31_cpc_baseline_content.py`, `v0_33_provider_asymmetry_content.py`, `v0_20_registry.json`, `v0_21_registry.json`, `v0_22_automotive_content.py` | `119a8b9` | as named | in the manifest |
| 87 to 96 | t4 and t5 Phase A coded tables (S-P recognition; one row per unit and model, S0 run 1; the S-Q copies have the same blobs) | `31c64c6`, `2d83c30` | `osf/v42/data/coded/v19` to `v23_phase_a.csv`; `osf/v45/data/coded/v19` to `v23_phase_a.csv` | in the manifest |
| 97 to 99 | v0.32 records (imported): its scorer (slot order of `counts_A` and `counts_B`), its registry and its acquisition runner (the `recognized` labels) | `e500894`, `e28c456` (branch `v0.32`, untagged) | `scripts/score_v32.py`, `registries/v0_32_registry.json`, `scripts/run_acquisition_v32.py` | in the manifest |
| 100, 101 | v0.42 and v0.45 verdict files, read only for `MC_Search` (S-S1's flag; choice 18) | `31c64c6`, `2d83c30` | `osf/v42/v42_verdicts.json`, `osf/v45/v45_verdicts.json` | in the manifest |
| 102 | v0.45's J1 judge record (the scorer reads only its `t4_codes`, for S-P-J1; choice 19) | `2d83c30` | `osf/v45/data/judge_parity_J1_v0_45.json` | in the manifest |

**Verdict files.** r1 unpinned the verdict files of v0.42 and v0.45, since the study reads no verdict of those waves. r2 pins them again (rows 100 and 101) for one key, `MC_Search`, the source of S-S1's "search rarely used" flag (choice 18); the scorer reads no verdict, statistic or other key from them. The v0.32 verdict file is pinned only because it holds v0.32's published per-unit, per-slot counts.

**Closed in r2 (Status item 1):** the t1 to t3 raw files and the helper modules of the locked v0.41 loading path are rows 40 to 86.

### 3.3 Units and counts (counted; no value read)

- **Omnibus:** 112 brand units: v0.19 audiophile headphones 16, v0.20 skincare 24, v0.21 cosmetics 24, v0.22 automotive 24, v0.23 premium spirits 24. The same 112 (substrate, brand) units appear at t1, t2 and t3 (336 rows, 112 per wave, six per-model counts per row), in both t4 brand tables, both t5 unit tables and all 20 coded Phase B files; each coded file has 3 models, conditions S0 and S1, runs 1 to 3 and 6 answers per model, condition and run; each S-Q file has exactly the cells of its published file, and for v0.19, v0.22 and v0.23 the S-Q file equals the published file byte for byte at both t4 and t5 (same SHA-256), as S-Q predicts.
- **Rare Beauty** is two units, in v0.20 and v0.21 (names only); each unit counts once.
- **V32:** each arm has 36 Phase B answers (6 slots × 6 questions, 6 per slot and 6 per question) and 144 Phase A answers (24 units × 6 slots); its 24 units are exactly the omnibus v0.22 units (names).
- **Answered calls (G5, counts and records).** t4 and t5: every (substrate, model, condition, run) has its 6 answers. V32: 6 answers per slot in each arm. t1 to t3: the records give complete Phase B sets (v0.34: 852 probes per wave, retries resolved to 0 residual failures; v0.41: 852 scored calls, 142 per model); the build step recounts them from the raw files. At r2 the scorer recounted them on the real files (gate G5, structure only): each of the 90 (wave, substrate, model) cells of t1 to t3 has 6 answered calls, each of the 360 (wave, coding, substrate, model, condition, run) cells of t4 and t5 has 6, and each V32 slot has 6 in each arm (462 checks, 0 mismatches). The published manipulation checks agree: v0.42 and v0.45 each record 876 of 876 calls answered, none outside the design and none excluded for a served-model mismatch, so the coded tables are the analysis sets.

### 3.4 Quantities

- **k_{b,m,r,t}:** the number of the six Phase B questions of unit b's substrate whose answer by model m in run r at wave t names b (v0.42 §2.1). At t1 to t3 and in V32, R = 1.
- **Per-model rate** r_{b,m,t} = Σ_r k_{b,m,r,t} ÷ (6 · R_t). **Recall Presence** π̂_{b,t} = mean of r_{b,m,t} over the panel's models (equal denominators; gate G5).
- **Provider rate** q_{b,p,t} = mean of r_{b,m,t} over provider p's models (two on L6, V32-A and V32-B; one on N3), so π̂_{b,t} = (1/3) Σ_p q_{b,p,t} exactly on every panel.
- **Category level** C_{c,t} = mean of π̂_{b,t} over the n_c units of category c, that is, the average of the category's listed units. **Brand position** D_{b,t} = π̂_{b,t} − C_{c,t}. **Provider category level** Q_{c,p,t} likewise.
- **Presence score** (sensitivity S-P): P_{b,t} = 100 · (C_P/M + 2π̂_{b,t})/3, where C_P/M is the share of the panel's models that recognize b: C_P of M = 6 on L6 (a missing code counts 0, as in v0.41) and on V32, and on N3 the share of the coded models at S0 run 1, which is C_P/3 when all three are coded (v0.45; choice 14). This is AIAS 2.0's "P = 100 · (C_P/6 + 2π̂)/3" (from v1.9) on L6 and v0.45's "100 · (C_P/3 + 2 · π̂)/3" on N3; it is a mean of per-model terms (100/3)(recognized_m + 2r_{b,m,t}).
- **Primary condition:** S0 at t4 and t5; S1 only in S-S1 (§8).

### 3.5 The two corrections

**(a) The apostrophe (S-Q), defined once.** The v0.42 erratum of 2026-11-25 (`b3eb526`), the coding notes for v0.20 and v0.41 and v0.45 DEVIATIONS Entry 2 (`47f1748`) record that the matchers missed "Paula's Choice" and "L'Oréal Paris" written with a typographic apostrophe. The erratum's rule: "The miss has to be corrected in both waves of a comparison together."

- **Definition (all waves):** before the locked coder sees an answer, every U+2019 and U+2018 in the answer text is replaced by U+0027, as `quotes_v0_45.py` does (`QUOTE_MAP`, `normalise_calls`). At t4 and t5 this is applied to every answer of every substrate (v0.45's S-Q files). At t1 to t3 it is applied to the raw answer text that the locked v0.41 path matches for v0.20, v0.21 and v0.22. For v0.19 (a parsed results file; no registry name with an apostrophe) and v0.23 (a scored JSON; its matcher already accepts both forms) the locked inputs are used as they are. V32 (automotive, no apostrophe name) is unaffected.
- **Primary: S-Q in every wave. Sensitivity S-PUB:** the published coding in every wave. No output compares a corrected wave with an uncorrected one.
- **Expected changes (gate G4):** t1, 1 cell (Paula's Choice, GPT-4o, q3); t2, none; t3, 2 cells (Paula's Choice, GPT-4o mini, q6; L'Oréal Paris, GPT-4o, q1); t4, 46 cells (the erratum's table); t5, 56 cells (v0.45 paper §3.8, as reproduced by audit A3), the cells of `flips_t5_SQ.json`. Each goes from "not named" to "named".
- **Why S-Q leads:** these notes explain changes, and under the published coding a step into t4 would show a coding error as a change (the erratum gives Paula's Choice on N3, S0 at t4: π̂ 0.315 published, 0.759 corrected).

**(b) Ties (Nov 30 errata, drafts at `0874027`, imported; corrections log rows 12 to 17, draft, not posted at r1).** φ was computed in floating point, so exactly equal values were ranked by rounding noise; the fix ranks ties as ties using exact fractions. These notes use no φ, but compare values with band edges and rank units within categories. Rules: (1) every rate, mean, change, effect and sum of squares is computed in exact rational arithmetic (Python `fractions.Fraction` from integer counts), with floats only in display columns beside the exact "numerator/denominator"; (2) band membership compares exact values with exact edges, and a value equal to an edge goes to the upper band; (3) quartile membership and every rank keep tied units together (§5.5); (4) p-values and percentiles are taken on exact values (§10). These notes recompute no v0.41 statistic, so the combination of the tie erratum and the coding note, which the tie erratum says was "not computed", is neither needed nor supplied here. Inside the 10,000-draw loops the scorer holds the same quantities as integer numerators over the pair's one fixed denominator, which is exact arithmetic in another form; floats appear only in the product of the 0/1 swap matrix with the answer differences, whose entries and sums are small integers and so are exact. The unit tests check the integer path against `Fraction` on synthetic data.

### 3.6 Steps, spans, the secondary arm and the one identifying assumption

| Label | From, to | Panel | Kind | Gap |
|---|---|---|---|---|
| S12 | t1 to t2 | L6 | fixed panel | 15 to 21 days |
| S23 | t2 to t3 | L6 | fixed panel | 152 days |
| S34 | t3 to t4 | L6 to N3 | panel switch | about 2 days |
| S45 | t4 to t5 | N3 | fixed panel | 22 days |
| L13 | t1 to t3 | L6 | fixed-panel span (S12 + S23) | about 5.5 months |
| X35 | t3 to t5 | L6 to N3 | cross-panel span (S34 + S45) | about 3.5 weeks |
| X15 | t1 to t5 | L6 to N3 | cross-panel span (all four steps) | about 6.5 months |
| V32 | arm A to arm B (automotive, 24 units) | V32-A to V32-B | same-time panel change | 4 to 24 minutes |

**Identifying assumption (stated before any computation).** The two days between t3 and t4 add nothing beyond noise, so the whole S34 change is credited to the panel switch, as v0.42 §2.2 read it ("a value below 0.70 across a few days is attributable to the change of model generation, not to time"). No omnibus wave asks both L6 and N3, so the assumption cannot be tested on t1 to t5. V32 needs no such assumption, because its two panels were asked minutes apart; it is a different panel change (V32-B is not N3), so it is shown beside S34's automotive rows as a reference; it doesn't test the assumption.

## 4. Note A (v1.30-A): the score-change split

### 4.1 The split

For unit b in category c and a step from wave t to wave t′, ΔP_b = π̂_{b,t′} − π̂_{b,t}. Since π̂_{b,t} = C_{c,t} + D_{b,t} at every wave, ΔP_b = ΔC_c + ΔD_b exactly, and the step's kind (§3.6) names the two parts:

| Step kind | ΔC_c: average change of the category's listed units | ΔD_b: this unit's change beside that average | The other two |
|---|---|---|---|
| Fixed panel (S12, S23, S45) | **CATEGORY** effect | **BRAND** effect | PANEL = INTERACTION = 0 |
| Panel change (S34; V32) | **PANEL** effect: the new panel's average effect on the category's listed units | **INTERACTION** effect: the new panel's view of this unit beside that average | CATEGORY = BRAND = 0 (S34: assumption of §3.6; V32: no time gap) |

For a span, each effect is the exact sum of its steps' effects (X15: PANEL = ΔC_c(S34); CATEGORY = ΔC_c(S12) + ΔC_c(S23) + ΔC_c(S45); BRAND = ΔD_b(S12) + ΔD_b(S23) + ΔD_b(S45); INTERACTION = ΔD_b(S34)). The residual (ΔP_b minus the named effects, as a fraction) must be 0 for every unit, step and span.

**What the exact sum shows and what it does not.** On any single step only two of the four effects are non-zero, and their exact sum is an accounting identity (ΔP = ΔC + ΔD), so "sums exactly" is no evidence that a model fits. INTERACTION is the unit-specific remainder at a panel change, with no model of an interaction behind it, and PANEL on S34 is identified only under the assumption of §3.6. ΔC_c is the mean change of the category's listed units; it is not a shift every unit shares, since π̂ is bounded at 0 and 1 (§4.3).

**Squared movement per step.** Within a category Σ_{b∈c} ΔD_b = 0, so Σ_{b∈c} (ΔP_b)² = n_c (ΔC_c)² + Σ_{b∈c} (ΔD_b)² with no cross term. Per step and category, and pooled by summing: SS_C, SS_D and the share SS_C ÷ (SS_C + SS_D), over all units (the boundary units of §4.3 included, since they are part of the category). Reported per step only; on cross-panel spans PANEL and CATEGORY are both category-wide and their squares do not separate.

### 4.2 Per-provider contributions ("on per-model rates")

Because π̂ = (1/3) Σ_p q_{b,p} on every panel, ΔP_b = Σ_p (1/3) Δq_{b,p}, and each provider's term splits into its category-wide part (1/3) ΔQ_{c,p} and its unit-specific part (1/3)(Δq_{b,p} − ΔQ_{c,p}); summed over the three providers these give ΔC_c and ΔD_b exactly. On S34 a provider's term compares its N3 model with the mean of its two L6 models, as v0.42's per-provider generation pairs did; on V32 it compares the provider's two V32-B slots with its two V32-A slots. On L6 and V32 the two models of each provider are also shown one by one (descriptive).

### 4.3 Boundary rule (fixed before any data)

A unit with π̂ = 0 at both waves of a step or span ("not named at either wave"), or with π̂ = 1 at both ("named in every answer at both waves"), is a **boundary unit** for that step or span. For it:

1. its line is the fixed text "no change (not named at either wave)" or "no change (named in every answer at both waves)", and no split, no provider part and no noise label is printed (by arithmetic its ΔD_b equals −ΔC_c, a figure that describes only the category);
2. it is left out of the count of units beyond noise, of that count's expectation, of the Benjamini and Hochberg family (§4.7) and of the noise widths of §5.8; the number of boundary units per step, category and span is printed;
3. it stays in C_c, in SS_C and SS_D, and in every band table of Note B (as B0 to B0, or B4 to B4).
4. **Unchanged units (r3).** On S12, S23, L13 and S45, the pairs with a noise label, a unit that is not a boundary unit but has ΔP_b = 0 gets the fixed line "no change (same Presence at both waves)" (under S-P, "no change (same Presence score at both waves)") and no label. It's handled as in item 2 (left out of the count of units beyond noise, its expectation, the BH family and the noise widths of §5.8; counted and printed) and kept as in item 3. Its p_D stays in the units file, unlabelled, for audit. The reason (review R44): a unit whose answers are the same in every paired cell is unchanged by every swap draw, so its own part is minus the category part in every draw and its p_D equals the category's p_C. On S34, X35, X15 and V32, which carry no noise label, such a unit keeps its split line.

**Sensitivity S-LOO (leave one out).** Every split is also computed with the category level taken without unit b (C_{c,t}^{(−b)}, the mean of the other n_c − 1 units), since with 16 units one unit carries 1/16 of its own category level. S-LOO changes printed values only: under it a unit's own part is n_c ÷ (n_c − 1) times the primary one in every draw, so its p-values and labels equal the primary's.

### 4.4 The explanation line (what the Index would print)

For each non-boundary unit and each step, span and V32, one line built by rule from the exact values [proposed]:

"Presence {±x.xxx}: category average {±y.yyy} ({CATEGORY or PANEL}); this brand beside it {±z.zzz} ({BRAND or INTERACTION}, {beyond noise | within noise | no noise test}){; mostly {provider}}."

Numbers are rounded half to even to three decimals from the exact values; a negative number carries the ASCII hyphen-minus ("-"), a value that rounds to zero keeps the sign of its exact value, and an exact zero prints "0.000" (choice 16). The noise field uses the Benjamini and Hochberg label (§4.7). A provider is named only when its unit-specific part has the same sign as ΔD_b and at least half of its absolute size. On S34, X35, X15 and V32 the noise field reads "no noise test". If reading rule 1 of §4.9 applies to the step, every line of that step adds "(movement on this step as a whole is within the baseline)".

### 4.5 The exchangeability (swap) baseline (fixed-panel steps and L13)

**What it is.** Under the sharp null that no unit changed between the two waves, the two answers given to the same question by the same model (and, at t4 and t5, in the same run number) are exchangeable between the waves. One draw flips a coin for each such cell and, on heads, swaps the two answers with every registry brand each names; every quantity is then recomputed from the swapped answers in exact arithmetic. The draws, their order, the coin call and the percentile rule are fixed in §10.

- **Cells per draw:** S12, S23, L13: 6 models × 30 questions = 180 (L13 pairs t1 and t3 answers directly); S45: 3 models × 30 questions × 3 runs = 270 in S0, and the same in S1 for S-S1. 10,000 draws per pair; the same draws serve both notes and every sensitivity of the pair.
- **What it keeps:** each question's own pull and which brands an answer names together.
- **What it does not show (caveats).** (1) Its draws are built from the observed pairs of answers, so a real change between the waves is shuffled into both pseudo-waves and widens the baseline; it is therefore an upper reading of answer-to-answer variation, and "within the baseline" is not evidence that nothing moved. (2) A unit's p_D is calibrated only against "nothing changed anywhere"; the case "this unit did not change while others did" has no calibrated test here. Its sharpest form: a unit whose answers are the same in every paired cell is unchanged by every draw, so its own part is minus the category part in every draw and its p_D equals the category's p_C, which would label such units as a block whenever the category moves (review R44: 15 of 15 in a synthetic check). Item 4 of §4.3 gives every unit with ΔP_b = 0 the fixed line instead. (3) It does not exist for S34, X35, X15 or V32, whose two sides have different models. On L6 nothing better is available (one run per wave); on S45 the replicate baseline of §4.6 is printed beside it.

**Labels.** For each non-boundary unit and pair, p_D = (1 + number of draws with |ΔD\*_b| ≥ |ΔD_b|) ÷ 10,001, two-sided through absolute values with ties counted; for each category, p_C likewise on ΔC_c. A unit with ΔD_b = 0 gets p_D = 1 by this formula. Per pair the note prints the null mean and the 95th percentile of SS_D beside the observed SS_D.

### 4.6 The within-wave replicate baseline (S45 only)

t4 and t5 each have three runs, which give variation inside a wave that does not depend on any difference between the waves (the logic of v0.45's `H_Stab_Drift`). On single runs (one run of the three N3 models: 18 answers per unit, π̂ on the grid n/18), for each of the 6 within-wave run pairs (three at t4, three at t5) and each of the 9 cross-wave run pairs (t4 run r against t5 run r′): ΔC_c, ΔD_b and SS_D. Printed per pair type: the mean SS_D over the 6 within-wave pairs (W) and over the 9 cross-wave pairs (X), and X − W. It is descriptive, on a noisier scale than the three-run S45 values (18 answers per unit against 54), and labels no unit.

### 4.7 Multiplicity policy

α = 0.05 per test. Each pair has one family of unit tests (its units other than the boundary and unchanged units of §4.3) and one family of five category tests. **Printed lines** (§4.4) use the Benjamini and Hochberg procedure at 5% within the pair's unit family: a unit is "beyond noise" iff its BH-adjusted q < 0.05. The unadjusted p_D and its label (p_D < 0.05) are printed beside it in the units file. Category tests are reported unadjusted, and the text says so. Under the global null, about 0.05 × m of the m non-boundary units would have p_D < 0.05 by chance (an expected count under that null, which chance can exceed; labels within a category are dependent); the note prints that figure beside the observed unadjusted count.

### 4.8 Outputs

- `outputs/v130_note_a_units.csv`: one row per unit and step, span or V32: boundary class, ΔP_b and the four effects (exact and display), the six provider parts, p_D, BH q, p_C, both labels and the explanation line.
- `outputs/v130_note_a_summary.json`: per step, category and pooled: SS_C, SS_D, the share, the null mean and 95th percentile of SS_D, the counts of boundary units and of units beyond noise (unadjusted and BH) with the expectation, the S45 replicate baseline (W, X, X − W), and the largest absolute residual (must be 0).
- The same two files for each sensitivity (§8), tagged in the file name.

### 4.9 Usable result and reading rules (descriptive; no verdicts)

Note A is a descriptive study with pre-specified randomization tests and carries no verdict words. **Usable** iff (1) gates G0 to G7 pass (G8 governs V32 alone); (2) every unit has all effects for every step and span with a residual of exactly 0; (3) the exchangeability draws ran (10,000 each) for S12, S23, L13 and S45. A residual other than 0 is a code fault: the run stops, and a DEVIATIONS entry comes before any fix.

**Reading rules** [proposed]:

1. **Gate on unit-label wording.** On a fixed-panel pair, if the observed SS_D is at or below the 95th percentile of its null draws, the note says that unit-specific movement on that pair is not distinguishable from the baseline as a whole, and every line of that pair carries the caution of §4.4.
2. A unit's own part is called a change only when it is beyond noise (BH); otherwise it is "no change beyond the baseline", whatever its sign.
3. The split describes where a change sits, never why it happened; nothing in Note A speaks to sales, markets or brand quality.
4. S34 and V32 lines describe panel changes and carry no noise label; S34 rests on the assumption of §3.6.

## 5. Note B (v1.30-B): transition tables

### 5.1 Recall bands [proposed; names wait for item (f)]

| Band | Rule on π̂ (exact) | In a model's six answers, on average |
|---|---|---|
| B0 | π̂ = 0 | named in none of the panel's answers |
| B1 | 0 < π̂ < 1/6 | fewer than 1 (below the recall floor) |
| B2 | 1/6 ≤ π̂ < 1/2 | 1 to fewer than 3 |
| B3 | 1/2 ≤ π̂ < 5/6 | 3 to fewer than 5 |
| B4 | π̂ ≥ 5/6 | 5 or more |

- **Recall bands.** These are bands on recall Presence π̂. The Index shows the Presence score P, which adds recognition; a unit at π̂ = 0 that every model recognizes has P above 33. Recall bands and their base rates therefore do not carry over to P, and **the Index's own band edges on P stay open**. P enters Note B through S-P (§8), on within-category quartile bands, because no edge on P is fixed.
- **Why these edges.** (1) They are written in the program's existing unit, the mean number of a model's six answers that name the unit (6π̂); 1/6 is the recall floor of v0.41, v0.42 §2.7 (item 3) and v0.45 §2.8 (item 3), set before t4 and t5 existed; 1/2 and 5/6 follow by symmetry on the same scale. (2) Every edge lies exactly on every grid used here (n/36 on L6 and V32, n/54 on N3 three-run values, n/18 on N3 single runs). (3) Fixed edges show level shifts that bands cut at each wave's quantiles would hide; quantiles are used where the work order asks for them (§5.5) and in S-REL.
- **No separate band for π̂ = 1.** B0 isolates π̂ = 0 because "not named" is a distinct state in the record; π̂ = 1 sits inside B4 by design, and units at 1 at both waves are boundary units (§4.3).

### 5.2 "Not scored" and the two "closed or renamed" columns

- **Not scored** [proposed for this note], per substrate and wave (answers belong to a substrate, so the rule applies to all units of that substrate at once): a substrate's units are not scored at a wave if fewer than 33 of the 36 expected Phase B answers (L6, V32 arms; 6 models or slots × 6 questions) or fewer than 49 of the 54 (N3, S0; 3 × 6 × 3) were answered, or if the wave's own drop rule removed a panel model. An answer cut at the token limit counts as answered. The counts of §3.3 show the rule binds nothing in these data; the tables carry the row and column anyway. The Index's own floor stays open (index rules, OPEN 6).
- **Closed or renamed before the start wave (registry record):** the scorer marks the five v0.22 Cell D brands (Pontiac, Oldsmobile, Plymouth, Mercury, Saturn), defunct before t1 by design (v0.32 pre-registration, "Cell-D defunct brands"), from the `cell` label of the pinned v0.32 verdict file. It reads no other registry for this column, and no other closure before t1 is on record in what this study reads.
- **Closed or renamed during the span (program record):** every row reads "none recorded", which means not checked. That includes Fisker (v0.22 Cell B), whose maker is widely reported to have ceased operating in 2024: the records this study reads don't hold it, and the study relies on no outside report. A closure the control chat records before the lock (§19 item 7) enters as a text change before the lock, with its source.

### 5.3 The transition tables

For each pair in **S12, S23, S34, S45 and L13** (primary), **X35 and X15** (cross-panel, descriptive) and **V32** (secondary, descriptive): a 6 × 6 table of counts of units by band at the start (rows B0 to B4, not scored) against band at the end (columns), **pooled** over the categories and **per category**, each unit once per table. Pooled tables sum to 112 units (V32: 24) and category tables to n_c (a check).

- **Row shares** are printed only for rows holding at least 5 units; smaller rows show counts only. With 16 or 24 units over six rows, most per-category rows of the full table will show counts only.
- **Coarse table per category** [proposed, fixed now]: three bands, **low** (B0 with B1), **middle** (B2 with B3) and **high** (B4), so the per-category view has rows that can carry shares. Printed for every pair beside the full table, under the same 5-unit rule.
- **V32's table** is one 24-unit table (and its coarse version), never a base rate.

### 5.4 Severity beside direction

Per pair, pooled and per category: risers (band up), fallers (band down) and unchanged; the risers-to-fallers ratio printed as "r : f" with both counts (no division); the average band move (mean of end band minus start band, signed) and the mean absolute band move; the share of units moving two bands or more; and on L6 over t1, t2 and t3, the share of units **trending down** (band fell at least once and never rose) and **trending up** (the mirror) [proposed definitions].

### 5.5 Persistence view (work order v1.1 addition)

Four spans, each on one panel: **S12** and **S23** (L6, consecutive and non-overlapping, with the same units and panel, so their shares can be set side by side), and **L13** (L6, about 5.5 months) and **S45** (N3, 22 days), the pair named in r0. L13 and S45 differ in panel and length, so their shares are printed separately and never compared as like for like.

- **Quartiles, ties kept together.** Within each category at a wave, a unit is in the **top quartile** iff fewer than n_c/4 units of its category have a strictly higher π̂ (fewer than 4 of 16, fewer than 6 of 24), and in the **bottom quartile** iff fewer than n_c/4 have a strictly lower π̂. Tied units stay together, so a quartile can hold more than a quarter of its category; its size is printed.
- **Persistence** = the share of the start wave's top-quartile units in the top quartile at the end wave (same rule), and the same for the bottom. Bottom-quartile persistence is printed **with and without** the units at π̂ = 0 at the start wave, since many units at zero would make it near 1 by construction. Per category and pooled (counts summed), with both closed-or-renamed columns beside.
- A named series on a fixed cadence comes later (row 44), outside this study.

### 5.6 Exchangeability and reversion baseline

For S12, S23, L13 and S45, the exchangeability draws of §4.5 give the expected transition table under the sharp null: the mean count per cell over 10,000 draws, beside the observed counts, with observed minus expected; and for risers, fallers, units changing band, the average band move and every persistence share, the null's 2.5th and 97.5th percentiles (§10). Each draw measures both waves again from swapped answers, so units near an edge or at an extreme cross edges by chance in the null as in the data; that makes it the reversion baseline of design rule 7 (§15). Its caveats are those of §4.5. S34, X35, X15 and V32 have no null.

### 5.7 Within-wave replicate baseline (S45)

On single runs (§4.6; π̂ on n/18, where 1/6, 1/2 and 5/6 lie exactly), the share of units changing band and the mean absolute band move, averaged over the 6 within-wave run pairs (W) and over the 9 cross-wave run pairs (X), with X − W, pooled and per category. Descriptive; on a noisier scale than the three-run S45 table.

### 5.8 Sticky bands (secondary; in-sample)

The index rules let a brand keep its band "until it crosses the edge by more than the noise width measured from the data". For each fixed-panel pair and each start band k, the noise width w_k is the 95th percentile (nearest rank, §10) of |Δπ̂\*_b| over all 10,000 draws and the units whose observed start band is k, leaving out the boundary and unchanged units of §4.3; a pooled width w (all such units) is printed beside, and w_k is 0 when no such unit starts in band k. A unit keeps its start band k at the end wave iff lo_k − w_k ≤ π̂_end < hi_k + w_k, where [lo_k, hi_k) is band k (B0: kept iff π̂_end ≤ w_0; B4: kept iff π̂_end ≥ 5/6 − w_4); otherwise it takes the plain band of its end value. The upper side is strict because a value on an edge belongs to the upper band, so w_k = 0 gives the plain bands. Since 0 is B1's lower edge, this rule never moves a unit from B1 to B0 (choice 17); each pair prints how many units end at π̂ = 0 and are held in B1. The widths are measured on the same pair they are applied to, so the sticky tables are in-sample and say so. None for S34, X35, X15 or V32.

### 5.9 Usable result and reading rules (descriptive; no verdicts)

Note B is a descriptive study with pre-specified randomization tests and carries no verdict words. **Usable** iff gates G0 to G7 pass, every primary table places all 112 units (pooled) and n_c units (per category), and the null tables exist for S12, S23, L13 and S45. V32's table is added iff gate G8 passes.

**Reading rules** [proposed]:

1. On a fixed-panel pair, movement is called **more than the baseline** only when the observed number of units changing band is strictly above the null's 97.5th percentile, **within the baseline** when it lies from the 2.5th to the 97.5th percentile inclusive, and **less than the baseline** when strictly below the 2.5th. "Within the baseline" is not evidence that nothing moved (§4.5).
2. A row share is a **base rate** only on a fixed-panel pair and only for a row with at least 5 units; S34, X35, X15 and V32 rows describe panel changes and are never base rates.
3. Base rates from these waves describe one omnibus over about six months; the brief says so beside every rate it prints (§16).

## 6. Hypotheses

None. Both notes are **descriptive studies with pre-specified randomization tests**: they define two reporting tools, run them once, and attach exchangeability p-values and baselines to their outputs. No output carries CONFIRMED, MARGINAL, FALSIFIED or UNDETERMINED. The usable-result rules (§4.9, §5.9) say when the run counts; the reading rules and the multiplicity policy (§4.7) fix how each output may be worded.

Why no hypotheses: the work order asks for tools and base rates, and the main stability questions on these waves are already tested in locked studies (v0.34, v0.41, v0.42, v0.45, v0.32). A new hypothesis on the same waves would test them again after their results are known (§12).

## 7. Parity gates (before any v1.30 statistic)

A failed gate stops the run (G8 removes only V32); the fix is logged in `anchor/DEVIATIONS.md` first. Gates print pass or fail and the number of mismatches, never a value.

- **G0.** Every pinned input and every imported copy has the SHA-256 recorded in `inputs_v1_30.json` or `inputs_t1_t3_v1_30.json`; at `--run` the guard also verifies `LOCK_MANIFEST_v1_30.sha256` and that the study folder equals the tag (§9).
- **G1.** t1 to t3, published coding: the per-model counts built through the locked v0.41 loading path equal `k_per_model` of `v41_three_wave_table.csv` for all 336 rows, and π̂ equals `pi_hat` at the table's printed precision. G1 also checks C_P (the number of L6 models recognizing the unit) at t1 to t3 against the table's `C_P` column, the recognition parity S-P needs (r3).
- **G2.** t4: per-model rates from v0.42's coded tables reproduce the `pi_<model>_S0`, `pi_<model>_S1`, `pi_N3_S0` and `pi_N3_S1` columns of `v42_brand_table.csv` (published coding) and of the corrected table (S-Q) for all 112 rows at the printed precision; the `t3_k_per_model` and `t3_pi_hat` columns of both tables equal the v0.41 t3 rows (both tables carry t3 as published).
- **G3.** t5: per-model rates from v0.45's coded tables reproduce `pi_t4_S0`, `pi_t4_S1`, `pi_t5_S0` and `pi_t5_S1` of `v45_unit_table.csv` (published) and of `v45_unit_table_SQ.csv` (S-Q) at the printed precision.
- **G4.** S-Q (§3.5) changes exactly the cells on record and no others, each from "not named" to "named": t1, 1; t2, 0; t3, 2; t4, 46; t5, 56 (the cells of `flips_t5_SQ.json`).
- **G5.** Every model's answered Phase B count per substrate and wave equals the design count (6 per model and run; §3.3 for t4, t5 and V32; recounted from the raw files for t1 to t3). r0's fallback is deleted: a short count stops the run.
- **G6.** The same 112 (substrate, brand) units in every wave and table, and V32's 24 units equal the omnibus v0.22 units (passes at r1, `inputs_v1_30.py`).
- **G7 (code).** On synthetic counts only: the effects sum to ΔP exactly on every step and on L13, X35 and X15; a draw with every coin on tails reproduces the observed values and one with every coin on heads exchanges the two waves; the boundary rule, the tie-keeping quartile rule, the sticky rule and the nearest-rank percentile behave as written. At r1, `prereg/identities_check_v1_30.py` already checks these on synthetic counts (Python's `random`, test-only seed 130099; the scorer will use numpy) and reads no archived file.
- **G8 (V32 only).** The 72 V32 Phase B answers re-coded with the v0.22 certified matcher of the locked v0.41 path give, for all 24 units and 6 slots in each arm, exactly the counts `counts_A` and `counts_B` of v0.32's verdict file (v0.32's own coder). V32 then uses those published counts; its recognition counts for S-P come from the `recognized` column of its Phase A files. If G8 fails, V32 is left out of the run and the failure is reported; the core notes proceed.

**Results at r2** (Sat Dec 5). On the real files, structure only: G0 passes (117 hashes, 0 mismatches); G4's structural part passes (each S-Q coded file holds exactly the cells of its published file, the v0.19, v0.22 and v0.23 files are byte-identical, and the flip records list 46 and 56 cells); G5 passes (462 counts); G6 passes (112 units); G7 passes (`prereg/gates_structure_r2_v1_30.json`). G1, G2, G3, the cell part of G4 and G8 need value columns. They ran and passed on the synthetic world of the dry run, which plants the S-Q cells on record (t1 1, t2 0, t3 2, t4 46, t5 56) so that G4 runs with the study's own expectations, and they run on the real files as step 2 of the run (choice 12). G7 is now `gate_g7()` in the scorer plus the 26 unit tests; `identities_check_v1_30.py` stays as the r1 record.

**Gate-only pass before the lock (r3 and r4, choice 12).** `score_v1_30.py --gates-values OUT --work DIR` builds the world on the real files in DIR, which runs the locked v0.41 loader and S-Q on t1 to t3, then runs G0 to G8 and writes only pass or fail with counts of checks and mismatches (for G4, pass or fail per wave). It computes no statistic of either note and writes nothing under `outputs/`. It's blind on every path (r4): any exception, of any class, is reported as its stage and class name only; the loader's error output is captured and never echoed, since its assertion messages carry per-model counts; DIR must not exist beforehand, holds every file the build writes (the materialized raw trees, the loader's output, the HOME shim) and is removed afterwards, and the JSON records whether it's gone. On the synthetic world it passes every gate (`prereg/dry_run_r4_v1_30.json`), and the unit tests force each failure path. On the real files it waits for Pablo's answer to choice 12; whoever runs it sends stdout and stderr to files in a scratch folder, and the result then goes into §12.2 and Entry 0 Part B. **Results at r3:** the structure gates pass again on the real files (`prereg/gates_structure_r3_v1_30.json`), and the 32 unit tests pass (`prereg/tests_r3_v1_30.txt`). **Results at r4:** the structure gates pass on the real files with an explicit work folder whose removal is confirmed (`prereg/gates_structure_r4_v1_30.json`), and 37 unit tests pass (`prereg/tests_r4_v1_30.txt`).

## 8. Sensitivities (reported beside; they never change a usable-result call)

Each re-uses the primary draws of its pair (the cells do not change). Every unit and pair whose label, band move or persistence status differs from the primary is listed.

- **S-PUB:** the published coding in all five waves (§3.5).
- **S-COI:** without Denon (v0.19), Eucerin (v0.20), Chevrolet, BMW and Bentley (v0.22) and Jack Daniel's (v0.23, registry id S03), the six units named in §14; category levels and D are recomputed on the remaining units (headphones 15, skincare 23, cosmetics 24, automotive 21, spirits 23; 106 in all; V32 on 21).
- **S-ONCE:** Rare Beauty's v0.21 (cosmetics) unit left out, the later of its two units in the program's substrate order; the cosmetics level is recomputed on 23 units (111 in all).
- **S-REL:** Note B's tables, severity and baselines on within-category quartile bands (§5.5's tie rule) in place of the fixed bands: top, middle and bottom as choice 13 defines them, with each band's size printed per category and wave.
- **S-S1:** S45 with search on (S1) at both waves, for both notes. Every S-S1 output carries v0.42 §2.6's flag per model and wave: "search rarely used" when fewer than 25% of the model's S1 calls made at least one search (review R2 reports the flag raised at t5 for Gemini 4 Argon, 14 of 90).
- **S-P:** the Presence score P (§3.4) on every step, span and V32, for both notes. Note A splits ΔP into its recognition part and its recall part, each with its category and unit parts. Note B uses within-category quartile bands on P (the §5.5 rule), since no edge on P is fixed. At t5 the v0.23 recognition codes come from v0.45's successor judge J1, so every pair that ends at t5 (S45, X35, X15) mixes a judge change into the spirits recognition part; v0.45's judge parity record is cited beside it. The recognition and boundary details are choice 14. S-P's noise labels test the recall part only, since the swap draws hold recognition as observed; the recognition part prints "no noise test".
- **S-P-J1** (choice 19): S45 alone, for the 24 spirits units, with the judge held constant (J1's `t4_codes` at t4, J1's codes at t5), as v0.45 did for its own P. It reuses S45's draws.
- **S-LOO:** category levels taken without unit b (§4.3). It changes printed split values only; its p-values and labels equal the primary's by algebra.

## 9. Analysis plan; run exactly once

1. **Build** (the first step of `score_v1_30.py --run`; `--dry-run` takes the same path on the synthetic world): read every pinned file from git objects or `prereg/imported/`; apply S-Q as defined in §3.5; write one long table of answer-level indicators (wave or arm, panel, condition, run, substrate, model or slot, question, unit, named) for both codings, and the V32 counts.
2. **Gates** G0 to G8 (§7).
3. **Note A** (§4), **Note B** (§5), then the sensitivities (§8).
4. **Write** `outputs/v130_note_a_units.csv`, `outputs/v130_note_a_summary.json`, `outputs/v130_note_b_tables.csv` (every table: observed, null expected, plain, sticky, coarse; pooled and per category) and `outputs/v130_note_b_summary.json` (severity, persistence, null percentiles, replicate baseline, not-scored and closed-or-renamed counts), and the same per sensitivity.
5. **Exactly once.** `score_v1_30.py --run` refuses unless numpy is 2.4.4, tag `v1.30-prereg-r1` is on origin, every file in `LOCK_MANIFEST_v1_30.sha256` has its locked SHA-256, `prereg/` and `scripts/` in the scorer's own worktree equal the tag (no tracked change, no untracked file; `anchor/` and `outputs*/` are left out, since the anchor record, later DEVIATIONS entries and attempt folders are written after the tag), the external anchor is recorded and `outputs/` is empty. It then builds the world and runs G0 to G8. If one of G0 to G7 fails, it stops and writes nothing, so the one run stays unused. Only after the gates pass does it write the SCORED_ONCE record (the commit of the scorer's worktree, the tag's commit, start time, every input SHA-256, numpy version and the gates' counts), before any statistic. A crash after that record needs a DEVIATIONS entry first (§17).
6. **When** (pending Pablo's ok): the run follows the lock directly; it costs $0, and every day between lock and run is a day other work can touch these statistics first. The write-ups (rows 43 and 44: Note A, a methodology note and a brief; Note B, a brief with one chart and a methodology appendix) follow in the week of Jan 11, built only from the locked outputs, the briefs in the managerial register and the book voice guide.

## 10. Seeds, draws and percentiles (exact specification)

- **Seeds:** **130011** (S12), **130012** (S23), **130013** (L13), **130015** (S45, S0), **130016** (S45, S1, for S-S1). No other random step exists.
- **Generator and calls:** `rng = numpy.random.default_rng(seed)`; draws 1 to 10,000 in sequence, each one call `rng.integers(0, 2, size=n_cells, dtype=numpy.int64)`, where 1 means swap.
- **Cell order:** substrate (v0.19, v0.20, v0.21, v0.22, v0.23); then model in the panel order of §3.1 (L6: Claude Opus 4.5, Claude Sonnet 4.5, GPT-4o, GPT-4o mini, Gemini 2.5 Flash, Gemini 2.5 Flash-Lite; N3: Claude Fable 5.2, GPT-6 Astra, Gemini 4 Argon); then question by its v0.42 probe ID as text, ascending (the build step maps every wave's frame identifiers one to one onto v0.42's probe IDs and stops if the map is not one to one); then run (1, 2, 3).
- **Software:** numpy 2.4.4 on Python 3.14.4 (the Mac's `~/aias/venv`, read by this lane on Dec 3), recorded in the lock manifest; the scorer refuses another numpy version.
- **Percentiles:** nearest rank on exact values: the q-th percentile of N values is the value at rank ⌈q · N / 100⌉ (1-based) of the ascending sort; with N = 10,000, the 2.5th is rank 250, the 95th rank 9,500 and the 97.5th rank 9,750. "Strictly above" and "strictly below" compare exactly; a value equal to the percentile counts as within.
- **p-values:** as in §4.5. **Benjamini and Hochberg:** the step-up adjustment on the m unit p-values of a pair (sorted ascending, q_(i) = min over j ≥ i of p_(j) · m / j, capped at 1), on exact fractions.

## 11. Cost and compute

**$0 in model calls.** Archived files only; no API and no paid step, and no network except one `git ls-remote` in `--run` that checks the tag on origin. Compute runs on the Mac under `nice`. The r4 dry run (Sat Dec 5, 09:14 CST; synthetic world; the whole path: build through the locked v0.41 loader, every gate, Note A, Note B, every sensitivity with S-P-J1, 10,000 draws per pair, then the blind gate-only mode) took 23.1 seconds of wall time on the Mac under `nice`: 19.7 seconds for the path (15.0 for the notes and sensitivities) and 3.2 for the gate-only mode; 274 MB peak memory; Python 3.14.4, numpy 2.4.4. The real run has the same shape and size.

## 12. What the program has already seen of these waves

These notes are blind to their own statistics only in the sense "not yet computed". Every per-unit π̂ of t1 to t4 is public, so every S12, S23 and S34 table is a function of published columns; t5's values are in v0.45's published paper and files; V32's per-slot counts are published.

### 12.1 Outputs of this study already known in part (DEVIATIONS Entry 0, Part B copies this table)

| v1.30 output | Already known | Source |
|---|---|---|
| S12 merged floor cell, pooled ("B0 or B1" to "B0 or B1") | 56 of 57 units below the floor at t1 still below it at t2 (published coding) | v0.34, as quoted in v0.41's pre-registration (`H_Phantom_LongPersistence`) |
| S23 merged floor cell, pooled and per category | 56 of 58 pooled ("phantom 56/58", v0.41 scoring commit `119a8b9`); per-substrate values in `v41_verdicts.json` (not opened by this lane) | v0.41 `H_Phantom_LongPersistence` |
| S34 merged floor cell | 43 of 58 published; 42 of 58 with t4 corrected and t3 as published | v0.42 erratum of Nov 25 |
| S45 merged floor cell | published in the v0.45 paper (value not read by this lane) | v0.45 §2.8 item 3; v0.45 paper r1 |
| S34 unit-weighted mean of PANEL (Σ_c n_c ΔC_c ÷ 112) | +0.046 published; +0.051 with t4 corrected and t3 as published | v0.42 level shift Δ; erratum |
| S45 unit-weighted mean of CATEGORY | −0.003 | v0.45 paper §3.2 (level shift), as reproduced by audit A3 |
| S45 reading under §4.9 rule 1 and §5.9 rule 1 | largely anticipated: v0.45's `H_Stab_Drift` tests the same exchangeability idea on runs and is CONFIRMED (cross-wave to within-wave ratio SR 0.997) | v0.45 paper r1 (audit A3) |
| V32 split (Note A) and table (Note B) | functions of published per-unit, per-slot counts | v0.32 verdict file (`e500894`, `counts_A`, `counts_B`) |
| S-P on S45, automotive: recognition part | zero for every unit and for the category: v0.22's Phase A coded tables at t4 and t5 have the same SHA-256 | hashes read by lane C6b (Dec 3) |
| §5.8 noise widths | a neighbouring figure exists on P: "between rounds nine in ten brands moved 3.7 to 5.6 points or less" | index rules v1.0, line 57, citing `claude/paper-to-tool-gap-nov18.md` (not readable by this lane; §19 item 3) |

Each output listed here is labelled "seen before the lock" in the output files.

**How the published figures relate to S-Q.** The erratum's corrected figures correct t4 only; t3 stays as published (its corrected brand table differs from the published one in "only the 14 cells above", all at t4). So +0.051 and 42 of 58 hold under "t4 corrected, t3 as published", and S-PUB will reproduce +0.046 and 43 of 58. Under S-Q, t3 gains its 2 cells: each adds 1/36 to one unit's π̂ at t3, so the S-Q mean of S34's PANEL is, up to the rounding of the published figure, +0.051 minus 2 ÷ (36 × 112), and the S34 floor cell can differ from 42 of 58 only through those two units. The S12 figure is on the published coding.

### 12.2 Other records

1. **Public, t1 to t4.** Per-unit π̂, φ, C_P and per-model counts at t1 to t3 (`v41_three_wave_table.csv`, OSF v41, with v0.41's paper) and v0.34's and v0.41's stability tests (for example v0.41's `H_Presence_LongHorizon`, per-substrate ρ 0.927 to 0.976 from t2 to t3, a range the coding note leaves unchanged); per-model π̂ per unit at t4 (`v42_brand_table.csv` and the corrected table, OSF v42) and v0.42's tests.
2. **t5 is public.** r0 called t5 "not public as far as this lane knows"; that was wrong. Per review R30, the v0.45 paper r1 and brief were committed on Dec 3 at 08:30 CT (`408eccd`, branch `v0.45-paper`; origin `c5cc5db`) and are on OSF `ec6wh/v45/paper/` and thirdsystem.ai/studies/v0-45/; audit A3 reproduces them, all four verdicts CONFIRMED, with the figures quoted in §12.1.
3. **Other studies that read these waves** (AIAS 2.0 on t1 to t3; AIAS 3.0 and 4.0 calibrations; the AIAS 6.0 Preview's structure tests; v1.14's Ranking retest; v1.21 and v1.22 on t5) compute calibrations, component scores and their stability. None is known to compute a score-change split or a band transition table; the control chat confirms this before the lock (§19).
4. **The Dec 1 discovery sweep: closed.** The control chat checked the sweep record: it did not look at band moves or score-change splits. Its items were the v0.40 bare-alias rule, search use, list length, model against run overlap, answer length, co-naming pooling, Double Jeopardy, duplication, and memory against retrieval.
5. **This lane (C6, Dec 3).** At r0: the headers and row counts of every input table, the published erratum and coding notes (with the published figures quoted here), the v0.41, v0.42 and v0.45 pre-registrations and the Nov 30 tie-errata drafts. At r1: review R30; v0.32's pre-registration content; the headers, row counts and collection timestamps of v0.32's four data files; the key structure of v0.32's verdict file, whose key types show per unit whether CPC was defined in each arm (a published v0.32 result); the scoring commit messages of v0.32 (its three verdicts) and v0.41 ("phantom 56/58"); the names of the units S-ONCE and S-COI touch; and the definition of P. It opened no value column (no k, π̂, φ, C_P, P, count, `recognized` or `mentioned` value) and computed no statistic of either note, not even to check feasibility. **Lane C6b (Dec 3 and Dec 5, r2)** read the hashes of every pinned file; identifier columns (model, frame, frame_id, probe_id, slot, condition, run, brand names), row and line counts and JSON keys of the raw and coded files; whether each answer is empty (for G5) and nothing else about its text; the manipulation-check counts of the v0.42 and v0.45 verdict files (876 of 876 answered, none excluded, none outside the design) and the key names of their `MC_Search` records; the key structure of v0.45's J1 record (72 entries under `t4_codes`, not opened); the list lengths of the two flip records; and the code of the v0.32, v0.41, v0.42 and v0.45 scorers. One fact came from hashes alone: v0.22's Phase A coded table has the same SHA-256 at t4 and t5, so the automotive recognition codes are identical at the two waves (§12.1). At r3 C6b also read the key format of J1's `t4_codes` (call ids such as `v23|A|S01|claude-fable-5-2|S0|1`) and v0.42's `r_level_to_binary` code. C6b opened no value column and computed no statistic of either note on real data.

Design choices that could have been tuned to known results are few, and each is fixed here with its reason: the band edges (the existing floor and the six-answer unit, §5.1), the pairs and spans (the wave calendar and the work order, §1.2, §3.6, §5.5), the coarse table (§5.3), and the baselines (the data's own replicate structure, §4.5, §4.6).

## 13. Expectations from published records (no verdict)

- **S34:** the unit-weighted mean PANEL is about +0.051 (t4 corrected, t3 as published), so the switch raises categories on average; its split across categories is not known here.
- **S45:** the unit-weighted mean CATEGORY is −0.003 (v0.45), and v0.45's run-exchangeability test is CONFIRMED, so S45's unit-specific movement is expected to sit within the baselines.
- **S12 and S23:** floor persistence of 56 of 57 and 56 of 58 means the low bands hold on L6; band movement, if any, is expected mostly above the floor. Rank stability from t2 to t3 was high (per-substrate ρ 0.927 to 0.976), which suggests small unit-specific movement on S23.
- **V32:** no expectation is stated; v0.32's published verdicts concern CPC, not π̂.

## 14. Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study re-analyses measurements made against brand registries fixed in earlier phases (v0.19–v0.23); it performs no new brand selection and no new acquisition, and each registry carries its source-phase conflict-of-interest handling forward unchanged. Three items of record apply. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands: Harman International (audio systems), Samsung SDI (battery cells), and Samsung Display (infotainment). The source phase characterized them as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B). In the audiophile-headphones registry, AKG was substituted with Denon before the v0.19 pre-registration lock because AKG's parent, Harman International, is a Samsung subsidiary. Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. A screen of the 112 registry units, recorded in v0.62 DEVIATIONS Entry 0, Part F (November 11, 2026), found agency work for five registry brands by Cheil Worldwide, a Samsung affiliate, or by Iris, the Cheil-owned agency: Chevrolet (Cheil Worldwide, a spot for GM Korea, 2017), BMW (Iris, consumer PR for BMW Group in the UK, 2018), Bentley (Iris, experiential agency of record for Bentley Motors in the Americas, 2021), Jack Daniel's (Iris, UK digital agency, 2022, later replaced) and Eucerin (Iris with Cheil Brazil, Cheil Chile and Cheil UAE, lead search partners for Beiersdorf's skincare brands in Latin America, Brazil and MENAT, 2024). These are agency relationships, not ownership. The same screen found two automotive supply relationships beyond the v0.22 record, handled like the v0.22 supply relationships (disclosed, non-competitive, no restriction on registry composition): Samsung Electronics' $16.5 billion contract to supply semiconductors to Tesla (2025 to 2033) and Samsung SDI's seven-year battery supply agreement with Hyundai Motor Co. (2023). Agency accounts change and are not fully public, so this screen is not exhaustive. Acquisition, coding, and scoring of the archived waves were fully automated against the locked registries, and this study's computation is fully automated; this pre-registration is locked and deposited before any v1.30 computation on the archived waves; and the author's affiliation played no role in registry construction, acquisition, scoring, or the resulting outputs. Samsung Electronics had no role in the design, conduct, analysis, or reporting of this work.

(Text of v1.26 §10 at tag `v1.26-prereg-r1`, itself the v0.41 declaration sent to SSRN on Dec 3, copied by script (`_runner_tmp/r1203_ctl_C6/copy_coi_v126_r1.py`, which asserts each replaced phrase occurs exactly once and that the result equals r0's paragraph), with three study-specific changes: (1) "This study re-acquires measurements against brand registries fixed in earlier phases (v0.19–v0.23); it performs no new brand selection," reads "This study re-analyses measurements made against brand registries fixed in earlier phases (v0.19–v0.23); it performs no new brand selection and no new acquisition,"; (2) "Acquisition, coding, and scoring are fully automated against the locked registries; this pre-registration is locked and deposited before any v1.26 call;" reads "Acquisition, coding, and scoring of the archived waves were fully automated against the locked registries, and this study's computation is fully automated; this pre-registration is locked and deposited before any v1.30 computation on the archived waves;"; (3) "or the resulting verdicts." reads "or the resulting outputs.", since this study gives no verdicts. v1.26's closing parenthesis about its own probes does not apply and is left out. The V32 arm uses the v0.22 automotive registry, inside "(v0.19–v0.23)", and carries v0.22's handling unchanged. Denon and the five agency-tie brands stay in every analysis; every output is also reported without them (sensitivity S-COI, §8).)

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects.

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.

## 15. Design rules for outcome-study pre-registrations (checklist)

These notes have no outside outcome, so standing rule 6 does not bind them; the checklist is kept as in v1.26.

| Rule | Status | Where |
|---|---|---|
| 1. Outcome rates by band | Met in form: Note B reports movement rates by starting band; no outside outcome | §5.3, §5.4 |
| 2. The shape, written in advance | Met: bands, coarse bands, pairs, spans, tables, quartile rule, boundary rule, baselines, percentiles and every summary are fixed here | §3.6, §4, §5, §10 |
| 3. Pooled and within category | Met: every table and summary is pooled and per category, with a coarse per-category table that can carry shares | §4.1, §5.3 |
| 4. Each brand once and weighted by size | Each unit once per table; Rare Beauty's two units handled by S-ONCE; no size weights, since the archived data hold no size measure and adding one would need an outside series | §3.3, §8 |
| 5. Data as it stood | Met: the waves as locked at their tags, untagged records imported byte for byte; corrections only through the published erratum and notes (S-Q), with the published coding kept as S-PUB; no outside series | §3.2, §3.5 |
| 6. Stability before fit | Met: nothing is fitted; edges and rules are fixed before any computation; the baselines come from the data's own replicate structure | §4.5, §4.6, §5.1 |
| 7. A baseline for reversion | Met: the exchangeability draws measure both waves again, so they carry regression to the mean; printed beside every fixed-panel table and persistence share | §5.6 |

## 16. Limitations

1. **The panel switch S34 is confounded with about two days of time** (§3.6); no omnibus wave asks both panels. V32 is a same-time panel change, but with a different new panel, so it serves as a reference and can't test the assumption.
2. **Alias drift on L6.** The legacy models were called by alias; a silent update behind an alias between t1 and t3 counts as "time" on L6 (v0.34: t1 recorded aliases only; t2 recorded the served dated IDs).
3. **One run per L6 wave and per V32 arm.** A unit's rate there rests on 36 answers against 54 on N3, S0, so L6 pairs are noisier and their baselines wider.
4. **Gemini 2.5 Flash's counts are a floor.** It ended 36 of its 142 scored t3 calls at the token limit (v0.41 erratum draft of Nov 30, item 2, not posted at r1); a change in truncation between waves shows as part of Google's contribution.
5. **The exchangeability baseline** is a test of the sharp null that no unit changed; real between-wave change widens it, so it reads high, "within the baseline" is not evidence of no change, and a unit's p is calibrated against "nothing changed anywhere" (§4.5). It treats cells as independent and does not exist for S34, X35, X15 or V32. The S45 replicate baseline avoids the first point but works on single runs, a noisier scale.
6. **Multiplicity.** About 100 unit tests per pair; the printed lines use Benjamini and Hochberg, and the unadjusted labels beside them are dependent within a category (§4.7).
7. **Base rates from one omnibus** (five categories, 112 units, five waves over about six and a half months) are a first look; the Index's own categories and cadence may move differently. Recall bands do not carry over to the Presence score P (§5.1).
8. **Fixed band edges are a choice** (§5.1); S-REL shows the relative alternative. The sticky widths are in-sample (§5.8).
9. **"None recorded"** in the during-span column is not a check.
10. **S1** answers depend on the web on the day (S-S1 only), and some models rarely search (the flag of §8).
11. **V32's arms** differ in version distance by provider (v0.32's own limitation: OpenAI jumps two generations), and its arm A Gemini slots are floating aliases.
12. **The work order itself** was read here only through the panel's rows and the control chat's quotes (§1.1).

## 17. DEVIATIONS policy

`anchor/DEVIATIONS.md`, as in v1.26:

- **Entry 0** (ex ante, written before the lock). Part A: the conflict-of-interest handling carried from the source phases (the §14 text and its sources). Part B: the table of §12.1 copied as it stands at the lock, plus the control chat's confirmations of §19 items 3 and 4. Part C: the ID check at the lock.
- **Entry 1:** the lock.
- **After the lock.** Any change to an input, gate, rule or output definition is a dated entry written before the step it affects. A failed gate stops the run and its fix is an entry first (G8 only removes V32, with an entry). A crash after the SCORED_ONCE record needs a numbered entry before anything else; the old record and any partial output move to `outputs_attempt<N>/`, named in the entry, and a new start needs Pablo's go through the control chat. A gate failure at the run writes nothing (§9 step 5). Nothing in this text changes after the lock; a new idea becomes a declared exploratory analysis or a later study (CLAUDE.md, "New insights go into the plan").

## 18. Change log and lock procedure

- **2026-12-03, r0** (lane C6, commits `eb0e864`, `6ffd019`, `76e4305`). First draft, input manifest (hashes and counts only) and synthetic identity check. Kept unchanged beside this file.
- **2026-12-03, r1** (lane C6, Thursday afternoon, US Central). Review R30 applied: 3 blocking, 13 should-fix and 8 nit items, each mapped in `CHANGES_r0_to_r1.md`. `inputs_v1_30.py` revised (v0.32 pinned; two verdict files unpinned; 12 records imported into `prereg/imported/` and checked byte for byte; 41 checks, all pass); `identities_check_v1_30.py` extended (spans L13 and X35, the boundary rule, the quartile tie rule, the sticky rule, nearest rank). No model call, no tag, no push, no deposit. r1 is not lockable (Status).
- **2026-12-05, r2** (lane C6b; begun Thursday Dec 3 in the afternoon, paused, finished Saturday Dec 5 in the morning, US Central). Closes the three OPEN items: 63 more pins with 32 script checks (§3.2); the scorer, its loader helper, 26 unit tests and a synthetic world (§20); the structure gates on the real files and the dry run with its measured runtime (§7, §11). Adds choices 12 to 20, the gate results, the runtime, one row of §12.1 and what lane C6b read (§12.2 item 5); every change is mapped in `CHANGES_r1_to_r2.md`. r0 and r1 are unchanged. Still to come: Pablo's answers, the control chat's §19 confirmations, DEVIATIONS Entry 0 and the lock manifest (choice 20 on when the clock starts).
- **2026-12-05, r3** (lane C6b, Saturday morning, US Central). Review R44 applied (2 blocking, 7 should-fix, 7 nits; mapped in `CHANGES_r2_to_r3.md`): item 4 of §4.3 (unchanged units); the blind gate-only mode and the run order; the guard's lock-manifest and tag checks; G1's C_P check; S-P-J1; the band sizes and the held-in-B1 count; the text fixes; R44's answers to choices 12 to 20 as the defaults. r0, r1 and r2 are unchanged.
- **2026-12-05, r4** (lane C6b, Saturday morning, US Central). R44's recheck of r3 applied (mapped in `CHANGES_r3_to_r4.md`): the gate-only pass blind on every path, with an explicit work folder; the guard compares only `prereg/` and `scripts/` with the tag, tested on a real git repository; the clock wording, the runtime and the scorer's label; choice 20 moves to r4. r0 to r3 are unchanged.
- **2026-12-05, lock** (lane C6b, lock commit prepared Saturday morning, US Central). This text is DRAFT r4 with status lines only (DEVIATIONS Entry 1); `scripts/` is unchanged since `85df61a`, the commit the gate pass ran on. Tag `v1.30-prereg-r1`, the push and the OSF deposit are the runner's.
- **Lock procedure** [proposed]: on Pablo's ok through the control chat, or 24 hours after the revision that choice 20 names reaches him if he says nothing: refresh `LOCK_MANIFEST_v1_30.sha256` (this file, the two input manifests and their scripts, the imported copies, the scorer, the tests; files only, with paths from the worktree root and none under `anchor/` or `outputs*/`, since the guard checks the numpy version itself); commit; tag `v1.30-prereg-r1`; push; deposit the anchor and record it; then run (§9 step 6). **Where the anchor goes** (deposit convention of Nov 25): a lock in December goes to OSF `ec6wh` (`methodology/v1_30/`); a lock in January or later goes to OSF Registries, with the files on Zenodo linked from the registration.

## 19. Open items before the lock

1. **Closed in r2 (Status item 1):** the t1 to t3 raw files, the helper modules and the v0.22 matcher of the locked v0.41 loading path, and the t4 and t5 Phase A coded tables are pinned (§3.2, rows 40 to 96).
2. **Closed in r2 to r4 (Status items 2 and 3):** the scorer and its tests are built; G0, G5, G6, G7 and G4's structural part pass on the real files; the value gates (G1, G2, G3, G4's cells, G8) pass on the synthetic world and run on the real files in the blind gate-only pass if Pablo takes choice 12's default, and again at step 2 of the run; the dry run takes about 23 seconds (§11); the gate-only mode is blind on every path (r4).
3. The control chat records what `claude/paper-to-tool-gap-nov18.md` computed for the index rules' "nine in ten brands moved 3.7 to 5.6 points or less" (which waves and which score), for §12.1. **Open at the lock (control chat):** recorded as a DEVIATIONS entry before the run.
4. The control chat confirms that no other analysis has computed a score-change split or a band transition table on t1 to t5 or V32 (§12.2 item 3). **Open at the lock (control chat):** recorded as a DEVIATIONS entry before the run.
5. The control chat checks this draft against the work order's sections 4 and 5, which this lane has seen only as quoted (§1.1). **Open at the lock (control chat):** recorded as a DEVIATIONS entry before the run.
6. Pablo's answers to choices 1 to 20. **Closed:** his ok of Sat 12/5, 9:08 am CT, approves every default.
7. Closed-or-renamed sources: §5.2 now says what the scorer reads (v0.22's Cell D before the start; "none recorded" during the spans, Fisker included). If the control chat finds a registry or brand-master record of a closure, it enters as a text change before the lock, with its source.
8. Re-check the ID v1.30 at the lock (tags, branches, `osf/` folders, the roadmap). **Done for tags and branches** (Entry 0, Part C): none local, none on origin. The roadmap file wasn't re-read at the lock.
9. If the Nov 30 tie errata are posted with different wording before the lock, cite the posted versions. **Checked in git:** the three drafts are byte-identical at `0874027` and at the head of `audit-phase-nov30` (`983154a`); their OSF posting wasn't checked here (control chat).
10. DEVIATIONS Entry 0 and the lock manifest. **Done:** `anchor/DEVIATIONS.md` (Entries 0 and 1) and `prereg/LOCK_MANIFEST_v1_30.sha256`.

## 20. Files (branch `sp-change-notes-prereg`)

All under `osf/methodology/v1_30/`. In `prereg/`: this locked text and its PDF (`PRE_REGISTRATION_v1_30.md`, `.pdf`, built by `build_pdf_v1_30.sh`); DRAFT r0 to r4 and `CHANGES_r0_to_r1.md` to `CHANGES_r3_to_r4.md` (unchanged); `LOCK_MANIFEST_v1_30.sha256` (every file under `prereg/` and `scripts/`, checked by the run guard); `LOCK_INPUTS_v1_30.txt` (every pinned input with its commit, path and SHA-256, re-hashed from git objects at the lock; G0 checks them again at the run); the input manifests `inputs_v1_30.py`, `.json` (r1) and `inputs_t1_t3_v1_30.py`, `.json` (r2); `identities_check_v1_30.py` (r1); the gate, dry-run and test records of r2 to r4; `gates_values_real_lock_v1_30.json` (the blind gate pass on the real files, a byte-identical copy of review R44's record); and `imported/` (15 files). In `scripts/`: `score_v1_30.py`, `extract_v41_waves_v1_30.py`, `tests/test_score_v1_30.py`, `tests/make_synthetic_v1_30.py`. In `anchor/`: `DEVIATIONS.md` and `osf_upload_v1_30.sha256` (the deposit list); after the deposit, the runner adds `osf_anchor_v1_30.json`.
