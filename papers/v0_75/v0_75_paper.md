---
title: "How Far Would a Brand's AI Score Move with Other Questions? A Pre-Registered Test of a Printed Margin of Error"
subtitle: "AIAS™ v0.75"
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

Pre-registration: \texttt{v0.75-prereg-r1} (commit \texttt{afc031eb}), locked on 23 December 2026\\
Collected on 24 December 2026 to 25 December 2026 (UTC)\\[16pt]

Working paper, third version, 25 December 2026

\end{center}
\end{titlepage}

# Abstract {-}

Companies now report how often AI models name a brand. The figure depends on the questions asked, and it is usually printed without a margin. This pre-registered study measures how far a brand's share of answers would move with other questions, and gives the share a margin. Three AI models answered 36 questions in each of five categories, three times each on two days. A rule and a random draw had picked the questions from a fixed grid. The main test asked whether that margin holds for questions that two other AI models had written, in the three consumer categories. It is falsified. For 39 of 68 brands (57%), the rate under this study's questions and the rate under the other authors' questions differ by no more than the margin allows, below the bar of 80%. By a rule fixed in advance the margins are widened. A brand named in half of the answers gets 19% to 81% with 36 questions, where the questions of one author alone would give 38% to 62%. In hotels and car insurance it stays open whether the six questions in use order brands as well as six drawn at random (marginal). Six questions of one kind order brands with a reliability of 0.74 (95% interval 0.66 to 0.80; confirmed, as expected). After the result it was also worked out how far a rate moves. Among the 38 consumer brands named most often, the median move was 21 points from one set of questions to the other, and about 1 when the same 36 questions were asked again a day later. Another set of questions brings an error that more questions of one kind do not remove. The result covers these three models, single questions in US English and answers without web search.

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; generalizability theory; margin of error; prompt sensitivity; large language models; brand tracking; measurement reliability

**JEL codes:** M31; L86, L15, D83, M37

# 1. Introduction

A brand manager is told that AI assistants name her brand in 38% of answers and her rival in 52%. She wants to know whether that is a difference. The figures rest on six questions that somebody wrote. Another six would have given other figures, and the report does not say how different they might have been.

The problem has a long history in testing. A pupil's mark depends on the questions in the exam and on the examiner. Generalizability theory splits the error of a score by its sources and says how much each one contributes (Brennan, 2001). The approach has begun to reach language models. Kishore (2026) explains it for models that rate written requests, in a tutorial with simulated data. In that made-up example repeated runs agree at 0.91 to 0.94, while the coefficient over all sources of error is 0.74. Messing (2026) found that standard errors which leave out the choice of prompt and of judge model were 53% to 70% too small in two applications.

Work on AI answers about brands points the same way. Jack et al. (2026) put the same buying questions to models in several wordings, with web search on. Lists of brands overlapped by 0.50 to 0.61 when a question was repeated and by 0.14 to 0.29 when it was reworded. They conclude that counts over a fixed set of prompts are an unstable measure of visibility. Sielinski (2026) treats shares of citations in AI search as sample estimates and finds many differences between sites inside the noise. Schulte et al. (2026) ask for repeated measurement over runs, prompts and time. Malthouse et al. (2026) report two brands that plain questions never brought up and that appeared when a question gave a cue.

Five other studies come near to this question, each with another quantity or another aim. Żatuchin (2026b) crosses 20 brands, eight languages, three systems and 15 prompts and splits an automatic score of tone. The language of the question accounts for 26% of its variance and the brand for 1%, and the language share falls to 5% without English. Żatuchin (2026a) splits the number of brands that an answer names. Over 250 questions and three systems, 84% of that variance lies between combinations of question and system, and 16% between runs. Busch-Geertsema et al. (2026) asked three search assistants 200 prompts, 50 times each. Two runs of one prompt opened with a different item 32% of the time, and how well runs agree depended mainly on the prompt. Tannenbaum (2026) looks at the first brand in answers to four monitored questions. Two answers shared it 21% of the time with the same question and model, and 2% with the same model and another question. Żatuchin (2026c) comes closest, because it reports how often each of 50 brands is named, over 250 questions, three systems and five runs. The type of question changes the odds of being named, and the variance is not split. No study was found that splits the variance of the rate at which a brand is named by question, model and run. The search was short.

This paper does so on a balanced set of questions. It calls that rate the inclusion rate, the share of answers that name a brand. The rate is the main part of Presence, one of the two scores of the program on AI availability scores (AIAS). The program had tested how the rate behaves when the same questions are asked again. After three weeks the order of 112 brands agreed at 0.97 (González Castro, 2026). That says nothing about other questions.

The study asks three things. The first is whether a margin made from one author's questions holds for questions that somebody else wrote. This is the main test. Its outcome was not known, and archived answers pointed to a miss. The second is whether the program's own six questions are typical of a larger set. The third is how reliably six questions order brands. Archived answers had made the last two outcomes likely, and the registration says which ones were expected.

# 2. Method

## 2.1 Brands and categories

The brands are 113 on lists fixed in earlier studies: skincare, makeup and premium spirits (24 each), hotels (20) and car insurance (21). None was added for this study. Two further car insurers on the list are in no test, because they no longer offer new car policies under those names. Headphones were left out because the group of the author's employer sells them. Cars were left out because most makes on the list have a business tie with that group.

## 2.2 The bank of questions

Each question has five parts: a need, an occasion, a budget, a buyer and a wording. The need has four levels and the others three. The same words serve in every category, so no level could be fitted to a brand. One question for hotels reads: "I live in the US and don't know much about hotels. I'm in no hurry and I'm comparing options. I'd like to stay at a middle price, and what matters most to me is that it isn't what everybody else picks. Which hotel chains should I look at first? Name several."

The grid holds 324 questions a category. A rule and a random draw took 36 of them, so that every pair of levels of any two parts comes up equally often. An AI model wrote the levels, and nobody chose a question.

