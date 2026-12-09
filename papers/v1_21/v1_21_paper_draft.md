---
title: "Co-Mention Tone: a Redesigned Sentiment Measure for AI Answers about Brands"
subtitle: "AIAS™ Methodology v1.21, confirmed blind on the t5 wave"
date: "9 December 2026"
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

Pre-registration: \texttt{v1.21-prereg-r1} (commit \texttt{2b39fc558597}, locked 24 November 2026)\\
OSF deposit of the pre-registration: https://osf.io/ec6wh/\\[14pt]

\fbox{\parbox{0.8\textwidth}{\centering \textbf{DRAFT r2, internal draft, 9 December 2026.} Not deposited, not submitted, not for circulation. Every number is read from the v1.21 output files and the check files written for this draft by \texttt{fill\_paper\_v1\_21.py}.}}

\end{center}
\end{titlepage}

# Abstract {-}

Presence records whether AI answers name a brand. Sentiment should record how the answers describe it. The first AIAS Sentiment score, the mean judged tone of a brand's mention windows, failed its separability gate against Presence at one of three waves ($\lvert\rho_w\rvert$ = 0.501 at $t_3$, against a falsification line of 0.50). This study replaces it, once, with co-mention tone (TONE): for every pair of brands named in the same answer, the brand whose window the judge rated more warmly wins; a Bradley–Terry fit turns the head-to-heads of a category into one strength per brand. Comparing brands inside one answer holds fixed the answering model, the run, the question and the answer's register. The design is meant to let how often a brand is named change how many comparisons it has and leave their direction alone. The measure, the judges, the bands and the gate were locked before any answer of the test wave existed. On the 1,627 mention windows of the $t_5$ wave, judged by two models from different providers (3,416 stored judge records, recorded spend US\$7.48), the judges agreed (H1_t5: CONFIRMED); TONE's within-category correlation with Presence was 0.382 (H2_t5: MARGINAL), with Consistency 0.051 (H3_t5: CONFIRMED), and its brand order from $t_4$ to $t_5$ gave H4: CONFIRMED. The gate is MARGINAL: Sentiment is reported as not separable from Presence and is not a separate AIAS component. This was the last Sentiment redesign. On the same wave the first score, re-measured, correlated with Presence at 0.288, lower than TONE; it has no gate role. Sentiment remains AI-judged: the human-label studies were closed with this result.

**Keywords:** AI availability; brand sentiment; large language models; LLM-as-judge; Bradley–Terry; pre-registration; separability

\clearpage

# 1. Why a redesign

The AIAS programme adds a component only when it moves independently of the components already in the score. The first Sentiment score (S) averaged a brand's judged unit scores over every answer that named it. Its test (v1.11, scored under the successor rule v1.20) gave within-category rank correlations with Presence of 0.477, 0.448 and 0.501 at three waves. The last of these crossed the falsification line of 0.50, so H2 was FALSIFIED. The pre-registration of this study (v1.21) keeps that line where it was.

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

U0 built 1,627 windows from the certified mention record. The judge run sent 3,416 planned calls (every window to J1 and J2, plus the 5% self-consistency repeat) in batches; no call needed a retry and no batch item came back errored, for 3,416 stored records and a recorded spend of US\$7.48 against the US\$100 cap. Replies by served model: claude-opus-5-5 1,708, gpt-6.1-sol 1,708. The share of judge failures stayed at or below 2% in every category for both judges (largest share 0.000). Self-consistency on the repeat sample: exact agreement 0.975 for J1 ($n$ = 81) and 0.988 for J2 ($n$ = 81). 257 answers had valid J1 judgements for at least two brands and gave 4,818 comparisons; 72 of 85 brands were rated on TONE.

Table: Judge outcomes at $t_5$ under the reply rule (frozen judge record).

| Judge, pass | Valid | Judge failures | Other |
|:------------|------:|---------------:|------:|
| J1 main | 1,627 | 0 | 0 |
| J1 repeat | 81 | 0 | 0 |
| J2 main | 1,627 | 0 | 0 |
| J2 repeat | 81 | 0 | 0 |

# 4. Results

