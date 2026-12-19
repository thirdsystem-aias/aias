---
title: "Does Coverage’s Brand Order Hold on a Second Set of Buying Situations? A Pre-Registered Test with an AI-Written Parallel Set"
subtitle: "Coverage Paper B (AIAS™ Methodology v1.29)"
date: "19 December 2026"
mainfont: "Carlito"
fontsize: 11pt
geometry: [letterpaper, margin=1in]
header-includes: |
  \usepackage{setspace}
  \usepackage{float}
  \usepackage{caption}
  \usepackage{titlesec}
  \usepackage{needspace}
  \providecommand{\FloatBarrier}{\clearpage}
  \emergencystretch=3em
  \setstretch{1.36}
  \setlength{\parskip}{8pt}
  \setlength{\parindent}{0pt}
  \renewcommand{\maketitle}{}
  \providecommand{\xmpquote}[1]{#1}
  \widowpenalty=10000
  \clubpenalty=10000
  \renewcommand{\topfraction}{0.9}
  \renewcommand{\bottomfraction}{0.8}
  \makeatletter\def\fps@figure{tbp}\makeatother
  \usepackage{booktabs}
  \usepackage{array}
  \renewcommand{\textfraction}{0.07}
  \renewcommand{\floatpagefraction}{0.8}
  \makeatletter\setlength{\@fptop}{0pt}\setlength{\@fpsep}{14pt}\makeatother
---


\begin{titlepage}
\setstretch{1.0}
\setlength{\parskip}{0pt}
\begin{center}

{\LARGE \textbf{Does Coverage’s Brand Order Hold on\\ a Second Set of Buying Situations?}}\\[8pt]

{\large A Pre-Registered Test with an AI-Written Parallel Set\\ (Coverage Paper B; AIAS™ Methodology v1.29)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registration: \texttt{v1.29-prereg-r1} (commit \texttt{32054458}), locked on 6 December 2026 (6:41 pm CT),\\
deposited on OSF (\texttt{ec6wh}, \texttt{methodology/v1\_29/}) before the parallel set was written and before the first collection call\\[4pt]
Collection: 19 December 2026, 06:04 to 08:56 UTC; scored once the same day\\

\end{center}
\end{titlepage}

# Abstract {-}

Coverage (Cov\*) measures across how many of a category's buying situations AI answers name a brand. A re-analysis of Coverage Paper A (AIAS Methodology v1.19) found that the brand order depends in part on which 14 situations a category is asked about: re-splitting Paper A's situations gave a median within-set reliability of 0.459. This study asked whether the order holds on a second set of 14 situations per category, written by a different author under Paper A's rules and cue types. The second set (S_B; 70 situations in five categories) was written by GPT-6.2 Sol, checked by Claude Sonnet 5.5 and reviewed by no person. It stands in for the human-authored set that v1.12 and v1.19 promised, which is a declared deviation (§2.8). Both sets were asked of the same three models in one session, three runs each: 1,305 of 1,305 calls were answered, at a counted cost of \$32.69. The pre-registration was locked, and S_B written and frozen, before the first collection call.

On the 42 brands rated on both sets, in 5 categories, the within-category rank correlation of Cov\* between Paper A's set and S_B was $\rho_S$ = 0.021 (95% bootstrap interval −0.322 to 0.380; one-sided permutation p = 0.459). The pre-registered label is **FALSIFIED**. The label alone doesn't show that the second author changed the situation universe: the pre-registration put the chance of a FALSIFIED primary at 17% to 23% in a bivariate model and at 45% to 57% in a simulation built from Paper A's answers when both sets draw on one universe, against 89% under a strong simulated authoring effect. Printed beside it, without a reading: the geometric mean of the two sets' within-set reliabilities, $\rho_{\mathrm{exp}}$ = 0.535 (90% interval 0.301 to 0.663), and $\Delta_A$, the difference between that value and $\rho_S$, 0.514 (90% interval 0.167 to 0.805); the pre-registration gives $\Delta_A$ no verdict and no reading. The retest of Paper A's set on the two models that Paper A also asked was MARGINAL under the reduced-panel rule ($\rho_T$ = 0.521, 95% interval 0.048 to 0.878, n = 30, which is the unit floor). Cov\* stayed separable from the brand's naming rate (CONFIRMED, $\rho_N$ = 0.009); its separation from Presence was MARGINAL (0.494) and is coding-sensitive: under the S-Q coding the label is FALSIFIED at 0.561. Of the sensitivity analyses, raising the rating floor to 28 (n = 25) and leaving out premium spirits (n = 29) give UNDETERMINED, and raw Cov with k = 2 gives $\rho_S$ = 0.651 with the word CONFIRMED; the rest stay FALSIFIED, among them S7, which was computed after scoring (post-lock entry PL-6; $\rho_S$ = 0.028, n = 41), and no label is tie-sensitive. Coverage keeps its "released, not validated" wording, no released AIAS 3.0 value changes, and the human-authored set of v1.12 stays open.

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; category entry points; large language models; Coverage; situation sampling; parallel forms; falsified result

**JEL codes:** M31; L86, L15, D83, M37

**Paper status:** Pre-registered confirmatory study with a new collection (tag `v1.29-prereg-r1`, locked before the parallel set existed and deposited on OSF); scored once (`SCORED_ONCE_v1_29.json`); the deviation log (Entries 0 to 3 and PL-1 to PL-6; on OSF in `methodology/v1_29/anchor/` and `postlock/`). Part of the AIAS measurement programme.

# 1. Introduction

AI Availability, the discoverability and representation of a brand in the outputs of large language models (LLMs), has been proposed as a third measurable layer of brand availability (González Castro, 2026, SSRN 6659000), beside the Mental and Physical Availability of the Ehrenberg-Bass tradition (Sharp, 2010; Romaniuk & Sharp, 2016). The AIAS programme builds its components one at a time: Presence (whether and how often models name a brand), Consistency (whether the models of a panel agree) and Coverage. Coverage Paper A (Methodology v1.12) fixed 14 brand-free buying situations, or category entry points (CEPs; Romaniuk & Sharp, 2016), for each of five categories, two for each of seven cue types (why, when, where, while, with whom, with what, how feeling). It defined Cov\*: within each model, the number of situations a brand's mentions touch against the number expected if the brand were named without regard to the situation, given its number of mentions. Paper A passed its separability gate.

Paper A's 14 situations per category were written by one model on one day and reviewed by the author before the lock. That leaves a question that any score built on a sample of situations has to face: would a different sample of situations order the brands the same way? Methodology v1.19 asked it of Paper A's own answers. It re-split the 14 situations of each category in all 64 balanced ways, with one situation of each cue type in each half, and correlated the two halves' Cov\*. The result was MARGINAL: the median Spearman-Brown reliability of a 14-situation set was 0.459 (0.429 under the S-Q coding, which reads typographic apostrophes), with Paper A's own split at the 93.8th percentile of the 64. v1.12 had promised, and v1.19 §3.3 deferred to a later study with its own collection, the other half of the question: a parallel set of situations written by someone who had not seen Paper A's, asked of the same models.

This study (v1.29, "#32b" in the programme's list) runs that second half with one change that the pre-registration declares. The parallel set is written by an AI author. A person did not write it and did not review it. The study therefore tests a second authoring procedure that follows Paper A's rules R1 to R9 and the same seven cue types, and a set written by people stays open (§2.8). The primary question is whether Cov\*'s brand order on the AI-written set agrees with its order on Paper A's set at Paper A's reliability band. A second question, kept descriptive, is whether any loss of agreement is larger than the situation sampling inside one set predicts.

The study reports every pre-registered test, including those that went against a confirmation, with its sensitivity analyses, its data-quality checks and the post-lock events of the collection (§2.8). The pre-registration fixed in advance how a FALSIFIED primary is to be read (§2.5); this paper follows that reading.

# 2. Pre-registered design

## 2.1 Units, inputs and Cov\*

The units are the 112 brand units of Paper A's five omnibus categories: audiophile headphones (v0.19; 16 units), skincare (v0.20; 24), cosmetics (v0.21; 24), automotive (v0.22; 24) and premium spirits (v0.23; 24). One brand, Rare Beauty, is two units, as in Paper A. The registries are fixed; the study selects no new brands. Mentions are coded by the certified coder that Paper A used (v0.42's), unchanged, and Cov\*, its leave-one-brand-out situation difficulty, its rating floor (a brand is rated when the set's answers name it at least 14 times and at least two of the panel's models name it) and the within-category centred rank correlation $\rho_w$ are Paper A's, computed by Paper A's code. Paper A's call functions, retry policy and served-model rule are imported unchanged.

Cov\* is computed separately for each arm (below), from that arm's answers and that set's 14 situations per category. The statistic $\rho_w$ centres each brand's within-category average rank on the category mean rank and takes the Pearson correlation over all pooled units; categories with fewer than 5 units in a comparison leave it, and a test needs at least 30 units in at least 3 categories. Permutation p-values permute the second variable within category (10,000 draws); bootstrap intervals resample units within category (10,000 draws, percentile).

A tie rule is added because Paper A ranks raw floating-point values, so brands whose Cov\* is equal in exact arithmetic can be ranked apart by rounding noise. Before any rank is taken, values within a category that differ by at most $10^{-9}$ are grouped (single linkage) and take their group's smallest value, so that the ranks of group members average. Paper A's and v1.19's functions then run unchanged. The same functions without this rule (the "as-locked ranking") are reported as a sensitivity, and a label that differs between the two is marked tie-sensitive.

## 2.2 The two sets and who wrote the second

**S_A** is Paper A's 70 situations (5 categories, 7 cue types, 2 each). **S_B** is the parallel set: 14 situations per category, two for each cue type, labelled A and B, built under Paper A's rules R1 to R9 and the same cue-type definitions. Each situation is one first-person sentence of at most 20 words that describes a situation only, names no brand, carries no segment label, and uses no Presence frame or superlative. A further rule was added for S_B (pre-registration §3.1): every sentence is plain ASCII.

The author of S_B is GPT-6.2 Sol, called through Paper A's OpenAI call function with provider defaults and no tools. Its locked prompt gives the rules, the cue-type definitions and the category noun. It never shows Paper A's set, a registry, a brand list or any answer. A test checked that no content-word trigram of any prompt occurs in any Paper A sentence. The checker is Claude Sonnet 5.5 (provider defaults, no tools), which sees one category's sentences under item identifiers that hide the A or B label and checks them against the rules; a deterministic check runs first (ASCII, length, first person, brand detector, rule term lists, and a content-word overlap of 0.60 or more with an earlier sentence of the category).

Set building ran once, after the lock, in at most 3 rounds per category: a sentence passes when every deterministic check and the checker accept it, and an open slot is regenerated with the failed rule numbers. A category with a slot still open after round 3 would have made the study VOID before collection. No person reviewed S_B; that is the deviation of §2.8. The author model shares a vendor with panel model GPT-6 Astra, and the checker shares a vendor with panel model Claude Fable 5.2 and with the model that wrote Paper A's set (§6). No fourth-vendor author model was set up in the programme. Two descriptive checks of this overlap are fixed in the pre-registration (§3.7).

## 2.3 Collection

Each of three models (Claude Fable 5.2, GPT-6 Astra and Gemini 4 Carbon, which took the slot that Paper A filled with Gemini 4 Argon, §2.8; Paper A's panel N3) answered 145 probes in three runs, 1,305 calls: arm P0 is Paper A's 70 situations asked again with Paper A's prompts byte for byte, arm P1 is S_B's 70 situations (the S_B sentence, a space and Paper A's question sentence for the category), and arm C0 is Paper A's 5 situation-free control probes, shared by both arms. P0 is in the design so that a set effect is not mixed with five weeks of model drift: both sets are asked in one session, with the 145 probes in one seeded random order per run. Decoding is the provider default for every model (no temperature, top-p or reasoning parameter sent), with a 16,384-token cap, no tools and no system prompt. The hard cost cap was \$50, with a pause at \$48. Paper A's answers from Claude Fable 5.2 and GPT-6 Astra (14 November 2026) are the baseline for the retest (§2.8, PL-3).

## 2.4 Hypotheses

Table 1 gives the locked hypotheses and rules. All tests use the units rated in both compared arms, on panel N3 and condition S0, after the tie rule.

Table: Pre-registered hypotheses (pre-registration §4.2). $\rho_S$: $\rho_w$ between Cov\* on Paper A's set (P0) and on S_B (P1) in one session. Bands are Paper A's.

| Test | Tier | Statistic | Rule |
|:----------------|:--------|:----------------------|:----------------------------------------------|
| H32b_Parallel | primary | $\rho_S$ = $\rho_w$(Cov\*$_{P0}$, Cov\*$_{P1}$) | UNDETERMINED below 30 units or 3 categories, or if MC_Situation fails in an arm; else CONFIRMED iff $\rho_S \geq 0.50$ and p < .05; FALSIFIED iff $\rho_S < 0.30$ or p $\geq$ .05; MARGINAL otherwise |
| H32b_SameUniverse | descriptive | $\Delta_A = \rho_{\mathrm{exp}} - \rho_S$, with $\rho_{\mathrm{exp}} = \sqrt{\mathrm{rel}_{P0}\,\mathrm{rel}_{P1}}$ | reported as $\Delta_A$ with its 90% interval; the rule written for the record (FALSIFIED iff $\Delta_A \geq 0.25$) is kept as a label inside the test's block and is not a verdict |
| H32b_Retest | secondary | $\rho_T$ = $\rho_w$(Cov\*$_{\text{Paper A}}$, Cov\*$_{P0}$), about five weeks apart | CONFIRMED iff $\rho_T \geq 0.50$ and p < .05; FALSIFIED iff $\rho_T < 0.30$ or p $\geq$ .05; MARGINAL otherwise |
| H32b_Sep_Naming | secondary | $\rho_N$ = $\rho_w$(Cov\*$_{P1}$, naming rate) | CONFIRMED iff $|\rho_N| \leq 0.30$; FALSIFIED iff $\geq 0.50$; MARGINAL otherwise |
| H32b_Sep_Presence | secondary | $\rho_P$ = $\rho_w$(Cov\*$_{P1}$, Presence) | CONFIRMED iff $|\rho_P| \leq 0.30$; FALSIFIED iff $\geq 0.50$; MARGINAL otherwise |

$\mathrm{rel}_{P0}$ and $\mathrm{rel}_{P1}$ are the within-set reliabilities of v1.19 applied to each arm: the median over the 64 balanced splits of the half-against-half correlation $r$ of Cov\*, stepped up by the Spearman-Brown formula (Brown, 1910; Spearman, 1910), $2r/(1+r)$. Classical test theory has two measures of the same true score correlate at the geometric mean of their reliabilities, $\rho_{\mathrm{exp}}$ = $\sqrt{\mathrm{rel}_{P0}\,\mathrm{rel}_{P1}}$ (Lord & Novick, 1968). The pre-registration lists the assumptions behind $\rho_{\mathrm{exp}}$ (the two quantities use different units and floors; Spearman-Brown is applied to a median of rank correlations of a score that is not a sum of items; $\mathrm{rel}$ carries large error), which is why $\Delta_A$ had to pass a simulation test before it could carry a verdict.

The study verdict is H32b_Parallel's, unless the study is VOID. The prediction, recorded before any answer or S_B sentence existed and written before the retest study v1.26 was collected, was that H32b_Parallel would lean MARGINAL with FALSIFIED second, $\Delta_A$ near 0 (between $-0.10$ and $+0.10$), the retest CONFIRMED, and both separability tests CONFIRMED.

## 2.5 What the label can and cannot show

Two statistical models estimated, before any v1.29 answer existed, how often the primary would be FALSIFIED even if S_B drew on the same universe of situations as Paper A's set (pre-registration §5).

Table: False-alarm and detection rates fixed before the study (pre-registration §5). C, M and F: share of simulated collections labelled CONFIRMED, MARGINAL, FALSIFIED. The bivariate model gives each arm's Cov\* a bivariate-normal pair with the stated population correlation and Paper A's category sizes (n = 51); the simulation is a parametric bootstrap of Paper A's answers extended to a universe of situations (100 collections per row).

| Model and scenario | C % | M % | F % |
|:------------------------------------------|---:|---:|---:|
| Bivariate, true correlation 0.429 (within-set reliability, S-Q coding) | 23.2 | 53.7 | 23.1 |
| Bivariate, true correlation 0.459 (within-set reliability of v1.19) | 32.1 | 50.5 | 17.4 |
| Simulation, one universe, less distinct situations | 3 | 40 | 57 |
| Simulation, one universe, more distinct situations | 9 | 46 | 45 |
| Simulation, authoring effect 0.5 | 0 | 14 | 86 |
| Simulation, authoring effect 1.0 | 0 | 11 | 89 |

The fixed reading follows from these rows. With no authoring effect, a FALSIFIED primary is expected in about 17% to 23% of collections in the bivariate model and in 45% to 57% in the simulation, so FALSIFIED alone doesn't show that the author changed the situation universe. Under a strong simulated authoring effect the primary is FALSIFIED in 89% of collections, against 57% with none at the same calibration, so the label separates the two worlds only weakly. For that reason the estimate $\rho_S$ and its interval lead every summary, and the label comes second. The pooled statistic also sits a little below the true value (about 0.02 to 0.04 at n = 51). The simulated universe is less consistent than Paper A's own set, so its rates are a pessimistic bound, and the bivariate rates an optimistic one.

The same simulation tested whether H32b_SameUniverse could carry a verdict. Its acceptance criteria (mean $\Delta_A$ within $\pm 0.05$, at most 10% false FALSIFIED and 20% UNDETERMINED with no authoring effect, at most 20% false CONFIRMED with one) were fixed in the script before it ran. No candidate edge passed, mainly because one of the two reliabilities fell below the 0.30 benchmark floor in most simulated collections. $\Delta_A$ is therefore reported as a description beside the primary. The calibrations were chosen after three short trial runs that had all failed the same test; the pre-registration lists them (§5, "How the calibrations were chosen").

## 2.6 Sensitivity analyses and checks

Sensitivity analyses never change a verdict, and a label that would change is listed beside it. S1: rating floors of 6 and 28. S2: an equal-weight null. S3: uncentred $\rho_w$. S4: without Denon and the five agency-tie brands of the Declarations. S5: leaving out one category at a time. S6: raw Cov (k = 2) in place of Cov\*. S7: without the S_B situations flagged by the overlap, trigram-leak or same-situation checks (computed after scoring; PL-6, §2.8). S8: the S-Q coding applied to both sides, with the S-Q benchmark of v1.19 printed beside the standard one. S9: $\Delta_A$ with each reliability taken from split 0 only. S10: the as-locked ranking. S11: reliabilities on the units of $\rho_S$. S12: without the eight brands of the Declarations (S4's six units, Tesla and Hyundai). A label that differs under S8 is marked coding-sensitive and a label that differs under S10 is marked tie-sensitive.

The data-quality checks (pre-registration §4.5) are MC_BrandFree (0 alias matches in the 145 probes), MC_SetRules, MC_Overlap, MC_Leak, MC_SameSituation, MC_Complete, MC_Served, MC_Settings, MC_Truncation, MC_Situation (Paper A's rule per arm: pooled mean $J_{\text{within}} - J_{\text{between}} \geq 0.10$ and pooled mean $J_{\text{between}} \leq 0.60$; a failure in either arm makes H32b_Parallel UNDETERMINED), MC_RegistryShare, MC_Defunct, MC_Positive and MC_ListLength. Only MC_Situation gates a test. A drop rule applies if a model answers fewer than 90% of an arm's 210 situation calls.

## 2.7 Order of lock, set building, collection and scoring

The pre-registration was locked on 6 December 2026 (6:41 pm CT; commit `32054458`, tag \texttt{v1.29-\allowbreak prereg-r1}; file SHA-256 `38fe07a7`…) and, with its lock manifest of 69 files, deposited on OSF (`ec6wh`, \texttt{methodology/\allowbreak v1\_29/}; 37 files, each SHA-256 read back and matched) before any set building or collection call. Before the lock, the set-building procedure was tried twice on a category outside the study (running shoes; 5 author and 5 checker calls in all, \$0.06, at 6:34 pm and 6:38 pm CT). The first trial accepted 12 of 14 round-1 sentences but could not complete the category, because two slots repeated an earlier situation in all three rounds; under the rule written beforehand the procedure had to change before the lock. The change (Fix A) shows the author, for a slot that repeated a situation, the closest other situation of the category and its overlap score, and asks for a different situation. The second trial accepted 13 of 14 and completed the category in round 2, so the procedure stood. No trial sentence enters S_B.

After the tag, the OSF deposit and the parity checks, set building ran once on 7 December 2026 (09:10 to 09:12 UTC). Every category was accepted in 2 rounds (60 of 70 round-1 sentences were accepted; each of the 10 that failed was too close to another sentence of its category, and each was filled in round 2), with 10 author calls and 10 checker calls and 5 same-situation calls (\$0.19 in all). S_B has 70 situations. MC_BrandFree found 0 hits in 725 detector runs over the 145 probes, MC_SetRules found the deterministic check and the checker in agreement on 160 of 160 comparisons (Cohen's $\kappa$ is undefined, because both checks passed every sentence on R5 and R6), and MC_Overlap, MC_Leak and the automotive supply-tie flags were empty. The same-situation check, a descriptive call by the checker model on the 28 same-cue-type pairs of each category, judged 11 pairs to describe one situation and named 10 of the 70 S_B situations. S_B, the probe file and the same-situation record were deposited on OSF with their SHA-256 verified (set anchor, 7 December 2026) before the collection.

The collection ran on Saturday 19 December 2026, from 06:04 to 08:56 UTC (first request started, last request finished), inside the pre-registered window: 1,305 of 1,305 calls answered, the served model equal to the requested one on 1,305 calls, no empty answer and no guard stop. At list price the calls cost \$32.47, and \$32.69 counted with set building and the first trial, under the \$48 pause. The raw answers (SHA-256 `3a5774dc`…) were committed before the scoring run. The scoring run (`score_v1_29.py --run`, started 09:22 UTC on commit `cb59002e`; Python 3.14.4, numpy 2.4.4, scipy 1.17.1) is the only one; it wrote its exactly-once record before any statistic. The raw answers, coded files and scoring outputs were deposited on OSF afterwards, on 19 December 2026 between 13:52 and 13:54 UTC (16 files, SHA-256 and byte counts matched on read-back), so the raw file's first public copy postdates the scoring.

## 2.8 Deviations

The pre-registration's rule is that every change after the lock goes into a dated entry before the step it concerns, and that anything not named is exploratory. Nothing below changes a hypothesis, band, floor, seed, tie rule or verdict rule. The entries are in the deviation log's anchor file (Entries 0 to 3; the last two were written after the tag and before set building) and its continuation (Entries PL-1 to PL-6, after the lock).

**Entry 0, Part F (declared before the lock): an AI-written set in place of the human-authored set.** v1.12 (R10) promised that Paper B's set-sensitivity study would use an independently written, human-authored set of situations, and v1.19 (§3.3) deferred it. This study uses an AI-written set instead. The author accepted the change on 5 December 2026 (4:48 pm CT), as part of a list of defaults that included it, after v1.26 had been scored that morning (8:17 am CT); it was not taken by the lapse of a waiting period. The reasons offered were cost, time and the lack of recruited writers; the replacement of the author's manual checks by independent AI checks (a rule of 21 November 2026) isn't the reason. The effect on inference is that the study tests a second language model working from the same rules and cue types, and that agreement between the two sets would say less than agreement with a human-authored set. The claim is narrowed in the title, the introduction, the reading and the limitations. No verdict of this study discharges the human-authored set; it stays open, or is retired by a recorded decision.

**Entries 1 to 3 (at the lock).** Entry 1 records the lock, the trials and what was seen of v1.26. v1.26, a study of Coverage question wording and retest on Paper A's set with Paper A's three models, was collected and scored on 5 December 2026 (8:17 am CT), before this lock. The programme's coordinating AI assistant saw its verdict labels and headline statistics as printed in commit messages, from about 10:30 am CT that day, and not its unit table, raw answers or any per-unit value. The author confirmed on 6 December that he had seen v1.26's results (its verdicts or some of its numbers) before the lock; when, and which, isn't recorded. His acceptance of the defaults D1 to D13, the AI-written set (D2) among them, came on 5 December at 4:48 pm CT, after v1.26 had been scored; each default had been written in an earlier revision without v1.26's outputs being opened. The lock followed his instruction of 6 December (6:34 pm CT) to lock as soon as possible, and the record doesn't show that he read the final text. Every band, floor, seed, tier, verdict rule and prediction of this study was committed on 3 December, before v1.26's first call, and no v1.29 choice was made from v1.26's results; three choices that its result could have informed were closed before the lock (the alternative of using v1.26's answers in place of arm P0, an optional third retest point, and any later change to the bands or readings). Entries 2 and 3 record that the account of what was seen was written after the tag, and that the tag stayed on the lock commit on the author's approval.

**PL-1 (7 December).** The first attempt to start set building was refused by the anchor guard: the OSF anchor file named the tag's commit, whereas the guard reads the tag object. A field for the tag object was added; the fix restores the rule as written. No model call was made, and no script, prompt, band or rule changed. The deviations policy asks for the entry before the fix; it was written after the fix and before any collection step.

**PL-2 (7 December).** S_B, the probe file and the same-situation record were frozen, with their SHA-256 values recorded, before any collection call (§2.7).

**PL-3 (12 December).** Google's deprecation page gave 15 December 2026 as the shutdown date of Gemini 4 Argon, Paper A's Google model, and named Gemini 4 Carbon as its replacement at the same rates; after that date requests to the old identifier would be served by Carbon and excluded by the served-model rule. Under the programme's replacement rule, the author decided on 12 December that Gemini 4 Carbon takes the Google slot. Its answers enter every comparison between arms in one session. Comparisons with Paper A's recorded Gemini 4 Argon answers (the retest, and the Paper A side of some sensitivities) run on Claude Fable 5.2 and GPT-6 Astra only, with a label "reduced panel", and the drop rule turns a CONFIRMED there into MARGINAL.

**PL-4 (12 December).** The locked scorer named only the old Google identifier, so it would have set Carbon's answers aside and treated the Google model as dropped from every test. With the author's approval it was changed to read Carbon's answers in the Google slot and to apply the reduced panel to the retest, before any collection call. No bar, band, floor, seed, tie rule or verdict rule moved, and the test suite grew by six tests. In the verdict file, the key that holds this model's results is still named for the old identifier; the file records that the slot was filled by replacement.

**PL-5 (19 December).** The first launch of the collection was refused by the guard that allows one paid collection at a time, because the wrapper that kept the computer awake had the collection script's name on its command line. The refusal came before any request: no request was sent, nothing was spent and no file was written. The second launch started the collection at 06:04 UTC. Round 1 sent 1,305 requests, and one Gemini 4 Carbon request timed out; round 2 sent that request again and it was answered, so all 1,305 cells are answered. The timed-out request is counted at its full reservation (\$0.33). The second pre-lock trial of the set builder (§2.7) cost \$0.03 that sits in a record the spend guard does not read, so the counted total of \$32.69 is about three cents below the total counted for all v1.29 requests (\$32.72).

**PL-6 (19 December, after scoring).** The scorer built S7's list of flagged situations from the set file, which holds the overlap and trigram-leak flags (both empty), and never opened the same-situation record, which holds the 10 flagged situations; the scoring run therefore removed none under S7, and the verdict file reads "same as the main analysis". The scorer's tests passed because the dry run merges the two records. After the scoring run, S7 was computed as registered with the scorer's own code as run (PL-4), which first reproduced the main result exactly ($\rho_S$ = 0.021, n = 42), and the result was written to a separate file; the verdict file and the exactly-once record stay as the scoring run wrote them. The result is in §3.6, labelled as computed after scoring. It changes no verdict, because sensitivities never change one. The entry also records that the deposited unit table holds arm P0 on the three-model panel, whereas $\rho_T$ uses the two-model panel of PL-3 and PL-4, so $\rho_T$ can be reproduced by running the scorer on the deposited files and not from the unit table (see Data and code availability).

# 3. Results

## 3.1 Collection and checks

All three models stayed on the panel (0 dropped) and the study is not VOID. MC_Complete was 100.0% (1,305 of 1,305 answered), with every model at 100% in both arms. MC_Served excluded 0 calls, MC_Settings recorded the default settings on 1,305 of 1,305 calls, and no answer ended at the token cap. MC_Situation passed in both arms. In P0 the pooled mean $J_{\text{within}} - J_{\text{between}}$ was 0.422 and the pooled mean $J_{\text{between}}$ 0.366; in P1 they were 0.218 and 0.588. The P1 contrast is about half the P0 value and well above the 0.10 threshold: on both sets the situations changed which brands were named. P1's pooled $J_{\text{between}}$ stayed 0.012 below the 0.60 ceiling, and a failure would have made the primary UNDETERMINED. The share of situation answers naming at least one registry brand ranged from 0.944 to 1.000 across categories in P0 and from 0.960 to 1.000 in P1, so no category fell near the 0.50 flag. No answer named a defunct automotive brand (MC_Defunct 0.000). Raw Cov correlated 0.927 with the naming rate in P0 and 0.917 in P1 (MC_Positive; both above 0.50, so no flag). Answers named 4.45 registry brands on average in P0 and 5.24 in P1, at 334 and 286 words.

Rated units were 52 in P0, 45 in P1 and 42 in both. Table 3 gives the split by category.

Table: Units by category. Rated: Cov\* defined under the rating floor. $\rho_S$ by category is descriptive (each category has 5 to 13 units).

| Category | Units | Rated P0 | Rated P1 | Rated in both | $\rho_S$ in category |
|:--------------------------|---:|---:|---:|---:|---:|
| Audiophile headphones (v0.19) | 16 | 11 | 9 | 9 | −0.339 |
| Skincare (v0.20) | 24 | 7 | 8 | 6 | −0.257 |
| Cosmetics (v0.21) | 24 | 12 | 10 | 9 | −0.183 |
| Automotive (v0.22) | 24 | 9 | 5 | 5 | −0.564 |
| Premium spirits (v0.23) | 24 | 13 | 13 | 13 | 0.264 |
| **Total** | 112 | 52 | 45 | **42** | |

## 3.2 Primary test (H32b_Parallel)

Across the 42 brands rated on both sets, the within-category rank correlation of Cov\* between Paper A's set and S_B was $\rho_S$ = 0.021, with a 95% bootstrap interval of −0.322 to 0.380 and a one-sided permutation p of 0.459 (Figure 1). The estimate is below 0.30, and p is above 0.05, so H32b_Parallel is **FALSIFIED** under the pre-registered rule. The interval excludes 0.50, the CONFIRMED edge. Its upper end, 0.380, is above the 0.30 edge, so the data don't exclude a modest agreement; they don't exclude a modest disagreement either. In four of the five categories the within-category correlation is negative (Table 3), with 5 to 13 brands in each. The study verdict is FALSIFIED.

![Centred within-category ranks of Cov\* on Paper A's set (horizontal) and on the AI-written set (vertical) for the brands rated on both, colored by category.](../../reports/figs/v129/chart_01_cov_ranks.pdf){#fig:primary width=100%}

## 3.3 Within-set reliability and the gap (H32b_SameUniverse; descriptive)

The within-set reliability of Cov\*, the median of the 64 balanced splits stepped up by Spearman-Brown, was $\mathrm{rel}_{P0}$ = 0.482 for Paper A's set and $\mathrm{rel}_{P1}$ = 0.594 for S_B, with all 64 splits meeting the unit floor in each arm. Their geometric mean is $\rho_{\mathrm{exp}}$ = 0.535 (90% interval 0.301 to 0.663), and $\Delta_A$ = 0.514 (90% interval 0.167 to 0.805; 1,932 of 2,000 bootstrap draws usable). The flag for $\Delta_A$ below $-0.10$ is not raised. The pre-registration gives $\Delta_A$ no verdict, because its simulation test failed, and no reading, because the interval's coverage was not simulated and it leaves out the draw of situations, the largest source of error. Figure 2 shows $\rho_S$ and $\rho_{\mathrm{exp}}$ with their intervals, and Figure 3 the 64 split correlations in each arm.

![The observed $\rho_S$ (95% interval) and $\rho_{\mathrm{exp}}$, the geometric mean of the two within-set reliabilities (90% interval). Descriptive; no verdict. Paper A's bands are shaded behind $\rho_S$ only.](../../reports/figs/v129/chart_02_estimates.pdf){#fig:estimates width=100%}

![The 64 balanced half-against-half correlations of Cov\* for each set, with each arm's median and Spearman-Brown reliability.](../../reports/figs/v129/chart_03_splits.pdf){#fig:splits width=100%}

\FloatBarrier

## 3.4 Retest (H32b_Retest)

On Claude Fable 5.2 and GPT-6 Astra, the two models Paper A also asked, Cov\* on Paper A's set correlated across the two occasions at $\rho_T$ = 0.521 (n = 30 in 4 categories; one-sided p = 0.007; 95% interval 0.048 to 0.878). The n sits at the unit floor of 30. The label is MARGINAL. The value meets the bands for CONFIRMED ($\rho_T \geq 0.50$ with p < .05); the test carries the tag "reduced panel", because the Google model's recorded Paper A answers weren't compared with the replacement model's, and the drop rule writes a CONFIRMED on such a panel as MARGINAL (PL-3). Automotive has fewer than 5 units in the comparison and leaves the test (§2.1). The programme's reference retest of Coverage on Paper A's set is v1.26's; this $\rho_T$ is a secondary benchmark (pre-registration §3.4). $\rho_T$ can be reproduced by running the scorer on the deposited files, and not from the deposited unit table (see Data and code availability).

## 3.5 Separability on the new set

Cov\* on S_B and the brand’s naming rate correlated at $\rho_N$ = 0.009 (n = 45; two-sided p = 0.963; 95% interval −0.309 to 0.408), so H32b_Sep_Naming is CONFIRMED. Its relation to Presence (Paper A's t4 Presence) was $\rho_P$ = 0.494 (n = 45; two-sided p = 0.004; 95% interval 0.123 to 0.751), between the 0.30 and 0.50 edges, so H32b_Sep_Presence is MARGINAL. Under the S-Q coding applied on both sides the same correlation is 0.561, over the 0.50 edge, and the label is FALSIFIED: this result is coding-sensitive. $\rho_N$ is 0.048 under S-Q and keeps its label.

## 3.6 Sensitivity analyses

Table 4 lists the sensitivities that re-run the primary; a sensitivity never changes a verdict. Of the 17 variants listed, 14 return FALSIFIED. Raising the rating floor to 28 leaves 25 units and makes the primary UNDETERMINED. Raw Cov with k = 2 (S6) gives $\rho_S$ = 0.651 and the word CONFIRMED. Leaving out one category at a time (S5) gives $\rho_S$ between −0.280 and 0.100; without premium spirits the unit count drops to 29 and the primary is UNDETERMINED, with the largest category gone. S7 was computed after scoring, because the scorer didn't read the same-situation flags (PL-6, §2.8). With the 10 flagged situations removed it gives $\rho_S$ = 0.028 (n = 41; one-sided p = 0.444), FALSIFIED, the same label as the main analysis; its path runs without a bootstrap, so it has no interval. No label is tie-sensitive, and the one coding-sensitive label is H32b_Sep_Presence.

Table: Sensitivity analyses of the primary (verdict file, keys `sensitivities`; S7 from the post-lock computation of PL-6). $\Delta_A$ is descriptive. S5 leaves out one category at a time.

| Variant | n | $\rho_S$ | Primary | $\Delta_A$ |
|:--------------------------------------|---:|---:|:-------------|---:|
| Registered analysis | 42 | 0.021 | FALSIFIED | 0.514 |
| S1: Rating floor 6 | 49 | 0.029 | FALSIFIED | 0.506 |
| S1: Rating floor 28 | 25 | 0.023 | UNDETERMINED | 0.512 |
| S2: Equal-weight null | 42 | 0.119 | FALSIFIED | 0.407 |
| S3: Uncentred $\rho_w$ | 42 | 0.221 | FALSIFIED | 0.314 |
| S4: Without Denon and the five agency-tie brands | 36 | 0.042 | FALSIFIED | 0.510 |
| S6: Raw Cov (k = 2) in place of Cov\* | 42 | 0.651 | CONFIRMED | −0.116 |
| S8: S-Q coding on both sides | n/a | 0.040 | FALSIFIED | 0.464 |
| S9: Reliabilities from split 0 only | 42 | 0.021 | FALSIFIED | 0.652 |
| S10: As-locked ranking (no tie rule) | 42 | 0.021 | FALSIFIED | 0.512 |
| S11: Reliabilities on the units of $\rho_S$ | 42 | 0.021 | FALSIFIED | 0.541 |
| S12: Without the eight brands of the Declarations | 36 | 0.042 | FALSIFIED | 0.527 |
| S5: Without audiophile headphones | 33 | 0.100 | FALSIFIED | 0.406 |
| S5: Without skincare | 36 | 0.037 | FALSIFIED | 0.497 |
| S5: Without cosmetics | 33 | 0.067 | FALSIFIED | 0.519 |
| S5: Without automotive | 37 | 0.039 | FALSIFIED | 0.531 |
| S5: Without premium spirits | 29 | −0.280 | UNDETERMINED | 0.810 |
| S7: Without the 10 situations flagged by the same-situation check (computed after scoring, PL-6) | 41 | 0.028 | FALSIFIED | n/a |

On the verdict file's list of changed labels, 11 changes appear: the floor of 28 (the primary and the retest become UNDETERMINED), the category-out and brand-out variants that take the retest below its unit floor, the premium-spirits-out variant of the primary, raw Cov, and the S-Q label of H32b_Sep_Presence.

## 3.7 Other descriptives

The pre-registration fixed two descriptive checks of the vendor overlap. Without GPT-6 Astra (the model that shares a vendor with the author) $\rho_S$ was 0.206 (n = 32). Model by model, the correlation between a model's own Cov\* on the two sets was 0.255 for Claude Fable 5.2 (n = 36), −0.336 for GPT-6 Astra (n = 36) and 0.105 for Gemini 4 Carbon (n = 39). These are descriptions; the pre-registration licenses no reading of them. The Jaccard overlap of the brands named for the two situations of one cue type ranged from 0.258 to 0.491 in P0 and from 0.443 to 0.772 in P1.

# 4. Reading

Cov\*'s brand order on Paper A's set and on one AI-written set, asked in the same session, agreed at $\rho_S$ = 0.021 (95% interval −0.322 to 0.380; n = 42), below Paper A's lower band of 0.30. By the pre-registered reading of a FALSIFIED primary, the two sets did not agree at Paper A's bands. The reading adds that FALSIFIED alone doesn't show that the author changed the situation universe, because a FALSIFIED primary was expected in 17% to 23% of collections in the bivariate model and in 45% to 57% in the simulation when both sets draw on one universe, and 89% under a strong simulated authoring effect against 57% with none.

Beside the reading, as the pre-registration requires: $\rho_S$ = 0.021 with its 95% interval −0.322 to 0.380; $\Delta_A$ = 0.514 with its 90% interval 0.167 to 0.805, without a reading; the S-Q labels (the primary stays FALSIFIED; H32b_Sep_Presence changes, so it is coding-sensitive); the as-locked-ranking labels (none differ: tie-sensitive, none); and the flags of pre-registration §4.5: MC_SameSituation flagged 10 of the 70 S_B situations (11 pairs; S7 removes them, PL-6); MC_Overlap, MC_Leak and the automotive supply-tie list flagged none; MC_Truncation, MC_RegistryShare, MC_Defunct and MC_Positive raised no flag; MC_Situation passed in both arms (P1's pooled $J_{\text{between}}$ was 0.588 against the 0.60 ceiling). MARGINAL and FALSIFIED results carry the same prominence in this paper as a CONFIRMED would have.

What the study changes in the programme, as fixed beforehand: Coverage keeps its "released, not validated" wording. No released AIAS 3.0 value changes. The human-authored set of v1.12 R10 stays open, or is retired by a recorded decision of the author; no verdict of this study discharges it.

# 5. Discussion

The result is an estimate near zero with a wide interval, from 42 brands in five categories. The sample is smaller than the 51 and 45 units of the cases that the pre-registration simulated (§2.5), so the precision figures of §2.5 are, if anything, optimistic for this study. Beside the estimate, without a reading, are the two within-set reliabilities (0.482 and 0.594; v1.19's benchmark is 0.459) and the S6 value of 0.651. The pre-registration limits what may be said from them, and this paper keeps to that limit.

Of the pre-registered predictions, three held: H32b_Sep_Naming is CONFIRMED, MC_Situation passed in both arms, and set building finished within two rounds in every category. Three did not: the primary leaned MARGINAL and is FALSIFIED, the retest was predicted CONFIRMED and is MARGINAL on a reduced panel, and H32b_Sep_Presence was predicted CONFIRMED and is MARGINAL and coding-sensitive. The prediction for $\Delta_A$ (between $-0.10$ and $+0.10$) is on record; since the pre-registration gives $\Delta_A$ no reading, this paper doesn't score it.

# 6. Limitations

1. **A language model wrote the parallel set, and no person reviewed it.** v1.12 R10 named a human-authored set, and Paper A's set had the author's review before its lock. This study tests a second authoring procedure inside the programme's design (7 cue types, 2 per type, Paper A's rules). A different taxonomy of buying situations, and situations that people would write, stay untested. Two models asked for "a when situation for skincare" may write the same prototypical occasions, so agreement between the two sets would have said less than agreement with a human-authored set.
2. **Vendor overlaps.** The author shares a vendor with panel model GPT-6 Astra, and the checker shares a vendor with panel model Claude Fable 5.2 and with the model that wrote Paper A's set. The descriptives of §3.7 are the only guard, and nothing in the design rules out a house-style effect.
3. **One parallel set.** $\rho_S$ is one draw of a set. The within-set reliability from 64 splits is the only gauge of how much another draw would differ, and §2.5 shows that it is too noisy to support a verdict on $\Delta_A$.
4. **42 rated units.** The primary can't reliably separate a true agreement of 0.43 to 0.46 from 0.55, and with no authoring effect it is FALSIFIED in 17% to 23% of collections in the bivariate model and 45% to 57% in the simulation (§2.5).
5. **Time.** $\rho_T$ mixes run noise with about five weeks of drift; arm P0 removes time from the main comparison but not from the retest. H32b_Sep_Presence uses Presence from November against Cov\* from December.
6. **A replaced Google model.** Gemini 4 Argon was redirected to Gemini 4 Carbon before the collection (PL-3 and PL-4). The retest and the Paper A side of several sensitivities therefore run on two models, and the replacement's answers cannot be compared with Paper A's recorded Google answers. The verdict file's key for this model still carries the old identifier.
7. **Training data.** Paper A's set has been public since its OSF deposit in November 2026. GPT-6.2 Sol was released on 17 November 2026 and ran without tools, and Claude Sonnet 5.5's training data end in June 2026. Neither is likely to have seen Paper A's set, but a later author model might.
8. **S7 was computed after scoring.** The scorer read the overlap and trigram-leak flags from the set file and never opened the same-situation record, so the scoring run removed no situation under S7, although the check had named 10 of the 70 S_B situations. S7 was then computed as registered with the scorer's own code as run (PL-4) (PL-6): $\rho_S$ = 0.028 (n = 41; p = 0.444), FALSIFIED. It is a post-lock computation and changes no verdict.
9. **Empty or undefined outputs.** Three entries of the verdict file hold no value. The W-P4 comparison with the anchored probe hash did not run, because the scorer reads that value from a key the set file never holds; the probe file's hash equals the set anchor's, and the record-by-record hash mismatches are 0. The run-split reliability is undefined by construction: in a single run each situation has one answer per model, so every rated single-run Cov\* takes the same value and the correlation between runs has no variance (the verdict file records no pairs); the plan's use of it to tell a low $\rho_S$ from run noise can't be met with Cov\*. The set record's same-situation and call-count fields are empty because the scorer asks for keys the set file doesn't use; this paper takes those counts from the call log and the same-situation record.
10. **Raw answers deposited after scoring.** The raw answers were committed before the scoring run and their first OSF copy came after it (§2.7).
11. Registry brands only (16 to 24 per category); panel N3 only, condition S0 only; US English; one market. Buyer-weighted situations stay untested. Cost rests on Paper A's usage.

# 7. Future research

A human-authored parallel set, as v1.12 R10 promised, is the study that this one doesn't replace. A set with more than 14 situations per category would raise the within-set reliability that every comparison between sets is bounded by, and the first step for any such study is the pre-registered separation of an authoring effect from sampling that the present simulation couldn't deliver.

# Declarations {-}

The conflict-of-interest text is the pre-registration's (§10), put in the past tense.

## Conflict of interest {-}

The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study re-acquires measurements against brand registries fixed in earlier phases (v0.19–v0.23); it performs no new brand selection, and each registry carries its source-phase conflict-of-interest handling forward unchanged. Three items of record apply. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands: Harman International (audio systems), Samsung SDI (battery cells), and Samsung Display (infotainment). The source phase characterized them as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B). In the audiophile-headphones registry, AKG was substituted with Denon before the v0.19 pre-registration lock because AKG's parent, Harman International, is a Samsung subsidiary. Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. A screen of the 112 registry units, recorded in v0.62 DEVIATIONS Entry 0, Part F (November 11, 2026), found agency work for five registry brands by Cheil Worldwide, a Samsung affiliate, or by Iris, the Cheil-owned agency: Chevrolet (Cheil Worldwide, a spot for GM Korea, 2017), BMW (Iris, consumer PR for BMW Group in the UK, 2018), Bentley (Iris, experiential agency of record for Bentley Motors in the Americas, 2021), Jack Daniel's (Iris, UK digital agency, 2022, later replaced) and Eucerin (Iris with Cheil Brazil, Cheil Chile and Cheil UAE, lead search partners for Beiersdorf's skincare brands in Latin America, Brazil and MENAT, 2024). These are agency relationships, not ownership. The same screen found two automotive supply relationships beyond the v0.22 record, handled like the v0.22 supply relationships (disclosed, non-competitive, no restriction on registry composition): Samsung Electronics' \$16.5 billion contract to supply semiconductors to Tesla (2025 to 2033) and Samsung SDI's seven-year battery supply agreement with Hyundai Motor Co. (2023). Agency accounts change and are not fully public, so this screen is not exhaustive. Situation authoring, acquisition, coding, and scoring are fully automated against the locked registries, situation authoring from the locked prompt with no input from the author; the pre-registration was locked and deposited before any v1.29 call; and the author's affiliation played no role in registry construction, acquisition, scoring, or the resulting verdicts. Samsung Electronics had no role in the design, conduct, analysis, or reporting of this work. <!-- [voice:answer-move] -->

The one change of tense: the pre-registration's “is locked and deposited before any v1.29 call” is put in the past. The pre-registration's two trials of the set builder (10 calls, \$0.06, on running shoes, a category outside the study) came before the lock and the deposit. The sentence above holds for set building and the collection; no trial sentence is part of S_B or of this study's data.

## Financial interests {-}

Apart from the employment declared above, the author held no shares, paid position or patent in any entity whose interests the results could affect when this paper was posted. Since December 16, 2026, his website, thirdsystem.ai, has offered paid brand diagnostics based on the AIAS measure, to be provided by a company, Third System, that he is setting up. It had no clients when this paper was posted.

## Funding {-}

Self-funded. No external funding supported this research.

## Ethics {-}

Not applicable; no human subjects. The study analyses answers that large language models gave under their public interfaces.

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.

The situations of the parallel set S_B were written by OpenAI's GPT-6.2 Sol and checked by Anthropic's Claude Sonnet 5.5 under the locked procedure of §2.2 (pre-registration §3.1), and no person reviewed them.

## Data and code availability {-}

All study files are at OSF (osf.io/ec6wh), `methodology/v1_29/`; a listing of the folder through the OSF public API on 19 December 2026 shows 85 files. They went up in six deposits (89 uploads, five of which replaced earlier copies; the set anchor record went up separately), each read back and matched by SHA-256. On 7 December 2026, before the parallel set was written: the locked pre-registration, its lock manifest, the deviation log's anchor file, the prompts, the pre-lock trial records and the earlier drafts (`prereg/`, `anchor/`; 37 files). On 7 December, before the collection: the parallel set, the probe file, the same-situation record and the set-building records (`postlock/`; 9 files). On 13 December: the acquisition script, the scorer and the tests as PL-3 and PL-4 changed them, with their dry-run records and the records that name the change (8 files). On 18 December: the availability record read before the collection (`data/`). On 19 December, after the scoring run: the raw answers, the coded mention tables, the verdict file, the unit table and the exactly-once record (16 files). And on 19 December: 15 files that had been in the repository only (the set builder, the probe builder, the simulation script and its records, the dry-run records, the anchor record of the lock deposit, a test and three deposit records), together with PL-6, its audit script and its output (18 files in all). The scorer that ran has a SHA-256 that begins `76d73d3d` (deposit of 13 December); the version at the pre-registration tag is in the repository at tag `v1.29-prereg-r1` (github.com/thirdsystem-aias/aias). The record of the last upload is in the repository and not yet on OSF. The deposited unit table holds arm P0 on the three-model panel, so $\rho_T$, which uses the two-model panel, can be reproduced by running the scorer on the deposited files and not from the table (PL-6). Paper A's answers are in `methodology/v1_12/`, and v1.19's outputs in `methodology/v1_19/`. This paper's PDF, source, filling script and provenance file are in `methodology/v1_29/paper/`, and its figures with the script that draws them in `methodology/v1_29/figures/`.

# References {-}

Brown, W. (1910). Some experimental results in the correlation of mental abilities. *British Journal of Psychology, 3*(3), 296-322.

González Castro, P. U. (2026). *AI Availability: Extending Mental and Physical Availability into Algorithmic Retrieval*. SSRN 6659000.

González Castro, P. U. (2026). *Coverage of Buying Situations in AI Answers about Brands: Instrument, Cross-Category Baseline and Separability Gate for a Third Component of AI Availability (AIAS™ Methodology v1.12)*. Third System, <https://thirdsystem.ai/studies/v1-12/>; OSF, <https://osf.io/ec6wh/> (methodology/v1_12/paper).

González Castro, P. U. (2026). *Situation Sampling, Phantom Brands, Identity Load and Brand Profiles in AI Coverage Answers: A Pre-Registered Confirmatory Re-Analysis of Coverage Paper A (AIAS™ Methodology v1.19)*. OSF, <https://osf.io/ec6wh/> (methodology/v1_19).

Lord, F. M., & Novick, M. R. (1968). *Statistical Theories of Mental Test Scores*. Addison-Wesley.

Methodology chain: v1.2 (SSRN 6761698), v1.3 (SSRN 6797679), v1.4 (SSRN 6799479), v1.5 (SSRN 6810758), v1.6 (SSRN 6816340), v1.7 (SSRN 6878818).

Romaniuk, J., & Sharp, B. (2016). *How Brands Grow: Part 2*. Oxford University Press.

Sharp, B. (2010). *How Brands Grow: What Marketers Don't Know*. Oxford University Press.

Spearman, C. (1910). Correlation calculated from faulty data. *British Journal of Psychology, 3*(3), 271-295.

Programme records cited by version, as the locked pre-registration names them (OSF `ec6wh`; github.com/thirdsystem-aias/aias): the omnibus registries of v0.19 (audiophile headphones, SSRN 6809182), v0.20 (skincare, SSRN 6811441), v0.21 (cosmetics, SSRN 6815378), v0.22 (automotive, SSRN 6829118) and v0.23 (premium spirits, SSRN 6834298); the certified coder of v0.42; the Coverage wording and retest study v1.26 and its collection kit; the S-Q coding tables of AIAS 3.0; and the conflict-of-interest screen of v0.62 (DEVIATIONS Entry 0, Part F). HARMAN press release, Business Wire, September 23, 2025, <https://www.businesswire.com/news/home/20250923135384/en/HARMAN-Completes-Sound-United-Acquisition-to-Expand-Premium-Audio-Leadership>.