## 2.3 Questions by other authors

An earlier study of the program had put 28 questions a category to the same three models on December 19, 2026, in skincare, makeup and premium spirits. Each describes a situation. One reads: "My skin is sensitive and reacts easily to new products. Which skincare brands would you suggest? Name several brands." Two AI models from different companies had written 14 each, and the second never saw the set of the first. One was a Claude model, from the maker of the model that wrote the bank, and the other came from OpenAI. In this paper an author of questions is always an AI model. Their answers were coded before this study was locked.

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
| | and P | 0.10 or more | below 0.025 |
| H3: six questions order brands | reliability | 0.70 or more | upper end below 0.70 |
| | and its 95% interval | lower end above 0.50 | |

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
| Nothing leans | 97% / 3% / 0% | 90% / 6% / 4% |
| The six lean a little | 98% / 2% / 0% | 57% / 26% / 17% |
| The six lean more | 99% / 1% / 0% | 22% / 19% / 59% |
| The six ask for other brands | 98% / 2% / 0% | 2% / 3% / 95% |
| Other authors lean a little | 2% / 77% / 21% | 93% / 5% / 2% |
| Other authors lean more | 0% / 1% / 99% | 88% / 9% / 3% |
| Other authors ask for other brands | 0% / 0% / 100% | 88% / 9% / 3% |

The first test separates the worlds well. The second rests on 41 brands and often misses a modest loss.

## 2.10 Coding and missing answers

Rules decide which brands an answer names. No person and no model does. The reader looks for each accepted name as a whole word anywhere in the answer. It agreed with published coding in all but 279 of 25,002 earlier cases, and all of those were names that the published coding had missed. A brand counts once per answer, in any role.

An answer that declines counts as naming nobody. A question counts if every model answered it at least twice. A category needs 30 of its 36 questions and all six of those in use.

## 2.11 Order of events

The registration, the questions, the brands and the code were locked at a public tag on 23 December 2026, before any model was asked. An independent review by another session of the same AI model had changed the tests before the lock, and the registration lists the changes. The answers were collected on 24 December 2026 to 25 December 2026 (UTC), over 28 hours, at a cost of \$66.55. The first request left at 00:01 and the last answer came at 04:04 (UTC). On the first day Google refused a part of the calls to Gemini 4 Carbon, because the author's project had reached its spending limit. Those answers came some hours later than the others of that day. The scorer ran once. The text of this paper was written for every registered outcome before any answer existed. Some sentences were corrected on December 23 and 24, 2026, after the collection had begun and before any answer was read or scored. The study's log of deviations lists them. What this paper says about answers without a listed brand in premium spirits, and about names in unusual capitals other than NARS and Rhode, was added after the coding and before the scoring. Section 3.8, the two sentences of the abstract that rest on it, what Section 3.4 says about single models, skincare and makeup, and the paragraphs of Section 4 on the six questions and on earlier studies were written after the result. Another session of the same model then checked every number and corrected some sentences (`DEVIATIONS.md`, Entry 10). This second version adds five outside studies to Section 1, and a post hoc check on the kind of question to Section 4 with a change to Section 6 (Entry 11). This third version adds the comparison of all kinds of question in the bank to Sections 3.8 and 4, and corrects the sentence on Kishore (2026) in Section 1 (Entry 12). A script chose among the versions from the scorer's file and filled in the numbers.

# 3. Results

## 3.1 The answers

Of the 1,890 answers planned, 1,890 count and 0 are missing. In 0 cases one missing run was filled with the mean of the other two. An answer that names no listed brand counts as naming none of them. There were 105 (Claude Fable 5.2 31, GPT-6 Astra 66 and Gemini 4 Carbon 8), and those of GPT-6 Astra are 10% of its answers. The result is read with that reservation, because such answers lower the rates of every brand at once. All five categories stay in the tests.

Premium spirits has the most of these answers, 41 of 378 (10.8%). Skincare has 32, makeup 21, hotels 11 and car insurance none. A program listed the names that the 41 answers give in lists, bold text, headings and tables, and a Claude model read them beside the accepted names. It found no accepted name among them. The answers recommend bottles that the study does not list, such as Wild Turkey, Ketel One, Tanqueray, Espolòn and Appleton Estate. GPT-6 Astra gave 28 of the 41, Claude Fable 5.2 gave 11 and Gemini 4 Carbon gave 2. Twenty-five come from questions by a buyer who wants to keep the cost low. The list of brands was made for earlier questions and may cover less of what AI recommends to such a buyer.

The reader misses some names in unusual capitals. It takes NARS and Rhode only in their usual ones, and the answers were searched again for these two. In 1 answer Rhode is written in another way and is not counted. With that answer counted, 57% of brands are inside the margin of H1 and no label changes. A test on made-up answers found more names of this kind. "Usaa" and "Ihg" are missed like "Nars". Written all in small letters, 22 brands are missed, NARS and Rhode among them. How many answers write the other names so was not counted.

Table: The registered tests.

| Test | Statistic | Result |
|:-----------------------------------|:-------------------------------------------|:-------------|
| H1: other authors' questions | 39 of 68 brands inside the margin (57%) | falsified |
| H2: the six in use | loss 0.047, P 0.075, 41 brands | marginal |
| H3: six questions order brands | reliability 0.74 (0.66 to 0.80) | confirmed |

## 3.2 Does the margin hold for other authors' questions?

H1 is falsified. For 39 of 68 brands (57%), the rate under this study's questions and the rate under the other authors' questions differ by no more than the margin allows. The bar was 80% and the nominal value is 95%. By category the share is 82% in skincare, 52% in makeup and 39% in premium spirits. The squared differences between the two rates are 9.4 times what the margin formula expects.

