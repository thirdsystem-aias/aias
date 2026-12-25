---
title: "Share of Answers or Share of Mentions? A Pre-Registered Re-Analysis of Two Ways to Count a Brand in AI Answers"
subtitle: "AIAS™ Methodology v1.46"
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

\begin{titlepage}
\setstretch{1.0}
\setlength{\parskip}{0pt}
\begin{center}

{\LARGE \textbf{Share of Answers or Share of Mentions?}\par}\vspace{8pt}

{\large A Pre-Registered Re-Analysis of Two Ways\\ to Count a Brand in AI Answers\\ (AIAS™ Methodology v1.46)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue;\\ independent of the School of Visual Arts)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registration: \texttt{v1.46-prereg-r1} (commit \texttt{eda5fb29})\\
Re-analysis of 1,584 published answers of November and December 2026\\
One of a group of twelve studies that make no new calls\\[16pt]

Working paper, 25 December 2026

\end{center}
\end{titlepage}

# Abstract {-}

A brand's share of AI answers moves when other questions are asked. A better way of counting might take some of that away for free. This pre-registered re-analysis compares two counts. The plain share is the part of answers that name a brand. The share of mentions divides it by the average number of listed brands an answer names. The share of mentions was chosen among seven ways on five categories, and it is tested here on 1,584 archived answers in eight others, each with two sets of questions. A move is a brand's difference between the two sets, measured against the spread between brands. The result is undetermined. The move of the share of mentions divided by that of the plain share is 0.88, with a 95% interval of 0.73 to 1.06, and the bar was 0.90. The interval includes 1, the value at which the two move alike. The answers had been used in earlier studies. This is one of a group of twelve studies that make no new calls, listed in a public register (osf.io/ec6wh, folder `registers/free_studies_2026-12-25`).

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; share of voice; share of mentions; large language models; question wording; measurement error; brand recommendation

**JEL codes:** M31; M37, L86, L15, D83

# 1. Introduction

The simplest score of a brand in AI answers is the share of answers that name it. In v0.75, an earlier study of this program, that share depended heavily on the questions. With questions by two other AI models, the median brand moved 21 points (González Castro, 2026).

Another way to count is the brand's part of all mentions of listed brands. The usual trade name for it is share of voice, and it is called share of mentions here. If the answers to one set of questions name a larger number of listed brands, its plain shares rise, and the share of mentions takes that out. It may therefore move less.

Two things can be asked of a count, and this study keeps them apart. It should move little when other questions are asked, compared with how far apart brands stand. It should also still tell brands apart, because a count that gives every brand the same number never moves and says nothing.

Work on AI answers has treated shares as sample estimates with noise (Sielinski, 2026) and has asked for repeated measurement over runs, prompts and time (Schulte et al., 2026). A word search of the program's own texts found no earlier test of this kind. The wider literature was not searched for one.

# 2. Method

## 2.1 How the count was chosen

Seven ways of counting were run on answers that had been seen, in skincare, makeup, premium spirits, hotels and car insurance (v0.75, v1.29 and v1.44). A way was dropped if it told apart over three points fewer pairs of brands than the plain share. Of the rest, the one that moved least won. Ways within 5% of the best counted as level, and among those the one that told more pairs apart won.

The share of mentions won, with a move of 0.74 of the plain share's. The line on level ways was written after a first run, in which the share within each answer had won by 0.733 against 0.741. That line decided between two ways that ran level. No way had been run on the answers of the test. The share within each answer is therefore printed beside the winner.

## 2.2 Answers of the test

Table: The two sets of questions. Every question went to three AI models, three times each, with web search off.

| Categories | First set | Second set |
|:----------------------------------|:-------------------------|:-------------------------|
| Grocery, fast food, clothing and department stores, pharmacies, convenience and fuel, luxury fashion | six questions in use | 14 situations |
| High-end headphones, cars | 14 situations by a Claude model | 14 by an OpenAI model |

The answers of the first row come from v0.44 (November 24, 2026) and v1.28 (December 6, 2026), by Claude Fable 5.2, GPT-6 Astra and Gemini 4 Argon. Those of the second row come from v1.29 (December 19, 2026), with Gemini 4 Carbon in place of Gemini 4 Argon. Only the 16 to 24 brands on each category's list are counted.

