---
title: "Three-Week Stability of AI Brand Presence on the Newest Flagship Models"
subtitle: "A Pre-Registered Retest Wave (t5) of the Five-Category Omnibus (AIAS™ v0.45)"
date: "{{MONTH}}"
mainfont: "Carlito"
fontsize: 11pt
geometry: [letterpaper, margin=1in]
header-includes: |
  \usepackage{setspace}
  \usepackage{float}
  \usepackage{caption}
  \usepackage{needspace}
  \setstretch{1.36}
  \setlength{\parskip}{8pt}
  \setlength{\parindent}{0pt}
  \renewcommand{\maketitle}{}
  \widowpenalty=10000
  \clubpenalty=10000
  \renewcommand{\topfraction}{0.9}
  \renewcommand{\bottomfraction}{0.8}
  \makeatletter\def\fps@figure{tbp}\makeatother
  \usepackage{booktabs}
  \usepackage{array}
  \renewcommand{\textfraction}{0.07}
  \renewcommand{\floatpagefraction}{0.8}
  \makeatletter\setlength{\@fptop}{0pt}\makeatother
---

\begin{titlepage}
\setstretch{1.0}
\setlength{\parskip}{0pt}
\begin{center}

{\LARGE \textbf{Three-Week Stability of AI Brand Presence on the Newest Flagship Models}}\\[8pt]

