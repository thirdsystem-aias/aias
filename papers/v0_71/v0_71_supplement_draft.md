---
title: "Supplement to: Does AI Name a Bank More Where It Is Stronger?"
subtitle: "Supplement to: Does AI Name a Bank More Where It Is Stronger?"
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

\begin{center}{\Large \textbf{Supplement}\par}\vspace{4pt}{\large Does AI Name a Bank More Where It Is Stronger?\par}\vspace{8pt}Pablo Ulpiano González Castro\\[4pt]Working paper, 25 December 2026.\end{center}

# S1. Parts of the data {-}

Table: The registered statistics on parts of the data. The figures for H1 leave ties out. No row other than the first carries a verdict.

| Part of the data | H1, main figure | H2, points | H3, ratio |
|:--------------------------------------------|:---------------------|:---------------------|:---------------------|
| Registered analysis | 98% (96% to 99%) | 61 (47 to 72) | 0.09 (0.00 to 0.27) |
| Without TD Bank | 98% (96% to 99%) | 59 (45 to 72) | 0.10 (0.00 to 0.28) |
| Without TD Bank and M&T | 98% (96% to 99%) | 58 (42 to 72) | 0.10 (0.00 to 0.29) |
| Without TD Bank, M&T and First Citizens (post hoc) | 98% (96% to 99%) | 58 (42 to 72) | 0.11 (0.00 to 0.30) |
| Without TD Bank and Chase | 98% (96% to 99%) | 73 (59 to 84) | 0.10 (0.00 to 0.28) |
| Claude Fable 5.2 only | 99% (97% to 99%) | 58 (41 to 71) | 0.11 (0.00 to 0.30) |
| GPT-6 Astra only | 98% (96% to 99%) | 65 (50 to 78) | 0.12 (0.00 to 0.31) |
| Gemini 4 Carbon only | 97% (95% to 99%) | 60 (45 to 73) | 0.04 (0.00 to 0.13) |
| Question about a checking account | 97% (95% to 98%) | 66 (49 to 81) | 0.19 (0.00 to 0.44) |
| Question about branches nearby | 99% (97% to 99%) | 56 (42 to 67) | 0.00 (0.00 to 0.00) |
| Plain deposits, nothing adjusted | 94% (91% to 96%) |  |  |
| Share of offices instead of deposits | 98% (96% to 100%) |  |  |
| Deposits of the whole metropolitan area | 98% (96% to 99%) |  |  |
| Without online banks in the totals | 97% (94% to 99%) |  |  |
| Interval that draws banks as well | 98% (95% to 99%) |  |  |

In the run without TD Bank and Chase, H2 also loses the cities where Chase is the giant, which leaves 21 cities. If those cities stay, the difference is 59 points. The question about branches gave no name without an office in the area, so its last interval has no width.

# S2. The banks in H1 and the banks left out {-}

H1 is judged on Chase, Bank of America, Wells Fargo, PNC, U.S. Bank, BMO, Huntington, Fifth Third, First Citizens†, Truist, Regions, TD Bank‡, Citizens, KeyBank, M&T†, First Horizon, UMB, SouthState, Pinnacle, First Interstate, Santander, WaFd, MidFirst, Simmons, Associated and Commerce Bank. † and ‡ mark a tie to the author's employer (see the Declarations and the Appendix of the paper).

Table: The 22 banks with fewer than ten untied comparisons. Shares are adjusted. Answers are the most that name the bank in one city where it has an office, of 18 (post hoc).