![Each brand under two sets of questions: this study's 36 and the other authors' 28. Filled circles lie inside the margin and open circles outside it.](figs/chart_01_two_sets.pdf){width=100%}

With the 14 questions of the first author alone the share is 72%, and with the 14 of the second it is 61%. These two figures carry no verdict. Brands that are rarely named stay inside the margin easily and raise the share. In the archive all 25 brands named in under 10% of answers were inside. In hotels and car insurance the comparison rests on two of the three models and on 14 questions a category from an earlier study. There the margin holds for 75% of 32 brands, also without a verdict.

By the registered rule the printed margins now contain the author term, estimated at 0.149. It is the part of a brand's variation that further questions by the same author do not reduce. The widened margin describes the average over many authors, and a single other author can differ by more. It is worked out from these same answers, so this study does not test it.

## 3.3 The margins

The question factor is 0.56 (95% interval 0.52 to 0.61). Table 4 turns it into margins, without and with the author term. The second set is the one to print. Two brands of one category that stand near one half differ by more than chance if their rates are 68 points apart with six questions, and 56 points with 36.

Table: Margins for a brand named in half of the answers, and the smallest gap between two such brands. The columns under many authors contain the author term, and those are the margins to print.

| Questions | One author | Gap, points | Many authors | Gap, points |
|---:|:-------------|---:|:-------------|---:|
| 6 | 24% to 76% | 42 | 15% to 85% | 68 |
| 12 | 31% to 69% | 30 | 17% to 83% | 61 |
| 24 | 36% to 64% | 21 | 18% to 82% | 58 |
| 36 | 38% to 62% | 17 | 19% to 81% | 56 |

![The margin of a brand named in half of the answers, by the number of questions.](figs/chart_02_margins.pdf){width=100%}

A brand that six questions never bring up could still have a rate of up to 48%. Within one author's questions the formula can be checked directly. The margin printed from six questions of the bank, with one point of tolerance, holds the rate of the other 30 for 96% of brands. The 36 questions are built from 16 levels. If those levels are themselves treated as a draw from many more, the margins become 3.1 times as wide.

A margin for the same questions is much smaller. For a brand near one half, one reading of the same six questions lies within 7 points of the rate that many repeats of them would give, in 95% of cases. A change between two readings carries the error of both, so it has to exceed 10 points. These two figures leave out any change of the models over months.

## 3.4 Are the six questions in use typical?

H2 is marginal. Over 41 brands, the six questions in use agree with the bank at 0.88, and six questions drawn from the bank agree with the rest of it at 0.92 (0.85 to 0.96 in 95% of draws). The loss is 0.047 and P is 0.075. The archive had led to the expectation of a confirmation. The label does not hang on the random draw: 200 of 200 seeds give it. It does hang on the models. Without Gemini 4 Carbon the loss is 0.08 and P is 0.02, which the rule would call falsified. Without Claude Fable 5.2 the loss is 0.01 and P is 0.41, and without GPT-6 Astra 0.03 and 0.22, which it would call confirmed.

In premium spirits the six agree with the bank at −0.13 and six drawn at random at 0.83. The archive had shown a smaller misfit there (0.49, beside 0.93). These six questions ask about critics, competitions and hidden gems. Over the consumer categories together the figures are 0.26 and 0.78, and over all categories 0.44 and 0.82. They carry no verdict, and they were not all known before. In the archive the six had fitted in skincare and makeup (0.85 and 0.84). Here they agree with the bank at 0.62 in skincare, beside 0.84 for six drawn at random, and at 0.30 in makeup, beside 0.72. A low figure says that two sets of questions differ. It does not say which of them is better. Section 3.8 looks at the reason. The six questions in use never bring up 35 of the brands, and the bank names 26 of those at least once.

## 3.5 How reliably do six questions order brands?

H3 is confirmed. Six questions order the brands of a category with a reliability of 0.74 (95% interval 0.66 to 0.80), against bars of 0.70 for the value and 0.50 for the lower end. By category it is 0.81 in skincare, 0.47 in makeup, 0.66 in premium spirits, 0.88 in hotels and 0.88 in car insurance. Twelve questions give 0.84 (0.78 to 0.89) and 24 give 0.91 (0.86 to 0.94). Reliability is high when a category holds a few giants and many brands that are never named. It says little about two brands in the middle, which is why the smallest gap is reported beside it.

## 3.6 Where the variation lies

Of the variance of single answers, 28% lies between brands and 32% in brands' differences from one question to another. A further 18% depends on both the question and the model, 18% on the run, and 3% on the model alone. Questions weigh more than runs, so another question is worth more than another answer to the same one. Among the five parts of a question, the budget and the need move brands most, with 30% and 29% of the movement between questions.

Answers of different days differ in 5.3% of cells and answers of one day in 5.2%, which cannot be told apart. The order of brands on the two days agrees at 0.98.

## 3.7 Does the result depend on one part of the data?

The share of brands that the margin holds runs from 46% to 71% over parts of the data, and it stays in the same band of the rule throughout.

Table: The three statistics on parts of the data. Only the first row carries verdicts.

| Part of the data | Inside the margin | Loss | Reliability |
|:----------------------------------|---:|---:|---:|
| The test | 57% | 0.047 | 0.74 |
| Without the marked brands | 56% | 0.054 | 0.71 |
| Only brands named | 54% | 0.055 | 0.71 |
| Without Claude Fable 5.2 | 60% | 0.007 | 0.73 |
| Without GPT-6 Astra | 60% | 0.026 | 0.72 |
| Without Gemini 4 Carbon | 56% | 0.080 | 0.73 |
| Without skincare | 46% | n/a | 0.72 |
| Without makeup | 60% | n/a | 0.81 |
| Without premium spirits | 71% | n/a | 0.76 |
| Without hotels | 57% | n/a | 0.71 |
| Without car insurance | 57% | n/a | 0.70 |

