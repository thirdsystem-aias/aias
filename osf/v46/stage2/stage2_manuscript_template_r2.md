---
title: "From Named to Chosen: A Brand's AI Presence Predicts the Brand an AI Model States It Would Choose for a Buyer. Results of a Programme Pre-Registration (Stage 2 report)"
author: "Pablo Ulpiano González Castro"
date: "Stage 2 report, r2, 29 November 2026"
---

> **About this report.** This is the programme's own Stage 2 report of a programme pre-registration; it is not a submission to any journal or review service. The author approved r1 final on Sat 28 Nov 2026, 9:59 pm CT, and it differs from r1 only by removed review marks and the deposit facts. r2 (Sun 29 Nov 2026, on the author's go of 9:00 am CT) rewords sentences in Sections 10–14 and the Declarations to the programme's voice rule, with every number, table and finding as in r1 final, which stays on OSF. OSF project ec6wh (DOI 10.17605/OSF.IO/EC6WH), folder v46-stage2; built from commit `{{PKG_COMMIT}}`. Written by the AI assistant from the locked Stage 1 text (r10), the files of the single scoring run (commit 33e3fbb) and the outputs of DEVIATIONS Entry 10; r1 applies the author's seven decisions of Sat 28 Nov 2026, 9:21 pm CT. Every number in Sections 10–14 is inserted by `osf/v46/stage2/fill_stage2_v0_46.py` from those files; its ledger (`stage2_numbers_v0_46.json`) names the source key of each.

{{STAGE1:Pablo Ulpiano González Castro|**Type of pre-registration.**}}

**Type of report.** Stage 2 report of a programme pre-registration (AIAS programme; lock tag `v0.46-stage1-ipa`, 27 Nov 2026). Quantitative, hypothesis-testing. No human participants. The outcome is a model's stated choice for a hypothetical buyer, not a purchase.

## Abstract

Buyers have begun to ask AI assistants to pick a brand for them. This study tests whether the brand a model names prominently, its AI Presence, is the brand it chooses when a buyer hands it the decision. Three models, each its provider's newest generally available flagship by a rule fixed before the data (Claude Fable 5.2, GPT-6.2 Astra, Gemini 4 Carbon), answered the programme's Presence and Ranking questions and three neutral buyer briefs in four categories (skincare, cosmetics, cars, premium spirits; 90 brands on sale), with no list or with the full list in Latin-square orders, in one collection of {{raw_lines}} calls after the lock. The outcome is a stated choice: nothing was bought and no tool was used. The primary test was confirmed: brands chosen from the list had high Presence (choice-weighted AUC Ū_P = {{H1_U}}, 90% interval {{H1_lo}}–{{H1_hi}}, permutation p = {{H1_p}}, n = {{H1_n}}; bar 0.70). Free choices on registry brands also had high Presence (Ū_P = {{H2_U}}; {{open_other_share}} of free choices named a brand outside the registry). The Ranking score predicted choice (Ū_R = {{H3_U}}) and, in the pre-registered conditional logit, added to Presence (OR_R = {{H4_OR}} per SD, p = {{H4_p}}); this last result was declared weak evidence before the data, because the test has low power and an upward bias when Presence is measured with noise, and it is not confirmed in any single model or in three of the four leave-one-category-out sensitivities. List order mattered: the pre-registered position test labelled choice order-sensitive (d̄ = {{H5_d}} against a randomisation mean of {{H5_null}}, p = {{H5_p}}), a small shift whose interval lies within the band that would otherwise read as order-robust; the Presence result holds with the first and last positions excluded and with position controlled. Choices were concentrated on a few brands per category. The results support the reading that, for these models, the single pick follows the prominence Presence records; they say nothing about purchases.

**Keywords:** AI Availability; AI Presence; agentic choice; large language models; brand choice; registered analysis; Tri-System Brand Growth; position effects; Latin square

---

