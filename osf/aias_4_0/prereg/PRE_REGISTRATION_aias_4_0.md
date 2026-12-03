# AIAS™ 4.0 — the fourth component released: calibration of four scores, four-score dissociation and reporting rules: pre-registration (analysis plan)

AIAS™ Measurement Program — Third System™. Pre-registration **r1** (Sat 2026-11-28, evening CT, branch `aias-4.0-draft`; r0 and r0b Thu 2026-11-26; change log at the end). **Not locked, not deposited.** r1 is the text sent to the pre-registrant (runner plan: Sun 2026-11-29, morning; at the latest Mon 2026-11-30, morning); it locks 24 hours after he receives it unless he holds it (programme rule for new pre-registrations, CLAUDE.md "Current state"), at git tag `aias-4-0-prereg-r1`, deposited on OSF (`osf.io/ec6wh`, folder `aias_4_0/prereg/` with `aias_4_0/anchor/`), **all before t5's first call, Thu 2026-12-03 06:00 UTC (= Wed 12/2, midnight CT; v0.45 §4.6 at tag `v0.45-prereg-r1`, `f827d9d`: "First call not before Thu 2026-12-03 06:00 UTC (00:00 US Central)"); the latest safe lock is Wed 12/2 in the evening (CT)** (Pablo, Thu 2026-11-26, 7:13 am, via the control chat). **This pre-registration is conditional:** it runs only if v1.22's completion rule GB (v1.22 §3.5 at tag `v1.22-prereg-r1`, `d62c711`; Stage 1, expected about Sun 2026-12-06; Pablo, Thu 2026-11-26, 7:11 am) returns **PASS**; with FAIL, MARGINAL or UNDETERMINED nothing in it is ever computed (§1.4, §11.2 MQ_Gate). Locking before t5 exists makes every t5-based input of this text blind (the calibration's t5 selection, §4.5; GB's own legs, which decide whether it runs at all), as AIAS 3.0's were. No statistic of the release's own analyses (§4, §5, §10.2) exists: no release scorer has been run on real data.

**Pre-registrant:** Pablo Ulpiano González Castro

## Choices for Pablo (r1, Sat 2026-11-28; each with the recommended default; silence = default)

