---
title: "Who Is Named Instead of You? A Pre-Registered Test of a Brand's Own List against the List of Leaders in AI Answers"
subtitle: "AIAS™ v1.04"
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

{\LARGE \textbf{Who Is Named Instead of You?}\par}\vspace{8pt}

{\large A Pre-Registered Test of a Brand's Own List\\ against the List of Leaders in AI Answers\\ (AIAS™ v1.04)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue;\\ independent of the School of Visual Arts)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registration: \texttt{v1.04-prereg-r1} (commit \texttt{75449505}), locked on 26 December 2026 (UTC)\\
Answers: December 2026 (study v0.80)\\[16pt]

Working paper, 26 December 2026

\end{center}
\end{titlepage}

# Abstract {-}

A brand that AI models leave out of an answer has a natural question: who was named instead? A list of three names is easy to print. It may only repeat the leaders of the category, or hold accidents of a few answers. This pre-registered study sets a brand's own list, the three brands named most in the answers that leave it out, against the plain list of leaders, and asks which one foretells better who is named when other questions leave the brand out. The answers cover 16 consumer categories with 48 questions each by different writers, and none of them existed when the rules were locked. The study cannot tell which list says more. Where the two lists differ, the average lead of a name from the brand's own list over a leader that is not on it is 3 points (95% interval −4 to 9). The interval includes zero, and a figure under zero means that the leader comes up more. The study cannot say that one brand took the place of another.

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; large language models; brand recommendation; competitive set; duplication of purchase; prompt sensitivity

**JEL codes:** M31; M37, L86, L15, D83

# 1. Introduction

A brand manager who sees that AI models left the brand out of half of their answers asks at once who was there. The answer looks like a list of rivals. Two things can make it empty. **The leaders** are the first. In any category a few brands are named all the time, so they are also there when another one is not. In older answers of the program, 73% of the names on such lists were simply the category's most named brands. **Luck** is the second. The list of one brand rests on fewer answers than the list of leaders, so it carries more accidents.

The own list therefore has to beat a rival that costs nothing and needs no brand: the leaderboard. If it cannot, a manager should look at the leaders and stop there.

*Instead of* means one thing here: named in an answer that does not name the brand. It does not say that one brand took the place of another.

# 2. Method

## 2.1 The answers

The answers were collected for another registered study, v0.80, which asks whether the most named brand of a category stays the same when another writer asks (González Castro, 2026a). It covers 16 consumer categories with 48 questions each, in four sets of 12: one from a fixed grid, one by a Claude model, one by GPT-6 Astra and one by Gemini 4 Carbon. Claude Fable 5.2, GPT-6 Astra and Gemini 4 Carbon answer every question once, with web search off, and name five brands. There is no fixed list of brands. No model was asked anything for the present study. Counting how often AI models name a brand follows the program's method papers, which the references list in one line.

A question counts if all three models answered it. A category leaves if one of its four sets keeps fewer than 10 of its 12 questions.

## 2.2 Two lists and a test

**Two halves.** The four question sets are split into two and two, in all six ways. Two sets make the lists, and the other two test them. A brand is looked at if at least 10% of the answers of the first half name it, and at least 12 answers in each half leave it out.

**The own list** holds the three other brands named most in the answers of the first half that leave the brand out. **The leaderboard** holds the three other brands named most in all answers of the first half. Where they hold the same names there is nothing to decide.

**The figure.** Where they differ, each name that is only on the own list is set against each name that is only on the leaderboard. In the answers of the second half that leave the brand out, the share that names the first, less the share that names the second, is the distance in points. A category's figure is the average over its brands with two different lists, in all six splits, and it needs three of them. The main figure is the average over categories, with a 95% interval from Student's t.

Table: The registered rule. The bar is zero, because the question is which of two lists to look at.

| Words | Rule |
|:-------------------------------|:------------------------------------------|
| Your list tells more | the whole interval is above 0 points |
| The leaderboard tells more | the whole interval is under 0 points |
| Can't tell | anything else, or fewer than 8 categories |

A win of the own list by under 5 points is called "by little". It is marked "only a matter of which AI" if the own list isn't clearly ahead of a second rival, in which each model's own leaders count as often as that model leaves the brand out.

## 2.3 What simpler models would do

Before the lock, the rules were run on made-up models with known habits, 200 studies each.

Table: Made-up AI models, from the registration. The last four columns are percentages of 200 made-up studies. "Only which AI" is part of "Own list".

| Made-up models | Points | Own list | Only which AI | Can't tell | Leaders |
|:-----------------------------------------|---:|---:|---:|---:|---:|
| Only fame and luck | −5.5 | 0 | 0 | 26 | 74 |
| Only fame, one model keeps to the famous | −7.4 | 0 | 0 | 12 | 88 |
| Names at random | 0.0 | 2 | 0 | 96 | 2 |
| The writer of the questions has a taste | −5.4 | 0 | 0 | 59 | 41 |
| Strong habits of each model | 0.3 | 4 | 4 | 95 | 0 |
| Very strong habits of each model | 8.0 | 98 | 98 | 2 | 0 |
| Every brand has a twin that replaces it | 2.6 | 32 | 2 | 68 | 0 |
| Two kinds of brands, middling | 3.6 | 45 | 0 | 55 | 0 |
| Two kinds of brands, strong | 13.4 | 100 | 0 | 0 | 0 |
| The same, in half of the categories | 4.2 | 12 | 1 | 88 | 0 |

With fame and luck alone the own list never won. It is then the leaderboard with more accidents, so luck works against it. Zero is a hard bar for that reason.

## 2.4 What was expected

Older answers of the program were run through the same steps before the lock (González Castro, 2026b, and the program's studies v1.28 and v1.29). In 52% of the draws from them the own list told more, in 47% the study could not tell, and in 1% the leaderboard told more. The forecast hung on car insurance. Without it, the first figure fell to 25%, and can't tell became the likely end with 70%.

## 2.5 Order of events

The registration, the rules, a scorer written from the text alone and its checks were locked at a public tag on 26 December 2026 (UTC), which was still the evening of 25 December in New York, before the first answer. The text of this paper for every possible result was written on 25 December 2026, also before the first answer, and a program filled in the figures and chose the sentences. Sentences added or reworded after the result are listed in the study's log (`DEVIATIONS.md`). The scoring waited until the study that supplies the answers had its own result.

This is one of fifteen studies that make no new calls. Twelve were begun together on December 25, 2026, and three joined them later that day. Five of them (v0.94, v1.04, v1.05, v1.45 and v1.47) are tested on the same answers of v0.80. They are not independent of each other: an odd week or a habit of the three models would touch them all, and two that agree are not two independent confirmations. The results are not corrected for their number. A public register lists all fifteen with their question and state: <https://osf.io/ec6wh>, folder `registers/free_studies_2026-12-25`.

# 3. Results

Over the six splits a brand was looked at 1091 times, and in 487 of these its two lists were different. Three such cases or more were found in 16 categories.

## 3.1 The test

Where the two lists differ, the average lead of a name from the brand's own list over a leader that is not on it is 3 points (95% interval −4 to 9). The interval includes zero, and a figure under zero means that the leader comes up more. The average covers 16 categories. The words are CAN'T TELL.

The registration fixed what this means for a brand manager: "The simple list of leaders is enough until somebody shows more."

![Points between a name from the brand's own list and a leader that is not on it, by category.](figs/chart_01_points.pdf){width=84%}

Against each model's own leaders, counted as often as that model leaves the brand out, the lead of the own list is 3 points (95% interval −3 to 9). The registration uses this figure only to mark a win of the own list, so here it is a description.

## 3.2 Beside the test

The two lists differ in 45% of the cases looked at. Where they do, the own list wins 54% of the swaps (42% to 66%), with as many counted as half a win. It is ahead in 11 of the 16 categories. The figure is highest for outdoor jackets (21 points) and lowest for car insurance (−21). With lists of five names it is 5 points (1 to 9). This is one of several side counts, it has no verdict, and it does not change the result.

A list can hold well and still say nothing new. Of the three names on the own list, 76% are among the first five in the answers of the other half that leave the brand out. For the leaderboard it is 73%.

No single category decides the words: they stay the same whichever one is left out.

Table: Cases with two different lists over the six splits, and points for the own list, by category. No row is a test. A "none" means fewer than three cases, or a category that the study of the answers could not use.

| Category | Cases | Points for the own list |
|:------------------|---:|---:|
| Airlines | 26 | −5 |
| Car insurance | 22 | −21 |
| Chocolate | 21 | 5 |
| Cookware | 38 | 10 |
| Dog food | 32 | 12 |
| Hotel chains | 39 | 10 |
| Jeans | 25 | 8 |
| Luggage | 29 | 4 |
| Makeup | 37 | −2 |
| Mattresses | 27 | −11 |
| Outdoor jackets | 44 | 21 |
| Packaged coffee | 34 | 19 |
| Running shoes | 14 | −20 |
| Shampoo | 37 | 6 |
| Skincare | 31 | 4 |
| Toothpaste | 31 | 3 |

The public file `v104_swaps.csv` has every case by brand, in alphabetical order. It is no ranking of brands.

# 4. Discussion

The study leaves open whether a list made for one brand is worth printing. The registration had said that a real gain of a few points would mostly end this way. That is a limit of the test and no sign that there is such a gain. The open result is no evidence that the two lists are equally good either. For practice it says that the simple list is enough for now.

For the program's own reports the registration fixed this: "We print the leaders. A list 'instead of you' can only stand as a record of the answers, with a sentence that it isn't shown to tell more." It also lists what no result can say: "Why a brand is left out, that a rival took its place, how to get back in, or that being named leads to sales."

# 5. Limitations

1. **Setting.** Three models, one week, US English, interfaces for programs, web search off. The apps that people use may differ.
2. **Five names.** When a brand is in an answer, only four places are left, so the others gain a little when it is out. Both names of a swap are looked at in the same answers, so this lifts both lists.
3. **The questions** all come from AI models or from a rule built on an AI model's words.
4. **The splits** use the same answers in turn, and the brands of a category share answers. The interval therefore rests on the categories, 16 at most.
5. **Weights.** Categories count alike, whether they have three cases or a hundred.
6. **Length.** The own list rests on fewer answers than the leaderboard. The result speaks about lists from this many answers.
7. **Who is looked at.** Brands in under 10% of the answers are left out, and so are brands that are nearly always named.

# Declarations {-}

## Conflict of interest {-}

I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some of those brands are in this study. My employer had no role in this research. v0.80's registration lists the ties found, in its section 8 and in `osf/v80/prereg/ties_v0_80.csv`. All three makers of the measured models are tied to the group in some way: Samsung Electronics is an investor in Anthropic, Alphabet is one of its large customers, and Samsung SDS resells Claude and ChatGPT Enterprise. No model is flagged for that reason.

## Financial interests {-}

Third System, the author's research entity, sells brand diagnostics based on the AIAS™ measure. A list of who is named instead of a brand is a part that such a diagnostic could gain, so YOUR LIST TELLS MORE would help sell it.

## No early use {-}

From the registration: v0.80's promise on early use covers this study: no figure goes to a client or into a sales text before v0.80's table and answers are public.

## Funding and ethics {-}

Self-funded. No external funding supported this research. Ethics review was not applicable, as there were no human subjects. Brand names identify the brands, and no figure is a statement about a company or its products.

## Use of AI tools {-}

From the registration: Anthropic's Claude (Opus 5.6) proposed the design and wrote this text, the scripts, both scorers and the tests. One session wrote both scorers. Another one wrote a third from this text alone, before it opened the scripts, and all three agree on made-up answers. Claude Fable 5.2, from the same vendor, gives a third of the answers. The same model wrote the text of this paper for every ending and the programs that fill it. The author takes responsibility for the publication.

## Data and code availability {-}

The registration, the scorers and the results, with every swap in `v104_swaps.csv`, are in the repository github.com/thirdsystem-aias/aias, branch `v1.04`, under `osf/v104/`, and at OSF (osf.io/ec6wh), folder `v104`. The answers are in the files of v0.80, folder `v80`.

# References {-}

González Castro, P. U. (2026a). *AIAS™ Presence Measurement Protocol: Pre-Registration v0.80 (the most named brands)*. Open Science Framework, <https://osf.io/ec6wh>, folder `v80`.

González Castro, P. U. (2026b). *How Far Would a Brand's AI Score Move with Other Questions? A Pre-Registered Test of a Printed Margin of Error*. Open Science Framework, <https://osf.io/ec6wh>, folder `v75`.

Method papers of the AIAS™ Presence Measurement Protocol, by the same author: v1.2 (SSRN 6761698), v1.3 (SSRN 6797679), v1.4 (SSRN 6799479), v1.5 (SSRN 6810758) and v1.6 (SSRN 6816340). All are at <https://thirdsystem.ai/studies/>.
