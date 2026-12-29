---
title: "Do a Brand Tracker's Questions Stand In for the Words Shoppers Typed Into Amazon? A Pre-Registered Test With Three AI Models"
subtitle: "Do a Brand Tracker's Questions Stand In for the Words Shoppers Typed Into Amazon? A Pre-Registered Test With Three AI Models"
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

{\LARGE \textbf{Do a Brand Tracker's Questions Stand In for\\ the Words Shoppers Typed Into Amazon?}\par}\vspace{8pt}

{\large A Pre-Registered Test With Three AI Models\\ (AIAS™ v0.99)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue;\\ independent of the School of Visual Arts)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registration: \texttt{v0.99-prereg-r1} (commit \texttt{ {{lock_commit}} }), locked on {{lock_date}}\\
Questions: {{collected_on}} (UTC)\\[16pt]

{{status}}

\end{center}
\end{titlepage}

# Abstract {-}

{{ABSTRACT}}

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; question wording; shopping queries; large language models; brand measurement; Amazon search

**JEL codes:** M31; L86, L15, D83, M37

# 1. Introduction

A score of brands in AI answers rests on a list of questions, and somebody has to write that list. In v0.75 of this program the choice of questions moved the typical brand by 21 points, and AI models had written all of those questions. The words of people were missing.

No public file was found, open to a company, with enough of what people type into an AI when they shop. Two public logs of chats hold a handful of usable shopping questions, and the terms of five other sets rule out publishing the questions or commercial use. The nearest usable source is a set of searches that US shoppers typed into Amazon's search box (Reddy et al., 2022).

Searches are short and mostly name a feature or a buyer, as in "waterproof jackets for men". The program's questions are mostly about budgets, occasions and situations. If the two lists give different brands, the reason could be what is asked for or who worded it. A third list separates the two. It holds some of the searches, said again as a sentence by an AI.

The study shows what shoppers' searches on Amazon bring up when an AI gets them. It cannot say what people ask an AI.

# 2. Method

## 2.1 The searches

Amazon's file holds 97,345 different US searches. Amazon picked searches that its engine found hard and left out those it answered perfectly. The file gives no dates and no user numbers. By their words, {{n_found}} searches belong to the {{n_asked}} categories: {{asked_names}}. A usable search asks for the category's product, names no brand, store or person, can be understood, and repeats no other. A program applied what words can decide, and an AI read the rest. No person checked the reading. {{n_usable}} searches are usable. A fixed rule on their numbers drew 48 a category, {{n_people}} in all. Of the {{n_people}}, {{KINDS}}.

## 2.2 The sets of questions

Table: The sets of questions.

| Set | Writer | Questions a category |
|:-----------|:-------------------------------------------------------------|-----:|
| People | Amazon shoppers, whose searches are used word for word | 48 |
| Twins | An AI (Claude), which says the first 24 searches as a sentence | 24 |
| Ours | A grid of needs, budgets and buyers, an OpenAI model and a Google model, from v0.80 | 24 |
| Bare | The first four searches again, without a question | 4 |

After a search or a twin came the words "Which brands would you suggest? I'm in the US. Name five, one per line, names only." The program's own questions ended as they did in v0.80, with the country and the same request for five names. The plan has {{n_questions}} questions and {{n_calls}} calls. Three models were asked, each question in a new conversation, with web search off and the default settings: {{models}}. Claude was asked through its maker's batch service, and the other two by single calls, as in v0.80. A program found the brands by a table of spellings. No model and no person coded an answer.

## 2.3 The brands

In each category two lists of 24 brands were joined. The first holds the brands that v0.80's questions brought up most, fixed before the lock. The second holds the brands that the 48 searches brought up most here, by a rule fixed before the lock. A list from v0.80 alone would leave out what only the Amazon searches bring up, and would favor a yes. The second list rests on the answers that are compared, which adds some brands by luck.{{LISTED}}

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
{{WORLDS}}

Table: Made-up AI systems whose categories do not behave alike, and models that share their habits, from the registration. Eight categories. Labels in 100 studies.

| Made-up AI | Order | Yes | No | Undetermined |
|:----------------------------------------------------------------|---:|---:|---:|---:|
{{MIXED}}

The label speaks of the categories on average. With six categories that agree and two that differ as much as the lists of v0.75, it is still yes in {{mixed_yes}}% of studies. This weakness was found before the lock and the rule was left as it was.

In these made-up answers, two lists that differ by chance alone reach an order of about 0.8, because 48 and 24 questions leave chance in.{{REAL_CHANCE}} A real gap of 0.05 mostly ends undetermined and now and then in a yes. A gap of 0.03 ends in a yes about half of the time.

## 2.6 Order of events

The searches, the twins, the questions, the rules and the scripts were fixed on 25 December 2026, before v0.80 had its first answer. A separate session of the AI model that wrote the study reviewed it. On 26 December, when v0.80's answers were public and in part after its score, the text of the registration was corrected, made-up cases were added to it, and two sentences and one table of the scorer's printed result were changed. No question, rule or bar changed. The sessions that did this opened none of v0.80's answers or results. Two of them had read the main result of a study on those answers (v1.45), and the log says so. After v0.80 was scored, one program filled in its brands, its spellings and the number of categories, and the registration was locked at a public tag before any call. Names without a known spelling were joined by a new session of an AI that saw no counts, before the score. The calls cost ${{cost}}. The scorer ran once, and two other scorers gave the same labels.

The words of this paper for every possible ending were written on 25 December 2026 and corrected on 26 December, before the lock and before any answer to this study's questions existed. A program chose among them and put in the figures.{{CORRECTED}}{{TEXT_NOTE}}

# 3. Results

{{RESULTS}}

# 4. Discussion

{{DISCUSSION}}

# 5. Limitations

1. **Nobody in this study asked an AI.** A search box teaches people to type few words, and an AI invites more.
2. **Amazon chose the searches.** The easy ones are missing. The searches say nothing about how often a thing is searched for.
3. **Who typed them.** Different searches are treated as different people. The file cannot prove it. Two searches with nearly the same words both count.
4. **Goods only.** Services such as hotels and insurance are not in the file.
5. **Writers.** One AI model wrote the twins, and two others and a rule wrote the program's questions. An AI that also chose the needs would count as "the kind".
6. **One reader.** One AI read the searches, in one session. Another reader would drop or keep some. A word list left out all face masks.
7. **The list of brands.** One of the two lists that make it up comes from the same answers that are compared{{LISTED_7}}.
8. **Five names.** The request cuts off the sixth.
9. **Setting.** Three models, one sitting, US English, an interface for programs, no web search. The apps may answer differently.
10. **The program that reads the answers.** It misses a name that stands wholly in brackets, a name after a colon, and the second of two names in one line. The rule is the same for all sets of questions.{{BAR}}

# 6. Future research

{{FUTURE}}

# Declarations {-}

## Conflict of interest {-}

{{COI}}

{{MAKERS}}

{{AMAZON}}

## Financial interests {-}

{{FIN}}

## No early use {-}

{{NOEARLY}}

## Funding {-}

Self-funded. No external funding supported this research.

## Ethics {-}

Not applicable; no human subjects. The searches are published data without user numbers.

## Use of AI tools {-}

{{WHO}} Other sessions of Claude Opus 5.6 reviewed the study. Others again wrote the texts of this paper for every ending, and checked and corrected them, before any answer to its questions existed.{{CORRECTED_AI}} The author takes responsibility for the publication.

## Data and code availability {-}

The registration, the searches, the questions, the scripts and the log are in the repository github.com/\allowbreak{}thirdsystem-aias/aias, branch `v0.99`, under `osf/v99/`, and at OSF (osf.io/ec6wh), folder `v99`, with every answer that was collected and the share of every brand in every set. The searches are Amazon's, published under the Apache License 2.0.

# References {-}

Reddy, C. K., Màrquez, L., Valero, F., Rao, N., Zaragoza, H., Bandyopadhyay, S., Biswas, A., Xing, A., & Subbian, K. (2022). Shopping queries dataset: A large-scale ESCI benchmark for improving product search. *arXiv preprint* arXiv:2206.06588. Data: <https://github.com/amazon-science/esci-data>

Third System. (2026). AIAS studies v0.75 and v0.80: registrations, answers and results. OSF, osf.io/ec6wh.
