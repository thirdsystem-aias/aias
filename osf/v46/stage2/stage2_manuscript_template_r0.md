---
title: "DRAFT. From Named to Chosen: A Brand's AI Presence Predicts the Brand an AI Model States It Would Choose for a Buyer. Results of a Programme Pre-Registration (Stage 2 report)"
author: "Pablo Ulpiano González Castro"
date: "Stage 2 report, DRAFT r0 (not reviewed by the author), November 2026"
---

> **DRAFT r0, not for circulation.** Written by the AI assistant from the locked Stage 1 text (r10) and the files of the single scoring run (commit 33e3fbb). Every number in Sections 10–13 is inserted by `osf/v46/stage2/fill_stage2_v0_46.py` from the deposited files; its ledger (`stage2_numbers_v0_46.json`) names the source key of each. The author has not reviewed this draft. Open points are marked **[TO CONFIRM]**.

{{STAGE1:Pablo Ulpiano González Castro|**Type of pre-registration.**}}

**Type of report.** Stage 2 report of a programme pre-registration (AIAS programme; lock tag `v0.46-stage1-ipa`, 27 Nov 2026). Quantitative, hypothesis-testing. No human participants. The outcome is a model's stated choice for a hypothetical buyer, not a purchase.

## Abstract

Buyers have begun to ask AI assistants to pick a brand for them. This study tests whether the brand a model names prominently, its AI Presence, is the brand it chooses when a buyer hands it the decision. Three models, each its provider's newest generally available flagship by a rule fixed before the data (Claude Fable 5.2, GPT-6.2 Astra, Gemini 4 Carbon), answered the programme's Presence and Ranking questions and three neutral buyer briefs in four categories (skincare, cosmetics, cars, premium spirits; 90 brands on sale), with no list or with the full list in Latin-square orders, in one collection of {{raw_lines}} calls after the lock. The outcome is a stated choice: nothing was bought and no tool was used. The primary test was confirmed: brands chosen from the list had high Presence (choice-weighted AUC Ū_P = {{H1_U}}, 90% interval {{H1_lo}}–{{H1_hi}}, permutation p = {{H1_p}}, n = {{H1_n}}; bar 0.70). Free choices on registry brands also had high Presence (Ū_P = {{H2_U}}; {{open_other_share}} of free choices named a brand outside the registry). The Ranking score predicted choice (Ū_R = {{H3_U}}) and, in the pre-registered conditional logit, added to Presence (OR_R = {{H4_OR}} per SD, p = {{H4_p}}); this last result was declared weak evidence before the data, because the test has low power and an upward bias when Presence is measured with noise, and it is not confirmed in any single model or in three of the four leave-one-category-out sensitivities. List order mattered: the pre-registered position test labelled choice order-sensitive (d̄ = {{H5_d}} against a randomisation mean of {{H5_null}}, p = {{H5_p}}), a small shift whose interval lies within the band that would otherwise read as order-robust; the Presence result holds with the first and last positions excluded and with position controlled. Choices were concentrated on a few brands per category. The results support the reading that, for these models, the single pick follows the prominence Presence records; they say nothing about purchases.

**Keywords:** AI Availability; AI Presence; agentic choice; large language models; brand choice; registered analysis; Tri-System Brand Growth; position effects; Latin square

---

> **Note to readers: Sections 1–9 are the locked Stage 1 text (r10, SHA-256 `7e57cf90…04ce`), reproduced unchanged by the filler script, including its future tense.** Where the realised collection differs from what Stage 1 expected (the panel the rule gave, the window, the spend), the facts are in Section 10 and in the deviations (Section 12). **[TO CONFIRM: keep the future tense as locked, or move Sections 1–9 to the past tense in a wording-only pass.]**

