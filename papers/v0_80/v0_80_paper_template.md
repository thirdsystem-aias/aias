---
title: "Does the Number One Hold? A Pre-Registered Test of Brand Rankings Drawn from AI Answers"
subtitle: "AIAS™ v0.80"
date: "{{DATE}}"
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
---

\begin{titlepage}
\setstretch{1.0}
\setlength{\parskip}{0pt}
\begin{center}

{\LARGE \textbf{Does the Number One Hold?}\par}\vspace{8pt}

{\large A Pre-Registered Test of Brand Rankings Drawn from AI Answers\\ (AIAS™ v0.80)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue;\\ independent of the School of Visual Arts)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registration: \texttt{v0.80-prereg-r1} (commit \texttt{59772865}), locked on December 24, 2026\\
Collected: {{WHEN}}\\[16pt]

{{STATUS}}

\end{center}
\end{titlepage}

# Abstract {-}

Many published lists say which brand comes first in AI answers. Few say whether the first place would survive another set of questions. This pre-registered study put 48 shopping questions in each of 16 consumer categories to three AI models and counted every brand named. The questions came in four sets that AI models of three makers wrote. The number one of a set is the brand that more of its answers name than any other, among all brands named. {{A_MAIN}} {{A_MIX}} {{A_AI}} {{A_TOP}} The counts describe the answers of three models in December 2026, with web search off. They are no measure of quality or sales.

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; brand rankings; large language models; prompt sensitivity; measurement reliability; ties; AI visibility

**JEL codes:** M31; L86, L15, D83, M37

# 1. Introduction

A brand that comes first in a table of AI answers has something to announce. The table usually prints a second and a third place as well. It rarely says how many questions stand behind the order, who wrote them, or how far apart two neighbors have to be before their places mean anything.

There are reasons for doubt. Jack et al. (2026) put the same buying questions to models in several wordings. The lists of brands overlapped by 0.50 to 0.61 when a question was repeated and by 0.14 to 0.29 when it was reworded. Żatuchin (2026) asked three systems 250 questions about five industries, and the systems named the same top brand on 57% of them in February 2026. Schulte et al. (2026) ask for repeated measurement over runs, prompts and time. Sielinski (2026) treats shares of citations in AI search as sample estimates and finds many differences between sites inside the noise.

This study makes a ranking of that kind with the doubt printed on it. Brands that the questions cannot separate from the most named one stand together, in alphabetical order. The study then tests the first place itself, by asking whether another writer's questions give the same number one.

Naming brands by AI answers is not new. The study adds four sets of questions by three makers of AI models, an open list of brands, a rule for a clear first that was fixed before the first call, and a test of whether the number one survives another writer.

# 2. Method

## 2.1 Categories and brands

The 16 categories are skincare, makeup, shampoo, toothpaste, mattresses, cookware, luggage, running shoes, jeans, outdoor jackets, packaged coffee, dog food, hotel chains, airlines, car insurance and chocolate. They were picked before any answer, from fields in which the author's employer sells nothing to US consumers. The list of brands is open: every name that an answer gives is counted. *Number one* therefore means the brand that more answers name than any other, among all brands named. No list of brands was drawn up beforehand. It does not mean the brand that an answer puts on its first line. If two brands share that place, both are number one.

## 2.2 Questions

Each category has 48 questions in four sets of 12. A rule and a random draw took the first set from a fixed grid of needs, occasions, budgets, buyers and wordings, whose levels a Claude model had written. A Claude model wrote the second set, GPT-6 Astra the third and Gemini 4 Carbon the fourth. The first two sets share one maker, so there are four sets by three makers. A program and then a separate session of Claude read the outside sets for brand names, prices and other faults, and refused none. All questions end alike: "Name five, one per line, names only." Some ask for the best brands or for a recommendation, and others do not.

## 2.3 Models

Claude Fable 5.2, GPT-6 Astra and Gemini 4 Carbon got each question once, through the developer services, with default settings, no system prompt and web search off. Calls were independent and in random order.

## 2.4 Reading the answers

