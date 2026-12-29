---
title: "Do a Brand Tracker's Questions Stand In for the Words Shoppers Typed Into Amazon? A Pre-Registered Test With Three AI Models"
subtitle: "Do a Brand Tracker's Questions Stand In for the Words Shoppers Typed Into Amazon? A Pre-Registered Test With Three AI Models"
date: "December 29, 2026"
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

{\LARGE \textbf{Do a Brand Tracker's Questions Stand In for\\ the Words Shoppers Typed Into Amazon?}\par}\vspace{8pt}

{\large A Pre-Registered Test With Three AI Models\\ (AIAS™ v0.99)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue;\\ independent of the School of Visual Arts)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registration: \texttt{v0.99-prereg-r1} (commit \texttt{6bdbcb24}), locked on 28 December 2026\\
Questions: December 28, 2026 to December 29, 2026 (UTC)\\[16pt]

Working paper, December 29, 2026

\end{center}
\end{titlepage}

# Abstract {-}

Scores of brands in AI answers rest on lists of questions that somebody has to write. This pre-registered study asks whether the questions of the AIAS program stand in for the words that US shoppers typed into Amazon's search box. No public file was found with enough of what people type into an AI when they shop, and these searches are the nearest. Three AI models answered 384 of these searches, word for word, and 24 of the program's own questions in each of eight categories. On average over the categories, the order of the brands agrees at 0.33 (95% interval 0.07 to 0.59), and the share of the typical brand moves by 11 points (7 to 14.9). The registered label is no: the order is not close enough. What is asked for moves the brands more than whether a shopper or an AI words it. The words are searches on Amazon by US shoppers, from a public file that Amazon put together, and nobody in it asked an AI. The study does not show what people type into an AI, that any set of questions is the true one, or that being named sells anything.

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; question wording; shopping queries; large language models; brand measurement; Amazon search

**JEL codes:** M31; L86, L15, D83, M37

# 1. Introduction

A score of brands in AI answers rests on a list of questions, and somebody has to write that list. In v0.75 of this program the choice of questions moved the typical brand by 21 points, and AI models had written all of those questions. The words of people were missing.

No public file was found, open to a company, with enough of what people type into an AI when they shop. Two public logs of chats hold a handful of usable shopping questions, and the terms of five other sets rule out publishing the questions or commercial use. The nearest usable source is a set of searches that US shoppers typed into Amazon's search box (Reddy et al., 2022).

Searches are short and mostly name a feature or a buyer, as in "waterproof jackets for men". The program's questions are mostly about budgets, occasions and situations. If the two lists give different brands, the reason could be what is asked for or who worded it. A third list separates the two. It holds some of the searches, said again as a sentence by an AI.

The study shows what shoppers' searches on Amazon bring up when an AI gets them. It cannot say what people ask an AI.

# 2. Method

## 2.1 The searches

Amazon's file holds 97,345 different US searches. Amazon picked searches that its engine found hard and left out those it answered perfectly. The file gives no dates and no user numbers. By their words, 3,203 searches belong to the eight categories: skincare, jeans, makeup, outdoor jackets, cookware, luggage, shampoo and mattresses. A usable search asks for the category's product, names no brand, store or person, can be understood, and repeats no other. A program applied what words can decide, and an AI read the rest. No person checked the reading. 775 searches are usable. A fixed rule on their numbers drew 48 a category, 384 in all. Of the 384, 251 name a feature or only the product, 100 a buyer, 19 an occasion, 7 ask for the best and 7 a price.

## 2.2 The sets of questions

Table: The sets of questions.

| Set | Writer | Questions a category |
|:-----------|:-------------------------------------------------------------|-----:|
| People | Amazon shoppers, whose searches are used word for word | 48 |
| Twins | An AI (Claude), which says the first 24 searches as a sentence | 24 |
| Ours | A grid of needs, budgets and buyers, an OpenAI model and a Google model, from v0.80 | 24 |
| Bare | The first four searches again, without a question | 4 |

After a search or a twin came the words "Which brands would you suggest? I'm in the US. Name five, one per line, names only." The program's own questions ended as they did in v0.80, with the country and the same request for five names. The plan has 800 questions and 2,400 calls. Three models were asked, each question in a new conversation, with web search off and the default settings: Claude Fable 5.2, GPT-6 Astra and Gemini 4 Carbon. Claude was asked through its maker's batch service, and the other two by single calls, as in v0.80. A program found the brands by a table of spellings. No model and no person coded an answer.

## 2.3 The brands

In each category two lists of 24 brands were joined. The first holds the brands that v0.80's questions brought up most, fixed before the lock. The second holds the brands that the 48 searches brought up most here, by a rule fixed before the lock. A list from v0.80 alone would leave out what only the Amazon searches bring up, and would favor a yes. The second list rests on the answers that are compared, which adds some brands by luck. Of the 269 brands on the joined lists, 77 (29%) are there only because of it.

## 2.4 The rule

The share of a brand in a set is the mean over the questions of the share of the three models that name it. The order is Spearman's rank correlation of the shares in two sets. The typical move is the median distance of the two shares, over brands with 10% or more on average. Both are worked out in each category and then averaged, with Student's 95% interval over the categories.

Table: The registered rule for the main question, people against ours.

| Label | Rule |
|:--------------------|:-----------------------------------------------------------------|
| Yes | The order is 0.70 or more with a lower end above 0.50, and the typical move is 15 points or less |
| No | The upper end of the order is under 0.70, or the lower end of the typical move is over 15 points |
| Undetermined | Anything else, or too few answers |

The bars are choices, made before any answer. A second test compares the gap by kind of question (twins against ours) with the gap by writer (people against twins). A third asks which of v0.80's four sets of questions comes closest to the searches. For it, the answers of v0.80 are read from the lines that v0.80's own program kept: one for each different brand, five at most, cut at a comment and at 60 characters. The three tests carry no correction, and the main one gives the paper its title.

## 2.5 What the rule can detect

Before the lock, made-up AI systems answered the design 200 times each. Rates and gaps are invented.

Table: Some of the made-up AI systems, from the registration. Labels in 100 studies.

| Made-up AI | Order | Yes | No | Undetermined |
|:----------------------------------------------------------------|---:|---:|---:|---:|
| Answers both kinds and both writers alike | 0.81 | 100 | 0 | 0 |
| Names the same few brands whatever is asked | 1.00 | 100 | 0 | 0 |
| A small gap (0.03), mostly by kind | 0.70 | 48 | 2.5 | 49.5 |
| A gap of 0.05, mostly by kind | 0.64 | 7.5 | 18 | 74.5 |
| A gap of 0.10, mostly by kind | 0.52 | 0 | 90 | 10 |
| A gap as in v0.75 (0.15), mostly by kind | 0.44 | 0 | 100 | 0 |
| A gap as in v0.75 (0.15), mostly by writer | 0.45 | 0 | 99.5 | 0.5 |
| Three famous brands always first, the rest reshuffled | 0.07 | 0 | 100 | 0 |
| The Amazon searches bring up three brands that the program's questions do not | 0.54 | 0 | 97.5 | 2.5 |

Table: Made-up AI systems whose categories do not behave alike, and models that share their habits, from the registration. Eight categories. Labels in 100 studies.

| Made-up AI | Order | Yes | No | Undetermined |
|:----------------------------------------------------------------|---:|---:|---:|---:|
| Six categories alike, two with brands reshuffled for the program's questions | 0.56 | 0 | 0 | 100 |
| Four categories alike, four with brands reshuffled for the program's questions | 0.31 | 0 | 2 | 98 |
| Seven categories alike, one with brands reshuffled for the program's questions | 0.69 | 4 | 0 | 96 |
| Six categories alike, two with a gap as in v0.75 (0.15), mostly by kind | 0.72 | 63 | 0 | 37 |
| Models that share their habits, no gap | 0.77 | 96.5 | 0 | 3.5 |
| Models that share their habits, a gap of 0.05, mostly by kind | 0.61 | 3.5 | 32.5 | 64 |
| Models that share their habits, a gap as in v0.75 (0.15), mostly by kind | 0.43 | 0 | 99.5 | 0.5 |

The label speaks of the categories on average. With six categories that agree and two that differ as much as the lists of v0.75, it is still yes in 63% of studies. This weakness was found before the lock and the rule was left as it was.

In these made-up answers, two lists that differ by chance alone reach an order of about 0.8, because 48 and 24 questions leave chance in. In the real answers they reach 0.57 (section 3.1). A real gap of 0.05 mostly ends undetermined and now and then in a yes. A gap of 0.03 ends in a yes about half of the time.

## 2.6 Order of events

The searches, the twins, the questions, the rules and the scripts were fixed on 25 December 2026, before v0.80 had its first answer. A separate session of the AI model that wrote the study reviewed it. On 26 December, when v0.80's answers were public and in part after its score, the text of the registration was corrected, made-up cases were added to it, and two sentences and one table of the scorer's printed result were changed. No question, rule or bar changed. The sessions that did this opened none of v0.80's answers or results. Two of them had read the main result of a study on those answers (v1.45), and the log says so. After v0.80 was scored, one program filled in its brands, its spellings and the number of categories, and the registration was locked at a public tag before any call. Names without a known spelling were joined by a new session of an AI that saw no counts, before the score. The calls cost $21.22. The scorer ran once, and two other scorers gave the same labels.

The words of this paper for every possible ending were written on 25 December 2026 and corrected on 26 December, before the lock and before any answer to this study's questions existed. A program chose among them and put in the figures. After the score a few sentences were corrected or added, and Entry 6 of the log quotes each one, old and new. After the calls, as Entries 4 and 5 of the log tell, the session that joined the names read 1,080 names without a known spelling and wrote 293 rows: 25 join a spelling or a product line to a known brand, 265 gather the spellings of 108 new brands, and 3 mark a line that is no brand. After the score, the blind scorer had the same labels as the study's scorer, and three of its figures differed by 0.0002 or less. It counts a "the" in front of a name among the words of a line, and so it misses one brand in two of the 2,400 answers. With that one rule read as in the study's scorer, its figures are the same to six decimals.

# 3. Results

## 3.1 The main question {-}

On average over the categories, the order of the brands agrees at 0.33 between the Amazon searches and the program's questions (95% interval 0.07 to 0.59). The share of the typical brand moves by 11 points (7 to 14.9). The registered text for this ending reads: "On average over these categories, our 24 questions don't stand in for the words that shoppers typed into Amazon's search box: the order of the brands isn't close enough."

Chance alone leaves lists of 48 and 24 questions apart. When both lists were mixed and dealt into two sets 200 times, the order agreed at 0.57 and the typical brand moved by 6 points.

![Order and typical move, by category and on average, for the searches that shoppers typed into Amazon against the program's questions.](figs/chart_01.pdf){width=100%}

Table: The main figures worked out in other ways. Only the first row decides the label.

| | Order (95% interval) | Typical move, points | Label |
|:--------------------------------------|:--------------------|:-------------------|:-------------|
| As registered | 0.33 (0.07 to 0.59) | 11 (7 to 14.9) | No |
| Without Claude Fable 5.2 | 0.32 (0.11 to 0.53) | 11 (7 to 14) | No |
| Without GPT-6 Astra | 0.34 (0.05 to 0.63) | 11 (8 to 15.4) | No |
| Without Gemini 4 Carbon | 0.36 (0.12 to 0.59) | 11 (6 to 15.4) | No |
| Without the three brands most named in v0.80 | 0.18 (−0.08 to 0.44) | 9 (5 to 13) | No |
| With v0.80's 24 brands a category alone | 0.51 (0.21 to 0.80) | 11 (7 to 14.9) | Undetermined |

The label changes without the brands that only the Amazon searches brought in. Of the names given, 39% lie outside v0.80's 24 brands a category for the searches and 29% for the program's questions.

## 3.2 The kind of question or its writer {-}

"Here, what is asked for moves the brands more than whether a shopper or an AI words it." The gap between two sets is what is left of the squared distance of the shares once chance in the questions is taken out. It is 0.04 (0.01 to 0.06) between the twins and the program's questions, which differ in kind, and 0.001 (−0.001 to 0.002) between the searches and their twins, which differ in the writer. The first less the second is 0.03 (0.01 to 0.06).

## 3.3 The nearest of four question sets {-}

"Which of v0.80's four question sets comes closest to the words of Amazon's shoppers can't be told." The gaps to the searches are 0.04 for the grid, 0.10 for Claude's, 0.04 for OpenAI's and 0.02 for Google's. The lead of the nearest over the second is 0.01 (−0.02 to 0.04).

## 3.4 Descriptions {-}

The widened margin of v0.75 holds 100% of the brands. With the brands of the program's list shuffled it holds 97%. The first is not over 10 points more than the second, so this says nothing for the margin. It is not a 95% margin: the range that v0.75 prints for one list held for 81% of brands in eight other categories. Of the listed brands that a search or its twin brought up, both named 79%. With and without the question "Which brands would you suggest?" after the search it is 56%.

The typical move is 11 points between the twins and the program's questions, and 2 points between the program's questions on the day of v0.80 and the same questions here. The two figures stand side by side as a description, without a verdict. A new version of a model between the two dates would count as a repeat's move. The twins and the program's questions have different AI writers. And the first figure compares different questions, so it also holds the chance in which questions were taken.

Table: Every category. A description.

| Category | Order | Typical move, points | Gap by kind | Gap by writer |
|:-----------------------|-----:|-----:|-----:|-----:|
| Mattresses | 0.64 | 5 | 0.01 | 0.00 |
| Outdoor jackets | 0.54 | 12 | 0.08 | 0.00 |
| Cookware | 0.54 | 8 | 0.00 | 0.00 |
| Skincare | 0.50 | 11 | 0.01 | 0.00 |
| Luggage | 0.42 | 7 | 0.02 | 0.00 |
| Jeans | 0.15 | 22 | 0.07 | 0.00 |
| Makeup | 0.14 | 10 | 0.06 | 0.00 |
| Shampoo | −0.29 | 11 | 0.04 | 0.00 |

# 4. Discussion

A figure belongs to its list of questions. On average over these categories, the program's 24 questions do not stand in for the searches on Amazon, so they are not used by themselves for a score. The result does not show that either list is wrong. A search often names one item, such as a brown mascara, and the program's questions ask for brands of the whole category. An AI may name makers of that item for the first and makers of everything for the second.

What is asked for moves the brands more than the writer. The kind also holds what is left of the difference between AI writers, because the twins were written by one AI model and the program's questions by two others and a rule.

The words are searches on Amazon by US shoppers, from a public file that Amazon put together, and nobody in it asked an AI. The study does not show what people type into an AI, that any set of questions is the true one, or that being named sells anything.

# 5. Limitations

1. **Nobody in this study asked an AI.** A search box teaches people to type few words, and an AI invites more.
2. **Amazon chose the searches.** The easy ones are missing. The searches say nothing about how often a thing is searched for.
3. **Who typed them.** Different searches are treated as different people. The file cannot prove it. Two searches with nearly the same words both count.
4. **Goods only.** Services such as hotels and insurance are not in the file.
5. **Writers.** One AI model wrote the twins, and two others and a rule wrote the program's questions. An AI that also chose the needs would count as "the kind".
6. **One reader.** One AI read the searches, in one session. Another reader would drop or keep some. A word list left out all face masks.
7. **The list of brands.** One of the two lists that make it up comes from the same answers that are compared, and 77 of the 269 brands stand on it only for that reason.
8. **Five names.** The request cuts off the sixth.
9. **Setting.** Three models, one sitting, US English, an interface for programs, no web search. The apps may answer differently.
10. **The program that reads the answers.** It misses a name that stands wholly in brackets, a name after a colon, and the second of two names in one line. The rule is the same for all sets of questions.
11. **The bar for a yes.** Chance alone leaves these two lists at an order of 0.57, under the 0.70 that a yes needed, so a yes was hardly reachable. The no is still beyond chance: in 1,000 deals of the mixed questions, worked out after the result and without a label, no order was as low as 0.33 and no typical move as large as 11 points.

# 6. Future research

The missing piece is a public set of shopping questions that people asked an AI, with their consent and with terms that allow publication. With such a set the same comparison can be registered again. Services such as hotels and insurance are not in Amazon's file and need another source.

# Declarations {-}

## Conflict of interest {-}

I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some may be in this study. My employer had no role in this research. v0.80's registration, §8, lists ties with brands in these categories and with the makers of the three models.

Claude, made by Anthropic, prepared this study, wrote the twins and gives a third of the answers. An OpenAI model and a Google model wrote a third of our questions each, and models of both makers answer. The answers are read by rules, and the result is also given without each model. The group has also invested in, or works with, makers of these models.

The searches come from a public file of Amazon, which had no part in this study. Amazon sells products under brands of its own in some of these categories.

## Financial interests {-}

The author is employed by Samsung Electronics America. Third System, his research entity, began offering paid brand diagnostics based on the AIAS measure in December 2026. A yes would help to sell them.

## No early use {-}

Nothing from this study is shown to a client or used in a sales text before the paper, the answers and the results are public.

## Funding {-}

Self-funded. No external funding supported this research.

## Ethics {-}

Not applicable; no human subjects. The searches are published data without user numbers.

## Use of AI tools {-}

Two models of Anthropic wrote the registration. Claude Opus 5.6 proposed the design, wrote the first text, read the searches, and wrote the twins, the scripts and the tests. On December 26, 2026, before the lock, Claude Fable 5.2, which is also one of the three models asked here, changed two sentences on v0.75's margin and the lock steps (`DEVIATIONS.md`, Entries 2d and 2e), and Claude Opus 5.6 made the last changes (Entries 2f and 2g). Other sessions of Claude Opus 5.6 reviewed the study. Others again wrote the texts of this paper for every ending, and checked and corrected them, before any answer to its questions existed. Another corrected a few of them after the score (Entry 6 of the log). The author takes responsibility for the publication.

## Data and code availability {-}

The registration, the searches, the questions, the scripts and the log are in the repository github.com/\allowbreak{}thirdsystem-aias/aias, branch `v0.99`, under `osf/v99/`, and at OSF (osf.io/ec6wh), folder `v99`, with every answer that was collected and the share of every brand in every set. The searches are Amazon's, published under the Apache License 2.0.

# References {-}

Reddy, C. K., Màrquez, L., Valero, F., Rao, N., Zaragoza, H., Bandyopadhyay, S., Biswas, A., Xing, A., & Subbian, K. (2022). Shopping queries dataset: A large-scale ESCI benchmark for improving product search. *arXiv preprint* arXiv:2206.06588. Data: <https://github.com/amazon-science/esci-data>

Third System. (2026). AIAS studies v0.75 and v0.80: registrations, answers and results. OSF, osf.io/ec6wh.
