---
title: "How Far Would a Brand's AI Score Move with Other Questions? A Pre-Registered Test of a Printed Margin of Error"
subtitle: "AIAS™ v0.75"
date: "{{paper_date}}"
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

\begin{titlepage}
\setstretch{1.0}
\setlength{\parskip}{0pt}
\begin{center}

{\LARGE \textbf{How Far Would a Brand's AI Score Move\\ with Other Questions?}\par}\vspace{8pt}

{\large A Pre-Registered Test of a Printed Margin of Error\\ (AIAS™ v0.75)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue;\\ independent of the School of Visual Arts)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registration: \texttt{v0.75-prereg-r1} (commit \texttt{{{lock_commit}}}), locked on {{lock_date}}\\
Collected on {{collected_on}}\\[16pt]

{{status}}

\end{center}
\end{titlepage}

# Abstract {-}

Companies now report how often AI models name a brand. The figure depends on the questions asked, and it is usually printed without a margin. This pre-registered study measures how far a brand's share of answers would move with other questions, and gives the share a margin. Three AI models answered 36 questions in each of five categories, three times each on two days. A rule and a random draw had picked the questions from a fixed grid. {{B:A1}} {{B:A_MARGIN}} {{B:A2}} {{B:A3}} {{B:A_USE}} The result covers these three models, single questions in US English and answers without web search.

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; generalizability theory; margin of error; prompt sensitivity; large language models; brand tracking; measurement reliability

**JEL codes:** M31; L86, L15, D83, M37

# 1. Introduction

A brand manager is told that AI assistants name her brand in 38% of answers and her rival in 52%. She wants to know whether that is a difference. The figures rest on six questions that somebody wrote. Another six would have given other figures, and the report does not say how different they might have been.

The problem has a long history in testing. A pupil's mark depends on the questions in the exam and on the examiner. Generalizability theory splits the error of a score by its sources and says how much each one contributes (Brennan, 2001). The approach has begun to reach language models. Kishore (2026) applied it to models that rate written requests. Repeated runs agreed at 0.91 to 0.94, while the coefficient over all sources of error was 0.74. Messing (2026) found that standard errors which leave out the choice of prompt and of judge model were 53% to 70% too small in two applications.

Work on AI answers about brands points the same way. Jack et al. (2026) put the same buying questions to models in several wordings, with web search on. Lists of brands overlapped by 0.50 to 0.61 when a question was repeated and by 0.14 to 0.29 when it was reworded. They conclude that counts over a fixed set of prompts are an unstable measure of visibility. Sielinski (2026) treats shares of citations in AI search as sample estimates and finds many differences between sites inside the noise. Schulte et al. (2026) ask for repeated measurement over runs, prompts and time. Malthouse et al. (2026) report two brands that plain questions never brought up and that appeared when a question gave a cue. No study was found that splits a brand's share of answers by question, model and run on a balanced set of questions. The search was short.

This paper does so for the inclusion rate, the share of answers that name a brand. The rate is the main part of Presence, one of the two scores of the program on AI availability scores (AIAS). The program had tested how the rate behaves when the same questions are asked again. After three weeks the order of 112 brands agreed at 0.97 (González Castro, 2026). That says nothing about other questions.

The study asks three things. The first is whether a margin made from one author's questions holds for questions that somebody else wrote. This is the main test. Its outcome was not known, and archived answers pointed to a miss. The second is whether the program's own six questions are typical of a larger set. The third is how reliably six questions order brands. Archived answers had made the last two outcomes likely, and the registration says which ones were expected.

# 2. Method

## 2.1 Brands and categories

The brands are 113 on lists fixed in earlier studies: skincare, makeup and premium spirits (24 each), hotels (20) and car insurance (21). None was added for this study. Two further car insurers on the list are in no test, because they no longer offer new car policies under those names. Headphones were left out because the group of the author's employer sells them. Cars were left out because most makes on the list have a business tie with that group.

## 2.2 The bank of questions

Each question has five parts: a need, an occasion, a budget, a buyer and a wording. The need has four levels and the others three. The same words serve in every category, so no level could be fitted to a brand. One question for hotels reads: "I live in the US and don't know much about hotels. I'm in no hurry and I'm comparing options. I'd like to stay at a middle price, and what matters most to me is that it isn't what everybody else picks. Which hotel chains should I look at first? Name several."

The grid holds 324 questions a category. A rule and a random draw took 36 of them, so that every pair of levels of any two parts comes up equally often. An AI model wrote the levels, and nobody chose a question.

## 2.3 Questions by other authors

An earlier study of the program had put 28 questions a category to the same three models on December 19, 2026, in skincare, makeup and premium spirits. Each describes a situation. One reads: "My skin is sensitive and reacts easily to new products. Which skincare brands would you suggest? Name several brands." Two AI models from different companies had written 14 each, and the second never saw the set of the first. Their answers were coded before this study was locked.

## 2.4 The six questions in use

The program's scores rest on six questions a category, which an AI model wrote in an earlier phase. They were asked in the same runs as the bank.

## 2.5 Models and days

Claude Fable 5.2, GPT-6 Astra and Gemini 4 Carbon answered every question three times, which makes 1,890 answers. Two of the runs fell on the first day and the third at least 20 hours later. The vendors' default settings applied, web search was off, there was no system prompt, and each call was independent.

## 2.6 The quantities

**Rate.** The share of answers that name the brand, over questions, models and runs.

**Question factor.** Let $s_b$ be the variance of brand *b*'s rate from question to question, and $p_b$ its mean rate. The largest value that $s_b$ can take is $p_b(1-p_b)$. The question factor is the ratio of the two, summed over brands:

$$\kappa = \frac{\sum_b s_b}{\sum_b p_b(1-p_b)}.$$

With a factor of 0.5, six questions are worth 12 independent yes-or-no answers. The margin of a rate from *q* questions is Wilson's (1927) interval with $n = q/\kappa$.

**Author term.** Two sets of questions by different authors may differ by more than the question factor explains. The excess, as a share of the largest possible variation, is the author term $\tau$. When it enters a margin, $n = 1/(\kappa/q + \tau)$. A larger number of questions does not reduce it.

**Reliability.** The share of the differences between brands that would remain with another set of questions of the same kind. It is also the correlation to expect between two such sets. It is worked out for each category from the components of variance and then averaged. The three models are treated as fixed, because a score names its models.

**Loss.** Six questions are drawn from the bank and compared with the other 30 by rank correlation within category, 5,000 times. The six in use are compared with the same 30. The loss is the difference between the two medians. P is the share of draws in which the drawn six agree less than the six in use.

## 2.7 Hypotheses and rules

Table: The registered tests. H1 is primary and the others are secondary.

| Test | Statistic | Confirmed | Falsified |
|:----------------------------|:------------------------|:------------------|:------------------|
| H1: other authors' questions | brands inside the margin | 90% or more | below 80% |
| H2: the six in use | loss | 0.05 or less | above 0.05 |
|  | and P | 0.10 or more | below 0.025 |
| H3: six questions order brands | reliability | 0.70 or more | upper end below 0.70 |
|  | and its 95% interval | lower end above 0.50 |  |

H1 says that the margin holds for other authors' questions in the three consumer categories. H2 says that the six questions in use are typical of the bank in hotels and car insurance. H3 says that six questions order the brands of a category reliably.

For H1 the margin is that of a difference between two rates, $1.96\sqrt{\kappa\,p(1-p)(1/36+1/28)}$, with *p* the rate over both sets. Brands that neither set ever names, or that both always name, are left out of H1.

Anything between is marginal. If H1 is not confirmed, the author term enters every printed margin. Intervals leave out each question and each brand in turn. No correction is made for multiple tests, and every test is reported.

The bars of H1 and H2 are judgments. Those of H3 come from an earlier registration.

## 2.8 What was known before

Archived answers had been analyzed before the lock, and the registration prints the figures. Six questions had a reliability of 0.88 with the 28 situations, 0.82 with the first author's 14 and 0.94 with the second author's. H3 was therefore expected to be confirmed. The six in use had agreed with another set of questions at 0.93 in hotels and car insurance, beside 0.91 for six drawn at random, so H2 was expected to be confirmed as well. In premium spirits they had agreed at 0.49, beside 0.93.

H1 compares old answers with a bank that no model had seen. Its outcome could not be read off the archive. Two related figures gave a warning. The margin had held for 88% of brands between the two earlier authors, and for 68% between the six in use and both of them. The bars of H1 were set after these figures had been seen.

## 2.9 What the tests can detect

Table: What the tests say in simulated worlds (100 each). Shares confirmed, marginal and falsified.

| Simulated world | H1 | H2 |
|:--------------------------------------------|:-----------------|:-----------------|
{{POWER}}

The first test separates the worlds well. The second rests on 41 brands and often misses a modest loss.

## 2.10 Coding and missing answers

Rules decide which brands an answer names. No person and no model does. The reader looks for each accepted name as a whole word anywhere in the answer. It agreed with published coding in all but 279 of 25,002 earlier cases, and all of those were names that the published coding had missed. A brand counts once per answer, in any role.

An answer that declines counts as naming nobody. A question counts if every model answered it at least twice. A category needs 30 of its 36 questions and all six of those in use.

## 2.11 Order of events

The registration, the questions, the brands and the code were locked at a public tag on {{lock_date}}, before any model was asked. An independent review by another session of the same AI model had changed the tests before the lock, and the registration lists the changes. The answers were collected on {{collected_on}}, over {{hours}} hours, at a cost of \${{cost}}. {{event_note}} On the first day Google refused a part of the calls to Gemini 4 Carbon, because the author's project had reached its spending limit. Those answers came some hours later than the others of that day. The scorer ran once. The text of this paper was written for every registered outcome before any answer existed. Some sentences were corrected on December 23 and 24, 2026, after the collection had begun and before any answer was read or scored. The study's log of deviations lists them. A script chose among the versions from the scorer's file and filled in the numbers.

# 3. Results

## 3.1 The answers

Of the 1,890 answers planned, {{n_answers}} count and {{n_missing}} are missing. In {{filled}} cases one missing run was filled with the mean of the other two. {{B:SILENT}} {{B:LEFT}}

{{B:SPELLINGS}}

Table: The registered tests.

{{MAIN}}

## 3.2 Does the margin hold for other authors' questions?

{{B:R1}}

![Each brand under two sets of questions: this study's 36 and the other authors' 28. Filled circles lie inside the margin and open circles outside it.](figs/chart_01_two_sets.pdf){width=100%}

{{B:R1_AUTHORS}} {{B:R1_SERVICES}}

{{B:STYLE}}

## 3.3 The margins

{{B:MARGIN}}

Table: Margins for a brand named in half of the answers, and the smallest gap between two such brands. {{MARGIN_NOTE}}

{{MARGINS}}

![The margin of a brand named in half of the answers, by the number of questions.](figs/chart_02_margins.pdf){width=100%}

{{B:ZERO}} {{B:CHECK}} {{B:LEVELS}}

{{B:AGAIN}}

## 3.4 Are the six questions in use typical?

{{B:R2}} {{B:SEEDS}}

{{B:SPIRITS}} {{B:CONSUMER}} {{B:NEVER}}

## 3.5 How reliably do six questions order brands?

{{B:R3}} {{B:R3_MORE}} {{B:R3_NOTE}}

## 3.6 Where the variation lies

{{B:SHARES}} {{B:PART}}

{{B:DAYS}}

## 3.7 Does the result depend on one part of the data?

{{B:PARTS}}

Table: The three statistics on parts of the data. Only the first row carries verdicts.

{{PARTS_TABLE}}

The mark n/a stands where the statistic is not the registered one or could not be computed.

# 4. Discussion

{{B:D1}}

{{B:D1B}}

{{B:OTHER}}

{{B:D2}} {{B:D2S}}

{{B:D3}}

{{B:PRACT}} {{B:SIX_USE}}

{{B:EARLIER}}

# 5. Limitations

1. **One style of question.** The bank describes one buyer in the US who asks for several names. The margins do not cover other languages, long conversations or questions that name a brand.
2. **AI authors.** AI models wrote the grid, the six questions in use and both sets by other authors. Real buyers may ask about things that none of them contains.
3. **Sixteen levels.** The 36 questions of a category share four needs and twelve other levels. They are not 36 independent needs.
4. **Three models.** The margins belong to this set of models with web search off. Assistants for consumers add search, memory and location.
5. **Two days.** The study says nothing about change over months.
6. **Time between the sets.** The other authors' questions were asked {{days_since}} before the first day of this study.
7. **One factor for all brands.** A brand that is tied to one kind of need has a wider true margin than the one printed.
8. **Five categories.** They were not drawn at random, and the author term rests on three of them, all consumer goods.
9. **Known in advance.** The outcomes of H2 and H3 were expected from archived answers, and the bars of H1 were set after related figures had been seen.
10. **Nobody read the answers.** Rules found the names on a list. A name that nobody listed is missed. A hotel that belongs to a listed group, such as Hampton Inn, does not count for the group, so the rates of the large hotel groups are too low.
11. **No link to buyers.** The study does not show that a rate is right or that it matters to sales.
12. **Sources.** Most outside studies are described from their abstracts. The literature search was short.
13. **Fame.** Fame was not measured. In simulations run before the scoring, an AI that names brands by fame alone, whatever the question, was confirmed on H1 and on H3 in 60 of 60 cases and on H2 in 97%. A confirmed result therefore does not show that a model knows more about a brand than its fame.

# 6. Future research

{{B:F1}}

# Declarations {-}

The paragraph on the makers of the models and the texts on use before publication and on financial interests are those of the pre-registration, unchanged. They name studies by their version labels.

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

Not applicable; no human subjects. No brand was contacted. Brand names identify the brands. The tables describe AI answers of two days and are no statement about any company or its products.

## Use of AI tools {-}

Anthropic's Claude (Claude Opus 5.6) proposed the study and wrote the registration, the grid, the scripts, the tests and this paper, and searched the literature. A separate session of the same model reviewed the registration and the code before the lock, and wrote this text. Claude Fable 5.2, from the same vendor, is one of the measured models. No person checked the code. {{author_read}}

## Data and code availability {-}

The registration, the questions, the raw answers, the codes, the scorer and its output are in the repository github.com/thirdsystem-aias/aias, under `osf/v75/`. The registration is also at OSF (osf.io/ec6wh), in `v75/`.

# References {-}

Brennan, R. L. (2001). *Generalizability theory*. Springer. <https://doi.org/10.1007/978-1-4757-3456-0>

González Castro, P. U. (2026). *Three-Week Stability of AI Brand Presence on the Newest Flagship Models*. Open Science Framework, <https://osf.io/ec6wh>, folder `v45`.

Jack, W., Lehman, N., Maloney, K., & Xu, S. (2026). Paraphrase brittleness in production retrieval-augmented commercial recommendation: Reproducibility below the rerun-stability baseline. *arXiv preprint* arXiv:2605.27440.

Kishore, K. S. (2026). How many prompts, models, and runs? A generalizability theory tutorial for large language model ratings of L2 pragmatic appropriateness. *arXiv preprint* arXiv:2611.37347.

Malthouse, E., Lee, K.-Y., Yang, J., Pal, S., & Feng, X. (2026). Evaluating brand retrieval and ranking in large language model recommendations. *arXiv preprint* arXiv:2609.16304.

Messing, S. (2026). Hidden measurement error in LLM pipelines distorts annotation, evaluation, and benchmarking. *arXiv preprint* arXiv:2604.11581.

Schulte, J., Bleeker, M., & Kaufmann, P. (2026). Don't measure once: Measuring visibility in AI search (GEO). *arXiv preprint* arXiv:2604.07585.

Sielinski, R. (2026). Quantifying uncertainty in AI visibility: A statistical framework for generative search measurement. *arXiv preprint* arXiv:2603.08924.

Wilson, E. B. (1927). Probable inference, the law of succession, and statistical inference. *Journal of the American Statistical Association, 22*(158), 209-212.

# Appendix. The brands, one by one {-}

**Descriptive. No row is a test.** *Bank* is the share of answers to the 36 questions that name the brand, and *In use* the share for the six questions of the program. Brackets hold the margin under the registered rule. The last column says whether the two shares differ by more than the questions explain. About one pair in twenty passes that line by chance. The margin covers other questions of this kind only. The table describes what the models said and is no statement about any company or its products.

The registered copy of this table, in the public files, marks seven brands for ties with the corporate group of the author's employer. The marks are left out here, because no such list can be complete (see the Declarations). Third System, the author's research entity, sells brand diagnostics that could use this table.

{{TABLE}}