These answers are public and had been used for other questions. The registration lists what had been seen, by whom and where. To the program's knowledge nobody had worked out the figure of this study on them, which cannot be proved.

## 2.3 The figure and the rule

A brand is in if its plain share, averaged over the two sets, is 5% or more. For each count, the move is the root mean square difference of a brand between the two sets, divided by √2 and by the standard deviation between brands. It has no unit, so two counts can be compared. The figure is the move of the share of mentions divided by that of the plain share, averaged over the categories in logs, with a 95% interval from Student's t.

Two brands are told apart if their difference is more than 1.96 standard errors, with the questions as the source of error.

Table: The registered rule. The bar of 0.90 is a judgment: a smaller gain is not worth a second number in a report.

| Verdict | Rule |
|:----------------|:--------------------------------------------------|
| Confirmed | the figure is 0.90 or less, the interval ends below 1, and at most three points fewer pairs are told apart |
| Falsified | the whole interval is above 0.90 |
| Undetermined | anything else, or fewer than six categories |

## 2.4 What the test can detect

Table: Made-up models, from the registration. The last three columns are percentages of 1,000 made-up studies. Figures are rounded from the registered file. The registration's own table prints 0.91 for the 0.92 and 28 for the 29.

| Made-up models | Figure | Confirmed | Undetermined | Falsified |
|:---------------------------------------------------|---:|---:|---:|---:|
| The sets do not differ, and questions favor different brands | 0.97 | 0 | 11 | 89 |
| The same, and questions differ a little in how many listed brands they bring up | 0.92 | 21 | 61 | 18 |
| The same, and they differ much in it | 0.86 | 56 | 42 | 2 |
| One set brings up a few more listed brands | 0.78 | 95 | 5 | 0 |
| One set brings up many more listed brands | 0.59 | 100 | 0 | 0 |
| Each set favors its own brands, equally many | 0.97 | 0 | 15 | 85 |
| One set lifts famous brands and drops the others | 0.86 | 70 | 29 | 2 |
| One set brings up many more, all of them famous | 0.49 | 56 | 44 | 0 |

In the third row the two sets are of one kind, and by chance one of them has more questions that bring up many listed brands. The share of mentions takes that movement away. It is a true yes to the question of this study and would be a false yes to another, whether the count corrects for who wrote the questions. **A confirmation therefore says nothing on writers.** The interval is somewhat too narrow. Over ten made-up cases it held the average in 84% to 97% of studies.

## 2.5 Order of events

The registration and the scripts were locked at a public tag before the scoring. The text of this paper for every possible result was written on 25 December 2026, before the score. A program filled in the figures and chose the sentences. The scorer ran once, and two other scoring programs had to agree. Another session of the same AI model wrote one of them from the registration alone. It read one word of the text in another way, and the registration and that program were corrected before the lock. What was corrected in this paper after the score is listed in the study's log, Entry 3.

This study is one of twelve that began on the same day and make no new calls. Each has its own question and rule, and the results are not corrected for their number. In made-up answers where there is nothing to find, this study says yes in 0% of cases, and in 21% if the true gain is just short of the bar. Studies that share answers also share their accidents: an odd week or a habit of the three models can move several of them at once. So two of them that agree don't count as two independent confirmations.

# 3. Results

## 3.1 The test

The test uses all eight categories, and its result is undetermined. The move of the share of mentions divided by that of the plain share is 0.88, with a 95% interval of 0.73 to 1.06. The figure reaches the bar of 0.90, and the interval includes 1, the value at which the two counts move alike.

The share of mentions tells apart 59% of the pairs of brands and the plain share 60%. The rule allows a loss of three points.

In the words of the registration: "We keep the plain share."

By the geometric mean over the categories, the plain share moves by 0.50 of the spread between brands, and the share of mentions by 0.44. The share of mentions moves less in seven of the eight categories, and at least 10% less in three of the eight. The figure is lowest for luxury fashion (0.52) and highest for cars (1.07). No category is a test by itself.