1. **MQ_PreT5, if the lock slips past t5's first call (Thu 2026-12-03 06:00 UTC).** The check (§11.2) compares the tag's time with t5's first recorded call, v0.45's scored commit and v1.22's Stage 1 commit; after a slip it writes a DEVIATIONS entry with the three times before any release statistic and tells you; it never halts. **Default for that case:** if the tag still precedes both scored commits, the text runs as written and every t5-based input (§4.5's selection) is labelled "registered after t5's collection began, before any t5 score existed"; if it follows either, §4.5's t5 selection is replaced by AIAS 3.0's split-half (choice 9's alternative) and labelled so. Alternative: drop the t5 selection for any slip.
2. **When it locks.** 24 hours after you receive r1 (runner plan: r1 to you Sun 11/29 morning), before t5's first call; latest safe lock Wed 12/2 evening CT; conditional on GB = PASS (**default**; your decision of Thu 11/26, 7:13 am).
3. **What "AIAS 3.0's score set" is.** P, C\* and Cov\* exactly as AIAS 3.0 released them (Cov\* at v1.12's floor, 14 mentions and 2 of 3 models, 51 of 112 brands rated; locked coding), read from its profile file; 3.0's candidate composite (ADD3 | Cov\* | SHRINK, not adopted) is not part of it (**default**, §3). Alternative: also print 3.0's candidate as a descriptive fifth column.
4. **Coding.** The locked coding stays primary for all four scores at t4 and t5; the straight-quote rule (S-Q) is a pre-specified sensitivity with both waves mapped together (**default**, §3, §10.2). Alternative: S-Q primary for all four scores at both waves (not recommended: it breaks equality with 3.0's released scores and t5's locked coding, and 3.0's S-Q values are already public).
5. **Reproduction tolerances, fixed before any reproduction is seen** (§2.1 R1): keys, flags, labels and n exact; per-brand scores within 10⁻⁹; re-computed statistics within 0.01, as AIAS 3.0 ended up using (**default**). Alternative: exact equality (AIAS 3.0 showed it fails on this Mac for re-scored statistics).
6. **Floors in sensitivities** (§2.1 R5): the primary's floors; below them the value is printed and the verdict is UNDETERMINED (**default**). Alternative: a lower floor of 25 brands for sensitivities only.
7. **A passing composite.** Reported as a candidate, not adopted (**default**, as 3.0); or adopted as provisional.
8. **Grounding score.** G\*_t4, Paper A's, same week as the score set (**default**); or G\*_pool (more brands; new estimand, partly seen).
9. **Calibration selection.** Partial t4 → t5 retest (**default**, §4.5); or AIAS 3.0's split-half over situation halves; or no selection (report the eight rows).
10. **Precision of the joint test** (§5.2, done at r1, synthetic only): with no true overlap, at 32 brands CONFIRMED 0.766, MARGINAL 0.191, FALSIFIED 0.043 (3.0's test: 0.945 CONFIRMED at 47). Lock with the programme's bands and this note printed beside the test (**default**); or lock without the note.
11. **Minimum n of the predictive Grounding test.** 30 (**default**); or v0.43's general floor of 60 (UNDETERMINED by construction with 42 rated).
12. **Tier of H_Pred_Grounding_Confirm in v0.43.** SECONDARY (**default**, as 3.0's Coverage leg); or PRIMARY.
13. **v1.22 Paper B's paper before AIAS 4.0?** v1.22's Stage 1 output (committed, deposited) is what 4.0 reads; the Paper B paper publishes before or with 4.0 (**default**; its date `[OPEN]`).
14. **File name of the v0.43 amendment.** `prereg/AMENDMENT_v0_43_grounding.md`, after AIAS 3.0's `prereg/AMENDMENT_v0_43_coverage.md` (**default**).

Every number below is copied from a locked or published record opened for this draft; each carries its file and commit. At r1 every source is locked: v1.22 at tag `v1.22-prereg-r1` (`d62c711`, locked Thu 2026-11-26, 10:00 am CT; its §3.5 rule reads as r0b quoted it from draft r2) and AIAS 3.0 at tag `aias-3-0-prereg-r1` (`2545427`, locked Fri 2026-11-27, 10:40 am CT), with AIAS 3.0's release results (runs of Sat 2026-11-28, `776099b`; DEVIATIONS Entries 1–2 to `7db1ec4`, both on `origin/aias-3.0-scorer`). `[OPEN]` marks what is not known yet (§17); the pre-registrant's choices are listed above.

## 0. Status, scope and lineage

| Field | Value |
|---|---|
| PHASE_ID | AIAS 4.0 (release; the second part to pass its gate after Coverage) |
| PHASE_TYPE | Release synthesis of locked records plus two pre-registered re-analyses (calibration of four scores, §4; four-score dissociation, §5). **No collection, no model call, no spend** (§12). |
| Decisions of record | Pablo, Thu Nov 12, 2026, 6:57 am (roadmap `aias_roadmap_ssot.md`, "Release names"): "AIAS 3.0 = the next part that passes its gate (Coverage first in line), AIAS 4.0 = the second, AIAS 5.0 = the third and the final validated release". Pablo, Thu Nov 26, 2026, 6:54 am: AIAS 4.0 pre-built on branches `aias-4.0-draft` and `site-aias-4.0-draft`; **Grounding (v1.22) is the part in line, written so that Sentiment's redesign (v1.21) can take its place if Grounding does not pass**; four-score calibration P, C\*, Cov\*, G\* on 3.0's score set; four-score dissociation reading the AIAS 6.0 Preview's locked tests; predictive-validity leg registered with its result pending (as 3.0's D3; Amazon sales rank only via one Keepa month in March 2027, which needs his separate go); outcome-contingent headline wording for every class; target ship about Wed 2026-12-30 instead of Fri 2027-02-19. Pablo, Thu Nov 26, 7:11 am: v1.22's brand-site re-audit moves to right after t5's last call (est. Dec 3–5), so the Grounding gate lands about Sun 2026-12-06. Pablo, Thu 2026-11-26, 7:13 am, via the control chat: (3) "The AIAS 4.0 release pre-registration locks BEFORE t5's first call (Thu 12/3, 06:00 UTC), conditional on v1.22's GB = PASS (with any other GB it never runs), so every t5-based 4.0 analysis is blind, as 3.0's will be. Draft to Pablo by about Mon 11/30 with the usual 24 hours." (4) "Chain the data locks at the earliest moment: the Preview's data lock the day v1.14 Stage 2 exists (expected about Fri 12/4 to Sat 12/5 if t5's collection ends Thu 12/3), AIAS 3.0's right after it, 4.0's right after 3.0's (if GB = PASS). Aims with the Preview public on Tue 12/15 as decided: 3.0 about Thu 12/17 (from Tue 12/22), 4.0 about Tue 12/22 (from about Wed 12/30)." Pablo, Thu 2026-11-26, 7:39 am (control chat): "Ok to (b)", that is: the AIAS 6.0 Preview goes public as soon as it is ready, about Thu 12/10 (was Tue 12/15); its data lock the day v1.14 Stage 2 exists; aims AIAS 3.0 about Tue 12/15, AIAS 4.0 about Fri 12/18 (if GB = PASS), each right after the previous one's data lock; and (a) v0.40's launch moved to Mon 11/30 (was Mon 12/14). |
| Status | r1. Not locked. **Conditional on GB = PASS** (§1.4): target release about Fri 2026-12-18, fallback Wed 2026-12-30 if the chain slips (§11.5). With any other GB this text is never run, and AIAS 4.0 keeps the Fri 2027-02-19 slot for the next part that passes under its own release pre-registration (§1.4). |
| Locks on | r1 to the pre-registrant (runner plan: Sun 2026-11-29, morning; at the latest Mon 2026-11-30, morning) → 24 hours → content lock → `prereg/LOCK_MANIFEST_aias_4_0.sha256` → commit → tag `aias-4-0-prereg-r1` → push → `anchor/git_anchor_aias_4_0.json` → OSF deposit of `prereg/` and `anchor/`, SHA-256 verified; Appendix A deposited to `v43/prereg/` as v0.43's dated amendment (`prereg/AMENDMENT_v0_43_grounding.md`, choice 14), conditional on GB = PASS, in the same session. **Every step before Thu 2026-12-03 06:00 UTC (t5's first call; = Wed 12/2, midnight CT); latest safe lock Wed 12/2 evening CT.** The lock does not wait for GB: GB is the condition under which the locked text is run (§1.4, MQ_Gate). A lock in 2026 deposits to OSF `ec6wh` (CLAUDE.md, "Deposit convention from January 2027", rules 1–2). |
| Consumes | (only if GB = PASS) AIAS 3.0's data lock (its released score set P, C\*, Cov\* on N3 in the t4 week as §3 defines it, its class and its calibration outcome; tag `aias-3-0-data-locked`, not yet made; the outputs exist since Sat 2026-11-28 at `776099b`); Grounding Paper A (v1.13) as scored and re-issued at Stage C2; Grounding Paper B (v1.22) Stage 1 (GB and HB1–HB4); the AIAS 6.0 Preview's outputs (its rows for Grounding, as its locked rules print them); v0.45 (t5) scored P and C\* for the calibration's selection (§4.5); v0.43 §2.6 (predictive amendment). Sentiment (v1.21) is not consumed by this text (§1.4). Each is used exactly as its own lock defines it. |
| Feeds forward | The AIAS 4.0 paper and Third System™ report (template and content on `aias-4.0-draft`, 41 placeholders, 10 future inputs and 24 part-wording keys per part, each filled from an output named here; the pre-build keeps a Sentiment wording, which only a separate Sentiment release pre-registration could use, §1.4); the AIAS 5.0 release. |

### 0.1 Records read for this draft (file and commit)

| Record | Commit (tag) | Files read |
|---|---|---|
| AIAS 3.0 release pre-registration, **locked** (r0 `1072cdc` was read at r0) | `2545427` (tag `aias-3-0-prereg-r1`, Fri 2026-11-27 10:40 am CT) | `osf/aias_3_0/prereg/PRE_REGISTRATION_aias_3_0.md` (whole, at r1); `prereg/precision_aias_3_0.py` (method copied, §5.2) |
| AIAS 3.0 release results (runs of Sat 2026-11-28, each once) | `776099b`; DEVIATIONS to `7db1ec4` (`origin/aias-3.0-scorer`) | `osf/aias_3_0/outputs/aias_3_0_calibration.json` (SHA-256 `5999d31f…1935`), `aias_3_0_dissociation.json` (`1f24985d…5458`), `aias_3_0_profile.csv` (`4dfbc915…77af`; header only and its SHA-256); `anchor/DEVIATIONS.md` Entries 0–2; `scripts/score_aias_3_0.py` (scorer notes N3–N10) |
| v1.12 S-Q run for AIAS 3.0 (§10.2 there) | `779da4c` | commit record and the file list of `osf/methodology/v1_12/sensitivity/` |
| AIAS 3.0 pre-build | `6f27101` | `papers/aias_3_0/STILL_NEEDS_aias_3_0.md`, `sources_aias3.py`, `tokens_aias3.py`, `build_aias3.py`, the template, `tests/test_tokens_aias3.py`, `reports/aias3_release_report_content.py`, `site/aias-3-0.json` |
| AIAS 3.0 site pre-build | `1dc2d86` (website repo, `site-aias-3.0-draft`) | `content/pending/aias-3-0.json` |
| Grounding Paper A, verdicts (Stage C1 + C2 re-issue, 2026-11-22 18:09 UTC) | `07d0e6c` | `osf/methodology/v1_13/v1_13_verdicts.json` (gate, legs, H3 pairs, MQ, units, `stage_C2`); for the U4 count of §5.1 (r0b): `units[].rated` and `osf/methodology/v1_13/registries/brand_domains_v1_13.csv` (`coder_key`) |
| Coverage Paper A, unit table (scored once, 2026-11-14) | `949be61` (pushed, `origin/v1.12`) | `osf/methodology/v1_12/v112_unit_table.csv` (`rated`, `P_comparator`, `C_star_comparator`; SHA-256 `06b7875042ee5f5c17676cab604a9d58ffd1a15102f1edc5d5f075bfd16e97b0`, the file v1.13's Stage C2 records as its H6 source), `osf/methodology/v1_12/v112_verdicts.json` (`legs.H2_Sep_Consistency.n`) — r0b, for the U4 count only |
| Grounding Paper A, paper (published 2026-11-22) | `32b85a5` (`v1.13-paper`) | `papers/v1_13/v1_13_paper_draft.md` (title, Method, Declarations), `reports/figs/v113/chart_07_legs_bands.pdf` |
| Grounding Paper B, pre-registration, **locked** (draft r2 `d17dc92` was read at r0) | `d62c711` (tag `v1.22-prereg-r1`, Thu 2026-11-26 10:00 am CT; anchor `98a2dbc`; branch `v1.22`, not touched) | `osf/methodology/v1_22/prereg/PRE_REGISTRATION_v1_22.md` (header, For Pablo, §0–§3.5, §6) |
| t5 (v0.45) pre-registration, locked | `f827d9d` (tag `v0.45-prereg-r1`); S-Q entry `47f1748` (branch `v0.45`) | `osf/v45/prereg/PRE_REGISTRATION_v0_45.md` (header, §4.6); `osf/v45/anchor/DEVIATIONS.md` Entry 2; file list and column header of `osf/v45/sensitivity/t4_SQ/coded/` (row counts by `condition` of `v20_phase_b.csv` only) |
| Sentiment Paper A result (v1.20, scored once) | `d8efc4e` | `osf/methodology/v1_20/outputs/v1_20_verdicts.json` (`VERDICTS`, `H2_Sep_Presence`) |
| Sentiment redesign, locked | `2b39fc5` (`v1.21-prereg-r1`) | `osf/methodology/v1_21/prereg/PRE_REGISTRATION_v1_21.md` (§0, §6–§8, §13) |
| AIAS 6.0 Preview pre-registration | `598990b` (`aias-6-0-preview-prereg-r1`) | `osf/aias_6_0_preview/prereg/PRE_REGISTRATION_aias_6_0_preview.md` (§2–§6), `osf/aias_6_0_preview/scripts/score_aias_6_0_preview.py` (`structure`, `ORDER`) |
| Coverage Paper A, paper (Cheil revision) | `86b929a` | `papers/v1_12/v1_12_ssrn_paper_draft.md` (Declarations COI, through the pre-build's source reader) |
| Programme rules | working copy, read-only | `Try system book/CLAUDE.md` (deposit convention of Nov 25, AI-use statement of Nov 10 7:27 am, Amazon data), `aias_roadmap_ssot.md` ("Release names") |

**Lineage.** Foundational: *AI Availability* (SSRN 6659000); framework: MSI Working Paper Report No. 26-132. Presence: AIAS 1.0 (SSRN 6817841). Consistency: AIAS 2.0 (published 2026-11-10; no composite). Coverage: v1.12 (gate PASS), v1.19, AIAS 3.0 (release pre-registration locked at `2545427`; results `776099b`, class A). Ranking: reported within Presence (v1.16, gate MARGINAL). Grounding: v1.13 Paper A (gate MARGINAL; Paper B on Pablo's recorded decision of Wed 2026-11-25, 7:15 am CT, "Ok to all", v1.22 §19) and v1.22 Paper B (completion rule GB). Sentiment: v1.11 → v1.20 (separability from Presence FALSIFIED) → v1.21 (redesign, locked; "the last Sentiment redesign", v1.21 §8). The release follows AIAS 3.0's locked structure (calibration, joint I-test, classes A/B/C/U, fixed sentences) with one part added.

### 0.2 What is already known (and therefore not tested blind here)

Carried, not re-tested (values from `papers/aias_4_0/sources_aias4.py`, run on 2026-11-26 against the commits shown):

- **Grounding Paper A (v1.13, `07d0e6c`, `v1_13_verdicts.json`): gate MARGINAL.** H1_Sep_Presence MARGINAL (ρ_w = 0.307 and 0.395, the search-on and search-off Presence legs, n = 42); H2_Sep_Consistency CONFIRMED (ρ_w = −0.087, n = 42, and 0.049, n = 40); H3_Run_Reliability UNDETERMINED (23, 27 and 24 units in the three run pairs, none reaching 30); H4_Sep_Ranking CONFIRMED (ρ_w = 0.292); **H6_Sep_Coverage MARGINAL at Stage C2 (ρ_w = −0.304, n = 33; per category 10 / 5 / 8 / 5 / 5 in v0.19 / v0.20 / v0.21 / v0.22 / v0.23; `stage_C2.coverage.leg`)**; H7 UNDETERMINED (n = 26). 42 of 112 units rated on G\* (`units[].rated`). MQ2: Gemini 4 Argon returned sources in 0.178 of its category answers ("search rarely used"); MQ3: 0.718 of distinct (answer, domain) pairs other or unresolved ("low coverage").
- **Grounding Paper B (v1.22, locked at `d62c711`, tag `v1.22-prereg-r1`; read at r1):** GB (§3.5): FAIL if HB1 FALSIFIED, or R FAILED, or HB4 FALSIFIED; PASS if HB1 CONFIRMED and R MET; UNDETERMINED if HB1 UNDETERMINED, or R OPEN with HB2 and HB3 both UNDETERMINED; MARGINAL otherwise. "PASS (completed) … Grounding becomes eligible for the next release calibration in the roadmap's order … under that release's own pre-registration." v1.22 does not re-test H6 ("Coverage separability stays at Paper A's MARGINAL"). HB2 is v0.45's Grounding leg, seed 450046. Every v1.22 verdict carries "conditional on a MARGINAL Paper A gate (H1 MARGINAL, H3 UNDETERMINED)" (§1). Its own prediction: HB1 MARGINAL "the most likely single outcome" (§3.1); "the binding risk is n, not power" (§8).
- **AIAS 3.0 (locked `2545427`; results `776099b`, Sat 2026-11-28; read at r1):** calibration **CANDIDATE COMPOSITE**, selected `ADD3 | Cov* | SHRINK` (stepped-up split-half 0.961; |ρ_w(A, P)| 0.847, n = 112), **not adopted** (`composite.adopted` = false; §4.6 default there); Coverage's scale rule as released: "Cov\* (v1.12 section 2.4), floor 14, >= 2 models", 51 of 112 rated (`CAL_RULE.selected`). Dissociation: H3_Cov_Joint **CONFIRMED** (R_adj = 0.0, R² = 0.006, n = 47 in 5 categories, one-sided p_perm 0.893); H3_Cov_P_U3 and H3_Cov_C_U3 CONFIRMED (ρ_w 0.039 and −0.060); **class A**, with G3 (the Preview's Cov\* status) **not issued**. S-Q (`--sq-ref 779da4c`): every label the same; U3 = 48 under S-Q. Only sensitivity SF at floor 28 changes labels (all three to UNDETERMINED: n = 25, 3 categories). 3.0's data-lock tag (`aias-3-0-data-locked`) does not exist yet: by its §11.4 it follows the Preview's data lock, and a Preview row issued later may move its class by addendum before its paper lock. W2 bridge sentence as locked (ρ = 0.828 / 0.310; 0.827 / 0.304 corrected); seeds 330001–330036 and 430051.
- **The AIAS 6.0 Preview (`598990b`):** reads Grounding by "v1.13's GATE as last issued before the data lock (a Stage C2 re-issue can only downgrade it)" (§4.1); MARGINAL → "shown in a separate band below the profile … computed and printed as descriptive; not counted in any verdict" (§4.2). Its locked scorer prints a MARGINAL part's S-tests against each member of K under `descriptive_marginal_pairs` with no permutation and no bootstrap, and computes **no I-test** for it (`structure()`, `score_aias_6_0_preview.py` at the tag). Programme order for its I-tests: P → C → R → S → Cov → G (§4.5, `ORDER`). I-test precision (synthetic, five predecessors): CONFIRMED with probability 0.821 at n = 40 and 0.903 at n = 55 under no overlap (§6.7).
- **Sentiment (context only; not consumed, §1.4):** v1.20 H2_Sep_Presence FALSIFIED (ρ_w = 0.477, 0.448, 0.501 at t1–t3; `d8efc4e`); v1.21 locked Tue 2026-11-24 (`2b39fc5`), co-mention tone (TONE), judge run from Mon 2026-12-07 06:00 UTC (§13), gate §8.

**Not computed by anyone, to the drafter's knowledge:** G\* against P, C\* and Cov\* taken together; any four-score calibration. **Counted in r0b (read-only, no statistic):** the size of U4 (§5.1), 32 units in 5 categories, from rated flags at published commits (`949be61`, `07d0e6c`); r0's bound U4 ≤ 33 holds.

## 1. Purpose and claims

### 1.1 What AIAS 4.0 will claim (each tied to the verdict that governs it)

- **C1 Four-score profile.** For each of the 112 omnibus brand units, P, C\*, Cov\* and G\* on N3 in the t4 week, side by side, each with its rating rule. Governing: §3.
- **C2 Grounding is a separate reading.** Separable from Presence and Consistency (governing: GB = PASS, which requires HB1 CONFIRMED on t5 and HB4 not FALSIFIED); adds information beyond P, C\* and Cov\* together (governing: H4_G_Joint, §5.2); and its relation to Coverage stated as measured (G3, §5.3). Wording: §6.
- **C3 Combined score.** Whether any combination of the four passes v1.9's constraints extended to four parts (§4). Default: a passing candidate is reported, not adopted (§4.6).
- **C4 Continuity.** AIAS 3.0's score set, its class and its bridge sentence are carried unchanged (W2, W11).
- **C5 Predictive validity: registered, pending.** Grounding's predictive test is registered in v0.43's prospective stage (Appendix A). Its result is not part of AIAS 4.0.

### 1.2 What AIAS 4.0 will not claim

Not stability over months for Grounding (t5 is three weeks after t4; t6's legs of v1.22 are Stage 2). Not predictive or behavioural validity. Not a Grounding typology, phantom-brand signature, structured-data effect or identity-load effect (v1.22's structure studies #44–#48 are reported in Paper B, not here). Not panel-general (N3; G\* search on, the rest search off). No model ranking. Not Sentiment as a released part (§1.4). No level comparison of C\* with AIAS 2.0.

### 1.3 Research questions

- **RQ1 (dissociation).** On N3 in the t4 week, among brands rated on all four scores, is G\* separable from P, C\* and Cov\* taken together?
- **RQ2 (the Coverage pair).** Is G\* separable from Cov\* on the same brands? (No gate governs this pair: v1.13 H6 MARGINAL, not re-tested by v1.22.)
- **RQ3 (calibration).** Does any 0–100 combination of the four both add information to P and keep each part separate, without windfall for one or two mentions?

### 1.4 Which part AIAS 4.0 adds: this text is conditional on GB = PASS

AIAS 4.0 adds **the second part to pass its gate** (roadmap, Nov 12). This pre-registration registers AIAS 4.0 **with Grounding only**, and it locks before t5's first call (Thu 2026-12-03 06:00 UTC), that is, before any answer that GB reads exists (Pablo, Thu 2026-11-26, 7:13 am, via the control chat). The rule, fixed now:

| Grounding's GB (v1.22 Stage 1, ~Sun 12/6) | This pre-registration | AIAS 4.0 | Slot |
|---|---|---|---|
| **PASS** | runs as written (§11) | **Grounding** | about Fri 2026-12-18; fallback Wed 2026-12-30 if the chain slips (§11.5) |
| FAIL, MARGINAL or UNDETERMINED | **never run**: MQ_Gate refuses (§11.2); no release statistic of §4, §5 or §10 is computed, now or later; Appendix A is void; a dated note in `anchor/DEVIATIONS.md` records GB's word, its Stage 1 commit and "not run", within one day of GB's issue | the **next part that passes its own gate, under its own release pre-registration**, written and locked before that release's own analyses exist | Fri 2027-02-19 (held for that part) |

**Why the condition, and why lock before t5.** The calibration's selection (§4.5) reads P, C\* and G\* at t5, and GB itself is computed on t5. A text locked after GB would have seen the t5 wave through GB's legs (HB1, HB2, HB4). Locked before t5's first call, every t5-based input here is blind, as AIAS 3.0's will be, and the condition on GB is fixed before GB can be known. With any GB other than PASS the locked text is simply not used; it is not amended to fit another part.

**If GB is not PASS.** Grounding leaves AIAS 4.0 for now: Grounding UNDETERMINED can still be decided by t6 only through a dated amendment before t6's answers exist (v1.22 §3.5; t6 target 2027-02-12, `f827d9d`); Grounding MARGINAL goes to Pablo under v1.13 §3. The Fri 2027-02-19 slot goes to the next part that passes under its own release pre-registration: Sentiment's redesign (v1.21, locked `2b39fc5`; judge run from Mon 2026-12-07 06:00 UTC, gate §8, date `[OPEN]`) is the candidate in line, and if its gate passes, a separate AIAS 4.0 (Sentiment) release pre-registration carries v1.21 §8's binding pre-check (tone against each other score on the same units, before any calibration). Nothing of Sentiment is registered in this text. Working notes for that case, moved verbatim from r0's Appendix B so that nothing is lost, are kept unlocked in `papers/aias_4_0/SENTIMENT_SWITCH_NOTES.md`; the pre-build keeps both wordings (`papers/aias_4_0/tokens_aias4.py`, `PARTS`; `--part grounding | sentiment`). If no part passes, Claude writes a one-page options memo and Pablo decides.

If both pass, Grounding's gate is issued first (about 12/6, against a Sentiment judge run that starts 12/7), so Grounding is AIAS 4.0 under this text and Sentiment becomes the AIAS 5.0 candidate.

## 2. Units, panel, wave and conventions

- **Units.** The 112 brand units of the five omnibus registries (v0.19 16; v0.20–v0.23 24 each), unchanged; key (substrate, brand) as `v112_unit_table.csv` writes it; v1.13's keys mapped through its `coder_key` (as the Preview, §2 there). No brand added, removed or renamed.
- **Panel.** N3 = Claude Fable 5.2, GPT-6 Astra, Gemini 4 Argon (`v1_13_verdicts.json` `panel_models`, `07d0e6c`; no model dropped from G\*).
- **Wave.** "The t4 week", as AIAS 3.0 §2 (locked): t4 (v0.42) answers and v1.12's Coverage collection on the same models. G\* is read from t4's search-on (S1) category answers (v1.13 §2.1); P, C\*, Cov\* search off. The condition difference is a limitation (§13).
- **ρ_w, floors, permutation, bootstrap, bands.** As AIAS 3.0 §2, locked (v1.12's pooled within-category Spearman, ranks centred on each category's mean rank, function imported unchanged; a category enters with ≥ 5 units; UNDETERMINED below 30 units pooled or 3 categories; 10,000 permutations within category; 10,000 bootstrap resamples, 95% percentile interval, report only; |ρ_w| ≤ 0.30 CONFIRMED, ≥ 0.50 FALSIFIED, MARGINAL between).
- **Seeds.** 404001 (H4_G_Joint), 404002 (H4_G_P_U4), 404003 (H4_G_C_U4), 404004 (H4_G_Cov_U4), 404010 (calibration bootstrap), 404011 (calibration selection bootstrap), 404020 (dissociation bootstrap), 404030–404039 (sensitivities, in §10.1's order), 430052 (Appendix A), 404040 (the synthetic precision note, §5.2). **Checked 2026-11-26:** `git grep -I -w` over all 233 local branches and tags finds 404000–404099 and 430052–430059 only inside raw answer files (`osf/v40/data/v40_raw.jsonl`, `osf/v44/data/v44_raw.jsonl`, `osf/v62/data/…`), never as a seed. **Re-checked at r1 (Sat 2026-11-28):** no number 404000–404099 or 430052–430059 appears outside raw answer files on `aias-5.0-draft` (now at `b1b024a`, with its own pre-build), `origin/aias-3.0-scorer` or `v1.22`.
- **Orientation.** Higher G\* = answers rest more on the brand's own domain (Preview §2). Signs reported; verdicts use |ρ_w| and R_adj.

### 2.1 Rules taken from AIAS 3.0's lock and run (r1; fixed before any AIAS 4.0 reproduction or statistic)

- **R1 Reproduction tolerances (REPRO_RULE_4; choice 5).** *Evidence.* AIAS 3.0's exact reproduction of v1.12 and v1.19 failed on this Mac (3.0 DEVIATIONS Entry 1): the published v1.12 run had treated near-ties about 2×10⁻¹⁴ apart in opposite ways, so no rounding reproduced both; unit-table cells differed by at most 4.440892098500626e-14, re-scored statistics by up to 0.004537810711995299 (v1.12 H4_Reliability) and 0.006004903695790542 (v1.19 H32_SetSampling, split 2); 0.005 failed, 0.01 passed, and the tolerance was chosen after the table was seen. v1.22's gate B-P1 reproduced G\*_t4 for all 112 units with 0 mismatches on this Mac (2026-11-25, v1.22 §9). *Rule, for every reproduction step of this text (MQ_Parity, §3; the S-Q reproduction of G\*, §10.2):* (a) exact: unit keys, rated flags, unit sets, n per set and per category, every label and non-numeric value, coded cells and registries, and the presence of every leaf, row and column; (b) per-unit scores and counts (P, C\*, Cov\*, G\*, o_b, g_b): |published − reproduced| ≤ 10⁻⁹; (c) every re-computed statistic (ρ_w, R², R_adj, reliabilities, interval bounds): |diff| < 0.01, strict, AIAS 3.0's REPRO_RULE. Every value beyond 10⁻⁹ but within (c) is listed in the output with its path and both values. Anything beyond refuses and nothing is written; this rule is not changed after a reproduction is seen. Inputs read rather than recomputed (AIAS 3.0's outputs) must equal the file at its commit byte for byte (SHA-256).
- **R2 Bootstrap intervals and non-finite draws.** *Evidence.* AIAS 3.0's calibration file carries, for each of its eight candidates, `bootstrap.rho_A_P.stepped_up` with `ci95` = null, `n_draws` = 0 and `dropped_nonfinite` = 10,000: a Spearman–Brown step-up applied to a statistic that is not a reliability. *Rule:* (i) a step-up is applied only to a split-half reliability (only if choice 9's split-half alternative is used); no other output carries a stepped-up field; (ii) every interval records `n_draws` (finite) and `dropped_nonfinite`; the percentile interval is computed on the finite draws when at least 9,500 of the 10,000 are finite, and otherwise `ci95` = null with the label "not computable (k of 10,000 draws non-finite)", printed in those words; (iii) an R_adj interval also reports the share of draws at 0 (AIAS 3.0's R_adj interval begins at 0.0; §5.2's synthetic note puts about half the replications at 0); (iv) intervals never enter a verdict.
- **R3 Output fields name the candidate they describe.** *Evidence.* AIAS 3.0's `composite.best` = {`rho_A_P` 0.777806465813068, `candidate` "ADD3 | Cov*_mid | FLOOR"} is the smallest |ρ_w(A, P)| of the eight (3.0 §4.5's NO COMPOSITE field), written beside `selected` = "ADD3 | Cov* | SHRINK" (|ρ_w(A, P)| 0.847) and `best_reliability` 0.961, which is the selected candidate's. *Rule:* no field is named `best`; `composite.selected` = {`candidate`, `rho_A_P`, `criterion`, `n`}, all of the selected candidate (null under NO COMPOSITE); `composite.min_abs_rho_A_P` = {`candidate`, `value`}, labelled "smallest of the eight"; CAL_RHO_AP and W1 print the selected candidate's value under CANDIDATE COMPOSITE and the smallest of the eight under NO COMPOSITE, each with the candidate named; the scorer refuses to write if a sentence names a candidate other than `composite.selected.candidate`.
- **R4 Concurrent jobs (MQ_Concurrent).** *Evidence.* AIAS 3.0 §11.3 ("no heavy Mac job runs beside a locked collection") could be checked only afterwards, from logs, when a report of an overlap with study #76's collection had to be disproved (3.0 DEVIATIONS Entry 2; the process's exit time had not been recorded); 3.0's two release runs wrote their outputs at 8:24:42 and 8:26:49 pm CT. *Rule:* the runs are local, make no network call and take minutes. Before each run the scorer reads the machine's process list and refuses to start while any `acquire_v*.py`, a paid judge run, v1.22's re-audit or another release scorer is running; it writes the patterns checked, the matches (empty or not) and the time to `outputs/` as MQ_Concurrent. A refused run waits for the next gap; nothing else changes. Known windows: t5 from Thu 12/3 06:00 UTC to at most Mon 12/7 05:59:59 UTC (v0.45 §4.6); v1.22's re-audit right after t5's last call, est. Dec 3–5 (v1.22 §6); v1.21's judge run from Mon 12/7 06:00 UTC (v1.21 §13).
- **R5 Floors in sensitivities (choice 6).** *Evidence.* AIAS 3.0's SF at floor 28 turned its three dissociation verdicts UNDETERMINED (n = 25, 3 categories); its file printed the pairwise ρ_w there but R_adj as null. *Rule:* every sensitivity uses the primary's floors (≥ 5 units per category, ≥ 30 units, ≥ 3 categories); below a floor the statistic is still computed and printed (R_adj whenever n − c − 3 ≥ 1), labelled "below the floor, descriptive", with verdict UNDETERMINED; the list of label changes separates "UNDETERMINED by the floor" from a change of band. *Known now from U4's counted shape (32 units as 9 / 5 / 8 / 5 / 5; §5.1):* SC leaves at most 27 units, so every SC row of H4_G_Joint and of the U4 pairs is UNDETERMINED by construction; any sensitivity that removes a unit of v0.20, v0.22 or v0.23 drops that category (5 → 4) and its units.

## 3. The four scores (read, not recomputed, except as parity checks)

| Score | Definition (locked) | Read from |
|---|---|---|
| **P, C\*, Cov\*** (AIAS 3.0's released score set) | as AIAS 3.0 §3, locked: P = `P_comparator`, C\* = `C_star_comparator`, Cov\* = v1.12 §2.4 at its floor (n_b ≥ 14 and ≥ 2 of 3 models; 3.0's `CAL_RULE.selected.rule` "Cov\* (v1.12 section 2.4), floor 14, >= 2 models", 51 of 112 rated); locked coding | `osf/aias_3_0/outputs/aias_3_0_profile.csv` (columns `P`, `C_star`, `Cov_star`, `P_defined`, `C_rated`, `Cov_rated`) at tag `aias-3-0-data-locked`; today at `776099b` (SHA-256 `4dfbc915…77af`), which the tag must leave unchanged |
| **G\*** (G\*_t4) | 100 × own-domain share of the brand's grounded S1 answers; rated iff g_b ≥ 6 and the brand has an own domain D_b (v1.13 §2.4) | `osf/methodology/v1_13/v1_13_verdicts.json` at `07d0e6c`, `units[key].G_star`, `.rated`, `.g`, `.o` (42 rated) |

**Parity (MQ_Parity).** Before any release statistic: G\*_t4 recomputed with v1.13's imported functions from t4's files equals `units[]` for all 112 units (as v1.22's gate B-P1 did on 2026-11-25: 0 mismatches, v1.22 §9), and v1.13's H6 ρ_w (−0.304, n = 33) reproduces from G\*_t4 and Cov\*_N3, both under REPRO_RULE_4 (§2.1 R1: keys, flags and n exact; scores within 10⁻⁹; the statistic within 0.01); AIAS 3.0's profile file equals its SHA-256 at the data-lock tag, and its P, C\*, Cov\* and flags equal `v112_unit_table.csv` at `949be61` under R1. Anything beyond halts and is logged first.

**What "AIAS 3.0's score set" is (decision at r1; choice 3).** AIAS 3.0 released three scores side by side: its calibration found a CANDIDATE COMPOSITE and did not adopt it (3.0 §4.6; `composite.adopted` = false). The score set AIAS 4.0 builds on is therefore P, C\* and Cov\* as in the table, not the candidate `ADD3 | Cov* | SHRINK`: a candidate that was not adopted is not a released score, and Cov\*_shr is a calibration variant, not the released Coverage score. 3.0's candidate re-enters only through 4.0's own grid (Cov\*_shr is the alternative Coverage member, §4.3) and through 3.0's W1 sentence printed beside 4.0's (§6.3).

**Coding (decision at r1; choice 4).** The locked coding stays primary for all four scores, at t4 and at t5; the straight-quote rule (S-Q: U+2019 and U+2018 read as U+0027 before coding, the reading of the two registry names with an apostrophe recorded as a sensitivity in v1.12's and v1.19's DEVIATIONS, with the reproduction tolerance of their Entry 3) is a pre-specified sensitivity (§10.2). Reasons: (1) AIAS 3.0's released set is the locked coding (3.0 §10.2; there S-Q changed no label and moved U3 from 47 to 48), so an S-Q primary set would fail MQ_Parity and break C4's continuity; (2) t5 is coded by the same pinned coder with the locked coding primary (v0.45 §5.1 and DEVIATIONS Entry 2, `47f1748`), and §4.5's selection compares t4 with t5, where mapping one wave only creates differences that are not in the answers (v0.45 Entry 2: H_Gen_Phi 0.2960 with t3 alone mapped, 0.3056 with both); (3) the S-Q values of P, C\* and Cov\* on these units are already published (`776099b`), so making S-Q primary now, after seeing them, would not be blind.

**Why G\*_t4 and not v1.22's pooled G\* (default; choice 8).** Pablo's instruction puts the calibration "on 3.0's score set", one week. G\*_pool (t4 + t5, v1.22 C7) would rate more units but is "a new estimand" and "partly seen" (v1.22 §2, §9); it enters sensitivity SG.

## 4. Calibration of four scores (the N → N+1 step)

### 4.1 Status

A declared calibration, not a hypothesis test (as v1.9 Stage 1 and AIAS 3.0 §4.1). Run once (`score_aias_4_0.py --calibration`), after the lock and after AIAS 3.0's data lock.

### 4.2 Grounding's scale and rating rule (CAL_RULE)

G\* keeps v1.13's definition, scale (0–100) and floor (g_b ≥ 6, D_b recorded). The floor is not re-selected (v1.13 published S-Floor3 and S-Floor10 sensitivities; v1.22 §7). `selected.share_rated_112` = rated / 112 (expected 42/112 from `07d0e6c`; parity confirms).

### 4.3 Candidates (eight; all computed, none dropped)

P and C\* as locked; Cov\* as AIAS 3.0 released it (§3). 2 × 2 × 2 = 8:

- **Low-count rule for Grounding:** FLOOR (G\* as rated) or SHRINK: G\*_shr = w · G\*_u + (1 − w) · Ḡ_c, w = g_b / (g_b + κ), κ = 6 (the floor's own count), G\*_u = 100 · o_b / g_b without the floor, defined for every unit with g_b ≥ 1 and a D_b; Ḡ_c = 100 · Σo / Σg over the category's units with a D_b (no information = the category's average own-site share; G\* has no neutral midpoint, unlike Cov\*'s 50).
- **Coverage input:** Cov\* as AIAS 3.0 released it (FLOOR: v1.12 §2.4, floor 14, ≥ 2 models; §3), or Cov\*_shr, AIAS 3.0's SHRINK variant (3.0 §4.3: w = n_b / (n_b + 14), shrunk toward 50; the Coverage member of 3.0's selected, not adopted, candidate). Cov\*_mid, 3.0's other Coverage statistic, enters only sensitivity SJ.
- **Composite form:** ADD4 (mean of the rated scores among P, C\*, Cov\*, G\*; P always present) or MOD4 (P · Π over C\*, Cov\*, G\* of (0.5 + 0.5 · X/100), factor 0.5 for a part not rated).

### 4.4 Constraints (every candidate must pass all three)

- **K1_4 (separation).** |ρ_w(G\*_cand, P)|, |ρ_w(G\*_cand, C\*)| and |ρ_w(G\*_cand, Cov\*_cand)| each ≤ 0.50 on its pairwise-complete set; AIAS 3.0's K1_3 for the Coverage member as 3.0 defines it.
- **K2_4 (adds information).** |ρ_w(A, P)| ≤ 0.95 over all 112 units.
- **K3_4 (no windfall).** mean A over units with 1–2 N3 S0 recall mentions − mean A over units with none ≤ [the same difference in P] + 5 points.

### 4.5 Selection (CAL_COMPOSITE_SENTENCE, CAL_RHO_AP)

**Default: partial retest reliability.** Grounding, Presence and Consistency are re-measured at t5 (v1.22 G\*_t5; v0.45 P_S0,t5 and C\*_S0,t5); Coverage is not (t5 carries "no Coverage block", `f827d9d`). For each candidate, A_t5† is computed with P, C\*, G\* at t5 and Cov\* held at its t4 value; the criterion is ρ_w(A_t4, A_t5†) over the 112 units (bootstrap seed 404011, report only). Because Cov\* is held, the criterion overstates reliability for candidates that weight Coverage more; this is stated beside the table. Ties: a candidate whose criterion is ≥ the best criterion − 0.01 is tied (inclusive, as AIAS 3.0's scorer note N6); among tied candidates the simpler wins in this order: FLOOR over SHRINK (Grounding), released Cov\* over Cov\*_shr, ADD4 over MOD4. A candidate whose criterion is not finite cannot be selected. (Alternative, choice 9: AIAS 3.0's split-half over situation halves, with its Spearman–Brown step-up.) This text locks before t5's first call, so the t5 values the selection reads are unseen at the lock (§1.4).

- No candidate passes → **NO COMPOSITE**; four scores side by side; the smallest |ρ_w(A, P)| printed with its candidate (`composite.min_abs_rho_A_P`, §2.1 R3).
- One or more pass → **CANDIDATE COMPOSITE**, reported with its table and with the selected candidate's own |ρ_w(A, P)| and criterion in `composite.selected` (§2.1 R3); **not adopted** (§4.6).

The 8-row table is written to `osf/aias_4_0/outputs/aias_4_0_calibration.json` and printed in the paper whatever the outcome.

### 4.6 Why a passing candidate is not adopted in 4.0 (default; choice 7)

Coverage has no second wave (AIAS 3.0 §7), so no candidate that contains it can be confirmed on re-measured data; v1.9 adopted nothing without a blind confirmation wave. A passing candidate is published as a candidate, named, "not adopted until a wave that re-measures every part confirms it". AIAS 3.0 applied the same default to its own candidate (`not_adopted_reason`: "section 4.6 default (section 17 choice 2): not adopted in 3.0").

## 5. Four scores on the same brands (dissociation)

### 5.1 Unit sets

- **U4 (complete-profile set):** units with P defined and C\*, Cov\*, G\* rated. **Bound (locked):** U4 ⊆ the 33 units rated on both G\* and Cov\* (v1.13 H6 set, `07d0e6c`), of which three categories hold exactly 5 (v0.20, v0.22, v0.23). Any of those units not rated on C\* removes its category from every U4 statistic. **U4 may therefore fall below the floor (30 units, 3 categories), making H4_G_Joint UNDETERMINED by construction** (class U, §6.2). **Counted read-only in r0b (a count of units and categories; no statistic; score columns read only for whether a value is defined):** joining `v112_unit_table.csv` at `949be61` (`rated` = 1 for Cov\*, `C_star_comparator` defined for C\*, `P_comparator` defined for P) with `v1_13_verdicts.json` `units[].rated` at `07d0e6c` (keys through `brand_domains_v1_13.csv` `coder_key` at `07d0e6c`; 112 keys matched 1:1), **U4 = 32 units in 5 categories: v0.19 9, v0.20 5, v0.21 8, v0.22 5, v0.23 5**. The join reproduces the H6 set (33; 10 / 5 / 8 / 5 / 5) and U3's expected n (47; `legs.H2_Sep_Consistency.n`); the one H6 unit not in U4 is v0.19 Grado (C\* not rated). U4 therefore meets the floor today with no margin in three categories (each exactly 5, the category minimum). The release reads P, C\*, Cov\* from AIAS 3.0's data lock, which MQ_Parity (§3) requires to equal these files; the run reports the actual n of U4 (as AIAS 3.0 does for U3), and a count other than 32 is logged in `anchor/DEVIATIONS.md` before any statistic.
- **Pairwise sets:** each pair's complete set.

### 5.2 H4_G_Joint — PRIMARY (the release's own test)

**Statement.** Grounding adds information beyond Presence, Consistency and Coverage taken together.

**Statistic (the Preview's I-test form, §6.3 there, with j = 3).** On U4: within each category with ≥ 5 units in U4, ranks of G\*, P, C\*, Cov\* recomputed within U4 and centred on the category's mean rank; c = categories entering, n = units entering. G\*'s centred ranks regressed by least squares on those of P, C\* and Cov\* (no intercept). R² = 1 − SSR/SST; **R²_adj = 1 − (1 − R²) · (n − c) / (n − c − 3)**; **R_adj = √max(0, R²_adj)**. One-sided permutation p on R² (G\* ranks permuted within category; 10,000 draws; seed 404001), reported.

**Verdict.** CONFIRMED iff R_adj ≤ 0.30; FALSIFIED iff R_adj ≥ 0.50; MARGINAL otherwise; UNDETERMINED below the floor. (`joint.statistic`, `joint.n` = DIS_JOINT, DIS_N.)

**Why the Preview does not supply this test.** The Preview's own I-test of G\* would regress it on every included part before it in its order P → C → R → S → Cov → G, but the Preview includes Grounding only if v1.13's gate passes, which it did not (MARGINAL; the Preview reads v1.13's gate, not v1.22's GB). Its locked scorer therefore prints G\*'s pairs as descriptive rows and computes no I-test for G\* (§0.2). H4_G_Joint is the release's own test, in the Preview's form, on the released set {P, C\*, Cov\*} (Ranking is reported within Presence; Sentiment is not released).

**Precision (synthetic only; choice 10).** `prereg/precision_aias_4_0.json`, written at r1 by `prereg/precision_aias_4_0.py` (AIAS 3.0's copy of the Preview's generator, method unchanged; j = 3; categories of U4's counted shape 9 / 5 / 8 / 5 / 5 for n = 32, H6's 10 / 5 / 8 / 5 / 5 for n = 33 and a declared 8 / 5 / 7 / 5 / 5 for n = 30; 4,000 replications per cell; seed 404040; no program data beyond these category sizes; a second run reproduced the file byte for byte). With no true overlap and the bands 0.30 / 0.50: **CONFIRMED with probability 0.766 at n = 32** (0.775 at n = 30, 0.755 at n = 33), MARGINAL 0.191 and FALSIFIED 0.043; R_adj = 0 in 0.504 of the replications. With true R² = 0.09 at n = 32: CONFIRMED 0.569, FALSIFIED 0.1245. AIAS 3.0's note (j = 2, n = 47) gave CONFIRMED 0.945 with no overlap. At U4's size, then, H4_G_Joint returns MARGINAL or FALSIFIED by chance in about one case in four with no true overlap; this is stated now so that the class (§6.2) is read with it, and the note is printed beside the test.

### 5.3 Pairwise rows on U4

- **H4_G_Cov_U4 — SECONDARY, class-bearing (G3):** ρ_w(G\*, Cov\*) on U4; seed 404004; bands of §2. No gate governs this pair (v1.13 H6 MARGINAL at −0.304, n = 33; not re-tested by v1.22), so its reading enters the class (§6.2). v1.13's H6 value is printed beside it. If U4 equals H6's set, the value equals H6's (parity) and is carried; by r0b's count it does not (U4 = 32, H6's set 33 less v0.19 Grado), so the row is computed on U4.
- **H4_G_P_U4, H4_G_C_U4 — SECONDARY, never set the class alone:** ρ_w(G\*, P) and ρ_w(G\*, C\*) on U4; seeds 404002, 404003. Governed by GB (HB1 on t5 against both Presence legs; HB4 against Consistency).

### 5.4 The Preview's rows for Grounding (G4; read as issued)

If the Preview's outputs exist at the release's data lock (Preview data lock the day v1.14 Stage 2 exists, expected about Fri 2026-12-04 to Sat 12/5, Pablo, Thu 2026-11-26, 7:13 am, via the control chat; public about Thu 2026-12-10, as soon as it is ready, Pablo, Thu 2026-11-26, 7:39 am; r0 had Fri 12/11 from AIAS 3.0 STILL_NEEDS at `6f27101`), AIAS 4.0 reads from `osf/aias_6_0_preview/outputs/results_aias_6_0_preview.json` the rows `descriptive_marginal_pairs` that involve G (G against each member of the Preview's K) and prints them beside §5.2–5.3 (DIS_PREVIEW_SENTENCE), labelled "descriptive in the Preview". They enter the class only by the rule of §6.2 (a row at |ρ| ≥ 0.50 against P, C\* or Cov\*). If they do not exist at the data lock, the release proceeds without them and adds them by dated addendum before the paper lock (§11.4). **Checked at r1** (the Preview's pre-registration at tag `aias-6-0-preview-prereg-r1`, §4.1 and §4.4): the Preview reads Grounding by "v1.13's GATE as last issued before the data lock"; GB is v1.22's completion rule, not v1.13's GATE, and §4.4's list of later verdicts that move a component (v1.14's final gate, a v1.13 Stage C2 re-issue, Sentiment Paper B's validation verdict, a NOT RUN component's first score) does not name it. By its locked text the Preview therefore keeps Grounding in its descriptive band, and with the chained dates its data lock (~12/4–12/5) also precedes GB (~12/6). If the Preview's own record nonetheless moves Grounding into K by an addendum, AIAS 4.0 reads the Preview's G\* I-test and status as G4 instead of the descriptive rows (as AIAS 3.0 §5.4 reads Coverage's), with NOT DISTINCT counted as class C and PARTLY DISTINCT as class B in §6.2.

### 5.5 AIAS 3.0's class (G5)

AIAS 4.0 carries AIAS 3.0's class and headline as published (W11). At r1, 3.0's runs give class A with G3 not issued (`776099b`); if a Preview row moves 3.0's class by its own addendum before 4.0's data lock, 4.0 carries the updated class; a move after 4.0's data lock enters 4.0 by dated addendum, only before 4.0's paper lock. If AIAS 3.0 is class C (drafting paused), AIAS 4.0's data lock waits for the pre-registrant's decision on 3.0; nothing in §4–§5 is computed with a Coverage score 3.0 did not release.

## 6. Outcome-contingent wording (locked before the release's analyses)

### 6.1 Governing verdicts

- **G1 Grounding's gate:** GB = PASS (v1.22 Stage 1), the condition under which this text runs at all (§1.4); its word, statistics and Stage 1 commit are read by MQ_Gate at run time and written to the outputs, not into this text (GB does not exist at the lock). Governs pairwise separability from P and C\*. Every Grounding sentence carries W10.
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

- **W1 Composite sentence.** NO COMPOSITE: "No combination of the four scores both adds information to Presence and keeps each part separate, so AIAS 4.0 reports four scores side by side." CANDIDATE COMPOSITE: "One combined score ([candidate]) passed the calibration's constraints on one week of answers; it is reported as a candidate and is not adopted until a wave that re-measures every part confirms it." The |ρ_w(A, P)| printed against 0.95 and AIAS 2.0's 0.969 is the selected candidate's under CANDIDATE COMPOSITE and the smallest of the eight under NO COMPOSITE, each with its candidate named (§2.1 R3); AIAS 3.0's own W1 sentence is printed beside it verbatim.
- **W2 Bridge sentence.** AIAS 3.0's W2, verbatim as 3.0 publishes it.
- **W4 Predictive validity (PRED_SENTENCE).** "Grounding's predictive test, against the later change in US search interest, is registered in the programme's prospective predictive-validity study (v0.43, amendment deposited [PRED_AMENDMENT_DATE]); its result is due no earlier than 12 March 2027 and is not part of this release." (Date: v0.43 §4.5 first pull Wed 2027-03-10, three pulls ≥ 24 h apart, `8c96d9c`.)
- **W5 Coding sensitivity (APOS_SENTENCE).** From §10.2, as AIAS 3.0 W5 (locked).
- **W6 Grounding over time (PART_RETEST_SENTENCE).** HB2's verdict, ρ and n (t4 → t5, three weeks), with HB3's; "stability over months is tested when t6 exists (Paper B, Stage 2)".
- **W7 Status words.** Grounding is a "released component"; never "validated".
- **W8** No unregistered statistic in a confirmatory sentence (AIAS 2.0 outline R7). **W9** Sensitivities and descriptives never change the class.
- **W10 Conditional label.** Every Grounding sentence that states separability carries "Grounding's first gate was MARGINAL (Presence between the bands; reliability not computable) and was completed on a second wave of answers by a rule fixed in advance" (v1.22 §1, §3.5).
- **W11 Coverage (COV_CLASS_SENTENCE).** AIAS 3.0's headline, verbatim, with its class.

## 7. Grounding over time

Carried from v1.22 (HB2 = v0.45's Grounding leg; HB3 = Paper A's H3 on t5). Not re-tested. t6's legs (HB45) are v1.22 Stage 2 (t6 target 2027-02-12) and not part of AIAS 4.0.

## 8. Predictive validity: the Grounding leg, registered now, result pending

Under v0.43 §2.6 (tag `v0.43-prereg-r1`, `8c96d9c`; "A component that failed its Paper A separability gate is not added"): Grounding's Paper A gate was MARGINAL, not failed, and GB = PASS completes it, so it may be added. The amendment is Appendix A, deposited to `v43/prereg/` with this lock (before GB exists); it **applies only if GB = PASS and is void otherwise**, by a dated note deposited beside it within one day of GB's issue (GB's word and Stage 1 commit). Minimum n 30 (v0.43's floor for its rated-only tests; G\* rates 42 of 112). Result not before Fri 2027-03-12; reported in v0.43's Stage 2 report and the first AIAS release after it `[OPEN: AIAS 5.0 by date]`, never added to 4.0 after its paper lock.

**Sales rank.** Not registered. Amazon sales rank comes only from a licensed source, never from scripted browsing of Amazon (CLAUDE.md, "Amazon data"). The plan of record is one licensed Keepa month in March 2027, which **needs the pre-registrant's separate go** (spend and account); if given, a separate dated v0.43 amendment (hypotheses, outcome, brand-to-product mapping, categories with Amazon listings `[OPEN]`, cost under the $100 rule) is deposited before the Keepa pull.

## 9. Scope and exclusions

Data: the 112 units on N3 in the t4 week (P, C\*, Cov\* search off; G\* search on), t5 values for the selection only (§4.5), the Preview's Grounding rows. Not used: v1.22's structure studies, G\*_pool (except SG), v0.40's search-on arm, Sentiment and Ranking scores, the continuity and four-model panels except as AIAS 3.0 uses them. Units: none excluded; NOT RATED is never imputed; the five defunct automotive brands have no D_b and are never rated on G\* (v1.13 §2.3). COI-flagged units stay in, with sensitivities SA and S-COI.

## 10. Sensitivities, the coding sensitivity S-Q, and descriptives

### 10.1 Sensitivities (reported beside every verdict; never change one; every label change listed)

SA without Denon; S-COI without the six COI-flagged units; SB uncentred ranks; SC leave one category out; SG G\*_pool (v1.22 C7) in place of G\*_t4; SH without Gemini 4 Argon's answers in G\* (v1.13 MQ2 flag; v1.22 S-NoGemini); SI G\* floors 3 and 10 (v1.13 S4); SJ Cov\*_mid (v1.12 S8, `cov_star_mid_S8`; AIAS 3.0's other Coverage statistic, its SE) in place of Cov\*; SK without the three house / portal-domain units (v1.22 S-House). Seeds 404030–404038 in this order. Floors: §2.1 R5 (the primary's floors; every SC row is UNDETERMINED by construction at U4's counted shape).

### 10.2 S-Q (the typographic apostrophe)

As AIAS 3.0 §10.2, locked (locked coding primary, §3; S-Q a pre-specified sensitivity; both waves mapped together; never changes a verdict or the class). **Inputs (checked at r1; file lists, column headers and row counts by condition only):** P, C\* and Cov\* under S-Q are AIAS 3.0's S-Q inputs (`osf/methodology/v1_12/sensitivity/v112_unit_table_SQ.csv` at `779da4c`, the run 3.0's release used, `--sq-ref 779da4c`). For G\*, v0.45's t4 S-Q coded tables (`47f1748`, `osf/v45/sensitivity/t4_SQ/coded/v19_phase_b.csv` … `v23_phase_b.csv`) carry both conditions (column `condition`; `v20_phase_b.csv` has 1,296 S0 and 1,296 S1 rows), so **G\*_t4 under S-Q is computed**: v1.13's imported functions (`named_index` reads coded Phase B rows with `mentioned` = 1) on those tables, t4's raw sources unchanged. The t5 values for §4.5 under S-Q come from v0.45's S-Q wrapper (`quotes_v0_45.py --t5`, v0.45 Entry 2) if its output exists at the run; otherwise the S-Q selection is reported as "not computed". **Reproduction first:** before anything is written, G\*_t4 is recomputed from the primary coded tables and must reproduce `units[]` under REPRO_RULE_4 (§2.1 R1), fixed now rather than after a reproduction is seen (MQ_SQ4). U4 under S-Q is recounted and reported (AIAS 3.0's U3 went from 47 to 48).

### 10.3 Descriptives (no verdicts)

D1 per-unit profile (P, C\*, Cov\*, G\*, rated flags). D2 rated counts per category and the share of U4 among the 112. D3 G\*_t4 against G\*_t5 (from v1.22, carried). D4 joint distribution on U4. D5 the calibration table.

## 11. Order of operations, checks and dates

### 11.1 Before any release statistic

1. r1 (to the pre-registrant about Sun 2026-11-29, morning) → 24 hours → lock and anchor (§0), with Appendix A deposited in the same session, **before Thu 2026-12-03 06:00 UTC** (t5's first call). 2. GB = PASS (v1.22 Stage 1 committed and deposited); with any other GB, stop here for good (§1.4). 3. AIAS 3.0's data lock exists (right after the Preview's data lock, Pablo, Thu 2026-11-26, 7:13 am, via the control chat; AIAS 3.0 §11.4 as locked: "about Sat 2026-12-05 to Sun 12/6"; its release outputs exist since Sat 2026-11-28, `776099b`). 4. `score_aias_4_0.py` written to this text and tested on synthetic data only, before GB (about 12/6), so that the runs can follow 3.0's data lock and GB the same day. A scorer written to r0 exists (`b562f7e`, branch `aias-4.0-scorer`, 25 synthetic tests pass at r1); before GB it is brought to the locked text, R1–R5 of §2.1 included, and re-tested on synthetic data.

### 11.2 Checks (each halts unless stated)

MQ_Lock (tag, anchor, manifest unchanged); MQ_Blind (the tag's date precedes every output under `osf/aias_4_0/outputs/`; else exploratory label, DEVIATIONS entry, Pablo told); **MQ_PreT5** (choice 1; does not halt): the tag's time against t5's first recorded call (v0.45's run log), v0.45's scored commit and v1.22's Stage 1 commit. Tag before t5's first call: the times are written and nothing else. Tag after it: before any release statistic a DEVIATIONS entry records the three times and Pablo is told; then, if the tag precedes both scored commits, every t5-based input (§4.5) is labelled "registered after t5's collection began, before any t5 score existed" and the text runs as written; if the tag follows either, §4.5's t5 selection is replaced by AIAS 3.0's split-half (choice 9's alternative), labelled "registered after t5 was scored; t5 selection replaced (MQ_PreT5)". **MQ_Concurrent** (§2.1 R4; refuses to start, does not alter anything). **MQ_SQ4** (the S-Q reproduction of G\*, §10.2, under REPRO_RULE_4; S-Q refuses, the primary runs); MQ_Inputs (every input read with `git show` at its commit, blob and SHA-256 logged); MQ_Join (112 keys 1:1 across AIAS 3.0's tables and v1.13's `units`); MQ_Parity (§3); **MQ_Gate** (GB read from v1.22's Stage 1 output equals PASS; with FAIL, MARGINAL or UNDETERMINED the run refuses, now and on any later attempt, and nothing of §4, §5 or §10 is computed; the dated note of §1.4 records GB's word, its Stage 1 commit and "not run" in `anchor/DEVIATIONS.md` within one day of GB's issue, with the void note for Appendix A in `v43/prereg/`).

### 11.3 Runs (each once; each refuses to overwrite)

`--calibration` → `outputs/aias_4_0_calibration.json`; `--dissociation` → `outputs/aias_4_0_dissociation.json` (primary, sensitivities and S-Q in one run). Each run checks MQ_Concurrent first (§2.1 R4); one release run at a time; each is expected to take minutes (AIAS 3.0's two runs wrote their outputs about two minutes apart).

### 11.4 Data lock and addenda

Tag `aias-4-0-data-locked` (target right after both AIAS 3.0's data lock and GB = PASS, about Sun 2026-12-06 to Mon 12/7; Pablo, Thu 2026-11-26, 7:13 am, via the control chat): the class (§6.2) computed mechanically and written before any chart or text. Late Preview rows: dated addendum before the paper lock only; both classes kept on record.

### 11.5 Dates (fixed dates cited; the rest derived)

| Date | Step | Source / condition |
|---|---|---|
| Thu 11/26 | r0 committed on `aias-4.0-draft`; r0b the same day | Pablo, 6:54 am, 7:13 am and 7:39 am |
| Thu 11/26, 10:00 am CT | v1.22 locked, draft r3 text (`v1.22-prereg-r1`, `d62c711`; anchor `98a2dbc`) | v1.22 header; `gb.*` keys re-pointed at r1 |
| Fri 11/27, 10:40 am CT | AIAS 3.0 release pre-registration locked (`aias-3-0-prereg-r1`, `2545427`) | lock commit (on Pablo's go of 10:29 am); `r3.*` keys re-pointed at r1 |
| Sat 11/28, 8:22–8:27 pm CT | AIAS 3.0's S-Q run and release runs (`779da4c`, `776099b`): CANDIDATE COMPOSITE, not adopted; H3_Cov_Joint CONFIRMED; class A (G3 not issued) | AIAS 3.0 §11.3 ("planned before Thu 2026-12-03"); 3.0 DEVIATIONS Entries 1–2 |
| Sat 11/28, evening | r1 (this file) | runner |
| Mon 11/30 | v0.40 launch | control chat, 7:39 am, item (a) (was Mon 12/14) |
| **Sun 11/29, morning (at the latest Mon 11/30, morning)** | **r1 reaches Pablo** | control chat, 7:13 am ("by about Mon 11/30"); runner plan |
| **24 h after receipt (from about Mon 11/30); latest safe lock Wed 12/2 evening CT** | **lock** `aias-4-0-prereg-r1` + v0.43 amendment (conditional), OSF ec6wh | control chat, 7:13 am; must precede t5 |
| Thu 12/3 06:00 UTC (= Wed 12/2, midnight CT) | t5's first call (not before) | v0.45 §4.6 at `f827d9d`; v1.22 header at `d62c711` |
| by Mon 12/7 05:59:59 UTC | t5's hard end (no new request; at most 72 h after the first call) | v0.45 §4.6 |
| Dec 3–5 (est.) | v1.22 brand-site re-audit, right after t5's last call | Pablo, 7:11 am |
| ~Fri 12/4 – Sat 12/5 | **Preview data lock**, the day v1.14 Stage 2 exists (if t5's collection ends Thu 12/3) | control chat, 7:13 am (was Fri 12/11, AIAS 3.0 STILL_NEEDS `6f27101`) |
| right after it | **AIAS 3.0 data lock** (tag `aias-3-0-data-locked`) | control chat, 7:13 am; AIAS 3.0 §11.4 as locked: about Sat 12/5 – Sun 12/6 |
| ~Sun 12/6 | **GB issued** (v1.22 Stage 1); not PASS → this text is never run (§1.4) | Pablo, 7:11 am (estimate) |
| ~Sun 12/6 – Mon 12/7 | AIAS 4.0 runs once each; **data lock** `aias-4-0-data-locked`, right after both 3.0's data lock and GB = PASS | control chat, 7:13 am (was ~Sun 12/13) |
| Mon 12/7 06:00 UTC → | v1.21 judge run (paid; one paid job at a time) | v1.21 §13 |
| Tue 12/8 – Sun 12/13 (estimate) | charts, paper (`build_aias4.py --mode final --part grounding`), report, page-by-page pre-flight, alongside AIAS 3.0's | estimate, derived (not a dated decision) |
| ~Thu 12/10 | **Preview public**, as soon as it is ready | control chat, 7:39 am (was Tue 12/15) |
| Mon 12/14 – Thu 12/17 (estimate) | Fable review of the full draft; fixes | milestone rule; estimate, derived |
| ~Tue 12/15 | AIAS 3.0 ships | control chat, 7:39 am (was ~Thu 12/17 at 7:13 am) |
| **~Fri 12/18** | **ship**: OSF `ec6wh/aias_4_0/`, website, GitHub | control chat, 7:39 am (was ~Tue 12/22 at 7:13 am, ~Wed 12/30 at 6:54 am) |
| Wed 12/30 | fallback ship date if the chain slips | Pablo, 6:54 am (r0's target) |
| (not PASS) Fri 2027-02-19 | AIAS 4.0 on the next part that passes, under its own release pre-registration (§1.4) | Pablo; from January, pre-registrations to OSF Registries and data/paper to Zenodo; ec6wh read-only from 2027-02-19 (CLAUDE.md, Nov 25) |

**Alternative adopted:** the Preview public about Thu 12/10, AIAS 3.0 about Tue 12/15, AIAS 4.0 about Fri 12/18 (asked of Pablo at 7:13 am; Pablo, Thu 2026-11-26, 7:39 am (control chat): "Ok to (b)"). The 7:13 am aims (Preview Tue 12/15, 3.0 ~Thu 12/17, 4.0 ~Tue 12/22) are superseded.

## 12. Cost

No paid model call, no new collection: $0; the $100 rule is not engaged. v0.43's Stage 2 pulls are v0.43's; the amendment adds no request. A Keepa month (§8) needs its own go.

## 13. Limitations

1. **Two conditions in one profile:** G\* search on, the others search off. 2. **One week for the four-score tests;** Grounding's three-week stability is carried from v1.22; months untested. 3. **Small complete-profile set:** U4 = 32 units in 5 categories by r0b's read-only count (locked bound 33), three categories at exactly the 5-unit minimum; H4_G_Joint may still be UNDETERMINED if AIAS 3.0's data lock differs, and every leave-one-category-out row (SC) is UNDETERMINED by construction (§2.1 R5). 4. **The Coverage pair** has only a MARGINAL locked reading and no gate. 5. **Grounding's first gate was MARGINAL;** its completion rests on one fresh wave on the same models (v1.22 §13 item 2). 6. **Search use and source classes:** Gemini 4 Argon returned sources in 0.178 of its answers; 0.718 of distinct (answer, domain) pairs were other or unresolved (v1.13 MQ2, MQ3). 7. **The t5 OpenAI model is not OpenAI's newest flagship** (v1.22 §13 item 10). 8. **Public inputs:** every pairwise statistic but the U4 rows is published; only the joint test and the calibration are new. 9. **No behavioural validity** (§8). 10. Effect-size bands, no multiplicity correction; R_adj's bands calibrated on synthetic data only: at U4's size the synthetic note gives CONFIRMED 0.766, MARGINAL 0.191 and FALSIFIED 0.043 with no true overlap (§5.2). 11. **AIAS 3.0's class can still move** (G3 not issued at its runs); 4.0 carries it as it stands at 4.0's data lock (§5.5).

## 14. Deviations policy

As AIAS 3.0 §14 (locked): `anchor/DEVIATIONS.md` opens with Entry 0 (ex ante record); after the lock every change is a dated entry; tests, bands, floors, seeds, candidates, constraints, selection rule, class rule and wording rules do not change; an unfavourable class is published with the same prominence as a favourable one; a published correction gets a corrections-log row the same day.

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

**In r0 / r0b (2026-11-26):** this file (with Appendix A; r0's Appendix B moved verbatim to `papers/aias_4_0/SENTIMENT_SWITCH_NOTES.md`, not locked); `osf/aias_4_0/anchor/DEVIATIONS.md` (Entry 0, draft); the pre-build under `papers/aias_4_0/` and `reports/aias4_release_report_content.py`; the U4 count (read-only, §5.1, r0b). **At r1 (Sat 2026-11-28):** `prereg/precision_aias_4_0.py` and `prereg/precision_aias_4_0.json` (choice 10; synthetic only); the pre-build's `gb.*` and `r3.*` source keys re-pointed to `v1.22-prereg-r1` (`d62c711`) and `aias-3-0-prereg-r1` (`2545427`), so no draft source remains (`papers/aias_4_0/sources_aias4.py`; the draft-source guard's test now marks a key as draft for its own duration); `anchor/DEVIATIONS.md` Entry 0 updated. GB's values are **not** written into this text (GB does not exist before the lock; §6.1 G1). **At the lock (before Thu 12/3 06:00 UTC):** lock manifest (this file, the precision note's `.py` and `.json`, the amendment file, `anchor/DEVIATIONS.md`); commit; tag; push; anchor; OSF `ec6wh/aias_4_0/`; Appendix A to `v43/prereg/` as `prereg/AMENDMENT_v0_43_grounding.md` (choice 14), conditional on GB = PASS. **At GB (~12/6):** PASS → the runs (§11); any other word → the dated not-run note (§1.4) and Appendix A's void note. **After the lock:** `osf/aias_4_0/scripts/score_aias_4_0.py` and tests; outputs under `osf/aias_4_0/outputs/` (only if GB = PASS).

## 17. Open items (the pre-registrant's choices are at the top of this file)

**`[OPEN]` items at r1:** GB's outcome and date (~12/6, estimate; it decides whether this text runs at all); U4's size at AIAS 3.0's data lock (32 counted at r0b; §5.1); AIAS 3.0's class at 4.0's data lock (A at its runs, G3 not issued; §5.5); whether v0.45's t5 S-Q output exists for §10.2's S-Q selection; the date of the v1.22 Paper B paper (choice 13); the release that reports the predictive result (AIAS 5.0 by date, §8); Amazon categories for any Keepa amendment (§8); the scorer at `b562f7e` brought to the locked text (§11.1 item 4).

**Resolved at r1:** the tags `v1.22-prereg-r1` and `aias-3-0-prereg-r1` exist (keys re-pointed); the Preview's handling of GB (§5.4); t4's S-Q tables cover S1 (§10.2); the precision note (§5.2); the amendment file name (choice 14); seeds of the parallel `aias-5.0-draft` lane (§2); AIAS 3.0's own dates, now as locked (§11.5).

---

## Appendix A. Draft amendment to v0.43 (§2.6): Grounding in Stage 2

*To be deposited as v0.43's dated amendment with the AIAS 4.0 lock (before t5's first call, Thu 2026-12-03 06:00 UTC, and so before GB exists), well before the first Stage 2 outcome pull (no earlier than Wed 2027-03-10). It changes no locked text of v0.43. **It applies only if v1.22's GB = PASS; with FAIL, MARGINAL or UNDETERMINED it is void**, and a dated note deposited beside it in `v43/prereg/` within one day of GB's issue records GB's word, its Stage 1 commit and "void"; with PASS, the same kind of dated note records GB's word, its Stage 1 commit and date and "in force".*

**Amendment, dated [date of deposit], conditional on GB = PASS: Grounding (v1.13, completed by v1.22) added to Stage 2.** Under §2.6, a component whose Paper A gate did not fail is added: v1.13's gate was MARGINAL (`v1_13_verdicts.json`, `07d0e6c`); if v1.22's rule GB returns PASS, that completes it (Stage 1 commit and date in the dated note above).

- **`H_Pred_Grounding_Confirm` (SECONDARY).** X = G\*_t4 (N3, search on; v1.13 §2.4; `units[].G_star` at `07d0e6c`; rated units only); Y = the change from W(2026-11-07) to W(2027-03-06) (§2.4); Z = {L at W(2026-11-07), P_new at t4} (§2.1); ρ_pw|Z; one-sided permutation p, 10,000 draws, seed 430052; bootstrap intervals as §2.1; verdict rule of §2.1 unchanged, including REVERSED; minimum n 30 units with a defined outcome.
- **Reported beside it (no verdict):** per substrate (§2.8 item 1); G\*_pool in place of G\*_t4; S-Q as §10.2 of the AIAS 4.0 pre-registration.
- **Data.** Stage 2's three outcome pulls as §4.5 fixes them; no request added; no sales-rank outcome added.
- **Effect on the locked text.** None.

---

## Change log

**r0b → r1 (Sat 2026-11-28, evening CT, branch `aias-4.0-draft`; runner lane; not locked).** Sources: the locked records now at their tags (v1.22 `d62c711`; AIAS 3.0 `2545427`), AIAS 3.0's release results (`776099b`) and DEVIATIONS Entries 1–2 (`7db1ec4`), v0.45 at `f827d9d` and Entry 2 (`47f1748`). No hypothesis, band, constraint or r0b seed changed; two definitions were made exact where r0b was ambiguous (SJ, §10.1; the Coverage member of §4.3) and the class rule gained one case r0b had left open (the Preview moving Grounding into K, §5.4); no release statistic was computed.

1. **Status and dates** (header, §0, §11.1, §11.5): r1; sent to Pablo about Sun 11/29 morning, lock 24 h after receipt, still before t5's first call; t5's first call verified as "not before Thu 2026-12-03 06:00 UTC" in v0.45 §4.6 (`f827d9d`) and v1.22's header (`d62c711`); t5's hard end added; v1.22's lock (Thu 11/26 10:00 am CT), 3.0's lock (Fri 11/27 10:40 am CT) and 3.0's runs (Sat 11/28) entered as done; 3.0's data-lock date as its locked §11.4 states it.
2. **Choices for Pablo** moved to the top, dated, each with a default (old §17 choices 1–8 kept as choices 1–2 and 7–13; new choices 3–6 and 14); §17 now lists only open items.
3. **AIAS 3.0 brought in** (§0.1, §0.2, §0 Consumes, §3, §4.3, §4.6, §5.5, §6.3 W1, §13): its results quoted from the output files; **"3.0's score set" decided** as P, C\* and Cov\* as released (Cov\* floor 14, ≥ 2 models; 51 rated), not the unadopted candidate (choice 3); Coverage input of §4.3 and the tie order made exact (released Cov\* or Cov\*_shr; Cov\*_mid to SJ).
4. **Coding decided** (§3, §10.2; choice 4): locked coding primary at t4 and t5, S-Q a sensitivity, with three reasons.
5. **§2.1 added, R1–R5, from 3.0's lock and run:** reproduction tolerances fixed in advance (R1; choice 5); bootstrap intervals with non-finite draws and no step-up outside a reliability (R2); output fields that name the selected candidate, no `best` field (R3); a checkable concurrent-job rule, MQ_Concurrent (R4); sensitivity floors and the SC rows that are UNDETERMINED by construction (R5; choice 6).
6. **MQ_PreT5 made exact** (§11.2; choice 1): three times compared; the default for a slip now distinguishes a lock before and after t5 is scored. MQ_SQ4 added.
7. **Precision note run** (§5.2, §13 item 10; choice 10): `prereg/precision_aias_4_0.py` / `.json`, synthetic only, seed 404040: CONFIRMED 0.766, MARGINAL 0.191, FALSIFIED 0.043 at n = 32 with no true overlap.
8. **Resolved `[OPEN]` items** (§5.4 the Preview does not move Grounding into K on GB by its locked text; §10.2 t4's S-Q tables cover S1, so G\*'s S-Q is computed; §2 seeds re-checked on `aias-5.0-draft`; §16 amendment file name, choice 14).
9. **Pre-build:** `sources_aias4.py` keys `gb.*` and `r3.*` re-pointed to the tags (`r3.data_lock` now reads the locked date wording); its draft-source test adjusted; 23 pre-build tests pass.

**r0 → r0b (Thu 2026-11-26, branch `aias-4.0-draft`; still DRAFT; the version sent to Pablo becomes r1).** Source of every change: Pablo, Thu 2026-11-26, 7:13 am, via the control chat, items (3) and (4) (quoted in §0, "Decisions of record"), replacing the 6:54 am plan under which r1 reached him the day GB returned PASS (~Sun 12/6) and locked ~Mon 12/7.

1. **Lock path** (header, §0 Status / Locks on, §11.1, §11.4, §11.5, §16, §17 choice 1): r1 to Pablo by Mon 2026-11-30 (morning) → 24 h → lock, manifest, commit, tag `aias-4-0-prereg-r1`, anchor, OSF ec6wh, all before t5's first call (Thu 2026-12-03 06:00 UTC = Wed 12/2, midnight CT; latest safe lock Wed 12/2 evening CT). Why: every t5-based input (§4.5's selection; GB's own legs) is then blind. New check MQ_PreT5 (§11.2) for a lock that slips past t5.
2. **Conditional on GB = PASS** (header, §1.4, §6.1 G1, §11.2 MQ_Gate): with FAIL, MARGINAL or UNDETERMINED nothing in this text is ever computed; a dated not-run note goes into `anchor/DEVIATIONS.md` within one day of GB. GB's values are no longer written in at r1 (GB does not exist before the lock).
3. **Switch to Sentiment removed from the lockable text** (§0 Consumes, §0.2, §1.2, §1.4): the Fri 2027-02-19 slot goes to the next part that passes under its own release pre-registration. r0's Appendix B moved verbatim to `papers/aias_4_0/SENTIMENT_SWITCH_NOTES.md` (unlocked); the pre-build's `--part sentiment` wording is kept.
4. **Appendix A** deposited with the lock, applies only if GB = PASS, void otherwise (dated note in `v43/prereg/`); §8 says the same.
5. **Dates** (§0, §5.4, §11.1, §11.4, §11.5): Preview data lock ~Fri 12/4 – Sat 12/5 (the day v1.14 Stage 2 exists; was Fri 12/11); AIAS 3.0 data lock right after it (was Sat 12/12; 3.0 r0 at `1072cdc` not updated); GB ~Sun 12/6 (Pablo, 7:11 am); AIAS 4.0 data lock ~Sun 12/6 – Mon 12/7 (was ~Sun 12/13); Preview public Tue 12/15; AIAS 3.0 ships ~Thu 12/17 (was Tue 12/22); AIAS 4.0 ships ~Tue 12/22 (was ~Wed 12/30, kept as fallback); paper and review windows re-derived. The pending alternative (Preview public ~Thu 12/10) is noted, not adopted (superseded by item 9).
6. **U4 counted read-only** (§0.1, §0.2, §5.1, §5.3, §13 item 3): 32 units in 5 categories (9 / 5 / 8 / 5 / 5), from rated flags at published commits `949be61` and `07d0e6c`; no statistic. H4_G_Cov_U4 is therefore computed on U4, not carried from H6.
7. **Precision note** (§5.2, §17 choice 5): described (synthetic only, j = 3, U4's counted shape and n = 30, 33); not run.
8. **Draft keys** (header, §16): re-pointed at r1 to `v1.22-prereg-r1` and `aias-3-0-prereg-r1` only if those tags exist; neither existed at r0b (Thu 2026-11-26 07:42 CT).
9. **Dates of 7:39 am** (header, §0 Decisions of record and Status, §0.2, §1.4, §5.4, §11.5, §17; Pablo, Thu 2026-11-26, 7:39 am (control chat): "Ok to (b)"): alternative (b) adopted: Preview public ~Thu 12/10 (was Tue 12/15); AIAS 3.0 ships ~Tue 12/15 (was ~Thu 12/17); AIAS 4.0 ships ~Fri 12/18 (was ~Tue 12/22), each right after the previous one's data lock; fallback Wed 12/30 if the chain slips, then the Fri 2027-02-19 slot if GB is not PASS; (a) v0.40's launch Mon 11/30 (was Mon 12/14). Paper window Tue 12/8 – Sun 12/13 and Fable review Mon 12/14 – Thu 12/17 re-derived as estimates. Lock path unchanged.
