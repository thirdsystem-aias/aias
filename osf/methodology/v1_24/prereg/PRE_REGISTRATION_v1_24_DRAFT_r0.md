# AIAS v1.24: Sentiment Paper B, study #23: identity load as a moderator of AI-judged valence, re-analysis of the archived legacy waves t1 to t3 (revision r0, DRAFT)

AIAS™ Measurement Program, Third System™. **Status: r0 DRAFT for the coordinator, Mon 2026-11-30. Nobody has reviewed, locked, tagged or deposited it yet.** Branch `v1.24-prereg-draft` (from `main` @ `c79f4f5`, as the runner's brief asks). Nothing in this draft was computed on valence data. Every number below is copied from a named file or from a count of rows that holds no valence value (§12 declares each one). No model call, no data acquisition and no scoring was done to write it.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

---

## For Pablo: what this is, in plain words (not part of the locked text)

**The question (Full study list #23, "Identity-load moderator", Sentiment Paper B).** Some brands are named mostly when the models are asked culture questions ("popular right now", "iconic") and others mostly on category questions ("the best", "what experts recommend"). That lean is the programme's identity load. Are culture-led brands described more warmly? v0.37 found identity load doesn't moderate Consistency (a clean null), and Coverage's test (v1.19 #35) was UNDETERMINED because only 26 brands were eligible.

**What it uses.** Only archived files: v1.11's judge replies on the t1 to t3 omnibus answers as v1.20 scored them, v0.37's identity load from t1 (the same six legacy models) and AIAS 2.0's Presence table. No model call, no spend.

**Why the waves are pooled.** Identity load is defined only for the three two-channel categories (skincare, cosmetics, automotive; 72 brands). Counting mentions only (no valence read), 38, 37 and 36 of those brands reach Sentiment's six-mention floor at t1, t2 and t3, under v0.37's floor of 45. Over the three waves together 47 do. So the score here is a pooled one, labelled as new, and 47 is close to the floor: losing three brands to any pin or key problem makes the test UNDETERMINED.

**One built-in trap, handled in advance.** Culture questions may draw warmer language on their own. A brand named mostly on them would then score warmer because of the question mix, whatever its identity. The secondary test H23_ChannelBalanced weighs the two channels equally to take the mix out.

**The catch you need to decide (D1).** Same as #22 (draft v1.23): Sentiment Paper A's gate FAILED (v1.20), and the programme's rule lets Paper B studies go ahead only after a PASS or a MARGINAL with your recorded decision. So this runs only if you say so, and there's no silent default.

### Decisions for you

| # | Decision | Draft's proposal | Alternatives |
|---|---|---|---|
| D1 | Run Paper B structure studies on the failed measure S? | **No default.** Proposal (a): run now, labelled a description of AI-judged valence S, with no component claim | (b) hold until v1.21's gate; on PASS, rewrite for TONE pooled t4 + t5 with v1.19's t4 identity load; on FAIL, close #23 · (c) close #23 now |
| D2 | Study id | **v1.24** (§0) | bundle with #22 (draft v1.23) under one id |
| D3 | Identity-load source | **v0.37's t1 IL-Direct** (same legacy panel as the answers judged) | v1.19's t4 IL_b (newest models; a different panel from the answers), kept as sensitivity S-IL-t4 |
| D4 | Score | **S_pool**: v1.11's S over the three waves' windows together, floor 6 | per-wave S (36 to 38 units, under the floor of 45; §2.3) |
| D5 | Lock | 24 hours after you receive the final text, after the coordinator's check | lock on the coordinator's check alone |

---

## 0. Status, scope and lineage

| Field | Value |
|---|---|
| PHASE_ID | v1.24 (proposed; D2) |
| PHASE_TITLE | Sentiment Paper B, study #23: does identity load moderate AI-judged valence? |
| PHASE_TYPE | methodology study: pre-registered re-analysis of archived, scored judge outputs; no model call; US$0 |
| Study | Full study list #23, "Identity-load moderator" (Sentiment Paper B; tab "📋 Full study list", read Mon 2026-11-30; row status "Feb") |
| Data | v1.11's frozen J1 judgements on the omnibus F windows of the trio v0.20, v0.21, v0.22 at t1, t2, t3, as scored by v1.20 (tag `v1.20-prereg-r1`) |
| Conditionality | D1 (binding): no run before Pablo's recorded decision |
| LABEL | AI-judged valence S, provisional; Sentiment is not an AIAS component (v1.20 H2 FALSIFIED) |

**Id.** On Mon 2026-11-30 `git ls-remote origin` lists no ref matching v1.23, v1.24 or their folder forms, and `git grep` on every local branch finds none of them in any `.md` or `.json` file. v1.23 is proposed for #22 in a parallel draft (branch `v1.23-prereg-draft`); v1.24 is the next id after it. If D2 bundles the two, this draft becomes part of v1.23.

**Lineage.**
- **Identity load.** v1.6 (SSRN 6816340, Increment 2, H_IdentityLoad_Direct: δ = mean R_cult − mean R_cat; CONFIRMED in v0.21 cosmetics, PARTIAL in v0.20 skincare). v0.37 made it per brand: "IL-Direct(b) = R_cult(b) − R_cat(b) … a CONTINUOUS per-brand covariate … Higher IL-Direct = more cultural-channel-led surfacing = higher Identity Load" (`osf/v37/prereg/v0_37_cpc_identity_load_moderator_content.py`, MODERATOR_DEFINITION, as quoted in v1.19 §6.1), valid on the two-channel trio only, with a power floor of n = 45. v0.37's primary test against Consistency φ: FALSIFIED, clean null (ρ = −0.008, p_perm = 0.955, n = 53; `osf/v37/v37_verdicts.json`, as quoted in v0.65 §1).
- **Coverage.** v1.19 #35 (H35_IL_Coverage, v0.37's bands) returned UNDETERMINED: 26 eligible brands against the floor of 45 (Full study list row 35).
- **Grounding.** v1.22 HB47 tests a within-brand channel difference on pooled t4 + t5 (waiting for t5).
- **Sentiment.** v1.11 / v1.20: S, rated at n ≥ 6 valid units; H2 separability from Presence FALSIFIED (ρ_w 0.4771 / 0.4477 / 0.5013 at t1 / t2 / t3); H4 and H6 stability CONFIRMED (0.7345, 0.7431). Values as quoted in v1.21 §0.1. v1.21 (TONE, confirmed on t5) is the last redesign; its §11 keeps Paper B's human-label study on hold.

**Programme rule.** v1.13 §8: Paper B studies are "pre-registered separately, only after PASS (or MARGINAL with Pablo's recorded decision)" (as quoted in v1.22's lineage paragraph). Sentiment Paper A's gate is FAILED. Hence D1.

## 1. Question and prediction

**RQ.** On the two-channel trio, is a brand's identity load (t1, legacy panel) related to how warmly the same panel's answers describe it over t1 to t3, within category?

**Prediction (drafter's, low confidence, written before any valence value was read).** ρ > 0 on the primary (culture-led brands score warmer), carried mostly by question mix; so H23_ChannelBalanced is expected to be weaker than the primary. v0.37's clean null for Consistency is the reason for low confidence in any moderation beyond Presence.

## 2. Data and definitions

### 2.1 Inputs (pinned; all archived)

| Input | Path @ ref | git blob | SHA-256 |
|---|---|---|---|
| Unit outcomes (J1, J2 per window) | `osf/methodology/v1_20/outputs/unit_outcomes_v1_20.csv` @ `sentiment-successor` (`6efbd33`) | `91338a46216796d6b2aa05efe1239f5d15de27c6` | `710bcc1bea06c5175928c6f21bddfa1e9f36e6c800cd591ec23e42cb76bb0950` |
| Unit table (`channel` per window) | `osf/methodology/v1_11/prereg/units_v1_11.csv` @ `sentiment-successor` | `9b2b853068cb3354a99cc0697a40ca2049eefa01` | `1243e8e15e2dc6afc894197de9819d149d934e3883bc9f504e8fdfbbbb9c08b8` (= v1.11 §4.1) |
| Identity load, t1 | `osf/methodology/v1_7/data/v1_7_cpc.csv` @ tag `v1.19-prereg-r1`, read as `score_v0_37.load_il_direct` reads it (with v0.37's hash check) | `b26d87595e53660e5053e10f94e577af11c15c38` | `45009bceb164c545f8ba9cc010d8de0548120d087fa7637e6599d9b1d0ffbb8e` |
| Presence | `osf/aias_2_0/aias_2_0_profiles.csv` @ `sentiment-successor` | `d5652ad454c9c9d554c9f2ef658acefd8b6e83af` | `022ef56ecad9ddb60ad9ce0a2129698fd84ee9656630500e30b05f1e4b7e8c6e` |
| Code imported unchanged | `scripts/score_v1_11.py` (blob `5e46e8632044268b5d30a2184600718961caa838`), `scripts/score_v1_20.py` (blob `4b160ae41c1ede6988018789047fa5220928d2ef`) @ `sentiment-successor`; `score_v0_37.load_il_direct` @ branch `v0.37`; `score_v1_10.pooled_within_rho` as v1.20 imports it | | recorded at r1 |
| Sensitivity S-IL-t4 | v1.19's IL_b (§6.2 of v1.19) computed by v1.19's locked scorer from v0.42's coded t4 rows | | recorded at r1 |

### 2.2 Units and windows

- **Units.** The 72 trio units (v0.20 24, v0.21 24, v0.22 24), block F, waves t1, t2, t3. v0.19 (single-channel) and v0.23 (walled extension) are out, as in v0.37 and v1.19 §6.1.
- **Windows.** The trio's F rows of the unit outcomes file. Every F window has `J1_status = VALID` and `J1_refers = 1` (row count, §12).
- **Channel of a window.** The `channel` field of its row in `units_v1_11.csv`: in each trio category, frames q1 to q3 are `R_cat` and q4 to q6 `R_cult` (§12).
- **IL(b).** v0.37's IL-Direct: `R_cult_total − R_cat_total` from `v1_7_cpc.csv` (72 trio rows). No eligibility filter beyond the trio, as v0.37 reads it; a rated brand has at least six pooled mentions, so it is never a never-named brand.

### 2.3 The score: S_pool (D4)

**S_pool(b)** = mean u over all valid J1 F windows of b at t1, t2 and t3 together, u = 25·(valence + 2), each window weight 1, non-evaluative windows scored 50 and kept (v1.11 §4.3, §4.4). **Rated iff n ≥ 6 pooled valid windows.** A new estimand, labelled as such.

**Why pooled (from counts only, §12).** Trio units with at least six F windows: t1 38, t2 37, t3 36, all under v0.37's floor of 45; pooled 47 (v0.20 14, v0.21 19, v0.22 14).

**S_bal(b)** (for H23_ChannelBalanced) = ½·(mean u over b's pooled `R_cat` windows) + ½·(mean u over its pooled `R_cult` windows); defined iff b has ≥ 3 valid windows in each channel. Equal weight per channel removes the question mix from the score.

**P_pool(b)**: the mean of `P` over t1, t2, t3 in the Presence file.

## 3. Hypotheses and decision rules

**Conventions.** ρ_w = pooled within-category Spearman on ranks centred on each category's mean rank (`score_v1_10.pooled_within_rho`, imported unchanged), computed unrounded. Two-sided permutation p = (hits + 1)/(N + 1), IL's partner permuted within category, 10,000 draws. 95% bootstrap intervals (units resampled within category, 10,000 draws, seed 124239) are reported and never enter a verdict. Bands are v0.37's, with v1.19's sign split.

| Tag | Tier | Statistic | Verdict |
|---|---|---|---|
| **H23_IL_Sentiment** | PRIMARY | ρ_w(IL, S_pool), trio units rated; seed 124231 | \|ρ_w\| ≥ 0.30 and p < 0.05: **CONFIRMED** if ρ_w > 0 (prediction), **CONFIRMED_REVERSED** if ρ_w < 0; \|ρ_w\| < 0.15: **FALSIFIED**; otherwise **MARGINAL**; **UNDETERMINED** below 45 units or with a trio category under 5 units |
| H23_IL_Robust | SECONDARY | partial ρ of IL and S_pool given P_pool on centred within-category ranks; p by permuting IL within category; seed 124232 | v1.19 §6.4's partial bands and cell matrix, unchanged: CONFIRMED \|partial\| ≥ 0.30 and p < 0.05, NULL \|partial\| < 0.15, MIDDLE otherwise; cells "moderation beyond Presence", "moderation carried by Presence", "CLEAN NULL", "null on the raw arm, not clean", MARGINAL |
| H23_ChannelBalanced | SECONDARY (question-mix check) | ρ_w(IL, S_bal), units with S_bal defined; seed 124233 | the primary's bands and sign split; UNDETERMINED below 45 units (expected likely: §8). If the primary is CONFIRMED and this row is FALSIFIED, the primary is labelled "carried by question mix" |

**Scope.** Whatever the verdicts, the paper states that S failed separability from Presence (v1.20 H2) and that the result describes AI-judged valence S on the legacy panel at t1 to t3, with no Sentiment component claim (D1 (a)).

## 4. Sensitivities and descriptives (reported; never change a verdict)

- **S-IL-t4**: v1.19's t4 IL_b (N3, search off; eligibility 0 < π̂ < 1) in place of t1 IL-Direct (D3). Panels differ (identity load from the newest models, valence from the legacy ones); labelled cross-panel.
- **SD** without Denon (no effect on the trio; printed for form). **S-COI** without the trio brands among the five of the agency-work sentence (Chevrolet, BMW, Bentley, Eucerin; Jack Daniel's is v0.23; v1.21 §10 and v1.22's S-COI).
- **S-J2**: S_pool and S_bal on J2's judgements. **SU**: uncentred ranks. **S-Floor3, S-Floor10**: pooled floor 3 or 10.
- **S-Wave**: the primary per wave (expected UNDETERMINED at every wave on §2.3's counts; printed).
- **S-CUT**: without the answers in v1.20's cut list.
- **Descriptives** (no verdict): rated counts per category; IL distribution of rated vs unrated trio units; per-category ρ; mean u by channel per category (the question-mix effect itself, the quantity H23_ChannelBalanced removes).

## 5. Checks

| Id | Check | Rule |
|---|---|---|
| Pins | every input of §2.1 matches its blob and SHA-256; v0.37's IL hash check passes | halt |
| Keys | IL and Presence keys match all 72 trio units; every trio F window has a `channel` of `R_cat` or `R_cult` | halt |
| Counts | pooled rated trio count equals §2.3's (47) | halt and report |
| Tag | the scorer refuses to run unless tag `v1.24-prereg-r1` is on origin and D1's decision is recorded in `anchor/DEVIATIONS.md` Entry 0 | halt |
| Once | the scorer refuses if any v1.24 output exists | halt |

## 6. Order of operations

1. r1 (before the lock, no valence read): scorer `osf/methodology/v1_24/scripts/score_v1_24.py`, unit tests on synthetic fixtures, and a dry run on synthetic worlds with 47 units in 14 / 19 / 14 (null; built ρ of 0.15, 0.30, 0.45; and a pure question-mix world, warmer cultural windows with no brand effect, which must leave H23_ChannelBalanced near 0), recorded in `dryrun/`.
2. Lock after D1 and the coordinator's check (D5): manifest, commit, tag `v1.24-prereg-r1`, push, OSF `ec6wh` → `methodology/v1_24/prereg/` and `anchor/`.
3. One scoring run; verdicts to `osf/methodology/v1_24/outputs/v1_24_verdicts.json`.

## 7. Exclusions and missing data

Units under the pooled floor are NOT RATED and leave every test; S_bal is missing for units without 3 windows in each channel. No imputation. A trio category under 5 units makes a pooled statistic UNDETERMINED.

## 8. Limitations

- **The measure failed its gate** (v1.20 H2). H23_IL_Robust conditions on Presence; it can't make S a component.
- **n sits at the floor.** 47 rated units against 45. S_bal needs 3 windows per channel and will often fall below 45; then the question-mix check is UNDETERMINED and the primary can't be separated from question mix. The dry run states how often.
- **Selection.** Only trio brands named at least six times over three waves are rated (47 of 72).
- **Pooling, one legacy panel, English only.** The t4 and t5 version belongs to D1 (b).
- **The authors have seen S** (v1.20's outputs, Sentiment Paper A) and v0.37's IL values (published). No archived file relates S to identity load (§12), and this draft read no valence value.

## 9. Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance, at Samsung Electronics America. This study re-analyses answers collected against brand registries fixed in earlier phases and performs no new brand selection. The v0.22 automotive registry carries the tier-2/3 supply-chain disclosure of its locked record (Harman International, Samsung SDI, Samsung Display; v0.22 Declarations §COI), carried here unchanged. S-COI is reported beside every verdict.

**Funding.** None. **Ethics.** Not applicable: no human subjects. **Data.** OSF `ec6wh` (DOI 10.17605/OSF.IO/EC6WH).

## Use of AI tools {-}

To be filled at r1 with the programme's current AI-use statement (CLAUDE.md, "AI-use statement and SSRN pacing"), copied verbatim.

## 10. Deviations policy

Any change after the lock is an entry in `anchor/DEVIATIONS.md` (ex ante if before the run), never an edit of the locked text.

## 11. Files

`osf/methodology/v1_24/prereg/PRE_REGISTRATION_v1_24_DRAFT_r0.md` (this file). At r1: scorer, tests, dry run, lock manifest; at the lock, `PRE_REGISTRATION_v1_24.md` and `anchor/DEVIATIONS.md` Entry 0 (COI screen, D1's decision, the pre-lock record of §12).

## 12. What was looked at before this draft, and the source of every number

**Read as text:** the Full study list tab (read only); v1.11 §4; v1.19 §5 to §6; v1.21 §0 to §13; v1.22's structure-study section; v0.65 §0 to §2.1; `score_v0_37.load_il_direct` (code); the key names (no values) of `v1_20_verdicts.json`; the header and first row of `v1_7_cpc.csv`; Try system book/CLAUDE.md and STATUS.md entries for Nov 29 to 30.

**Counted, with no valence column read (Mon 2026-11-30, by the drafting lane, on the Mac):** from the unit outcomes file, columns `block, wave, category, brand, J1_status, J1_refers, frame` only; from `units_v1_11.csv`, columns `block, wave, category, frame, channel` only (t1 trio: q1 to q3 `R_cat`, q4 to q6 `R_cult`); trio keys of `v1_7_cpc.csv` (72 rows). No valence or evaluative value, no S and no IL × S relation was read or computed. No v1.20 output relates S to identity load: its verdict file's keys hold no identity-load entry.

| Number | Source |
|---|---|
| 38 / 37 / 36 per wave; 47 pooled (14 / 19 / 14) | the row count above |
| 72 trio rows | `v1_7_cpc.csv`, trio keys |
| v0.37 −0.008, 0.955, 53; floor 45 | v0.65 §1 and v1.19 §6.1 quoting v0.37 |
| #35's 26 eligible | Full study list row 35 |
| v1.20 H2, H4, H6 values | `v1_20_verdicts.json` as quoted in v1.21 §0.1 |
| bands 0.30 / 0.15, partial matrix | v1.19 §6.3 to §6.4 (v0.37's) |
| seeds 124231 to 124239 | new for v1.24; no collision with v1.19, v1.21, v1.22 or draft v1.23 |
| blobs and SHA-256 of §2.1 | `git rev-parse` and `shasum -a 256` on the Mac, Mon 2026-11-30 |

## 13. Change log

- r0, Mon 2026-11-30: first draft (drafting lane of the programme runner), for the coordinator's check. It hasn't gone to Pablo yet.
