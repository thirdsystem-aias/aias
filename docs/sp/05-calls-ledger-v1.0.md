# Calls ledger, version 1.0 ("Our record")

*Finished draft for Pablo's review · Sun 29 Nov 2026 · branch `sp-drafts-v1` · nothing published*

Built from `claude/calls-ledger-v0-draft.md` (Mon 23 Nov) and `claude/calls-ledger-pass2-r1-draft.md` (Tue 24 Nov), work order v1.2, section 6. The rows come from the two CSVs on the Mac in `~/aias/_worktrees/_runner_tmp/ledger/`, checked unchanged tonight (v0 SHA-256 58a389e2…206af, pass 2 SHA-256 5cd5b28c…364f8), merged by `build_v1_0.py` in the same folder into `calls-ledger-v1.0.csv` on this branch (177 rows, SHA-256 9f5b1898…1b88). Every verdict is copied as written from a verdict file at a named commit, and nothing was inferred or re-scored. Pass 3 (30 Nov) reconciled the CSV with the site's "Every test" list, each row checked against the paper PDF and the verdict file (197 rows, SHA-256 c55f7d7e…e448); see `CHANGES-calls-ledger.md`.

**Gate.** Full gate on the first publication, light gate on later rows (brief 1 on any number). The page goes live after the Preview.

**Marks.** `[OPEN n]` is a question still with Pablo, with its default in the review packet.

---

## Part A. Page text (public)

### Our record `[OPEN 1]`

Before each study collects any data, I write down what I expect to find and the rule that decides whether I was right, and I lock it. This page lists every one of those calls since the program began pre-registering, with the verdict the locked rule gave, misses included.

Each row names the study, the hypothesis, the prediction in one line, the verdict and the date, with links to the paper and to the locked pre-registration. The verdict word is the one the study's own file uses. Over the months the words changed a little, so the page also sorts them into four groups: held, partly held, failed, and no verdict (for tests that couldn't decide, or were descriptive by design) `[OPEN 2]`. A study that was exploratory from the start has no calls, and it's listed apart from the counts.

The counts at the top come from the same files. When a new study is scored, its calls join the page, and a correction to any row goes into the corrections log the day it's made.

[Counts by group, then the table.]

---

## Part B. The internal master

### What it holds

| | Count |
|---|---|
| Studies | 50 (49 with a `*-prereg-r*` tag, plus v0.46, locked under `v0.46-stage1-ipa`) |
| Studies with a verdict file | 40 (two of them held: v0.38 and v0.39) |
| Exploratory by design, no calls | 2 (v1.17, v1.18) |
| Pending: tag found, no verdict file yet | 8 |
| Hypothesis rows | 186 (149 from v0, 16 from pass 2, pass 3: 23 added, 2 removed) |

By the website's existing grouping (the `CLASS` table in the site's `scripts/methodology_data.py`, origin/main bcc78dc), the 186 rows are held 80, no verdict 43, failed 34 and partly held 27. Two v0.17 rows use full sentences that the grouping doesn't hold ("FALSIFIED on panel inadequacy" and "AMBIGUOUS"), so they wait for a call `[OPEN 2]`. Left to public studies only, without v0.38 and v0.39, the counts are held 76, no verdict 42, failed 32 and partly held 27 `[OPEN 6]`.

### How a row is made

1. Tags matching `*-prereg-r*` are grouped by study (revisions r1 to rN under one study). v1.11, v1.11-paperB and the AIAS 6.0 Preview each count as their own study.
2. Every file whose path holds "verdict", plus the pass 2 files named `results_*`, `stage1_*` and `stage_j_*`, is read from origin branches and tags only. `_private`, test fixtures, `analysis/truncation_audit` and `reviews/` are left out.
3. The commit shown is the earliest one holding that exact file content, and the SHA-256 is the hash of the file's bytes.
4. A hypothesis is an entry whose key starts with `H_`, `H` and a digit, or `PRIMARY_`, `SECONDARY_`, `TERTIARY_` or `F` and a digit. One sub-level is kept when the parent has no verdict of its own. Sensitivity, per-brand and gate entries aren't rows.
5. A study with a tag and no verdict file is one "pending" row. Pending means only that no such file exists on origin yet.