Rules read the answers. No person and no model coded them. A brand is the name that the answer gives, and an owner is never added up. A brand counts once an answer, and only the first five names count. New names were joined with their other spellings from an alphabetical list without counts, before anything was scored.

## 2.5 Shares, level brands and "named most"

A brand's share is the part of a category's 144 answers that name it. Two brands are level unless their distance is larger than

$$2\sqrt{\frac{\mathrm{var}(d)}{n} + 0.056\,\frac{p_1(1-p_1)+p_2(1-p_2)}{4}},$$

where *d* is the paired difference over the *n* questions. The second term stands for the writer of the questions. Its size, 0.056, came from earlier answers to two AI writers and was fixed at the lock. A study of the program that was scored on December 25, 2026, after the lock and before the first call, puts it at 0.149 in skincare, makeup and premium spirits (AIAS v0.75, osf.io/ec6wh, folder v75). The rule stays as registered. The margin is therefore probably too narrow, and *level* and *named most* have to be read with the wider margin of section 3.4 beside them.

The most named brand and every brand level with it form the top. A brand is called *named most* only if four rules hold. No other brand is level with it. It is 10 points or more ahead of the second. It is first, or level first, with at least two of the three models. It is first, or level first, in all four sets.

## 2.6 Tests

Table: The registered tests. H1 is primary. An interval that contains the bar gives no verdict.

| Test | Statistic | Confirmed | Falsified |
|:----------------------------|:----------------------------------------|:------------|:------------|
| H1: the number one stays | pairs of sets with the same number one | above 0.80 | below 0.80 |
| H2: the models agree | pairs of models with the same number one | above 0.50 | below 0.50 |

Each statistic is a mean over categories with a 95% Student interval, and the whole interval has to lie on one side of the bar. A shared first place counts in part. With fewer than 14 usable categories there is no verdict. There is no correction for several tests.

A list of 12 questions can lose its number one simply because 12 other questions were asked. The same figure is therefore worked out for four mixed lists, each with three questions from every set. The difference is reported without a verdict.

A check decides whether tops are printed at all. It builds the top from three sets and looks in it for the number one of the fourth. The interval has to lie above 0.70 and above luck, and tops have to hold less than half of the placed brands.

## 2.7 What was known before

Earlier answers of the program had been read before the rules were fixed, and the registration prints the figures. In lists drawn from them, two writers shared a number one about half of the time. H1 was therefore expected to be falsified, and H2 to end without a verdict.

Table: What the tests say about made-up AIs (100 worlds each). The last two columns give the percentages confirmed, undetermined and falsified.

| Made-up AI | Two writers | Mixed lists | H1 | H2 |
|:------------------------------------------|---:|---:|:-----------|:-----------|
{{SIMS}}

An AI that always gives the same list passes H1. An AI that names brands by fame alone mostly ends without a verdict on H1 and passes H2. No test here can tell fame from another reason for a first place.

## 2.8 Order of events

The registration, the questions and the code were public at a tag before the first call. Another session of the same AI model reviewed them before the lock. A second scoring program, written from the text of the registration in a separate session, gave the same tops, the same brands named most and the same verdicts as the first. The words of this paper were written for every registered outcome before any answer existed. They were read once more and corrected before the first call (deviations log). A program chose among them from the scorer's file and filled in the numbers. {{CHANGES}}

# 3. Results

## 3.1 The answers

{{ANSWERS}}

Table: The registered tests, with 95% intervals.

{{MAIN}}

## 3.2 Does the number one stay with another writer's questions?

{{R_MAIN}}

{{R_MIX}}

![How often the number one stayed the same. Lines are 95% intervals, and dashed marks the registered bars.](figs/chart_01_first_name.pdf){width=100%}

{{OTHER}}

{{REPEATS}}

Table: Both tests with one part of the data left out.

{{REPEATS_TABLE}}

## 3.3 Do the models share a number one?

{{R_AI}}

## 3.4 Who stands at the top

{{R_CHECK}}

{{R_TOPS}}

Table: The top of each category. Shares of two categories cannot be compared, and the rows describe categories.

