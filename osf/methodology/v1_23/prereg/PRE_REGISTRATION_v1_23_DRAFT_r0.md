# AIAS v1.23: Sentiment Paper B, study #22: phantom brands' valence signature, re-analysis of the archived legacy waves t1 to t3 (revision r0, DRAFT)

AIAS™ Measurement Program, Third System™. **Status: r0 DRAFT for the coordinator, Mon 2026-11-30. Nobody has reviewed, locked, tagged or deposited it yet.** Branch `v1.23-prereg-draft` (from `main` @ `c79f4f5`, as the runner's brief asks). Nothing in this draft was computed on valence data. Every number below is copied from a named file or from a count of rows that holds no valence value (§12 declares each one). No model call, no data acquisition and no scoring was done to write it.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

---

## For Pablo: what this is, in plain words (not part of the locked text)

**The question (Full study list #22, "Phantom brands: valence signature", Sentiment Paper B).** The brands the legacy models hardly ever named at t1 (the programme's recall-floor flag, 57 of the 112 omnibus brands) still turn up in some answers. When they do, do the models describe them less warmly than the brands they name all the time? Coverage asked the same of buying situations (v1.19 #34, both tests FALSIFIED) and Grounding asks it of cited sources (v1.22 #46, waiting for t5).

**What it uses.** Only files already in the archive: v1.11's judge replies on the t1, t2 and t3 omnibus answers as v1.20 scored them, v1.19's frozen phantom roster and AIAS 2.0's Presence table. No model call, no spend.

**Why the waves are pooled.** A brand gets a Sentiment score only with at least six judged mentions in a wave (v1.11's floor). Counting mentions only (no valence read), at most 2 flagged brands reach that floor in any single wave, so a per-wave test can't run. Over the three waves together 18 flagged brands do, which clears v1.19's floor of 10. So the score here is a pooled one, labelled as new.

**The catch you need to decide (D1).** Sentiment Paper A's gate FAILED (v1.20, H2 0.5013 at t3), and the redesign v1.21 is confirmed blind on t5 in December. The programme's rule for Paper B studies (v1.13 §8, as v1.19 and v1.22 applied it) is that they're pre-registered only after Paper A passes, or after a MARGINAL with your recorded decision. A FAILED gate isn't covered by that rule, so this study runs only if you say so. The draft gives you three options and has no silent default.

### Decisions for you

| # | Decision | Draft's proposal | Alternatives |
|---|---|---|---|
| D1 | Run Paper B structure studies on the failed measure S? | **No default.** Proposal (a): run now, labelled a description of AI-judged valence S, with no component claim, and keep the result whatever v1.21 returns | (b) hold until v1.21's gate; on PASS, rewrite for TONE pooled t4 + t5; on FAIL, close #22 as Ranking's Paper B rows were closed (Nov 12) · (c) close #22 now |
| D2 | Study id | **v1.23** (next free methodology id; §0) | bundle #22 with #23 (draft v1.24) under one id, as v1.19 and v1.22 bundled their Paper B rows |
| D3 | Phantom definition | **The recall-floor flag of v1.19's frozen roster** (v1.19 D5; v1.22 C8) | v1.6 off-panel persistence (no detector for brands outside the registries; v1.19 §5.1 item 3) |
| D4 | Score | **S_pool**: v1.11's S over the three waves' windows together, floor 6 | per-wave S (cannot reach the floor of 10 flagged units; §2.3) |
| D5 | Lock | 24 hours after you receive the final text, after the coordinator's check; any time, since every input is archived | lock on the coordinator's check alone ("re-analyses lock immediately", roadmap) |

---

## 0. Status, scope and lineage

| Field | Value |
|---|---|
| PHASE_ID | v1.23 (proposed; D2) |
| PHASE_TITLE | Sentiment Paper B, study #22: do recall-floor ("phantom") brands carry a valence signature in AI answers? |
| PHASE_TYPE | methodology study: pre-registered re-analysis of archived, scored judge outputs; no model call; US$0 |
| Study | Full study list #22, "Phantom brands: valence signature" (tab "📋 Full study list", read Mon 2026-11-30; row status "Feb") |
| Data | v1.11's frozen J1 judgements on the omnibus F windows at t1, t2, t3, as scored by v1.20 (successor re-scoring, tag `v1.20-prereg-r1`) |
| Conditionality | D1 (binding): no run before Pablo's recorded decision |
| LABEL | AI-judged valence S, provisional; Sentiment is not an AIAS component (v1.20 H2 FALSIFIED) |

**Id.** On Mon 2026-11-30 `git ls-remote origin` lists no ref matching v1.23 or v1_23, and `git grep` on every local branch finds the strings `v1.23`, `v1_23`, `v1.24`, `v1_24` in no `.md` or `.json` file. The t6 draft takes the provisional id v0.47 (STATUS.md, Mon 11/30, 8:20 am entry). v1.23 is therefore the next free methodology id.

**Lineage.**
- **v1.11** (tag `v1.11-prereg-r1`): AI-judged valence of mention windows; S = mean unit score u = 25·(valence + 2) over a brand's valid windows; rated only with n ≥ 6 valid units (v1.11 §4.4). Its Stage J halted (case B).
- **v1.20** (tag `v1.20-prereg-r1`, successor re-scoring; `osf/methodology/v1_20/outputs/v1_20_verdicts.json`, branch `sentiment-successor` @ `6efbd33`): H1 judge agreement CONFIRMED (ordinal α 0.8735); **H2 separability from Presence FALSIFIED** (ρ_w(S, P) 0.4771 / 0.4477 / 0.5013 at t1 / t2 / t3); H4 stability t1 → t2 CONFIRMED (ρ 0.7345, n 53) and H6 t2 → t3 CONFIRMED (ρ 0.7431, n 52). Values as quoted in v1.21 §0.1.
- **v1.21** (tag `v1.21-prereg-r1`): the last Sentiment redesign (co-mention tone, TONE), confirmed on t5. Its §11 keeps Paper B's human-label study (tag `v1.11-paperB-prereg-r1`) on hold. It doesn't touch #19 to #24.
- **Phantom precedent.** v0.35 (Naive-Phantom × CPC) set the contrast (D1, pooled within-category Cliff's δ) and its residual arm (D2); v1.19 §5.2 to §5.3 applied both to Coverage (#34: both FALSIFIED, Cliff's δ −0.062 and +0.062 after Presence, per the Full study list row 34); v1.22 HB46 applies them to Grounding on pooled waves.

**Programme rule this study sits under.** v1.13 §8 ("What Paper B inherits", locked): Paper B studies are "pre-registered separately, only after PASS (or MARGINAL with Pablo's recorded decision)" (as quoted in v1.22's lineage paragraph). Sentiment Paper A's gate is FAILED, which that rule doesn't reach. Hence D1.

## 1. Question and prediction

**RQ.** Among the omnibus brands that the six legacy models rarely named at t1, those that are named often enough to be rated: are their mention windows judged less warmly than other brands' in the same category?

**Prediction (drafter's, low confidence, written before any valence value was read).** δ < 0: flagged brands are described less warmly. Reason: v1.11 §4.3 scores a non-evaluative window 50 and keeps it, and a brand a model knows less about is more likely to be listed or described plainly. The secondary H22_Evaluative tests this route directly.

## 2. Data and definitions

### 2.1 Inputs (pinned; all archived)

| Input | Path @ ref | git blob | SHA-256 |
|---|---|---|---|
| Unit outcomes (J1, J2 per window) | `osf/methodology/v1_20/outputs/unit_outcomes_v1_20.csv` @ `sentiment-successor` (`6efbd33`) | `91338a46216796d6b2aa05efe1239f5d15de27c6` | `710bcc1bea06c5175928c6f21bddfa1e9f36e6c800cd591ec23e42cb76bb0950` |
| Unit table (channel, answer ids) | `osf/methodology/v1_11/prereg/units_v1_11.csv` @ `sentiment-successor` | `9b2b853068cb3354a99cc0697a40ca2049eefa01` | `1243e8e15e2dc6afc894197de9819d149d934e3883bc9f504e8fdfbbbb9c08b8` (= v1.11 §4.1) |
| Phantom roster | `osf/methodology/v1_19/prereg/phantom_roster_v1_19.csv` @ tag `v1.19-prereg-r1` (`4bc4ce4`) | (recorded at r1) | `9b67e89231f4cab8ef6916a04acb886e8bab723fe71f4b308f9406938cb873cb` |
| Presence | `osf/aias_2_0/aias_2_0_profiles.csv` @ `sentiment-successor` (v1.11's P source; columns `wave, substrate, brand, P, C_star, rated, n_mentions, A_descriptive`) | `d5652ad454c9c9d554c9f2ef658acefd8b6e83af` | `022ef56ecad9ddb60ad9ce0a2129698fd84ee9656630500e30b05f1e4b7e8c6e` |
| Code imported unchanged | `scripts/score_v1_11.py` (blob `5e46e8632044268b5d30a2184600718961caa838`), `scripts/score_v1_20.py` (blob `4b160ae41c1ede6988018789047fa5220928d2ef`) @ `sentiment-successor`; `score_v1_10.pooled_within_rho` as v1.20 imports it | | recorded at r1 |

### 2.2 Units, windows and the phantom flag

- **Units.** The 112 omnibus brand units (v0.19 16, v0.20 24, v0.21 24, v0.22 24, v0.23 24), block F, waves t1, t2, t3. The R block (recognition, v0.23 only) and the E block (eight early categories, no flag) are left out.
- **Windows.** The F rows of the unit outcomes file: 2,781 windows (t1 941, t2 931, t3 909; v1.11 §4.1 U0). All 2,781 have `J1_status = VALID` and `J1_refers = 1` (row count, §12).
- **Phantom flag (D3).** `recall_floor_flag_F = 1` in the frozen roster: mean recall below 1.0 across the six legacy models at t1 (v0.31 archive, v0.35's FLOOR = 1.0). 57 of 112 flagged (v0.19 8, v0.20 14, v0.21 10, v0.22 10 including the five defunct car brands, v0.23 15; v1.19 §5.1). The roster's `substrate` and `brand` keys match all 112 omnibus units of the unit outcomes file (§12).

### 2.3 The score: S_pool (D4)

**S_pool(b)** = mean u over all valid J1 F windows of brand b at t1, t2 and t3 together, u = 25·(valence + 2), each window weight 1, non-evaluative windows scored 50 and kept (v1.11 §4.3, §4.4). **Rated iff n ≥ 6 pooled valid windows.** It is a new estimand (three waves, legacy panel), labelled as such, the way v1.22 labelled G\*_pool.

**Why pooled (from counts only, §12).** Units with at least six F windows: t1 55 (flagged 0), t2 54 (flagged 1), t3 54 (flagged 2); pooled 73 (flagged 18). Per category, pooled: v0.19 8 non-flagged + 3 flagged, v0.20 10 + 4, v0.21 14 + 5, v0.22 14 + 0, v0.23 9 + 6. A per-wave contrast can't reach v1.19's floor of 10 flagged units at any wave; the pooled one clears it, with four categories holding both groups.

**E_pool(b)** (for H22_Evaluative): the share of b's pooled valid windows with `J1_evaluative = 1` (v1.11 §4.3's descriptive E), same rated set.

**P_pool(b)**: the mean of `P` over the waves t1, t2, t3 in the Presence file (336 rows = 112 units × 3 waves; v1.11 §0).

## 3. Hypotheses and decision rules

**Conventions.** Cliff's δ pooled within category as v0.35 D1 and v1.19 §5.2: cross pairs (flagged × non-flagged) inside each category only, pair-count weighted. A category enters with ≥ 5 rated units. Two-sided permutation p = (hits + 1)/(N + 1), flags shuffled within category with counts fixed, 10,000 draws. 95% bootstrap intervals (units resampled within category and flag group, 10,000 draws, seed 123229) are reported and never enter a verdict. Values compared unrounded.

| Tag | Tier | Statistic | Verdict |
|---|---|---|---|
| **H22_Floor_Valence** | PRIMARY | Cliff's δ of S_pool, flagged vs non-flagged, rated units; seed 123221 | \|δ\| ≥ 0.30 and p < 0.05: **CONFIRMED** if δ < 0 (prediction), **CONFIRMED_REVERSED** if δ > 0; \|δ\| < 0.15: **FALSIFIED**; otherwise **MARGINAL**; **UNDETERMINED** with fewer than 10 rated flagged units, fewer than 10 rated non-flagged units, or fewer than 3 categories holding both |
| H22_Floor_BeyondPresence | SECONDARY | the same contrast on within-category rank residuals of S_pool on P_pool (v0.35 D2: OLS of centred within-category ranks over all rated units); seed 123222 | same bands and floors; if it falls in a different band from the primary, both are reported and the primary is labelled "Presence-sensitive" (v1.19 §5.3) |
| H22_Evaluative | SECONDARY | Cliff's δ of E_pool, same units; seed 123223 | same bands; CONFIRMED if δ < 0 (flagged brands are described evaluatively less often) |

**Noise and scope.** H1 of v1.20 was CONFIRMED, so v1.11's noise guard is not triggered. Whatever the verdicts, the paper states that S failed separability from Presence (v1.20 H2) and that the result describes AI-judged valence S at the legacy panel's t1 to t3, with no Sentiment component claim (D1 (a)).

## 4. Sensitivities and descriptives (reported; never change a verdict)

- **SD** without Denon (v0.19), as v1.11 §5.1. **S-COI** without Denon and the five omnibus brands of the agency-work sentence (Chevrolet, BMW, Bentley, Jack Daniel's, Eucerin; v1.21 §10 and v1.22's S-COI).
- **S-J2**: S_pool and E_pool on J2's judgements (J2 judged every F window; v1.11 §4.2).
- **S-Floor3, S-Floor10**: rating floor 3 or 10 pooled windows.
- **S-Wave**: the primary statistic per wave where its floors are met (expected UNDETERMINED at every wave on the counts of §2.3; printed).
- **S-Model**: S_pool with each answering model's windows averaged first, then models averaged (model-balanced, as v1.20's `S_model_balanced`).
- **S-CUT**: without the answers in v1.20's cut list (`cut_list` in `v1_20_verdicts.json`).
- **Descriptives** (no verdict): rated counts per category and flag; per-category δ; ρ_w(mean_recall_t1, S_pool) over rated units (the flag's continuous source, from the roster's `mean_recall_t1`); the five defunct brands' window counts (none is rated, §2.3).

## 5. Checks

| Id | Check | Rule |
|---|---|---|
| Pins | every input of §2.1 matches its blob and SHA-256 | halt |
| Keys | roster and Presence keys match all 112 F units | halt |
| Counts | pooled rated counts equal §2.3's (73; flagged 18) | halt and report (a differing count means a different rating rule from the one this draft states) |
| Tag | the scorer refuses to run unless tag `v1.23-prereg-r1` is on origin and D1's decision is recorded in `anchor/DEVIATIONS.md` Entry 0 | halt |
| Once | the scorer refuses if any v1.23 output exists | halt |

## 6. Order of operations

1. r1 (before the lock, no valence read): scorer `osf/methodology/v1_23/scripts/score_v1_23.py`, unit tests on synthetic fixtures, and a dry run on synthetic worlds shaped like §2.3's counts (null world; built δ of −0.15, −0.30, −0.45), recorded in `dryrun/`, as v1.19 §11 and v1.22's r1 dry run did. If the dry run shows the bands can't detect a built δ of −0.30 at these counts in most worlds, r1 says so before the lock.
2. Lock after D1 and the coordinator's check (D5): lock manifest, commit, tag `v1.23-prereg-r1`, push, OSF `ec6wh` → `methodology/v1_23/prereg/` and `anchor/`.
3. One scoring run; verdicts to `osf/methodology/v1_23/outputs/v1_23_verdicts.json`.

## 7. Exclusions and missing data

Units with fewer than 6 pooled windows are NOT RATED and leave every test (no imputation). A category with fewer than 5 rated units leaves the pooled statistic. Nothing else is excluded; sensitivities are the only other unit sets.

## 8. Limitations

- **The measure failed its gate.** S tracks Presence beyond v1.11's bar at t3 (v1.20 H2). The residual arm addresses this for the contrast; it can't make S a component.
- **Selection.** Only flagged brands that were named at least six times over three waves are rated (18 of 57). They're the flagged brands the models named most, so the result says nothing about the flagged brands never or seldom named.
- **Pooling.** Three waves of one legacy panel are pooled; each brand's windows from the wave where it is named most weigh most. S-Wave and S-Model show how much this matters.
- **One panel, English only, legacy models**, now retiring (CLAUDE.md, "Model panels"). The newest models (t4, t5) are left to v1.21's TONE (D1 (b)).
- **The authors have seen S.** Per-brand S values are in v1.20's deposited outputs and in Sentiment Paper A. No file in the archive relates S to the phantom flag (§12), and this draft read no valence value.

## 9. Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance, at Samsung Electronics America. This study re-analyses answers collected against brand registries fixed in earlier phases and performs no new brand selection; the registries' COI records are carried from the source phases (v1.11 DEVIATIONS Entry 0, including the Denon correction). Sensitivities SD and S-COI are reported beside every verdict.

**Funding.** None. **Ethics.** Not applicable: no human subjects. **Data.** OSF `ec6wh` (DOI 10.17605/OSF.IO/EC6WH).

## Use of AI tools {-}

To be filled at r1 with the programme's current AI-use statement (CLAUDE.md, "AI-use statement and SSRN pacing"), copied verbatim.

## 10. Deviations policy

Any change after the lock is an entry in `anchor/DEVIATIONS.md` (ex ante if before the run), never an edit of the locked text (v1.13's rule).

## 11. Files

`osf/methodology/v1_23/prereg/PRE_REGISTRATION_v1_23_DRAFT_r0.md` (this file). At r1: scorer, tests, dry run, lock manifest; at the lock, `PRE_REGISTRATION_v1_23.md` and `anchor/DEVIATIONS.md` Entry 0 (COI screen, D1's decision, the pre-lock record of §12).

## 12. What was looked at before this draft, and the source of every number

**Read as text:** the Full study list tab (read only); v1.11 §4 (rules), v1.19 §5 to §6, v1.21 §0 to §13, v1.22 §0 to §3.6 (structure studies), v0.65 §0 to §2.1; the key names (no values) of `v1_20_verdicts.json`; Try system book/CLAUDE.md and STATUS.md entries for Nov 29 to 30.

**Counted, with no valence column read (Mon 2026-11-30, by the drafting lane, on the Mac):** from the unit outcomes file, columns `block, wave, category, brand, J1_status, J1_refers, frame` only: F windows per wave, the status and refers counts of §2.2, and windows per (wave, category, brand) and pooled per (category, brand), giving the rated counts of §2.3 joined to the roster's flag. From `units_v1_11.csv`, columns `block, wave, category, frame, channel` only. No `J1_valence`, `J2_valence`, `J1_evaluative` value and no S, E or TONE value was read or computed. No relation of S to the phantom flag exists in any v1.20 output: its verdict file's keys hold no phantom or recall-floor entry.

| Number | Source |
|---|---|
| 2,781 F windows; 941 / 931 / 909 | v1.11 §4.1 U0; equal to the row count above |
| 57 flagged; 8 / 14 / 10 / 10 / 15 | v1.19 §5.1; roster |
| 73 / 18 pooled rated; 55 / 54 / 54 per wave with 0 / 1 / 2 flagged; per-category counts | the row count above |
| v1.20 H1, H2, H4, H6 values | `v1_20_verdicts.json` as quoted in v1.21 §0.1 |
| #34's −0.062 and +0.062 | Full study list row 34 |
| floors 10 / 10 / 3, bands 0.30 / 0.15 | v1.19 §5.2 (v0.35 bands, v0.37 sign split) |
| seeds 123221 to 123229 | new for v1.23; no collision with seeds listed in v1.19, v1.21, v1.22 |
| blobs and SHA-256 of §2.1 | `git rev-parse` and `shasum -a 256` on the Mac, Mon 2026-11-30 |

## 13. Change log

- r0, Mon 2026-11-30: first draft (drafting lane of the programme runner), for the coordinator's check. It hasn't gone to Pablo yet.