{{STAGE1:## 1. Introduction|## Declarations}}

## 10. The realised collection

**Panel.** The rule of Section 3.3, applied by the automated check on 28 Nov 2026 and again on the window's first day before the first call, gave Claude Fable 5.2 (`claude-fable-5-2`), GPT-6.2 Astra (`gpt-6.2-astra`) and Gemini 4 Carbon (`gemini-4-carbon`). Two of the three differ from the orientation note of 14 Nov 2026; the rule, not the names, was registered (DEVIATIONS Entry 1).

**Window and calls.** The window opened at {{window_start}} (budget state file); the first request started at {{first_start}} and the last answer finished at {{last_finish}}, inside 72 hours. The raw file holds {{raw_lines}} calls ({{raw_pred}} predictor, {{raw_choice}} choice; {{raw_n_claude-fable-5-2}}, {{raw_n_gemini-4-carbon}} and {{raw_n_gpt-6.2-astra}} for Fable, Carbon and Astra), {{raw_ok}} with status ok; the served model equals the requested model in {{raw_served_eq}}. Answers with a provider length stop: {{raw_at_limit}} (finish reasons: {{raw_finish_reasons}}); the stop-rule log exists: {{stoprule_file}}, so the stop rule of Section 3.10 was never triggered.

**Design and budget.** Design A (two Latin squares per category and model, six OPEN runs per brief) was kept by the cost recompute that Section 3.9 requires before the first call (DEVIATIONS Entry 6). The guard's final record: actual call spend {{ledger_calls_usd}} (this includes the pre-window length check of Entry 7, {{spend_lengthcheck}}; the collection's own calls cost {{spend_collection}}), judge reserve counted as spent, the US$80 pause never reached (approval past 80: {{ledger_past80}}), no halt (halt field: {{ledger_halted}}). The spirits recognition judge (Claude Sonnet 5.5, the J1 winner; Entry 9) coded {{judge_calls}} answers ({{judge_R3}} at R3, {{judge_recognized}} recognised, {{judge_rerr}} errors) for {{judge_usd}} ({{judge_in_tok}} input and {{judge_out_tok}} output tokens at the Entry 2 price). Paid total for #76: {{total_paid_usd}}, under the US$100 cap.

{{TABLE:spend}}

**Predictors.** Every model answered all its predictor calls. {{rated_total}} live units were rated for Ranking (at least six rankable mentions: skincare {{rated_skincare}}, cosmetics {{rated_cosmetics}}, cars {{rated_cars}}, spirits {{rated_spirits}}). No live unit lacked a Presence value.

**Coding.** The choice coder read the {{raw_choice}} choice lines only (DEVIATIONS Entry 8); the predictor lines were coded by v0.42's locked coder; the scorer was run once (commit 33e3fbb). No model × condition was dropped, so no test is UNDETERMINED and the panel sensitivity (S-Panel) does not arise.

## 11. Results

### 11.1 Outcome-neutral checks (reported first, as Section 5.6 requires)

{{TABLE:checks}}

Every check passed or carried a flag only. The two MC_Codable flags are OPEN conditions in which a model often chose a brand outside the registry (coded OTHER; {{open_other_n}} OPEN choices in all); OTHER is codable, so the drop rule (codable share) was met in every condition. No OPEN choice named a brand of the author's employer's group ({{samsung_n}} flagged; Section 5.3).

### 11.2 Confirmatory tests

{{TABLE:tests}}

**H1 (primary) is CONFIRMED.** When a model chose one brand from the full, balanced list, the chosen brand outranked a randomly drawn listed brand on Presence with probability Ū_P = {{H1_U}} (90% interval {{H1_lo}}–{{H1_hi}}), above the pre-set bar of 0.70, with p = {{H1_p}} (the smallest p that 10,000 permutation draws can give) over {{H1_n}} valid LIST choices.

**H2 is CONFIRMED,** as the Stage 1 text expected and declared to be weaker evidence than H1: free choices that landed on registry brands had Ū_P = {{H2_U}} (n = {{H2_n}}). {{open_other_share}} of OPEN choices named a brand outside the registry (Section 11.4).

**H3 is CONFIRMED** (Ū_R = {{H3_U}}, p = {{H3_p}}, n = {{H3_n}} choices on rated units, all four categories). As declared, this can reflect Presence in another form; H4 is the separating test.

**H4 is CONFIRMED by its pre-set rule** (OR_R = {{H4_OR}} per SD of Ranking at fixed Presence, Freedman–Lane p = {{H4_p}}, n = {{H4_n}}). Two facts fixed before the data limit what this means (Section 4.3): the test has low power, and with a noisily re-measured Presence, Ranking absorbs part of the Presence it is correlated with, so OR_R is biased upward under no true Ranking effect. The sensitivities (Section 11.3) show the result is not robust: no single model reaches p < .05, and three of the four leave-one-category-out runs are MARGINAL, although OR_R stays above 1.25 in every one of them. The coefficients:

{{TABLE:h4coef}}

**H5 reads order-sensitive.** The mean normalised position of the chosen brand was d̄ = {{H5_d}}, against {{H5_null}} for the same choices under random reassignment of the orders actually used (two-sided p = {{H5_p}}, n = {{H5_n}}). The effect is small: the 90% interval, {{H5_lo}}–{{H5_hi}}, lies inside the band [0.45, 0.55] that, with p ≥ .05, would have earned the order-robust label; the label rule reads p first, so the label is order-sensitive. Position 1 itself was not favoured (primacy ratio PR₁ = {{H5_PR1}}; {{H5_pos1}} of choices at position 1); by terciles of the list, {{H5_t_first}} of choices fell in the first third, {{H5_t_middle}} in the middle third and {{H5_t_last}} in the last. In the position-only conditional logit, the shown-first term was γ₁ = {{H5pt_coef_gamma_1}} (SE {{H5pt_se_gamma_1}}), the shown-last term γ_L = {{H5pt_coef_gamma_L}} (SE {{H5pt_se_gamma_L}}) and the linear term γ_d = {{H5pt_coef_gamma_d}} (SE {{H5pt_se_gamma_d}}). By model:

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

**5. Own-model link.** Not computed: the scorer's output holds no own-model table (its per-model recall input was not supplied at the scoring run; `5_own_model_link` present: {{own_model_present}}). **[TO CONFIRM: compute it with a separate, labelled script from the deposited predictor answers, recorded as a deviation, or report it as not computed.]**

**6. Refusals and hedges.** Declines {{declines}}; provider-flagged refusals {{refusals}}; hedges (choosing while saying the model cannot buy) {{hedges}}.

**7. Concentration.**

{{TABLE:conc}}

**8. Answer form and cost.** Words, tokens and spend per model × block are in `v46_results.json` (descriptive 8); spend per model is in Section 10.

## 12. Deviations from the protocol

All entries are in `osf/v46/DEVIATIONS.md`; each was written before the data it touches were analysed. None changed a hypothesis, threshold, seed, prompt, matcher, verdict rule or computed verdict.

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

**Not yet entries (for the author).** (i) Descriptive 5 was not produced by the scoring run (Section 11.4). (ii) The scorer's MC_Predictor field "recalled by every model" is empty in `v46_results.json`; the value reported in Section 11.1 is from `v46_mc_checks.json`, produced with the locked scorer's own check functions (commit 88342fb). (iii) The scoring run printed one numpy RuntimeWarning (invalid value in a square root, `score_v0_46.py` line 259, the standard errors of a conditional-logit fit); no reported standard error is non-finite, so the warning came from a fit whose standard errors are not stored (for example, inside the Freedman–Lane draws, where only coefficients are used). (iv) After collection the test suite gives 98 of 102, for the reasons recorded in Entries 8 and 9. **[TO CONFIRM: record (i)–(iii) as DEVIATIONS Entry 10.]**

## 13. Exploratory analyses (not pre-registered as tests; never verdict inputs)

**Declared in Section 5.9, not yet run.** (i) Stability of P and R\* between t₄ (v0.42) and this collection; (ii) Ū_P with t₄'s P in place of the re-measured P. **[TO CONFIRM: run both with a separate script on the deposited files; until then they are reported as not run.]**

**S-Recall equals the main analysis.** Replacing P by recall Presence π̂ gives exactly the main values for every test. P = 100 · (C_P/3 + 2 · π̂)/3 orders brands as π̂ does within a category whenever C_P is the same for all of them. In the predictor table, the number of units recognised by fewer than all three models is skincare {{rec_lt3_skincare}}, cosmetics {{rec_lt3_cosmetics}}, cars {{rec_lt3_cars}}, spirits {{rec_lt3_spirits}} (of {{pred_rows}} rows, Cell D cars included). C_P therefore varies only in skincare, and identical Ū values imply that the within-category percentiles of the chosen brands are the same under P and under π̂. In three of the four categories the recognition half of Presence carried no between-brand information in this collection, so H1 is, in effect, mostly a test of recall. **[TO CONFIRM by a rank comparison on the live units, in a separate labelled script.]**

## 14. Discussion

**Named → chosen holds for these models.** The primary hypothesis was confirmed with a wide margin: Ū_P = {{H1_U}} against a bar of 0.70, in every model, without any one category, without the five brands of the agency disclosure, and with list position excluded or controlled. When these three models were handed the decision, they chose brands they name prominently. This is what P0 and P1 of the Tri-System framework predict at the model step (Section 1.2, reading 1): one prominence drives both naming and the single pick, and the pick reinforces the brands already prominent. A FALSIFIED H1 would have been evidence against both; this result is consistent with them and, as Section 7 says, does not test P2–P4, which concern people.

**The pick is very concentrated.** In LIST, cars and skincare drew only {{conc_LIST_cars_distinct}} and {{conc_LIST_skincare_distinct}} distinct brands across all models and calls, and every model chose Toyota for briefs N and V in every cars LIST call. The permutation test was built for this case (Section 4.1), but the effective sample is a few brands per category, not hundreds of calls. The briefs move the pick within the top of the category: Ū_P is lower for the quality brief (LIST {{brief_LIST_Q}}) than for the no-preference and value briefs ({{brief_LIST_N}}, {{brief_LIST_V}}), consistent with the picks of descriptive 1: under "best quality, price is not a concern" the models chose brands such as Rolls-Royce, SkinCeuticals and Pat McGrath Labs, which are not the most-named brands of their categories.

**Ranking.** H3 and H4 were confirmed by their rules, and H4's direction is the opposite of what the programme's measurement result predicted (Section 2: FALSIFIED expected under "Ranking is part of Presence"). The Stage 1 text fixed how to read this: a CONFIRMED H4 is weak evidence, because of low power and an upward bias of OR_R when Presence is measured with noise (Section 4.3), and is "a reason to revisit [Ranking's status], not a revision" (Section 7). The sensitivities strengthen the caution: within any single model, and without any one of three categories, H4 is MARGINAL. Ranking therefore stays reported as part of Presence; the result is a reason for a dedicated, adequately powered test of whether a brand's place in model lists predicts the single pick beyond how often it is named.

**Order.** The position test reads order-sensitive by its pre-set rule, and that is the result. Its size is small (d̄ = {{H5_d}} against {{H5_null}}); its direction is the same in all three models (each model's d̄ lies below its own null mean, so chosen brands sit slightly earlier in the list than the design alone would put them), although it reaches p < .05 only for Carbon and Astra; and the edges of the list (first and last thirds) drew more choices than the middle third, while position 1 alone did not. Published agent studies report strong position effects with product listings (Allouah et al. 2025); with brand names only and a balanced design, the effect here is detectable but small, and it does not carry the Presence result, which holds with the first and last positions excluded.

**What Section 7's pre-set readings say.** Reading (a) applies when H1 is CONFIRMED and H4 is not; here H4 is CONFIRMED, so (a) does not apply as written. Reading (c) applies when choices are unstable across models, briefs or orders, H5 order-sensitive among its signs; H5 is order-sensitive, while model agreement on the modal pick is {{agree_LIST}} of cells in LIST. Both readings lead to the same consequence for the AIAS score: choice is not proposed as a new component. **[TO CONFIRM: the author's reading of Section 7 for this pattern (H1 and H4 CONFIRMED, H5 order-sensitive with a small effect).]**

**Limitations.** Those of Section 7.1 stand, and three are sharpened by the data. (1) Stated choice only. (2) The panel is three models in one 72-hour window; two of them differ from the orientation note, and model updates may change the picks. (3) Predictor and choice come from the same models; the own-model descriptive that would show how much of the link is a model agreeing with itself was not computed (Section 11.4). (4) Concentration: a few brands per category carry the result. (5) H4's evidence is weak by design and fragile in the sensitivities. (6) The OPEN condition sent a fifth of choices outside the registry ({{open_other_share}}; in cars, Lexus), so registries built for recall miss part of what models choose freely.

**Next link.** Whether AI choice predicts demand (chosen → bought) is tested elsewhere in the programme, with search interest and, from a licensed source only, sales rank.

---

## Declarations

### Conflict of interest

{{STAGE1:The author is Director|Apart from the employment}}

Apart from the employment declared above, the author holds no shares, paid position or patent in any entity whose interests the results could affect. **[TO CONFIRM: whether Third System has been formed by the date of this report; Stage 1 committed to declaring it here if so.]**

### Funding

Self-funded.

### Ethics

Not applicable; no human subjects. No purchase was made and no seller, retailer or brand was contacted.

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.

### Data availability

The locked protocol, code and probe file are on OSF (project ec6wh, folder v46-stage1-lock; https://osf.io/ec6wh), with git tag `v0.46-stage1-ipa`. The raw answers, coded choices, re-measured predictors, budget state, run logs, the results file and DEVIATIONS Entries 1–9 were deposited in the same folder on 28 Nov 2026 (receipt verified by SHA-256). The scorer and this report's filler script are in the repository at the commits named above.

---

{{STAGE1:## References|## Appendix A}}

{{STAGE1:## Appendix A|## Change log}}

## Change log (Stage 2)

- **r0 (28 Nov 2026), DRAFT.** First full draft by the AI assistant: Stage 1 r10 Sections 1–9, references and Appendix A inserted unchanged by script; Sections 10–14 new; every number in them from `fill_stage2_v0_46.py`. Not reviewed by the author.
