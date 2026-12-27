---
title: "A Share for Each Price? A Pre-Registered Test of Brand Shares in AI Answers to Price Questions"
subtitle: "AIAS™ Methodology v1.47"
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

{\LARGE \textbf{A Share for Each Price?}\par}\vspace{8pt}

{\large A Pre-Registered Test of Brand Shares in AI Answers to Price Questions\\ (AIAS™ Methodology v1.47)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue;\\ independent of the School of Visual Arts)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registration: \texttt{v1.47-prereg-r1} (commit \texttt{e79c1c97}), locked on 25 December 2026 (UTC)\\
First answer asked for: 26 December 2026 (UTC)\\[16pt]

Working paper, 26 December 2026

\end{center}
\end{titlepage}

# Abstract {-}

How often AI models name a brand depends on what people ask. This pre-registered study tests whether a brand needs a share for each price. The figure under test is a brand's plain average over our own questions on a low price, or over those of a buyer ready to pay more. It has to predict the brand's share on questions of the same price that models of two other makers wrote. Its rival is the brand's average over all our 24 questions. The answers come from three AI models and 16 consumer categories, and none of them existed when the rules were locked. The test is confirmed. On the other writers' price questions the figure for the same price misses a brand's share by 11.6 points on average, and the brand's average over all questions by 25.8. The cut in the miss is 55% (95% interval 42% to 68%), against a bar of 10% fixed in advance. The margin that would have held 90% of brands is 30 points either way, too rough for a figure on one brand. Only price is tested, and no shopper's own question is in the study.

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; large language models; brand recommendation; price; prompt sensitivity; measurement error

**JEL codes:** M31; M37, L86, L15, D83

# 1. Introduction

A share of AI answers is a figure about a brand and about a set of questions. In an earlier study of this program, a typical brand moved 21 points when other AI models wrote the questions (González Castro, 2026a). A manager may then ask for two figures: the brand's share among buyers who watch their money, and among buyers ready to pay more.

The simplest answer is to split the questions by price and count each part alone. The split has a cost. A brand's average rests on 24 questions here, and the parts on five and four. It helps only if price moves brands by more than the few questions cost. It also has to do so in the words of other people, because a pattern that holds only in the wording of its author is of no use to anybody else.

Older answers of the program favored the split (González Castro, 2026a, 2026b), and they were used to choose it. They cannot test it. This study fixes the figure and the rules first and tests them on answers that nobody had seen.

# 2. Method

## 2.1 The answers

The answers were collected for another registered study, v0.80, which asks whether the most named brand of a category stays the same when another writer asks (González Castro, 2026c). It covers 16 consumer categories with 48 questions each. Claude Fable 5.2, GPT-6 Astra and Gemini 4 Carbon answer every question once, with web search off, and name five brands. No model was asked anything for the present study, and it does not report which brand is named most. Counting how often AI models name a brand follows the program's method papers, which the references list in one line.

Twelve questions of a category come from a fixed grid and twelve from a Claude model. These 24 are called *our own*. The other 24 were written by GPT-6 Astra and Gemini 4 Carbon, twelve each.

## 2.2 Price

A question asks for a *low price* if the person wants low or limited cost. A buyer is *ready to pay more* if the person asks for the expensive end, or says that paying more or any price is fine. A middle price and a question that says nothing on price are neither. A program applied the rule by looking for words. A separate session of the same AI model coded the 384 questions of the other makers by hand before it saw the program's codes. They agreed on 383 of 384 for low price and on 383 of 384 for paying more.

A price group counts in a category from three questions on, in our own set and in the others'. With all answers in, low price counts in 16 categories and ready to pay more in 11.

## 2.3 The figure and its rivals

**Same price.** A brand's figure for a price is its plain average over our own questions of that price. A question's share is the mean of the three models' answers, named or not.

**Rivals.** The *brand's average* is its share over all our 24 questions. The *category's average* is one figure for all judged brands of a category, the mean of their averages. A brand is judged if at least 10% of the answers to our own questions name it.

