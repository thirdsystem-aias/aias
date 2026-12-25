---
title: "Supplement to: Do Brand Scores Change When AI Models Are Replaced?"
subtitle: "Supplement to: Do Brand Scores Change When AI Models Are Replaced?"
date: "25 December 2026"
mainfont: "Carlito"
fontsize: 11pt
geometry: [letterpaper, margin=1in]
header-includes: |
 \usepackage{setspace}
 \usepackage{graphicx}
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
 \usepackage{longtable}
 \renewcommand{\textfraction}{0.07}
 \renewcommand{\floatpagefraction}{0.8}
 \makeatletter\setlength{\@fptop}{0pt}\setlength{\@fpsep}{14pt}\makeatother
---

\renewcommand{\thetable}{S\arabic{table}}\renewcommand{\thefigure}{S\arabic{figure}}\setstretch{1.15}

\begin{center}{\Large \textbf{Supplement}\par}\vspace{4pt}{\large Do Brand Scores Change When AI Models Are Replaced?\par}\vspace{8pt}Pablo Ulpiano González Castro\\[4pt]Working paper, 25 December 2026.\end{center}

# S1. Simulated worlds {-}

Table: What H1 says in simulated worlds (400 each). The small-change outcome came out in 1% of worlds or fewer and is not shown.

| Simulated world | Drop | Confirmed | Undetermined | Falsified |
|:-------------------------------------------------|---:|---:|---:|---:|
| Nothing changes | 0.00 | 1% | 13% | 86% |
| Nine brands in ten keep their pattern | 0.04 | 7% | 47% | 46% |
| Three brands in four keep it | 0.12 | 34% | 56% | 10% |
| Half of the brands keep it | 0.27 | 84% | 16% | 0% |
| All of the change seen in the archive comes from the models | 0.41 | 100% | 0% | 0% |
| No brand keeps its pattern | 0.65 | 100% | 0% | 0% |
| Same questions and naming rates, names of the models dealt again | 0.30 | 98% | 2% | 0% |
| Same pattern, but older answers nearly fixed and newest ones noisy | 0.05 | 8% | 84% | 8% |

On kappa, the test confirms in 80% of worlds where three brands in four keep their pattern. In the world where the names of the models are dealt again, H1 is confirmed on the score in 98% and on kappa in none. A confirmed H1 therefore does not need any change in which questions bring up a brand or how often.

# S2. Parts of the data {-}

Table: The drop on the score on parts of the data. Brackets hold 95% intervals. Only the first row carries a verdict. "Post hoc" marks runs made after the result, without brands whose ties were found then (`DEVIATIONS.md`, Entry 5).

| Part of the data | Brands | Repeat | Across | Drop |
|:---------------------------------------------------|---:|---:|---:|:-----------------------------|
| The test | 51 | 0.78 | 0.35 | 0.43 (0.19 to 0.68) |
| Without six brands with an ownership or agency tie, as registered | 47 | 0.76 | 0.35 | 0.41 (0.18 to 0.66) |
| Without four more brands with an agency tie (post hoc) | 47 | 0.78 | 0.33 | 0.45 (0.20 to 0.72) |
| Without all ten (post hoc) | 43 | 0.76 | 0.33 | 0.42 (0.18 to 0.68) |
| Without every brand with a tie declared before the answers | 32 | 0.78 | 0.36 | 0.42 (0.19 to 0.62) |
| Without every brand marked in the Appendix (post hoc) | 30 | 0.76 | 0.30 | 0.45 (0.20 to 0.65) |
| Without Anthropic's two models | 47 | 0.67 | 0.28 | 0.40 (0.17 to 0.63) |
| Without OpenAI's two models | 52 | 0.57 | 0.15 | 0.42 (0.21 to 0.61) |
| Without Google's two models | 51 | 0.76 | 0.26 | 0.50 (0.26 to 0.74) |
| Without headphones | 43 | 0.77 | 0.32 | 0.45 (0.21 to 0.73) |
| Without skincare | 41 | 0.78 | 0.39 | 0.39 (0.15 to 0.69) |
| Without cosmetics | 39 | 0.77 | 0.30 | 0.47 (0.19 to 0.79) |
| Without cars | 37 | 0.79 | 0.36 | 0.43 (0.17 to 0.73) |
| Without premium spirits | 44 | 0.78 | 0.38 | 0.40 (0.16 to 0.66) |
| With GPT-4o mini in OpenAI's older seat | 51 | 0.75 | 0.33 | 0.42 (0.23 to 0.62) |
| Floor of nine mentions | 44 | 0.80 | 0.41 | 0.39 (0.14 to 0.68) |
| Published coding | 50 | 0.76 | 0.38 | 0.38 (0.16 to 0.62) |