### Choices still in the rows

- **v0.28** has two versions of its verdict file. The ledger uses blob 7f26e863 (on 134 refs). The other, 069dd1f4 (on 2 refs), has all three hypotheses NOT_RUN `[OPEN 3]`. H_Disc_Familiarity is read from its `status` (UNDETERMINED), as the paper reports it, not from `point_verdict` (PARTIAL).
- **v1.13** has two versions. The ledger uses the later one, 84a0f2c4 (Nov 22), which adds H7_Struct_Gap: UNDETERMINED. H6_Sep_Coverage is read from `stage_C2` (MARGINAL), as the paper reports it; the file's Stage C1 `verdicts` block still says UNDETERMINED `[OPEN 4]`.
- **v0.25** is read from `osf/v25/v25_verdicts.json` at cc36d7a, which sits on local branches only (v0.36, ssrn-rev-v0.24), not on origin; that is why the origin-only scan missed it.
- **v0.41** H_Horizon_Decay is one row (its phi and pi_hat scores are both MARGINAL). **v1.20** H5_secondary_early is not a row: the paper reports it as a secondary row of H5.
- **v0.17** has only a markdown verdict file, read from its two boxed verdict lines.
- **v0.43** has only its stage 1 file.
- **v1.14** is its stage 1 output. H3 is missing from it, so a check against the pre-registration is still to do.
- **Duplicates.** Three files with identical content sit under two paths each. v1.8's six rows are listed under v1.8.
- **Rows that aren't verdicts in the usual sense:** v0.27 NOT_RUN three times and EXPLORATORY; INACTIVE in v1.12, v1.13 and v1.14; the two-sided labels search-robust (v0.42) and order-sensitive (v0.46 H5); Descriptive only (v0.33 H_Provider_Phantom, which has no verdict field); NO TYPOLOGY (v1.19); NOT TESTED three times (v0.62) `[OPEN 5]`.
- **Held studies.** v0.38 and v0.39 have rows here and stay off the website page `[OPEN 6]`.

### Still to do (no answer from Pablo needed)

1. The one-line prediction for every row, from each locked pre-registration.
2. Links per row to the paper and the locked pre-registration file.
3. A second pass on v0.19, v0.24 and v1.6, which date from May and may store their calls under other file names, for example `osf/v19/scoring_output_v0_19.txt` and the v1.6 retrospective files. (v0.25 was found in pass 3.)
4. Confirm that the v1.16 file is the one deposited at OSF `methodology/v1_16/outputs/`.
5. Rebuild when v0.45, v0.65, v1.11, v1.11-paperB and the Preview are scored.

### What the site page needs

The website already shows a test-by-test ledger: "Every test, and how it came out" on the Methodology page, built by `scripts/methodology_data.py` from the deposited verdict files. At origin/main bcc78dc it holds 33 studies and 159 tests, among them v0.25, v0.46 and v0.62, which this ledger listed as pending or didn't hold. Pass 3 (30 Nov) reconciled the two against the site branch `methodology-every-test` (e7e76de, 34 studies, 171 tests): every site test now has a ledger row with the same verdict word, and every ledger row of a public site study is on the site; the ledger also holds v0.17, v0.63, v1.15 and the held v0.38 and v0.39, which the site doesn't show. The one-source question stays open `[OPEN 7]`. The page itself needs:

- one source file for both views, so the Methodology ledger and "Our record" never disagree;
- columns for study, hypothesis, prediction, verdict as written, group, date, paper link and pre-registration link;
- counts by group at the top, with an "as of" date;
- held studies left out, as the site's held-study check already enforces;
- the site's voice test and fact checks, a Claims Register row for each count, and the full gate on first publication.

---

## Part C. The table, one row per study

Verdicts are copied as written. One v0.17 cell and the v1.19 H35 parts are shortened here, and the CSV holds the full text.