**Miss and cut.** The miss is the distance between the predicted and the seen share, in points, averaged over the judged brands of a price group and then over the category's groups. The cut is the part of a rival's miss that a figure takes away. Its 95% interval leaves out one category at a time (a jackknife with Student's t distribution).

## 2.4 The rule

Table: The registered rule for the main test. The bar of a tenth is a choice made before any answer.

| Verdict | Rule |
|:--------------|:--------------------------------------------------|
| Confirmed | the interval of the cut against the brand's average is above 10%, and that against the category's average is above zero |
| Falsified | the first interval is under 10%, or the second is under zero |
| Undetermined | anything else, or fewer than 12 categories |

A smaller gain than a tenth would not pay for a second figure that has to be explained. Two further tests stand beside the main one. The second asks whether a small statistical model with six things that a question can ask for does better than the figure for the same price. It counts only if the first is confirmed. The third asks whether a margin fixed on older answers holds more than 80% of brands.

## 2.5 What simpler models would do

Before the lock, the rules were run on made-up AI models with known habits, 300 times each.

Table: Made-up AI models, from the registration. The last three columns are percentages of 300 made-up studies.

| Made-up model | Miss, same price | Miss, brand's average | Confirmed | Undetermined | Falsified |
|:-----------------------------------------------|---:|---:|---:|---:|---:|
| Knows only fame | 10.0 | 7.6 | 0 | 0 | 100 |
| The writer moves the brands, price does nothing | 25.9 | 22.3 | 0 | 0 | 100 |
| Price counts only in our own wording | 25.7 | 15.1 | 0 | 0 | 100 |
| Price counts a third as much for other writers | 20.0 | 16.2 | 0 | 0 | 100 |
| Price counts half as much for other writers | 17.7 | 17.8 | 0 | 70 | 30 |
| Like the older answers | 14.2 | 23.1 | 100 | 0 | 0 |
| Price counts in every second category only | 16.5 | 19.1 | 0 | 100 | 0 |
| One model of three follows the price | 17.0 | 15.3 | 0 | 1 | 99 |
| Price counts more than in the older answers | 11.3 | 27.1 | 100 | 0 | 0 |
| Names at random | 9.9 | 7.3 | 0 | 0 | 100 |

Models that go by fame, by chance or by the writer of the questions are never confirmed, and neither is one that reacts to price in our own wording only. **Falsified does not mean that price does nothing.** The rows in which price counts a third as much, or in which one model of three follows it, are falsified in all or nearly all studies too.

## 2.6 Order of events

The registration, the codes of the questions, the older answers' figures and two scoring programs were locked at a public tag on 25 December 2026 (UTC). A separate session of the same AI model had reviewed the study before that and changed its main test. The text of this paper for every possible result was written on 25 December 2026, before the first answer, and a program filled in the figures and chose the sentences. Sentences added or reworded after the result are listed in the study's log (`DEVIATIONS.md`). The scoring waited until the study that supplies the answers had its own result.

This is one of fifteen studies that make no new calls. Twelve were begun together on December 25, 2026, and three joined them later that day. Five of them (v0.94, v1.04, v1.05, v1.45 and v1.47) are tested on the same answers of v0.80. They are not independent of each other: an odd week or a habit of the three models would touch them all, and two that agree are not two independent confirmations. The results are not corrected for their number. A public register lists all fifteen with their question and state: <https://osf.io/ec6wh>, folder `registers/free_studies_2026-12-25`.

# 3. Results

The first answer was asked for on 26 December 2026 (UTC). The study that supplies the answers could use 16 of its 16 categories, and 16 of these have at least one price group here. Low price counts in 16 categories with 116 questions, and ready to pay more in 11 with 39. In all, 171 brands are judged.

## 3.1 The figure for the same price

The figure for the same price misses by 11.6 points on average, the brand's average by 25.8 and one figure for all brands of a category by 26.5. Against the brand's average the cut is 55% (95% interval 42% to 68%), and the bar is 10%. Against the one figure for all brands it is 56% (46% to 66%), and the bar is zero. Both intervals lie above their bars, so the test is confirmed.

In the words fixed before the first answer: "Our own questions of the same price predict a brand's share on other writers' price questions clearly better than the brand's average does." The figure for the same price has the smaller miss in 16 of the 16 categories.

![The miss of the figure for the same price and of the brand's average, by category.](figs/chart_01_miss.pdf){width=92%}

Table: The misses by category, in points. No row is a test.

| Category | Low price questions | Pay more questions | Brands | Same price | Brand's average | Category's average | Model |
|:------------------|---:|---:|---:|---:|---:|---:|---:|
| Airlines | 5 | none | 10 | 10.0 | 15.8 | 16.7 | 7.1 |
| Car insurance | 5 | none | 12 | 19.4 | 24.0 | 35.7 | 17.2 |
| Chocolate | 10 | 3 | 13 | 13.2 | 20.5 | 20.4 | 15.3 |
| Cookware | 6 | none | 11 | 6.8 | 32.1 | 36.0 | 12.9 |
| Dog food | 8 | none | 9 | 8.6 | 46.1 | 29.2 | 17.9 |
| Hotel chains | 7 | 3 | 13 | 7.6 | 19.8 | 20.3 | 11.3 |
| Jeans | 5 | 3 | 9 | 9.8 | 27.3 | 28.2 | 14.0 |
| Luggage | 8 | 3 | 9 | 7.1 | 32.6 | 30.8 | 16.0 |
| Makeup | 7 | 4 | 15 | 8.1 | 19.5 | 22.1 | 11.7 |
| Mattresses | 7 | 5 | 13 | 11.0 | 19.6 | 21.1 | 13.5 |
| Outdoor jackets | 7 | 4 | 10 | 9.6 | 29.3 | 30.4 | 17.8 |
| Packaged coffee | 8 | none | 11 | 13.6 | 38.1 | 26.9 | 23.6 |
| Running shoes | 6 | 5 | 6 | 12.4 | 16.9 | 32.6 | 9.6 |
| Shampoo | 9 | 3 | 10 | 13.4 | 20.6 | 19.7 | 16.4 |
| Skincare | 10 | 3 | 10 | 10.6 | 20.3 | 24.6 | 11.3 |
| Toothpaste | 8 | 3 | 10 | 24.2 | 30.8 | 29.3 | 24.9 |

## 3.2 The model beside it

The model uses all 24 questions and six things that a question can ask for. It misses by 15.0 points. Its cut against the figure for the same price is −30% (−53% to −6%), and the label is falsified. In the words fixed before the first answer: "a small model does worse, so the plain average is enough." The plain average in these words is the figure for the same price.

## 3.3 The margin

The margin was fixed on older answers and is meant to hold 90% of brands. Its half width is 36 points for the middle brand. It holds 96% of the judged brands and price groups on average over categories (92% to 99%), and the bar is 80%. The margin held. A margin of 30 points either way would have held 90% of the judged brands and price groups. That is over 20 points, so the figure is too rough for one brand.

## 3.4 Beside the tests

Table: Figures without a label. Misses in points, the cut against the brand's average in percent.

| What is counted | Categories | Same price | Brand's average | Model | Cut (95% interval) |
|:----------------------------------------|---:|---:|---:|---:|---:|
| Low price alone | 16 | 10.4 | 25.2 | 13.1 | 59 (47 to 71) |
| Ready to pay more alone | 11 | 13.4 | 24.3 | 17.5 | not worked out |
| All 24 questions of the others | 16 | 11.2 | 12.1 | 14.1 | 8 (0.4 to 16) |
| Their questions with no word on price | 16 | 16.3 | 13.3 | 17.3 | −23 (−34 to −12) |
| Without Claude Fable 5.2 | 16 | 11.7 | 25.0 | 14.9 | 53 (40 to 67) |
| Without GPT-6 Astra | 16 | 11.4 | 25.1 | 14.8 | 54 (44 to 65) |
| Without Gemini 4 Carbon | 16 | 12.3 | 25.6 | 15.6 | 52 (37 to 67) |
| Only GPT-6 Astra's questions | 16 | 13.1 | 26.9 | 15.8 | 51 (36 to 67) |
| Only Gemini 4 Carbon's questions | 11 | 11.5 | 24.3 | 15.0 | not worked out |
| Figures from the grid alone | 16 | 11.7 | 22.3 | 14.9 | 48 (37 to 59) |

On the others' questions that ask for neither price, the average of our own questions on a middle price misses by 16.3 points and the brand's average by 13.3. The registration did not expect a gain there. None of these rows is a test. Their labels were not worked out, so that no row can stand in for the main result. A row with fewer than 12 categories has no cut.

# 4. Discussion

Questions about a price are answered with partly other brands than our questions taken together, and the difference carries over from our wording to that of two other makers' models. A brand's average over all questions hides it. The study cannot say why a brand goes up when money is tight. A model may know prices, or may only have read that a brand is cheap.

The registration fixed what this means for a brand's report: "two shares can be reported side by side, low price and ready to pay more, as a picture of the category, with the margin beside every brand."

The registration adds, for every ending: "No ending supports a weighted score for a stated mix of buyers, because only price is tested."

# 5. Limitations

1. **Only price.** Need, occasion, "the best", the popular and the critics may work differently. More than half of the others' questions say nothing on price.
2. **Who asks.** AI models wrote all the questions. No real shopper's question is in them, and nobody knows the true mix of buyers.
3. **Small groups.** Some price groups have three questions, so part of every miss is luck. It hits all figures alike and makes the cut look smaller.
4. **The codes.** The drafter wrote the word lists after reading the questions. The session that coded them again was the same AI model, and no person coded them.
5. **Setting.** Five names an answer, three models, web search off, US English, a few days of December 2026.
6. **The margin** comes from free answers cut to their first five names. The main test does not use it.
7. **Makers.** Two of the three makers' models wrote questions that they also answer, and Claude wrote our own questions and answers them too.
8. **Ready to pay more** has enough questions in only 11 of 16 categories, so the result leans on low price.
9. **No link to buyers.** The study does not show that buyers ask such questions, or that being named leads to a sale.

# Declarations {-}

## Conflict of interest {-}

I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some of those brands are in this study. My employer had no role in this research. The ties with brands are listed in v0.80's registration, section 8. The makers of the three AI models have ties with the group too: Samsung Electronics is an investor in Anthropic, Google's owner is one of its largest customers, and Samsung SDS resells Claude and ChatGPT Enterprise. The same section gives the details.

## Financial interests {-}

Third System, the author's research entity, sells brand diagnostics based on the AIAS™ measure. CONFIRMED would help sell shares by price.

## No early use {-}

No figure of this study goes to a client or into a sales text before the paper and the full table are public.

## Funding and ethics {-}

Self-funded. No external funding supported this research. Ethics review was not applicable, as there were no human subjects. Nothing here is a statement about any company or its products.

## Use of AI tools {-}

From the registration: Anthropic's Claude (Opus 5.6) proposed the design and wrote this text, the word lists, the scorers and the tests. A separate session of the same model reviewed the kit before the lock, coded the questions again, wrote the second scorer from the text and changed the main test (`DEVIATIONS.md`, Entry 1). Claude Fable 5.2, from the same vendor, gives a third of the answers. The same model wrote the text of this paper for every ending and the programs that fill it. The author takes responsibility for the publication.

## Data and code availability {-}

The registration, the codes, the scorers and the results, with every judged brand in `v147_brands.csv`, are in the repository github.com/thirdsystem-aias/aias, branch `v1.47`, under `osf/methodology/v1_47/`, and at OSF (osf.io/ec6wh), folder `methodology/v1_47`. The answers are in the files of v0.80, folder `v80`.

# References {-}

González Castro, P. U. (2026a). *How Far Would a Brand's AI Score Move with Other Questions? A Pre-Registered Test of a Printed Margin of Error*. Open Science Framework, <https://osf.io/ec6wh>, folder `v75`.

González Castro, P. U. (2026b). *When AI Models Change, Does a Brand Jump the Same Way Whatever Is Asked? A Pre-Registered Test with 24 Other Questions*. Open Science Framework, <https://osf.io/ec6wh>, folder `methodology/v1_44`.

González Castro, P. U. (2026c). *AIAS™ Presence Measurement Protocol: Pre-Registration v0.80 (the most named brands)*. Open Science Framework, <https://osf.io/ec6wh>, folder `v80`.

Method papers of the AIAS™ Presence Measurement Protocol, by the same author: v1.2 (SSRN 6761698), v1.3 (SSRN 6797679), v1.4 (SSRN 6799479), v1.5 (SSRN 6810758) and v1.6 (SSRN 6816340). All are at <https://thirdsystem.ai/studies/>.
