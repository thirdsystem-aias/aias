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

Pre-registration: \texttt{v1.26-prereg-r1} (commit \texttt{f0eff7d400}), locked on 3 December 2026 and deposited on OSF\\
(\texttt{ec6wh}, \texttt{methodology/v1\_26/}) before the first v1.26 call\\[4pt]
Collection: 5 December 2026, 10:08 to 14:13 UTC; scored once, 14:17 UTC the same day\\

\end{center}
\end{titlepage}

# Abstract {-}

Coverage Paper A (AIAS Methodology v1.12) defined Cov\*, a score for how widely AI answers name a brand across the buying situations of its category, and asked every situation with one question sentence. This pre-registered study asks whether Cov\* orders brands the same way when that sentence changes. The 70 situations of Paper A were asked again, in one session, in three wordings: Paper A's ("Which … brands would you suggest? Name several brands."), a fixed list length ("Name five brands.") and a "best" wording ("Which … brands are best for this?"), 3 runs each, to Claude Fable 5.2, GPT-6 Astra and Gemini 4 Argon (Paper A's panel) and to GPT-6.2 Astra; all 2,700 calls were answered, for $48.00. The rule compares each variant with a retest: Paper A's own wording asked again three weeks after Paper A.

The retest held: Cov\* computed on the new Paper A-wording answers ordered brands as Paper A had, $\rho_w$ = 0.580 ($n$ = 51; CONFIRMED). The "best" wording kept that order, $\rho_w$ = 0.608 against the same-session Paper A wording ($n$ = 51; $\Delta$ = −0.028; CONFIRMED). "Name five brands" did not: $\rho_w$ = 0.128 ($n$ = 36; $p$ = 0.258; $\Delta$ = 0.452 against a FALSIFIED line of 0.25; FALSIFIED). Because one primary test failed, the pre-registered study verdict is **FALSIFIED**. The pre-registration had predicted MARGINAL for the five-brand wording and CONFIRMED for the "best" wording. Five-brand answers named fewer registry brands (2.95 per situation answer against 4.26), and fewer brands reached the rating floor (36 against 52). Under the five-brand wording, separability from the naming rate was MARGINAL ($\rho_w$ = 0.311); under the "best" wording it held (−0.011). On the newest-flagship panel the same pattern appeared (five brands FALSIFIED, 0.296; "best" CONFIRMED, 0.484). Of seven pre-registered sensitivity analyses, a lower rating floor turns the five-brand test MARGINAL, a higher one leaves every test below its unit floor, and restricting to the brands rated in all four answer sets turns the retest MARGINAL. A coding sensitivity filed after the registered scoring (apostrophe and hyphen forms, DEVIATIONS Entry 3) changes 128 coded cells and one label: the newest-flagship "best" test is coding-sensitive (CONFIRMED to MARGINAL, $\rho_w$ = 0.448); the study verdict is unchanged.

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; large language models; category entry points; question wording; test-retest reliability; measurement invariance

**JEL codes:** M31; L86, L15, D83, M37

**Paper status:** Pre-registered methodology paper with a new collection (Paper B of the Coverage component). Collection and scoring ran once, after the lock and the OSF deposit of the pre-registration. Study verdict FALSIFIED. Deviations: four entries (§2.9); a drafted fifth (a cost stop) was not filed.

# 1. Introduction

AI Availability, the discoverability and representation of a brand in the outputs of large language models, has been proposed as a third layer of brand availability (González Castro, 2026a) beside the Mental and Physical Availability of the Ehrenberg-Bass tradition (Sharp, 2010), within the Tri-System framework (González Castro, 2026g). The AIAS programme builds the components of an AI availability score one at a time, each pre-registered and locked before it is used. Presence records whether and how often models name a brand (González Castro, 2026b); Consistency records how evenly the models of a panel name it (González Castro, 2026c, 2026d).

Coverage Paper A (González Castro, 2026e) added a third question: across the buying situations of a category (category entry points, after Romaniuk and Sharp, 2016), is a brand named in many of them or only in a few? It asked brand-free situation questions and scored each brand's breadth, Cov\*, against the spread that situation-blind naming would give with the same number of mentions. Its gate returned PASS: Cov\* was separable from Presence, from Consistency and from the brand's own naming rate ($\rho_w$ = 0.046), and its split-half reliability was 0.646 ($r$ = 0.477). A confirmatory re-analysis of Paper A's answers (v1.19; González Castro, 2026f) found that the brand order depends partly on which situations are in the set, and could not test wording, because Paper A asked only one.