| Study | Status | Hypotheses: verdict as written | Verdict file | First commit | SHA-256 (12) |
|---|---|---|---|---|---|
| v0.17 | scored | H_Regime4_kitchenware: FALSIFIED on panel inadequacy (¬C1; worldwide n = 10 < 12).; H_IdentityLoad_moderator: AMBIGUOUS (joint v0.16/v0.17; full sentence in the CSV) | `osf/v17/v0_17_verdict.md` | 54c83eccd | 1933753d5298 |
| v0.18 | scored | H_Regime4_indie_fragrance: PARTIAL; H_IdentityLoad_moderator: PARTIAL; H_Recognition_Recall_dissociation_generalization: DISSOCIATION_PARTIAL | `osf/v18/data/verdicts/v0_18_verdict.json` | d74d3e922 | 02c6c3bb6471 |
| v0.19 | pending | | | | |
| v0.20 | scored | H_Type2_emergence: PARTIAL; H_Regime4_skincare: FALSIFIED; H_Dissociation_substrate_generalization: GENERALIZED; H_IdentityLoad_moderator: NARROWED | `osf/v20/v20_verdicts.json` | 7555389fa | 338731ab1b5e |
| v0.21 | scored | H_Type2_emergence: EMERGED; H_Regime4_cosmetics: FALSIFIED; H_Dissociation_substrate_generalization: GENERALIZED; H_IdentityLoad_moderator: NARROWED | `osf/v21/v21_verdicts.json` | a785b276b | 5e8c56935d0f |
| v0.22 | scored | H_Phantom_Defunct: FALSIFIED; H_Phantom_Brand_Persistence_heritage: CONFIRMED; H_Regime4_automotive: FALSIFIED; H_Dissoc_substrate_generalization: GENERALIZED; H_IdentityLoad_direct: CONFIRMED; H_SubstrateRecognition_PreScreen: UNIFORM SATURATION | `osf/v22/v22_verdicts.json` | de2223cdd | c9e08c2b1113 |
| v0.23 | scored | H_Regime4: supported; H_RecognitionPrescreen: supported; H_Phantom: not_testable; H_ILDirect: falsified; H_C2_TwoChannel: supported; H_ConglomeratePortfolio: falsified | `osf/v23/v23_verdicts.json` | 28879cd48 | ff1e2c992b31 |
| v0.24 | pending | | | | |
| v0.25 | scored | H_CV_Primary: CONFIRMED; H_CV_Recognition: FALSIFIED; H_CV_Recall: CONFIRMED; H_CV_Phantom: PARTIAL; H_CV_CellOrder: PARTIAL; H_CV_Discriminant_IL: CONFIRMED | `osf/v25/v25_verdicts.json` (local branches only) | cc36d7a99 | e9a34e6c4884 |
| v0.26 | scored | H_PV_Primary: FALSIFIED; H_PV_Pooled: FALSIFIED; H_PV_CellA: FALSIFIED; H_PV_Absent: UNDETERMINED | `osf/v26/v26_verdicts.json` | f89bb13ba | d69e00736ca5 |
| v0.27 | scored | H_CV3_Primary: FALSIFIED; H_CV3_Profound: NOT_RUN; H_CV3_SOM: NOT_RUN; H_CV3_Discriminant: NOT_RUN; H_CV3_Component: EXPLORATORY; H_CV3_Recognition_Null: CONFIRMED | `osf/v27/v0.27_verdicts.json` | 85cab7b1b | d92fb0c53ac2 |
| v0.28 | scored | H_Disc_Familiarity: UNDETERMINED (point estimate PARTIAL); H_Disc_Recognition: CONFIRMED; H_Dissociation: FULL | `osf/v28/v28_verdicts.json` | 65bb5ab77 | f4c6f6fa2cf2 |
| v0.29 | scored | H_CV_Baseline: CONFIRMED | `osf/v29/data/v29_verdicts.json` | 1d7edc8b4 | 73fdc5e076b0 |
| v0.30 | scored | F1_H_CPC_Computable: CONFIRM; F2_H_CPC_LevelConfound: UNDETERMINED; F3_H_CPC_LevelCorrected: UNDETERMINED; F4_H_CPC_SubstrateVariation: CONFIRM | `osf/v30/v30_cpc_verdicts.json` | 6d6b3b296 | 61ac89ab2bff |
| v0.31 | scored | H_CPC_Computable: CONFIRM; H_CPC_CrossCategory: CONFIRM | `osf/v31/v31_cpc_verdicts.json` | ffa604a63 | 1124b70dcdbd |
| v0.32 | scored | PRIMARY_H_ScoreRankStable: CONFIRMED; SECONDARY_H_ScoreMagnitudeStable: FALSIFIED; TERTIARY_H_EmergingInstability: FALSIFIED | `osf/v32/v32_verdicts.json` | e500894dd | d8591fb8f16a |
| v0.33 | scored | H_Provider_Asymmetry: CONFIRMED; H_Provider_Beyond_Presence: CONFIRMED; H_Provider_Ordinal: UNINFORMATIVE (n.s.; N=5 underpowered); H_Provider_Phantom: Descriptive only (no verdict field) | `osf/v33/v33_provider_asymmetry_verdicts.json` | fdceda952 | 9c513273f8c0 |
| v0.34 | scored | H_CPC_Temporal_Stability: CONFIRMED; H_CPC_Drift_Beyond_Presence: MARGINAL; H_Presence_Temporal_Stability: MARGINAL; H_Phantom_Temporal_Persistence: DESCRIPTIVE | `osf/v34/v34_verdicts.json` | 342171d83 | b838b5352f35 |
| v0.35 | scored | H_Phantom_CPC_Signature: CONFIRMED; H_Phantom_Beyond_Presence: UNDETERMINED (control flip); H_Phantom_Cross_Substrate: UNINFORMATIVE (n.s.; underpowered N=4; 4/4 concordant, p=0.125); H_Phantom_t2_Stability: DESCRIPTIVE | `osf/v35/v35_verdicts.json` | 96dfd5360 | 68a219607ca6 |
| v0.36 | scored | H_RegimeInheritance: NOT SUPPORTED; H_RegimeAutonomy: NOT SUPPORTED; H_ResidualStructure: NOT SUPPORTED; H_SaturationDegeneracy: NOT SUPPORTED | `osf/v36/v36_verdicts.json` | 053427dd0 | 3c41f78a70f0 |
| v0.37 | scored | H_IL_Consistency: FALSIFIED; H_IL_Presence_Robustness: partial_NULL; H_IL_Cross_Substrate: DESCRIPTIVE (N=3 substrates; no inferential claim); H_IL_t2_Stability: DESCRIPTIVE (walled; no confirmatory threshold) | `osf/v37/v37_verdicts.json` | 275b51683 | 7f46c853a239 |
| v0.38 | held (not public) | H_Tier: CONFIRMED; H_Default: CONFIRMED; H_LegacySlot: UNDETERMINED | `osf/v38/v38_verdicts.json` | 2df0c029b | d44b4523ce2a |
| v0.39 | held (not public) | H_CEP: CONFIRMED; H_CEPDefault: FALSIFIED; H_Frame: CONFIRMED; H_Search: FALSIFIED | `osf/v39/v39_verdicts.json` | ff9db0dc0 | 777e7c6d7ef2 |
| v0.40 | scored | H_Reinforce: CONFIRMED; H_Amplify: FALSIFIED; H_Afterlife: UNDETERMINED; H_Decay: PARTIAL; H_Flag: CONFIRMED; H_Search: PARTIAL | `osf/v40/v40_verdicts.json` | 139f907b2 | 996614d1fda8 |
| v0.41 | scored | H_Phi_LongHorizon: CONFIRMED; H_Presence_LongHorizon: CONFIRMED; H_Horizon_Decay: MARGINAL (phi MARGINAL; pi_hat MARGINAL); H_Drift_Dissociation: CONFIRMED; H_Phantom_LongPersistence: DESCRIPTIVE | `osf/v41/v41_verdicts.json` | 119a8b900 | 0d3f5dfcf0a9 |
| v0.42 | scored | H_Gen_Presence: CONFIRMED; H_Gen_Phi: MARGINAL; H_Search_Presence: search-robust (two-sided label) | `osf/v42/v42_verdicts.json` | 31c64c646 | b5094ced5013 |
| v0.43 | scored | H_Pred_Consistency: UNDETERMINED; H_Pred_Presence: FALSIFIED; H_Pred_Presence_Momentum: FALSIFIED; H_Pred_Presence_SA: FALSIFIED | `osf/v43/v43_stage1_verdicts.json` | 3ed9e1dd8 | 437d0ea327f3 |
| v0.44 | scored | H_Spread: CONFIRMED; H_Tier: CONFIRMED; H_Separation: CONFIRMED | `osf/v44/v44_verdicts.json` | 306af42 | 65ccc4933bc7 |
| v0.45 | pending | | | | |
| v0.46 | scored | H1: CONFIRMED; H2: CONFIRMED; H3: CONFIRMED; H4: CONFIRMED; H5: order-sensitive (two-sided label) | `osf/v46/data/v46_results.json` | 33e3fbb04 | 2ca4d9af5920 |
| v0.62 | scored | H_Lang_Presence_es/ko/zh: CONFIRMED each; H_Lang_Phi_es: CONFIRMED; H_Lang_Phi_ko: MARGINAL; H_Lang_Phi_zh: MARGINAL; H_Lang_Rank_es/ko/zh: NOT TESTED each | `osf/v62/v62_verdicts.json` | 262464df5 | c6bf66a31c7a |
| v0.63 | scored | H1_SubstrateVerdictStability: CONFIRMED; H4_DisclosedHandlingNeutral: MARGINAL; H2_RegimeAssignmentStability: MARGINAL; H3_PurposiveVsRandom: CONFIRMED | `osf/v63/outputs/v0_63_verdicts.json` | 1bce3fcde | 954e7f2282bd |
| v0.65 | pending | | | | |
| v1.6 | pending | | | | |
| v1.7 | scored | H_CPC_Defined: FALSIFIED; H_CPC_Dissociates: FALSIFIED; H_CPC_PhantomNull: CONFIRM | `osf/methodology/v1_7/v1_7_cpc_verdicts.json` | 66febd0c3 | 2ad30dd2ec04 |
| v1.8 | scored | H_CV_Reproduces: CONFIRMED (/rho/ >= 0.50); H_MeanIndependent: CONFIRMED (/rho/ <= 0.50); H_LowRecallDefined: CONFIRMED (full recovery; 100% phi-defined among >=1-surfacing AND phi-defined strictly contains CV-CPC_raw-defined AND non-empty low-recall gain); H_GradedRecognition: FORWARD-SPEC (frozen data not re-scorable); H_PositionalDissociation: CONFIRMED (non-redundant + discordants exist); H_PhantomSignature: NULL | `osf/methodology/v1_8/v1_8_verdicts.json` | 85d220268 | a280385f1868 |
| v1.9 | scored | H_Presence_Score_Reliability: CONFIRMED; H_Dissociation_t3: CONFIRMED; H_Consistency_Reliability: CONFIRMED; H_NoComposite_t3: DESCRIPTIVE | `osf/methodology/v1_9/v1_9_verdicts.json` | ae3881407 | 3d838f92821a |
| v1.10 | scored | H1_Sep_Presence: MARGINAL; H2_Sep_Consistency: CONFIRMED; H3_Rank_Stability: CONFIRMED; H4_Sep_Presence_Early: FALSIFIED; H5_Rank_LongHorizon: CONFIRMED; H6_Early_Stability: CONFIRMED | `osf/methodology/v1_10/outputs/v1_10_verdicts.json` | 7b7377a8e | d4250ba79a6a |
| v1.11 | pending | | | | |
| v1.11-paperB | pending | | | | |
| v1.12 | scored | H1_Sep_Presence: CONFIRMED; H2_Sep_Consistency: CONFIRMED; H3_Sep_NamingRate: CONFIRMED; H4_Reliability: CONFIRMED; H5_Sep_Ranking: CONFIRMED; H6_Sep_Sentiment: INACTIVE; H7_Sep_Presence_Legacy: CONFIRMED; H8_Panel_Replication: CONFIRMED | `osf/methodology/v1_12/v112_verdicts.json` | 949be61e0 | 0c70bde10c7c |
| v1.13 | scored | H1_Sep_Presence: MARGINAL; H2_Sep_Consistency: CONFIRMED; H3_Run_Reliability: UNDETERMINED; H4_Sep_Ranking: CONFIRMED; H5_Sep_Sentiment: INACTIVE; H6_Sep_Coverage: MARGINAL (Stage C2); H7_Struct_Gap: UNDETERMINED | `osf/methodology/v1_13/v1_13_verdicts.json` | 07d0e6cae | 896f08d3c00a |
| v1.14 | scored | H1_Sep_Presence: MARGINAL; H2_Sep_Consistency: CONFIRMED; H4_Sep_Presence_S1: MARGINAL; H_Sep_Components/Coverage: INACTIVE; H_Sep_Components/Grounding: INACTIVE; H_Sep_Components/Sentiment: INACTIVE | `osf/methodology/v1_14/outputs/stage1/stage1_v1_14.json` | 3129674 | 4de97fea86fd |
| v1.15 | scored | H1_t4: CONFIRMED; H1_t4_SD: CONFIRMED | `osf/methodology/v1_15/outputs/stage_j_v1_15.json` | 19d56cd | 3f25570d80b8 |
| v1.16 | scored | H1_Sep_Presence: MARGINAL; H2_Sep_Consistency: CONFIRMED; H3_Retest_t1_t2: CONFIRMED; H4_Sep_Presence_t4_S1: MARGINAL; H5_Retest_t2_t3: CONFIRMED | `osf/methodology/v1_16/outputs/results_v1_16.json` | b6f5749 | a114cb127768 |
| v1.17 | exploratory (no hypotheses) | | | | |
| v1.18 | exploratory (no hypotheses) | | | | |
| v1.19 | scored | H32_SetSampling: MARGINAL; H32_CueType: CONFIRMED; H34_Floor/primary: FALSIFIED; H34_Floor/beyond_presence: FALSIFIED; H34_Defunct_Occupancy: UNDETERMINED; H35, three parts (names in the CSV): UNDETERMINED each; H36_Profile_Replication: FALSIFIED; H36_Typology: NO TYPOLOGY (profiles do not replicate) | `osf/methodology/v1_19/outputs/v119_verdicts.json` | 6e8f1570d | bf363060e4e9 |
| v1.20 | scored | H1_Judge_Agreement: CONFIRMED; H2_Sep_Presence: FALSIFIED; H3_Sep_Consistency: CONFIRMED; H4_Stability_Short: CONFIRMED; H6_Stability_Long: CONFIRMED; H7_Naming_Frequency: FALSIFIED; H8_Recognition_Sep: MARGINAL; H5_Sep_Ranking: MARGINAL (its secondary early-category row, also MARGINAL, is not a separate test); H9_Self_Preference: CONFIRMED | `osf/methodology/v1_20/outputs/v1_20_verdicts.json` | d8efc4eb3 | 042ea8435c98 |
| aias-6-0-preview | pending | | | | |