{{TOPS}}

{{R_TWICE}}

![Each circle is one brand's share of the answers in its category. {{FIG2}}](figs/chart_02_shares.pdf){width=100%}

# 4. Discussion

{{D_MAIN}}

{{D_USE}}

The counts say that a name came up. They do not say why. Fame is the first rival explanation, because a brand that everybody knows is also written about most. The form of the answer favors well-known names too, since a list of five leaves no room for a sixth.

# 5. Limitations

1. **Three models, one week.** The answers come from three models in December 2026, in US English. They do not cover the year.
2. **No web search.** Assistants that people use often search, and may name other brands.
3. **AI writers.** All four sets come from AI models or from a rule built on a model's words. No question of a real shopper is among them.
4. **Models answer their own maker's questions.** Table 4 gives the results without those answers.
5. **The writer's term.** The 0.056 rests on two AI writers and three categories. Later evidence of the program puts it at 0.149 (section 2.5). The tops are also given with 0.125, the wider value that was registered, and that may still be too narrow. A brand can therefore be called named most although a wider margin would show it level with another.
6. **Five names.** A brand that is always sixth has a share of zero, and the shares cannot be compared with counts of free answers.
7. **Small leads.** A lead under about 20 points mostly cannot be seen with 48 questions, and with writers who differ as in v0.75 the limit is higher. *Level* means not separated by these questions.
8. **Categories were picked.** The number of categories with a brand named most is a count of these 16.
9. **No measure of fame, quality or sales.** The study links the counts to none of them.
10. **Sources.** Most outside studies are described from their abstracts, and the literature search was short.

# Declarations {-}

The paragraph on the makers of the models and the texts on early use and financial interests are those of the pre-registration, unchanged.

## Conflict of interest {-}

{{COI}}

{{MAKERS}}

## Use before publication {-}

{{NOEARLY}}

## Financial interests {-}

{{FIN}}

## Funding {-}

Self-funded. No external funding supported this research.

## Ethics {-}

Not applicable; no human subjects. No brand was contacted. Brand names identify the brands. The tables describe AI answers of a few days and are no statement about any company or its products.

## Use of AI tools {-}

Anthropic's Claude (Claude Opus 5.6) proposed the study and wrote the registration, the levels of the grid, one question set, the scripts, the tests and this paper. Separate sessions of the same model reviewed the registration, read the outside questions and wrote the second scoring program. Claude Fable 5.2, from the same vendor, gives a third of the answers. GPT-6 Astra and Gemini 4 Carbon wrote a question set each and also answer. No person checked the code. {{AUTHOR}}

## Data and code availability {-}

The registration, the questions, the raw answers, the codes, both scoring programs and the results are at github.com/thirdsystem-aias/aias, under `osf/v80/`, and at OSF (osf.io/ec6wh), in `v80/`. The scorer's result file has the SHA-256 `{{SHA}}`.

# References {-}

Jack, W., Lehman, N., Maloney, K., & Xu, S. (2026). Paraphrase brittleness in production retrieval-augmented commercial recommendation: Reproducibility below the rerun-stability baseline. *arXiv preprint* arXiv:2605.27440.

Schulte, J., Bleeker, M., & Kaufmann, P. (2026). Don't measure once: Measuring visibility in AI search (GEO). *arXiv preprint* arXiv:2604.07585.

Sielinski, R. (2026). Quantifying uncertainty in AI visibility: A statistical framework for generative search measurement. *arXiv preprint* arXiv:2603.08924.

Żatuchin, D. (2026). Who owns the AI recommendation? A multi-industry empirical map of brand category ownership across large language models. *arXiv preprint* arXiv:2606.23057.

# Appendix. The brands, category by category {-}

**Descriptive. No line is a test.** The figure after a name is the number of answers that name the brand. Brands named in 10% of the answers or more are listed, and the data file has the rest. Two neighbors among the others often cannot be told apart, so no places are given. The registered table marks brands with a known tie to the corporate group of the author's employer. The marks are left out here, because no such list can be complete.

{{TABLE}}
