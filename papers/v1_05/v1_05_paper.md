---
title: "Does a Special Need Open the Door? A Pre-Registered Test of Specific Questions and the Usual Brands in AI Answers"
subtitle: "AIAS™ v1.05"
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

{\LARGE \textbf{Does a Special Need Open the Door?}\par}\vspace{8pt}

{\large A Pre-Registered Test of Specific Questions\\ and the Usual Brands in AI Answers\\ (AIAS™ v1.05)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue;\\ independent of the School of Visual Arts)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registration: \texttt{v1.05-prereg-r1} (commit \texttt{c05b86f7}), locked on 26 December 2026 (UTC)\\
Answers: December 2026 (study v0.80)\\[16pt]

Working paper, 26 December 2026

\end{center}
\end{titlepage}

# Abstract {-}

Brands that AI models rarely name are told to aim for specific questions. This pre-registered study asks whether a stated need moves the names. In study v0.80, three AI models gave five brands for each of 48 shopping questions a category, in 16 US consumer categories, with web search off. The kind of every question was set before any answer existed. The five brands named most with 128 everyday questions are the usual names. The study compares the places they keep there with those they keep when a question states a special need (245 questions, two other writers). The registered bar was one place of five, and at least half of the difference had to remain against other questions by the same two writers. The usual names lost 2.2 places (95% interval 1.9 to 2.5; 16 categories), more than the bar. Against the same writers' questions without a special need, 0.1 places remained (−0.4 to 0.6), which does not meet the registered rule. The writer or the price in the question may be the reason, so the test is undetermined. The study describes names in answers. It does not measure brand size, fit with the need, or sales.

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; large language models; brand recommendation; category entry points; prompt sensitivity; question wording

**JEL codes:** M31; M37, L86, L15, D83

# 1. Introduction

"Which shampoo brands are good?" brings much the same names each time. A brand that is not among them hears one piece of advice: go for the specific question. Somebody who asks for a shampoo for a flaky scalp may be told other names. If a special need moves one place of five or more, a brand with a real specialty has a way in, and a score made of everyday questions hides it. If it moves less, the advice promises too much.

Two things can open the same door. **The need** is the first. **The writer** is the second. The questions with a need were written by other AI models than the everyday ones, and an earlier study of this program found that a brand's share moves when somebody else writes the questions (González Castro, 2026b). A study that compares the two kinds of question alone would take the one for the other. The present rule was written so that it cannot.

*Usual* means one thing here: among the five names that these models give most when the question states no need. It does not say that a brand is big, known or good.

# 2. Method

## 2.1 The answers

The answers were collected for another registered study, v0.80, which asks whether the most named brand of a category stays the same when another writer asks (González Castro, 2026a). It covers 16 consumer categories with 48 questions each. Claude Fable 5.2, GPT-6 Astra and Gemini 4 Carbon answer every question once, with web search off, and name five brands. No model was asked anything for the present study. Counting how often AI models name a brand follows the program's method papers, which the references list in one line.

## 2.2 The kinds of question

All 768 questions were sorted by their wording before any answer existed. **Everyday** questions are eight situations by a Claude model, the same in every category, that state no need (128). Questions with a **special need** come from the sets that GPT-6 Astra and Gemini 4 Carbon wrote. They ask for something that the product or service itself has to do, contain, fit or come with, and that not every ordinary one offers (245). From the same two sets come 73 questions on **money** and 12 **other** ones. Two sessions of the same AI model set the kinds, the second without seeing the letters of the first. They agreed on 345 of 384 questions, and those on which they differed are *unclear* and in no test.

## 2.3 The figure

**The usual five** of a category are the five brands named in most answers to its everyday questions. An everyday question is held against a list made from the other everyday questions, so that it never helps to make its own list. **Places kept** are five times the share of an answer's names that are usual ones. **The door** of a category is the number of places kept with everyday questions, less those kept with a special need. The main figure is the average over categories, with a 95% interval from Student's t.

**The same writers.** The second gap compares the special needs with the money and other questions of the same two writers, in each category that has three or more of those.

Table: The registered rule. The bar of one place is a choice made before any answer.

| Word | Rule |
|:--------------------------|:------------------------------------------------|
| The door opens | the whole interval of the door is above one place, and the second gap exists in at least eight categories, lies wholly above zero and is at least half of the door |
| The door stays narrow | the whole interval of the door is below one place |
| Can't tell, may be the writer or the money | the door is above one place, but the second gap does not meet its rule |
| Can't tell | anything else, or fewer than eight categories |

## 2.4 What simpler models would do

Before the lock, the rules were run on made-up models with known habits, 200 studies each.