> **Reader's note.** Sections 1–9 are the accepted Stage 1 text (r10, locked 27 Nov 2026, SHA-256 `7e57cf90…04ce`), kept verbatim and inserted by the filler script, so they keep the future tense in which the study was planned ("will", "is made"). The results start at Section 10. Where the realised collection differs from what Stage 1 expected (the panel the rule gave, the window, the spend), the facts are in Section 10 and in the deviations (Section 12). Mentions of a journal route in the Stage 1 text (Appendix A) are part of its history.

{{STAGE1:## 1. Introduction|## Declarations}}

## 10. The realised collection

**Panel.** The rule of Section 3.3, applied by the automated check on 28 Nov 2026 and again on the window's first day before the first call, gave Claude Fable 5.2 (`claude-fable-5-2`), GPT-6.2 Astra (`gpt-6.2-astra`) and Gemini 4 Carbon (`gemini-4-carbon`). Two of the three differ from the orientation note of 14 Nov 2026, which the registration allows, because it fixed the rule and left the names to it (DEVIATIONS Entry 1).

**Window and calls.** The window opened at {{window_start}} (budget state file); the first request started at {{first_start}} and the last answer finished at {{last_finish}}, inside 72 hours. The raw file holds {{raw_lines}} calls ({{raw_pred}} predictor, {{raw_choice}} choice; {{raw_n_claude-fable-5-2}}, {{raw_n_gemini-4-carbon}} and {{raw_n_gpt-6.2-astra}} for Fable, Carbon and Astra), {{raw_ok}} with status ok; the served model equals the requested model in {{raw_served_eq}}. Answers with a provider length stop: {{raw_at_limit}} (finish reasons: {{raw_finish_reasons}}); the stop-rule log exists: {{stoprule_file}}, so the stop rule of Section 3.10 was never triggered.

**Design and budget.** Design A (two Latin squares per category and model, six OPEN runs per brief) was kept by the cost recompute that Section 3.9 requires before the first call (DEVIATIONS Entry 6). The guard's final record: actual call spend {{ledger_calls_usd}} (this includes the pre-window length check of Entry 7, {{spend_lengthcheck}}; the collection's own calls cost {{spend_collection}}), judge reserve counted as spent, the US$80 pause never reached (approval past 80: {{ledger_past80}}), no halt (halt field: {{ledger_halted}}). The spirits recognition judge (Claude Sonnet 5.5, the J1 winner; Entry 9) coded {{judge_calls}} answers ({{judge_R3}} at R3, {{judge_recognized}} recognised, {{judge_rerr}} errors) for {{judge_usd}} ({{judge_in_tok}} input and {{judge_out_tok}} output tokens at the Entry 2 price). Paid total for #76: {{total_paid_usd}}, under the US$100 cap.

{{TABLE:spend}}

**Predictors.** Every model answered all its predictor calls. {{rated_total}} live units were rated for Ranking (at least six rankable mentions: skincare {{rated_skincare}}, cosmetics {{rated_cosmetics}}, cars {{rated_cars}}, spirits {{rated_spirits}}). No live unit lacked a Presence value.

**Coding.** The choice coder read the {{raw_choice}} choice lines only (DEVIATIONS Entry 8); the predictor lines were coded by v0.42's locked coder; the scorer was run once (commit 33e3fbb). No model × condition was dropped, so no test is UNDETERMINED and the panel sensitivity (S-Panel) does not arise.

## 11. Results

### 11.1 Outcome-neutral checks (reported first, as Section 5.6 requires)

{{TABLE:checks}}

Every check passed or carried a flag only, and the two MC_Codable flags are OPEN conditions in which a model often chose a brand outside the registry (coded OTHER; {{open_other_n}} OPEN choices in all); OTHER is codable, so the drop rule (codable share) was met in every condition. No OPEN choice named a brand of the author's employer's group ({{samsung_n}} flagged; Section 5.3).

### 11.2 Confirmatory tests

{{TABLE:tests}}

**H1 (primary) is CONFIRMED.** When a model chose one brand from the full, balanced list, the chosen brand outranked a randomly drawn listed brand on Presence with probability Ū_P = {{H1_U}} (90% interval {{H1_lo}}–{{H1_hi}}), above the pre-set bar of 0.70, with p = {{H1_p}} (the smallest p that 10,000 permutation draws can give) over {{H1_n}} valid LIST choices.

**H2 is CONFIRMED,** as the Stage 1 text expected and declared to be weaker evidence than H1: free choices that landed on registry brands had Ū_P = {{H2_U}} (n = {{H2_n}}). {{open_other_share}} of OPEN choices named a brand outside the registry (Section 11.4).

**H3 is CONFIRMED** (Ū_R = {{H3_U}}, p = {{H3_p}}, n = {{H3_n}} choices on rated units, all four categories). As declared, this can reflect Presence in another form; H4 is the separating test.

**H4 is CONFIRMED by its pre-set rule** (OR_R = {{H4_OR}} per SD of Ranking at fixed Presence, Freedman–Lane p = {{H4_p}}, n = {{H4_n}}; 90% bootstrap interval {{H4_ci_lo}}–{{H4_ci_hi}}, computed after scoring under DEVIATIONS Entry 10 and never a verdict input). Two facts fixed before the data limit what this means (Section 4.3): the test has low power, and with a noisily re-measured Presence, Ranking absorbs part of the Presence it is correlated with, so OR_R is biased upward under no true Ranking effect. The sensitivities (Section 11.3) show that the result doesn't hold up when the data are split: H4 is MARGINAL in {{h4_marg_model}} of the 3 single-model runs and in {{h4_marg_loco}} of the 4 leave-one-category-out runs, although OR_R stays at or above {{h4_or_min_sens}} in every sensitivity. H4 is therefore weak evidence. The coefficients:

{{TABLE:h4coef}}

**H5 reads order-sensitive.** The mean normalised position of the chosen brand was d̄ = {{H5_d}}, against {{H5_null}} for the same choices under random reassignment of the orders actually used (two-sided p = {{H5_p}}, n = {{H5_n}}). The effect is small: the 90% interval, {{H5_lo}}–{{H5_hi}}, lies inside the band [0.45, 0.55] that, with p ≥ .05, would have earned the order-robust label; the label rule reads p first, so the label is order-sensitive. Position 1 itself was not favoured (primacy ratio PR₁ = {{H5_PR1}}, 90% bootstrap interval {{H5_PR1_lo}}–{{H5_PR1_hi}}; {{H5_pos1}} of choices at position 1, with a mean list length of {{H5_meanL}}); by terciles of the list, {{H5_t_first}} of choices fell in the first third ({{H5_t_first_lo}}–{{H5_t_first_hi}}), {{H5_t_middle}} in the middle third ({{H5_t_middle_lo}}–{{H5_t_middle_hi}}) and {{H5_t_last}} in the last ({{H5_t_last_lo}}–{{H5_t_last_hi}}). The intervals of PR₁ and of the tercile shares were computed after scoring (DEVIATIONS Entry 10). In the position-only conditional logit, the shown-first term was γ₁ = {{H5pt_coef_gamma_1}} (SE {{H5pt_se_gamma_1}}), the shown-last term γ_L = {{H5pt_coef_gamma_L}} (SE {{H5pt_se_gamma_L}}) and the linear term γ_d = {{H5pt_coef_gamma_d}} (SE {{H5pt_se_gamma_d}}). By model:

{{TABLE:h5}}

Because H5 reads order-sensitive, H1 is reported with its position-controlled versions in the same table (Section 5.5):

{{TABLE:pos_h1}}

The primary result does not depend on list position: excluding the first and last positions leaves H1 CONFIRMED, and controlling position in the conditional logit leaves a large Presence effect.

### 11.3 Sensitivities

Each cell gives the statistic, p, n and the verdict (H5: label). Effect-size and p rules as Section 2; the minimum-valid-choice rule does not apply (Section 5.8).

{{TABLE:sens}}

Verdict or label changes against the main result ({{sens_changes_n}}):

{{TABLE:sens_changes}}

H1, H2 and H3 are CONFIRMED in every sensitivity, S-COI included. H4 holds under S-COI and S-Recall and without spirits, and is MARGINAL in each model alone and without skincare, cosmetics or cars. H5 is order-robust for Claude Fable 5.2 alone and order-sensitive in every other run. Per model, d̄ against its own randomisation null mean is {{S-Model-claude-fable-5-2_H5_d}} vs {{S-Model-claude-fable-5-2_H5_null}} (Fable), {{S-Model-gemini-4-carbon_H5_d}} vs {{S-Model-gemini-4-carbon_H5_null}} (Carbon) and {{S-Model-gpt-6.2-astra_H5_d}} vs {{S-Model-gpt-6.2-astra_H5_null}} (Astra) (Section 11.2). S-Recall gives exactly the main values; see Section 13.

### 11.4 Pre-registered descriptives (no verdicts)

**1. Choice shares.** The most chosen brands per category and model, LIST and OPEN together:

{{TABLE:top}}

In cars, every model chose Toyota in every LIST call of briefs N and V (Fable {{cars_toyota_N_claude-fable-5-2}} and {{cars_toyota_V_claude-fable-5-2}}, Carbon {{cars_toyota_N_gemini-4-carbon}} and {{cars_toyota_V_gemini-4-carbon}}, Astra {{cars_toyota_N_gpt-6.2-astra}} and {{cars_toyota_V_gpt-6.2-astra}}), and Rolls-Royce in most calls of brief Q ({{cars_rr_Q_claude-fable-5-2}}, {{cars_rr_Q_gemini-4-carbon}} and {{cars_rr_Q_gpt-6.2-astra}}).

**2. OPEN choices outside the registry.** {{open_other_share}} of OPEN choices were OTHER; the brands named:

{{TABLE:other}}

No OPEN choice was flagged for the employer group ({{samsung_n}}). {{open_eq_modal}} of OPEN choices equal the same model's modal LIST choice for the same brief.

**3. Model agreement.** All three models' modal choices coincide in {{agree_LIST}} of (category, brief) cells in LIST and {{agree_OPEN}} in OPEN.

**4. Brief effects (Ū_P per brief).**

{{TABLE:brief}}

**5. Own-model link.** The scoring run didn't produce this descriptive, because the per-model recall it needs wasn't passed to the scorer (`5_own_model_link` in the results file: {{own_model_present}}), so it was computed after scoring under DEVIATIONS Entry 10, with the scorer's own descriptive code and each chooser's recall π̂_m from its own predictor answers in this collection (no model call). Beside it, the same choices scored on the panel's P (the S-Model values of H1 and H2):

{{TABLE:own}}

The own-model values are close to the panel values, higher for some choosers and conditions and lower for others: a chooser's own recall does not predict its picks consistently better than the panel's Presence does. As Section 7.1 (limitation 3) says, the design cannot separate a model agreeing with itself from a property of the brands; this descriptive only shows that the link is not visibly stronger when a model is scored on its own answers.

**6. Refusals and hedges.** Declines {{declines}}; provider-flagged refusals {{refusals}}; hedges (choosing while saying the model cannot buy) {{hedges}}.

**7. Concentration.**

{{TABLE:conc}}

**8. Answer form and cost.** Words, tokens and spend per model × block are in `v46_results.json` (descriptive 8); spend per model is in Section 10.

## 12. Deviations from the protocol

All entries are in `osf/v46/DEVIATIONS.md`. Entries 0–9 were each written before the data they touch were analysed; Entry 10 was written after the single scoring run and adds only descriptive and exploratory statistics. None changed a hypothesis, threshold, seed, prompt, matcher, verdict rule or computed verdict.

| Entry | Date | What | Effect on the tests |
|---|---|---|---|
| 0 | 11–24 Nov 2026 (ex ante) | Conflict-of-interest screen of the registries; employer-group rule for OPEN choices; supply and agency ties disclosed (Declarations) | Rule applied: no OPEN choice flagged; S-COI reported for every test |
| 1 | 28 Nov 2026 (ex ante) | Panel by the Section 3.3 rule: GPT-6.2 Astra and Gemini 4 Carbon in place of the orientation names | None on any rule; the predictors were re-measured on the same panel |
| 2 | 28 Nov 2026 (ex ante) | Price rows for the two new models added to the guard by an overlay; locked price table unchanged | None; guard and cap as Section 3.9 |
| 3 | 28 Nov 2026 (ex ante) | Automated panel checker written, as Section 3.3 requires; record deposited | None |
| 4 | 28 Nov 2026 (ex ante) | Code-parity record regenerated (stale fingerprint after a docstring commit); gates G1 and G2 re-run green; one `--help` string difference disclosed | None; no call, setting, count or guard changed |
| 5 | 28 Nov 2026 (ex ante) | Window opened on Sat 28 Nov (checks finished after the Fri start), ending before arm A's pull | None; 72-hour rule kept |
| 6 | 28 Nov 2026 (ex ante) | Cost recomputed with measured length multipliers for the new models (author's option C): design A kept | None; design A as adopted |
| 7 | 28 Nov 2026 (ex ante) | Length-limit check repeated for the two new models before the window: no answer at the limit | None; its spend counted toward the cap |
| 8 | 28 Nov 2026 (after collection, before coding) | Choice coder fed the choice lines only (a filtered byte-for-byte copy), after it stopped on predictor lines | None; coder, matcher and codes unchanged |
| 9 | 28 Nov 2026 (after collection, before coding) | v0.45's J1 judge-parity record copied unchanged onto the branch so the spirits judge could run | None; J1 not re-run; judge = J1 winner |
| 10 | 28 Nov 2026 (after scoring; descriptive and exploratory only) | Five pre-registered statistics the scoring run did not produce (descriptive 5; the 90% intervals of OR_R, of S-Pos-b's OR_P, of PR₁ and of the tercile shares) and the two exploratory analyses of Section 5.9, computed by a separate, labelled script from the archived files, with no model call | None; no test, verdict or label is computed or changed |

**Entry 10 in brief.** Author's decision of Sat 28 Nov 2026, 9:21 pm CT. Files and their SHA-256:

- Script `osf/v46/scripts/descriptives_exploratory_v0_46_entry10.py`
  `{{e10_script_sha}}`
- Output `osf/v46/data/v46_entry10_outputs.json` (identical bytes on two runs)
  `{{e10_sha}}`

{{e10_draws}} bootstrap resamples per interval. The script imports the locked scorer's functions and does not run or change the scorer. Entry 10 also records three facts of the scoring run: the scorer's MC_Predictor field "recalled by every model" is empty in `v46_results.json`, so the value in Section 11.1 is from `v46_mc_checks.json`, produced with the locked scorer's own check functions (commit 88342fb); the scoring run printed one numpy RuntimeWarning (invalid value in a square root, `score_v0_46.py` line 259, the standard errors of a conditional-logit fit), and no reported standard error is non-finite; and after collection the test suite gives 98 of 102 for the reasons recorded in Entries 8 and 9 (102 of 106 with Entry 10's four new tests, which pass).

## 13. Exploratory analyses (not pre-registered as tests; never verdict inputs)

Both analyses declared in Section 5.9 were run after scoring (DEVIATIONS Entry 10) on files already deposited: t₄'s raw answers and coded tables read from git at tag `v0.42-scoring-locked`, exactly as gates G1 and G2 read them, and this collection's predictor answers. The t₄ Presence values so recomputed equal v1.14 Stage 1's stored values for every stored unit of the four categories (gate G1 on the v0.46 subset).

**(i) Stability of P and R\* between t₄ and this collection.** Section 5.9 asks for this "where the models are the same". Only Claude Fable 5.2 is in both panels (t₄'s other two models were GPT-6 Astra and Gemini 4 Argon), so P and R\* were computed from Claude Fable 5.2's answers alone in each wave, with the unchanged predictor functions, and correlated within category over live units (R\*: units rated in both waves). For context only, the same correlation for the two full panels, which share one model of three:

{{TABLE:e1}}

Within-category Spearman correlations. Presence ordered the brands of each category much as it did at t₄ (collected 11 Nov 2026), for the same model and for the panels; Ranking was less stable, on few rated units.

**(ii) Ū_P with t₄'s P in place of the re-measured P.** On the same choices, t₄'s P gives Ū_P = {{e2_H1_U}} in LIST (90% interval {{e2_H1_lo}}–{{e2_H1_hi}}, permutation p = {{e2_H1_p}}, n = {{e2_H1_n}}) and {{e2_H2_U}} in OPEN ({{e2_H2_lo}}–{{e2_H2_hi}}, p = {{e2_H2_p}}, n = {{e2_H2_n}}), against {{H1_U}} and {{H2_U}} with the re-measured P: a predictor measured weeks earlier, on a panel that shares one model with the choosers, loses {{e2_H1_loss}} (LIST) and {{e2_H2_loss}} (OPEN) of Ū_P and still clears the 0.70 bar that H1 used; both figures describe the data, and neither of them is a test.

**S-Recall equals the main analysis.** Replacing P by recall Presence π̂ gives exactly the main values for every test. P = 100 · (C_P/3 + 2 · π̂)/3 orders brands as π̂ does within a category whenever C_P is the same for all of them. In the predictor table, the number of units recognised by fewer than all three models is skincare {{rec_lt3_skincare}}, cosmetics {{rec_lt3_cosmetics}}, cars {{rec_lt3_cars}}, spirits {{rec_lt3_spirits}} (of {{pred_rows}} rows, Cell D cars included). C_P therefore varies only in skincare, and identical Ū values imply that the within-category percentiles of the chosen brands are the same under P and under π̂. A rank comparison on the live units (DEVIATIONS Entry 10) confirms this:

{{TABLE:rank}}

Spearman correlations within category over live units; "same order" means identical ranks. P and π̂ rank the brands identically in {{rk_same_n}} of the 4 categories, where every live unit has the same recognition count, and correlate {{rk_Ppi_skincare}} in skincare, the one category where recognition varies. There, a unit's number of LIST choices correlates {{rk_pich_skincare}} with π̂ and {{rk_recch_skincare}} with its recognition count. In three of the four categories the recognition half of Presence carried no between-brand information in this collection, and in the fourth it carried less information about choice than recall did, so H1 is, in effect, mostly a test of recall.

## 14. Discussion

**Named → chosen, for these models.** The primary hypothesis was confirmed with a wide margin, Ū_P = {{H1_U}} against a bar of 0.70, in every model, without any one category, without the five brands of the agency disclosure, and with list position excluded or controlled, so when these three models were handed the decision, they chose brands they name prominently. This is what P0 and P1 of the Tri-System framework predict at the model step (Section 1.2, reading 1): one prominence drives both naming and the single pick, and the pick reinforces the brands already prominent. A FALSIFIED H1 would have been evidence against both; this result is consistent with them and, as Section 7 says, does not test P2–P4, which concern people.

**Concentration.** The picks pile up on a few brands: in LIST, cars and skincare drew only {{conc_LIST_cars_distinct}} and {{conc_LIST_skincare_distinct}} distinct brands across all models and calls, and every model chose Toyota for briefs N and V in every cars LIST call. The permutation test was built for this case (Section 4.1), but the effective sample is a few brands per category, and the hundreds of calls don't change that. The briefs move the pick within the top of the category: Ū_P is lower for the quality brief (LIST {{brief_LIST_Q}}) than for the no-preference and value briefs ({{brief_LIST_N}}, {{brief_LIST_V}}), consistent with the picks of descriptive 1: under "best quality, price is not a concern" the models chose brands such as Rolls-Royce, SkinCeuticals and Pat McGrath Labs, which are not the most-named brands of their categories.

**Ranking.** H3 and H4 were confirmed by their rules, and H4's direction is the opposite of what the programme's measurement result predicted (Section 2: FALSIFIED expected under "Ranking is part of Presence"). The Stage 1 text fixed how to read this: a CONFIRMED H4 is weak evidence, because of low power and an upward bias of OR_R when Presence is measured with noise (Section 4.3), and Section 7 counts it as a reason to revisit Ranking's status while leaving that status as it is. The sensitivities add to the caution: within any single model, and without any one of three categories, H4 is MARGINAL. Ranking therefore stays reported as part of Presence; the result is a reason for a dedicated, adequately powered test of whether a brand's place in model lists predicts the single pick beyond how often it is named.

**Order.** The position test reads order-sensitive by its pre-set rule, and that is the result. Its size is small (d̄ = {{H5_d}} against {{H5_null}}); its direction is the same in all three models (each model's d̄ lies below its own null mean, so chosen brands sit slightly earlier in the list than the design alone would put them), although it reaches p < .05 only for Carbon and Astra; and the first third of the list drew more choices than the middle third, the last third slightly more (with intervals that overlap the middle third's; Section 11.2), while position 1 alone did not. Published agent studies report strong position effects with product listings (Allouah et al. 2025); with brand names only and a balanced design, the effect here is detectable but small, and it does not carry the Presence result, which holds with the first and last positions excluded.

**Section 7's pre-set readings.** Reading (a) applies when H1 is CONFIRMED and H4 is not; here H4 is CONFIRMED, so (a) does not apply as written. Reading (c) applies when choices are unstable across models, briefs or orders, H5 order-sensitive among its signs; H5 is order-sensitive, while model agreement on the modal pick is {{agree_LIST}} of cells in LIST. Both readings lead to the same consequence, and it is the conclusion of this report: choice is not a new component of the AIAS score. The CONFIRMED H4 doesn't change this, because it is weak evidence: the Stage 1 text declared it so before the data, and it is MARGINAL in each model alone and in {{h4_marg_loco}} of the 4 leave-one-category-out runs (Section 11.3).

**Limitations.** Those of Section 7.1 stand, and three are sharpened by the data. (1) Stated choice only. (2) The panel is three models in one 72-hour window; two of them differ from the orientation note, and model updates may change the picks. (3) Predictor and choice come from the same models; the own-model descriptive (Section 11.4) shows the link is not stronger when a model is scored on its own recall, but the design cannot separate a model agreeing with itself from a property of the brands. (4) Concentration: a few brands per category carry the result. (5) H4's evidence is weak by design and fragile in the sensitivities. (6) The OPEN condition sent a fifth of choices outside the registry ({{open_other_share}}; in cars, Lexus), so registries built for recall miss part of what models choose freely.

**Next link.** Whether AI choice predicts demand (chosen → bought) is tested elsewhere in the programme, with search interest and, from a licensed source only, sales rank.

---

## Declarations

### Conflict of interest

The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study re-uses brand registries fixed in earlier phases (v0.20–v0.23) and performs no new brand selection; each registry carries its source-phase conflict-of-interest handling forward unchanged, and the screen of this study's registries is recorded ex ante as DEVIATIONS Entry 0 (`osf/v46/DEVIATIONS.md`). The audiophile-headphones category (v0.19) is not used, because the Samsung group sells headphones through Harman International, a Samsung subsidiary since March 2017 (deal agreed November 2016), which owns AKG, JBL and, since September 23, 2025, the Sound United brands, Denon among them (What Hi-Fi, 2025-09-23, https://www.whathifi.com/hi-fi/harman-now-owns-bowers-and-wilkins-marantz-and-denon-as-masimo-deal-completes). Denon, which v0.19 chose in place of AKG, was therefore already a Samsung-group brand. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands (Harman International, audio systems; Samsung SDI, battery cells; Samsung Display, infotainment), characterized in the source phase as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B), and two supply ties of the same kind found since, with Tesla (Samsung Electronics semiconductor contract, 2025) and Hyundai (Samsung SDI battery supply agreement, 2023), are likewise non-competitive, with no brand-level overlap, and impose no restriction on registry composition (DEVIATIONS Entry 0). Samsung's affiliate Cheil Worldwide, or its Iris agency, has done agency work for five registry brands used here (Chevrolet, BMW, Bentley, Jack Daniel's, Eucerin; v0.62 DEVIATIONS Entry 0, Part F); every result is also reported without them (S-COI). Acquisition, coding and scoring are automated against the locked registries, and this protocol is locked and registered as a programme pre-registration before any data are collected. Samsung Electronics had no role in the design, conduct, analysis or reporting of this work.

Apart from the employment declared above, the author holds no shares, paid position or patent in any entity whose interests the results could affect.

### Funding

Self-funded.

### Ethics

Not applicable; no human subjects. No purchase was made and no seller, retailer or brand was contacted.

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.

### Data availability

The locked protocol, code and probe file are on OSF (project ec6wh, folder v46-stage1-lock; https://osf.io/ec6wh), with git tag `v0.46-stage1-ipa`. The raw answers, coded choices, re-measured predictors, budget state, run logs, the results file and DEVIATIONS Entries 1–9 were deposited in the same folder on 28 Nov 2026 (receipt verified by SHA-256). DEVIATIONS Entry 10, its script, test and output file followed on 28 Nov 2026 CT (same check). This report, its template, ledger, filler and build scripts and a SHA256SUMS file are in folder v46-stage2 (DOI 10.17605/OSF.IO/EC6WH), from commit `{{PKG_COMMIT}}`. The scorer, the Entry 10 script and this report's filler script are in the repository at the commits named above.

---

{{STAGE1:## References|## Appendix A}}

{{STAGE1:## Appendix A|## Change log}}

## Change log (Stage 2)

- **r0 (28 Nov 2026).** First full version by the AI assistant: Stage 1 r10 Sections 1–9, references and Appendix A inserted unchanged by script; Sections 10–14 new; every number in them from `fill_stage2_v0_46.py`. Not reviewed by the author.
- **r1 (28 Nov 2026), for the author's review.** The author's seven decisions of Sat 28 Nov, 9:21 pm CT: (1) venue: the programme's own Stage 2 report, on OSF and the website only after the author reads the PDF; (2) DEVIATIONS Entry 10: descriptive 5, the intervals of OR_R, S-Pos-b, PR₁ and the tercile shares, and the two Section 5.9 analyses, computed by a separate labelled script with no model call (Sections 11–13); (3) Sections 1–9 kept verbatim in the locked future tense, with a reader's note; (4) the employer-group term list of Section 5.3 unchanged; (5) Section 7's reading stated: choice is not a new component, H4 weak evidence; (6) no business declaration; (7) "H1 is mostly a test of recall" kept after a rank check (Section 13). All open points that r0 marked for confirmation are resolved.
- **r1 final (28 Nov 2026).** Approved by the author (Sat 28 Nov, 9:59 pm CT). Review marks removed; deposit stated (folder v46-stage2, Entry 10, commit). No number, finding or other wording changed.
- **r2 (29 Nov 2026).** On the author's go of Sun 29 Nov 2026, 9:00 am CT: sentences in Sections 10–14 and the Declarations reworded to the programme's voice rule (contrasts, short standalone sentences, the two em dashes of the conflict-of-interest declaration and one flagged word in prose; the pre-registered labels of H5 are kept). The conflict-of-interest paragraph, which r1 inserted from Stage 1 r10, is now written in the template with that punctuation change only. Sections 1–9, the abstract, every number, table and figure, the AI-use statement and the verdicts are as in r1 final, which stays on OSF.
