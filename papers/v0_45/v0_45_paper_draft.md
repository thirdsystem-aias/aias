---
title: "Three-Week Stability of AI Brand Presence on the Newest Flagship Models"
subtitle: "A Pre-Registered Retest Wave (t5) of the Five-Category Omnibus (AIAS™ v0.45)"
date: "December 2026"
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

Pre-registration: \texttt{ v0.45-prereg-r1 } (commit \texttt{ f827d9d }; deposited on OSF before the first $t_5$ call)\\
Data and code: OSF \texttt{ ec6wh/v45 }\\

\end{center}
\end{titlepage}

# Abstract {-}

Brand measures read from the answers of large language models can serve as a tracking metric only if they hold still when nothing about the brands has changed. This pre-registered study repeats the AIAS programme's fourth wave ($t_4$, v0.42) three weeks later, unchanged: the same 142 questions about 112 brands in five categories (audiophile headphones, skincare, cosmetics, automotive and premium spirits), asked of the same three model IDs (Claude Fable 5.2, GPT-6 Astra and Gemini 4 Argon) with the same design, 876 calls in all. 876 of the 876 calls of the fifth wave ($t_5$) were answered, 22.1 days after $t_4$ at the median.
Recall Presence ordered brands at $t_5$ as it did at $t_4$ (`H_Stab_Presence` CONFIRMED: pooled within-category $\rho$ = 0.968, 95% interval 0.925 to 0.983, p < 0.001, n = 112).
Runs from different waves agreed with each other nearly as closely as runs from the same wave or more (`H_Stab_Drift` CONFIRMED: ratio of cross-wave to within-wave agreement 0.997, at or above 0.90, exact p = 0.293), so no change beyond run-to-run noise was found.
Consistency ($\varphi$) kept its brand order (`H_Stab_Consistency` CONFIRMED: $\rho$ = 0.687, p < 0.001, n = 78).
With each provider's web search on, the same test gave $\rho$ = 0.955 (`H_Stab_Search_Presence` CONFIRMED).
Of AIAS's six parts, two have a $t_4 \rightarrow t_5$ result here or carried from their own studies (Presence and Consistency); Ranking is pending its own study; Grounding, Coverage and Sentiment could not be measured at $t_5$. The paper reports one verdict per part and no composite.

**Keywords:** AI availability; brand availability; AIAS; pre-registration; large language models; test--retest reliability; short-term stability; model drift; brand recall; consistency

**JEL codes:** M31; L86, L15, D83, M37

**Paper status:** Pre-registered prospective retest (tag `v0.45-prereg-r1`, revision r1, deposited on OSF before the first $t_5$ call); 876 of 876 design calls answered; deviations: Entries 1 and 2 (ex ante) and Entry 3 (descriptive): the first $t_5$ launch was refused by the one-paid-collection guard before any call, and the unchanged collection command was relaunched at 06:07 UTC on 3 December 2026. Part of the AIAS measurement programme.

# 1. Introduction

AI Availability, the discoverability and representation of a brand in the outputs of large language models, has been proposed as a third measurable layer of brand availability (González Castro, 2026a), beside the Mental and Physical Availability of the Ehrenberg-Bass tradition (Sharp, 2010; Romaniuk & Sharp, 2022). The AIAS programme measures it under a versioned protocol. Presence is whether and how often models name a brand (Methodology v1.6, SSRN 6816340). Consistency is whether the models of a panel agree about a brand, measured by the dispersion statistic $\varphi$ (Methodology v1.8, SSRN 6963359).

The fourth wave ($t_4$, v0.42) moved the programme to the newest generally available flagship of each provider and asked the five-category omnibus of 112 brands on 11 November 2026 (UTC). It also measured how much the new models' answers vary from one run to the next. A tracking metric needs a second property that one wave cannot show. When nothing about the brands has changed, a second measurement a few weeks later should give the same brand order, and any difference should be no larger than the difference between two runs of the same wave.