## 4.1 Judge agreement and the gate

The two judges agreed at ordinal $\alpha$ = 0.865 over 1,627 windows, and the brand order of TONE under J1 and J2 correlated at $\rho_w$ = 0.889 (H1_t5: CONFIRMED). Within category, TONE correlated with Presence at $\rho_w$ = 0.382 (H2_t5: MARGINAL) and with Consistency at 0.051 (H3_t5: CONFIRMED). The retest correlation of the brand order from $t_4$ to $t_5$ was $\rho_w$ = 0.781, against a within-answer shuffle null whose mean was -0.001 (H4: CONFIRMED).

![Window counts by the two judges' valence at $t_5$; the diagonal is exact agreement. Source: `stage_j_v1_21.json`, `H1_t5_Judge_Agreement`.](figs/chart_01_judge_confusion.pdf){#fig:confusion width=78%}

Table: Pre-registered rows at $t_5$ (and $t_4$ for H5_t4). $\rho_w$ is the pooled within-category Spearman correlation; brackets give the 95% bootstrap interval, which never enters a verdict.

| Row | Statistic | $n$ | Verdict |
|:----|:----------------------------------|----:|:-------------|
| H1_t5 | $\alpha$ = 0.865 (1,627 windows); brand $\rho_w$ = 0.889 [0.753, 0.939] | 72 | CONFIRMED |
| H2_t5 | $\lvert\rho_w\rvert$ with $P$ = 0.382; $\rho_w$ = 0.382 [0.163, 0.552] | 72 | MARGINAL |
| H3_t5 | $\lvert\rho_w\rvert$ with $C^*$ = 0.051; $\rho_w$ = 0.051 [-0.191, 0.297] | 71 | CONFIRMED |
| H4 | $\rho_w$ = 0.781 [0.584, 0.878]; $p_{perm}$ < 0.001, $p_{shuffle}$ < 0.001 | 66 | CONFIRMED |
| H5_t4 | $\lvert\rho_w\rvert$ with $P$ at $t_4$ = 0.103 [-0.166, 0.337] | 70 | CONFIRMED |
| H6_t5 | $\lvert\rho_w\rvert$ with $n_{named}$ = 0.382 [0.163, 0.552] | 72 | MARGINAL |
| H7_t5 | $\Delta$ = 1.356 points | 1,626 | CONFIRMED |

**Gate: MARGINAL.** The consequence, as the locked scorer writes it: "NOT PASS: Sentiment is reported as not separable from Presence and not as a separate AIAS component. There is no further Sentiment redesign."

The gate reads MARGINAL because one primary row, H2_t5, lies between its lines: $\lvert\rho_w\rvert$ = 0.382, above the CONFIRMED line of 0.30 and below the FALSIFIED line of 0.50, with a 95% interval of [0.163, 0.552] that reaches into both bands. The other primary rows were H1_t5 CONFIRMED, H3_t5 CONFIRMED and H4 CONFIRMED; the downgrade-only row H5_t4 was CONFIRMED, and the noise guard did not apply. Under the locked rule (v1.21 §8), MARGINAL is not a pass. This failure of the gate is the study's main result and is reported with the prominence a pass would have had.

![Within-category rank correlations of TONE and of the secondary measures with Presence ($P$) and Consistency ($C^*$), with 95% bootstrap intervals and the pre-registered bands. Source: `v1_21_verdicts.json`.](figs/chart_02_separability.pdf){#fig:sep width=96%}

H6_t5 (TONE against naming frequency) returned 0.382 on 72 units, the same value as H2_t5 to every stored digit. This is not a copying error. On the 72 rated units, the within-category ranks of $n_{named}$ and of $P$ are identical in all 5 categories (a descriptive check written for this draft, `papers/v1_21/check_h6_ranks_v1_21.py`, output `h6_rank_identity_v1_21.json`), so the two rank correlations coincide. On these units Presence at $t_5$ orders brands exactly as the count of answers naming them does, and H6_t5 carries no information beyond H2_t5. The positive control MQ6 (this paper, §4.2), computed on all brands with $P$ rather than on rated units only, is just below 1 for the same reason.

**Window count of H7_t5.** H7_t5 counts 1,626 windows (577 in answers by J1's provider, 1,049 in others), 1 fewer than the 1,627 judged. The locked rule counts only windows with valid J1 and J2 outputs that both refer to the brand (v1.11's H9, applied by `score_v1_21.h7_t5`). The window left out: Ford (v0.22, answer by gemini-4-argon): J1 refers_to_brand = false, J2 refers_to_brand = false. Its text describes Cadillac's founding "from the remnants of the Henry Ford Company", so both judges read it as not about Ford. A check written for this draft (`check_h7_count_v1_21.py`, output `h7_window_count_v1_21.json`) applies the same filter to the Stage J unit outcomes and reproduces the count of 1,626. There is no duplicate and no missing judge record. The verdict is unchanged.

**TONE beside Ranking (descriptive).** The pre-registration lists $\rho_w$(TONE, $R^*$) at $t_5$, with $R^*$ v1.14's modal position, as a descriptive with no gate role (v1.21 §4.3, §10). Stage C ran without v1.14 Stage 2's $t_5$ rank table, so the scorer did not compute it. The table exists (branch `v1.14-stage2`, commit `c3b73d13`, `rank_table_t5_v1_14.csv`, SHA-256 `64e4509e937b`, equal to the hash Stage 2 recorded). For this draft $R^*$ was rebuilt from it with v1.14's own rule (lead-item rule, search off, the three retest models, rating floor of six rankable mentions): 73 units were rated. The locked scorer's `sep` then gave $\rho_w$ = 0.468 [0.227, 0.639] on 72 units with both values (`r_star_descriptive_v1_21.py`, output `r_star_descriptive_v1_21.json`). As a check, the rebuilt $R^*$ reproduces the 67 units that Stage 2's retest used, category by category. Ranking is already reported as part of Presence (v1.16), so this value describes how the three measures overlap. It is not a test.

\needspace{8\baselineskip}

## 4.2 Secondary measures, checks and sensitivities

Table: Secondary measures (no gate role; v1.21 §3.4).

| Measure | H2_t5 $\lvert\rho_w\rvert$ with $P$ | H3_t5 $\lvert\rho_w\rvert$ with $C^*$ | H4 retest $\rho_w$ |
|:--------|------:|------:|------:|
| CONTRAST (plain within-answer contrast) | 0.296 | 0.148 | 0.783 |
| S_ref (v1.11's S, the failed measure) | 0.288 | 0.092 | 0.891 |
| S_cat (S_ref centred on its category) | 0.288 | 0.092 | 0.891 |
| S_res (out-of-sample residual on $P$) | 0.305 | 0.179 | not defined |
| TONE_NV (evaluative pairs only) | 0.333 | 0.061 | 0.873 |

**Checks.** The positive control shows the gate can see overlap: naming frequency correlated with Presence at $\rho_w$ = 0.998 (MQ6). The mean retest correlation under the within-answer shuffle was -0.001, against a flag at 0.20 (MQ7: not flagged). Units at the rating floor outside the main comparison component: 0 at $t_5$ and 0 at $t_4$ (MQ9). S_cat reproduced S_ref's correlations exactly (identity check: passed). At the realised $n$ of 72 rated units, the probability of observing $\lvert\hat\rho\rvert \le 0.30$ is 0.99 at 0.00, 0.96 at 0.10, 0.90 at 0.15, 0.81 at 0.20, 0.67 at 0.25, 0.50 at 0.30 (true $\rho$). The failed measure, re-measured on the new wave, gave $\rho_w$(S_ref, $P$) = 0.288 at $t_5$, beside v1.20's t1 0.477, t2 0.448, t3 0.501.

**Sensitivities.** Of 10 pre-registered sensitivities, these read differently: under S_floor_10, H2_t5 reads CONFIRMED (MARGINAL in the primary); under S_floor_10, GATE reads PASS (MARGINAL in the primary). A sensitivity never changes a verdict or the gate (v1.21 §10). Denon is not among the brands named at $t_5$, so SD equals the primary analysis by construction.

Table: H2_t5 and the gate under each pre-registered sensitivity (v1.21 §10). Reported only; no sensitivity changes a verdict or the gate.

| Sensitivity | $\rho_w$(TONE, $P$) at $t_5$ [95% interval] | $n$ | H2_t5 reads | Gate reads |
|:------------|:----------------------|----:|:-----------|:-----------|
| SD without Denon | 0.382 [0.163, 0.552] | 72 | MARGINAL | MARGINAL |
| S-COI without Denon and five agency brands | 0.352 [0.107, 0.540] | 67 | MARGINAL | MARGINAL |
| SU uncentred ranks | 0.416 [0.210, 0.577] | 72 | MARGINAL | MARGINAL |
| S w pair weight 1 over k minus 1 | 0.337 [0.119, 0.511] | 72 | MARGINAL | MARGINAL |
| S prior lambda 0.1 | 0.382 [0.163, 0.552] | 72 | MARGINAL | MARGINAL |
| S prior lambda 10 | 0.370 [0.153, 0.539] | 72 | MARGINAL | MARGINAL |
| S floor 3 | 0.360 [0.125, 0.547] | 78 | MARGINAL | MARGINAL |
| S floor 10 | 0.235 [-0.042, 0.482] | 55 | CONFIRMED | PASS |
| TONE J2 | 0.329 [0.114, 0.495] | 72 | MARGINAL | MARGINAL |
| S-ATT v1 11 first attempt rule | 0.382 [0.163, 0.552] | 72 | MARGINAL | MARGINAL |

![The gate statistic under the primary analysis and each sensitivity, with 95% bootstrap intervals and the bands. Source: `v1_21_verdicts.json`, `sensitivities`.](figs/chart_03_sensitivities.pdf){#fig:sens width=96%}

## 4.3 Predictions stated before any TONE value existed

The pre-registration (v1.21 §14) stated four predictions before any TONE value existed. **P1**, that TONE correlates positively with Presence but less than S_ref does, was not borne out: TONE's $\rho_w$ was 0.382 and S_ref's 0.288. **P2**, that H4's retest is lower than S's archived $t_1 \rightarrow t_2$ value (0.7345, v1.20, as the pre-registration quotes it), was not borne out: TONE's retest was 0.781. **P3**, H3_t5 CONFIRMED, held. **P4**, that S_ref's H2_t5 lies in the same region as v1.20's H2 values (0.448 to 0.501), was not borne out: S_ref gave 0.288, inside the CONFIRMED band.

Taken together, on the confirmatory wave the redesign did not lower the overlap with Presence below that of the measure it replaced: the failed measure, re-measured on $t_5$, fell inside the CONFIRMED band while TONE did not. S_ref has no gate role (v1.21 §3.4), the consequence clause bars any secondary result from turning the verdict into a pass (v1.21 §8), and one wave cannot say whether S_ref's lower value at $t_5$ is a change in the answers or sampling variation; its earlier values at $t_1$ to $t_3$ were all above 0.30.

## 4.4 Exploratory: TONE on the legacy waves (RQ3)

After Stage C, TONE and CONTRAST were computed once on v1.11's judgements of the legacy waves (v1.21 §10). These waves produced the failed test and were seen in aggregate before the design, so the values are a description only. TONE's $\rho_w$ with Presence was 0.471, 0.319 and 0.365 at $t_1$, $t_2$ and $t_3$, beside S's 0.477, 0.448 and 0.501: lower than S at 3 of 3 waves and above 0.30 at 3 of 3. With Consistency its largest absolute value was 0.136. The eight early categories (E block, no $P$ or $C^*$) have TONE values for 135 rated brands, described in the output file only.

Table: Exploratory (v1.21 §10, RQ3): described, never tested, never used to choose between measures. $\rho_w$ with Presence and Consistency on v1.11's judgements of the legacy waves, beside v1.20's S.

| Wave | Rated | TONE with $P$ | TONE with $C^*$ | CONTRAST with $P$ | v1.20 S with $P$ |
|:-----|------:|------:|------:|------:|------:|
| t1 | 55 | 0.471 | -0.136 | 0.400 | 0.477 |
| t2 | 54 | 0.319 | -0.008 | 0.331 | 0.448 |
| t3 | 54 | 0.365 | 0.005 | 0.358 | 0.501 |

![Rank correlation with Presence by wave for TONE and for the first Sentiment score. Waves $t_1$ to $t_3$ are exploratory; $t_5$ is the confirmatory wave (TONE) and the re-measured S_ref. Source: `exploratory_t1_t3_v1_21.json`, `v1_21_verdicts.json`.](figs/chart_04_waves.pdf){#fig:waves width=96%}

# 5. Human labels and consequences for the programme

Paper B was to compare the judges with students' human labels under its own pre-registration (tag `v1.11-paperB-prereg-r1`, locked 11 November 2026: "AIAS v1.11 — Sentiment, Paper B: human-label validation of the AI sentiment judge"). Its scope is that of study #18 of the programme's study list, validation against human-labeled answers. No label was read for this paper. On 8 December 2026, after this gate, the remaining Sentiment Paper B studies were closed: #18 to #20 (validation against human-labeled answers, agreement between classifiers, stability across model versions) closed with this result, and #21 to #23 (sensitivity to sentiment priming, the valence signature of phantom brands, an identity-load moderator) closed without ever being locked or run. All six are kept as records. Study #24, the sentiment typology (v1.33), was NOT RUN under its own locked rule because this gate was MARGINAL (v1.33 §4.4; next paragraph). Sentiment results (v1.20, v1.21) therefore remain AI-judged descriptions, with no human-label validation planned.

**Dependent study.** The typology study v1.33 (tag `v1.33-prereg-r1`), which builds on TONE, recorded its verdict as NOT RUN with the reason "v1.21 GATE = MARGINAL; no recorded decision to run" (`v133_verdicts.json`, SHA-256 `20c636849a67`, branch `sentiment-typology-prereg`). Its inputs record this study's verdict file by SHA-256 (`33966ea66b03`).

# 6. Deviations

\sloppy

**Before the lock (ex ante).** DEVIATIONS Entry 0 records what was read before the drafts and the conflict-of-interest handling. Entry 1 records the lock (Tuesday 24 November 2026, 10:00 pm CT): the author approved locking on draft r3 that evening instead of at the scheduled time the next morning, waiving the remaining part of the 24-hour wait; the lock still preceded the first $t_5$ call.

**After the lock, before any data (ex ante).** Entry 2 (Monday 30 November 2026) records two scripts written after the lock as new files: the $t_5$ unit builder (U0) and the $t_5$ judge run. Neither changes a locked file or rule; the lock manifest checked 32 of 32 files unchanged before they ran.

**No other entry.** The deviations record holds Entries 0, 1, 2 and 3 (`anchor/DEVIATIONS.md` and `postlock/DEVIATIONS_continued_v1_21.md`). Entries 0 to 2 are on OSF, as checked 9 December 2026. Entry 3 goes to OSF with this paper's deposit.

**Reply rule.** The extraction rule was v1.20's, declared in advance (v1.21 §5). Under v1.11's stricter rule alone, 111 replies would be unjudged (102 of them J1 main-pass replies; frozen judge record, `outcomes_v1_11_rule`). Sensitivity S-ATT (the alternative attempt rule of v1.21 §10; key `S-ATT_v1_11_first_attempt_rule`) uses v1.11's judgement where it gives one and falls back to v1.20's rule otherwise. So it judges those replies too, and no analysis drops them. Under S-ATT, H2_t5 = 0.382.

**A pre-registered descriptive computed after Stage C (ex post).** The scorer recorded "v1.14 Stage 2's t5 rank table not supplied" for $\rho_w$(TONE, $R^*$), although the table existed (v1.14 Stage 2 wrote it on 2026-12-03). This paper computes it outside the locked scorer's run ($\rho_w$ = 0.468, this paper, §4.1). No verdict file was changed and the value has no gate role. The computation is recorded as DEVIATIONS Entry 3 (post-lock, descriptive).

\fussy

# 7. Limitations

The gate statistic sits between its two lines, and its 95% interval [0.163, 0.552] reaches into both bands: the data neither show TONE to be separable from Presence nor show it to be part of Presence, and the locked rule reads that region as not passing. The measure was chosen after its predecessor failed, though it was fixed before any value of it existed on any wave. There is one confirmatory wave on one panel of three answering models. TONE uses only answers that name at least two brands, so brands named mostly alone are rated less often. Ties are common on a five-point scale (58% of $t_5$ pairs), which lowers resolution. The score is AI-judged, and every judge provider also supplied an answering model (H7_t5). TONE measures how a brand is described relative to the brands named beside it in AI answers. It says nothing direct about consumer sentiment.

# Data and code availability {-}

\sloppy

OSF project https://osf.io/ec6wh/, storage folder `methodology/v1_21/` (85 files): `anchor/` (2), `data/` (5), `dryrun/` (31), `judge_tests/` (1), `outputs/` (7), `postlock/` (1), `prereg/` (8), `scripts/` (3), `tests/` (26), `u0_tests/` (1). The `outputs/` folder holds `judge_outputs_frozen_v1_21.json`, `stage_j_v1_21.json`, `unit_outcomes_t4_v1_21.csv`, `unit_outcomes_t5_v1_21.csv`, `exploratory_t1_t3_v1_21.json`, `v1_21_verdicts.json`, `values_v1_21.json`. The dependent study's records are in `methodology/v1_33/` (28 files): `anchor/` (2), `outputs/` (1), `postlock/` (4), `prereg/` (14), `scripts/` (7). As of the check on 9 December 2026, before DEVIATIONS Entry 3 was written, the SHA-256 of every deposited file, as OSF reports it, equalled that of the same file in git (113 of 113; `papers/v1_21/osf_check_v1_21.py`). In git: the pre-registration, scorer, tests, dry run and anchor record at tag `v1.21-prereg-r1`; the unit table, judge record, Stage J, Stage C and exploratory outputs on branch `v1.21-u0`, commit `7b5855c7`; the paper source, filler, charts and the checks written for this draft on branch `v1.21-paper`, folder `papers/v1_21/` (not deposited).

\fussy

# Declarations {-}

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance, at Samsung Electronics America. This study re-analyses answers collected against brand registries fixed in earlier phases; it performs no new brand selection, and each registry carries its source phase's conflict-of-interest handling forward unchanged (the source records are quoted verbatim in DEVIATIONS Entry 0). Two items of record apply. In the automotive registry (v0.22), Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands (Harman International: audio systems; Samsung SDI: battery cells; Samsung Display: infotainment), characterized in the source phase as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B). In the audiophile-headphones registry (v0.19), AKG was substituted with Denon before the v0.19 pre-registration lock because AKG's parent, Harman International, is a Samsung subsidiary (v0.19 PRE_REGISTRATION §2.3; v0.19 paper, DEVIATIONS Entry 1). Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. Every gate statistic is therefore also reported without Denon (sensitivity SD, §5.1 (v1.11)). A string screen of all thirteen registries on 2026-11-10, for Samsung, Harman and the Harman and Sound United brand names listed in DEVIATIONS Entry 0, matched Denon (v0.19) only. Valence judging adds no brand choice and is fully automated against the locked registries and units, and the pre-registration was locked and deposited before any judge call. Samsung Electronics had no role in the design, conduct, analysis or reporting of this work.

Cheil Worldwide, a marketing company of the Samsung group in which Samsung Electronics holds 28.43%, or its agency Iris has done advertising, public-relations or search-marketing work for five registry brands: Chevrolet (for GM Korea, 2017), BMW (UK consumer public relations, 2018), Bentley (experiential agency of record in the Americas from 2021), Jack Daniel's (UK digital agency from 2022, since replaced) and Eucerin (search marketing for Beiersdorf from 2024). (Conflict-of-interest screen of v0.62, DEVIATIONS Entry 0, Part F.) As Denon, these five brands stay in every analysis, and every test is also reported without them and Denon (sensitivity S-COI).

**Funding.** Self-funded.

**Ethics.** Not applicable: no human subjects (AI answers judged by AI models).

# Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.