{\large A Pre-Registered Retest Wave ($t_5$) of the Five-Category Omnibus (AIAS™ v0.45)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registration: \texttt{ {{PREREG_TAG}} } (commit \texttt{ {{PREREG_COMMIT}} }; deposited on OSF before the first $t_5$ call)\\
Data and code: OSF \texttt{ {{DEPOSIT}} }\\
{% if SYNTHETIC %}
\vspace{18pt}
\fbox{\parbox{0.85\textwidth}{\centering\textbf{SYNTHETIC REHEARSAL, NOT RESULTS.} Every number in this document was computed from invented answers in the locked $t_5$ schema (rehearsal case {{CASE_ID}}). No model was asked anything.}}\\
{% endif %}

\end{center}
\end{titlepage}

# Abstract {-}

{% if SYNTHETIC %}
**SYNTHETIC REHEARSAL, NOT RESULTS (case {{CASE_ID}}).**
{% endif %}
Brand measures read from the answers of large language models can serve as a tracking metric only if they hold still when nothing about the brands has changed. This pre-registered study repeats the AIAS programme's fourth wave ($t_4$, v0.42) three weeks later, unchanged: the same 142 questions about 112 brands in five categories (audiophile headphones, skincare, cosmetics, automotive and premium spirits), asked of the same three model IDs (Claude Fable 5.2, GPT-6 Astra and Gemini 4 Argon) with the same design, 876 calls in all. {{MC_ANSWERED}} of the 876 calls of the fifth wave ($t_5$) were answered, {{GAP_DAYS}} days after $t_4$ at the median.
{% switch CASE_PRES %}
{% case CONFIRMED %}
Recall Presence ordered brands at $t_5$ as it did at $t_4$ (`H_Stab_Presence` CONFIRMED: pooled within-category $\rho$ = {{PRES_RHO}}, 95% interval {{PRES_CI_LO}} to {{PRES_CI_HI}}, p {{PRES_P}}, n = {{PRES_N}}{{PRES_PANEL_NOTE}}).
{% case PARTIAL %}
The $t_5$ Presence ordering fell between the pre-registered bars (`H_Stab_Presence` PARTIAL: pooled within-category $\rho$ = {{PRES_RHO}}, 95% interval {{PRES_CI_LO}} to {{PRES_CI_HI}}, p {{PRES_P}}, n = {{PRES_N}}{{PRES_PANEL_NOTE}}), so the confirmation rule of $\rho \geq 0.70$ with p < .05 was missed.
{% case FALSIFIED %}
Recall Presence changed its brand order within three weeks (`H_Stab_Presence` FALSIFIED: pooled within-category $\rho$ = {{PRES_RHO}}, 95% interval {{PRES_CI_LO}} to {{PRES_CI_HI}}, n = {{PRES_N}}{{PRES_PANEL_NOTE}}, below the falsification bar of 0.50).
{% case UNDETERMINED %}
`H_Stab_Presence` was UNDETERMINED: {{PRES_WHY}}.
{% endswitch %}
{% switch CASE_DRIFT %}
{% case CONFIRMED %}
Runs from different waves agreed with each other nearly as closely as runs from the same wave or more (`H_Stab_Drift` CONFIRMED: ratio of cross-wave to within-wave agreement {{DRIFT_SR}}, at or above 0.90, exact p {{DRIFT_P}}{{DRIFT_PANEL_NOTE}}), so no change beyond run-to-run noise was found.
{% case PARTIAL_MOVED %}
Runs from different waves agreed less than runs from the same wave by more than noise allows, though by less than the drift test's falsification rule (`H_Stab_Drift` PARTIAL: ratio of cross-wave to within-wave agreement {{DRIFT_SR}}, exact p {{DRIFT_P}}{{DRIFT_PANEL_NOTE}}).
{% case PARTIAL_OPEN %}
Runs from different waves did not differ from runs of the same wave at p < .05, and the drift test did not clear its no-drift rule (`H_Stab_Drift` PARTIAL: SR {{DRIFT_SR}}, exact p {{DRIFT_P}}{{DRIFT_PANEL_NOTE}}), so movement beyond run-to-run noise is not ruled out.
{% case FALSIFIED %}
Runs from different waves agreed less than runs from the same wave by more than noise allows (`H_Stab_Drift` FALSIFIED: ratio {{DRIFT_SR}}, exact p {{DRIFT_P}}{{DRIFT_PANEL_NOTE}}), which is a change in the brand order a reader would notice.
{% case UNDETERMINED_NOISE %}
`H_Stab_Drift` was UNDETERMINED because runs of the same wave agreed too little (mean within-wave $\rho$ = {{DRIFT_W}}, below the floor of 0.30) to judge drift.
{% case UNDETERMINED_PANEL|UNDETERMINED_PAIR %}
`H_Stab_Drift` was UNDETERMINED: {{DRIFT_WHY}}.
{% endswitch %}
{% switch CASE_PHI %}
{% case CONFIRMED %}
Consistency ($\varphi$) kept its brand order (`H_Stab_Consistency` CONFIRMED: $\rho$ = {{PHI_RHO}}, p {{PHI_P}}, n = {{PHI_N}}).
{% case PARTIAL %}
Consistency ($\varphi$) fell between its bars (`H_Stab_Consistency` PARTIAL: $\rho$ = {{PHI_RHO}}, p {{PHI_P}}, n = {{PHI_N}}).
{% case FALSIFIED %}
Consistency ($\varphi$) did not keep its brand order (`H_Stab_Consistency` FALSIFIED: $\rho$ = {{PHI_RHO}}, below the bar of 0.30, n = {{PHI_N}}).
{% case UNDETERMINED_FLOOR|UNDETERMINED_PANEL %}
`H_Stab_Consistency` was UNDETERMINED: {{PHI_WHY}}.
{% endswitch %}
{% switch CASE_SEARCH %}
{% case CONFIRMED|PARTIAL|FALSIFIED %}
With each provider's web search on, the same test gave $\rho$ = {{S_RHO}} (`H_Stab_Search_Presence` {{CASE_SEARCH}}{{S_PANEL_NOTE}}).
{% case UNDETERMINED %}
The search-on retest was UNDETERMINED: {{S_WHY}}.
{% endswitch %}
{% switch CASE_SQ %}
{% case SAME %}
{% case DIFFERS %}
Under the declared sensitivity analysis S-Q (typographic apostrophes read as straight ones; DEVIATIONS Entry 2), {{SQ_DIFF_PHRASE}} reported as coding-sensitive; the primary coding decides every verdict.
{% endswitch %}
{{PARTS_ABSTRACT}} The paper reports one verdict per part and no composite.

**Keywords:** AI availability; brand availability; AIAS; pre-registration; large language models; test--retest reliability; short-term stability; model drift; brand recall; consistency

**JEL codes:** M31; L86, L15, D83, M37

**Paper status:** Pre-registered prospective retest (tag `{{PREREG_TAG}}`, revision r1, deposited on OSF before the first $t_5$ call); {{MC_ANSWERED}} of 876 design calls answered; {{DEV_STATUS}} Part of the AIAS measurement programme.

# 1. Introduction

AI Availability, the discoverability and representation of a brand in the outputs of large language models, has been proposed as a third measurable layer of brand availability (González Castro, 2026a), beside the Mental and Physical Availability of the Ehrenberg-Bass tradition (Sharp, 2010; Romaniuk & Sharp, 2022). The AIAS programme measures it under a versioned protocol. Presence is whether and how often models name a brand (Methodology v1.6, SSRN 6816340). Consistency is whether the models of a panel agree about a brand, measured by the dispersion statistic $\varphi$ (Methodology v1.8, SSRN 6963359).

The fourth wave ($t_4$, v0.42) moved the programme to the newest generally available flagship of each provider and asked the five-category omnibus of 112 brands on 11 November 2026 (UTC). It also measured how much the new models' answers vary from one run to the next. A tracking metric needs a second property that one wave cannot show. When nothing about the brands has changed, a second measurement a few weeks later should give the same brand order, and any difference should be no larger than the difference between two runs of the same wave.

This study is that second measurement. It repeats $t_4$ three weeks later without change and tests four things: whether recall Presence keeps its brand order (primary), whether $\varphi$ keeps its order, whether the cross-wave difference exceeds run-to-run noise (an exact test over every way to split each model's six runs between the waves), and whether the Presence order holds with web search on. It also reports, for each of AIAS's six parts, where its $t_4 \rightarrow t_5$ verdict comes from: Ranking's retest belongs to the Ranking redesign (v1.14), Grounding's leg runs here only if that component's gate allows it, and Coverage and Sentiment cannot be measured at $t_5$. The answers are the retest corpus for those studies as well.

# 2. Method

## 2.1 Design

The design is $t_4$'s (v0.42, pre-registration r2), repeated without change. The probe file is a byte copy of $t_4$'s (142 lines: 112 brand questions, Phase A; 30 category questions, Phase B; SHA-256 `7aa246ee...23aa`). Each of the three models was asked the 30 category questions without search (S0) in three runs, the 112 brand questions once without search, and the 30 category questions with the provider's own web search (S1) in three runs: 3 $\times$ (90 + 112 + 90) = 876 calls, in that order, so that a budget stop could only cut search-on runs. Each call was independent. Decoding was left at provider defaults with a 16,384-token output cap; Claude Fable 5.2 was called through Anthropic's Message Batches API and the other two synchronously, as at $t_4$. The acquisition script was generated from the code $t_4$ ran (tag `v0.42-prereg-r1`), and unit tests compare its call functions, retry policy, batch path and record builder with that source.

## 2.2 Coding

Both waves were coded by v0.42's certified coder, imported unchanged and pinned by its git blob. Claude Sonnet 4.5, the recognition judge for the premium-spirits brand questions (v0.23) since $t_1$, retired on 30 November 2026 and was not served to the programme's current organization. Its pre-registered successor, Claude Sonnet 5.5, had to pass a parity check (J1) against Sonnet 4.5's codes before it coded any $t_5$ answer: {{J1_SENTENCE}} The successor's codes for the 72 $t_4$ answers are used for $t_4$ in every comparison of recognition and P, so one judge codes both waves.

## 2.3 Measures

Recall Presence $\hat\pi_{b}$ is the share of a brand's category-question answers that name it, pooled over the panel's models and runs, with the answered calls as denominator. $\varphi$ is the v1.8 dispersion statistic over the three models, averaged over the runs whose partition is defined. Agreement of two brand orders is $\rho_{pw}$: Pearson's r of within-category average ranks centred on each category's mean rank, pooled over brands, so that a brand is compared only with brands of its own category. The permutation p is one-sided, shuffling $t_5$ values within category (10,000 draws); intervals are percentile bootstrap intervals over brands resampled within category (10,000 resamples). Seeds were fixed before $t_4$ existed: 450041, 450043, 450044, 450045 and 450046.

## 2.4 Hypotheses and decision rules

| Test | Statistic | CONFIRMED | FALSIFIED | UNDETERMINED |
|:----------------|:------------------------|:--------------------|:--------------|:--------------------|
| `H_Stab_Presence` (primary) | $\rho_{pw}(\hat\pi_{t_4}, \hat\pi_{t_5})$, S0, 112 brands | $\rho \geq 0.70$ and p < .05 | $\rho$ < 0.50 | fewer than 2 models kept at both waves |
| `H_Stab_Consistency` | $\rho_{pw}(\varphi_{t_4}, \varphi_{t_5})$, S0 | $\rho \geq 0.50$ and p < .05 | $\rho$ < 0.30 | n < 40, or a model dropped |
| `H_Stab_Drift` | SR = mean cross-wave $\div$ mean within-wave run-pair $\rho_{pw}$; exact p over 8,000 splits | p $\geq$ .05 and SR $\geq$ 0.90 | p < .05 and SR < 0.75 | within-wave $\rho$ < 0.30, a pair incomputable, or fewer than 2 models |
| `H_Stab_Search_Presence` | as the primary test, S1 | $\rho \geq 0.70$ and p < .05 | $\rho$ < 0.50 | fewer than 2 models kept in S1 |

Table: Pre-registered tests and decision rules (pre-registration §2). PARTIAL is every result between a test's confirmation and falsification rules. $\alpha$ = .05 per test, with no multiplicity correction.

`H_Stab_Drift` separates two kinds of stability. Presence can keep its order above 0.70 while the order still moved more than run-to-run noise. For each model the six runs (three per wave) give 15 run pairs. If nothing changed beyond noise, the six runs are exchangeable between the waves, so every split of each model's six runs into two groups of three (20 per model, 8,000 for three models) is enumerated, and p is the share of splits whose within-minus-cross difference D is at least the observed one.

**The six parts.** Presence and Consistency take their verdicts from the tests above. Ranking's retest is v1.14's `H3_Retest_Reliability`, carried here with its source file and not re-tested. Grounding, Coverage and Sentiment have a component leg: the component's locked score at both waves, compared by $\rho_{pw}$, with a verdict only if that component's own gate is PASS or MARGINAL (CONFIRMED if $\rho \geq 0.50$ and p < .05; FALSIFIED if $\rho$ < 0.30; UNDETERMINED if n < 30). No composite is formed.

## 2.5 Manipulation checks, gates and missing data

Scoring halts unless every $t_5$ prompt equals $t_4$'s for its probe ID (G1), the acquisition code equals $t_4$'s (G2), and $\hat\pi$ and $\varphi$ recomputed here from $t_4$'s coded tables equal v0.42's published brand table exactly (G3). A model with fewer than 90% of its calls answered in a condition is dropped from that condition; the tests use the models kept at both waves. No value is imputed.

## 2.6 Pre-registration and deviations

The pre-registration was written before any $t_4$ answer existed (r0, 10 November 2026), revised for cost figures, code provenance, logistics and the J1 procedure, with no hypothesis, threshold, test or seed changed (r1, 11 November), locked as tag `{{PREREG_TAG}}` and deposited on OSF before the first $t_5$ call. {{DEV_SENTENCE}}

# 3. Results

{% if SYNTHETIC %}
**SYNTHETIC REHEARSAL, NOT RESULTS.** The values below come from invented answers (case {{CASE_ID}}: {{CASE_DESC}}).
{% endif %}

## 3.1 Collection, gates and manipulation checks

The $t_5$ calls ran from {{WIN_FIRST}} to {{WIN_LAST}} UTC ({{WIN_HOURS}} hours); {{MC_ANSWERED}} of 876 were answered. The median search-off call came {{GAP_DAYS}} days after $t_4$'s (pre-registered range 14 to 35 days){% if GAP_OUT %}; it fell outside that range and is flagged (MC_Gap; no verdict changes){% endif %}. {{EXCL_SENTENCE}} Every $t_5$ prompt equalled $t_4$'s (G1: {{G1_OTHER}} calls with another prompt). {{G2_SENTENCE}} {{G3_SENTENCE}} {{SERVED_SENTENCE}} Recorded spend on the $t_5$ calls was US${{BUDGET_USD}}, with a judge reserve of US${{RESERVE_USD}}, under the US${{CAP_USD}} cap. The locked coder does not log the recognition judge's usage, so the judge's cost is an estimate only; it is not part of the recorded spend. {{BUDGET_EVENTS_SENTENCE}}

## 3.2 Recall Presence over three weeks (`H_Stab_Presence`)

{% switch CASE_PRES %}
{% case CONFIRMED %}
Brands kept their Presence order from $t_4$ to $t_5$: $\rho_{pw}$ = {{PRES_RHO}} (95% interval {{PRES_CI_LO}} to {{PRES_CI_HI}}; permutation p {{PRES_P}}; n = {{PRES_N}}), above the bar of 0.70. **`H_Stab_Presence` is CONFIRMED.**
{% case PARTIAL %}
Brands kept part of their Presence order: $\rho_{pw}$ = {{PRES_RHO}} (95% interval {{PRES_CI_LO}} to {{PRES_CI_HI}}; permutation p {{PRES_P}}; n = {{PRES_N}}), between the falsification bar of 0.50 and the confirmation rule. **`H_Stab_Presence` is PARTIAL.**
{% case FALSIFIED %}
Brands changed their Presence order: $\rho_{pw}$ = {{PRES_RHO}} (95% interval {{PRES_CI_LO}} to {{PRES_CI_HI}}; n = {{PRES_N}}), below the falsification bar of 0.50. **`H_Stab_Presence` is FALSIFIED.**
{% case UNDETERMINED %}
**`H_Stab_Presence` is UNDETERMINED:** {{PRES_WHY}}.
{% endswitch %}
{% if PRES_REDUCED %}
The test ran on the reduced panel of the models kept at both waves ({{PRES_MODELS}}).
{% endif %}
{% if PRES_HAS %}
The level of Presence moved by $\Delta$ = {{PRES_DELTA}} (mean of $t_5$ minus $t_4$; 95% interval {{PRES_DCI_LO}} to {{PRES_DCI_HI}}). The uncentred correlation used by v0.41 was {{PRES_RHO_U}}, and the Presence score P (recognition and recall combined, {{P_JUDGE_NOTE}}) gave $\rho_{pw}$ = {{P_RHO}} over {{P_N}} brands.
{% endif %}

{{TABLE_PRES_MODEL}}

Table: Presence retest by model and by category, search off. Per-model rows use each model's own $\hat\pi$; per-category rows are Spearman's $\rho$ within the category. A dash marks a model not kept at both waves. $\rho^{*}$ (defined with Table 5) is descriptive and can exceed 1 when a model's run-to-run reliability is low.

![Recall Presence of each brand at $t_4$ and $t_5$, search off, pooled over the models kept at both waves.{{FIG_SYN}}]({{FIG1}}){width=82%}

## 3.3 Consistency over three weeks (`H_Stab_Consistency`)

{% switch CASE_PHI %}
{% case CONFIRMED %}
$\varphi$ kept its brand order: $\rho_{pw}$ = {{PHI_RHO}} (95% interval {{PHI_CI_LO}} to {{PHI_CI_HI}}; p {{PHI_P}}; n = {{PHI_N}} brands with $\varphi$ defined at both waves). **`H_Stab_Consistency` is CONFIRMED.**
{% case PARTIAL %}
$\varphi$ kept part of its brand order: $\rho_{pw}$ = {{PHI_RHO}} (95% interval {{PHI_CI_LO}} to {{PHI_CI_HI}}; p {{PHI_P}}; n = {{PHI_N}}). **`H_Stab_Consistency` is PARTIAL.**
{% case FALSIFIED %}
$\varphi$ changed its brand order: $\rho_{pw}$ = {{PHI_RHO}} (95% interval {{PHI_CI_LO}} to {{PHI_CI_HI}}; n = {{PHI_N}}), below the bar of 0.30. **`H_Stab_Consistency` is FALSIFIED.**
{% case UNDETERMINED_FLOOR|UNDETERMINED_PANEL %}
**`H_Stab_Consistency` is UNDETERMINED:** {{PHI_WHY}}.
{% endswitch %}
{{PHI_PART_SENTENCE}}

\needspace{16\baselineskip}
## 3.4 Change beyond run-to-run noise (`H_Stab_Drift`)

{% switch CASE_DRIFT %}
{% case CONFIRMED %}
Runs of different waves agreed nearly as well as runs of the same wave or better: mean within-wave $\rho_{pw}$ {{DRIFT_W}}, mean cross-wave {{DRIFT_X}}, ratio SR = {{DRIFT_SR}} (at or above 0.90), D = {{DRIFT_D}}, exact p {{DRIFT_P}} over {{DRIFT_SPLITS}} splits. **`H_Stab_Drift` is CONFIRMED:** no drift beyond run-to-run noise.
{% case PARTIAL_MOVED %}
Mean within-wave $\rho_{pw}$ was {{DRIFT_W}} and mean cross-wave {{DRIFT_X}} (SR = {{DRIFT_SR}}, D = {{DRIFT_D}}, exact p {{DRIFT_P}} over {{DRIFT_SPLITS}} splits). Runs of different waves agreed less than runs of the same wave by more than noise allows, but SR stayed at or above the falsification rule's 0.75. **`H_Stab_Drift` is PARTIAL.**
{% case PARTIAL_OPEN %}
Mean within-wave $\rho_{pw}$ was {{DRIFT_W}} and mean cross-wave {{DRIFT_X}} (SR = {{DRIFT_SR}}, D = {{DRIFT_D}}, exact p {{DRIFT_P}} over {{DRIFT_SPLITS}} splits). The difference was not significant at .05, but SR fell below the 0.90 the no-drift rule requires, so movement beyond run-to-run noise is not ruled out. **`H_Stab_Drift` is PARTIAL.**
{% case FALSIFIED %}
Runs of different waves agreed less than runs of the same wave: mean within-wave $\rho_{pw}$ {{DRIFT_W}}, mean cross-wave {{DRIFT_X}}, SR = {{DRIFT_SR}}, D = {{DRIFT_D}}, exact p {{DRIFT_P}} over {{DRIFT_SPLITS}} splits. **`H_Stab_Drift` is FALSIFIED:** the brand order drifted beyond run-to-run noise.
{% case UNDETERMINED_NOISE %}
Runs of the same wave agreed too little to judge drift (mean within-wave $\rho_{pw}$ {{DRIFT_W}}, below 0.30). **`H_Stab_Drift` is UNDETERMINED.**
{% case UNDETERMINED_PANEL|UNDETERMINED_PAIR %}
**`H_Stab_Drift` is UNDETERMINED:** {{DRIFT_WHY}}.
{% endswitch %}
{% if DRIFT_REDUCED %}
The test ran on the reduced panel of the models kept at both waves ({{DRIFT_MODELS}}), so the exact test enumerated {{DRIFT_SPLITS}} splits instead of 8,000.
{% endif %}

{{TABLE_DRIFT}}

Table: Within-wave and cross-wave agreement of single runs, search off, by model (rates k/n). W: mean over the 6 within-wave run pairs; X: mean over the 9 cross-wave pairs; D = W $-$ X; SR = X $\div$ W. The 6 $\times$ 6 matrices are in the Appendix.

![Agreement of single runs within and across waves, by model.{{FIG_SYN}}]({{FIG2}}){width=82%}

## 3.5 Presence with web search on (`H_Stab_Search_Presence`)

{% switch CASE_SEARCH %}
{% case CONFIRMED|PARTIAL|FALSIFIED %}
With each provider's web search on, $\rho_{pw}$ = {{S_RHO}} (95% interval {{S_CI_LO}} to {{S_CI_HI}}; p {{S_P}}; n = {{S_N}}). **`H_Stab_Search_Presence` is {{CASE_SEARCH}}.** Search-on answers depend on what the web said on the day, so this measures the stability of model plus search results over three weeks; it does not change the primary verdict.
{% case UNDETERMINED %}
**`H_Stab_Search_Presence` is UNDETERMINED:** {{S_WHY}}.
{% endswitch %}
{% if S_REDUCED %}
The test ran on the reduced panel of the models kept in the search-on condition at both waves ({{S_MODELS}}).
{% endif %}

\needspace{16\baselineskip}
## 3.6 The six parts

{{TABLE_PARTS}}

Table: Where each part's $t_4 \rightarrow t_5$ verdict comes from (pre-registration §2.6). No composite is formed.

{{RANKING_SENTENCE}}

\needspace{16\baselineskip}
## 3.7 Pre-registered descriptives

{{TABLE_REL}}

Table: Run-to-run reliability by model, condition and wave: rel1 (one run against another) and rel3 (three runs pooled). The search-off rel3 values give the disattenuated per-model Presence retest of Table 2, $\rho^{*}$ = $\rho$ $\div$ $\sqrt{\text{rel3}_{t_4} \cdot \text{rel3}_{t_5}}$.

{{FLOOR_SENTENCE}} {{RECOG_SENTENCE}} {{SEARCH_SENTENCE}} Recorded spend on the model calls was US${{COST_T4}} at $t_4$ and US${{COST_T5}} at $t_5$.

## 3.8 Sensitivity S-Q: typographic apostrophes

{% switch CASE_SQ %}
{% case SAME %}
Before $t_5$ the pre-registrant added a declared sensitivity analysis (DEVIATIONS Entry 2): the same coder and scorer after typographic single quotes (U+2019, U+2018) in both waves' answers are mapped to the straight apostrophe the registry names use. It changed {{SQ_CELLS_T5}} brand-answer cells at $t_5$ ({{SQ_CURLY_T5}} answers held such a quote) and left every verdict label unchanged (Appendix table). The primary coding decides every verdict.
{% case DIFFERS %}
Before $t_5$ the pre-registrant added a declared sensitivity analysis (DEVIATIONS Entry 2): the same coder and scorer after typographic single quotes (U+2019, U+2018) in both waves' answers are mapped to the straight apostrophe the registry names use. It changed {{SQ_CELLS_T5}} brand-answer cells at $t_5$ ({{SQ_CURLY_T5}} answers held such a quote), and {{SQ_DIFF_PHRASE}} reported as coding-sensitive. The primary coding decides every verdict.
{% endswitch %}

# 4. Discussion

{% switch HEADLINE %}
{% case HOLD %}
Three weeks on the same three model IDs left the brand order of AI Presence where it was. The order held well above the programme's stability bar, and the exact test found no change between the waves larger than the difference between two runs of the same week, which is the property a tracking metric needs first. It also gives a yardstick: a change between two waves of these models is worth reading only when it is larger than the run-to-run differences reported in §3.4 and §3.7. The yardstick has limits, though. Three weeks is a short gap on unchanged IDs, so whether the order survives a longer one, or a vendor's update behind an undated ID, is the question $t_6$ asks.
{% case HOLD_MOVED %}
{% switch CASE_DRIFT %}
{% case PARTIAL_MOVED|FALSIFIED %}
The brand order of AI Presence held above the programme's stability bar over three weeks, and the exact drift test still found more movement than two runs of the same week show. Both results stand together. The order a reader sees is stable enough to track, and part of what changes between waves is a change in the models' answers that a single wave's noise floor does not cover. A reader comparing two waves should therefore allow for more than the within-wave range.
{% case PARTIAL_OPEN %}
The brand order of AI Presence held above the programme's stability bar over three weeks. The drift test found no difference between the waves beyond run-to-run noise at p < .05, but its ratio fell below the 0.90 its no-drift rule requires, so movement beyond run-to-run noise is not ruled out (§3.4). A reader comparing two waves should not yet take the within-wave range as the whole of the noise; $t_6$ asks again.
{% endswitch %}
{% case HOLD_NODRIFT %}
The brand order of AI Presence held above the programme's stability bar over three weeks. Whether it moved more than run-to-run noise could not be decided on these data (§3.4), so the size of a change between two waves that a reader can treat as noise is not known from this study; $t_6$ asks again.
{% case PARTIAL %}
Over three weeks the brand order of AI Presence held in part. It stayed related to the $t_4$ order but agreed with it less closely than the stability bar the programme set before $t_4$ existed requires. {{DRIFT_DISCUSS}}; until $t_6$ separates short-term noise from a slower change, a single wave should be read with that uncertainty attached.
{% case BROKE %}
Within three weeks, on the same three model IDs, the agreement between the $t_4$ and $t_5$ brand orders of AI Presence fell below the falsification bar. {{DRIFT_DISCUSS}}. On these data a single wave of these models cannot stand in for the next one. The result applies to these models as served under their IDs; a vendor may change the model behind an undated ID, and the served-model check cannot see a change the vendor does not disclose.
{% case UNDET %}
The primary test could not be decided on these data. The reasons are in §3.1 and §3.2. The other tests are reported as pre-registered and carry no weight for the primary question.
{% endswitch %}

{% switch CASE_PHI %}
{% case CONFIRMED %}
Consistency kept its brand order too (§3.3), though less tightly than Presence and over fewer brands, because $\varphi$ is defined only where the three models' answers allow it. That's a reason to read a single brand's Consistency with more care than its Presence.
{% case PARTIAL %}
Consistency held in part (§3.3); $\varphi$ is computed from three models only, and fewer brands enter its test than Presence's.
{% case FALSIFIED %}
Consistency did not keep its brand order over three weeks (§3.3), which limits what a single wave's Consistency score can say.
{% case UNDETERMINED_FLOOR|UNDETERMINED_PANEL %}
Consistency could not be tested on these data (§3.3).
{% endswitch %}

# 5. Limitations

The same model IDs are no proof of the same models: `gpt-6-astra` and `gemini-4-argon` are undated IDs, and a vendor can change the model behind an ID between waves. Three runs per wave estimate run-to-run noise coarsely, and the exact drift test has a smallest attainable p of {{DRIFT_PMIN}}. Search-on answers depend on the web on the day and are reproducible only as recorded. The recognition judge changed between the coding of $t_4$ and $t_5$; J1 bounds the effect, and {{P_JUDGE_LIMIT}}. $t_5$ falls in early December, so a seasonal change in what the web says can enter the search-on answers, and the study cannot separate season from drift. One market and language (US English) and five categories chosen in May 2026 are covered. Two waves three weeks apart cannot separate short-term noise from a slow trend; the three-month wave $t_6$ is planned for that.

# Declarations {-}

## Conflict of interest {-}

The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study re-asks questions against brand registries fixed in earlier phases (v0.19--v0.23); it performs no new brand selection, and each registry carries its source-phase conflict-of-interest handling forward unchanged. Two items of record apply. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands (Harman International, audio systems; Samsung SDI, battery cells; Samsung Display, infotainment), characterized in the source phase as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B). In the audiophile-headphones registry, AKG was substituted with Denon before the v0.19 pre-registration lock because AKG's parent, Harman International, is a Samsung subsidiary. Correction (November 10, 2026): Harman International, a Samsung subsidiary since March 2017, completed its acquisition of Masimo's Sound United brands, Denon included, on September 23, 2025. Denon, substituted for AKG before the v0.19 lock, was therefore already a Samsung-group brand, and the v0.19 headphones registry includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. Cheil Worldwide, a marketing company of the Samsung group in which Samsung Electronics holds 28.43%, or its agency Iris has done advertising, public-relations or search-marketing work for five registry brands: Chevrolet (for GM Korea, 2017), BMW (UK consumer public relations, 2018), Bentley (experiential agency of record in the Americas from 2021), Jack Daniel's (UK digital agency from 2022, since replaced) and Eucerin (search marketing for Beiersdorf from 2024) (conflict-of-interest screen of v0.62, DEVIATIONS Entry 0, Part F). Acquisition, coding and scoring are fully automated against the locked registries, and the pre-registration was locked and deposited before any $t_5$ call. Samsung Electronics had no role in the design, conduct, analysis or reporting of this work.

## Funding {-}

Self-funded. No external funding supported this research.

## Ethics {-}

Not applicable; no human subjects. The study queries large language models under their public interfaces.

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.

## Data and code availability {-}

Materials are deposited at OSF, `{{DEPOSIT}}`: the locked pre-registration, its anchor record, the probe file, the cost estimates, the scripts and the lock manifest (`v45/prereg/`, `v45/anchor/`), the J1 record, the $t_5$ raw answers with their search records and usage, the coded tables, the verdicts (`v45_verdicts.json`), the brand table (`v45_unit_table.csv`), the S-Q sensitivity outputs and the figure sources.

# References {-}

González Castro, P. U. (2026a). *AI Availability: Extending Mental and Physical Availability into Algorithmic Retrieval*. SSRN 6659000.

González Castro, P. U. (2026b). *Substrate Pre-Screening, Independent Moderator Pathway, and Phantom Brand Persistence Phase B Extension* (AIAS Methodology v1.6). SSRN 6816340.

González Castro, P. U. (2026c). *A Mean-Independent Consistency Instrument for Cross-Model AI Presence: Redesigning CPC on a Quasi-Binomial Dispersion Basis* (AIAS Methodology v1.8). SSRN 6963359.

González Castro, P. U. (2026d). *Five-Month Stability of AI Brand Consistency and Presence: A Pre-Registered Third Wave on a Retiring Six-Model Panel* (AIAS v0.41). SSRN 7685100; OSF `ec6wh/v41`.

González Castro, P. U. (2026e). *Cross-Generation Stability of AI Brand Presence and Consistency: A Pre-Registered Fourth Wave on the Newest Flagship Model of Each Provider* (AIAS v0.42). OSF `ec6wh/v42`.

Romaniuk, J., & Sharp, B. (2022). *How Brands Grow, Part 2* (Revised ed.). Oxford University Press.

Sharp, B. (2010). *How Brands Grow: What Marketers Don't Know*. Oxford University Press.

\clearpage

# Appendix {-}

{{TABLE_SQ}}

Table: Sensitivity S-Q beside the primary results (DEVIATIONS Entry 2). A test whose label differs is reported as coding-sensitive.

{{TABLE_PAIRS}}
