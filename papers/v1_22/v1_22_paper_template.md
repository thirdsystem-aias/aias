---
title: "Grounding on a Second Wave: Gate Re-Tests and Structure Studies for the Own-Site Source Share of Search-On AI Answers"
subtitle: "Grounding Paper B (AIAS™ Methodology v1.22)"
date: "December 2026"
mainfont: "Carlito"
fontsize: 11pt
geometry: [letterpaper, margin=1in]
header-includes: |
  \usepackage{setspace}
  \usepackage{float}
  \usepackage{caption}
  \usepackage{titlesec}
  \usepackage{needspace}
  \usepackage{fancyhdr}
  \fancypagestyle{plain}{\fancyhf{}\renewcommand{\headrulewidth}{0pt}\fancyfoot[C]{\thepage}\fancyfoot[R]{\footnotesize DRAFT, not published}}
  \pagestyle{plain}
  \setstretch{1.36}
  \setlength{\parskip}{8pt}
  \setlength{\parindent}{0pt}
  \renewcommand{\maketitle}{}
  \providecommand{\xmpquote}[1]{#1}
  \widowpenalty=10000
  \clubpenalty=10000
  \renewcommand{\topfraction}{0.9}
  \renewcommand{\bottomfraction}{0.8}
  \makeatletter\def\fps@figure{htbp}\makeatother
  \usepackage{booktabs}
  \usepackage{array}
  \usepackage{longtable}
  \renewcommand{\textfraction}{0.07}
  \renewcommand{\floatpagefraction}{0.8}
  \makeatletter\setlength{\@fptop}{0pt}\setlength{\@fpsep}{14pt}\makeatother
---

\begin{titlepage}
\setstretch{1.0}
\setlength{\parskip}{0pt}
\begin{center}

{\LARGE \textbf{Grounding on a Second Wave:\\ Gate Re-Tests and Structure Studies for the\\ Own-Site Source Share of Search-On AI Answers}}\\[8pt]

{\large Grounding Paper B (AIAS™ Methodology v1.22)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registration: \texttt{v1.22-prereg-r1} (commit \texttt{d62c711b28}), locked and deposited on OSF\\
before the first answer of the $t_5$ wave existed\\[4pt]
Stage 1 run: \texttt{v1.22-stage1-scored} (commit \texttt{c0b92d2d24}), run once on 3 December 2026\\[4pt]
Data and code: OSF \texttt{ec6wh}, \texttt{methodology/v1\_22}\\[20pt]

\textbf{DRAFT, not published.} Section 3.12 reports study v1.25; Section 3.13 (Stage 2) has not run.\\
Grounding redesign decided on 10 December 2026 (Section 6).

\end{center}
\end{titlepage}

# Abstract {-}

Grounding Paper A (AIAS Methodology v1.13) defined G\*, the share of a brand's grounded search-on AI answers whose retrieved sources include the brand's own website, and its separability gate came out MARGINAL: the link with Presence sat between the bands, and run-to-run reliability could not be computed because too few brands were rated in each single run. This pre-registered second paper, locked before the programme's fifth omnibus wave ($t_5$) was collected, re-tests those conditions on $t_5$'s fresh answers from the same three models (Claude Fable 5.2, GPT-6 Astra and Gemini 4 Argon, search on; 112 brand units in five categories) and runs four structure studies on $t_4$ and $t_5$ pooled (partly seen: the $t_4$ half was published in Paper A). No model was called for this study.

On $t_5$, G\* correlated with search-on Presence at $\rho_w$ = {{HB1_S1_RHO}} ($p$ = {{HB1_S1_P}}, $n$ = {{HB1_S1_N}}) and with search-off Presence at {{HB1_S0_RHO}} ($p$ = {{HB1_S0_P}}). The first leg sits just above the 0.30 bar, so separability from Presence (HB1) is {{HB1_V}}. G\* kept its brand order from $t_4$ to $t_5$ ($\rho$ = {{HB2_RHO}}, one-sided $p$ = {{HB2_P}}, $n$ = {{HB2_N}}; HB2 {{HB2_V}}); per-run reliability on $t_5$ again had too few qualifying run pairs (HB3 {{HB3_V}}); and G\* stayed separable from Consistency (HB4 {{HB4_V}}). Under the locked completion rule the Grounding gate stays {{GB}}: G\* remains a candidate measure reported beside Presence and Consistency; the AIAS 4.0 release pre-registration, which would have added Grounding, is recorded as not run (its DEVIATIONS Entry 2, 10 December 2026). Under {{SENS_PASS_N}} of the pre-registered sensitivity analyses ({{SENS_PASS_LIST}}) the gate would read PASS; by the locked rule a sensitivity never changes a verdict.

Structure studies: richer structured data on brands' sites was not clearly associated with a higher own-site share (HB44 {{HB44_V}}, $\rho_w$ = {{HB44_RHO}}; on $t_5$ alone {{HB44b_V}}). Brands below the programme's recall floor did not differ clearly from the others (HB46 {{HB46_V}}, Cliff's $\delta$ = {{HB46_D}}, opposite in sign to the prediction). The question-channel test and the identity-load test both fell below their unit floors (HB47 {{HB47_V}}, HB47b {{HB47b_V}}). Brands' source-class profiles repeated from $t_4$ to $t_5$ (HB48 {{HB48_V}}, $R$ = {{HB48_R}}, low class coverage), but they formed no typology ({{HB48b_V}}). A separately pre-registered retest (v1.25), locked after both audit passes existed and before any of its comparisons had been computed, found that the structured-data index ordered brands almost identically at audits {{GAP13_DAYS}} days apart ($\rho_w$ = {{RT_RHO}}, $n$ = {{RT_N}}; {{RT_V}}), as did its site part ({{RTS_RHO}}; {{RTS_V}}) and its knowledge-graph part ({{RTK_RHO}}; {{RTK_V}}).

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; large language models; web search; retrieval grounding; test-retest reliability; separability; structured data; phantom brands

**JEL codes:** M31; L86, L15, D83, M37

**Paper status:** Pre-registered methodology paper (Paper B of the Grounding component), re-analysis of the stored $t_4$ answers and the $t_5$ answers collected under v0.45's own pre-registration, plus a free re-audit of brand websites; no model was called and nothing was spent. Every verdict is conditional on a MARGINAL Paper A gate (H1 MARGINAL, H3 UNDETERMINED). Gate verdict {{GB}}. Deviations: five entries (§2.6). The structured-data retest of v1.25 ran once on 3 December 2026 under its own pre-registration (§3.12). The $t_6$ legs (Stage 2) have not run.

# 1. Introduction

AI Availability, the discoverability and representation of a brand in the outputs of large language models, has been proposed as a third layer of brand availability (González Castro, 2026a) beside the Mental and Physical Availability of the Ehrenberg-Bass tradition (Sharp, 2010). The AIAS programme builds the components of an AI availability score one at a time, each pre-registered and locked before it is used. Presence is whether and how often models name a brand (González Castro, 2026b); Consistency is how evenly the models of a panel name it (González Castro, 2026c, 2026d); together they form the AIAS 2.0 score (González Castro, 2026e). Coverage of buying situations was added as a third component in the AIAS 3.0 release (González Castro, 2026h).

Grounding Paper A (González Castro, 2026f) asked what an AI answer about a category rests on when the model searches the web. It froze a rule that classifies every source in an answer's search record and defined the Grounding score G\*: over a brand's search-on category answers that name it and hold at least one resolved source, the share whose sources include a domain of the brand's own website. On the programme's fourth omnibus wave ($t_4$), G\* was clearly separable from Consistency, but its link with Presence sat between the bands (H1 MARGINAL: $\rho_w$ = {{PA_H1_S1}} with search on and {{PA_H1_S0}} with search off, against a bar of 0.30 on both), and run-to-run reliability could not be computed because no pair of runs had 30 brands rated in both, counted in categories with at least five such brands (H3 UNDETERMINED). The gate was MARGINAL. Under Paper A's rule a second paper proceeds only on the pre-registrant's dated, written decision, with the unmet condition as its first confirmatory test. That decision was recorded on {{DECISION_DATE}}, {{DECISION_TIME}} ("{{DECISION_TEXT}}").

This paper does what that rule asks, with no model call of its own. The programme's fifth wave ($t_5$, study v0.45) repeated $t_4$'s search-on questions on the same three models, three runs each, three weeks later. This study was locked before $t_5$'s first call, so its re-tests on $t_5$ are confirmatory. It asks four gate questions and four structure questions:

- whether G\* is separable from Presence on fresh answers (HB1, the first unmet condition);
- whether G\* orders brands at $t_5$ as it did at $t_4$ (HB2, a test-retest version of the second unmet condition, and the Grounding leg of v0.45);
- whether per-run reliability, Paper A's H3, can now be computed and holds (HB3);
- whether G\* stays separable from Consistency (HB4);
- and, on G\* pooled over the six runs of $t_4$ and $t_5$: whether brands with richer structured data on their own sites have a higher own-site share (#44), whether brands the legacy models seldom recalled lean more on their own site (#46), whether category-anchored questions retrieve brands' own sites more than cultural questions do, and whether identity load moderates G\* (#47), and whether brands have source-class profiles that repeat between waves and form types (#48).

A rule fixed before the data (§2.3) decides whether this paper completes the Grounding gate (PASS), keeps it MARGINAL, fails it, or leaves it undetermined.

# 2. Method

## 2.1 Data

**Waves.** $t_4$ is study v0.42's raw record at tag `v0.42-acquisition-locked` (data locked 11 November 2026) with its coded tables and brand table, as Paper A read them. $t_5$ is study v0.45's raw record at tag `v0.45-acquisition-locked` (collected and locked on 3 December 2026) with its coded tables and unit table at tag `v0.45-scored`. Both waves asked the same Phase B category questions (v0.45's probe file is byte-identical to $t_4$'s; gate B-P2) of the same panel N3: Claude Fable 5.2 (`claude-fable-5-2`), GPT-6 Astra (`gpt-6-astra`) and Gemini 4 Argon (`gemini-4-argon`), with search on (S1) and off (S0), 30 questions per condition, three runs each. The units are the 112 brand units of the five omnibus registries (v0.19 headphones, v0.20 skincare, v0.21 cosmetics, v0.22 automotive, v0.23 spirits). Brands are named in an answer by v0.42's certified coder, used unchanged.

**G\* per wave and pooled.** All definitions are Paper A's, imported from its locked scorer, never copied or edited: the source parser and classes, each brand's own domains $D_b$ (107 units with an own domain; the five defunct automotive brands have none and are never rated), and the score. For brand $b$ at wave $w$, over the wave's three runs, $g_b$ is the number of search-on answers naming $b$ with at least one resolved source and $o_b$ the number of those whose sources include a domain in $D_b$; $G^*_{b,w} = 100\,o_b/g_b$, rated if $g_b \geq 6$ and $b$ has an own domain. $G^*_{\text{pool}}$ is the same over the six runs of $t_4$ and $t_5$ together. It is a new estimand, used only by the structure studies, and labelled "partly seen", because its $t_4$ half was published in Paper A. Source hosts are normalized by Paper A's code as published: leading `www`, `www2`, `m`, `amp` and `mobile` labels are dropped one at a time from the left, and dropping stops when two labels are left, a stop the wording of Paper A's class file does not state; no host in the $t_4$ or $t_5$ sources reaches that stop, so no value here depends on it.

**Presence and Consistency at $t_5$.** $P_{S0}$, $P_{S1}$, $C^*_{S0}$ and $C^*_{S1}$ at $t_5$ follow Paper A's formulas on a $t_5$ brand table written in v0.42's schema with v0.42's own functions. That table was checked against v0.45's unit table before use: {{T5C_N}} values compared, {{T5C_MIS}} mismatches.

**Other inputs.** The phantom set F (#46) is the recall-floor flag frozen in Coverage Paper B's roster (González Castro, 2026g; 57 of 112 units: mean recall below 1.0 across the six legacy models at $t_1$). Question channels (#47) are the `channel` field of the probe file: three category-anchored and three cultural questions per category. Identity load $\text{IL}_b$ is v1.19's definition on $t_4$'s search-off answers, construct-valid only in the two-channel categories skincare, cosmetics and automotive. The structured-data richness index SDRI (#44) is Paper A's first-pass audit of the brands' own sites and Wikidata records. A third audit pass of the same protocol ran on 3 December 2026 from {{WIN_START}} to {{WIN_END}} UTC ({{WIN_REQ}} requests, no paid call; the total is the fetcher's own count, and the stored per-unit records trace at most about 843 of them, as page hops, `robots.txt` reads and Wikidata reads, so it cannot be rebuilt exactly from the deposit); it gave {{SDRI_ROWS}} rows with {{SDRI_RATED}} rated, and enters this study's tests only through a sensitivity (S-SDRI-t5) and a descriptive. Its agreement with the first pass is the subject of study v1.25 (§3.12).

## 2.2 Tests

Correlations are the pooled within-category Spearman $\rho_w$ of Paper A: average ranks within each category, centred on the category mean, Pearson's $r$ over the pooled centred ranks; only categories with at least five units in the comparison enter, and the floor of 30 units is counted after that rule. Permutation $p$-values shuffle within category ({{N_PERM}} draws); intervals are 90% percentile intervals from {{N_BOOT}} bootstrap resamples within category, reported and never a verdict input. HB2 is v0.45's own Grounding test (one owner, one test): $\rho_{pw}$ on within-category centred ranks of units rated at both waves, every category kept, one-sided permutation, a 95% bootstrap interval from 10,000 resamples, seed 450046; it was computed by calling v0.45's locked function, and its verdict is carried into v0.45. The other statistics are standard: Cliff's $\delta$ (Cliff, 1993), Ward clustering (Ward, 1963) with the number of clusters chosen by the gap statistic (Tibshirani, Walther and Hastie, 2001), and the Spearman-Brown step-up rel3 (Spearman, 1910; Brown, 1910). The table quotes the locked tests (pre-registration §3).

Table: Pre-registered tests and bands (pre-registration §3.1 to §3.6). Every two-leg separability test is decided in this order: MQ5 failed, UNDETERMINED; a leg with at least 30 units and $|\rho_w| \geq 0.50$, FALSIFIED; a leg below 30 units, UNDETERMINED; both $|\rho_w| \leq 0.30$, CONFIRMED; otherwise MARGINAL.

| Test | Role | Statistic | CONFIRMED | FALSIFIED | UNDETERMINED |
|:----------|:----------|:------------------------------|:-------------------|:----------------|:----------------|
| HB1 | primary, gate | $\rho_w(G^*_{t_5}, P_{S1})$, $\rho_w(G^*_{t_5}, P_{S0})$ | both $\lvert\rho_w\rvert \leq 0.30$ | a leg $\lvert\rho_w\rvert \geq 0.50$ | $n < 30$ or MQ5 |
| HB2 | primary, gate | $\rho_{pw}(G^*_{t_4}, G^*_{t_5})$, one-sided | $\rho \geq 0.50$, $p < 0.05$ | $\rho < 0.30$ | $n < 30$ |
| HB3 | primary, gate | rel3 from per-run $G^*_r$ on $t_5$ (floor $g_{b,r} \geq 3$) | rel3 $\geq 0.50$, $p < 0.05$ | rel3 $< 0.30$ | fewer than 2 run pairs with 30 units rated in both (the scorer counts them after the five-per-category rule; DEVIATIONS Entry 4) |
| HB4 | secondary | $\rho_w(G^*_{t_5}, C^*_{S1})$, $\rho_w(G^*_{t_5}, C^*_{S0})$ | both $\lvert\rho_w\rvert \leq 0.30$ | a leg $\lvert\rho_w\rvert \geq 0.50$ | $n < 30$ or MQ5 |
| HB44 | primary #44 | $\rho_w(\text{SDRI}, G^*_{\text{pool}})$, one-sided | $\rho \geq 0.30$, $p < 0.05$ | $\rho \leq 0.10$ | $n < 30$ |
| HB44b | secondary | the same with $G^*_{t_5}$ | as HB44 | as HB44 | as HB44 |
| HB46 | primary #46 | Cliff's $\delta$ of $G^*_{\text{pool}}$, F against other units | $\lvert\delta\rvert \geq 0.30$, $p < 0.05$, $\delta > 0$ (CONFIRMED_REVERSED if $\delta < 0$) | $\lvert\delta\rvert < 0.15$ | fewer than 10 F or 10 other rated units, or 3 categories |
| HB46b | secondary | the same on rank residuals of $G^*_{\text{pool}}$ given $P_{S1}$ | as HB46 | as HB46 | as HB46 |
| HB47 | primary #47 | mean within-brand difference $\bar d$ of own-site share, category-anchored minus cultural, points | $\bar d \geq 5$, $p < 0.05$ | $\bar d < 2$ | fewer than 20 units, or a category with fewer than 3 |
| HB47b | secondary | $\rho_w(\text{IL}, G^*_{\text{pool}})$ | $\lvert\rho_w\rvert \geq 0.30$, $p < 0.05$, $\rho_w < 0$ (CONFIRMED_REVERSED if $\rho_w > 0$) | $\lvert\rho_w\rvert < 0.15$ | $n < 45$ or a category with fewer than 5 |
| HB48 | primary #48 | $R$, mean over six classes of $\rho_w$ of class shares, $t_4$ with $t_5$ | $R \geq 0.20$, $p < 0.05$ | $R < 0.10$ or $p \geq 0.05$ | $n < 30$ |
| HB48b | secondary | Ward clustering of profiles plus ranks of $G^*_{\text{pool}}$, $P_{S1}$, $C^*_{S0}$; runs only if HB48 is CONFIRMED or MARGINAL | reports a typology cell | | |

Predictions stated before the data: HB1 MARGINAL more likely than CONFIRMED (Paper A's legs were {{PA_H1_S1}} and {{PA_H1_S0}}); HB3 UNDETERMINED likely again; HB46 $\delta > 0$ (brands the legacy models seldom recalled have fewer third-party pages, so their answers lean on their own site); HB47 $\bar d > 0$; HB47b negative and likely UNDETERMINED (pre-registration §3).

## 2.3 The gate completion rule

The reliability condition R is MET if HB2 or HB3 is CONFIRMED and neither is FALSIFIED; FAILED if either is FALSIFIED and neither CONFIRMED; MIXED if one is CONFIRMED and the other FALSIFIED; OPEN otherwise. The gate verdict GB is read top to bottom (pre-registration §3.5):

Table: Gate completion rule (pre-registration §3.5), fixed before the data. The structure studies never change GB.

| GB | Rule | Consequence |
|:-------------|:--------------------------------------|:--------------------------------------|
| FAIL | HB1 FALSIFIED, or R FAILED, or HB4 FALSIFIED | Grounding failed its gate on replication: reported and redesigned |
| PASS | HB1 CONFIRMED and R MET | the gate is completed; Grounding becomes eligible for the next release calibration under that release's own pre-registration |
| UNDETERMINED | HB1 UNDETERMINED, or R OPEN with HB2 and HB3 both UNDETERMINED | not decided |
| MARGINAL | otherwise | stays MARGINAL; G\* remains a candidate measure reported beside Presence and Consistency |

## 2.4 Quality checks

Paper A's checks MQ1 to MQ8 run on $t_5$ and on the pool. The ones that matter here: MQ2, the share of a model's search-on category answers with at least one source (flagged below 25%); MQ3, the share of distinct (answer, domain) pairs classed "other" or "unresolved" (above 60% labels every class-based result "low coverage"); MQ5, degeneracy (more than 80% of rated units at zero, or three or more categories whose rated units carry one value), which would make HB1 and HB4 UNDETERMINED; MQ6, whether G\* tracks the count $g_b$ (flag at $\lvert\rho_w\rvert \geq 0.50$). Added for this study: MQ9, the model ID each provider served; MQ10, the search-on calls answered per model and whether a contingent collection arm (C5) was used.

## 2.5 Sensitivity analyses

Pre-registered (§7), reported beside the verdicts, never changing one: S-COI (without Denon and the five brands with an agency tie listed in the Declarations); S-House (without the three units that take a house or portal domain: Dior Beauty, Chanel Beauty, Lagavulin); S-Floor3 and S-Floor10 (rating floors of 3 and 10); S-Cited (only the sources an answer cites); S-NoGemini (without Gemini 4 Argon); S-m (denominator $m_b$, all answers naming $b$); S-Uncentred (uncentred ranks); S-LOCO (each category left out); S-Wave (structure tests on $G^*_{t_5}$ alone); S-SDRI-t5, S-SDRI-kg and S-SDRI-site (#44); S-AllChannels and S-IL-t1 (#47); S-F-noD (#46); S-C5 (without the contingent arm).

## 2.6 Pre-registration, lock and run

The pre-registration was locked on 26 November 2026, 10:00 am CT (tag `v1.22-prereg-r1`), pushed and deposited on OSF before $t_5$'s first call on 3 December 2026. Before the lock, gate B-P1 was run on archived $t_4$ only: it reproduced Paper A's per-unit G\* for all {{BP1_UNITS}} units and its four separability legs exactly. The decision to proceed, the twelve design calls and the lock are deviation-log Entries 0 and 1. Entry 2 (30 November, before any $t_5$ answer existed) records three scripts written after the lock: one writes $t_5$'s brand table in v0.42's schema, one runs the third audit pass, and one writes quality checks and descriptives the locked scorer's Stage 1 does not. None changes a hypothesis, statistic, band, floor, seed or rule, and the scorer is unchanged (SHA-256 beginning `{{SCORER_SHA}}`). Entry 3 records the run: Stage 1 ran once on 3 December 2026, finishing at {{WRITTEN_UTC}} UTC, after gates B-P0 to B-P3 passed (B-P3 compared Presence at $t_5$ with v0.45's for {{BP3_N}} units). No paid call was made. The contingent C5 arm {{C5_USED}}: v0.45 collected all three search-on runs itself. Entry 4 (3 December 2026, after Stage 1 and before Stage 2) is descriptive: it records that the locked §3.3 counts a run pair's units "rated in both" while the scorer counts them after the five-per-category rule (§3.4); it changes no rule, statistic or verdict.

# 3. Results

## 3.1 The run and the quality checks

Every model answered all of its search-on calls at both waves (MQ10: {{MQ10_T4}} at $t_4$, {{MQ10_T5}} at $t_5$), MQ1 parsed {{MQ1_T5}} search-on records at $t_5$, MQ9 found {{MQ9_T5}} served at $t_5$, and the frozen source classes and own-domain list {{MQ7}} (MQ7). No model left the panel. G\* rated {{RATED_T4}} units at $t_4$, {{RATED_T5}} at $t_5$ and {{RATED_POOL}} on the pool.

Table: Search use per model and wave (MQ2: share of search-on category answers with at least one source) and the share of cited sources that appear among the retrieved sources (MQ8, reported only).

| Model | MQ2 $t_4$ | MQ2 $t_5$ | MQ8 $t_4$ | MQ8 $t_5$ |
|:--------------------|------:|------:|------:|------:|
| Claude Fable 5.2 | {{MQ2_T4_FABLE}} | {{MQ2_T5_FABLE}} | {{MQ8_T4_FABLE}} | {{MQ8_T5_FABLE}} |
| GPT-6 Astra | {{MQ2_T4_GPT}} | {{MQ2_T5_GPT}} | {{MQ8_T4_GPT}} | {{MQ8_T5_GPT}} |
| Gemini 4 Argon | {{MQ2_T4_GEMINI}} | {{MQ2_T5_GEMINI}} | {{MQ8_T4_GEMINI}} | {{MQ8_T5_GEMINI}} |

Gemini 4 Argon again searched in a small share of its answers and is flagged "search rarely used" at both waves; it stays in the panel (it is above the 10% drop line) and S-NoGemini reports every test without it. MQ3 flagged low class coverage at both waves: {{MQ3_T4}} of {{MQ3_T4_PAIRS}} distinct (answer, domain) pairs at $t_4$ and {{MQ3_T5}} of {{MQ3_T5_PAIRS}} at $t_5$ were classed "other" or "unresolved" ({{MQ3_POOL}} pooled), so every class-based result below carries the label "low coverage". MQ5 did not fail: {{MQ5_T5_ZERO}} of the units rated at $t_5$ had G\* = 0 (the line is 80%), and one category ({{MQ5_T5_FLAT}}) had a single G\* value among its rated units (the line is three categories). G\* did not track the count $g_b$ (MQ6: $\rho_w$ = {{MQ6_T4}} at $t_4$, {{MQ6_T5}} at $t_5$, {{MQ6_POOL}} pooled; flag at 0.50).

## 3.2 Separability from Presence on fresh answers (HB1)

On the {{HB1_S1_N}} units rated at $t_5$ ({{HB1_S1_PERSUB}}), G\* correlated with search-on Presence at $\rho_w$ = {{HB1_S1_RHO}} (90% interval {{HB1_S1_LO}} to {{HB1_S1_HI}}; two-sided $p$ = {{HB1_S1_P}}) and with search-off Presence at {{HB1_S0_RHO}} ({{HB1_S0_LO}} to {{HB1_S0_HI}}; $p$ = {{HB1_S0_P}}). No leg reached 0.50, so HB1 is not falsified; the search-off leg is inside the 0.30 band and the search-on leg just above it, so HB1 is **{{HB1_V}}**. Against Paper A on $t_4$, the search-on leg barely moved ({{PA_H1_S1}} to {{HB1_S1_RHO}}) and the search-off leg fell ({{PA_H1_S0}} to {{HB1_S0_RHO}}). The interval of the search-on leg spans both sides of the bar; the test cannot place it.

![$\rho_w$ of G\* with Presence in each condition: grey, Paper A on $t_4$ as reproduced by gate B-P1; indigo, $t_5$ with its 90% bootstrap interval; shaded, $|\rho_w| \leq 0.30$; dotted, $|\rho_w| = 0.50$. ](../../reports/figs/v122/chart_01_presence_legs.pdf){#fig:hb1 width=100%}

## 3.3 Retest from $t_4$ to $t_5$ (HB2)

{{HB2_N}} units were rated at both waves. Their G\* ranks agreed closely: $\rho_{pw}$ = {{HB2_RHO}} (95% interval {{HB2_LO}} to {{HB2_HI}}; one-sided $p$ = {{HB2_P}}). HB2 is **{{HB2_V}}**, and v0.45 carries the same verdict as its Grounding leg ({{HB2_V045}}). This is three-week stability of "model plus web on the day" on the same models and questions; durability over months is what the $t_6$ legs of #45 test (§3.13).

![G\* per brand unit rated at both waves, $t_4$ against $t_5$, coloured by category; the statistic is computed on within-category centred ranks; units at 0 at both waves overlap. ](../../reports/figs/v122/chart_02_retest.pdf){#fig:hb2 width=88%}

## 3.4 Per-run reliability on $t_5$ (HB3)

With the per-run floor of three grounded answers, the three $t_5$ run pairs had {{HB3_LIT_LIST}} units rated in both runs. The scorer, Paper A's H3 functions imported unchanged, counts a pair's units only in categories with at least five such units, the rule every $\rho_w$ in this paper follows (§2.2). {{HB3_DROPS}}, which leaves {{HB3_N_LIST}} units. On that count {{HB3_NQ}} of the three pairs reached 30; two are needed. HB3 is **{{HB3_V}}**, as predicted. For the record, the one qualifying pair gives rel1 = {{HB3_REL1}} and rel3 = {{HB3_REL3}}; no verdict is read from it. The locked text (§3.3) asks for "each run pair with $\geq$ 30 units rated in both" and does not repeat the five-per-category rule; counted that way, {{HB3_NQ_LIT}} would reach 30. The verdict stands as the locked scorer returns it, and GB does not depend on it: with HB1 MARGINAL and HB2 CONFIRMED, GB is MARGINAL whatever HB3's verdict (§2.3). The gap between the locked wording and the scorer's order of operations is recorded as DEVIATIONS Entry 4 (§2.6).

Table: Agreement of per-run G\* between the $t_5$ runs (HB3): units rated in both runs, the units left in categories with at least five such units (the scorer's count), $\rho_w$ on those units, and whether the pair qualifies.

| Run pair | Rated in both | In categories with $\geq$ 5 | $\rho_w$ | Qualifies |
|:------------|------:|------:|------:|:------------|
{{HB3_TABLE}}

Reported beside HB3 without a verdict, the {{SIX_N_PAIRS}} pairs of the six runs of $t_4$ and $t_5$ rate between {{SIX_N_MIN}} and {{SIX_N_MAX}} units, counted the same way ({{SIX_N30}} pairs reach 30). Within a wave, $\rho_w$ ranges from {{SIX_WITHIN_MIN}} to {{SIX_WITHIN_MAX}}; across waves, from {{SIX_CROSS_MIN}} to {{SIX_CROSS_MAX}}. Runs of different waves agree about as well as runs of the same wave. What keeps HB3 undecided is the five-per-category rule: few automotive and spirits brands are rated in both of two single runs, so those categories drop out of some pairs.

![$\rho_w$ of per-run G\* for each pair of the six runs against the number of units rated in both runs, counted in categories with at least five such units (the scorer's rule); grey, Paper A's $t_4$ pairs; teal, pairs across waves; indigo, the $t_5$ pairs of HB3, labelled with both counts. ](../../reports/figs/v122/chart_03_run_pairs.pdf){#fig:hb3 width=88%}

## 3.5 Separability from Consistency on fresh answers (HB4)

G\* and Consistency were close to unrelated at $t_5$: $\rho_w$ = {{HB4_S1_RHO}} with search on ({{HB4_S1_LO}} to {{HB4_S1_HI}}; $p$ = {{HB4_S1_P}}; $n$ = {{HB4_S1_N}}) and {{HB4_S0_RHO}} with search off ({{HB4_S0_LO}} to {{HB4_S0_HI}}; $p$ = {{HB4_S0_P}}; $n$ = {{HB4_S0_N}}). HB4 is **{{HB4_V}}**, replicating Paper A's H2 ({{PA_H2_S1}} and {{PA_H2_S0}} at $t_4$).

![$\rho_w$ of G\* with Consistency $C^*$ in each condition, Paper A on $t_4$ (grey) and $t_5$ with its 90% bootstrap interval (indigo); bands as in Figure 1. ](../../reports/figs/v122/chart_04_consistency_legs.pdf){#fig:hb4 width=100%}

## 3.6 The gate verdict

HB2 is CONFIRMED and HB3 is not FALSIFIED, so the reliability condition R is **{{R_V}}**. HB1 is not FALSIFIED, nor is HB4, so the gate does not fail; HB1 is not CONFIRMED, so it does not pass. Under §2.3 the gate is **{{GB}}**. G\* stays a candidate measure, reported beside Presence and Consistency. The AIAS 4.0 calibration that would add Grounding reads this verdict through its locked interface; a check of that interface on this run's files read GB = {{A4_GB}} and was {{A4_OUTCOME}}, as its rule requires for any verdict other than PASS. The AIAS 4.0 pre-registration (tag `aias-4-0-prereg-r1`) was accordingly recorded as not run on 10 December 2026, six days after the one-day limit its own rule set (its DEVIATIONS Entry 2, branch `aias-4.0-gb-notes`); the Grounding amendment to v0.43 is void. Coverage separability (Paper A's H6) is not re-tested here, because $t_5$ asked no Coverage questions (v0.45 §2.6, NOT MEASURED); it stays at Paper A's MARGINAL, and the completion rule does not use it. On 10 December 2026 the pre-registrant decided that Grounding gets one redesign, pre-registered and locked before the answers of the sixth wave ($t_6$) exist and tested once on $t_6$; a PASS there would bring Grounding into AIAS 4.0, and any other verdict closes the Grounding component (§6).

Table: Every verdict of Stage 1, in the scorer's words. All are conditional on a MARGINAL Paper A gate; pooled tests are "partly seen"; class-based tests carry "low coverage (MQ3)"; $p$ marked $^\dagger$ is one-sided, the others two-sided.

| Test | Units | Statistic | $p$ | Verdict |
|:--------------|------:|:----------------------------------|------:|:----------------|
| HB1, $P_{S1}$ leg | {{HB1_S1_N}} | $\rho_w$ = {{HB1_S1_RHO}} | {{HB1_S1_P}} | |
| HB1, $P_{S0}$ leg | {{HB1_S0_N}} | $\rho_w$ = {{HB1_S0_RHO}} | {{HB1_S0_P}} | {{HB1_V}} (both legs) |
| HB2 | {{HB2_N}} | $\rho_{pw}$ = {{HB2_RHO}} | {{HB2_P}}$^\dagger$ | {{HB2_V}} |
| HB3 | {{HB3_NQ}} pair at 30 | rel3 = {{HB3_REL3}} (not read) | | {{HB3_V}} |
| HB4, $C^*_{S1}$ leg | {{HB4_S1_N}} | $\rho_w$ = {{HB4_S1_RHO}} | {{HB4_S1_P}} | |
| HB4, $C^*_{S0}$ leg | {{HB4_S0_N}} | $\rho_w$ = {{HB4_S0_RHO}} | {{HB4_S0_P}} | {{HB4_V}} (both legs) |
| R | | | | {{R_V}} |
| **GB** | | | | **{{GB}}** |
| HB44 | {{HB44_N}} | $\rho_w$ = {{HB44_RHO}} | {{HB44_P}}$^\dagger$ | {{HB44_V}} |
| HB44b | {{HB44b_N}} | $\rho_w$ = {{HB44b_RHO}} | {{HB44b_P}}$^\dagger$ | {{HB44b_V}} |
| HB46 | {{HB46_NF}} + {{HB46_NNF}} | $\delta$ = {{HB46_D}} | {{HB46_P}} | {{HB46_V}} |
| HB46b | {{HB46b_NF}} + {{HB46b_NNF}} | $\delta$ = {{HB46b_D}} | {{HB46b_P}} | {{HB46b_V}} |
| HB47 | {{HB47_N}} | $\bar d$ = {{HB47_DBAR}} points | {{HB47_P}}$^\dagger$ | {{HB47_V}} |
| HB47b | {{HB47b_N}} | $\rho_w$ = {{HB47b_RHO}} | {{HB47b_P}} | {{HB47b_V}} |
| HB48 | {{HB48_N}} | $R$ = {{HB48_R}} | {{HB48_P}}$^\dagger$ | {{HB48_V}} |
| HB48b | {{HB48b_N}} | $k$ = {{HB48b_KFULL}} | | {{HB48b_V}} |

## 3.7 Structured data and the own-site share (#44)

Of the units with both an SDRI and a pooled G\*, {{HB44_N}} enter the test once categories with fewer than five such units are left out ({{HB44_DROP}}): $\rho_w$(SDRI, $G^*_{\text{pool}}$) = {{HB44_RHO}} (90% interval {{HB44_LO}} to {{HB44_HI}}; one-sided $p$ = {{HB44_P}}). HB44 is **{{HB44_V}}**: positive, but below 0.30 and not significant. On the unseen $t_5$ half alone, HB44b, $\rho_w$ = {{HB44b_RHO}} ($n$ = {{HB44b_N}}; $p$ = {{HB44b_P}}), which is **{{HB44b_V}}** (at or below 0.10). Descriptively, brands in the top third of SDRI within their category had a median pooled G\* of {{D44_RICH_MED}} ({{D44_RICH_RATED}} rated), and brands in the bottom third {{D44_SPARSE_MED}} ({{D44_SPARSE_RATED}} rated).

![$\rho_w$ of SDRI with G\*, pooled over both waves (HB44) and on $t_5$ alone (HB44b), with 90% bootstrap intervals; shaded, the CONFIRMED band ($\geq 0.30$) and the FALSIFIED band ($\leq 0.10$). ](../../reports/figs/v122/chart_05_sdri.pdf){#fig:hb44 width=100%}

## 3.8 Phantom brands (#46)

The pooled score rated {{HB46_NF}} recall-floor-flagged units and {{HB46_NNF}} others. The contrast is computed within the categories that hold both ({{HB46_CATS}}), so {{HB46_OUT}} enter no pair. Cliff's $\delta$ of $G^*_{\text{pool}}$, flagged against other units within category, was {{HB46_D}} (two-sided $p$ = {{HB46_P}}): flagged brands had lower own-site shares, the opposite of the prediction, with $|\delta|$ between 0.15 and 0.30 and $p$ above 0.05. HB46 is **{{HB46_V}}**. On rank residuals of G\* given search-on Presence (HB46b) the sign turns: $\delta$ = {{HB46b_D}} ($p$ = {{HB46b_P}}), also **{{HB46b_V}}**. Both fall in the same band, so HB46 is not labelled "Presence-sensitive" under the rule, but the change of sign says the raw contrast moves with Presence. Descriptively (low coverage), brand-owned domains made up {{D46_BO_F}} of the distinct domains of answers naming flagged brands and {{D46_BO_NF}} for the others. Flagged units named with search on but never with search off numbered {{D46_T4}} at $t_4$ and {{D46_T5}} at $t_5$ (post-lock supplement); over both waves together, {{D46_SURF_N}} were named with search on at either wave and with search off at neither (Stage 1). The five defunct automotive brands, which have no own domain, appeared in {{D46_DEFUNCT_ANS}} search-on answers.

![Cliff's $\delta$ of G\* between recall-floor-flagged and other units, on the pooled score (HB46) and on its rank residual given $P_{S1}$ (HB46b); shaded, the CONFIRMED bands ($|\delta| \geq 0.30$) and the FALSIFIED band ($|\delta| < 0.15$). ](../../reports/figs/v122/chart_06_phantom.pdf){#fig:hb46 width=100%}

## 3.9 Question channel and identity load (#47)

In the two-channel categories, {{HB47_N}} units had an own domain and at least three grounded answers in each channel ({{HB47_PERCAT}}), below the floor of 20 and with one category under three units. HB47 is **{{HB47_V}}**. For the record, the mean within-brand difference was $\bar d$ = {{HB47_DBAR}} points (SD {{HB47_SD}}; one-sided $p$ = {{HB47_P}}), in the predicted direction. The moderator test HB47b had {{HB47b_N}} units with an identity load and a pooled G\* (floor 45; {{HB47b_ELIG}} units had an eligible identity load): $\rho_w$ = {{HB47b_RHO}} ($p$ = {{HB47b_P}}), **{{HB47b_V}}**, as predicted. S-IL-t1 (identity load from v0.37's $t_1$ measure, {{SIL_T1_UNITS}} units, computed by the post-lock supplement) {{SIL_T1_CHANGES}}.

![Left: mean within-brand difference in own-site share, category-anchored minus cultural questions (HB47). Right: $\rho_w$ of identity load with pooled G\*, with its 90% interval (HB47b). Shaded: CONFIRMED and FALSIFIED bands. Both tests are below their unit floors. ](../../reports/figs/v122/chart_07_channel.pdf){#fig:hb47 width=100%}

## 3.10 Source-class profiles and typology (#48)

For the {{HB48_N}} units rated at both waves, each unit's share of retrieved domains in six classes (centred on its category) was correlated between $t_4$ and $t_5$, class by class: {{HB48_PERCLASS}}. The mean, $R$ = {{HB48_R}} (one-sided $p$ = {{HB48_P}}), clears 0.20; HB48 is **{{HB48_V}}**, with the label "low coverage", since most retrieved domains fall outside the six classes (§3.1). News is the one class whose brand-level share did not repeat.

![$\rho_w$ between $t_4$ and $t_5$ of each source class's share in brand units' profiles (bars) and their mean $R$ (solid line), against the bands at 0.20 (dashed) and 0.10 (dotted). ](../../reports/figs/v122/chart_08_profile.pdf){#fig:hb48 width=100%}

Because HB48 was CONFIRMED, the typology (HB48b) ran on the {{HB48b_N}} units with every clustering feature. Of the {{RATED_POOL}} units with a pooled G\*, {{HB48b_MISS}} have no search-off Consistency score $C^*_{S0}$ at either wave (Grado, Kylie Cosmetics, Wet n Wild and Bacardi; the score is not rated for them), so their feature set is incomplete. The gap statistic chose $k$ = {{HB48b_KFULL}} on the full feature set and $k$ = {{HB48b_KRES}} on the residual arm, and the agreement with Presence tiers was {{HB48b_ARI}}: the cell is **{{HB48b_V}}**. Brands' source habits repeat, and they vary along a continuum with no types. The descriptive split by within-category medians of $G^*_{\text{pool}}$ and $P_{S1}$ placed {{D48_ON}} units as own-site-led and often named, {{D48_OS}} own-site-led and seldom named, {{D48_TN}} third-party-led and often named, and {{D48_TS}} third-party-led and seldom named. Between waves, the overlap of each model's 20 most-retrieved domains (Jaccard) was {{D45_JAC_FABLE}} for Claude Fable 5.2, {{D45_JAC_GPT}} for GPT-6 Astra and {{D45_JAC_GEMINI}} for Gemini 4 Argon.

## 3.11 Sensitivity analyses

Every pre-registered sensitivity analysis that could be computed was run; the Stage 1 scorer could not compute {{SENS_NA}}. S-C5 needs the C5 arm, which was not used; S-IL-t1 was computed by the post-lock supplement and gives the same reading for every test (§3.9), so it has no row in Figure 9. The table lists every test whose reading under a sensitivity differs from its primary verdict; under the others ({{SENS_UNCHANGED}}) every test reads as in the primary analysis.

Table: Pre-registered sensitivity analyses under which at least one test would read differently: test, primary verdict $\rightarrow$ reading under the sensitivity. A sensitivity never changes a verdict (pre-registration §7).

| Sensitivity | Readings that differ |
|:--------------------|:------------------------------------------------------------------------------------|
{{SENS_TABLE}}

Five of these concern the gate. With only cited sources (S-Cited), and with skincare or spirits left out, HB1 reads CONFIRMED and GB would read PASS; with cosmetics left out, HB1 reads CONFIRMED but HB2 drops below its unit floor and GB would read UNDETERMINED; at a rating floor of 10 every gate test is UNDETERMINED. These are reported as sensitivities only. They show that the search-on Presence leg sits on the bar: which sources are counted, and one category's brands, decide its side. They do not change GB, which the locked rule reads from the primary analysis. Under S-COI only HB44b reads differently (UNDETERMINED, below its floor).

```{=latex}
\floatplacement{figure}{H}
```

![Verdict of each test under each pre-registered sensitivity analysis; shaded cells (one fill) read differently from the primary verdict; the primary gate verdict is outlined; abbreviations as in the chart. S-C5 (not computable) and S-IL-t1 (same readings) have no row. ](../../reports/figs/v122/chart_09_sensitivity.pdf){#fig:sens width=74%}

```{=latex}
\floatplacement{figure}{htbp}
```

## 3.12 Structured-data stability, first to third audit pass (v1.25)

Study v1.25 has its own pre-registration (tag `{{V125_TAG}}`, locked on 3 December 2026 after this study's Stage 1) and re-analyses archived audit data only. It correlates each unit's SDRI at Paper A's first pass (13 November 2026) with its SDRI at this study's third pass, {{GAP13_DAYS}} days later, same protocol and fetcher, using Paper A's $\rho_w$ with a one-sided within-category permutation $p$ ({{V125_NPERM}} draws) and a 90% bootstrap interval ({{V125_NBOOT}} draws, reported only); the two secondary tests apply the same statistic to SDRI's site part (indicators 1 to 5) and its knowledge-graph part (6 to 8, Wikidata and Wikipedia). A test is CONFIRMED at $\rho_w \geq 0.70$ with $p < 0.05$, FALSIFIED below 0.50 and UNDETERMINED below 30 units; anything else is MARGINAL. The three tests were unseen before the run; v1.25's deviation log (Entry 2, written before its Stage 1) labels the fetch-outcome part of the descriptive "partly seen", because the count of each fetch outcome at each pass had been read. Stage 1 ran once on 3 December 2026 (commit `1994664`).

Table: Every test of study v1.25, in its scorer's words (`v125_verdicts.json`). $p$ is one-sided, from {{V125_NPERM}} within-category permutations. S-COI repeats each test without Denon and the five agency-tie brands.

| Test | Role | Units | $\rho_w$ | 90% interval | $p$ | Verdict | S-COI |
|:--------------------|:----------|------:|------:|:--------------|------:|:-------------|:--------------------|
| H_SDRI_Retest | primary | {{RT_N}} | {{RT_RHO}} | {{RT_LO}} to {{RT_HI}} | {{RT_P}} | {{RT_V}} | {{RT_COI_RHO}}, $n$ = {{RT_COI_N}}, {{RT_COI_V}} |
| H_SDRI_Retest_site | secondary | {{RTS_N}} | {{RTS_RHO}} | {{RTS_LO}} to {{RTS_HI}} | {{RTS_P}} | {{RTS_V}} | {{RTS_COI_RHO}}, $n$ = {{RTS_COI_N}}, {{RTS_COI_V}} |
| H_SDRI_Retest_kg | secondary | {{RTK_N}} | {{RTK_RHO}} | {{RTK_LO}} to {{RTK_HI}} | {{RTK_P}} | {{RTK_V}} | {{RTK_COI_RHO}}, $n$ = {{RTK_COI_N}}, {{RTK_COI_V}} |

H_SDRI_Retest is **{{RT_V}}**; H_SDRI_Retest_site is {{RTS_V}} and H_SDRI_Retest_kg is {{RTK_V}}. The pre-registration predicted CONFIRMED for all three. The primary test rated {{RT_N}} units ({{RT_PERSUB}}; categories left out: {{RT_DROP}}) and the site test the same units; the knowledge-graph part is rated whether or not a site could be fetched, so it covers {{RTK_N}} units ({{RTK_PERSUB}}). The lower ends of the intervals, {{RT_LO}} and {{RTS_LO}}, are far above the 0.70 bar. The knowledge-graph part did not change for any unit, so its $\rho_w$ is exactly 1 and its interval has no width. S-COI {{V125_COI_CHANGES}}.

The descriptive record (D_Change, no verdict) shows where the few changes sit. Of the {{DC_UNITS}} units present at both passes (the five defunct automotive brands, which have no own site, are left out), {{DC_SITE_CH}} of the {{DC_SITE_N}} with every site indicator read at both passes ({{DC_SITE_PCT}}) changed at least one of indicators 1 to 5 (units changed, of {{DC_FLIPS_SITE_N}}: {{DC_FLIPS_SITE}}). Of the {{DC_KG_N}} units with knowledge-graph indicators at both passes, {{DC_KG_CH}} changed any of them ({{DC_FLIPS_KG}} changes across indicators 6 to 8). The home-page fetch outcome, first pass to third, was: {{DC_TRANS}} ("partly seen"). Units fetched at the first pass and not at the third: {{DC_LOST}}; the reverse: {{DC_GAINED}}.

Paper A's own check of this kind (AQ4) re-fetched only the home page, {{GAP12}} after the first pass began (v1.25's pre-registration says "after 7 days" in its prediction and in its list of what was seen; that is an error in its text that affects no rule, and it is not yet recorded in v1.25's deviation log, where it is to be added as a dated descriptive entry), and found {{AQ4_CH}} of {{AQ4_BOTH}} units ({{AQ4_PCT}}) with a change in indicators 1 to 5 read from that page alone. Over {{GAP13_DAYS}} days and all three pages, {{DC_SITE_CH}} of {{DC_SITE_N}} changed. The two counts differ in interval and in the pages read, so they are set side by side as a description only; no test compares them.

![Left: $\rho_w$ between the first and third audit passes for SDRI and its two parts, with 90% bootstrap intervals (filled) and under S-COI (open); shaded, the CONFIRMED band ($\geq 0.70$) and the FALSIFIED band ($< 0.50$). Right: units whose indicator differs between the passes, of the units with a value at both. ](../../reports/figs/v122/chart_10_sdri_passes.pdf){#fig:v125 width=100%}

For this paper the result bears on #44. SDRI gave almost the same brand order {{GAP13_DAYS}} days apart, so the weak link between SDRI and own-site share (HB44, §3.7) does not come from a reading that drifts between audits: over these weeks the site indicators barely moved and the three knowledge-graph indicators did not change.

The retest has limits of its own. Two snapshots {{GAP13_DAYS}} days apart show short-term stability and say nothing about durability over months. The audit reads static HTML only, at most three pages per brand, from one US vantage point; sites that blocked the crawler or whose `robots.txt` could not be read at the first pass have no site score and are outside the primary and site tests, so their stability is unknown. SDRI takes nine values and its knowledge-graph part four, so ranks carry many ties ($\rho_w$ uses average ranks), and with so few changes $\rho_w$ near 1 is expected. The AQ4 contrast mixes two windows and two page sets.

## 3.13 Stage 2: the $t_6$ legs of #45 (pending)

HB45_t5t6 and HB45_t4t6 (G\* rank agreement from $t_5$ and from $t_4$ to the sixth wave) were pre-registered with HB2's statistic and bands. They run once $t_6$ is collected and scored under its own pre-registration. They cannot change GB. $t_6$ is planned for February 2027. The same wave will also carry the one pre-registered Grounding redesign (§6); HB45 tests the stability of this paper's G\*, and the redesign is tested under its own pre-registration.

# 4. Discussion

Paper A left Grounding with two open conditions. One of them now has an answer: G\* ordered brands at $t_5$ much as it did three weeks earlier (HB2), so the reliability condition is met even though per-run reliability still cannot be tested under the scorer's unit rule (HB3). Separability from Consistency held on fresh answers (HB4). The condition that stays open is a single leg. G\*'s correlation with search-on Presence was {{PA_H1_S1}} at $t_4$ and {{HB1_S1_RHO}} at $t_5$, both just above the 0.30 bar, while the search-off leg fell inside it. The $t_5$ interval of the search-on leg ({{HB1_S1_LO}} to {{HB1_S1_HI}}) spans the bar, so these data can't place the leg on either side of it. The bar asks for both legs at or below 0.30, and on the primary analysis one of them is not.

The sensitivity analyses show how close the leg sits to the line. Counting only the sources an answer cites, or leaving out skincare or spirits, would have brought it inside the band and the gate to PASS; leaving out cosmetics brings HB1 inside the band but takes HB2 below its unit floor. The completion rule was fixed before the data so that a choice like this could not be made after seeing them, and it reads the primary analysis only. GB is {{GB}}.

So Grounding stays where Paper A left it, a candidate measure reported beside Presence and Consistency, with better evidence than before that it is stable over weeks and distinct from Consistency. The calibration that would have added it to the score (AIAS 4.0) did not run on this verdict and is recorded as not run; Grounding's one further test is the redesign described in §6.

The structure studies add four observations, none of which bears on the gate. Richer structured data on a brand's own site and in Wikidata was not clearly associated with a higher own-site share; on the unseen $t_5$ half the correlation was slightly negative. Brands below the legacy models' recall floor did not lean more on their own sites, contrary to the prediction; on the raw score they leaned less, and after Presence was removed the sign turned, with neither contrast clear. The question-channel test and the identity-load test again had too few units in the two-channel categories. Brands' class shares correlated between waves above 0.20 in five of the six classes (news was the exception), which suggests that where answers about a brand get their sources is a stable property of the brand on these models, over three weeks and on the classified minority of domains; the profiles vary continuously and form no types. Most retrieved domains fall outside the six classes, so the profiles rest on the classified minority.

# 5. Limitations

Every verdict is conditional on Paper A's MARGINAL gate and the pre-registrant's decision to proceed, and Paper A's $t_4$ results were fully known at the lock; only the $t_5$ parts were unseen, and the pooled structure tests are partly seen. $t_5$ came three weeks after $t_4$ on the same models, so HB2 measures short-term stability of model and web together; the $t_6$ legs (§3.13) extend it. Search-on answers depend on each provider's search back-end and the web on the day; they are reproducible only as recorded. Gemini 4 Argon searched in fewer than one in five of its answers at either wave, so its weight in G\* is small. Most retrieved domains are classed "other" (MQ3), so every class-based result is labelled low coverage. Own-site retrieval depends on sites being indexed and open to crawlers. The phantom flags come from the six legacy models at $t_1$; identity load is construct-valid in three categories only. The study covers five categories, one market and one language (US English). $t_5$'s OpenAI model is not OpenAI's newest flagship (`gpt-6.2-astra` was listed as its most capable model on 25 November 2026); $t_5$ keeps `gpt-6-astra` for parity with $t_4$. Two model questions the pre-registration left open (§4) stay open here: whether Anthropic's `claude-mythos-5-2`, listed Active at the lock, is generally available, and whether Google's Gemini 4 Carbon, listed as generally available beside Gemini 4 Argon, is the newer flagship. If either is, it is a further limitation of the same kind; neither would change a model ID or a test, and $t_5$ stayed on Gemini 4 Argon. There is no correction for multiple tests; every verdict is reported.

# 6. What follows

Two things remain on the record for this study. Stage 2 runs the $t_6$ legs of #45 once $t_6$ is collected and scored (§3.13). Study v1.25, the retest of the structured-data index from the first to the third audit pass, has run and is reported in §3.12. On 10 December 2026 the pre-registrant decided what follows: one redesign of Grounding, with its own pre-registration locked before $t_6$'s answers exist, tested once on $t_6$ (planned for February 2027). A PASS would make Grounding part of AIAS 4.0; any other verdict closes the component. This paper's locked rules and verdicts do not change, and Stage 2 (§3.13) is a separate test that cannot change GB.

# Declarations {-}

## Conflict of interest {-}

The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study performs no new brand selection: it re-uses Paper A's 112 units of the five omnibus registries (v0.19 to v0.23) and carries forward each registry's source-phase COI handling unchanged. The third audit pass fetches public pages of the registry brands' own websites; it contacts no brand and buys nothing. The items of record are quoted from their source records, as in this study's locked pre-registration (§14); the agency and supply items use the fuller wording of the programme's later locked Declarations (v1.26), and the closing sentence of the agency item is quoted from this study's §14 verbatim.

*v0.19 audiophile headphones* (`osf/v19/PRE_REGISTRATION_v0_19.md` §2.3): "AKG removed from Cell A short-list; Denon substituted. AKG is Samsung-owned since 2016. The author's COI declaration names Samsung; including AKG would invite the kind of reviewer suspicion AIAS™ 1.0 does not need to absorb. Denon carries comparable heritage stature (founded 1910; AH-D7000 → D9200 audiophile line) and removes the question. Decision rationale recorded here for audit trail." (Also recorded as Entry 1 of the deviations section of the v0.19 paper, §5.) [Harman, AKG's owner, became a Samsung subsidiary in March 2017; the deal was agreed in November 2016.]

*v0.22 automotive* (v0.22 Declarations §COI): "Samsung subsidiaries hold tier-2/3 component supply relationships with several brands in the v0.22 registry: Harman International (audio systems) supplies Mercedes-Benz, BMW, and other premium automotive OEMs; Samsung SDI (battery cells) supplies BMW (i-series), Volkswagen Group brands including Bentley and Porsche (Stellantis-adjacent platforms), and others; Samsung Display (infotainment) supplies Mercedes-Benz and BMW. Tesla and Polestar also have tangential Samsung-component exposure at the parts level. These are non-competitive supply relationships; Samsung Electronics America does not produce or market passenger car brands and has no brand-level competitive overlap with any v0.22 registry entry. The COI was screened and documented in DEVIATIONS Entry 0 (Part B) of the pre-registration module; no operational restriction on registry composition was imposed."

*Agency work and further supply items* (v0.62 DEVIATIONS Entry 0, Part F; screen of all 112 units, 11 November 2026): the screen found agency work for five registry brands by Cheil Worldwide, a Samsung affiliate, or by Iris, the Cheil-owned agency: Chevrolet (Cheil Worldwide, a spot for GM Korea, 2017), BMW (Iris, consumer PR for BMW Group in the UK, 2018), Bentley (Iris, experiential agency of record for Bentley Motors in the Americas, 2021), Jack Daniel's (Iris, UK digital agency, 2022, later replaced) and Eucerin (Iris with Cheil Brazil, Cheil Chile and Cheil UAE, lead search partners for Beiersdorf's skincare brands in Latin America, Brazil and MENAT, 2024). These are agency relationships; no ownership tie is involved. The same screen found two automotive supply relationships beyond the v0.22 record, handled like the v0.22 supply relationships (disclosed, non-competitive, no restriction on registry composition): Samsung Electronics' \$16.5 billion contract to supply semiconductors to Tesla (2025 to 2033) and Samsung SDI's seven-year battery supply agreement with Hyundai Motor Co. (2023). Agency accounts change and are not fully public, so this screen is not exhaustive. As this study's locked pre-registration (§14) puts it: "The same screen recorded, as disclosed but not flagged, Tesla and Hyundai (supply) and Hotel Shilla (retail)."

Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. Source: HARMAN press release, Business Wire, September 23, 2025.

Handling in v1.22: Denon and the five agency-tie brands stay in every analysis (no brand selection is made here); every verdict-bearing test is also reported without those six units (sensitivity S-COI, §3.11), with any test that reads differently listed. Samsung Electronics had no role in the design, conduct, analysis or reporting of this work.

## Funding {-}

Self-funded. No external funding supported this research, and this study made no paid model call.

## Ethics {-}

No human subjects. The re-audit reads public web pages under the protocol's `robots.txt` and rate rules.

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.

## Data and code availability {-}

Deposited at OSF (osf.io/ec6wh), `methodology/v1_22/`, before $t_5$'s first call: the locked pre-registration and its drafts, the lock manifest, the deviation log's anchor file and the decision record, the scorer with its tests, and the synthetic dry-run records (`prereg/`, `anchor/`, `scripts/`, `dryrun/`). At publication the deposit adds the Stage 1 outputs (`outputs/stage1/`, with the per-unit G\* tables of both waves and HB2's record for v0.45), the post-lock supplement, the $t_5$ brand table with its check, the third-pass audit records and SDRI table, the continued deviation log, and this paper with the scripts that fill it and draw its figures (branch `v1.22-paper` of github.com/thirdsystem-aias/aias). The descriptives the paper summarizes are given in full there (D45's class mix by category and the units whose own domain was retrieved at one wave only in `outputs/stage1/v122_stage1.json`; D48's $R^*$ column in the supplement). The $t_4$ and $t_5$ answers are in the deposits of v0.42 and v0.45. Study v1.25's locked pre-registration, scorer and anchor are deposited under `methodology/v1_25/`; its Stage 1 verdict file (branch `gb-remaining-prereg`, commit `1994664`), from which §3.12 is filled, is copied unchanged into this paper's branch.

# References {-}

\begingroup\small\setstretch{1.15}\setlength{\parskip}{5pt}

Brown, W. (1910). Some experimental results in the correlation of mental abilities. *British Journal of Psychology*, 3(3), 296--322.

Cliff, N. (1993). Dominance statistics: Ordinal analyses to answer ordinal questions. *Psychological Bulletin*, 114(3), 494--509.

González Castro, P. U. (2026a). *AI Availability: Extending Mental and Physical Availability into Algorithmic Retrieval*. SSRN 6659000.

González Castro, P. U. (2026b). *AI Availability as a Third Measurable Layer of Brand Availability: Five-Substrate Empirical Anchoring of the AIAS™ Presence Measurement Protocol, Synthesis under Locked v1.6 Methodology* (AIAS 1.0). SSRN 6817841.

González Castro, P. U. (2026c). *A Mean-Independent Consistency Instrument for Cross-Model AI Presence: Redesigning CPC on a Quasi-Binomial Dispersion Basis* (AIAS Methodology v1.8). SSRN 6963359.

González Castro, P. U. (2026d). *One Score or Two? Calibrating a Presence and Consistency Composite for AI Brand Availability: A Pre-Registered Calibration with Blind Five-Month Confirmation (AIAS™ Methodology v1.9)*. Third System, <https://thirdsystem.ai/files/papers/v1_9_ssrn_paper.pdf>; OSF, <https://osf.io/ec6wh/files/osfstorage/6af1fd459966c813ee53ba87>.

González Castro, P. U. (2026e). *Presence and Consistency: A Two-Component Measurement of AI Availability. The AIAS™ 2.0 Synthesis*. SSRN 7717659; OSF `ec6wh/aias_2_0`.

González Castro, P. U. (2026f). *Grounding: What Search-On AI Answers about Brands Retrieve. Instrument, Cross-Category Baseline and Separability Gate for a Grounding Component of AI Availability (AIAS™ Methodology v1.13)*. Third System, <https://thirdsystem.ai/files/papers/v1_13_paper.pdf>; OSF, <https://osf.io/ec6wh/files/osfstorage/6af354ddf04a1bd020eb3081>.

González Castro, P. U. (2026g). *Situation Sampling, Phantom Brands, Identity Load and Brand Profiles in AI Coverage Answers: A Pre-Registered Confirmatory Re-Analysis of Coverage Paper A (AIAS™ Methodology v1.19)*. Third System, <https://thirdsystem.ai/files/papers/v1_19_ssrn_paper.pdf>.

González Castro, P. U. (2026h). *Presence, Consistency and Coverage: A Three-Component Measurement of AI Availability. The AIAS™ 3.0 Release*. OSF `ec6wh`, AIAS 3.0 folder.

Sharp, B. (2010). *How Brands Grow: What Marketers Don't Know*. Oxford University Press.

Spearman, C. (1910). Correlation calculated from faulty data. *British Journal of Psychology*, 3(3), 271--295.

Tibshirani, R., Walther, G., and Hastie, T. (2001). Estimating the number of clusters in a data set via the gap statistic. *Journal of the Royal Statistical Society: Series B*, 63(2), 411--423.

Ward, J. H., Jr. (1963). Hierarchical grouping to optimize an objective function. *Journal of the American Statistical Association*, 58(301), 236--244.

Programme records cited by version (OSF `ec6wh`; github.com/thirdsystem-aias/aias): the $t_4$ wave, v0.42 (tags `v0.42-prereg-r1`, `v0.42-acquisition-locked`); the $t_5$ wave, v0.45 (tags `v0.45-prereg-r1`, `v0.45-acquisition-locked`, `v0.45-scored`); the structured-data retest, v1.25 (tag `v1.25-prereg-r1`); the omnibus registries of v0.19 (audiophile headphones, SSRN 6809182), v0.20 (skincare, SSRN 6811441), v0.21 (cosmetics, SSRN 6815378), v0.22 (automotive, SSRN 6829118) and v0.23 (premium spirits, SSRN 6834298); identity load, v0.37. HARMAN press release, Business Wire, September 23, 2025, <https://www.businesswire.com/news/home/20250923135384/en/HARMAN-Completes-Sound-United-Acquisition-to-Expand-Premium-Audio-Leadership>.

\endgroup
