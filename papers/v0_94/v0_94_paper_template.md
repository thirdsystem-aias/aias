---
title: "House Favorites? A Pre-Registered Test of Whether One AI Model's Lead with a Brand Repeats on Other Questions"
subtitle: "AIAS™ v0.94"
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

{\LARGE \textbf{House Favorites?}\par}\vspace{8pt}

{\large A Pre-Registered Test of Whether One AI Model's Lead\\ with a Brand Repeats on Other Questions\\ (AIAS™ v0.94)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue;\\ independent of the School of Visual Arts)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registration: \texttt{v0.94-prereg-r1} (commit \texttt{ {{lock_commit}} }), locked on {{lock_day}}\\
Answers: December 2026 (study v0.80)\\[16pt]

{{status}}

\end{center}
\end{titlepage}

# Abstract {-}

Three AI models often treat the same brand differently. A brand manager may want to know which model to work on first, and that only makes sense if the difference lasts. This pre-registered study takes every brand that one model names at least 20 points more often than both others in half of the question sets, and measures the lead again in the other half. The answers cover 16 consumer categories with 48 questions each by different writers, and none of them existed when the rules were locked. {{>a_result}} {{>a_fav}} {{>a_side}} The study cannot say why a model names a brand, or whether work on a model changes what it names.

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; large language models; brand recommendation; differences between models; regression to the mean; prompt sensitivity

**JEL codes:** M31; M37, L86, L15, D83

# 1. Introduction

A brand that one AI model names in half of its answers and two others in a quarter seems to have a friend and two tasks. Whether that is so depends on what lies behind the difference. **Luck** is one candidate. With three models, dozens of brands and few questions, some gaps are large by accident, and whoever looks for the largest finds them. **The questions** are another, since a model may like a brand in the answers to one writer's questions only. **A habit of the model** is the third, and the only one worth acting on.

A habit can be of two kinds. A model may like a brand more than the others do. Or it may keep to a few famous names, and then it leads with every one of them. Both last. Only the first deserves the word favorite, and the study has a rule for that word.

# 2. Method

## 2.1 The answers

The answers were collected for another registered study, v0.80, which asks whether the most named brand of a category stays the same when another writer asks (González Castro, 2026a). It covers 16 consumer categories with 48 questions each, in four sets of 12: one from a fixed grid, one by a Claude model, one by GPT-6 Astra and one by Gemini 4 Carbon. Claude Fable 5.2, GPT-6 Astra and Gemini 4 Carbon answer every question once, with web search off, and name five brands. There is no fixed list of brands. No model was asked anything for the present study. Counting how often AI models name a brand follows the program's method papers, which the references list in one line.

A question counts if all three models answered it. A category leaves if one of its four sets keeps fewer than 10 of its 12 questions.

## 2.2 Finding and testing

**Lead.** The share of a model's answers that name the brand, less the higher share of the two other models. Each question set counts alike.

**Find and test.** The four sets are split into two and two, in all six ways. Two sets find: every brand and model with a lead of 20 points or more is a find. The other two test, and the lead of the same model with the same brand is measured again there. The sets that test took no part in the finding, so luck cannot help.

**The figure.** A category's figure is the average of the leads left over all its finds in the six splits. A category needs three finds. The main figure is the average over categories, with a 95% interval from Student's t.

Table: The registered rule. The bar of 10 points is half of the lead that makes a find, and it is a judgment made before any answer.

| Word | Rule |
|:-----------------------|:--------------------------------------------------|
| They repeat | the whole interval is at or above 10 points |
| They don't repeat | the whole interval is under 10 points |
| Can't tell | anything else, or fewer than 8 categories |

## 2.3 The word favorite and the other side

A model that keeps to famous names has the same order of brands as the others, and a steeper one. For each find the study therefore asks whether the leading model places the brand higher in its own order than both others do in theirs. The word favorite is used only if the leads repeat and the whole interval of this share is above one half.

The other side is measured in the same way: a brand that one model names at least 20 points less than *both* others do. Advice on which model to look at first rests on this figure and on no other.

## 2.4 What simpler models would do

Before the lock, the rules were run on made-up models with known habits, 200 studies each.

Table: Made-up AI models, from the registration. All columns but the first figure are percentages of 200 made-up studies.

| Made-up models | Points left | Repeat | Can't tell | Don't repeat | Called favorites | Other side repeats |
|:-----------------------------------|---:|---:|---:|---:|---:|---:|
{{WORLDS}}

Luck and the writer of the questions never gave a yes on the leads. **Fame does.** If one model simply keeps to famous names, its leads last, and the rule for the word favorite kept that word out in all of those studies. The two sides can also come apart, which is why each has its own word.

## 2.5 What was expected

Older answers of the program (González Castro, 2026b) were used to choose the cuts and to make a forecast. In 69% of the draws from them the word was can't tell, in 27% they repeat and in 4% they don't repeat. For the other side it was 51%, 49% and 0%. The forecast is weak, because the older answers were free and covered five categories.

## 2.6 Order of events

The registration, the rules, a scorer written from the text alone and its checks were locked at a public tag on {{lock_day}}, before the first answer. The text of this paper for every possible result was written on 25 December 2026, also before the first answer, and a program filled in the figures and chose the sentences. Sentences added or reworded after the result are listed in the study's log (`DEVIATIONS.md`). The scoring waited until the study that supplies the answers had its own result.

{{>twelve}}

# 3. Results

{{>counted}}
{{?R}}

## 3.1 The leads

{{>main}} {{>below}}

{{>fixed_h}}

{{>tip}} {{>clean}}

![Points of lead and of gap left on the other questions, by category.](figs/chart_01_left.pdf){width=84%}

Table: Finds over the six splits, and the points left, by category. A "none" means fewer than three finds, or a category that the study of the answers could not use.

| Category | Leads found | Lead left | Gaps found | Gap left |
|:------------------|---:|---:|---:|---:|
{{CATEGORIES}}

## 3.2 May they be called favorites?

{{>fav}}

{{>narrow}}

Table: The leads by model. No row is a test.

| Model | Finds | Lead left | Higher in its own order | Brands a category | Names that go to its top five |
|:------------------|---:|---:|---:|---:|---:|
{{BY_AI}}

## 3.3 The other side

{{>side}} {{>below_b}}

{{>fixed_b}}

## 3.4 The names

{{>names}} {{>names_no}} {{>names_warn}}

Seven leads of 15 points or more had been named before the answers, from the older study v0.75 (González Castro, 2026b). This is what became of them. The two studies differ in their questions and in the form of the answers.

Table: The leads named beforehand, in points, by model and in alphabetical order.

| Model | Brand | Category | Lead in v0.75 | Lead in v0.80 |
|:------------------|:------------------|:------------------|---:|---:|
{{EXPECTED}}
{{/R}}

# 4. Discussion

{{>d_h}}

{{>d_b}}

{{>practice}} {{>no_say}}

# 5. Limitations

1. **Setting.** Three models, one week, US English, interfaces for programs, web search off. The apps that people use may differ.
2. **Five names.** A brand that one model always puts sixth has a share of zero, and a small difference in liking can look large.
3. **The questions** all come from AI models or from a rule built on an AI model's words.
4. **The splits** use the same answers in turn. That steadies a category's figure. The interval rests on the categories, 16 at most.
5. **Weights.** Categories count alike, whether they have three finds or thirty.
6. **Luck in one lead.** Each question is asked once, and a lead over 24 questions moves by about 10 points through luck alone.
7. **The higher of two.** A lead is measured against the higher of two others, which luck pushes up. That leans toward a no, by up to about 5 points.

# Declarations {-}

## Conflict of interest {-}

{{COI}}

## Financial interests {-}

{{INTERESTS}}

## No early use {-}

From the registration: {{EARLY}}

## Funding and ethics {-}

Self-funded. No external funding supported this research. Ethics review was not applicable, as there were no human subjects. Brand names identify the brands, and no figure is a statement about a company or its products.

## Use of AI tools {-}

From the registration: {{AI}} The same model wrote the text of this paper for every ending and the programs that fill it. The author takes responsibility for the publication.

## Data and code availability {-}

The registration, the scorers and the results, with every find in `v94_finds.csv`, are in the repository github.com/thirdsystem-aias/aias, branch `v0.94`, under `osf/v94/`, and at OSF (osf.io/ec6wh), folder `v94`. The answers are in the files of v0.80, folder `v80`.

# References {-}

González Castro, P. U. (2026a). *AIAS™ Presence Measurement Protocol: Pre-Registration v0.80 (the most named brands)*. Open Science Framework, <https://osf.io/ec6wh>, folder `v80`.

González Castro, P. U. (2026b). *How Far Would a Brand's AI Score Move with Other Questions? A Pre-Registered Test of a Printed Margin of Error*. Open Science Framework, <https://osf.io/ec6wh>, folder `v75`.

Method papers of the AIAS™ Presence Measurement Protocol, by the same author: v1.2 (SSRN 6761698), v1.3 (SSRN 6797679), v1.4 (SSRN 6799479), v1.5 (SSRN 6810758) and v1.6 (SSRN 6816340). All are at <https://thirdsystem.ai/studies/>.

{{?R}}
# Appendix. The names {-}

**Descriptive. No row is a test.** A brand is listed if one model names it 20 points or more above both others over all 48 questions and is ahead in each of the four question sets, or trails in the same way. The three shares are percentages of answers. The order is alphabetical, by category and brand, and it is no ranking: the points compare three models on one brand, and they do not say how the brand stands against other brands. {{>names_warn}} The table describes what the models said and is no statement about any company or its products.

{{NAMES}}
{{/R}}
