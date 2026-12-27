---
title: "House Favorites? A Pre-Registered Test of Whether One AI Model's Lead with a Brand Repeats on Other Questions"
subtitle: "AIAS™ v0.94"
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

{\LARGE \textbf{House Favorites?}\par}\vspace{8pt}

{\large A Pre-Registered Test of Whether One AI Model's Lead\\ with a Brand Repeats on Other Questions\\ (AIAS™ v0.94)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue;\\ independent of the School of Visual Arts)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registration: \texttt{v0.94-prereg-r1} (commit \texttt{3da794d8}), locked on 25 December 2026 (UTC)\\
Answers: December 2026 (study v0.80)\\[16pt]

Working paper, 26 December 2026

\end{center}
\end{titlepage}

# Abstract {-}

Three AI models often treat the same brand differently. A brand manager may want to know which model to work on first, and that only makes sense if the difference lasts. This pre-registered study takes every brand that one model names at least 20 points more often than both others in half of the question sets, and measures the lead again in the other half. The answers cover 16 consumer categories with 48 questions each by different writers, and none of them existed when the rules were locked. Whether such leads repeat cannot be told, because only 7 categories had three finds or more and the rule asks for eight. There were too few leads to test. The 7 categories do not settle it either: 7 points of the lead are left on average (2 to 12), and the bar is 10. On the other side, a brand that one model names far less than both others keeps a gap of 4 points (1 to 7), and by the same rule such gaps do not repeat. The study cannot say why a model names a brand, or whether work on a model changes what it names.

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
| Only fame and luck | −4.5 | 0 | 3 | 97 | 0 | 0 |
| Habits that change with the writer | −7.5 | 0 | 0 | 100 | 0 | 0 |
| Weak habits on every brand | 6.9 | 0 | 63 | 37 | 0 | 0 |
| Middling habits on every brand | 16.8 | 98 | 2 | 0 | 98 | 62 |
| Strong habits on every brand | 27.6 | 100 | 0 | 0 | 100 | 100 |
| Few brands with a strong habit | 25.2 | 79 | 21 | 0 | 69 | 0 |
| No habits, one model answers with more luck | −0.7 | 0 | 0 | 100 | 0 | 100 |
| No habits, one model keeps to the famous | 16.1 | 94 | 6 | 0 | 0 | 0 |
| No habits, one model looks past the famous | −2.1 | 0 | 0 | 100 | 0 | 62 |

Luck and the writer of the questions never gave a yes on the leads. **Fame does.** If one model simply keeps to famous names, its leads last, and the rule for the word favorite kept that word out in all of those studies. The two sides can also come apart, which is why each has its own word.

## 2.5 What was expected

Older answers of the program (González Castro, 2026b) were used to choose the cuts and to make a forecast. In 69% of the draws from them the word was can't tell, in 27% they repeat and in 4% they don't repeat. For the other side it was 51%, 49% and 0%. The forecast is weak, because the older answers were free and covered five categories.

## 2.6 Order of events

The registration, the rules, a scorer written from the text alone and its checks were locked at a public tag on 25 December 2026 (UTC), before the first answer. The text of this paper for every possible result was written on 25 December 2026, also before the first answer, and a program filled in the figures and chose the sentences. Sentences added or reworded after the result are listed in the study's log (`DEVIATIONS.md`). The scoring waited until the study that supplies the answers had its own result.

This is one of fifteen studies that make no new calls. Twelve were begun together on December 25, 2026, and three joined them later that day. Five of them (v0.94, v1.04, v1.05, v1.45 and v1.47) are tested on the same answers of v0.80. They are not independent of each other: an odd week or a habit of the three models would touch them all, and two that agree are not two independent confirmations. The results are not corrected for their number. A public register lists all fifteen with their question and state: <https://osf.io/ec6wh>, folder `registers/free_studies_2026-12-25`.

# 3. Results

Over the six splits, 42 finds were made on the side of the leads and 60 on the other side. The leads stand for 23 different pairs of a brand and a model. Three finds or more were made in 7 categories for the leads and in 11 for the other side.

## 3.1 The leads

Only 7 categories have three finds or more, and the rule asks for eight. The word is CAN'T TELL, because there were too few leads to test. For the record, the average lead left over these 7 is 7 points, with a 95% interval of 2 to 12. That interval includes the bar of 10, and no average is interpreted.

The registration fixed what this means for a brand manager: "No advice either way."

![Points of lead and of gap left on the other questions, by category.](figs/chart_01_left.pdf){width=84%}

Table: Finds over the six splits, and the points left, by category. A "none" means fewer than three finds, or a category that the study of the answers could not use.

| Category | Leads found | Lead left | Gaps found | Gap left |
|:------------------|---:|---:|---:|---:|
| Airlines | 0 | none | 2 | none |
| Car insurance | 4 | 5 | 4 | 8 |
| Chocolate | 0 | none | 3 | 3 |
| Cookware | 2 | none | 2 | none |
| Dog food | 0 | none | 3 | 0 |
| Hotel chains | 3 | 13 | 3 | 1 |
| Jeans | 2 | none | 10 | 11 |
| Luggage | 3 | 1 | 4 | 9 |
| Makeup | 2 | none | 1 | none |
| Mattresses | 7 | 7 | 5 | 2 |
| Outdoor jackets | 1 | none | 2 | none |
| Packaged coffee | 4 | 4 | 3 | 0 |
| Running shoes | 1 | none | 0 | none |
| Shampoo | 5 | 1 | 8 | 4 |
| Skincare | 8 | 15 | 7 | 4 |
| Toothpaste | 0 | none | 3 | 0 |

## 3.2 May they be called favorites?

The word favorite was reserved for leads that repeat, so it is not used here. Entry 3 of the log promised the share of step 6 under two readings of brands that are level in one model's answers. If they share the middle of their places, as in the locked scorer, the leading model places the brand higher in its own order than both others do in 71% of the finds (50.04% to 92%). If they share the best place, it is 56% (44% to 68%). The word is not allowed under either reading, because it needs leads that repeat.

A model that keeps to a few famous names leads with all of them. The last two columns of the table show how narrow each model is.

Table: The leads by model. No row is a test.

| Model | Finds | Lead left | Higher in its own order | Brands a category | Names that go to its top five |
|:------------------|---:|---:|---:|---:|---:|
| Claude Fable 5.2 | 19 | 5 | 68% | 57 | 46% |
| GPT-6 Astra | 19 | 7 | 74% | 57 | 46% |
| Gemini 4 Carbon | 4 | 3 | 50% | 64 | 40% |

## 3.3 The other side

The average gap left is 4 points, with a 95% interval of 1 to 7 over 11 categories. The whole interval is under the bar, so the word is THEY DON'T REPEAT. Of the finds, 20% are still 10 points or more behind, and 65% are behind at all.

The registration fixed what this means for a brand manager: "Don't pick an AI to work on because of one set of questions."

## 3.4 The names

The appendix has the leads of 20 points or more over all 48 questions with the same model ahead in each of the four question sets. Their number is 2. On the other side, where one model trails in the same way, it is 2. In made-up answers without any habit, such leads come up 0.4 times on average in a study of 16 categories. The list is a description, and it is no ranking of brands. On the leads, the result gives no ground for building on them. On the gaps, the result is a warning against picking a model because of one set of questions.

Seven leads of 15 points or more had been named before the answers, from the older study v0.75 (González Castro, 2026b). This is what became of them. The two studies differ in their questions and in the form of the answers.

Table: The leads named beforehand, in points, by model and in alphabetical order.

| Model | Brand | Category | Lead in v0.75 | Lead in v0.80 |
|:------------------|:------------------|:------------------|---:|---:|
| Claude Fable 5.2 | La Roche-Posay | Skincare | 18 | 8 |
| GPT-6 Astra | Cetaphil | Skincare | 18 | 29 |
| GPT-6 Astra | Eucerin | Skincare | 29 | 4 |
| Gemini 4 Carbon | Allstate | Car insurance | 28 | −2 |
| Gemini 4 Carbon | Nationwide | Car insurance | 28 | 8 |
| Gemini 4 Carbon | Progressive | Car insurance | 16 | −6 |
| Gemini 4 Carbon | Travelers | Car insurance | 25 | 4 |

# 4. Discussion

The question stays open, because there were too few leads of 20 points to test. This is no sign that leads last, and no sign that they fade.

The other side has a result of its own, and it carries the advice on where to work first. On average such gaps shrink to under ten points on other questions, so one set of questions is no ground for picking a model.

For practice, the registration fixed one sentence on the leads ("No advice either way.") and one on the other side ("Don't pick an AI to work on because of one set of questions."). It also lists what no result can say: "Why an AI has a favorite, how to become one, whether work on an AI changes what it names, or that naming leads to sales. Or that a maker favors a brand on purpose."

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

I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some of those brands are in this study. My employer had no role in this research. v0.80's registration lists the ties found, in its section 8 and in `osf/v80/prereg/ties_v0_80.csv`. Of the seven brands of section 2, that list marks Eucerin, Cetaphil and Nationwide. All three makers of the measured models are tied to the group in some way: Samsung Electronics is an investor in Anthropic, Alphabet is one of its large customers, and Samsung SDS resells Claude and ChatGPT Enterprise. No model is flagged for that reason.

## Financial interests {-}

Third System, the author's research entity, sells brand diagnostics based on the AIAS™ measure. A result of THEY REPEAT, on either side, would help sell advice by AI.

## No early use {-}

From the registration: v0.80's promise on early use covers this study: no figure goes to a client or into a sales text before v0.80's table and answers are public.

## Funding and ethics {-}

Self-funded. No external funding supported this research. Ethics review was not applicable, as there were no human subjects. Brand names identify the brands, and no figure is a statement about a company or its products.

## Use of AI tools {-}

From the registration: Anthropic's Claude (Opus 5.6) proposed the design and wrote this text, the scripts, both scorers and the tests. Claude Fable 5.2, from the same vendor, gives a third of the answers. The same model wrote the text of this paper for every ending and the programs that fill it. The author takes responsibility for the publication.

## Data and code availability {-}

The registration, the scorers and the results, with every find in `v94_finds.csv`, are in the repository github.com/thirdsystem-aias/aias, branch `v0.94`, under `osf/v94/`, and at OSF (osf.io/ec6wh), folder `v94`. The answers are in the files of v0.80, folder `v80`.

# References {-}

González Castro, P. U. (2026a). *AIAS™ Presence Measurement Protocol: Pre-Registration v0.80 (the most named brands)*. Open Science Framework, <https://osf.io/ec6wh>, folder `v80`.

González Castro, P. U. (2026b). *How Far Would a Brand's AI Score Move with Other Questions? A Pre-Registered Test of a Printed Margin of Error*. Open Science Framework, <https://osf.io/ec6wh>, folder `v75`.

Method papers of the AIAS™ Presence Measurement Protocol, by the same author: v1.2 (SSRN 6761698), v1.3 (SSRN 6797679), v1.4 (SSRN 6799479), v1.5 (SSRN 6810758) and v1.6 (SSRN 6816340). All are at <https://thirdsystem.ai/studies/>.

# Appendix. The names {-}

**Descriptive. No row is a test.** A brand is listed if one model names it 20 points or more above both others over all 48 questions and is ahead in each of the four question sets, or trails in the same way. The three shares are percentages of answers. The order is alphabetical, by category and brand, and it is no ranking: the points compare three models on one brand, and they do not say how the brand stands against other brands. On the leads, the result gives no ground for building on them. On the gaps, the result is a warning against picking a model because of one set of questions. The table describes what the models said and is no statement about any company or its products.

Table: Ahead: one model names the brand far more than both others.

| Category | Brand | Model | Claude | GPT | Gemini | Points |
|:---------------|:------------------|:------------------|---:|---:|---:|---:|
| Skincare | Cetaphil | GPT-6 Astra | 27 | 56 | 27 | 29 |
| Skincare | Vanicream | GPT-6 Astra | 25 | 54 | 29 | 25 |

Table: Behind: one model names the brand far less than both others.

| Category | Brand | Model | Claude | GPT | Gemini | Points |
|:---------------|:------------------|:------------------|---:|---:|---:|---:|
| Jeans | Lee | Gemini 4 Carbon | 44 | 42 | 21 | 21 |
| Jeans | Levi's | Gemini 4 Carbon | 71 | 65 | 44 | 21 |

