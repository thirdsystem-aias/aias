---
title: "Co-Mention Tone: a Redesigned Sentiment Measure for AI Answers about Brands"
subtitle: "AIAS™ Methodology v1.21, confirmed blind on the t5 wave"
date: "{{PAPER_DATE}}"
mainfont: "Carlito"
fontsize: 11pt
geometry: [letterpaper, margin=1in]
header-includes: |
  \usepackage{setspace}
  \usepackage{float}
  \usepackage{graphicx}
  \usepackage{caption}
  \usepackage{titlesec}
  \usepackage{needspace}
  \setstretch{1.3}
  \setlength{\parskip}{7pt}
  \setlength{\parindent}{0pt}
  \renewcommand{\maketitle}{}
  \widowpenalty=10000
  \clubpenalty=10000
  \usepackage{booktabs}
  \usepackage{array}
  \usepackage{longtable}
  \usepackage{fancyhdr}
  \pagestyle{fancy}
  \fancyhf{}
  \renewcommand{\headrulewidth}{0pt}
  \fancyfoot[C]{\thepage}
  \fancyfoot[R]{\footnotesize\itshape r2, internal draft}
  \fancypagestyle{plain}{\fancyhf{}\renewcommand{\headrulewidth}{0pt}\fancyfoot[C]{\thepage}\fancyfoot[R]{\footnotesize\itshape r2, internal draft}}
  \renewcommand{\topfraction}{0.9}
  \renewcommand{\bottomfraction}{0.8}
  \renewcommand{\textfraction}{0.07}
  \renewcommand{\floatpagefraction}{0.85}
  \setcounter{topnumber}{3}
  \setcounter{totalnumber}{4}
  \setlength{\emergencystretch}{3em}
---

\begin{titlepage}
\setstretch{1.0}
\setlength{\parskip}{0pt}
\begin{center}

{\LARGE \textbf{Co-Mention Tone}}\\[6pt]
{\Large A Redesigned Sentiment Measure for AI Answers about Brands}\\[10pt]
{\large AIAS™ Methodology v1.21, confirmed blind on the $t_5$ wave}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue)\\[20pt]

Pre-registration: \texttt{{{PREREG_TAG}}} (commit \texttt{{{PREREG_COMMIT}}}, locked {{LOCK_DATE}})\\
OSF deposit of the pre-registration: {{OSF_DEPOSIT}}\\[14pt]
{{SYNTHETIC_BANNER}}
\fbox{\parbox{0.8\textwidth}{\centering \textbf{DRAFT r2, internal draft, {{PAPER_DATE}}.} Not deposited, not submitted, not for circulation. Every number is read from the v1.21 output files and the check files written for this draft by \texttt{fill\_paper\_v1\_21.py}.}}

\end{center}
\end{titlepage}

# Abstract {-}

Presence records whether AI answers name a brand. Sentiment should record how the answers describe it. The first AIAS Sentiment score, the mean judged tone of a brand's mention windows, failed its separability gate against Presence at one of three waves ($\lvert\rho_w\rvert$ = {{V120_H2_T3}} at $t_3$, against a falsification line of 0.50). This study replaces it, once, with co-mention tone (TONE): for every pair of brands named in the same answer, the brand whose window the judge rated more warmly wins; a Bradley–Terry fit turns the head-to-heads of a category into one strength per brand. Comparing brands inside one answer holds fixed the answering model, the run, the question and the answer's register. The design is meant to let how often a brand is named change how many comparisons it has and leave their direction alone. The measure, the judges, the bands and the gate were locked before any answer of the test wave existed. On the {{T5_WINDOWS}} mention windows of the $t_5$ wave, judged by two models from different providers ({{RECORDS_T5}} stored judge records, recorded spend {{SPEND_T5}}), {{ABSTRACT_RESULT}} {{ABSTRACT_EXTRA}} {{ABSTRACT_LABEL}}

**Keywords:** AI availability; brand sentiment; large language models; LLM-as-judge; Bradley–Terry; pre-registration; separability

\clearpage

# 1. Why a redesign

The AIAS programme adds a component only when it moves independently of the components already in the score. The first Sentiment score (S) averaged a brand's judged unit scores over every answer that named it. Its test (v1.11, scored under the successor rule v1.20) gave within-category rank correlations with Presence of {{V120_H2_T1}}, {{V120_H2_T2}} and {{V120_H2_T3}} at three waves. The last of these crossed the falsification line of 0.50, so H2 was FALSIFIED. The pre-registration of this study (v1.21) keeps that line where it was.

S averages over answers, and that sampling frame lets naming frequency enter S by two routes that have nothing to do with description. All brands in one answer share its register: a warm "best of" answer describes every brand it names more warmly than a terse list does. And the answering models differ in how warmly they write, so a brand's mix of models follows how often each model names it. A third route is substance: models may describe the brands they name most as the best. That route is the question the gate asks, and no redesign should remove it.