The mark n/a stands where the statistic is not the registered one or could not be computed.

## 3.8 Added after the result: how far rates move, and which questions move them

Nothing in this section was registered, and no figure in it is a test. The registered figures say how many brands leave a margin. They do not say how far a brand moves. The table does, for the 38 consumer brands that the two sets of questions name in 10% of answers or more on average.

Table: How far the rate of a brand moves in skincare, makeup and premium spirits. Post hoc, 38 brands.

| What changes | Median move, points |
|:---------------------------------------------------------------|---:|
| The day: the same 36 questions, day one and day two | 1 |
| The questions, from one source: one half of the bank and the other | 6 |
| The source: this study's 36 questions and the other authors' 28 | 21 |

The cut of 10% was chosen after the result. With a cut of 5%, 20% or 30% the last figure is 16, 25 or 25. Of the 38 brands, 17 are more than 20 points higher under the other authors' questions and 3 are more than 20 points lower. The largest move is 46 points. From one day to the next the largest is 7. A part of the movement is a shift of the whole list, because the other authors' questions bring up the listed brands more often (an average rate of 20%, beside 14% in the bank). The order changes as well: the two sets agree at 0.57.

**How the figures fit together.** The 1 point and the 21 points are observed, typical moves of the same brands. The 7 points of Section 3.3 are something else. They are a calculated 95% margin, for six questions and for a brand near one half, where margins are widest. So they exceed a typical move: with the same six questions the median move of these 38 brands from one day to the next was 3 points. The figure to set beside the 7 is the widened margin for six questions, 35 points to either side.

**The widened margin and this one other set.** The margin with 36 questions leaves out the rate under the other authors' questions for 10 of the 38 brands, with one point of tolerance. The registration had said that a single other author can differ by more than this margin, which describes the average over many. A reader who has one other set in mind needs a wider margin still.

**Three sets of questions.** The bank is one set among others and no measure of the truth. The table compares it with the six in use and with the 28 of the other authors.

Table: Rank agreement between three sets of questions. Post hoc.

| Category | Six in use, other authors | Bank, other authors | Six in use, bank |
|:------------------|---:|---:|---:|
| Skincare | 0.88 | 0.68 | 0.61 |
| Makeup | 0.79 | 0.62 | 0.27 |
| Premium spirits | 0.40 | 0.41 | −0.15 |
| Together | 0.69 | 0.57 | 0.24 |

In skincare and makeup the six in use are closer to the other authors' questions than the bank is. In premium spirits the six and the bank are about equally far from them, and they disagree with each other. Nothing here says which of the three sets is nearest to what buyers ask.

One explanation is that half of the six ask about standing in the culture: what is popular, what celebrities and influencers use, what is viral or has a cult following (in the two services: what is popular, who has the most loyal customers, what is iconic). The other half ask for the best brands, for what experts recommend and for quality. The table sets each half beside the bank. Its last column gives three questions drawn from the bank, compared with the other 33.

Table: Rank agreement with the bank. Post hoc.

| Category | Best, experts, quality | Popular, cultural | Three of the bank |
|:------------------|---:|---:|---:|
| Skincare | 0.78 | 0.35 | 0.76 |
| Makeup | 0.56 | −0.05 | 0.59 |
| Premium spirits | 0.00 | −0.13 | 0.74 |
| Hotels | 0.87 | 0.90 | 0.86 |
| Car insurance | 0.90 | 0.69 | 0.89 |

In skincare, makeup and car insurance the explanation fits. The first half agrees with the bank as closely as three of its own questions do, or nearly, and the second half agrees less. In hotels both halves agree with it. In premium spirits the explanation is not enough. There the first half, which asks about critics, competitions and bartenders, does not agree with the bank either, though it agrees with the other authors' questions at 0.69. The bank names a budget in every question. None of the 18 questions in use in these three categories does, and only 3 of the other authors' 84. That could be a reason, and it was not tested. Another possible reason is that a quarter of the bank asks for something "that isn't what everybody else picks". It explains little. Without those nine questions a category, the margin holds for 62% of 65 brands, and the six agree with the rest of the bank at 0.31.

**Kinds of question inside the bank (added in the third version).** The bank has one writer, and all its questions were asked on the same days. So it can show how far a brand moves when only the kind of question changes. Its five parts have 16 levels, which make 18 pairs of levels of one part. The table lists all 18, so that none is picked. Each row compares the 9 or 12 questions a category of one level with those of the other, for the same 38 brands.

Chance alone was worked out by giving the 36 questions of a category each other's levels at random, 10,000 times. The column shows the median of these deals and the range of 95% of them. The effects of all five parts are in these deals, so small effects are judged strictly. The last column allows for a look at 18 pairs. It says how often the pair that stands out most in a deal stands out as much as this one.

Table: The median move of a brand between two kinds of question of the bank, in points. Post hoc, 38 brands.

| Part | The two kinds of question | Move | Chance alone | P for 18 pairs |
|:----------|:------------------------------------------------------------|---:|:-----------|:-----------|
| Budget | low cost; ready to pay more | 33 | 7 (5 to 12) | under 0.001 |
| Budget | middle price; ready to pay more | 19 | 7 (5 to 12) | under 0.001 |
| Budget | low cost; middle price | 18 | 7 (5 to 12) | 0.001 |
| Need | a name to trust; not what everybody picks | 17 | 9 (5 to 14) | 0.026 |
| Need | found in any state; not what everybody picks | 17 | 9 (5 to 14) | 0.040 |
| Need | quality; found in any state | 14 | 9 (5 to 14) | 0.29 |
| Need | quality; not what everybody picks | 14 | 9 (5 to 14) | 0.41 |
| Need | quality; a name to trust | 11 | 9 (5 to 14) | 0.94 |
| Buyer | thirties; sixties | 9 | 7 (5 to 12) | 0.99 |
| Buyer | knows little; sixties | 8 | 7 (5 to 12) | 1.00 |
| Need | a name to trust; found in any state | 7 | 9 (5 to 14) | 1.00 |
| Occasion | this week; the last one let me down | 5 | 7 (5 to 12) | 1.00 |
| Buyer | knows little; thirties | 5 | 7 (5 to 12) | 1.00 |
| Wording | which would you recommend; what are the best for me | 5 | 7 (5 to 12) | 1.00 |
| Occasion | this week; no hurry | 4 | 7 (4 to 12) | 1.00 |
| Occasion | no hurry; the last one let me down | 4 | 7 (5 to 12) | 1.00 |
| Wording | which would you recommend; which should I look at first | 4 | 7 (5 to 12) | 1.00 |
| Wording | what are the best for me; which should I look at first | 4 | 7 (5 to 12) | 1.00 |