This study is that second measurement. It repeats $t_4$ three weeks later without change and tests four things: whether recall Presence keeps its brand order (primary), whether $\varphi$ keeps its order, whether the cross-wave difference exceeds run-to-run noise (an exact test over every way to split each model's six runs between the waves), and whether the Presence order holds with web search on. It also reports, for each of AIAS's six parts, where its $t_4 \rightarrow t_5$ verdict comes from: Ranking's retest belongs to the Ranking redesign (v1.14), Grounding's leg runs here only if that component's gate allows it, and Coverage and Sentiment cannot be measured at $t_5$. The answers are the retest corpus for those studies as well.

# 2. Method

## 2.1 Design

The design is $t_4$'s (v0.42, pre-registration r2), repeated without change. The probe file is a byte copy of $t_4$'s (142 lines: 112 brand questions, Phase A; 30 category questions, Phase B; SHA-256 `7aa246ee...23aa`). Each of the three models was asked the 30 category questions without search (S0) in three runs, the 112 brand questions once without search, and the 30 category questions with the provider's own web search (S1) in three runs: 3 $\times$ (90 + 112 + 90) = 876 calls, in that order, so that a budget stop could only cut search-on runs. Each call was independent. Decoding was left at provider defaults with a 16,384-token output cap; Claude Fable 5.2 was called through Anthropic's Message Batches API and the other two synchronously, as at $t_4$. The acquisition script was generated from the code $t_4$ ran (tag `v0.42-prereg-r1`), and unit tests compare its call functions, retry policy, batch path and record builder with that source.

## 2.2 Coding

Both waves were coded by v0.42's certified coder, imported unchanged and pinned by its git blob. Claude Sonnet 4.5, the recognition judge for the premium-spirits brand questions (v0.23) since $t_1$, retired on 30 November 2026 and was not served to the programme's current organization. Its pre-registered successor, Claude Sonnet 5.5, had to pass a parity check (J1) against Sonnet 4.5's codes before it coded any $t_5$ answer: it agreed with Sonnet 4.5's binary code on 100% of 216 earlier answers (DEVIATIONS Entry 1), and it coded the $t_5$ premium-spirits brand answers. The successor's codes for the 72 $t_4$ answers are used for $t_4$ in every comparison of recognition and P, so one judge codes both waves.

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

The pre-registration was written before any $t_4$ answer existed (r0, 10 November 2026), revised for cost figures, code provenance, logistics and the J1 procedure, with no hypothesis, threshold, test or seed changed (r1, 11 November), locked as tag `v0.45-prereg-r1` and deposited on OSF before the first $t_5$ call. DEVIATIONS records the successor judge's J1 result (Entry 1) and the S-Q sensitivity analysis (Entry 2), both written before any $t_5$ call; later entries: Entry 3 (descriptive): the first $t_5$ launch was refused by the one-paid-collection guard before any call, and the unchanged collection command was relaunched at 06:07 UTC on 3 December 2026.

# 3. Results


## 3.1 Collection, gates and manipulation checks

The $t_5$ calls ran from 2026-12-03 06:07 to 2026-12-03 08:36 UTC (2.5 hours); 876 of 876 were answered. The median search-off call came 22.1 days after $t_4$'s (pre-registered range 14 to 35 days). No model was dropped in either condition at either wave. Every $t_5$ prompt equalled $t_4$'s (G1: 0 calls with another prompt). The acquisition code's call functions, retry policy, batch path and record builder equal v0.42's source (G2): the locked unit tests, re-run on the scoring tree on 3 December 2026, passed 67 of 68; the one failure, `test_judge_and_parity_refuse_before_lock`, is expected after the lock, because the tag is on origin and the guard it tests no longer refuses (DEVIATIONS Entry 1). $t_4$'s values recomputed here equalled v0.42's published brand table in every cell (G3). The served model IDs matched $t_4$'s for every model. Recorded spend on the $t_5$ calls was US$72.90, with a judge reserve of US$2.50, under the US$100 cap. The locked coder does not log the recognition judge's usage, so the judge's cost is an estimate only; it is not part of the recorded spend. The budget guard recorded no pause or stop, and every design call was sent (MC_Budget).

## 3.2 Recall Presence over three weeks (`H_Stab_Presence`)

Brands kept their Presence order from $t_4$ to $t_5$: $\rho_{pw}$ = 0.968 (95% interval 0.925 to 0.983; permutation p < 0.001; n = 112), above the bar of 0.70. **`H_Stab_Presence` is CONFIRMED.**
The level of Presence moved by $\Delta$ = −0.003 (mean of $t_5$ minus $t_4$; 95% interval −0.010 to +0.004). The uncentred correlation used by v0.41 was 0.969, and the Presence score P (recognition and recall combined, with one judge at both waves) gave $\rho_{pw}$ = 0.968 over 112 brands.

| Model or category | $\rho$ | $\rho^{*}$ (disattenuated) |
|:---------------------------------|------:|--------------------------:|
| Claude Fable 5.2 | 0.954 | 0.984 |
| GPT-6 Astra | 0.931 | 0.966 |
| Gemini 4 Argon | 0.957 | 0.996 |
| Audiophile headphones (v0.19) | 0.973 |  |
| Skincare (v0.20) | 0.963 |  |
| Cosmetics (v0.21) | 0.985 |  |
| Automotive (v0.22) | 0.980 |  |
| Premium spirits (v0.23) | 0.942 |  |

Table: Presence retest by model and by category, search off. Per-model rows use each model's own $\hat\pi$; per-category rows are Spearman's $\rho$ within the category. A dash marks a model not kept at both waves. $\rho^{*}$ (defined with Table 5) is descriptive and can exceed 1 when a model's run-to-run reliability is low.

![Recall Presence of each brand at $t_4$ and $t_5$, search off, pooled over the models kept at both waves.](/Users/pablou/aias/_worktrees/v0.45-paper/papers/v0_45/figs/fig_01_presence_t4_t5.pdf){width=82%}

## 3.3 Consistency over three weeks (`H_Stab_Consistency`)

$\varphi$ kept its brand order: $\rho_{pw}$ = 0.687 (95% interval 0.453 to 0.835; p < 0.001; n = 78 brands with $\varphi$ defined at both waves). **`H_Stab_Consistency` is CONFIRMED.**
Brands by $\varphi$ partition: at $t_4$ 79 defined, 6 undefined, 25 zero, 2 saturated; at $t_5$ 79 defined, 5 undefined, 27 zero, 1 saturated. The Consistency score C* gave $\rho_{pw}$ = 0.693 over 79 brands.

\needspace{16\baselineskip}
## 3.4 Change beyond run-to-run noise (`H_Stab_Drift`)

Runs of different waves agreed nearly as well as runs of the same wave or better: mean within-wave $\rho_{pw}$ 0.902, mean cross-wave 0.900, ratio SR = 0.997 (at or above 0.90), D = +0.002, exact p = 0.293 over 8,000 splits. **`H_Stab_Drift` is CONFIRMED:** no drift beyond run-to-run noise.

| Model | W | X | D | SR |
|:--------------------|-----:|-----:|------:|-----:|
| Claude Fable 5.2 | 0.915 | 0.903 | +0.012 | 0.987 |
| GPT-6 Astra | 0.900 | 0.905 | −0.005 | 1.006 |
| Gemini 4 Argon | 0.892 | 0.891 | +0.001 | 0.999 |

Table: Within-wave and cross-wave agreement of single runs, search off, by model (rates k/n). W: mean over the 6 within-wave run pairs; X: mean over the 9 cross-wave pairs; D = W $-$ X; SR = X $\div$ W. The 6 $\times$ 6 matrices are in the Appendix.

![Agreement of single runs within and across waves, by model.](/Users/pablou/aias/_worktrees/v0.45-paper/papers/v0_45/figs/fig_02_drift_runs.pdf){width=82%}

## 3.5 Presence with web search on (`H_Stab_Search_Presence`)

With each provider's web search on, $\rho_{pw}$ = 0.955 (95% interval 0.897 to 0.977; p < 0.001; n = 112). **`H_Stab_Search_Presence` is CONFIRMED.** Search-on answers depend on what the web said on the day, so this measures the stability of model plus search results over three weeks; it does not change the primary verdict.

\needspace{16\baselineskip}
## 3.6 The six parts

| Part | Verdict | Source |
|:---------------|------------:|--------------------------------------------------------:|
| Presence | CONFIRMED | `H_Stab_Presence`, this study |
| Consistency | CONFIRMED | `H_Stab_Consistency`, this study |
| Ranking | pending | v1.14 Stage 2 `H3_Retest_Reliability`: not yet available |
| Grounding | not measured | no locked score at both waves |
| Coverage | not measured | no re-ask at $t_5$ (budget, pre-registration §4.5) |
| Sentiment | not measured | no locked Sentiment score on these models |

Table: Where each part's $t_4 \rightarrow t_5$ verdict comes from (pre-registration §2.6). No composite is formed.

Ranking's retest belongs to v1.14 Stage 2, whose output was not yet available when this study was scored; its verdict, source file and SHA-256 are reported when it is (pre-registration §5.5).

\needspace{16\baselineskip}
## 3.7 Pre-registered descriptives

| Model, condition | rel1 $t_4$ | rel3 $t_4$ | rel1 $t_5$ | rel3 $t_5$ |
|:--------------------------------|----------:|----------:|----------:|----------:|
| Claude Fable 5.2, search off | 0.912 | 0.969 | 0.918 | 0.971 |
| Claude Fable 5.2, search on | 0.897 | 0.963 | 0.890 | 0.960 |
| GPT-6 Astra, search off | 0.904 | 0.966 | 0.896 | 0.963 |
| GPT-6 Astra, search on | 0.845 | 0.942 | 0.896 | 0.963 |
| Gemini 4 Argon, search off | 0.880 | 0.956 | 0.904 | 0.966 |
| Gemini 4 Argon, search on | 0.915 | 0.970 | 0.880 | 0.957 |

Table: Run-to-run reliability by model, condition and wave: rel1 (one run against another) and rel3 (three runs pooled). The search-off rel3 values give the disattenuated per-model Presence retest of Table 2, $\rho^{*}$ = $\rho$ $\div$ $\sqrt{\text{rel3}_{t_4} \cdot \text{rel3}_{t_5}}$.

Of the 49 brands below the recall floor at $t_4$, 47 were still below it at $t_5$, and 3 brands above it at $t_4$ fell below it. Share of brands coded recognized: Claude Fable 5.2 97% at $t_4$ and 97% at $t_5$; GPT-6 Astra 99% at $t_4$ and 99% at $t_5$; Gemini 4 Argon 99% at $t_4$ and 98% at $t_5$. Overlap (Jaccard) of each model's 20 most-cited domains between the waves, search on: Claude Fable 5.2 0.43; GPT-6 Astra 0.43; Gemini 4 Argon 1.00. Recorded spend on the model calls was US$67.46 at $t_4$ and US$72.90 at $t_5$.

## 3.8 Sensitivity S-Q: typographic apostrophes

Before $t_5$ the pre-registrant added a declared sensitivity analysis (DEVIATIONS Entry 2): the same coder and scorer after typographic single quotes (U+2019, U+2018) in both waves' answers are mapped to the straight apostrophe the registry names use. It changed 56 brand-answer cells at $t_5$ (359 answers held such a quote) and left every verdict label unchanged (Appendix table). The primary coding decides every verdict.

# 4. Discussion

Three weeks on the same three model IDs left the brand order of AI Presence where it was. The order held well above the programme's stability bar, and the exact test found no change between the waves larger than the difference between two runs of the same week, which is the property a tracking metric needs first. It also gives a yardstick: a change between two waves of these models is worth reading only when it is larger than the run-to-run differences reported in §3.4 and §3.7. The yardstick has limits, though. Three weeks is a short gap on unchanged IDs, so whether the order survives a longer one, or a vendor's update behind an undated ID, is the question $t_6$ asks.

Consistency kept its brand order too (§3.3), though less tightly than Presence and over fewer brands, because $\varphi$ is defined only where the three models' answers allow it. That's a reason to read a single brand's Consistency with more care than its Presence.

# 5. Limitations

The same model IDs are no proof of the same models: `gpt-6-astra` and `gemini-4-argon` are undated IDs, and a vendor can change the model behind an ID between waves. Three runs per wave estimate run-to-run noise coarsely, and the exact drift test has a smallest attainable p of 0.001. Search-on answers depend on the web on the day and are reproducible only as recorded. The recognition judge changed between the coding of $t_4$ and $t_5$; J1 bounds the effect, and P is compared with one judge at both waves. $t_5$ falls in early December, so a seasonal change in what the web says can enter the search-on answers, and the study cannot separate season from drift. One market and language (US English) and five categories chosen in May 2026 are covered. Two waves three weeks apart cannot separate short-term noise from a slow trend; the three-month wave $t_6$ is planned for that.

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

Materials are deposited at OSF, `ec6wh/v45`: the locked pre-registration, its anchor record, the probe file, the cost estimates, the scripts and the lock manifest (`v45/prereg/`, `v45/anchor/`), the J1 record, the $t_5$ raw answers with their search records and usage, the coded tables, the verdicts (`v45_verdicts.json`), the brand table (`v45_unit_table.csv`), the S-Q sensitivity outputs and the figure sources.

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

| Test | Primary | $\rho$ or SR | S-Q | S-Q value | Label |
|:----------------------------|---------:|------------:|---------:|---------:|-----:|
| `H_Stab_Presence` | CONFIRMED | 0.968 | CONFIRMED | 0.968 | same |
| `H_Stab_Consistency` | CONFIRMED | 0.687 | CONFIRMED | 0.682 | same |
| `H_Stab_Drift` (SR) | CONFIRMED | 0.997 | CONFIRMED | 0.996 | same |
| `H_Stab_Search_Presence` | CONFIRMED | 0.955 | CONFIRMED | 0.957 | same |

Table: Sensitivity S-Q beside the primary results (DEVIATIONS Entry 2). A test whose label differs is reported as coding-sensitive.

| Claude Fable 5.2 | $t_4$ r1 | $t_4$ r2 | $t_4$ r3 | $t_5$ r1 | $t_5$ r2 | $t_5$ r3 |
|:--------------------|--------:|--------:|--------:|--------:|--------:|--------:|
| $t_4$ r1 |  | 0.90 | 0.92 | 0.91 | 0.90 | 0.91 |
| $t_4$ r2 | 0.90 |  | 0.91 | 0.91 | 0.89 | 0.90 |
| $t_4$ r3 | 0.92 | 0.91 |  | 0.91 | 0.91 | 0.90 |
| $t_5$ r1 | 0.91 | 0.91 | 0.91 |  | 0.90 | 0.93 |
| $t_5$ r2 | 0.90 | 0.89 | 0.91 | 0.90 |  | 0.92 |
| $t_5$ r3 | 0.91 | 0.90 | 0.90 | 0.93 | 0.92 |  |

Table: Run-pair $\rho_{pw}$ of single runs, Claude Fable 5.2, search off (rates k/n).

| GPT-6 Astra | $t_4$ r1 | $t_4$ r2 | $t_4$ r3 | $t_5$ r1 | $t_5$ r2 | $t_5$ r3 |
|:---------------|--------:|--------:|--------:|--------:|--------:|--------:|
| $t_4$ r1 |  | 0.93 | 0.89 | 0.92 | 0.92 | 0.93 |
| $t_4$ r2 | 0.93 |  | 0.89 | 0.89 | 0.93 | 0.93 |
| $t_4$ r3 | 0.89 | 0.89 |  | 0.87 | 0.88 | 0.89 |
| $t_5$ r1 | 0.92 | 0.89 | 0.87 |  | 0.87 | 0.87 |
| $t_5$ r2 | 0.92 | 0.93 | 0.88 | 0.87 |  | 0.95 |
| $t_5$ r3 | 0.93 | 0.93 | 0.89 | 0.87 | 0.95 |  |

Table: Run-pair $\rho_{pw}$ of single runs, GPT-6 Astra, search off (rates k/n).

| Gemini 4 Argon | $t_4$ r1 | $t_4$ r2 | $t_4$ r3 | $t_5$ r1 | $t_5$ r2 | $t_5$ r3 |
|:------------------|--------:|--------:|--------:|--------:|--------:|--------:|
| $t_4$ r1 |  | 0.88 | 0.88 | 0.88 | 0.89 | 0.89 |
| $t_4$ r2 | 0.88 |  | 0.88 | 0.92 | 0.90 | 0.91 |
| $t_4$ r3 | 0.88 | 0.88 |  | 0.86 | 0.90 | 0.86 |
| $t_5$ r1 | 0.88 | 0.92 | 0.86 |  | 0.89 | 0.93 |
| $t_5$ r2 | 0.89 | 0.90 | 0.90 | 0.89 |  | 0.89 |
| $t_5$ r3 | 0.89 | 0.91 | 0.86 | 0.93 | 0.89 |  |

Table: Run-pair $\rho_{pw}$ of single runs, Gemini 4 Argon, search off (rates k/n).

