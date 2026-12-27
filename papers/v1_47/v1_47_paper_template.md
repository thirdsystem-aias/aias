---
title: "A Share for Each Price? A Pre-Registered Test of Brand Shares in AI Answers to Price Questions"
subtitle: "AIAS™ Methodology v1.47"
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

{\LARGE \textbf{A Share for Each Price?}\par}\vspace{8pt}

{\large A Pre-Registered Test of Brand Shares in AI Answers to Price Questions\\ (AIAS™ Methodology v1.47)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue;\\ independent of the School of Visual Arts)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registration: \texttt{v1.47-prereg-r1} (commit \texttt{ {{lock_commit}} }), locked on {{lock_day}}\\
First answer asked for: {{first_call}}\\[16pt]

{{status}}

\end{center}
\end{titlepage}

# Abstract {-}

How often AI models name a brand depends on what people ask. This pre-registered study tests whether a brand needs a share for each price. The figure under test is a brand's plain average over our own questions on a low price, or over those of a buyer ready to pay more. It has to predict the brand's share on questions of the same price that models of two other makers wrote. Its rival is the brand's average over all our 24 questions. The answers come from three AI models and 16 consumer categories, and none of them existed when the rules were locked. {{>a_result}} {{>a_rough}} Only price is tested, and no shopper's own question is in the study.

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
{{WORLDS}}

Models that go by fame, by chance or by the writer of the questions are never confirmed, and neither is one that reacts to price in our own wording only. **Falsified does not mean that price does nothing.** The rows in which price counts a third as much, or in which one model of three follows it, are falsified in all or nearly all studies too.

## 2.6 Order of events

The registration, the codes of the questions, the older answers' figures and two scoring programs were locked at a public tag on {{lock_day}}. A separate session of the same AI model had reviewed the study before that and changed its main test. The text of this paper for every possible result was written on 25 December 2026, before the first answer, and a program filled in the figures and chose the sentences. Sentences added or reworded after the result are listed in the study's log (`DEVIATIONS.md`). The scoring waited until the study that supplies the answers had its own result.

{{>twelve}}

# 3. Results

{{>counted}}
{{?X}}

{{>fixed}}
{{/X}}{{?R}}

## 3.1 The figure for the same price

{{>main}} {{>worse}}

{{>fixed}} {{>better}}

![The miss of the figure for the same price and of the brand's average, by category.](figs/chart_01_miss.pdf){width=92%}

Table: The misses by category, in points. No row is a test.

| Category | Low price questions | Pay more questions | Brands | Same price | Brand's average | Category's average | Model |
|:------------------|---:|---:|---:|---:|---:|---:|---:|
{{CATEGORIES}}

## 3.2 The model beside it

{{>second}}

## 3.3 The margin

{{>margin}} {{>needed_says}}

## 3.4 Beside the tests

Table: Figures without a label. Misses in points, the cut against the brand's average in percent.

| What is counted | Categories | Same price | Brand's average | Model | Cut (95% interval) |
|:----------------------------------------|---:|---:|---:|---:|---:|
{{SIDE}}

{{>neither}} {{>side_care}}
{{/R}}

# 4. Discussion

{{>d1}}

{{>d2}}

The registration adds, for every ending: {{>d3}}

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

{{COI}}

## Financial interests {-}

{{INTERESTS}}

## No early use {-}

{{EARLY}}

## Funding and ethics {-}

Self-funded. No external funding supported this research. Ethics review was not applicable, as there were no human subjects. Nothing here is a statement about any company or its products.

## Use of AI tools {-}

From the registration: {{AI}} The same model wrote the text of this paper for every ending and the programs that fill it. The author takes responsibility for the publication.

## Data and code availability {-}

The registration, the codes, the scorers and the results, with every judged brand in `v147_brands.csv`, are in the repository github.com/thirdsystem-aias/aias, branch `v1.47`, under `osf/methodology/v1_47/`, and at OSF (osf.io/ec6wh), folder `methodology/v1_47`. The answers are in the files of v0.80, folder `v80`.

# References {-}

González Castro, P. U. (2026a). *How Far Would a Brand's AI Score Move with Other Questions? A Pre-Registered Test of a Printed Margin of Error*. Open Science Framework, <https://osf.io/ec6wh>, folder `v75`.

González Castro, P. U. (2026b). *When AI Models Change, Does a Brand Jump the Same Way Whatever Is Asked? A Pre-Registered Test with 24 Other Questions*. Open Science Framework, <https://osf.io/ec6wh>, folder `methodology/v1_44`.

González Castro, P. U. (2026c). *AIAS™ Presence Measurement Protocol: Pre-Registration v0.80 (the most named brands)*. Open Science Framework, <https://osf.io/ec6wh>, folder `v80`.

Method papers of the AIAS™ Presence Measurement Protocol, by the same author: v1.2 (SSRN 6761698), v1.3 (SSRN 6797679), v1.4 (SSRN 6799479), v1.5 (SSRN 6810758) and v1.6 (SSRN 6816340). All are at <https://thirdsystem.ai/studies/>.