![The move of the share of mentions divided by that of the plain share, by category. Below 1 the share of mentions moves less.](figs/chart_01_mentions.pdf){width=100%}

## 3.2 Beside the test

**Where a gain can come from.** The two sets differ by two standard errors or more in the number of listed brands an answer names in two of the eight categories. In the others, chance between questions is enough to explain a gain. Nothing here says that the writer of the questions is the cause.

**The way that ran level.** In the choice, the share within each answer ran level with the share of mentions. Here its figure against the plain share is 0.97 (0.82 to 1.15). It did not do better than the share of mentions on movement. It tells apart 56% of the pairs, over three points fewer than the plain share with 60%, and the rule of the choice would drop it. It carries no verdict.

In the six services, the rule of the choice would again pick the share of mentions among all seven ways.

Table: All seven ways of counting in the six services. A move of 1 is that of the plain share. No row is a test.

| Way of counting | Move, against the plain share | Pairs told apart |
|:-----------------------------|---:|---:|
| Share of answers | 1.00 | 59% |
| First name | 1.13 | 30% |
| Weight by position | 0.93 | 58% |
| Share of mentions | 0.86 | 58% |
| Share within each answer | 0.98 | 54% |
| Rank in the answer | 0.99 | 58% |
| Odds against the category | 1.005 | 61% |

## 3.3 Variations

The figure lies on the other side of 0.90 in one of the eleven variations: without luxury fashion. These figures carry no verdict. One row differs from the registration, which asks for every brand named at least once. The scorer took all 156 brands on the lists, and 26 of them were in no answer. Without those the figure is 0.88 (0.73 to 1.06). This was found and worked out after the score.

Table: The figure under other choices, with 95% intervals and without a verdict.

| Variation | Categories | Figure | Pairs, plain share | Pairs, share of mentions |
|:----------------------------------|---:|---:|---:|---:|
| As registered | 8 | 0.88 (0.73 to 1.06) | 60% | 59% |
| Without grocery | 7 | 0.87 (0.70 to 1.08) | 59% | 58% |
| Without fast food | 7 | 0.86 (0.69 to 1.08) | 62% | 60% |
| Without clothing and department stores | 7 | 0.86 (0.69 to 1.08) | 61% | 60% |
| Without pharmacies | 7 | 0.86 (0.69 to 1.07) | 59% | 58% |
| Without convenience and fuel | 7 | 0.88 (0.71 to 1.10) | 60% | 58% |
| Without luxury fashion | 7 | 0.94 (0.87 to 1.03) | 61% | 60% |
| Without high-end headphones | 7 | 0.88 (0.71 to 1.11) | 58% | 57% |
| Without cars | 7 | 0.85 (0.69 to 1.05) | 61% | 60% |
| Without headphones and cars together | 6 | 0.86 (0.66 to 1.11) | 59% | 58% |
| With every brand on the lists | 8 | 0.88 (0.73 to 1.06) | 65% | 64% |
| With brands from 10% | 8 | 0.87 (0.72 to 1.06) | 57% | 57% |

# 4. Discussion

The answers meet neither the rule for a yes nor the rule for a no. The registered consequence is to keep the plain share.

The registration also states what the share of mentions hides. Say a brand is in 40% of answers, and an answer names five listed brands. Its share of mentions is 8%.

Table: Two changes that a report could miss, from the registration. "Ours" is the brand of the example.

| What changes | Share of answers | Share of mentions |
|:-------------------------------------------------------|:-------------------------|:-------------------------|
| AI now lists ten brands, ours as often as before | 40%, the same | 4%, as if the brand had lost half |
| AI now names all listed brands half as often, ours included, because it names others that aren't on our list | 20%, in half as many answers | 8%, as if nothing had happened |

In the registered words: "So the share of mentions can't stand alone in a report, and it doesn't say how often an answer names the brand."

# 5. Limitations