Every Paper A question ended with the same sentence: "Which [category] brands would you suggest? Name several brands." A measure meant to describe a brand should not depend much on how that sentence is phrased. This study asks the same 70 situations again in Paper A's wording and in two variants, in the same session, and tests whether Cov\* keeps its brand order under each variant (RQ1). Because Paper A measured repeatability only across halves of the situation set, the study also asks how repeatable Cov\* is when Paper A's own wording is asked again about three weeks later (RQ2); that retest is the benchmark against which the variants are judged. It further asks whether, under each wording, situations still change which brands are named and Cov\* stays separable from the naming rate (RQ3), and whether the result holds when OpenAI's newest flagship replaces the model Paper A used (RQ4).

The two variants change the question along the two lines most likely to move a list. W1 fixes the list length ("Name five brands."), which shortens lists and lowers the number of mentions per brand. W2 asks for the best ("Which … brands are best for this?"), the superlative Paper A's drafting rules kept out and the form a buyer often types. The pre-registration (§3.1) gives the budget reason for two variants and why the other two phrasings Paper A listed were left for later.

# 2. Method

## 2.1 Units, situations and wordings

The units are the 112 brand units of the programme's five omnibus registries, unchanged from Paper A: v0.19 audiophile headphones (16), v0.20 skincare, v0.21 cosmetics, v0.22 automotive and v0.23 premium spirits (24 each). The situations are Paper A's 70 category entry points, 14 per category, two for each of seven cue types (why, when, where, while, with whom, with what, how feeling), with Paper A's exact situation sentences, plus one control question per category (C0) without a situation. Each arm asks the same 75 probes; only the question sentence changes. A builder checks that every situation sentence is Paper A's, byte for byte, and a check of every registry alias against all probes found no brand name (`MC_BrandFree`, run before the lock).

Table: The three arms (pre-registration §3.1). The automotive form is in brackets.

| Arm | Question sentence after each situation | Control question (C0) |
|:-------------|:---------------------------------------------|:------------------------------|
| W0, Paper A's wording, asked again | Which [noun] brands would you suggest? Name several brands. (… suggest buying new? …) | the question alone |
| W1, fixed list length | Which [noun] brands would you suggest? Name five brands. | the question alone |
| W2, "best" wording | Which [noun] brands are best for this? Name several brands. (Which car brands are best to buy new for this? …) | Which [noun] brands are best? Name several brands. |

## 2.2 Models and collection

Panel N3, the primary panel, is Paper A's: Claude Fable 5.2 (`claude-fable-5-2`), GPT-6 Astra (`gpt-6-astra`) and Gemini 4 Argon (`gemini-4-argon`), so that a wording result is not confounded with a change of model. Panel NF replaces GPT-6 Astra with GPT-6.2 Astra (`gpt-6.2-astra`), listed by OpenAI as its most capable model when the study was drafted; it is the programme's forward panel and enters only the secondary NF tests. The models' availability was re-read on the vendors' pages within 48 hours of the first call.

The design is 4 models × 75 probes × 3 arms × 3 runs = 2,700 independent calls, 225 per model and arm, without tools (S0) and without a system prompt. Decoding is Paper A's: no temperature, top-p, top-k or reasoning-effort parameter was sent, and the output cap was 16,384 tokens. Call functions, retry policy and the rule on served model IDs were imported unchanged from Paper A's collection script. One worker per model ran the runs in order; within a run, the probes of the three arms were sent in one seeded random order, the same for every model, so wording is not confounded with time of asking. The collection script refused to start until the pre-registration tag was on the public repository, its OSF deposit was recorded, and the programme's previous paid collection was recorded complete; it checked the time window and the cost guard before every request (hard cap $100.00, pause at $80.00; pre-registered estimate $56.30 central, $93.48 high).

## 2.3 Mentions, Cov\* and statistics

All definitions are Paper A's, imported from its locked files. A brand is mentioned when the certified detector of its category finds it in the visible answer text with URLs removed; the coder is v0.42's, unchanged and checked against its pin before coding. For brand $b$ and model $m$, with $n$ the number of $m$'s answered situation answers that name $b$ and $c$ the number of situations it is named in at least once, $\beta_{b,m} = (c - E_{b,m})/(c_{\max} - c_{\min})$, where $E_{b,m}$ is the exact expected number of situations touched given $n$ under a situation-blind null fitted on the other registry brands of the category. $\text{Cov}^*_b = 50\,(1 + \overline{\beta}_{b,\cdot})$, the mean over the panel's models that name $b$. Cov\* is rated when the panel's mentions of $b$ total at least 14 and at least two panel models name it. Cov\* and the naming rate $\pi_{\text{cov}}$ are computed separately for each arm, on that arm's answers alone.

