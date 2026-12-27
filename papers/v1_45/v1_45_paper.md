---
title: "Several Writers or More Questions? A Pre-Registered Test of What Steadies a Brand's Share of AI Answers"
subtitle: "AIAS™ Methodology v1.45"
date: "26 December 2026"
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

{\LARGE \textbf{Several Writers or More Questions?}\par}\vspace{8pt}

{\large A Pre-Registered Test of What Steadies\\ a Brand's Share of AI Answers\\ (AIAS™ Methodology v1.45)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue;\\ independent of the School of Visual Arts)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registration: \texttt{v1.45-prereg-r1} (commit \texttt{c9a897be})\\
Test on the published answers of v0.80, first call on 26 December 2026 (UTC)\\
One of a group of fifteen studies that make no new calls\\[16pt]

Working paper, 26 December 2026

\end{center}
\end{titlepage}

# Abstract {-}

A brand's share of AI answers depends on the questions, and on who wrote them. With a fixed number of questions, a study can take them all from one writer or share them among several. This pre-registered study compares the two for writers and the kinds of question they write. The test is built on the answers of another study, v0.80, in which three AI models answer 48 questions in each of 16 categories, from four sets by three makers. One set is left out, and the others are used to foretell its shares. The bar is high: 12 questions by three writers have to miss less than 24 by one of them would. The result is undetermined. The number of the test is 3% of one writer's squared miss, with a 95% interval of −2% to 8%, which includes the bar of zero. In points, 12 questions by one writer missed by 21, 12 mixed ones by 19, and 24 by one writer would miss by 20, by calculation. With the same number of questions the difference in favor of the mix is 16% of one writer's squared miss (13% to 19%), a figure that carries no verdict. It depends on one set: without the Claude set it is −2% (−10% to 5%). The design cannot separate a writer from that writer's kind of question. It does not show that any share is right, or that a share predicts sales. This is one of a group of fifteen studies, five of them on the same answers, listed in a public register (osf.io/ec6wh, folder `registers/free_studies_2026-12-25`).

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; large language models; question wording; measurement error; generalizability theory; brand recommendation

**JEL codes:** M31; M37, L86, L15, D83

# 1. Introduction

The share of AI answers that name a brand is a sample. The models are asked some questions, and others could have been asked. In an earlier study of this program, v0.75, a brand's share often moved far when another AI model had written the questions, and more questions by the same writer did not cure it (González Castro, 2026a).

The problem has a long history in testing, where a pupil's mark depends on the exam and on the examiner. Generalizability theory splits the error of a score by its sources (Brennan, 2001). On AI answers, Jack et al. (2026) put the same buying questions to models in several wordings, and the lists of brands overlapped much less than when a question was repeated. Schulte et al. (2026) ask for repeated measurement over runs, prompts and time.

If the writer is a source of error, several writers should shrink it, as several examiners do. Asking more questions shrinks another part, the chance in the choice of questions. Both cost effort. This study asks which of the two steadies a share more.

# 2. Method

## 2.1 What was known

The recipe was worked out on the published answers of v0.75, which had been seen. Twelve questions from two sets missed the shares of a third set by 20.6 points, and 24 questions from one set by 22.4, for brands named in 10% of answers or more in skincare, makeup and premium spirits. A writer who happens to be close can beat a mix, and nobody knows beforehand who that is. This part is exploratory and tests nothing.

## 2.2 Answers

v0.80 asks 48 questions in each of 16 consumer categories, 12 from each of four sets: a grid built by rule on a Claude model's words, a set by a Claude model, one by an OpenAI model and one by a Google model (González Castro, 2026b). Claude Fable 5.2, GPT-6 Astra and Gemini 4 Carbon answer each question once, with five names and web search off. The grid and the Claude set share a maker, so there are four sets by three makers.

Each set also has its own kind of question. In this paper a writer therefore means a writer together with that writer's kind of question.

For a brand and a question, the share is the number of the three models that named the brand, divided by three. A brand counts if its mean share over the four sets is 10% or more. A category needs 90% of each model's answers, eight questions in every set that all three models answered, and four brands.

## 2.3 The miss

Each set is left out in turn. A miss is the difference between a brand's share in that set and its share in the questions used to foretell it. Three recipes are compared, and each miss is squared and averaged over brands and left-out sets.

- *Twelve by one writer:* all questions of one of the three other sets, averaged over the three.
- *Twelve mixed:* four questions from each of the three other sets. The mean over every possible draw is worked out by formula, so nothing is drawn.
- *Twenty-four by one writer:* the squared miss of 12, less what one writer would gain with twice the questions. v0.80 has 12 questions a set, so **these 24 are calculated and were not asked.**

## 2.4 The rule

For each category, the number of the test is the squared miss of 24 by one writer less that of the 12 mixed, divided by the squared miss of 12 by one writer. At zero, 12 mixed questions are worth exactly 24 by one writer.

Table: The registered rule. The interval is Student's 95% interval of the mean over categories.

| Verdict | Rule |
|:----------------|:--------------------------------------------------|
| Confirmed | the whole interval is above zero |
| Falsified | the whole interval is below zero |
| Undetermined | the interval includes zero, or fewer than 14 categories can be used |

Averaging three sets always takes a third off the squared miss before the chance in the questions is paid, so some of any gain is arithmetic. The study tests one thing, whether writers differ enough beside the chance in their questions for the mix to pay. Any gain at all would have been too low a bar, since writers never agree perfectly.

## 2.5 What the test can detect

Before the lock the rule was run on made-up models that name the five brands they like most, 400 times each.

Table: Made-up models, from the registration. Style is how far writers differ, as a share of p(1 − p). The last three columns are percentages of 400 made-up studies.

| Made-up writers | Style | Confirmed | Undetermined | Falsified |
|:---------------------------------------------------|---:|---:|---:|---:|
| They do not differ (fame and chance alone) | 0.00 | 0 | 0 | 100 |
| They do not differ, their questions do | 0.00 | 0 | 0 | 100 |
| They do not differ, each model leans on its maker's questions | 0.02 | 0 | 0 | 100 |
| They differ a little | 0.02 | 0 | 3 | 97 |
| They differ exactly at the bar | 0.03 | 6 | 94 | 0 |
| They differ somewhat | 0.07 | 100 | 0 | 0 |
| They differ about as in v0.75 | 0.13 | 100 | 0 | 0 |
| They differ in 8 of the 16 categories | 0.07 | 0 | 100 | 0 |

Fame alone does not pass for a gain. A model that leans its own way on the questions of its maker looks like a small difference between writers and gave no confirmation. When writers differ a little, the test is falsified although the mix misses slightly less with the same number of questions.

## 2.6 Order of events

The registration, the scripts and the made-up runs were locked at a public tag and deposited before v0.80's first call, and the scorer refuses to run otherwise. The text of this paper for every possible result was written on 25 December 2026. A program filled in the figures and chose the sentences. Sentences added or reworded after the result are listed in the study's log (`DEVIATIONS.md`). The anchor file dates from 25 December 2026 (UTC), and the first call from 26 December 2026 (UTC). The scorer ran once, on v0.80's published codes (commit `0761348a`), and two other scoring programs had to agree. One of them was written from the registration alone.

This study is one of fifteen that make no new calls. Twelve were begun together on December 25, 2026, and three joined them later that day. Five of them (v0.94, v1.04, v1.05, v1.45 and v1.47) are tested on the same answers of v0.80, so their results are not independent of each other. Each has its own question and rule, and the results are not corrected for their number. In made-up answers where there is nothing to find, this study says yes in 0% of cases (400 worlds in which writers don't differ), and in 6% if the gain is exactly as large as the bar. Studies that share answers also share their accidents: an odd week or a habit of the three models can move several of them at once. So two of them that agree don't count as two independent confirmations.

# 3. Results

## 3.1 The test

The test uses all 16 categories and 187 brands, counted once in each category. The result is undetermined. The number of the test is 3% of one writer's squared miss, with a 95% interval of −2% to 8%. The interval includes zero, the value at which 12 mixed questions are worth exactly 24 by one writer.

In the words fixed before the collection: "We can't say whether 12 questions by three writers, each with its own kind of question, are worth more than 24 by one. The table by category is printed."

In points, 12 questions by one writer missed by 21, 12 mixed ones by 19, and 24 by one writer would miss by 20, by calculation.

The number is above zero in twelve of the sixteen categories. It is largest for hotel chains (17%) and smallest for running shoes (−16%). No category is a test by itself.

![The number of the test by category. At zero, 12 mixed questions are worth 24 by one writer.](figs/chart_01_writers.pdf){width=100%}

## 3.2 Beside the test

**The same number of questions.** With 12 questions each way, the difference in favor of the mix is 16% of one writer's squared miss (13% to 19%). The whole interval is above zero, so in these answers the mix missed less at no extra calls. This depends on one set of questions. Without the Claude set the difference is −2% (−10% to 5%), and nothing of it is left.

**Half the questions.** For six mixed questions against 12 by one writer the difference in favor of the mix is −10% of one writer's squared miss (−17% to −3%). The whole interval is below zero, so the six mixed questions missed more. Both figures hang on the same ratio as the test, carry no verdict and are no further evidence.

The closest single writer, picked after the fact for each set left out, missed by 15 points. Nobody knows beforehand who that is.

## 3.3 Variations

The interval leaves zero on one side in 3 of the ten variations. Above it: without Gemini 4 Carbon and with brands from 20%. Below it: without the Claude set. These figures carry no verdict and do not settle the test.

Table: The three numbers under other choices, with 95% intervals and without a verdict. All are percentages of one writer's squared miss of 12 questions.

| Variation | Test | Same number of questions | Half the questions |
|:----------------------------------|---:|---:|---:|
| As registered | 3% (−2% to 8%) | 16% (13% to 19%) | −10% (−17% to −3%) |
| Without the grid | 1% (−3% to 6%) | 13% (11% to 16%) | −10% (−18% to −3%) |
| Without the Claude set | −30% (−44% to −15%) | −2% (−10% to 5%) | −57% (−79% to −35%) |
| Without the OpenAI set | 3% (−3% to 9%) | 14% (11% to 17%) | −8% (−17% to 0.4%) |
| Without the Google set | 1% (−3% to 5%) | 13% (11% to 15%) | −11% (−17% to −5%) |
| Without Claude Fable 5.2 | 2% (−4% to 7%) | 15% (12% to 18%) | −12% (−20% to −4%) |
| Without GPT-6 Astra | −0.1% (−6% to 6%) | 14% (11% to 18%) | −14% (−23% to −6%) |
| Without Gemini 4 Carbon | 4% (1% to 8%) | 17% (15% to 19%) | −8% (−13% to −3%) |
| Without the brands marked for a tie | 3% (−2% to 8%) | 16% (13% to 19%) | −10% (−17% to −4%) |
| With brands from 5% | −1% (−6% to 5%) | 14% (11% to 17%) | −15% (−22% to −8%) |
| With brands from 20% | 7% (2% to 13%) | 18% (15% to 22%) | −4% (−11% to 4%) |

## 3.4 How far writers differ

The style, the variance between writers as a share of p(1 − p), is 0.068 here. The variance between questions on the same scale is 0.73. For the pair of sets that shares a maker, the grid and the Claude set, the style is 0.125. For the five other pairs it runs from −0.003 to 0.157. A style below zero is an estimate that chance has pushed under its floor.

Table: The smallest distance in points at which two brands near one half are no longer level, calculated from the style and the variance between questions in these answers.

| Questions in all | 1 writer | 2 writers | 3 writers | 4 writers |
|:----------|---:|---:|---:|---:|
| 6 | 61 | 55 | 53 | 52 |
| 12 | 50 | 43 | 40 | 39 |
| 24 | 44 | 35 | 32 | 30 |
| 36 | 41 | 32 | 29 | 27 |
| 48 | 40 | 31 | 27 | 25 |

By the formula of the registration and with these two figures, two brands near one half are level unless they are 50 points apart with 12 questions by one writer, 44 with 24 by one, and 40 with 12 by three. This is a calculation and no test.

# 4. Discussion

The study cannot say which of the two ways of spending effort steadies a share more. The bar asks more than a user of a mix needs, because at the same number of questions a mix costs no extra calls. The open result is no evidence that the two are equal, and none that a mix is worth more. The gain at the same number of questions is no ground to stand on alone, because it comes from the one set whose questions differ most from the others.

The registration names what the design cannot separate: "A gain can come from the writers, from the kinds of question they like, or from the wording, and this study can't tell which. All the sets come from AI models or from a rule on an AI model's words, and each maker's model also answers. No shopper wrote a question, and a mixed set may miss real shoppers' questions as much as any other."

The registration also fixed what a client is told: "No advice from this study on several sources against more questions."

As registered, no outcome of this study shows that a share is right, or that it predicts sales.

# 5. Limitations

1. **Writer and kind.** Each writer has one kind of question, so the two cannot be told apart.
2. **Four sets by three makers.** They are few, and any result holds for these sets.
3. **AI writers.** All sets come from AI models or from a rule on an AI model's words, and each maker's model also answers. No shopper wrote a question.
4. **The 24.** The questions of the comparison are calculated and were not asked.
5. **Five names.** v0.80 asks for five names. Free answers may behave differently.
6. **One reading.** v0.80's codes are taken as published, with its known gaps in reading names.
7. **One AI model.** The three scorers and the review come from one AI model. No person checked the code.
8. **No link to buyers.** The study does not show that a steadier share is closer to what buyers do.

# Declarations {-}

The first three statements are those of the registration, word for word.

**Conflict of interest.** I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some of those brands are in this study. My employer had no role in this research. v0.80's registration (§8) marks the brands with a known tie, and the results are also given without them.

**Ties with the makers of the models.** Samsung Electronics is an investor in Anthropic. Anthropic's Claude models wrote or worded two of the four sets, give a third of the answers and prepared this study. Alphabet, the owner of Google, is one of the largest customers of Samsung Electronics. Samsung SDS, in which Samsung Electronics holds shares, resells OpenAI's ChatGPT Enterprise. The sources are in v0.80's `DEVIATIONS.md`, Entry 0.

**Financial interests.** Third System, the author's research entity, offers paid brand diagnostics. A result here changes how they are made.

Without the brands that v0.80 marks for a tie, the number of the test is 3% (−2% to 8%).

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects.

**Use of AI tools.** Anthropic's Claude (Claude Opus 5.6) proposed the design and wrote the registration, the scripts, the tests and the text of this paper. The author takes responsibility for the publication.

**Data and code.** The registration, the scripts and the results are in the repository github.com/thirdsystem-aias/aias, branch `v1.45`, under `osf/methodology/v1_45/`, and at OSF (osf.io/ec6wh), folder `methodology/v1_45`. The answers are those of v0.80, branch `v0.80` and folder `v80`.

# References {-}

Brennan, R. L. (2001). *Generalizability theory*. Springer. <https://doi.org/10.1007/978-1-4757-3456-0>

González Castro, P. U. (2026a). *How Far Would a Brand's AI Score Move with Other Questions? A Pre-Registered Test of a Printed Margin of Error*. Open Science Framework, <https://osf.io/ec6wh>, folder `v75`.

González Castro, P. U. (2026b). *AIAS™ Presence Measurement Protocol: Pre-Registration v0.80 (the most named brands)*. Open Science Framework, <https://osf.io/ec6wh>, folder `v80`.

Jack, W., Lehman, N., Maloney, K., & Xu, S. (2026). Paraphrase brittleness in production retrieval-augmented commercial recommendation: Reproducibility below the rerun-stability baseline. *arXiv preprint* arXiv:2605.27440.

Schulte, J., Bleeker, M., & Kaufmann, P. (2026). Don't measure once: Measuring visibility in AI search (GEO). *arXiv preprint* arXiv:2604.07585.

# Appendix. The categories, one by one {-}

**Descriptive. No row is a test.** Misses are in points. *Test* and *same questions* are percentages of one writer's squared miss of 12 questions, and above zero the mix is better. The table describes answers of AI models and is no statement about any company or its products.

Table: Misses and numbers by category, in the order of the number of the test.

| Category | Brands | 12 by one | 12 mixed | 24 by one | 6 mixed | Test | Same questions |
|:------------------|---:|---:|---:|---:|---:|---:|---:|
| Hotel chains | 15 | 23.7 | 20.7 | 22.8 | 22.5 | 17% | 24% |
| Packaged coffee | 11 | 26.8 | 23.4 | 25.8 | 25.5 | 17% | 24% |
| Chocolate | 10 | 21.9 | 19.5 | 20.8 | 21.7 | 11% | 21% |
| Makeup | 12 | 21.0 | 18.9 | 19.9 | 21.2 | 9% | 20% |
| Dog food | 10 | 23.9 | 21.5 | 22.6 | 24.2 | 8% | 19% |
| Car insurance | 13 | 21.6 | 19.6 | 20.3 | 22.2 | 6% | 18% |
| Jeans | 10 | 19.7 | 17.9 | 18.5 | 20.3 | 6% | 18% |
| Outdoor jackets | 12 | 22.5 | 20.5 | 21.1 | 23.3 | 5% | 17% |
| Mattresses | 18 | 18.9 | 17.2 | 17.6 | 19.6 | 4% | 17% |
| Luggage | 13 | 21.0 | 19.3 | 19.6 | 22.0 | 3% | 16% |
| Cookware | 12 | 21.5 | 19.8 | 19.9 | 22.8 | 1% | 15% |
| Skincare | 9 | 19.7 | 18.2 | 18.3 | 21.1 | 0.1% | 14% |
| Toothpaste | 12 | 18.5 | 17.3 | 17.0 | 20.1 | −3% | 13% |
| Shampoo | 13 | 15.7 | 14.8 | 14.3 | 17.4 | −6% | 11% |
| Airlines | 10 | 17.3 | 16.6 | 15.5 | 19.8 | −12% | 7% |
| Running shoes | 7 | 16.0 | 15.6 | 14.2 | 18.8 | −16% | 5% |