## Open questions (defaults in the review packet)

1. The page name "Our record" (item (f), provisional).
2. How verdict words are grouped, and where the two v0.17 sentences go.
3. Which v0.28 file is the scored lock.
4. Which v1.13 file the ledger shows.
5. Whether NOT_RUN, EXPLORATORY and INACTIVE rows show on the public page.
6. Held v0.38 and v0.39 on the public page.
7. One source for the site's Methodology ledger and "Our record".
8. The label for v1.17 and v1.18: "exploratory (no hypotheses)", counted apart (pass 2 recommendation).

## Revision notes

- v0 · 23 Nov 2026 · 149 hypothesis rows, 16 pending.
- Pass 2 · 24 Nov 2026 · 16 rows added for v0.44, v1.14, v1.15 and v1.16; v1.17 and v1.18 exploratory.
- v1.0 candidate · 29 Nov 2026 · both merged into one CSV and one table; the site grouping added as its own column beside the verdict as written; public page text in Pablo's voice; the gap with the site's Methodology ledger recorded; no verdict changed.
- Pass 3 · 30 Nov 2026 · reconciled with the site's "Every test" list, each row checked against the paper PDF and the verdict file: 2 verdicts corrected (v0.28 H_Disc_Familiarity, v1.13 H6_Sep_Coverage), 2 rows removed (v1.20 H5_secondary_early; v0.41 H_Horizon_Decay merged into one row), 23 rows added (v0.25, v0.46, v0.62 in full; v0.33 H_Provider_Phantom, v0.42 H_Search_Presence, v1.19 H36_Typology). 186 hypothesis rows. Details in `CHANGES-calls-ledger.md`.
