# AIAS v1.25: what Grounding Paper B and Coverage #35 leave open on archived data, and one test for it (structured-data stability, pass 1 to pass 3)

AIAS™ Measurement Program, Third System™. **Status: LOCKED (r1; draft r0 text), Thu 2026-12-03, about 9:15 am CT, at tag `v1.25-prereg-r1`; the text of draft r0 (commit `9611f64`), unchanged in substance (§11, lock entry). Lock manifest `prereg/LOCK_MANIFEST_v1_25.sha256`; lock record `anchor/DEVIATIONS.md` Entry 1.** The lineage below is r0's text, kept as written. **Pre-registration DRAFT r0, Thu 2026-12-03, about 8:30 to 9:30 am CT, written by lane 9 of the AIAS runner; it is not locked, tagged, deposited or sent.** Branch `gb-remaining-prereg` (from `v1.22-prereg-r1`, commit `d62c711`). Archived-data re-analysis: under the program rule it locks as soon as the coordinator tags it, pushes it and the control chat anchors it on OSF. Nothing in §3 is scored before that. No paid call was made for this draft and none is planned.

---

## For Pablo: what this is, in plain words

Six study-list items were checked against the locked plans. Five (#44 to #48) already have locked tests in Grounding Paper B (v1.22), which ran its Stage 1 this morning. #35 (Coverage identity load) was tested once in v1.19 and came out UNDETERMINED (26 brands against a floor of 45). No archived data can lift it: only 27 of the 72 two-channel brands have a Coverage score at all, and t₅ asked no Coverage questions. So #35 needs a new Coverage collection; a re-analysis cannot reach the floor.

One piece is left with data and no test: whether the brand-site structured-data score (SDRI) holds between the first audit (Nov 13) and the re-audit run this morning (Dec 3, pass 3). v1.22 uses pass 3 only as a sensitivity. This draft pre-registers that stability test, at no cost.

---

## 0. Status, number and lineage

| Field | Value |
|---|---|
| PHASE_ID | **v1.25 (decided at the lock; "proposed" below is r0's wording).** Checked Thu 2026-12-03 ~8:15 am CT: `v1.20-prereg-r1`, `v1.21-prereg-r1`, `v1.22-prereg-r1` are tags on origin; branches `v1.23-prereg-draft` (Sentiment Paper B #22, r0, Nov 30) and `v1.24-prereg-draft` (Sentiment Paper B #23, r0, Nov 30) exist locally and on origin; no ref matches `v1.25` or higher. OSF `methodology/` was not checked (no OSF call was made). Other lanes drafting today may claim a number; the coordinator re-checks before the tag. |
| PHASE_TYPE | methodology study, re-analysis of archived data only (v1.13 Part II pass 1, v1.22 pass 3); no model call, no fetch, no spend |
| Branch / worktree | `gb-remaining-prereg` / `~/aias/_worktrees/gb-remaining-prereg` |
| Status | **LOCKED (r1; draft r0 text), Thu 2026-12-03, about 9:15 am CT**, tag `v1.25-prereg-r1`; push, OSF deposit and the anchor follow the tag (next row). Nothing is scored. |
| Lock | coordinator: lock manifest, commit, tag `v1.25-prereg-r1`, push; control chat: OSF deposit under `methodology/v1_25/` and `anchor/osf_anchor_v1_25.json`. Then Stage 1 runs once. |

## 1. Coverage map: each study-list item and the locked test that owns it

Read: the locked v1.22 plan (`osf/methodology/v1_22/prereg/PRE_REGISTRATION_v1_22.md` at tag `v1.22-prereg-r1`, commit `d62c711`, §3.1 to §3.7, §6, §9, §15, §19) and the locked v1.19 plan (`osf/methodology/v1_19/prereg/PRE_REGISTRATION_v1_19.md` at tag `v1.19-prereg-r1`, commit `4bc4ce4`, §6) and v1.19's verdict file (`v119_verdicts.json`, branch `v1.19-paper`, key `H35`).

| Item | Locked test (plan, section) | Data | Open here? |
|---|---|---|---|
| #44 Rich vs sparse structured data | **HB44_SDRI** (PRIMARY), **HB44b** (SECONDARY), sensitivities S-SDRI-t5 (pass 3), S-SDRI-kg, site-only; descriptive D44 (v1.22 §3.6) | exists; v1.22 Stage 1 ran Thu 2026-12-03 14:26 to 14:27 UTC (commit `c0b92d2`, branch `v1.22-results`) | no |
| #45 Stability of cited sources t4 → t5 → t6 | **HB2_Retest_t4t5** (PRIMARY, also v0.45's Grounding leg, v1.22 §3.2); **HB45_t5t6**, **HB45_t4t6** (Stage 2, v1.22 §3.6, run once t₆ exists); descriptive D45 | t4, t5 exist; t₆ not collected | no (t₆ part waits for t₆) |
| #46 Phantom brands: grounding signature | **HB46_Phantom_Signature** (PRIMARY), **HB46b** (SECONDARY); D46 (v1.22 §3.6) | exists | no |
| #47 Identity-load moderator (Grounding) | **HB47_IL_Channel** (PRIMARY), **HB47b** (SECONDARY, IL × G\*_pool, floor 45); sensitivities S-AllChannels, S-IL-t1 (v1.22 §3.6) | exists | no |
| #48 Grounding typology / regimes | **HB48_Profile_Replication** (PRIMARY), **HB48b** typology (SECONDARY); D48 (v1.22 §3.6) | exists | no |
| #35 Identity-load moderator (Coverage) | **H35_IL_Coverage** (PRIMARY), **H35_IL_Robust**, **H35_IL_CueType** (v1.19 §6.3 to §6.5); ran once, all three UNDETERMINED (`n` 26; v0.20 6, v0.21 12, v0.22 8; 51 IL-eligible units) | Cov\* exists only at Paper A's single Coverage collection (v1.12); t₅ has no CEP questions | **cannot be re-tested on archived data** (§2) |
| Residue: structured-data re-audit at t₅ (v1.13 §8 "re-audits of structured data at t5/t6"; v1.22 C11 "sensitivity and stability only") | none: pass 3 enters v1.22 only as S-SDRI-t5 and D44; no stability statistic is defined | pass 1 (Nov 13) and pass 3 (Dec 3) exist | **yes: §3 of this draft** |

## 2. #35: the floor of 45 cannot be reached with t4 or t5 data (counts of eligible units only)

v1.19 H35 needs trio units (v0.20, v0.21, v0.22) that are both identity-load eligible (0 < π̂_b < 1 on the S0 Phase B answers, v1.19 D6) and rated on Cov\* by Paper A; floor 45 and at least 5 per trio category. `prereg/eligibility_counts_v1_25.py` (v1.19's scorer and v1.12's scorer imported unchanged from `v1.19-paper`; Paper A's unit table from branch `v1.12`; t₄ from `v0.42-scoring-locked`; t₅ from `v0.45-scored`, `f6827c7`) counts units only; it reads the `rated` flag and computes no IL value, no Cov\* value and no statistic. Output `prereg/eligibility_counts_v1_25.json`:

| IL source | IL-eligible trio units | eligible and Cov\*-rated | per category (v0.20 / v0.21 / v0.22) | reaches 45? |
|---|---|---|---|---|
| t₄ (v1.19's own; reproduces v1.19's 51 and 26) | 51 | 26 | 6 / 12 / 8 | no |
| t₅ alone | 52 | 27 | 7 / 12 / 8 | no |
| t₄ + t₅ pooled | 55 | 27 | 7 / 12 / 8 | no |

**The ceiling comes from the outcome:** Paper A rated 27 of the 72 trio units on Cov\* (7 / 12 / 8), so no IL source can give more than 27. t₅ (v0.45) asked recognition and category questions only (876 records: Phase A S0 336, Phase B S0 270, Phase B S1 270), no Coverage situation questions. Lowering the floor after v1.19's result would be a post-hoc change and is not proposed. **What #35 needs:** a new Coverage collection that rates more two-channel brands (more trio brands reaching v1.12's rating rule, n_b ≥ 14 and at least two panel models naming the brand, or more two-channel categories), under its own pre-registration with a paid-call budget. Nothing in this draft tests #35.

## 3. Hypotheses, tests and verdict rules (structured-data stability)

### 3.1 H_SDRI_Retest (PRIMARY)

- **Statement.** A brand's structured-data score orders brands in the same way 20 days later: pass 1 (2026-11-13, 07:15 to 08:25 UTC, `window_pass1.json`) and pass 3 (2026-12-03, 08:40 to 10:07 UTC, `window_pass3.json`), same protocol, same fetcher (`audit_v1_13.py` imported unchanged by v1.22's `reaudit_pass3_v1_22.py`).
- **Units.** Non-phantom units with SDRI rated at both passes (v1.13 `read_sdri`'s rule: the file's `phantom` column; SDRI not rated when P1 could not be fetched), in categories with at least 5 such units.
- **Statistic.** ρ_w(SDRI_p1, SDRI_p3): within-category average ranks, centred on the category mean rank, Pearson pooled (v1.13 `paired`, `rho_w`, imported unchanged). One-sided permutation p, pass-3 values shuffled within category, 10,000 draws, seed 125001 (v1.13 `perm_p`). Report-only 90% bootstrap interval, 2,000 draws, seed 125004 (v1.13 `bootstrap_ci`).
- **Verdict (in this order).** n < 30 or ρ_w not computable → **UNDETERMINED**; ρ_w < 0.50 → **FALSIFIED**; ρ_w ≥ 0.70 and p < 0.05 → **CONFIRMED**; otherwise **MARGINAL**. (0.70 / 0.50 are the program's stability bars, v0.34 and v0.42.)
- **Prediction.** CONFIRMED. Paper A's AQ4 (pass 2, a home-page re-fetch after 7 days) found 0% change among 77 home pages (as v1.22 §15, C11, reports it).

### 3.2 H_SDRI_Retest_site and H_SDRI_Retest_kg (SECONDARY)

The same statistic and bands on SDRI_site (indicators 1 to 5, the brand's own pages; seed 125002) and on SDRI_kg (indicators 6 to 8, Wikidata and Wikipedia; seed 125003; rated for every unit with an adjudicated row, whether or not P1 was fetched). Prediction: CONFIRMED for both. SDRI_kg can move when Wikidata is edited; SDRI_site when sites change or block the crawler.

### 3.3 D_Change (descriptive, no verdict)

On units present at both passes: per indicator (i1 to i8), the units with a value at both passes and how many flipped; the share of units whose site set (1 to 5) changed (AQ4's form) and whose knowledge-graph set (6 to 8) changed; the P1 outcome transitions (e.g. `ok->blocked`).

### 3.4 Sensitivity (reported beside each verdict; never changes one)

S-COI: each test without Denon and the five agency-tie brands (Chevrolet, BMW, Bentley, Jack Daniel's, Eucerin), matched by the `brand` column; every verdict that differs is listed.

### 3.5 Inputs (pinned)

| Input | Where | SHA-256 |
|---|---|---|
| Pass 1 SDRI | `osf/methodology/v1_13/audit/v1_13_sdri.csv` at `d62c711` (this branch's base) | `28d4681452d4626105a2416ee370a5d8ea18f97a141fca9689296d0b0f2b0cd7` |
| Pass 3 SDRI | `osf/methodology/v1_22/data/reaudit/v1_22_sdri_t5.csv` at commit `c0b92d2` (origin `v1.22-results`), written by `reaudit_pass3_v1_22.py --sdri` in v1_13_sdri.csv's schema | `63304be851b04ae4346722352f2634b0f292e46f4098cff705ef69bc1fbec114` |
| Pass 3 records | `.../v1_22_reaudit_records_pass3.jsonl` at `c0b92d2` (112 lines) | `0f8c0422db3b54f44cd042865dfba22fef24c860e1e98add9351dddafdd1c357` |
| v1.13 scorer (imported) | `osf/methodology/v1_13/scripts/score_v1_13.py` | `fee2e5530030730ca964bb080840db4ca3b66b68b8c1d1ae3bb988dbd17a8641` (= `LOCK_MANIFEST_v1_13.sha256`; checked by the scorer) |

## 4. Exactly-once scoring and guards

`scripts/score_v1_25.py --stage 1 --pass1 … --pass3 …` refuses, before it opens any input, unless tag `v1.25-prereg-r1` is on origin, `anchor/osf_anchor_v1_25.json` names the tag's commit and `outputs/stage1/` is empty; it then checks the v1.13 scorer's hash, scores every test of §3 once and writes `outputs/stage1/v125_verdicts.json` with the inputs' SHA-256. A failed check stops the run; any fix is a dated DEVIATIONS entry first. α = 0.05 per test; no multiplicity correction (program convention); every verdict is reported.

## 5. What was seen before this draft (ex ante record)

- **Seen by everyone:** Paper A's pass-1 SDRI per brand (published; median 37.5, 77 brands rated) and its AQ4 result (0% change among 77 home pages after 7 days).
- **Exists, not opened by this lane:** `v1_22_sdri_t5.csv` (written 2026-12-03 08:26 CT), `postcheck_pass3.json` (2,553 bytes, 04:07 CT) and v1.22's Stage 1 output (08:27 CT), which uses pass-3 SDRI in S-SDRI-t5 (against G\*, not against pass 1). This lane listed file names and sizes and computed SHA-256 of the pass-3 files; it read no pass-3 value. v1.22's locked scorer computes no pass 1 versus pass 3 statistic (its only `sdri_t5` use is S-SDRI-t5, `score_v1_22.py` lines 1090 and 1404).
- **Open for the coordinator before the lock:** whether `postcheck_pass3.json` reports an indicator-change share, and whether anyone compared pass 1 and pass 3 per brand. If so, the affected test is labelled "partly seen" (D_Change) or moved to exploratory (H_SDRI_Retest), and the lock record says which.
- **#35 counts (§2):** computed on Thu 2026-12-03 by this lane; counts of eligible units only.

## 6. Dry run (synthetic only; no real audit file read)

`python3 scripts/score_v1_25.py --dry-run dryrun --draws 10000` (Mac, Thu 2026-12-03; record `dryrun/dry_run_v1_25_r0.json`). Worlds of 112 units (16 / 24 / 24 / 24 / 24), 15% of P1 fetches failing, each indicator kept at pass 3 with the stated probability and otherwise redrawn from an independent brand propensity:

| World | H_SDRI_Retest | H_SDRI_Retest_site | H_SDRI_Retest_kg |
|---|---|---|---|
| stable (0.95) | CONFIRMED (ρ_w 0.945, n 77) | CONFIRMED (0.965, n 77) | CONFIRMED (0.961, n 112) |
| moderate (0.60) | CONFIRMED (0.701, n 82) | CONFIRMED (0.734, n 82) | MARGINAL (0.576, n 112) |
| null (0.0) | FALSIFIED (−0.093, n 74) | FALSIFIED (−0.172, n 74) | FALSIFIED (0.022, n 112) |
| thin (6 / 6 / 6 / 6 / 4 units) | UNDETERMINED (n 17) | UNDETERMINED (n 17) | UNDETERMINED (n 24) |

Unit tests: `scripts/tests/test_score_v1_25.py`, 11 tests (bands at every edge, identical passes give ρ_w = 1, stable and null worlds, the n floor and the 5-unit category rule, unrated and phantom rows, S-COI, seeded one-sided permutation, D_Change by hand, refusal before the lock without opening inputs, refusal of a second run, the v1.13 import hash); all pass.

## 7. Limitations

1. Two snapshots 20 days apart: the test measures short-term stability of a site-and-Wikidata reading, not durability.
2. Static HTML only (no JavaScript), three pages per brand, a US vantage point; bot protection can block one pass and not the other (D_Change reports P1 transitions).
3. SDRI has nine possible values, so ranks carry many ties; ρ_w uses average ranks.
4. Units rated at pass 1 were 77; pass 3's count is not known to this lane.
5. The #35 finding (§2) rests on Paper A's rated set; it says nothing about identity load's effect.

## 8. Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study performs no new brand selection and makes no new fetch: it re-analyses audits of the 112 units of the five omnibus registries (v0.19 to v0.23), and each registry carries its source-phase conflict-of-interest handling forward unchanged. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands: Harman International (audio systems), Samsung SDI (battery cells), and Samsung Display (infotainment), characterized in the source phase as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B). In the audiophile-headphones registry, AKG was substituted with Denon before the v0.19 pre-registration lock because AKG's parent, Harman International, is a Samsung subsidiary. Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. A screen of the 112 registry units, recorded in v0.62 DEVIATIONS Entry 0, Part F (November 11, 2026), found agency work for five registry brands by Cheil Worldwide, a Samsung affiliate, or by Iris, the Cheil-owned agency: Chevrolet (Cheil Worldwide, a spot for GM Korea, 2017), BMW (Iris, consumer PR for BMW Group in the UK, 2018), Bentley (Iris, experiential agency of record for Bentley Motors in the Americas, 2021), Jack Daniel's (Iris, UK digital agency, 2022, later replaced) and Eucerin (Iris with Cheil Brazil, Cheil Chile and Cheil UAE, lead search partners for Beiersdorf's skincare brands in Latin America, Brazil and MENAT, 2024). These are agency relationships; none is ownership. The same screen found two automotive supply relationships beyond the v0.22 record, handled like the v0.22 supply relationships (disclosed, non-competitive, no restriction on registry composition): Samsung Electronics' $16.5 billion contract to supply semiconductors to Tesla (2025 to 2033) and Samsung SDI's seven-year battery supply agreement with Hyundai Motor Co. (2023). Agency accounts change and are not fully public, so this screen is not exhaustive. Denon and the five agency-tie brands stay in every analysis; every verdict is also reported without them (S-COI, §3.4). Samsung Electronics had no role in the design, conduct, analysis or reporting of this work.

(Text carried from the option B overlap draft r1 of Dec 3, which conforms it to the v0.41 declaration text sent to SSRN on Dec 3 and to the locked v0.45 Declarations. Two edits for the voice rule: the two dashes around the supplier list became a colon and a comma, and "agency relationships, not ownership" became "agency relationships; none is ownership". The coordinator conforms the text to the source records before the lock.)

**Funding.** Self-funded; no paid call. **Ethics.** Not applicable; no human subjects; no new web request.

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.

## 9. Files (r0)

`prereg/PRE_REGISTRATION_v1_25.md` (this file, the locked text); `prereg/PRE_REGISTRATION_v1_25_DRAFT_r0.md` (kept unchanged); `prereg/eligibility_counts_v1_25.py` and `prereg/eligibility_counts_v1_25.json` (§2); `scripts/score_v1_25.py`; `scripts/tests/test_score_v1_25.py`; `dryrun/dry_run_v1_25_r0.json`; `anchor/DEVIATIONS.md` (Entry 0). `prereg/LOCK_MANIFEST_v1_25.sha256` (the lock manifest, written last); `anchor/osf_anchor_v1_25.json` (written by the control chat after the tag is pushed and the OSF deposit verified).

## 10. Open choices (for Pablo, with the drafting lane's recommendation)

1. **Lock this test at all?** Recommended: yes, if the coordinator confirms nobody compared pass 1 and pass 3 (§5). It is free, small and gives #44's instrument a reliability figure. Alternative: report D_Change in Paper B as exploratory and lock nothing.
2. **Study number:** v1.25 (recommended, next free) or `v1.22-addendum`. A separate number keeps v1.22's locked plan untouched.
3. **#35:** close it as "UNDETERMINED, needs new Coverage data" in the study list (recommended), and add a new Coverage collection for more two-channel brands to the AIAS 6.0 planning list with its own budget.
4. **Bands:** 0.70 / 0.50 (recommended: the program's stability bars). Alternative: v0.45's retest bands 0.50 / 0.30, which would make CONFIRMED easier for a measure expected to be near-static.

## 11. Change log

- Thu 2026-12-03, about 8:30 to 9:30 am CT: r0 by lane 9 of the AIAS runner. Read only: the v1.22 and v1.19 locked plans, v1.19's verdict file (key `H35`), v1.13's audit protocol (sections 3, 4, 6), file names, sizes and SHA-256 of the pass-3 files. Computed: §2's counts. No model call, no fetch, no tag, no OSF deposit.
- Thu 2026-12-03, about 9:15 am CT: **LOCK (r1)** by lane 10 of the AIAS runner on the coordinator's approval (archived-data re-analysis: locks immediately): this file (`prereg/PRE_REGISTRATION_v1_25.md`) is draft r0's text with a new status line (header), §0's status row, §9's file list and this entry; r0 stays unchanged beside it. Lock manifest `prereg/LOCK_MANIFEST_v1_25.sha256` written last; lock record `anchor/DEVIATIONS.md` Entry 1. No hypothesis, threshold, band, floor, seed, decision rule, scorer or test changed. Then: tag `v1.25-prereg-r1`, push (branch `gb-remaining-prereg`, tag), OSF deposit and `anchor/osf_anchor_v1_25.json` by the control chat.