Correlations are Paper A's pooled within-category Spearman $\rho_w$: values are ranked within category, the ranks are centred on the category mean, and Pearson's $r$ is taken over the pooled centred ranks; only categories with at least five units in the comparison enter, and a test needs at least 30 units and three categories. Permutation $p$-values shuffle within category (10,000 draws); intervals are percentile 95% intervals from 10,000 bootstrap resamples of units within category, reported only. Seeds were fixed in the pre-registration.

## 2.4 Hypotheses and verdict rules

The retest benchmark is $\rho_T = \rho_w(\text{Cov}^*_{\text{Paper A}}, \text{Cov}^*_{W0})$ on N3: Paper A's answers of 14 November 2026 against this study's W0 answers. Each variant is compared with W0 in the same session, $\rho_k = \rho_w(\text{Cov}^*_{W0}, \text{Cov}^*_{Wk})$, and judged by the gap $\Delta_k = \rho_T - \rho_k$: a positive gap means the wording moves the brand order more than asking the same wording again three weeks later does. All primary tests use the units rated in both compared arms.

Table: Pre-registered hypotheses and verdict rules (pre-registration §4.2), summarized; the $n$ floor is 30 units in at least three categories (§2.3).

| Test | Tier | Statistic | CONFIRMED | FALSIFIED | UNDETERMINED |
|:--------------|:----------|:----------------------------|:-------------------|:-------------------|:-------------------|
| H33_W1 | primary | $\Delta_{W1} = \rho_T - \rho_{W1}$, one-sided $p$ of $\rho_{W1}$ | $\Delta \leq$ 0.10 and $p <$ 0.05 | $\Delta \geq$ 0.25 or $p \geq$ 0.05 | $n < 30$, or $\rho_T <$ 0.30 |
| H33_W2 | primary | the same for W2 | as H33_W1 | as H33_W1 | as H33_W1 |
| H33_Retest | secondary (benchmark) | $\rho_T$, one-sided $p$ | $\rho_T \geq$ 0.50 and $p <$ 0.05 | $\rho_T <$ 0.30 or $p \geq$ 0.05 | $n < 30$ |
| H33_Sep_W1, H33_Sep_W2 | secondary | $\rho_w(\text{Cov}^*_{Wk}, \pi_{\text{cov},Wk})$, two-sided $p$ reported | $\lvert\rho_w\rvert \leq 0.30$ | $\lvert\rho_w\rvert \geq 0.50$ | $n < 30$ |
| H33_NF_W1, H33_NF_W2 | secondary | H33_Wk's rule on panel NF, against N3's $\rho_T$ | as H33_Wk | as H33_Wk | as H33_Wk |

Otherwise a test is MARGINAL. The study verdict is FALSIFIED if H33_W1 or H33_W2 is FALSIFIED; otherwise UNDETERMINED if either is UNDETERMINED; otherwise CONFIRMED if both are CONFIRMED; otherwise MARGINAL. Secondary tests never change it. The rule compares with a retest because Paper A measured repeatability only across halves of the situations; a fixed band could call wording unstable when the cause is ordinary noise between collections. The 0.30 floor on $\rho_T$ stops a noisy benchmark from passing anything. A simulation on worlds built from Paper A's answers, run before the lock, set the bands and showed that a pure shortening of W1's lists is often caught, while small reshuffles of which situations a brand is named for are seldom caught (pre-registration §5).

## 2.5 Checks

Per arm, before any test is read: `MC_Complete` (at least 98% of the 2,700 calls answered; a model below 90% in an arm leaves that arm's panel statistics), `MC_Served` (served model ID equal to the requested one or a dated snapshot), `MC_Settings`, `MC_Truncation` (more than 5% of a model's calls at the output cap is flagged), and `MC_Situation`, Paper A's instrument check: it passes if the pooled mean of $J_{\text{within}} - J_{\text{between}}$ is at least 0.10 and the pooled mean $J_{\text{between}}$ at most 0.60, where $J$ is the Jaccard similarity of the registry brands named in two answers, between runs of the same situation (within) or between situations (between). A variant arm that fails makes its H33_Wk UNDETERMINED; a W0 failure is reported and changes no verdict (DEVIATIONS Entry 0, Part E). `MC_ListLength` (descriptive) reports registry brands per answer in each arm.