In the rows without one vendor's models, each round has two models and a brand needs four mentions of 36.

![The drop on the score on parts of the data. Lines are 95% intervals. The dashed line marks 0.10. Only the first row is a test. The three post hoc rows of Table S2 are not drawn.](../../reports/figs/v68/chart_03_parts.pdf){#fig:parts width=100%}

# S3. Four measures on one set of brands {-}

Table: Four measures on one set of brands. The last column is the rank correlation of each measure with the inclusion rate, from the lowest to the highest round. No row carries a verdict.

| Measure | Drop | With inclusion |
|:------------------------------|:-----------------------------|:-----------------------------|
| Score | 0.44 (0.20 to 0.71) | −0.19 to 0.19 |
| Ratio | 0.44 (0.20 to 0.71) | −0.19 to 0.19 |
| Kappa | 0.25 (0.12 to 0.39) | −0.32 to 0.00 |
| AC1 | 0.25 (0.10 to 0.42) | −0.25 to 0.05 |

# S4. Only the first names of each answer {-}

Table: The drop on the score when only the first names of each answer count, and with every name counted on the same brands (post hoc). Brackets hold 95% intervals.

| Names counted | Brands | Drop, first names | Drop, every name |
|:-------------|---:|:-----------------------|:-----------------------|
| First 3 | 27 | 0.32 (0.09 to 0.51) | 0.18 (0.04 to 0.41) |
| First 4 | 35 | 0.33 (0.09 to 0.56) | 0.23 (0.06 to 0.43) |
| First 5 | 40 | 0.20 (0.05 to 0.34) | 0.29 (0.11 to 0.54) |
| First 6 | 46 | 0.21 (0.09 to 0.33) | 0.33 (0.15 to 0.53) |
| First 7 | 48 | 0.34 (0.15 to 0.51) | 0.41 (0.18 to 0.68) |
| First 8 | 50 | 0.36 (0.14 to 0.62) | 0.43 (0.20 to 0.70) |

# S5. One model changed at a time {-}

The paper gives these figures on one common set of brands. Here each row uses every brand with a score in every round of its two sets.

Table: One change at a time to the older set, each on its own brands (post hoc). Pairs of the same round are left out.

| One change | Brands | Repeat | Across | Drop |
|:-------------------------------|---:|---:|---:|:-----------------------|
| GPT-4o mini for GPT-4o | 55 | 0.71 | 0.59 | 0.12 (0.03 to 0.24) |
| Anthropic's newest model | 58 | 0.73 | 0.59 | 0.14 (0.06 to 0.26) |
| Google's newest model | 57 | 0.75 | 0.63 | 0.12 (0.03 to 0.23) |
| OpenAI's newest model | 56 | 0.68 | 0.40 | 0.28 (0.11 to 0.46) |
| All three newest models | 51 | 0.78 | 0.35 | 0.43 (0.20 to 0.69) |

On the common set of 50 brands, the drop less that of the change to GPT-4o mini is 0.00 (−0.17 to 0.17) for Anthropic's newest model, −0.02 (−0.17 to 0.12) for Google's, 0.14 (−0.02 to 0.31) for OpenAI's and 0.29 (0.06 to 0.53) for all three.

# S6. Details that left the text {-}

- The first request left at 14:26 and the last answer came at 17:26 (UTC). One request of the third round timed out and was sent again at the end. Requests had to leave within 72 hours of the first.
- An empty answer was to be asked for once more and then counted as missing, and a question that one model left unanswered in a run was to be dropped from that run for all three. Neither happened.
- Before the first question each model received one neutral prompt, and the name on the answer was read.
- Answers that name no listed brand: Claude Fable 5.2 2, Claude Opus 4.5 6, Gemini 2.5 Flash-Lite 13, Gemini 4 Carbon 0, GPT-4o 8, GPT-4o mini 10 and GPT-6 Astra 10.
- Listed brands named per answer: Claude Opus 4.5 6.0, GPT-4o 5.1, Gemini 2.5 Flash-Lite 5.8, Claude Fable 5.2 6.6, GPT-6 Astra 5.5 and Gemini 4 Carbon 5.9.
- The first text of the paper is in commits `e8f5ef23` (13:47 UTC) and `94eb51c9` (13:51 UTC). A second program, committed before the first request, gives the same figures as the scorer. The code of the two readings declared in Entry 3 was committed before the answers were coded.
- The tests and tables of S4 and S5 were computed by `recompute_r2_v0_68.py`, which imports nothing from the study's own code. It also gives the registered figures for H1 and H5 again. The figures on which vendor's model favors a brand come from `posthoc_vendor_v0_68.py`.