TONE is designed to remove the first two routes. It compares brands only inside the same answer. A model that writes every window warmly gives warm scores to both members of every pair in that answer, so the direction of each comparison is unchanged. The judge task is unchanged: one window at a time, blind to the other brands, on v1.11's five-point anchored scale. The pairs are formed afterwards.

# 2. Method

## 2.1 The measure

For each answer with valid primary-judge (J1) judgements for at least two registry brands, every pair of those brands gives one comparison. The unit score is $u = 25\,(v + 2)$ for valence $v \in \{-2, \ldots, +2\}$; the brand with the higher $u$ wins, and equal scores give half a win to each. Comparisons are pooled over models, runs and questions of a category and wave. TONE is the Bradley–Terry log-strength from the estimator of v1.16 (one virtual comparison per brand against a reference of strength 0), imported unchanged. A brand is rated at a wave when at least six answers contribute a comparison for it and it lies in the largest connected component of its category's comparison graph.

## 2.2 Data

The confirmatory wave $t_5$ is v0.45's search-off category answers: three answering models, 30 questions (six per category) and three runs, 270 answers in five categories with 112 registry brands. A window is built for every brand that the certified mention record says an answer names, and every window is judged (no per-brand cap at $t_5$). The retest wave $t_4$ uses v1.15's stored judge replies, re-scored under the same reply rule at no cost. Presence ($P$) and Consistency ($C^*$) come from v0.45's scored unit table and are opened only after the judge stage is written and hashed.

## 2.3 Judges and the reply rule