## 2.6 Sensitivity analyses

Pre-registered (§7), reported beside the verdicts and never changing one: S1 rating floors of 6 and 28 mentions; S2 Paper A's equal-weight null; S3 the uncentred $\rho_w$; S4 without Denon and the five brands with an agency tie listed in the Declarations; S5 each category left out in turn; S6 raw Cov ($k = 2$) in place of Cov\*; S7 only the units rated in all four of Paper A, W0, W1 and W2. A further coding sensitivity, S-Q+, was added after the registered scoring under DEVIATIONS Entry 3 (§2.9, §3.10).

## 2.7 Predictions

Stated in the pre-registration (§9) before any v1.26 answer existed: H33_Retest CONFIRMED; H33_W2 CONFIRMED ("best" changes which brands lead more than which situations they are named for); H33_W1 MARGINAL (five-brand lists cut mentions, so fewer brands reach the floor and the order is noisier); H33_Sep CONFIRMED under both variants; `MC_Situation` passing in every arm.

## 2.8 Pre-registration, lock and run

The pre-registration (revision r1) was approved by the pre-registrant on 3 December 2026 and locked at tag `v1.26-prereg-r1` (commit `f0eff7d400`), pushed, and deposited on OSF (`ec6wh`, `methodology/v1_26/`, 23 files verified by SHA-256) on 2026-12-03, 20:06 UTC. The collection ran on 5 December 2026 from 10:08 to 14:13 UTC in 1 pass, with 0 calls left unanswered; the guard recorded $48.00 of billed spend. The coding (Paper A's coder through Paper A's own coding path) and the one registered scoring run followed; the scorer wrote its once-only record at 14:17 UTC, before any statistic, and refuses a second run. Every number in §3.1 to §3.8 is from that run's verdict file (`outputs/v126_verdicts.json`).

## 2.9 Deviations

The deviation log has four entries. Entries 0 and 1 are in the locked anchor file; later entries are appended in a continued log, never edited.

- **Entry 0** (before the lock, before any call). Records that no v1.26 answer existed; the conflict-of-interest handling (Denon and the five agency-tie brands stay in every analysis and leave in S4); the format of the record that the previous paid collection (study v0.48) had ended, which the collection script checks; the rule that a W0 failure of `MC_Situation` is reported and changes no verdict; and the per-cue-type occupancy descriptive added to the scorer.
- **Entry 1** (the lock). Records the pre-registrant's approval and the lock steps; no rule changed.
- **Entry 2** (after the lock, before any call). A locked kit test asserts that the real data folder does not exist; the availability record the pre-registration requires lives in that folder, so the test fails (39 of 40 pass; all 40 pass in a clean copy without it). The test was left unchanged.
- **Entry 3** (filed on 5 December 2026, after the collection, the registered coding and the registered scoring run, and before the S-Q+ re-score). An audit before the collection found that the pinned coder misses "Paula's Choice" and "L'Oréal Paris" when the apostrophe is a typographic one, and some hyphenated or accented names when written with other dash or accent forms. The locked coding stays primary. Entry 3 adds a coding sensitivity, S-Q+, that reads those characters as their plain forms on both Paper A's and this study's answers and re-scores once. Its definition was drafted on 3 December, before any v1.26 answer existed, but it was approved and filed only after the registered verdicts existed; the entry states this, and S-Q+ can change no registered verdict (§3.10).
- **A drafted further entry** (a read-only cost stop on the first GPT-6.2 Astra answers) was not filed, because the collection finished at $48.00, under the cap.

# 3. Results

## 3.1 The collection and the checks

All 2,700 calls were answered in the first pass, 225 per model and arm, so no model left any arm's panel. Every served model ID equalled the requested one (2,700 records; `MC_Served` excluded 0), every call carried the recorded settings (2,700), and 0 answers ended at the output cap. Billed cost was $16.53 for Claude Fable 5.2, $13.26 for GPT-6 Astra, $5.97 for GPT-6.2 Astra and $12.25 for Gemini 4 Argon, $48.00 in all.

Situations changed which brands were named in every arm, so `MC_Situation` passed throughout and no test was made UNDETERMINED by it. W1's lists were shorter, as intended.