| Bank | Cities | Comparisons | Untied | Largest share | Most answers |
|:------------------|---:|---:|---:|---:|---:|
| Woodforest | 23 | 143 | 0 | 1% | 0 |
| Northern Trust | 20 | 103 | 0 | 1% | 0 |
| Old National | 12 | 26 | 4 | 5% | 3 |
| Sunflower | 10 | 28 | 0 | 3% | 0 |
| Flagstar | 10 | 36 | 0 | 8% | 0 |
| Columbia | 9 | 27 | 7 | 8% | 9 |
| Bank OZK | 9 | 23 | 8 | 11% | 14 |
| Citi | 9 | 16 | 6 | 14% | 9 |
| Cathay | 8 | 18 | 0 | 2% | 0 |
| City National | 7 | 10 | 0 | 3% | 0 |
| WesBanco | 7 | 16 | 0 | 6% | 0 |
| Renasant | 7 | 7 | 0 | 2% | 0 |
| Fulton | 7 | 7 | 0 | 2% | 0 |
| United Community | 7 | 11 | 0 | 2% | 0 |
| FNB | 7 | 15 | 6 | 10% | 1 |
| Bank of Hope | 7 | 17 | 0 | 5% | 0 |
| Capital One | 6 | 11 | 9 | 15% | 18 |
| HSBC | 6 | 11 | 0 | 4% | 0 |
| ServisFirst | 7 | 13 | 0 | 11% | 0 |
| East West | 7 | 13 | 0 | 6% | 0 |
| Busey | 7 | 18 | 0 | 4% | 0 |
| Valley | 6 | 11 | 0 | 9% | 0 |

# S3. Ties left out and ties counted as half {-}

A bank that is never named has ties only, so it counts as 50% when ties count as half.

Table: The main figure of H1 under two ways of treating ties (post hoc, except the first cell). Intervals draw the cities again, 4,000 times.

| Banks | Comparisons | Ties | Ties left out | Ties as half |
|:---------------------------|---:|---:|:-----------------------|:-----------------------|
| The 26 banks of H1 | 5,085 | 1,178 | 98% (96% to 99%) | 81% (77% to 84%) |
| All 48 banks | 5,665 | 1,718 | 98% (95% to 99%) | 69% (66% to 72%) |
| The 22 banks left out | 580 | 540 | too few | 55% (51% to 58%) |

# S4. Details that left the text {-}

- Twelve companies with offices in at least six of the cities were left out by a written rule: five trade under several names, six share a name with another bank, and one is a trust company.
- With one model under 90% of its answers, all tests would have been undetermined. Each of the four intervals of H1 needs eight banks.
- In larger runs of the hardest made-up world without a link to local share, a model that strongly favors banks in their home states and hardly varies its answers, H1 was falsely confirmed in 1% to 3% of studies.
- In the tests before the lock the reader of answers misread 16 of 499 awkward made-up answers, and none of those errors added a panel bank that had not been recommended. In a separate test of 60 more it misread 11, and one of them counted a bank that had not been recommended.
- A free check that all three models were served passed at 18:00 UTC, just before the first request. A second start after the collection ran the check again and overwrote its file, which therefore carries a later time (record of deviations, Entry 7).
- Credit unions are 10.7% of the names given for the cities for Claude Fable 5.2, 0.0% for GPT-6 Astra and 0.4% for Gemini 4 Carbon. Other banks outside the panel and the leaders are 19.2%, 21.4% and 17.5%.
- Counted by the city's own county, 4.5% of the names of panel banks are of a bank without an office, and 3.3% are of a bank with no office in the area or anywhere in the state.
- Of the 123 names without an office in the area, 118 are Capital One, two Chase, two Huntington and one Old National. Charles Schwab (45 names) and Ally (31) are outside the panel and have no branch network in the office file. With them, at least 5.2% of all names are banks without a branch in the area.
- The leading bank is named more often than the largest giant in 28 of the 31 cities. The exceptions are Louisville, Cheyenne and Rockford. In Rockford the leader's offices carried another name in 2024.
- Without credit for old names the main figure of H1 is 97% (95% to 99%) and the leader is ahead by 57 points (41 to 70). In Pittsburgh, six answers say "First National Bank", which is the panel bank FNB there. The reader left them out, and counting them would change no figure at the precision printed.
- Asked about the United States, the three models named the same three banks every time: Bank of America, Chase and Wells Fargo for branches, and Ally, Capital One and Charles Schwab for a checking account.
- The new figures of this draft were computed by `recompute_r2_v0_71.py`, which imports nothing from the study's own code. It also gives the 98% and its interval again.