1. **A re-analysis.** The answers had been seen for other questions.
2. **Fame.** The six questions in use ask for the best and the most popular, and the lists hold famous brands. A gain may describe the lists as much as the count.
3. **The list.** Add a brand to the list, and every share of mentions falls. It cannot be compared between categories or lists.
4. **Mix of categories.** Six of the eight are shops, restaurants and fashion houses from one study, so eight categories may be worth fewer.
5. **Unlike sets.** In the services six questions are held against 14 situations. A gain there may not hold between two sets of one kind.
6. **Shared habits.** The models learned from much the same text, and AI models wrote the situations.
7. **Dates.** In the services the two sets are 12 days apart.
8. **One AI model.** The three scorers and the review come from one AI model. No person checked the code.
9. **No link to buyers.** The study does not say which count is closer to what buyers do.

# Declarations {-}

The first three statements are those of the registration, word for word.

**Conflict of interest.** I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some of those brands are in this study. My employer had no role in this research. Harman International, a wholly owned subsidiary of Samsung Electronics, sells headphones, and since September 23, 2025 it has owned Denon, one of the 16 headphone brands. Harman International, Samsung SDI and Samsung Display supply parts to several of the car brands. The result is also printed without headphones and cars.

**Ties with the makers of the models.** Samsung Electronics, the parent of the author's employer, is an investor in Anthropic. Anthropic's Claude models gave a third of the answers, wrote questions of the test and prepared this study. Alphabet, the owner of Google, is one of the five largest customers of Samsung Electronics. Samsung SDS, in which Samsung Electronics holds shares, resells Claude and OpenAI's ChatGPT Enterprise. The sources are in v0.75's `DEVIATIONS.md`, Entry 2.

**Financial interests.** Third System, the author's research entity, sells brand diagnostics based on the AIAS™ measure. A steadier number would help that offer.

Without headphones and cars the figure is 0.86 (0.66 to 1.11).

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects.

**Use of AI tools.** Anthropic's Claude (Claude Opus 5.6) proposed the design and wrote the registration, the scripts, the tests and the text of this paper. The author takes responsibility for the publication.

**Data and code.** The registration, the scripts and the results are in the repository github.com/thirdsystem-aias/aias, branch `v1.46`, under `osf/methodology/v1_46/`, and at OSF (osf.io/ec6wh), folder `methodology/v1_46`. The registration pins the public files of answers by commit and checksum.

# References {-}

González Castro, P. U. (2026). *How Far Would a Brand's AI Score Move with Other Questions? A Pre-Registered Test of a Printed Margin of Error*. Open Science Framework, <https://osf.io/ec6wh>, folder `v75`.

Schulte, J., Bleeker, M., & Kaufmann, P. (2026). Don't measure once: Measuring visibility in AI search (GEO). *arXiv preprint* arXiv:2604.07585.

Sielinski, R. (2026). Quantifying uncertainty in AI visibility: A statistical framework for generative search measurement. *arXiv preprint* arXiv:2603.08924.

# Appendix. The categories, one by one {-}

**Descriptive. No row is a test.** A move is measured in standard deviations between brands. The last two columns hold the average number of listed brands an answer names in each set, and a star marks a difference of two standard errors or more. The table describes answers of AI models and is no statement about any company or its products.

Table: Moves and listed brands by category, in the order of the figure.

| Category | Brands | Move, plain share | Move, share of mentions | Figure | Listed, first set | Listed, second set |
|:------------------|---:|---:|---:|---:|---:|---:|
| Luxury fashion | 18 | 0.93 | 0.49 | 0.52 | 7.8 | 4.0\* |
| High-end headphones | 12 | 0.34 | 0.28 | 0.83 | 6.7 | 7.6\* |
| Convenience and fuel | 14 | 0.37 | 0.31 | 0.85 | 8.3 | 7.5 |
| Grocery | 11 | 0.53 | 0.50 | 0.94 | 5.4 | 4.9 |
| Clothing and department stores | 14 | 0.46 | 0.45 | 0.97 | 6.5 | 5.3 |
| Fast food | 16 | 0.86 | 0.83 | 0.97 | 6.7 | 6.0 |
| Pharmacies | 13 | 0.58 | 0.58 | 0.997 | 6.1 | 6.2 |
| Cars | 9 | 0.27 | 0.29 | 1.07 | 3.6 | 3.5 |