The judges, prompt and call parameters are v1.11's, unchanged: J1 Claude Opus 5.5 and J2 GPT-6.1 Sol on their batch interfaces, no sampling parameter, the lowest effort setting, an output cap of 4,096 tokens. A reply counts when it holds exactly one complete JSON object that passes v1.11's checks (v1.20's rule). An invalid reply is retried twice; a window still without a valid reply is a judge failure, and the study halts before scoring if judge failures exceed 2% of a category's windows for either judge.

## 2.4 Hypotheses, gate and consequence

\begin{table}[htbp]
\centering
\small
\setstretch{1.15}
\caption{Pre-registered hypotheses (v1.21 §6). MARGINAL otherwise; UNDETERMINED with fewer than 20 units or three categories.}
\begin{tabular}{@{}>{\raggedright\arraybackslash}p{0.085\linewidth}>{\raggedright\arraybackslash}p{0.1\linewidth}>{\raggedright\arraybackslash}p{0.36\linewidth}>{\raggedright\arraybackslash}p{0.19\linewidth}>{\raggedright\arraybackslash}p{0.19\linewidth}@{}}
\toprule
 & Tier & Statistic & CONFIRMED iff & FALSIFIED iff \\
\midrule
H1\_t5 & Primary & Ordinal $\alpha$ J1 vs J2 on windows; $\rho_w$(TONE$_{J1}$, TONE$_{J2}$) & $\alpha \ge 0.667$ and $\rho \ge 0.80$ & $\alpha < 0.50$ or $\rho < 0.60$ \\
H2\_t5 & Primary & $\lvert\rho_w$(TONE, $P$)$\rvert$ at $t_5$ & $\le 0.30$ & $\ge 0.50$ \\
H3\_t5 & Primary & $\lvert\rho_w$(TONE, $C^*$)$\rvert$ at $t_5$ & $\le 0.30$ & $\ge 0.50$ \\
H4 & Primary & $\rho_w$(TONE$_{t_4}$, TONE$_{t_5}$), permutation and within-answer shuffle nulls & $\rho \ge 0.50$, both $p < .05$ & $\rho < 0.30$ or a $p \ge .05$ \\
H5\_t4 & Secondary & $\lvert\rho_w$(TONE, $P$)$\rvert$ at $t_4$ (downgrade only) & $\le 0.30$ & $\ge 0.50$ \\
H6\_t5 & Secondary & $\lvert\rho_w$(TONE, $n_{\text{named}}$)$\rvert$ & $\le 0.30$ & $\ge 0.50$ \\
H7\_t5 & Secondary & Self-preference $\Delta$ of J1 & $\lvert\Delta\rvert \le 5$ & $\lvert\Delta\rvert \ge 10$ \\
\bottomrule
\end{tabular}
\end{table}

The gate is FAIL if any of H1_t5, H2_t5, H3_t5 or H4 is FALSIFIED; UNDETERMINED if any of them is UNDETERMINED; PASS if all four are CONFIRMED and H5_t4 is not FALSIFIED; MARGINAL otherwise. A noise guard reports H2_t5, H3_t5 and H5_t4 as UNDETERMINED if H1_t5 or H4 is FALSIFIED. This is the last Sentiment redesign: a gate other than PASS reports Sentiment as not separable from Presence, with no further redesign, and no sensitivity or secondary result can change the gate.

# 3. The judge run

{{JUDGE_RUN_TEXT}}

Table: Judge outcomes at $t_5$ under the reply rule (frozen judge record).

| Judge, pass | Valid | Judge failures | Other |
|:------------|------:|---------------:|------:|
{{OUTCOME_ROWS}}

# 4. Results

## 4.1 Judge agreement and the gate

{{RESULTS_TEXT}}

![Window counts by the two judges' valence at $t_5$; the diagonal is exact agreement. Source: `stage_j_v1_21.json`, `H1_t5_Judge_Agreement`.](figs/chart_01_judge_confusion.pdf){#fig:confusion width=78%}

Table: Pre-registered rows at $t_5$ (and $t_4$ for H5_t4). $\rho_w$ is the pooled within-category Spearman correlation; brackets give the 95% bootstrap interval, which never enters a verdict.

| Row | Statistic | $n$ | Verdict |
|:----|:----------------------------------|----:|:-------------|
{{HYP_ROWS}}

**Gate: {{GATE}}.** The consequence, as the locked scorer writes it: "{{CONSEQUENCE_TEXT}}"

{{GATE_TEXT}}

![Within-category rank correlations of TONE and of the secondary measures with Presence ($P$) and Consistency ($C^*$), with 95% bootstrap intervals and the pre-registered bands. Source: `v1_21_verdicts.json`.](figs/chart_02_separability.pdf){#fig:sep width=96%}

{{H6_TEXT}}

{{H7_TEXT}}

{{RSTAR_TEXT}}

\needspace{8\baselineskip}

## 4.2 Secondary measures, checks and sensitivities

Table: Secondary measures (no gate role; v1.21 §3.4).

| Measure | H2_t5 $\lvert\rho_w\rvert$ with $P$ | H3_t5 $\lvert\rho_w\rvert$ with $C^*$ | H4 retest $\rho_w$ |
|:--------|------:|------:|------:|
{{SEC_ROWS}}

{{CHECKS_TEXT}}

{{SENS_TEXT}}

Table: H2_t5 and the gate under each pre-registered sensitivity (v1.21 §10). Reported only; no sensitivity changes a verdict or the gate.

| Sensitivity | $\rho_w$(TONE, $P$) at $t_5$ [95% interval] | $n$ | H2_t5 reads | Gate reads |
|:------------|:----------------------|----:|:-----------|:-----------|
{{SENS_ROWS}}

![The gate statistic under the primary analysis and each sensitivity, with 95% bootstrap intervals and the bands. Source: `v1_21_verdicts.json`, `sensitivities`.](figs/chart_03_sensitivities.pdf){#fig:sens width=96%}

## 4.3 Predictions stated before any TONE value existed

{{PRED_TEXT}}

## 4.4 Exploratory: TONE on the legacy waves (RQ3)

{{EXPL_TEXT}}

Table: Exploratory (v1.21 §10, RQ3): described, never tested, never used to choose between measures. $\rho_w$ with Presence and Consistency on v1.11's judgements of the legacy waves, beside v1.20's S.

| Wave | Rated | TONE with $P$ | TONE with $C^*$ | CONTRAST with $P$ | v1.20 S with $P$ |
|:-----|------:|------:|------:|------:|------:|
{{EXPL_ROWS}}

![Rank correlation with Presence by wave for TONE and for the first Sentiment score. Waves $t_1$ to $t_3$ are exploratory; $t_5$ is the confirmatory wave (TONE) and the re-measured S_ref. Source: `exploratory_t1_t3_v1_21.json`, `v1_21_verdicts.json`.](figs/chart_04_waves.pdf){#fig:waves width=96%}

# 5. Human labels and consequences for the programme

{{PAPER_B_TEXT}}

{{CONSEQ_TEXT}}

# 6. Deviations

\sloppy

{{DEV_TEXT}}

\fussy

# 7. Limitations

{{LIMIT_GATE}} The measure was chosen after its predecessor failed, though it was fixed before any value of it existed on any wave. There is one confirmatory wave on one panel of three answering models. TONE uses only answers that name at least two brands, so brands named mostly alone are rated less often. Ties are common on a five-point scale ({{TIED_SHARE}} of $t_5$ pairs), which lowers resolution. The score is AI-judged, and every judge provider also supplied an answering model (H7_t5). TONE measures how a brand is described relative to the brands named beside it in AI answers. It says nothing direct about consumer sentiment.

# Data and code availability {-}

\sloppy

{{DATA_TEXT}}

\fussy

# Declarations {-}

**Conflict of interest.** {{COI_TEXT}}

{{AGENCY_TEXT}}

**Funding.** Self-funded.

**Ethics.** Not applicable: no human subjects (AI answers judged by AI models).

# Use of AI tools {-}

{{AI_USE_TEXT}}