Table: Made-up AI models, a selection from section 6 of the registration. The last three columns are percentages of 200 made-up studies.

| Made-up models | The door | Same writers | Opens | Can't tell | Stays narrow |
|:---------------------------------------------|---:|---:|---:|---:|---:|
| Only fame and luck | 0.00 | 0.00 | 0 | 0 | 100 |
| Only money moves the names | 0.42 | −0.59 | 0 | 0 | 100 |
| Only the writers differ, a little | 0.73 | 0.00 | 0 | 49 | 51 |
| Only the writers differ, a lot | 1.71 | 0.01 | 0 | 100 | 0 |
| The writers differ a lot, and needs are strong | 2.04 | 0.32 | 0 | 100 | 0 |
| Needs, middling | 1.10 | 1.10 | 22 | 78 | 0 |
| Needs, strong | 1.74 | 1.73 | 100 | 0 | 0 |
| Needs, strong, and the writers differ a little | 1.80 | 1.06 | 92 | 8 | 0 |
| Needs, strong, and money moves the names | 1.80 | 0.79 | 23 | 77 | 0 |

When only the writers differ a lot, the door is as wide as with strong needs, and the second gap stops the yes. The rule has a cost. If needs are strong and the writers differ a lot as well, the word is can't tell too, because these questions cannot take the two apart. **So this ending does not say that needs do nothing.**

## 2.5 What was expected

The registration held a judgment without any answer: a door of 1.4 places, between 0.8 and 2.1 with 80% confidence, and can't tell as the likeliest word with 58%, 25% of it because of the writer or the money.

## 2.6 Order of events

The registration, the kinds, two scoring programs and their checks were locked at a public tag on 26 December 2026 (UTC), before the first answer. A draft of the title, the abstract and the main sentences for every possible result was written before the first answer. The rest of this paper was written after the result, and so was its title. A program filled in every figure. The scoring waited until the study that supplies the answers had its own result, and it ran once.

This is one of fifteen studies that make no new calls. Twelve were begun together on December 25, 2026, and three joined them later that day. Five of them (v0.94, v1.04, v1.05, v1.45 and v1.47) are tested on the same answers of v0.80. They are not independent of each other: an odd week or a habit of the three models would touch them all, and two that agree are not two independent confirmations. The results are not corrected for their number. A public register lists all fifteen with their question and state: <https://osf.io/ec6wh>, folder `registers/free_studies_2026-12-25`.

# 3. Results

## 3.1 The test

With everyday questions the usual five hold 3.9 of five places (3.5 to 4.3), and with a special need 1.6 (1.2 to 2.1). The door is 2.2 places wide, before rounding of the two, with a 95% interval of 1.9 to 2.5 over 16 categories. The whole interval is above the bar of one place.

The second gap is 0.1 places, with a 95% interval of −0.4 to 0.6 over the 13 categories that have three or more of the other questions. The rule asks for an interval above zero and an average of at least half of the door, 1.1 places. Neither holds. The word is CAN'T TELL, may be the writer or the money.

The registration fixed what this means for a brand manager: "The usual names do lose places with these questions, and we can't say that the need is the reason. Try several kinds of question."

![Places kept by the usual five, by kind of question.](figs/chart_01_kinds.pdf){width=92%}

## 3.2 Beside the test

None of the figures of this section has a verdict.

Table: Places kept by the usual five, by kind of question. The grid is v0.80's fixed set, in which every question names a price level.

| Kind of question | Questions | Categories | Places kept | 95% interval |
|:--------------------------------------|---:|---:|---:|---:|
| Everyday questions | 128 | 16 | 3.9 | 3.5 to 4.3 |
| Fixed grid, a price in each | 144 | 16 | 2.3 | 1.7 to 2.8 |
| Grid, “not what everybody picks” | 48 | 16 | 0.1 | 0.0 to 0.2 |
| Money | 73 | 15 | 1.7 | 1.0 to 2.4 |
| Other | 12 | 7 | 3.3 | 2.1 to 4.4 |
| Unclear | 54 | 15 | 1.7 | 1.1 to 2.4 |
| Special need | 245 | 16 | 1.6 | 1.2 to 2.1 |

Money questions keep 1.7 places, about as few as special needs do. The 12 questions that ask for neither keep 3.3 (2.1 to 4.4). They are too few to say more.

Table: The door in each model.

| Model | The door | 95% interval |
|:------------------|---:|---:|
| Claude Fable 5.2 | 2.3 | 1.9 to 2.6 |
| GPT-6 Astra | 2.2 | 1.9 to 2.6 |
| Gemini 4 Carbon | 2.2 | 1.8 to 2.6 |

