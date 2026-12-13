---
title: "Does the Question's Wording Move the Brand Order? Coverage Breadth under Three Wordings"
subtitle: "Coverage Paper B, new collection (AIAS™ Methodology v1.26)"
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

{\LARGE \textbf{Does the Question's Wording Move the Brand Order?\\ Coverage Breadth under Three Wordings}}\\[8pt]

{\large Coverage Paper B, new collection (AIAS™ Methodology v1.26)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registration: \texttt{v1.26-prereg-r1} (commit \texttt{{{TAG_COMMIT}}}), locked on 3 December 2026 and deposited on OSF\\
(\texttt{ec6wh}, \texttt{methodology/v1\_26/}) before the first v1.26 call\\[4pt]
Collection: 5 December 2026, {{T_START}} to {{T_END}} UTC; scored once, {{T_SCORED}} UTC the same day\\

\end{center}
\end{titlepage}

# Abstract {-}

Coverage Paper A (AIAS Methodology v1.12) defined Cov\*, a score for how widely AI answers name a brand across the buying situations of its category, and asked every situation with one question sentence. This pre-registered study asks whether Cov\* orders brands the same way when that sentence changes. The {{CEPS}} situations of Paper A were asked again, in one session, in three wordings: Paper A's ("Which … brands would you suggest? Name several brands."), a fixed list length ("Name five brands.") and a "best" wording ("Which … brands are best for this?"), {{RUNS}} runs each, to Claude Fable 5.2, GPT-6 Astra and Gemini 4 Argon (Paper A's panel) and to GPT-6.2 Astra; all {{ANSWERED}} calls were answered, for {{SPEND}}. The rule compares each variant with a retest: Paper A's own wording asked again three weeks after Paper A.

The retest held: Cov\* computed on the new Paper A-wording answers ordered brands as Paper A had, $\rho_w$ = {{RT_RHO}} ($n$ = {{RT_N}}; {{RT_V}}). The "best" wording kept that order, $\rho_w$ = {{W2_RHO}} against the same-session Paper A wording ($n$ = {{W2_N}}; $\Delta$ = {{D_W2}}; {{W2_V}}). "Name five brands" did not: $\rho_w$ = {{W1_RHO}} ($n$ = {{W1_N}}; $p$ = {{W1_P}}; $\Delta$ = {{D_W1}} against a FALSIFIED line of {{GAP_FALS}}; {{W1_V}}). Because one primary test failed, the pre-registered study verdict is **{{OVERALL}}**. The pre-registration had predicted MARGINAL for the five-brand wording and CONFIRMED for the "best" wording. Five-brand answers named fewer registry brands ({{LL_W1_MEAN}} per situation answer against {{LL_W0_MEAN}}), and fewer brands reached the rating floor ({{RATED_N3_W1}} against {{RATED_N3_W0}}). Under the five-brand wording, separability from the naming rate was MARGINAL ($\rho_w$ = {{SEP1_RHO}}); under the "best" wording it held ({{SEP2_RHO}}). On the newest-flagship panel the same pattern appeared (five brands {{NF1_V}}, {{NF1_RHO}}; "best" {{NF2_V}}, {{NF2_RHO}}). Of seven pre-registered sensitivity analyses, a lower rating floor turns the five-brand test MARGINAL, a higher one leaves every test below its unit floor, and restricting to the brands rated in all four answer sets turns the retest MARGINAL. A coding sensitivity filed after the registered scoring (apostrophe and hyphen forms, DEVIATIONS Entry 3) changes {{SQ_CELLS}} coded cells and one label: the newest-flagship "best" test is coding-sensitive (CONFIRMED to {{QNF2_V}}, $\rho_w$ = {{QNF2_RHO}}); the study verdict is unchanged.

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; large language models; category entry points; question wording; test-retest reliability; measurement invariance

**JEL codes:** M31; L86, L15, D83, M37

**Paper status:** Pre-registered methodology paper with a new collection (Paper B of the Coverage component). Collection and scoring ran once, after the lock and the OSF deposit of the pre-registration. Study verdict {{OVERALL}}. Deviations: four entries (§2.9); a drafted fifth (a cost stop) was not filed.

# 1. Introduction

AI Availability, the discoverability and representation of a brand in the outputs of large language models, has been proposed as a third layer of brand availability (González Castro, 2026a) beside the Mental and Physical Availability of the Ehrenberg-Bass tradition (Sharp, 2010), within the Tri-System framework (González Castro, 2026g). The AIAS programme builds the components of an AI availability score one at a time, each pre-registered and locked before it is used. Presence records whether and how often models name a brand (González Castro, 2026b); Consistency records how evenly the models of a panel name it (González Castro, 2026c, 2026d).

Coverage Paper A (González Castro, 2026e) added a third question: across the buying situations of a category (category entry points, after Romaniuk and Sharp, 2016), is a brand named in many of them or only in a few? It asked brand-free situation questions and scored each brand's breadth, Cov\*, against the spread that situation-blind naming would give with the same number of mentions. Its gate returned {{PA_VERDICT}}: Cov\* was separable from Presence, from Consistency and from the brand's own naming rate ($\rho_w$ = {{PA_H3}}), and its split-half reliability was {{PA_H4_REL}} ($r$ = {{PA_H4_R}}). A confirmatory re-analysis of Paper A's answers (v1.19; González Castro, 2026f) found that the brand order depends partly on which situations are in the set, and could not test wording, because Paper A asked only one.

Every Paper A question ended with the same sentence: "Which [category] brands would you suggest? Name several brands." A measure meant to describe a brand should not depend much on how that sentence is phrased. This study asks the same {{CEPS}} situations again in Paper A's wording and in two variants, in the same session, and tests whether Cov\* keeps its brand order under each variant (RQ1). Because Paper A measured repeatability only across halves of the situation set, the study also asks how repeatable Cov\* is when Paper A's own wording is asked again about three weeks later (RQ2); that retest is the benchmark against which the variants are judged. It further asks whether, under each wording, situations still change which brands are named and Cov\* stays separable from the naming rate (RQ3), and whether the result holds when OpenAI's newest flagship replaces the model Paper A used (RQ4).

The two variants change the question along the two lines most likely to move a list. W1 fixes the list length ("Name five brands."), which shortens lists and lowers the number of mentions per brand. W2 asks for the best ("Which … brands are best for this?"), the superlative Paper A's drafting rules kept out and the form a buyer often types. The pre-registration (§3.1) gives the budget reason for two variants and why the other two phrasings Paper A listed were left for later.

# 2. Method

## 2.1 Units, situations and wordings

The units are the {{UNITS}} brand units of the programme's five omnibus registries, unchanged from Paper A: v0.19 audiophile headphones (16), v0.20 skincare, v0.21 cosmetics, v0.22 automotive and v0.23 premium spirits (24 each). The situations are Paper A's {{CEPS}} category entry points, 14 per category, two for each of seven cue types (why, when, where, while, with whom, with what, how feeling), with Paper A's exact situation sentences, plus one control question per category (C0) without a situation. Each arm asks the same {{PROBES_ARM}} probes; only the question sentence changes. A builder checks that every situation sentence is Paper A's, byte for byte, and a check of every registry alias against all probes found no brand name (`MC_BrandFree`, run before the lock).

Table: The three arms (pre-registration §3.1). The automotive form is in brackets.

| Arm | Question sentence after each situation | Control question (C0) |
|:-------------|:---------------------------------------------|:------------------------------|
| W0, Paper A's wording, asked again | Which [noun] brands would you suggest? Name several brands. (… suggest buying new? …) | the question alone |
| W1, fixed list length | Which [noun] brands would you suggest? Name five brands. | the question alone |
| W2, "best" wording | Which [noun] brands are best for this? Name several brands. (Which car brands are best to buy new for this? …) | Which [noun] brands are best? Name several brands. |

## 2.2 Models and collection

Panel N3, the primary panel, is Paper A's: Claude Fable 5.2 (`claude-fable-5-2`), GPT-6 Astra (`gpt-6-astra`) and Gemini 4 Argon (`gemini-4-argon`), so that a wording result is not confounded with a change of model. Panel NF replaces GPT-6 Astra with GPT-6.2 Astra (`gpt-6.2-astra`), listed by OpenAI as its most capable model when the study was drafted; it is the programme's forward panel and enters only the secondary NF tests. The models' availability was re-read on the vendors' pages within 48 hours of the first call.

The design is 4 models × {{PROBES_ARM}} probes × 3 arms × {{RUNS}} runs = {{EXPECTED}} independent calls, {{PER_MA}} per model and arm, without tools (S0) and without a system prompt. Decoding is Paper A's: no temperature, top-p, top-k or reasoning-effort parameter was sent, and the output cap was 16,384 tokens. Call functions, retry policy and the rule on served model IDs were imported unchanged from Paper A's collection script. One worker per model ran the runs in order; within a run, the probes of the three arms were sent in one seeded random order, the same for every model, so wording is not confounded with time of asking. The collection script refused to start until the pre-registration tag was on the public repository, its OSF deposit was recorded, and the programme's previous paid collection was recorded complete; it checked the time window and the cost guard before every request (hard cap {{CAP}}, pause at {{PAUSE}}; pre-registered estimate {{CENTRAL}} central, {{HIGH}} high).

## 2.3 Mentions, Cov\* and statistics

All definitions are Paper A's, imported from its locked files. A brand is mentioned when the certified detector of its category finds it in the visible answer text with URLs removed; the coder is v0.42's, unchanged and checked against its pin before coding. For brand $b$ and model $m$, with $n$ the number of $m$'s answered situation answers that name $b$ and $c$ the number of situations it is named in at least once, $\beta_{b,m} = (c - E_{b,m})/(c_{\max} - c_{\min})$, where $E_{b,m}$ is the exact expected number of situations touched given $n$ under a situation-blind null fitted on the other registry brands of the category. $\text{Cov}^*_b = 50\,(1 + \overline{\beta}_{b,\cdot})$, the mean over the panel's models that name $b$. Cov\* is rated when the panel's mentions of $b$ total at least 14 and at least two panel models name it. Cov\* and the naming rate $\pi_{\text{cov}}$ are computed separately for each arm, on that arm's answers alone.

Correlations are Paper A's pooled within-category Spearman $\rho_w$: values are ranked within category, the ranks are centred on the category mean, and Pearson's $r$ is taken over the pooled centred ranks; only categories with at least five units in the comparison enter, and a test needs at least 30 units and three categories. Permutation $p$-values shuffle within category ({{N_PERM}} draws); intervals are percentile 95% intervals from {{N_BOOT}} bootstrap resamples of units within category, reported only. Seeds were fixed in the pre-registration.

## 2.4 Hypotheses and verdict rules

The retest benchmark is $\rho_T = \rho_w(\text{Cov}^*_{\text{Paper A}}, \text{Cov}^*_{W0})$ on N3: Paper A's answers of 14 November 2026 against this study's W0 answers. Each variant is compared with W0 in the same session, $\rho_k = \rho_w(\text{Cov}^*_{W0}, \text{Cov}^*_{Wk})$, and judged by the gap $\Delta_k = \rho_T - \rho_k$: a positive gap means the wording moves the brand order more than asking the same wording again three weeks later does. All primary tests use the units rated in both compared arms.

Table: Pre-registered hypotheses and verdict rules (pre-registration §4.2), summarized; the $n$ floor is 30 units in at least three categories (§2.3).

| Test | Tier | Statistic | CONFIRMED | FALSIFIED | UNDETERMINED |
|:--------------|:----------|:----------------------------|:-------------------|:-------------------|:-------------------|
| H33_W1 | primary | $\Delta_{W1} = \rho_T - \rho_{W1}$, one-sided $p$ of $\rho_{W1}$ | $\Delta \leq$ {{GAP_CONF}} and $p <$ {{ALPHA}} | $\Delta \geq$ {{GAP_FALS}} or $p \geq$ {{ALPHA}} | $n < 30$, or $\rho_T <$ {{BENCH_MIN}} |
| H33_W2 | primary | the same for W2 | as H33_W1 | as H33_W1 | as H33_W1 |
| H33_Retest | secondary (benchmark) | $\rho_T$, one-sided $p$ | $\rho_T \geq$ {{RET_CONF}} and $p <$ {{ALPHA}} | $\rho_T <$ {{RET_FALS}} or $p \geq$ {{ALPHA}} | $n < 30$ |
| H33_Sep_W1, H33_Sep_W2 | secondary | $\rho_w(\text{Cov}^*_{Wk}, \pi_{\text{cov},Wk})$, two-sided $p$ reported | $\lvert\rho_w\rvert \leq 0.30$ | $\lvert\rho_w\rvert \geq 0.50$ | $n < 30$ |
| H33_NF_W1, H33_NF_W2 | secondary | H33_Wk's rule on panel NF, against N3's $\rho_T$ | as H33_Wk | as H33_Wk | as H33_Wk |

Otherwise a test is MARGINAL. The study verdict is FALSIFIED if H33_W1 or H33_W2 is FALSIFIED; otherwise UNDETERMINED if either is UNDETERMINED; otherwise CONFIRMED if both are CONFIRMED; otherwise MARGINAL. Secondary tests never change it. The rule compares with a retest because Paper A measured repeatability only across halves of the situations; a fixed band could call wording unstable when the cause is ordinary noise between collections. The {{BENCH_MIN}} floor on $\rho_T$ stops a noisy benchmark from passing anything. A simulation on worlds built from Paper A's answers, run before the lock, set the bands and showed that a pure shortening of W1's lists is often caught, while small reshuffles of which situations a brand is named for are seldom caught (pre-registration §5).

## 2.5 Checks

Per arm, before any test is read: `MC_Complete` (at least {{MC_COMPLETE_MIN}} of the {{EXPECTED}} calls answered; a model below {{MC_MODEL_MIN}} in an arm leaves that arm's panel statistics), `MC_Served` (served model ID equal to the requested one or a dated snapshot), `MC_Settings`, `MC_Truncation` (more than {{MC_TRUNC}} of a model's calls at the output cap is flagged), and `MC_Situation`, Paper A's instrument check: it passes if the pooled mean of $J_{\text{within}} - J_{\text{between}}$ is at least 0.10 and the pooled mean $J_{\text{between}}$ at most 0.60, where $J$ is the Jaccard similarity of the registry brands named in two answers, between runs of the same situation (within) or between situations (between). A variant arm that fails makes its H33_Wk UNDETERMINED; a W0 failure is reported and changes no verdict (DEVIATIONS Entry 0, Part E). `MC_ListLength` (descriptive) reports registry brands per answer in each arm.

## 2.6 Sensitivity analyses

Pre-registered (§7), reported beside the verdicts and never changing one: S1 rating floors of 6 and 28 mentions; S2 Paper A's equal-weight null; S3 the uncentred $\rho_w$; S4 without Denon and the five brands with an agency tie listed in the Declarations; S5 each category left out in turn; S6 raw Cov ($k = 2$) in place of Cov\*; S7 only the units rated in all four of Paper A, W0, W1 and W2. A further coding sensitivity, S-Q+, was added after the registered scoring under DEVIATIONS Entry 3 (§2.9, §3.10).

## 2.7 Predictions

Stated in the pre-registration (§9) before any v1.26 answer existed: H33_Retest CONFIRMED; H33_W2 CONFIRMED ("best" changes which brands lead more than which situations they are named for); H33_W1 MARGINAL (five-brand lists cut mentions, so fewer brands reach the floor and the order is noisier); H33_Sep CONFIRMED under both variants; `MC_Situation` passing in every arm.

## 2.8 Pre-registration, lock and run

The pre-registration (revision r1) was approved by the pre-registrant on 3 December 2026 and locked at tag `v1.26-prereg-r1` (commit `{{TAG_COMMIT}}`), pushed, and deposited on OSF (`ec6wh`, `methodology/v1_26/`, {{OSF_FILES}} files verified by SHA-256) on {{OSF_TIME}} UTC. The collection ran on 5 December 2026 from {{T_START}} to {{T_END}} UTC in {{PASSES}} pass, with {{MISSING}} calls left unanswered; the guard recorded {{SPEND}} of billed spend. The coding (Paper A's coder through Paper A's own coding path) and the one registered scoring run followed; the scorer wrote its once-only record at {{T_SCORED}} UTC, before any statistic, and refuses a second run. Every number in §3.1 to §3.8 is from that run's verdict file (`outputs/v126_verdicts.json`).

## 2.9 Deviations

The deviation log has four entries. Entries 0 and 1 are in the locked anchor file; later entries are appended in a continued log, never edited.

- **Entry 0** (before the lock, before any call). Records that no v1.26 answer existed; the conflict-of-interest handling (Denon and the five agency-tie brands stay in every analysis and leave in S4); the format of the record that the previous paid collection (study v0.48) had ended, which the collection script checks; the rule that a W0 failure of `MC_Situation` is reported and changes no verdict; and the per-cue-type occupancy descriptive added to the scorer.
- **Entry 1** (the lock). Records the pre-registrant's approval and the lock steps; no rule changed.
- **Entry 2** (after the lock, before any call). A locked kit test asserts that the real data folder does not exist; the availability record the pre-registration requires lives in that folder, so the test fails (39 of 40 pass; all 40 pass in a clean copy without it). The test was left unchanged.
- **Entry 3** (filed on 5 December 2026, after the collection, the registered coding and the registered scoring run, and before the S-Q+ re-score). An audit before the collection found that the pinned coder misses "Paula's Choice" and "L'Oréal Paris" when the apostrophe is a typographic one, and some hyphenated or accented names when written with other dash or accent forms. The locked coding stays primary. Entry 3 adds a coding sensitivity, S-Q+, that reads those characters as their plain forms on both Paper A's and this study's answers and re-scores once. Its definition was drafted on 3 December, before any v1.26 answer existed, but it was approved and filed only after the registered verdicts existed; the entry states this, and S-Q+ can change no registered verdict (§3.10).
- **A drafted further entry** (a read-only cost stop on the first GPT-6.2 Astra answers) was not filed, because the collection finished at {{SPEND}}, under the cap.

# 3. Results

## 3.1 The collection and the checks

All {{ANSWERED}} calls were answered in the first pass, {{PER_MA}} per model and arm, so no model left any arm's panel. Every served model ID equalled the requested one ({{SERVED_EXACT}} records; `MC_Served` excluded {{SERVED_EXCL}}), every call carried the recorded settings ({{SETTINGS_OK}}), and {{AT_CAP}} answers ended at the output cap. Billed cost was {{COST_FABLE}} for Claude Fable 5.2, {{COST_GPT6}} for GPT-6 Astra, {{COST_GPT62}} for GPT-6.2 Astra and {{COST_ARGON}} for Gemini 4 Argon, {{SPEND}} in all.

Situations changed which brands were named in every arm, so `MC_Situation` passed throughout and no test was made UNDETERMINED by it. W1's lists were shorter, as intended.

Table: Checks and descriptives per arm. `MC_Situation` and units rated on the panel named; list-length rows over the situation answers of all four models; words per answer over all answers of the arm. $J$: mean Jaccard similarity of registry-brand sets.

| | W0 (Paper A's wording) | W1 (five brands) | W2 ("best") |
|:------------------------------------------|------:|------:|------:|
| `MC_Situation`: $J_{\text{within}} - J_{\text{between}}$ | {{MCS_W0_D}} | {{MCS_W1_D}} | {{MCS_W2_D}} |
| `MC_Situation`: $J_{\text{between}}$ | {{MCS_W0_B}} | {{MCS_W1_B}} | {{MCS_W2_B}} |
| `MC_Situation` | {{MCS_W0_PASS}} | {{MCS_W1_PASS}} | {{MCS_W2_PASS}} |
| Situation answers | {{LL_W0_N}} | {{LL_W1_N}} | {{LL_W2_N}} |
| Registry brands per situation answer | {{LL_W0_MEAN}} | {{LL_W1_MEAN}} | {{LL_W2_MEAN}} |
| Answers naming at most five registry brands | {{LL_W0_LE5}} | {{LL_W1_LE5}} | {{LL_W2_LE5}} |
| Words per answer | {{WORDS_W0}} | {{WORDS_W1}} | {{WORDS_W2}} |
| Units rated (N3) | {{RATED_N3_W0}} | {{RATED_N3_W1}} | {{RATED_N3_W2}} |
| Units rated (NF) | {{RATED_NF_W0}} | {{RATED_NF_W1}} | {{RATED_NF_W2}} |

For comparison, Paper A's answers rated {{RATED_N3_PaperA}} units on N3, and Paper A's own `MC_Situation` difference was {{PA_MCS_D}}.

## 3.2 The retest benchmark

On the {{RT_N}} units rated both in Paper A and in this study's W0 answers ({{RT_PERCAT}}), Cov\* ordered brands much as it had three weeks earlier: $\rho_T$ = {{RT_RHO}} (95% interval {{RT_LO}} to {{RT_HI}}; one-sided $p$ = {{RT_P}}). H33_Retest is **{{RT_V}}**, as predicted, and the benchmark is above the {{BENCH_MIN}} floor, so both primary tests can be decided. With $\rho_T$ = {{RT_RHO}}, a variant is CONFIRMED if its $\rho_k$ is at least {{LINE_CONF}} (with $p <$ {{ALPHA}}) and FALSIFIED if its $\rho_k$ is at or below {{LINE_FALS}} or not significant. The retest is lower than the medians of the simulated worlds the pre-registration judged better calibrated, and nearer those of its less repeatable worlds: re-asking the same question moves the order noticeably, which is why the variants are judged against it.

## 3.3 "Name five brands" (H33_W1)

On the {{W1_N}} units rated under both W0 and W1 ({{W1_PERCAT}}), the brand order agreed weakly: $\rho_{W1}$ = {{W1_RHO}} (95% interval {{W1_LO}} to {{W1_HI}}; one-sided $p$ = {{W1_P}}). The gap to the retest is $\Delta_{W1}$ = {{D_W1}}, above the FALSIFIED line of {{GAP_FALS}}, and $p$ is above {{ALPHA}}; either alone falsifies. H33_W1 is **{{W1_V}}**. The pre-registration had predicted MARGINAL.

The mechanism the pre-registration anticipated is visible in the descriptives (§3.8, Figure 4): five-brand answers named {{LL_W1_MEAN}} registry brands per situation answer against {{LL_W0_MEAN}} under W0, and {{LL_W1_LE5}} named at most five. Fewer mentions per brand meant fewer rated brands ({{RATED_N3_W1}} against {{RATED_N3_W0}}) and a coarser count of situations touched for those that remained. The test cannot say how much of the change is the shorter list and how much is a different choice of brands per situation; it shows that the order of the rated brands moved much more than re-asking moves it.

![$\rho_w$ of Cov\* for the retest and each variant on panel N3, with 95% bootstrap intervals. Dashed: $\rho_T - 0.10$ (a variant at or above it, and significant, is CONFIRMED); dotted: $\rho_T - 0.25$ (at or below it, FALSIFIED). ](../../reports/figs/v126/chart_01_primary.pdf){#fig:primary width=100%}

## 3.4 The "best" wording (H33_W2)

On the {{W2_N}} units rated under both W0 and W2 ({{W2_PERCAT}}), the brand order held: $\rho_{W2}$ = {{W2_RHO}} (95% interval {{W2_LO}} to {{W2_HI}}; one-sided $p$ = {{W2_P}}). The gap to the retest is $\Delta_{W2}$ = {{D_W2}}: the "best" wording moved the order no more than re-asking Paper A's wording did. H33_W2 is **{{W2_V}}**, as predicted. The simulation showed that this test seldom detects small reshuffles of which situations a brand is named for (§2.4), so CONFIRMED means that "best" moves the order no more than re-asking does, at the precision of about {{W2_N}} rated brands; it does not rule out a small effect.

## 3.5 Study verdict

H33_W1 is FALSIFIED, so under the locked rule the study verdict is **{{OVERALL}}**, whatever H33_W2's verdict. Cov\*'s brand order is not invariant to the question sentence: it survived a change of what the asker wants ("best for this") and did not survive a cap on how many brands are asked for.

Table: Every pre-registered test of the registered run, in the scorer's words. $\Delta$ is $\rho_T - \rho_k$ ($\rho_T$ from N3 for the NF tests, labelled cross-panel benchmark). $p$ is one-sided for the retest and the wording tests and two-sided for separability. H33_NF_W2 is coding-sensitive (§3.10).

| Test | Panel | Units | $\rho_w$ | 95% interval | $p$ | $\Delta$ | Verdict |
|:----------------|:----|------:|------:|:-----------------|------:|------:|:-------------|
| H33_Retest | N3 | {{RT_N}} | {{RT_RHO}} | {{RT_LO}} to {{RT_HI}} | {{RT_P}} | | {{RT_V}} |
| H33_W1 | N3 | {{W1_N}} | {{W1_RHO}} | {{W1_LO}} to {{W1_HI}} | {{W1_P}} | {{D_W1}} | {{W1_V}} |
| H33_W2 | N3 | {{W2_N}} | {{W2_RHO}} | {{W2_LO}} to {{W2_HI}} | {{W2_P}} | {{D_W2}} | {{W2_V}} |
| H33_Sep_W1 | N3 | {{SEP1_N}} | {{SEP1_RHO}} | {{SEP1_LO}} to {{SEP1_HI}} | {{SEP1_P}} | | {{SEP1_V}} |
| H33_Sep_W2 | N3 | {{SEP2_N}} | {{SEP2_RHO}} | {{SEP2_LO}} to {{SEP2_HI}} | {{SEP2_P}} | | {{SEP2_V}} |
| H33_NF_W1 | NF | {{NF1_N}} | {{NF1_RHO}} | {{NF1_LO}} to {{NF1_HI}} | {{NF1_P}} | {{D_NF1}} | {{NF1_V}} |
| H33_NF_W2 | NF | {{NF2_N}} | {{NF2_RHO}} | {{NF2_LO}} to {{NF2_HI}} | {{NF2_P}} | {{D_NF2}} | {{NF2_V}} |
| **Study verdict** | | | | | | | **{{OVERALL}}** |

## 3.6 Separability from the naming rate under each variant

![Within-category $\rho_w$ of Cov\* with the naming rate $\pi_{\text{cov}}$ in each variant arm, with 95% bootstrap intervals, against Paper A's value. Shaded: $|\rho_w| \leq 0.30$; dotted: $|\rho_w| = 0.50$. ](../../reports/figs/v126/chart_02_separability.pdf){#fig:sep width=85%}

Paper A's Cov\* was separable from the brand's own naming rate ($\rho_w$ = {{PA_H3}}). Under W2 it still was: $\rho_w$ = {{SEP2_RHO}} ({{SEP2_N}} units; two-sided $p$ = {{SEP2_P}}), H33_Sep_W2 **{{SEP2_V}}**. Under W1 the correlation rose to {{SEP1_RHO}} ({{SEP1_N}} units; $p$ = {{SEP1_P}}; interval {{SEP1_LO}} to {{SEP1_HI}}), just above the 0.30 line, so H33_Sep_W1 is **{{SEP1_V}}**, against a prediction of CONFIRMED. With five-brand lists, breadth leans a little more on how often a brand is named, though the interval spans both sides of the line.

## 3.7 The newest flagships (NF)

With GPT-6.2 Astra in place of GPT-6 Astra, the same split appeared. Under W1, $\rho$ = {{NF1_RHO}} ({{NF1_N}} units; $p$ = {{NF1_P}}; $\Delta$ = {{D_NF1}}), **{{NF1_V}}**; under W2, $\rho$ = {{NF2_RHO}} ({{NF2_N}} units; $p$ = {{NF2_P}}; $\Delta$ = {{D_NF2}}), **{{NF2_V}}**, just inside the {{GAP_CONF}} line. Both NF tests are judged against N3's retest, because Paper A did not ask GPT-6.2 Astra; this is the cross-panel benchmark the pre-registration names. The NF "best" result is the one registered verdict that the coding sensitivity changes (§3.10).

![$\rho_w$ of Cov\* between W0 and each variant on panel N3 and on the newest-flagship panel NF, with 95% bootstrap intervals; lines as in Figure 1, from N3's $\rho_T$. The NF "best" result is coding-sensitive (§3.10). ](../../reports/figs/v126/chart_03_panels.pdf){#fig:nf width=85%}

## 3.8 Descriptives: list length, overlap and categories

Shorter lists were the visible effect of W1 (Figure 4). Answers were shorter ({{WORDS_W1}} words against {{WORDS_W0}}), and brand sets overlapped less with W0 in the same run (mean Jaccard {{JAC_W1}}) than W0 overlapped with itself between runs ({{JAC_RUN}}); W2's overlap with W0 ({{JAC_W2}}) was close to that run-to-run value. Of the units named at least once on N3, a brand was named in a mean of {{OCC_W0_MEAN}} of the seven cue types under W0, {{OCC_W1_MEAN}} under W1 and {{OCC_W2_MEAN}} under W2; {{OCC_W0_ALL7}}, {{OCC_W1_ALL7}} and {{OCC_W2_ALL7}} units were named in all seven.

Table: $\rho_k$ per category on N3 (descriptive; units per category in brackets). The pooled tests use only categories with at least five units.

| Category | W1 | W2 |
|:------------------------|------:|------:|
| Headphones | {{CAT_W1_19}} ({{CATN_W1_19}}) | {{CAT_W2_19}} ({{CATN_W2_19}}) |
| Skincare | {{CAT_W1_20}} ({{CATN_W1_20}}) | {{CAT_W2_20}} ({{CATN_W2_20}}) |
| Cosmetics | {{CAT_W1_21}} ({{CATN_W1_21}}) | {{CAT_W2_21}} ({{CATN_W2_21}}) |
| Automotive | {{CAT_W1_22}} ({{CATN_W1_22}}) | {{CAT_W2_22}} ({{CATN_W2_22}}) |
| Spirits | {{CAT_W1_23}} ({{CATN_W1_23}}) | {{CAT_W2_23}} ({{CATN_W2_23}}) |

W2's agreement was positive in every category ({{CAT_W2_MIN}} to {{CAT_W2_MAX}}). W1's ranged from {{CAT_W1_MIN}} to {{CAT_W1_MAX}}, negative in {{CAT_W1_NEG}} categories; the category values rest on 5 to 13 units each and are not tested.

![Mean registry brands per situation answer and number of rated units on N3, by arm. ](../../reports/figs/v126/chart_04_lists.pdf){#fig:lists width=100%}

## 3.9 Sensitivity analyses

Table: Pre-registered sensitivity analyses on the primary tests (pre-registration §7): $\rho$, units and verdict. Sensitivities never change a verdict.

| Analysis | H33_Retest | H33_W1 | H33_W2 | Study verdict |
|:------------------------------|:-------------------|:-------------------|:-------------------|:-------------|
| Registered | {{RT_RHO}}, {{RT_N}}, {{RT_V}} | {{W1_RHO}}, {{W1_N}}, {{W1_V}} | {{W2_RHO}}, {{W2_N}}, {{W2_V}} | {{OVERALL}} |
| S1, floor 6 | {{S1A_RT_RHO}}, {{S1A_RT_N}}, {{S1A_RT_V}} | {{S1A_W1_RHO}}, {{S1A_W1_N}}, {{S1A_W1_V}} | {{S1A_W2_RHO}}, {{S1A_W2_N}}, {{S1A_W2_V}} | {{S1A_OV}} |
| S1, floor 28 | {{S1B_RT_RHO}}, {{S1B_RT_N}}, {{S1B_RT_V}} | {{S1B_W1_RHO}}, {{S1B_W1_N}}, {{S1B_W1_V}} | {{S1B_W2_RHO}}, {{S1B_W2_N}}, {{S1B_W2_V}} | {{S1B_OV}} |
| S2, equal-weight null | {{S2_RT_RHO}}, {{S2_RT_N}}, {{S2_RT_V}} | {{S2_W1_RHO}}, {{S2_W1_N}}, {{S2_W1_V}} | {{S2_W2_RHO}}, {{S2_W2_N}}, {{S2_W2_V}} | {{S2_OV}} |
| S3, uncentred $\rho_w$ | {{S3_RT_RHO}}, {{S3_RT_N}}, {{S3_RT_V}} | {{S3_W1_RHO}}, {{S3_W1_N}}, {{S3_W1_V}} | {{S3_W2_RHO}}, {{S3_W2_N}}, {{S3_W2_V}} | {{S3_OV}} |
| S4, without COI brands | {{S4_RT_RHO}}, {{S4_RT_N}}, {{S4_RT_V}} | {{S4_W1_RHO}}, {{S4_W1_N}}, {{S4_W1_V}} | {{S4_W2_RHO}}, {{S4_W2_N}}, {{S4_W2_V}} | {{S4_OV}} |
| S6, raw Cov ($k = 2$) | {{S6_RT_RHO}}, {{S6_RT_N}}, {{S6_RT_V}} | {{S6_W1_RHO}}, {{S6_W1_N}}, {{S6_W1_V}} | {{S6_W2_RHO}}, {{S6_W2_N}}, {{S6_W2_V}} | {{S6_OV}} |
| S7, rated in all four | {{S7_RT_RHO}}, {{S7_RT_N}}, {{S7_RT_V}} | {{S7_W1_RHO}}, {{S7_W1_N}}, {{S7_W1_V}} | {{S7_W2_RHO}}, {{S7_W2_N}}, {{S7_W2_V}} | {{S7_OV}} |

Two of the seven analyses change a verdict: S1, at both floors, and S7. At the lower rating floor of 6, more units are rated and W1's agreement rises to {{S1A_W1_RHO}}, so H33_W1 and the study verdict read MARGINAL: part of W1's failure at the registered floor comes from the brands that drop out under shorter lists. At the floor of 28 every test falls below its 30-unit floor (UNDETERMINED). With only the {{S7_RT_N}} units rated in all four arms (S7), the retest is {{S7_RT_RHO}} and reads MARGINAL, while W1 and W2 keep their verdicts. The equal-weight null (S2), uncentred ranks (S3), the analysis without Denon and the five agency-tie brands (S4) and raw Cov (S6) change no verdict. Leaving out one category at a time (S5) gives $\rho_T$ from {{S5_RT_LO}} to {{S5_RT_HI}}, $\rho_{W2}$ from {{S5_W2_LO}} to {{S5_W2_HI}} and $\rho_{W1}$ from {{S5_W1_LO}} (without {{S5_W1_MINCAT}}) to {{S5_W1_HI}} (without {{S5_W1_MAXCAT}}); no category alone carries W1's result. Raw Cov, which follows the naming rate, keeps a much higher agreement under W1 ({{S6_W1_RHO}}) yet still falls more than {{GAP_FALS}} below its own retest ({{S6_RT_RHO}}).

![Verdict of each primary test and the study verdict under each pre-registered sensitivity analysis and under S-Q+; shaded, outlined cells differ from the registered verdict. S5 has no verdicts (leave-one-category-out ranges, §3.9). ](../../reports/figs/v126/chart_05_sensitivity.pdf){#fig:sens width=100%}

## 3.10 Coding sensitivity S-Q+ (DEVIATIONS Entry 3)

**Timing.** S-Q+ is a post-scoring coding sensitivity. Its definition was drafted on 3 December 2026, before any v1.26 answer existed, but it was approved by the pre-registrant and filed as DEVIATIONS Entry 3 on 5 December, after the registered scoring run of {{T_SCORED}} UTC, with the registered verdicts known. It ran once, from {{T_SQ_START}} to {{T_SQ_END}} UTC the same day. It is reported beside the registered result and never replaces it.

**What it does.** The pinned coder reads "Paula's Choice" (skincare) and "L'Oréal Paris" (cosmetics) only with the plain apostrophe. S-Q+ applies one text map to the answer text of both Paper A's and this study's answers (Unicode composition, six apostrophe-like characters to the plain apostrophe, four typographic hyphens to the plain hyphen), then codes and scores with the unchanged coder and scorer. Before writing anything it reproduced the registered coding and verdicts without the map: {{SQ_REPRO_CELLS}} coded cells differed, and all {{SQ_REPRO_N}} compared values of the verdict file were identical (maximum difference {{SQ_REPRO_MAX}}). On Paper A's side, the mapped coding and Paper A's recomputed Cov\* matched the programme's published S-Q tables (check 1 {{SQ_PA1}}, check 2 {{SQ_PA2}}).

**What changed.** {{SQ_CELLS}} of {{SQ_CELLS_TOTAL}} coded cells of this study changed, all from "not named" to "named" ({{SQ_PC}} for Paula's Choice, {{SQ_LO}} for L'Oréal Paris; W0 {{SQ_ARM_W0}}, W1 {{SQ_ARM_W1}}, W2 {{SQ_ARM_W2}}; Gemini 4 Argon {{SQ_M_ARGON}}, GPT-6 Astra {{SQ_M_GPT6}}, GPT-6.2 Astra {{SQ_M_GPT62}}), and {{SQ_PA_CELLS}} cells of Paper A's ({{SQ_PA_PC}} and {{SQ_PA_LO}}). Every change came from the typographic apostrophe; the extension beyond the programme's two-character map changed {{SQ_EXT_ONLY}} cells in either wave, so S-Q+ equals the programme's S-Q here and nothing further was scored. Claude Fable 5.2 contributed no changed cell. The map changed the text of {{SQ_TEXTS}} of the {{EXPECTED}} answers ({{SQ_U2019}} held U+2019 and {{SQ_U2013}} held U+2013; {{SQ_NFC}} was changed by Unicode composition); the cells by question and character, and Cov\* per arm under both codings for every rated skincare and cosmetics unit, are in `sensitivity/sqplus_record_v1_26.json` and `sensitivity/sqplus_cells_v1_26.csv`.

Table: Registered result and S-Q+, test by test. "Coding-sensitive" marks a label that differs.

| Test | Registered $\rho_w$ | Registered | S-Q+ $\rho_w$ | S-Q+ | |
|:----------------|------:|:-------------|------:|:-------------|:-----------------|
| H33_Retest | {{RT_RHO}} | {{RT_V}} | {{QRT_RHO}} | {{QRT_V}} | same |
| H33_W1 ($\Delta$ {{D_W1}}; S-Q+ {{QD_W1}}) | {{W1_RHO}} | {{W1_V}} | {{QW1_RHO}} | {{QW1_V}} | same |
| H33_W2 ($\Delta$ {{D_W2}}; S-Q+ {{QD_W2}}) | {{W2_RHO}} | {{W2_V}} | {{QW2_RHO}} | {{QW2_V}} | same |
| H33_Sep_W1 | {{SEP1_RHO}} | {{SEP1_V}} | {{QSEP1_RHO}} | {{QSEP1_V}} | same |
| H33_Sep_W2 | {{SEP2_RHO}} | {{SEP2_V}} | {{QSEP2_RHO}} | {{QSEP2_V}} | same |
| H33_NF_W1 ($\Delta$ {{D_NF1}}; S-Q+ {{QD_NF1}}) | {{NF1_RHO}} | {{NF1_V}} | {{QNF1_RHO}} | {{QNF1_V}} | same |
| H33_NF_W2 ($\Delta$ {{D_NF2}}; S-Q+ {{QD_NF2}}) | {{NF2_RHO}} | {{NF2_V}} | {{QNF2_RHO}} | {{QNF2_V}} | **coding-sensitive** |
| `MC_Situation`, W0 / W1 / W2 | | {{MCS_W0_PASS}} | | {{QMCS_W0_PASS}} / {{QMCS_W1_PASS}} / {{QMCS_W2_PASS}} | same |
| **Study verdict** | | **{{OVERALL}}** | | **{{QOVERALL}}** | same |

One label differs. H33_NF_W2 is coding-sensitive: its gap to the retest rises from {{D_NF2}} to {{QD_NF2}}, past the {{GAP_CONF}} line, and the test reads {{QNF2_V}} under S-Q+. The registered verdict, CONFIRMED, stands as the study's result. The primary tests, the retest and the study verdict keep their labels. Under S-Q+ the sensitivity analyses give the same verdicts as in the registered run, except at the floor of 28, where the retest has {{QS1B_RT_N}} units and reads MARGINAL and W2 reads CONFIRMED (both UNDETERMINED in the registered run); the S-Q+ verdict file holds them all.

# 4. Discussion

The question was whether Cov\*, a score meant to describe a brand's breadth across buying situations, describes the brand or the question. The answer depends on what the wording changes. Asking for the "best" brands kept the brand order as closely as asking Paper A's question again three weeks later; asking for five brands did not, on the primary panel and on the newest flagships. Under the locked rule one failed primary test falsifies the study, and it does.

The five-brand result has a visible mechanism. A cap on list length removes the brands a model would have named after the fifth; fewer brands reach the rating floor, and those that remain are counted over fewer mentions. The lower-floor sensitivity, which keeps more of those brands in, moves the test to MARGINAL, and raw Cov, which follows the naming rate, keeps more of its order. Both point the same way: Cov\* is a measure of how a brand is spread across situations, given how often it is named, and a question that truncates the list changes the input it needs.

For the programme this suggests a condition on use. Cov\* is comparable across studies only when the question sentence lets the model name as many brands as it wants; a fixed-length list is a different instrument, and results under it should not be pooled with Paper A's. The "best" wording, which a buyer is likely to type, is within the measure's tolerance on these data. The retest itself, {{RT_RHO}}, is a reminder that a second collection three weeks later moves the brand order noticeably; differences between brands of a few Cov\* points should not be read as precise.

The secondary results add two cautions. Under five-brand lists, separability from the naming rate slipped to MARGINAL, so a capped question also brings Cov\* closer to a frequency count. And the newest-flagship "best" result sits on its line: CONFIRMED as registered, MARGINAL once typographic apostrophes are read, because some models write the two affected names with a typographic apostrophe (no changed cell came from Claude Fable 5.2).

# 5. Limitations

One retest only: $\rho_T$ mixes run-to-run noise with three weeks of drift, so it is a lenient benchmark. Two of the four phrasings Paper A listed were tested; a market cue and a second-person form remain untested. Registry brands only (16 to 24 per category); five-brand answers may name brands outside the registries first, which the coder does not count. The verdict of the five-brand test depends on the rating floor (S1), and the retest on the set of units (S7). The NF tests use N3's retest as a cross-panel benchmark. The study covers five categories, one market and one language (US English), and search off only. The coding audit that led to Entry 3 found name forms the pinned coder misses; S-Q+ covers typography only, and name variants (a missing accent, a shortened name) stay uncounted under both codings. There is no correction for multiple tests; every test is reported.

# 6. What follows

This paper recommends one rule for the measure's instructions: the Coverage question asks for several brands, never a fixed number. A test of the remaining phrasings, and of fixed-length lists at more than five brands, would need new collections under their own pre-registrations. Whether the programme adopts the rule, and whether anything further runs on Coverage wording, are the pre-registrant's decisions, on the record.

# Declarations {-}

## Conflict of interest {-}

The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study re-acquires measurements against brand registries fixed in earlier phases (v0.19–v0.23); it performs no new brand selection, and each registry carries its source-phase conflict-of-interest handling forward unchanged. Three items of record apply. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands: Harman International (audio systems), Samsung SDI (battery cells), and Samsung Display (infotainment). The source phase characterized them as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B). In the audiophile-headphones registry, AKG was substituted with Denon before the v0.19 pre-registration lock because AKG's parent, Harman International, is a Samsung subsidiary. Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. A screen of the 112 registry units, recorded in v0.62 DEVIATIONS Entry 0, Part F (November 11, 2026), found agency work for five registry brands by Cheil Worldwide, a Samsung affiliate, or by Iris, the Cheil-owned agency: Chevrolet (Cheil Worldwide, a spot for GM Korea, 2017), BMW (Iris, consumer PR for BMW Group in the UK, 2018), Bentley (Iris, experiential agency of record for Bentley Motors in the Americas, 2021), Jack Daniel's (Iris, UK digital agency, 2022, later replaced) and Eucerin (Iris with Cheil Brazil, Cheil Chile and Cheil UAE, lead search partners for Beiersdorf's skincare brands in Latin America, Brazil and MENAT, 2024). These are agency relationships, not ownership. The same screen found two automotive supply relationships beyond the v0.22 record, handled like the v0.22 supply relationships (disclosed, non-competitive, no restriction on registry composition): Samsung Electronics' \$16.5 billion contract to supply semiconductors to Tesla (2025 to 2033) and Samsung SDI's seven-year battery supply agreement with Hyundai Motor Co. (2023). Agency accounts change and are not fully public, so this screen is not exhaustive. Acquisition, coding, and scoring are fully automated against the locked registries; the pre-registration was locked and deposited before any v1.26 call; and the author's affiliation played no role in registry construction, acquisition, scoring, or the resulting verdicts. Samsung Electronics had no role in the design, conduct, analysis, or reporting of this work.

Handling in v1.26 (pre-registration §10 and DEVIATIONS Entry 0, Part B): Denon and the five agency-tie brands stay in every analysis; every primary test is also reported without them (sensitivity S4, §3.9), which changes no verdict. Headphone situations stay inside audiophile listening, no question sentence names a brand, and brands outside the registries are not scored. Source of the Denon correction: HARMAN press release, Business Wire, September 23, 2025.

## Financial interests {-}

Apart from the employment declared above, when this paper was written the author held no shares, paid position or patent in any entity whose interests the results could affect; he plans to form a company, Third System, that would offer paid brand diagnostics based on the AIAS measure from 2027.

## Funding {-}

Self-funded. The collection cost {{SPEND}} in model calls, under the study's pre-registered cap of {{CAP}}.

## Ethics {-}

Not applicable; no human subjects. The study queries large language models under their public interfaces.

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.

## Data and code availability {-}

The locked pre-registration, its lock manifest, the deviation log's anchor file, the probes, the cost and power records, and the scorer and collection scripts with their tests are deposited at OSF (osf.io/ec6wh), `methodology/v1_26/`, deposited before the first v1.26 call. The rest of the study is in the same folder: the raw answers with their usage records and the coded mention tables (`data/`), the verdict file (`outputs/v126_verdicts.json`) and the unit table (`outputs/`), the continued deviation log (`postlock/`), the S-Q+ files (`sensitivity/`), this paper with its brief and the scripts that fill and build them (`paper/`), and the scripts and PDFs of its figures (`figures/`). Paper A's answers and files are in its deposit, `methodology/v1_12/`.

# References {-}

\begingroup\small\setstretch{1.15}\setlength{\parskip}{5pt}

González Castro, P. U. (2026a). *AI Availability: Extending Mental and Physical Availability into Algorithmic Retrieval*. SSRN 6659000.

González Castro, P. U. (2026b). *AI Availability as a Third Measurable Layer of Brand Availability: Five-Substrate Empirical Anchoring of the AIAS™ Presence Measurement Protocol, Synthesis under Locked v1.6 Methodology* (AIAS 1.0). SSRN 6817841.

González Castro, P. U. (2026c). *A Mean-Independent Consistency Instrument for Cross-Model AI Presence: Redesigning CPC on a Quasi-Binomial Dispersion Basis* (AIAS Methodology v1.8). SSRN 6963359.

González Castro, P. U. (2026d). *Presence and Consistency: A Two-Component Measurement of AI Availability. The AIAS™ 2.0 Synthesis*. SSRN 7717659; OSF `ec6wh/aias_2_0`.

González Castro, P. U. (2026e). *Coverage of Buying Situations in AI Answers about Brands: Instrument, Cross-Category Baseline and Separability Gate for a Third Component of AI Availability* (AIAS™ Methodology v1.12). Third System; OSF `ec6wh/methodology/v1_12`.

González Castro, P. U. (2026f). *Situation Sampling, Phantom Brands, Identity Load and Brand Profiles in AI Coverage Answers: A Pre-Registered Confirmatory Re-Analysis of Coverage Paper A (AIAS™ Methodology v1.19)*. Third System, <https://thirdsystem.ai/files/papers/v1_19_ssrn_paper.pdf>.

González Castro, P. U. (2026g). *Tri-System Brand Growth: The AI Mediation Layer*. MSI Working Paper, Report No. 26-132. Marketing Science Institute.

Methodology chain: v1.2 (SSRN 6761698), v1.3 (SSRN 6797679), v1.4 (SSRN 6799479), v1.5 (SSRN 6810758), v1.6 (SSRN 6816340), v1.7 (SSRN 6878818).

Romaniuk, J., & Sharp, B. (2016). *How Brands Grow: Part 2*. Oxford University Press.

Sharp, B. (2010). *How Brands Grow: What Marketers Don't Know*. Oxford University Press.

Programme records cited by version (OSF `ec6wh`; github.com/thirdsystem-aias/aias): the omnibus registries of v0.19 (audiophile headphones, SSRN 6809182), v0.20 (skincare, SSRN 6811441), v0.21 (cosmetics, SSRN 6815378), v0.22 (automotive, SSRN 6829118) and v0.23 (premium spirits, SSRN 6834298); the coder of v0.42 (tag `v0.42-prereg-r1`); the conflict-of-interest screen of v0.62 (DEVIATIONS Entry 0, Part F). HARMAN press release, Business Wire, September 23, 2025, <https://www.businesswire.com/news/home/20250923135384/en/HARMAN-Completes-Sound-United-Acquisition-to-Expand-Premium-Audio-Leadership>.

\endgroup