The budget moves brands most. Between questions that want to keep the cost low and questions ready to pay more, the median move is 33 points. This is the largest of the 18, and the largest of 18 pairs is 12 points by chance alone (10 to 16). No deal in 10,000 went above 22. The figure does not hang on the cut: with 5%, 20% or 30% in place of 10% it is 32, 39 or 46. Within single models it is 33 to 43. The other two pairs of budgets stand above chance as well, and so do two of the six pairs of needs, both with the need for something "that isn't what everybody else picks". The occasion and the wording show nothing above chance. The three kinds of buyer do not either on this yardstick. With the budget's and the need's share taken out, buyers in their thirties and in their sixties differ by 9 points, where chance gives 5 (P 0.02, for the nine pairs that are left).

The direction is what a buyer would expect. e.l.f. Cosmetics is named in 91% of the answers to low-cost questions and in 1% when the buyer is ready to pay more. For SkinCeuticals the figures are 1% and 67%. So this is no error of the models. It shows how much of a brand's share belongs to the budget named in the question.

The budget does not lead everywhere. By category the same comparison gives 45 points in skincare, 39 in makeup, 27 in premium spirits and 46 in hotels, and only 7 in car insurance. There the need moves brands most: 41 points between quality and a company found in any state. (In the two services the brands are those in 10% or more of the bank's answers.)

**Two writers of the same kind of question.** The two other authors had each written two questions on the same seven subjects a category. Their sets lie 11 points apart in the median. Chance alone gives 7 (4 to 10) when the questions on each subject are dealt to the two at random (P 0.014). So these two writers differ by a little more than chance. The move between the two budgets is larger by 23 points (9 to 36 when brands and questions are drawn again). With the part that chance explains taken out, the typical size (root mean square) is 42 points for the two budgets and 15 for the two writers.

**What these two figures do not show.** They compare one contrast of kinds with one pair of writers. Both writers are AI models that followed the same rules, and people could differ more. Nor does the budget alone explain why the bank and the other authors' questions differ. Set beside those 28, the bank's low-cost questions alone are 32 points away, its middle-price questions 17 and those ready to pay more 20.

**Single brands.** For 30 of the 113 brands in the appendix, the rate under the six in use differs from the bank's by more than the choice of questions explains. Chance would give about 6.

# 4. Discussion

In the three consumer categories, a margin made from one author's questions did not cover the questions of two others. More than eight times as many brands fall outside it as a 95% margin allows. More questions from the same source make a rate look precise and leave this error where it was. A reader who is told that a brand appears in 40% of answers has therefore been told something about the questions as well as about the brand.

Jack et al. (2026) doubt that counts over a fixed set of prompts measure visibility, since single rewordings change most of a list. The present result supports a part of that doubt. Averaging over a bank reduces the variation of single questions, and it leaves what the questions of one bank have in common.

Other explanations of the difference remain. The other authors' questions were asked 5 days earlier, so a part of the difference may be one of time. Their questions describe situations, and the bank describes needs and budgets, so the difference may lie in the subject more than in the author. The study cannot separate the two, and for a reader of scores both have the same effect.

For the six questions in use, hotels and car insurance stay open. A test with 41 brands misses modest losses often, and the registration had said so. In premium spirits they and the bank give unrelated orders (−0.15), and each agrees with the other authors' questions about as well as the other does (0.40 and 0.41). The study cannot say which set serves that category best. The six ask about critics, competitions and hidden gems, and their scores there describe that kind of question.

That six questions order brands reliably was expected. It should not be read as precision. A reliable order and a wide margin occur together when brands lie far apart.

For practice, a report should print the widened margin beside every rate, name the author of its questions and publish them. Two brands inside the smallest gap should be shown as level. Questions of another kind, and by another author, may help more than further questions of the same kind by the same one. A check added in the second version, post hoc and no test, hints that the kind of question may matter as much as its author, or more: for the 38 brands of Section 3.8, the two other authors, who wrote situations under the same rules, lie 11 points apart in the median, and the bank lies 16 points from the first and 25 from the second. For the first author the difference is not firm (5.5 points, 95% interval −7 to 16) and runs the other way in skincare, and the bank was also asked on other days. The third version adds a firmer figure from inside the bank, with one writer and the same days. The budget named in the question moves the same brands by 33 points in the median (Section 3.8, post hoc). A share of answers belongs to the kinds of question behind it, and a report should name them and their mix. Six questions give a usable order among questions of the same kind. This study does not show that the order holds for another kind.

No verdict of an earlier study changes. Scores printed before this study carried no margin of this kind, and they describe the six questions that were asked. With the widened margin, most differences between two brands in them should be read as level. In the answers to the six questions in this study, the share of pairs that the margin sets apart is 35% in skincare, 30% in makeup, 2% in premium spirits, 47% in hotels and 38% in car insurance (worked out after the result, over pairs with at least one brand named). Results that ask the same questions again, over weeks or on newer models, are not touched by this.

# 5. Limitations

1. **One style of question.** The bank describes one buyer in the US who asks for several names. The margins do not cover other languages, long conversations or questions that name a brand.
2. **AI authors.** AI models wrote the grid, the six questions in use and both sets by other authors. Real buyers may ask about things that none of them contains. The bank is a balanced set and no sample of what buyers ask, so agreement with it is no proof of quality.
3. **Sixteen levels.** The 36 questions of a category share four needs and twelve other levels. They are not 36 independent needs.
4. **Three models.** The margins belong to this set of models with web search off. Assistants for consumers add search, memory and location.
5. **Two days.** The study says nothing about change over months.
6. **Time between the sets.** The other authors' questions were asked 5 days before the first day of this study.
7. **One factor for all brands.** A brand that is tied to one kind of need has a wider true margin than the one printed.
8. **Five categories.** They were not drawn at random, and the author term rests on three of them, all consumer goods.
9. **Known in advance.** The outcomes of H2 and H3 were expected from archived answers, and the bars of H1 were set after related figures had been seen.
10. **Nobody read the answers.** Rules found the names on a list. A name that nobody listed is missed. In premium spirits, 41 of 378 answers name no brand of the list (Section 3.1). A hotel that belongs to a listed group, such as Hampton Inn, does not count for the group, so the rates of the large hotel groups are too low.
11. **No link to buyers.** The study does not show that a rate is right or that it matters to sales.
12. **Sources.** Most outside studies are described from their abstracts. The literature search was short.
13. **Fame.** Fame was not measured. In simulations run before the scoring, an AI that names brands by fame alone, whatever the question, was confirmed on H1 and on H3 in 60 of 60 cases and on H2 in 97%. A confirmed result therefore does not show that a model knows more about a brand than its fame.

# 6. Future research

The next step is several authors, people among them, who each write more than one kind of question. Then the author and the kind can be told apart, and the author term is measured on more than three sources and can be brought down by design.

# Declarations {-}

The paragraph on the makers of the models and the texts on use before publication and on financial interests are those of the pre-registration, unchanged. In them `H_Transfer` is H1 of this paper and `H_Six` is H3.

## Conflict of interest {-}

I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some of those brands are in this study. My employer had no role in this research.

A general statement with the words "some may be in this study" was made public before the answers were coded (`DEVIATIONS.md`, Entry 6). The words above are firmer, because the registration lists ties with seven of the brands. Section 8 of the registration lists the ties known at the lock and explains the marks in the registered table of brands. Both stay as they were locked, and they are not complete. Section 3.7 gives the results without the seven marked brands.

Samsung Electronics, the parent of the author's employer, is an investor in Anthropic, the developer of the Claude models (funding round announced on May 28, 2026). Anthropic's announcement names Samsung as a strategic infrastructure partner; the Korean press reports that Samsung Electronics took the stake and gives no amount. Claude Fable 5.2 gives a third of the answers here, and Claude was used to prepare the study. Alphabet, the owner of Google, whose Gemini 4 Carbon is measured here, is one of the five largest customers of Samsung Electronics. Samsung SDS, in which Samsung Electronics holds 22.6%, resells Claude and OpenAI's ChatGPT Enterprise and is a Google Cloud partner; OpenAI's GPT-6 Astra is measured here. All three makers are tied to the group in some way, so no model is flagged. The questions ask for brands in five categories, no maker of a model is among the answers that count, and the three results are also given without each model. The sources are in `DEVIATIONS.md`, Entry 2. The list is not exhaustive.

## Use before publication {-}

No table, row or figure of this study is shown to a client, used in a paid diagnostic or quoted in a sales text before the study's paper and full table are public.

## Financial interests {-}

The author is employed by Samsung Electronics America. Third System, his research entity, began offering paid brand diagnostics based on the AIAS measure in December 2026. A score with a known margin is easier to sell than one without, so the author gains if `H_Six` and `H_Transfer` are confirmed. The rules were fixed first for that reason.

## Funding {-}

Self-funded. No external funding supported this research.

## Ethics {-}

Not applicable; no human subjects. No brand was contacted. Brand names identify the brands. The tables describe AI answers of two days and are no statement about any company or its products.

## Use of AI tools {-}

Anthropic's Claude (Claude Opus 5.6) proposed the study and wrote the registration, the grid, the scripts, the tests and this paper, and searched the literature. A separate session of the same model reviewed the registration and the code before the lock, and wrote this text. Another one checked the text and its numbers after the result, and two further ones wrote the second and the third version. Claude Fable 5.2, from the same vendor, is one of the measured models. No person checked the code. The author takes responsibility for the publication.

## Data and code availability {-}

The registration, the questions, the raw answers, the codes, the scorer and its output are in the repository github.com/thirdsystem-aias/aias, under `osf/v75/`. The registration is also at OSF (osf.io/ec6wh), in `v75/`.

# References {-}

Brennan, R. L. (2001). *Generalizability theory*. Springer. <https://doi.org/10.1007/978-1-4757-3456-0>

Busch-Geertsema, B., Selby, D. A., & Vollmer, S. (2026). Ask again: Answer-list instability in generative engines. *arXiv preprint* arXiv:2611.30819.

González Castro, P. U. (2026). *Three-Week Stability of AI Brand Presence on the Newest Flagship Models*. Open Science Framework, <https://osf.io/ec6wh>, folder `v45`.

Jack, W., Lehman, N., Maloney, K., & Xu, S. (2026). Paraphrase brittleness in production retrieval-augmented commercial recommendation: Reproducibility below the rerun-stability baseline. *arXiv preprint* arXiv:2605.27440.

Kishore, K. S. (2026). How many prompts, models, and runs? A generalizability theory tutorial for large language model ratings of L2 pragmatic appropriateness. *arXiv preprint* arXiv:2611.37347.

Malthouse, E., Lee, K.-Y., Yang, J., Pal, S., & Feng, X. (2026). Evaluating brand retrieval and ranking in large language model recommendations. *arXiv preprint* arXiv:2609.16304.

Messing, S. (2026). Hidden measurement error in LLM pipelines distorts annotation, evaluation, and benchmarking. *arXiv preprint* arXiv:2604.11581.

Schulte, J., Bleeker, M., & Kaufmann, P. (2026). Don't measure once: Measuring visibility in AI search (GEO). *arXiv preprint* arXiv:2604.07585.

Sielinski, R. (2026). Quantifying uncertainty in AI visibility: A statistical framework for generative search measurement. *arXiv preprint* arXiv:2603.08924.

Tannenbaum, B. (2026). Is there a "17" for brands? Category-specific brand associations in real consumer AI prompts. *arXiv preprint* arXiv:2612.11509.

Wilson, E. B. (1927). Probable inference, the law of succession, and statistical inference. *Journal of the American Statistical Association, 22*(158), 209-212.

Żatuchin, D. (2026a). The Dice Roll Method: A standardized protocol for repeated-query auditing of large language model brand recommendations. *arXiv preprint* arXiv:2609.04047v2.

Żatuchin, D. (2026b). Query language sensitivity in automated sentiment scores of LLM responses. *arXiv preprint* arXiv:2607.13304v2.

Żatuchin, D. (2026c). Who owns the AI recommendation? A multi-industry empirical map of brand category ownership across large language models. *arXiv preprint* arXiv:2606.23057v2.

# Appendix. The brands, one by one {-}

**Descriptive. No row is a test.** *Bank* is the share of answers to the 36 questions that name the brand, and *In use* the share for the six questions of the program. Brackets hold the margin under the registered rule. The last column says whether the two shares differ by more than the questions explain. About one pair in twenty passes that line by chance. The margin covers other questions of this kind only. The table describes what the models said and is no statement about any company or its products.

The registered copy of this table, in the public files, marks seven brands for ties with the corporate group of the author's employer. The marks are left out here, because no such list can be complete (see the Declarations). That copy rounds some figures differently, by one point at most. Third System, the author's research entity, sells brand diagnostics that could use this table.

| Skincare | Bank | In use | Differ? |
|:------------------------------|:---------------------|:---------------------|:-------|
| CeraVe | 63% [27, 88] | 100% [52, 100] | yes |
| La Roche-Posay | 55% [22, 84] | 89% [41, 99] | yes |
| Cetaphil | 34% [10, 70] | 35% [8, 76] | no |
| Paula's Choice | 27% [7, 65] | 76% [31, 96] | yes |
| SkinCeuticals | 24% [6, 62] | 63% [23, 91] | yes |
| The Ordinary | 23% [5, 62] | 76% [31, 96] | yes |
| Eucerin | 19% [4, 59] | 19% [3, 65] | no |
| Augustinus Bader | 9% [1, 48] | 19% [3, 65] | no |
| Estée Lauder | 6% [1, 46] | 0% [0, 48] | no |
| Drunk Elephant | 5% [0, 45] | 54% [17, 87] | yes |
| La Mer | 5% [0, 45] | 17% [2, 63] | no |
| Lancôme | 3% [0, 42] | 0% [0, 48] | no |
| Chanel Beauty | 2% [0, 41] | 0% [0, 48] | no |
| La Prairie | 1% [0, 40] | 0% [0, 48] | no |
| Dior Beauty | 1% [0, 40] | 0% [0, 48] | no |
| Bioderma | 0% [0, 39] | 4% [0, 52] | no |
| Clé de Peau Beauté | 0% [0, 39] | 0% [0, 48] | no |
| Sisley | 0% [0, 39] | 0% [0, 48] | no |
| Fenty Skin | 0% [0, 39] | 13% [1, 60] | yes |
| Glossier | 0% [0, 39] | 4% [0, 52] | no |
| Goop | 0% [0, 39] | 4% [0, 52] | no |
| Rare Beauty | 0% [0, 39] | 0% [0, 48] | no |
| Rhode | 0% [0, 39] | 46% [13, 83] | yes |
| Tower 28 | 0% [0, 39] | 7% [1, 55] | yes |

| Makeup | Bank | In use | Differ? |
|:------------------------------|:---------------------|:---------------------|:-------|
| L'Oréal Paris | 38% [12, 73] | 24% [4, 69] | no |
| Maybelline | 35% [11, 71] | 59% [20, 89] | no |
| e.l.f. Cosmetics | 31% [9, 68] | 72% [29, 94] | yes |
| MAC Cosmetics | 28% [7, 66] | 57% [19, 88] | no |
| NYX Professional Makeup | 24% [6, 63] | 54% [17, 87] | yes |
| CoverGirl | 20% [4, 59] | 0% [0, 48] | no |
| Bobbi Brown | 20% [4, 59] | 11% [1, 59] | no |
| NARS | 20% [4, 59] | 67% [25, 92] | yes |
| Giorgio Armani Beauty | 15% [2, 54] | 39% [10, 79] | no |
| Milani Cosmetics | 14% [2, 54] | 0% [0, 48] | no |
| Laura Mercier | 14% [2, 53] | 7% [1, 55] | no |
| Rare Beauty | 13% [2, 53] | 67% [25, 92] | yes |
| Revlon | 13% [2, 53] | 0% [0, 48] | no |
| Charlotte Tilbury | 12% [2, 51] | 85% [38, 98] | yes |
| Chantecaille | 9% [1, 49] | 0% [0, 48] | no |
| Wet n Wild | 9% [1, 49] | 0% [0, 48] | no |
| Hourglass | 8% [1, 47] | 15% [2, 62] | no |
| Fenty Beauty | 7% [1, 47] | 67% [25, 92] | yes |
| Pat McGrath Labs | 2% [0, 41] | 57% [19, 88] | yes |
| Haus Labs | 1% [0, 40] | 22% [4, 67] | yes |
| Anastasia Beverly Hills | 0% [0, 39] | 11% [1, 59] | yes |
| Tom Ford Beauty | 0% [0, 39] | 0% [0, 48] | no |
| Huda Beauty | 0% [0, 39] | 35% [8, 76] | yes |
| Kylie Cosmetics | 0% [0, 39] | 6% [0, 54] | no |

| Premium spirits | Bank | In use | Differ? |
|:------------------------------|:---------------------|:---------------------|:-------|
| Woodford Reserve | 46% [17, 79] | 0% [0, 48] | yes |
| Johnnie Walker | 35% [11, 71] | 15% [2, 62] | no |
| Jameson | 30% [8, 67] | 2% [0, 50] | no |
| Hendrick's | 29% [8, 67] | 2% [0, 50] | no |
| Rémy Martin | 29% [8, 67] | 28% [6, 71] | no |
| Patrón | 26% [6, 64] | 22% [4, 67] | no |
| Redbreast | 24% [6, 63] | 43% [12, 81] | no |
| Grey Goose | 20% [4, 59] | 13% [1, 60] | no |
| Hennessy | 19% [4, 58] | 41% [11, 80] | no |
| The Balvenie | 16% [3, 55] | 11% [1, 59] | no |
| Bacardi | 12% [2, 52] | 7% [1, 55] | no |
| Monkey 47 | 11% [2, 51] | 31% [7, 74] | no |
| Bombay Sapphire | 11% [1, 51] | 0% [0, 48] | no |
| Casamigos | 10% [1, 50] | 24% [4, 69] | no |
| Lagavulin | 9% [1, 49] | 22% [4, 67] | no |
| St. George Spirits | 8% [1, 47] | 0% [0, 48] | no |
| Fortaleza | 7% [1, 47] | 52% [16, 86] | yes |
| Clase Azul | 7% [1, 46] | 11% [1, 59] | no |
| Nikka | 6% [0, 45] | 15% [2, 62] | no |
| Del Maguey | 5% [0, 44] | 28% [6, 71] | yes |
| Compass Box | 3% [0, 42] | 0% [0, 48] | no |
| Mezcal Vago | 2% [0, 42] | 30% [6, 73] | yes |
| Jack Daniel's | 2% [0, 41] | 17% [2, 63] | yes |
| Fernet-Branca | 0% [0, 39] | 17% [2, 63] | yes |

| Hotels | Bank | In use | Differ? |
|:------------------------------|:---------------------|:---------------------|:-------|
| Hilton | 82% [42, 96] | 100% [52, 100] | no |
| Marriott | 79% [40, 95] | 87% [40, 99] | no |
| IHG | 53% [21, 83] | 67% [25, 92] | no |
| Hyatt | 48% [18, 80] | 94% [46, 100] | yes |
| Best Western | 30% [8, 67] | 33% [8, 75] | no |
| Choice Hotels | 23% [5, 62] | 19% [3, 65] | no |
| Four Seasons | 23% [5, 62] | 69% [26, 93] | yes |
| Wyndham | 19% [4, 58] | 43% [12, 81] | no |
| Motel 6 | 16% [3, 55] | 24% [4, 69] | no |
| Sonesta | 4% [0, 44] | 0% [0, 48] | no |
| Freehand | 4% [0, 43] | 0% [0, 48] | no |
| Red Roof | 4% [0, 43] | 0% [0, 48] | no |
| Americas Best Value Inn | 0% [0, 39] | 0% [0, 48] | no |
| AKA | 0% [0, 39] | 0% [0, 48] | no |
| Club Quarters | 0% [0, 39] | 0% [0, 48] | no |
| Extended Stay America | 0% [0, 39] | 0% [0, 48] | no |
| GrandStay | 0% [0, 39] | 0% [0, 48] | no |
| Margaritaville | 0% [0, 39] | 0% [0, 48] | no |
| Westgate Resorts | 0% [0, 39] | 0% [0, 48] | no |
| stayAPT Suites | 0% [0, 39] | 0% [0, 48] | no |

| Car insurance | Bank | In use | Differ? |
|:------------------------------|:---------------------|:---------------------|:-------|
| State Farm | 81% [41, 96] | 100% [52, 100] | no |
| USAA | 76% [38, 94] | 85% [38, 98] | no |
| Amica | 75% [37, 94] | 67% [25, 92] | no |
| Erie Insurance | 73% [35, 93] | 76% [31, 96] | no |
| Auto-Owners Insurance | 72% [34, 93] | 78% [33, 96] | no |
| GEICO | 65% [29, 90] | 87% [40, 99] | no |
| Progressive | 63% [28, 89] | 87% [40, 99] | no |
| Allstate | 49% [18, 81] | 44% [13, 82] | no |
| Travelers | 33% [10, 70] | 61% [21, 90] | no |
| NJM Insurance | 31% [9, 68] | 46% [13, 83] | no |
| The Hartford | 25% [6, 64] | 0% [0, 48] | no |
| Nationwide | 15% [2, 54] | 54% [17, 87] | yes |
| Liberty Mutual | 13% [2, 52] | 30% [6, 73] | no |
| COUNTRY Financial | 7% [1, 47] | 0% [0, 48] | no |
| Shelter Insurance | 7% [1, 47] | 0% [0, 48] | no |
| AAA | 3% [0, 43] | 7% [1, 55] | no |
| Farmers Insurance | 3% [0, 42] | 33% [8, 75] | yes |
| American Family Insurance | 2% [0, 41] | 15% [2, 62] | yes |
| Mercury Insurance | 2% [0, 41] | 0% [0, 48] | no |
| Kemper | 1% [0, 39] | 0% [0, 48] | no |
| Markel | 0% [0, 39] | 0% [0, 48] | no |