With the special needs of GPT-6 Astra alone the door is 2.1 (1.6 to 2.6, 10 categories), and with those of Gemini 4 Carbon 2.3 (2.0 to 2.6). If the unclear questions count as special needs it is 2.2 (1.9 to 2.5). The word is the same if they count with the money and other ones, and also if any one category is left out.

**Who gets the places.** Of the names outside the usual five in answers to special needs, 73% never came up with an everyday question. Another model gives the same outside name to the same question in 66% of cases (63% to 70%), and to the other special questions of the category in 10% (6% to 13%). The names therefore follow the question. This does not show that they follow the need, because a question carries its writer and its price too.

![The door by category.](figs/chart_02_gap.pdf){width=84%}

The door is one place or more in 16 of the 16 categories, widest for packaged coffee (3.2) and narrowest for skincare (1.3). No category has a verdict of its own.

# 4. Discussion

A comparison of the two kinds of question alone would have been a clear yes. The same writers' other questions take it back: nearly all of the difference is there without any special need. Most of these other questions are about money, so either the writers or the prices in their questions can be the reason. The design cannot tell the two apart, and it cannot say that needs do nothing.

The result is a warning about a common kind of evidence. Somebody who shows that specific questions bring other brands has to show who wrote the everyday ones. For the program's own reports the registration fixed this: "We print both kinds and claim no reason." It also lists what no result can say: "That a smaller brand wins, that a page about a need gets a brand named, that anybody buys, or that the brands named really meet the need."

A design that could answer the question would let the same writer ask with and without a need, at the same price level. That would be a new study with its own registration.

# 5. Limitations

1. **Setting.** Three models, one week, US English, interfaces for programs, web search off. With search on, a specific question may bring up other pages and other names.
2. **Five names.** A brand in sixth place is not seen.
3. **The questions** all come from AI models or from a rule built on an AI model's words. Real buyers may ask for other needs, or say them with less detail.
4. **The kinds** were set by two sessions of the same AI model, which may share a way of reading. No person set them.
5. **The everyday questions** are eight situations that recur in every category, so they resemble each other. That alone can widen the door.
6. **The other questions** of the two writers are 85, and 73 of them are about money. The second gap has a wide interval.
7. **Fit.** Nobody checked whether the brands named meet the need.

# Declarations {-}

## Conflict of interest {-}

I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some of those brands are in this study. My employer had no role in this research. v0.80's registration lists the ties found, in its section 8 and in `osf/v80/prereg/ties_v0_80.csv`. All three makers of the measured models are tied to the group in some way: Samsung Electronics is an investor in Anthropic, Alphabet is one of its large customers, and Samsung SDS resells Claude and ChatGPT Enterprise. No model is flagged for that reason.

## Financial interests {-}

Third System, the author's research entity, sells brand diagnostics based on the AIAS™ measure. A line on special needs is a part that such a diagnostic could gain, so THE DOOR OPENS would help sell it.

## Funding and ethics {-}

Self-funded. No external funding supported this research. Ethics review was not applicable, as there were no human subjects. No figure is a statement about a company or its products.

## Use of AI tools {-}

From the registration: Anthropic's Claude (Opus 5.6) proposed the design, set the kinds of the questions, and wrote this text, the scripts, the scorers and the tests. Another session of it reviewed them and set the kinds again. A Claude model wrote the everyday questions, and Claude Fable 5.2, from the same vendor, gives a third of the answers. GPT-6 Astra and Gemini 4 Carbon wrote the other questions, and also answer. The same model wrote the text of this paper and the programs that fill it. The author takes responsibility for the publication.

## Data and code availability {-}

The registration, the scorers and the results, with every question in `v105_questions.csv`, are in the repository github.com/thirdsystem-aias/aias, branch `v1.05`, under `osf/v105/`, and at OSF (osf.io/ec6wh), folder `v105`. The answers are in the files of v0.80, folder `v80`.

# References {-}

González Castro, P. U. (2026a). *AIAS™ Presence Measurement Protocol: Pre-Registration v0.80 (the most named brands)*. Open Science Framework, <https://osf.io/ec6wh>, folder `v80`.

González Castro, P. U. (2026b). *How Far Would a Brand's AI Score Move with Other Questions? A Pre-Registered Test of a Printed Margin of Error*. Open Science Framework, <https://osf.io/ec6wh>, folder `v75`.

Method papers of the AIAS™ Presence Measurement Protocol, by the same author: v1.2 (SSRN 6761698), v1.3 (SSRN 6797679), v1.4 (SSRN 6799479), v1.5 (SSRN 6810758) and v1.6 (SSRN 6816340). All are at <https://thirdsystem.ai/studies/>.