Table: Checks and descriptives per arm. `MC_Situation` and units rated on the panel named; list-length rows over the situation answers of all four models; words per answer over all answers of the arm. $J$: mean Jaccard similarity of registry-brand sets.

| | W0 (Paper A's wording) | W1 (five brands) | W2 ("best") |
|:------------------------------------------|------:|------:|------:|
| `MC_Situation`: $J_{\text{within}} - J_{\text{between}}$ | 0.406 | 0.481 | 0.424 |
| `MC_Situation`: $J_{\text{between}}$ | 0.384 | 0.296 | 0.350 |
| `MC_Situation` | passed | passed | passed |
| Situation answers | 840 | 840 | 840 |
| Registry brands per situation answer | 4.26 | 2.95 | 4.07 |
| Answers naming at most five registry brands | 73% | 99% | 77% |
| Words per answer | 313 | 206 | 332 |
| Units rated (N3) | 52 | 36 | 51 |
| Units rated (NF) | 49 | 37 | 51 |

For comparison, Paper A's answers rated 51 units on N3, and Paper A's own `MC_Situation` difference was 0.406.

## 3.2 The retest benchmark

On the 51 units rated both in Paper A and in this study's W0 answers (headphones 11, skincare 7, cosmetics 12, automotive 8, spirits 13), Cov\* ordered brands much as it had three weeks earlier: $\rho_T$ = 0.580 (95% interval 0.281 to 0.761; one-sided $p$ = 0.0001). H33_Retest is **CONFIRMED**, as predicted, and the benchmark is above the 0.30 floor, so both primary tests can be decided. With $\rho_T$ = 0.580, a variant is CONFIRMED if its $\rho_k$ is at least 0.480 (with $p <$ 0.05) and FALSIFIED if its $\rho_k$ is at or below 0.330 or not significant. The retest is lower than the medians of the simulated worlds the pre-registration judged better calibrated, and nearer those of its less repeatable worlds: re-asking the same question moves the order noticeably, which is why the variants are judged against it.

## 3.3 "Name five brands" (H33_W1)

On the 36 units rated under both W0 and W1 (headphones 7, skincare 5, cosmetics 9, automotive 6, spirits 9), the brand order agreed weakly: $\rho_{W1}$ = 0.128 (95% interval −0.282 to 0.553; one-sided $p$ = 0.258). The gap to the retest is $\Delta_{W1}$ = 0.452, above the FALSIFIED line of 0.25, and $p$ is above 0.05; either alone falsifies. H33_W1 is **FALSIFIED**. The pre-registration had predicted MARGINAL.

The mechanism the pre-registration anticipated is visible in the descriptives (§3.8, Figure 4): five-brand answers named 2.95 registry brands per situation answer against 4.26 under W0, and 99% named at most five. Fewer mentions per brand meant fewer rated brands (36 against 52) and a coarser count of situations touched for those that remained. The test cannot say how much of the change is the shorter list and how much is a different choice of brands per situation; it shows that the order of the rated brands moved much more than re-asking moves it.

![$\rho_w$ of Cov\* for the retest and each variant on panel N3, with 95% bootstrap intervals. Dashed: $\rho_T - 0.10$ (a variant at or above it, and significant, is CONFIRMED); dotted: $\rho_T - 0.25$ (at or below it, FALSIFIED). ](../../reports/figs/v126/chart_01_primary.pdf){#fig:primary width=100%}

## 3.4 The "best" wording (H33_W2)

On the 51 units rated under both W0 and W2 (headphones 11, skincare 7, cosmetics 12, automotive 8, spirits 13), the brand order held: $\rho_{W2}$ = 0.608 (95% interval 0.306 to 0.784; one-sided $p$ = 0.0001). The gap to the retest is $\Delta_{W2}$ = −0.028: the "best" wording moved the order no more than re-asking Paper A's wording did. H33_W2 is **CONFIRMED**, as predicted. The simulation showed that this test seldom detects small reshuffles of which situations a brand is named for (§2.4), so CONFIRMED means that "best" moves the order no more than re-asking does, at the precision of about 51 rated brands; it does not rule out a small effect.

## 3.5 Study verdict

H33_W1 is FALSIFIED, so under the locked rule the study verdict is **FALSIFIED**, whatever H33_W2's verdict. Cov\*'s brand order is not invariant to the question sentence: it survived a change of what the asker wants ("best for this") and did not survive a cap on how many brands are asked for.

Table: Every pre-registered test of the registered run, in the scorer's words. $\Delta$ is $\rho_T - \rho_k$ ($\rho_T$ from N3 for the NF tests, labelled cross-panel benchmark). $p$ is one-sided for the retest and the wording tests and two-sided for separability. H33_NF_W2 is coding-sensitive (§3.10).

| Test | Panel | Units | $\rho_w$ | 95% interval | $p$ | $\Delta$ | Verdict |
|:----------------|:----|------:|------:|:-----------------|------:|------:|:-------------|
| H33_Retest | N3 | 51 | 0.580 | 0.281 to 0.761 | 0.0001 | | CONFIRMED |
| H33_W1 | N3 | 36 | 0.128 | −0.282 to 0.553 | 0.258 | 0.452 | FALSIFIED |
| H33_W2 | N3 | 51 | 0.608 | 0.306 to 0.784 | 0.0001 | −0.028 | CONFIRMED |
| H33_Sep_W1 | N3 | 36 | 0.311 | −0.059 to 0.672 | 0.101 | | MARGINAL |
| H33_Sep_W2 | N3 | 51 | −0.011 | −0.356 to 0.362 | 0.945 | | CONFIRMED |
| H33_NF_W1 | NF | 37 | 0.296 | −0.125 to 0.647 | 0.057 | 0.284 | FALSIFIED |
| H33_NF_W2 | NF | 49 | 0.484 | 0.149 to 0.704 | 0.0010 | 0.096 | CONFIRMED |
| **Study verdict** | | | | | | | **FALSIFIED** |

## 3.6 Separability from the naming rate under each variant

![Within-category $\rho_w$ of Cov\* with the naming rate $\pi_{\text{cov}}$ in each variant arm, with 95% bootstrap intervals, against Paper A's value. Shaded: $|\rho_w| \leq 0.30$; dotted: $|\rho_w| = 0.50$. ](../../reports/figs/v126/chart_02_separability.pdf){#fig:sep width=85%}

Paper A's Cov\* was separable from the brand's own naming rate ($\rho_w$ = 0.046). Under W2 it still was: $\rho_w$ = −0.011 (51 units; two-sided $p$ = 0.945), H33_Sep_W2 **CONFIRMED**. Under W1 the correlation rose to 0.311 (36 units; $p$ = 0.101; interval −0.059 to 0.672), just above the 0.30 line, so H33_Sep_W1 is **MARGINAL**, against a prediction of CONFIRMED. With five-brand lists, breadth leans a little more on how often a brand is named, though the interval spans both sides of the line.

## 3.7 The newest flagships (NF)

With GPT-6.2 Astra in place of GPT-6 Astra, the same split appeared. Under W1, $\rho$ = 0.296 (37 units; $p$ = 0.057; $\Delta$ = 0.284), **FALSIFIED**; under W2, $\rho$ = 0.484 (49 units; $p$ = 0.0010; $\Delta$ = 0.096), **CONFIRMED**, just inside the 0.10 line. Both NF tests are judged against N3's retest, because Paper A did not ask GPT-6.2 Astra; this is the cross-panel benchmark the pre-registration names. The NF "best" result is the one registered verdict that the coding sensitivity changes (§3.10).

![$\rho_w$ of Cov\* between W0 and each variant on panel N3 and on the newest-flagship panel NF, with 95% bootstrap intervals; lines as in Figure 1, from N3's $\rho_T$. The NF "best" result is coding-sensitive (§3.10). ](../../reports/figs/v126/chart_03_panels.pdf){#fig:nf width=85%}

## 3.8 Descriptives: list length, overlap and categories

Shorter lists were the visible effect of W1 (Figure 4). Answers were shorter (206 words against 313), and brand sets overlapped less with W0 in the same run (mean Jaccard 0.619) than W0 overlapped with itself between runs (0.780); W2's overlap with W0 (0.760) was close to that run-to-run value. Of the units named at least once on N3, a brand was named in a mean of 4.5 of the seven cue types under W0, 3.7 under W1 and 4.2 under W2; 29, 11 and 28 units were named in all seven.

Table: $\rho_k$ per category on N3 (descriptive; units per category in brackets). The pooled tests use only categories with at least five units.

| Category | W1 | W2 |
|:------------------------|------:|------:|
| Headphones | 0.286 (7) | 0.691 (11) |
| Skincare | 1.000 (5) | 0.857 (7) |
| Cosmetics | 0.383 (9) | 0.587 (12) |
| Automotive | −0.143 (6) | 0.714 (8) |
| Spirits | −0.267 (9) | 0.511 (13) |

W2's agreement was positive in every category (0.511 to 0.857). W1's ranged from −0.267 to 1.000, negative in 2 categories; the category values rest on 5 to 13 units each and are not tested.

![Mean registry brands per situation answer and number of rated units on N3, by arm. ](../../reports/figs/v126/chart_04_lists.pdf){#fig:lists width=100%}

## 3.9 Sensitivity analyses

Table: Pre-registered sensitivity analyses on the primary tests (pre-registration §7): $\rho$, units and verdict. Sensitivities never change a verdict.

| Analysis | H33_Retest | H33_W1 | H33_W2 | Study verdict |
|:------------------------------|:-------------------|:-------------------|:-------------------|:-------------|
| Registered | 0.580, 51, CONFIRMED | 0.128, 36, FALSIFIED | 0.608, 51, CONFIRMED | FALSIFIED |
| S1, floor 6 | 0.541, 63, CONFIRMED | 0.387, 56, MARGINAL | 0.585, 65, CONFIRMED | MARGINAL |
| S1, floor 28 | 0.425, 28, UNDETERMINED | 0.143, 13, UNDETERMINED | 0.603, 27, UNDETERMINED | UNDETERMINED |
| S2, equal-weight null | 0.642, 51, CONFIRMED | 0.145, 36, FALSIFIED | 0.661, 51, CONFIRMED | FALSIFIED |
| S3, uncentred $\rho_w$ | 0.625, 51, CONFIRMED | 0.224, 36, FALSIFIED | 0.650, 51, CONFIRMED | FALSIFIED |
| S4, without COI brands | 0.557, 48, CONFIRMED | 0.143, 35, FALSIFIED | 0.596, 48, CONFIRMED | FALSIFIED |
| S6, raw Cov ($k = 2$) | 0.950, 51, CONFIRMED | 0.620, 36, FALSIFIED | 0.929, 51, CONFIRMED | FALSIFIED |
| S7, rated in all four | 0.499, 36, MARGINAL | 0.128, 36, FALSIFIED | 0.641, 36, CONFIRMED | FALSIFIED |

Two of the seven analyses change a verdict: S1, at both floors, and S7. At the lower rating floor of 6, more units are rated and W1's agreement rises to 0.387, so H33_W1 and the study verdict read MARGINAL: part of W1's failure at the registered floor comes from the brands that drop out under shorter lists. At the floor of 28 every test falls below its 30-unit floor (UNDETERMINED). With only the 36 units rated in all four arms (S7), the retest is 0.499 and reads MARGINAL, while W1 and W2 keep their verdicts. The equal-weight null (S2), uncentred ranks (S3), the analysis without Denon and the five agency-tie brands (S4) and raw Cov (S6) change no verdict. Leaving out one category at a time (S5) gives $\rho_T$ from 0.562 to 0.619, $\rho_{W2}$ from 0.585 to 0.663 and $\rho_{W1}$ from −0.004 (without cosmetics) to 0.333 (without spirits); no category alone carries W1's result. Raw Cov, which follows the naming rate, keeps a much higher agreement under W1 (0.620) yet still falls more than 0.25 below its own retest (0.950).

![Verdict of each primary test and the study verdict under each pre-registered sensitivity analysis and under S-Q+; shaded, outlined cells differ from the registered verdict. S5 has no verdicts (leave-one-category-out ranges, §3.9). ](../../reports/figs/v126/chart_05_sensitivity.pdf){#fig:sens width=100%}

## 3.10 Coding sensitivity S-Q+ (DEVIATIONS Entry 3)

**Timing.** S-Q+ is a post-scoring coding sensitivity. Its definition was drafted on 3 December 2026, before any v1.26 answer existed, but it was approved by the pre-registrant and filed as DEVIATIONS Entry 3 on 5 December, after the registered scoring run of 14:17 UTC, with the registered verdicts known. It ran once, from 15:16 to 15:19 UTC the same day. It is reported beside the registered result and never replaces it.

**What it does.** The pinned coder reads "Paula's Choice" (skincare) and "L'Oréal Paris" (cosmetics) only with the plain apostrophe. S-Q+ applies one text map to the answer text of both Paper A's and this study's answers (Unicode composition, six apostrophe-like characters to the plain apostrophe, four typographic hyphens to the plain hyphen), then codes and scores with the unchanged coder and scorer. Before writing anything it reproduced the registered coding and verdicts without the map: 0 coded cells differed, and all 1,485 compared values of the verdict file were identical (maximum difference 0.0). On Paper A's side, the mapped coding and Paper A's recomputed Cov\* matched the programme's published S-Q tables (check 1 passed, check 2 passed).

**What changed.** 128 of 60,480 coded cells of this study changed, all from "not named" to "named" (95 for Paula's Choice, 33 for L'Oréal Paris; W0 45, W1 27, W2 56; Gemini 4 Argon 66, GPT-6 Astra 40, GPT-6.2 Astra 22), and 41 cells of Paper A's (30 and 11). Every change came from the typographic apostrophe; the extension beyond the programme's two-character map changed 0 cells in either wave, so S-Q+ equals the programme's S-Q here and nothing further was scored. Claude Fable 5.2 contributed no changed cell. The map changed the text of 1,816 of the 2,700 answers (1,758 held U+2019 and 185 held U+2013; 1 was changed by Unicode composition); the cells by question and character, and Cov\* per arm under both codings for every rated skincare and cosmetics unit, are in `sensitivity/sqplus_record_v1_26.json` and `sensitivity/sqplus_cells_v1_26.csv`.

Table: Registered result and S-Q+, test by test. "Coding-sensitive" marks a label that differs.

| Test | Registered $\rho_w$ | Registered | S-Q+ $\rho_w$ | S-Q+ | |
|:----------------|------:|:-------------|------:|:-------------|:-----------------|
| H33_Retest | 0.580 | CONFIRMED | 0.578 | CONFIRMED | same |
| H33_W1 ($\Delta$ 0.452; S-Q+ 0.456) | 0.128 | FALSIFIED | 0.123 | FALSIFIED | same |
| H33_W2 ($\Delta$ −0.028; S-Q+ −0.002) | 0.608 | CONFIRMED | 0.580 | CONFIRMED | same |
| H33_Sep_W1 | 0.311 | MARGINAL | 0.317 | MARGINAL | same |
| H33_Sep_W2 | −0.011 | CONFIRMED | 0.061 | CONFIRMED | same |
| H33_NF_W1 ($\Delta$ 0.284; S-Q+ 0.299) | 0.296 | FALSIFIED | 0.280 | FALSIFIED | same |
| H33_NF_W2 ($\Delta$ 0.096; S-Q+ 0.131) | 0.484 | CONFIRMED | 0.448 | MARGINAL | **coding-sensitive** |
| `MC_Situation`, W0 / W1 / W2 | | passed | | passed / passed / passed | same |
| **Study verdict** | | **FALSIFIED** | | **FALSIFIED** | same |

One label differs. H33_NF_W2 is coding-sensitive: its gap to the retest rises from 0.096 to 0.131, past the 0.10 line, and the test reads MARGINAL under S-Q+. The registered verdict, CONFIRMED, stands as the study's result. The primary tests, the retest and the study verdict keep their labels. Under S-Q+ the sensitivity analyses give the same verdicts as in the registered run, except at the floor of 28, where the retest has 33 units and reads MARGINAL and W2 reads CONFIRMED (both UNDETERMINED in the registered run); the S-Q+ verdict file holds them all.

# 4. Discussion

The question was whether Cov\*, a score meant to describe a brand's breadth across buying situations, describes the brand or the question. The answer depends on what the wording changes. Asking for the "best" brands kept the brand order as closely as asking Paper A's question again three weeks later; asking for five brands did not, on the primary panel and on the newest flagships. Under the locked rule one failed primary test falsifies the study, and it does.

The five-brand result has a visible mechanism. A cap on list length removes the brands a model would have named after the fifth; fewer brands reach the rating floor, and those that remain are counted over fewer mentions. The lower-floor sensitivity, which keeps more of those brands in, moves the test to MARGINAL, and raw Cov, which follows the naming rate, keeps more of its order. Both point the same way: Cov\* is a measure of how a brand is spread across situations, given how often it is named, and a question that truncates the list changes the input it needs.

For the programme this suggests a condition on use. Cov\* is comparable across studies only when the question sentence lets the model name as many brands as it wants; a fixed-length list is a different instrument, and results under it should not be pooled with Paper A's. The "best" wording, which a buyer is likely to type, is within the measure's tolerance on these data. The retest itself, 0.580, is a reminder that a second collection three weeks later moves the brand order noticeably; differences between brands of a few Cov\* points should not be read as precise.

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

Self-funded. The collection cost $48.00 in model calls, under the study's pre-registered cap of $100.00.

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
