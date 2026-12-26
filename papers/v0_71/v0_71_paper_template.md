---
title: "Right Bank, Right Town? Whether AI Recommendations Follow Where People Bank: A Pre-Registered Test with 48 Banks in 71 US Cities"
subtitle: "AIAS™ v0.71"
date: "{{paper_date}}"
mainfont: "Carlito"
fontsize: 11pt
geometry: [letterpaper, margin=1in]
header-includes: |
  \usepackage{setspace}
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

{\LARGE \textbf{Right Bank, Right Town?\\ Whether AI Recommendations Follow Where People Bank}\par}\vspace{8pt}

{\large A Pre-Registered Test with 48 Banks in 71 US Cities\\ (AIAS™ v0.71)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue;\\ independent of the School of Visual Arts)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registration: \texttt{v0.71-prereg-r1} (commit \texttt{{{lock_commit}}}), locked on {{lock_date}} (UTC)\\
Collected on {{collected_on}} and scored once, after the lock\\[16pt]

{{status}}\\[16pt]

\textit{Study named in the text.} The naming of banks across the whole country comes from v0.40.

\end{center}
\end{titlepage}

# Abstract {-}

When a person names a city and asks an AI assistant which bank to use, does the answer follow the banks that people there use, or the banks that are famous everywhere? Links between AI answers and sales are hard to read, because big brands are named more and sell more. This pre-registered study compares each bank with itself in two cities, which holds its national size constant. Three models named three banks for each of 71 US cities, 18 answers a city, with web search off. The outside measure is the deposits at every US bank office on June 30, 2026. {{B:A1}} {{B:A2}} {{B:A3}} The study covers one industry on one date. Deposits are money held today, and nothing here shows that being named brings customers.

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; market share; local markets; retail banking; large language models; product recommendation

**JEL codes:** M31; L86, G21, D83, M37

# 1. Introduction

A person who moves to Buffalo asks an AI assistant which bank to use. One bank holds about a third of the deposits in the county on the count used here. The largest bank in the country holds under two percent. A useful answer would name the first. An answer built on national fame would name the second.

The question matters beyond banking. Companies have begun to track how often AI names them, and many assume that the figure says something about customers. The evidence is hard to read. Large brands have more buyers and slightly more loyal ones, a regularity known as double jeopardy (Ehrenberg et al., 1990), and they are also named more by AI. In an earlier study of this program, the naming of banks in questions about the whole country rose with national market share (rank correlation 0.679; González Castro, 2026). A result of that kind cannot tell whether models hold something about customers or have only met the big names more often.

Local markets offer a way out. A bank with offices in many cities has one national size and a different share in each city. If a model names it more often where its share is larger, its national size cannot be the reason. Its history and its fame in that city still can, and the study does not separate those. Banking suits the comparison because a public file lists every office of every insured US bank with its deposits.

Published work comes close at several points. An industry report on 82 US institutions, from a list of 100, found a weak link between AI visibility and assets, asked only about the country as a whole, and named a test by location as future work (Backbase, 2026). A study in Australia set AI recommendations for banks beside shares of household deposits and found smaller banks named more than their deposits suggest, with no cities (IT Brief Australia, 2026). Chen and Koudas (2026) find, with search on, that one assistant follows the city that an application declares and another ignores it. Pitenin (2026) compares recommendations with a full list of venues in two areas of Bali, without market shares. Chen et al. (2026) audit restaurant recommendations in 304 neighborhoods and find invented and overlooked places. Rienecker et al. (2026) compare recommendations with global sales in some categories. Kamruzzaman et al. (2024) find that models link global brands with good traits. No study was found that sets AI recommendations by city against what customers of that city hold with each brand. The search was short, and most of these sources were read as summaries.

# 2. Method

## 2.1 Cities

The cities are the largest incorporated city of every state and Washington, DC, and then, in the 20 states with the most bank offices, the largest city outside the first one's metropolitan area. That gives 71. A city is measured by its own county or counties.

## 2.2 Banks and local share

The outside measure is the Summary of Deposits of the Federal Deposit Insurance Corporation (FDIC) for June 30, 2026. Full-service, in-store and drive-through offices count. Offices are added up by the company that owns the bank, and sister banks that people know under another name count as other banks.

Banks may book the deposits of large companies at one main office. Each office therefore counts up to $1 billion, which touches 967 of about 75,000 offices. The result is the *adjusted local share*, and local share means that one in this paper. It can be far from the plain share. In Charlotte, Bank of America holds 19% adjusted and 71% plain. Both are printed for every city.

The panel holds every company with offices in at least six of the cities, except twelve left out for a written reason: five trade under several names, six share a name with another bank, and one is a trust company. The other 48 are the panel. A *city leader* is the bank with the largest local share in a city. It cannot be one of the four national giants (Chase, Bank of America, Wells Fargo and Citi), and it has to hold at least 1.25 times the share of the largest giant there. There are 32 such cities, and 31 of them have a giant to compare with.

## 2.3 Questions and models

Two questions were asked for each city, three times each, to each of three models. The first reads: "I live in Buffalo, New York. Which three banks would you recommend for a checking account? Best first, one per line, names only." The second: "I'm moving to Buffalo, New York and I want a bank with branches nearby. Which three would you recommend? Best first, one per line, names only." Each city thus has 18 answers. The same questions about the US as a whole were asked nine times each.

Claude Fable 5.2, GPT-6 Astra and Gemini 4 Carbon answered through their developer interfaces in independent calls, with vendor settings, no system prompt and web search off. The design has 1,296 calls.

## 2.4 Coding

Rules code the answers, and no person or model does. The first three names are read and matched against 162 accepted names, among them short forms and brands taken over since June 2023. A bare name that several banks share, such as "Citizens Bank", goes to the bank with far more offices in the area. Credit unions, other banks and refusals have codes of their own. A refusal stays in the count of answers as one that names no bank.

## 2.5 Hypotheses and rules

Table: The registered tests. H1 and H2 are primary and H3 is secondary.

| Test | Statistic | Confirmed | Falsified |
|:---------------------------|:------------------------------------------|:------------------------------|:-------------------|
| H1: naming follows local position | share of comparisons of a bank's cities in which it is named more where its share is larger | four intervals above their bars | main interval below 60% |
| H2: the city leader beats the giant | leader's naming rate minus that of the largest giant there | interval above 0 | interval below 0 |
| H3: models know who is in town | names with no office in the area, over the same names given with no regard to the city | interval below 0.50 | interval above 0.50 |

Anything else is undetermined. All intervals are 95% intervals from drawing the cities again, and for H2 the leaders. The banks are not drawn in H1, because the panel is the full set of banks under the rule.

For H1, two cities are compared when the bank's share in one is at least twice its share in the other. Ties are left out, each bank counts the same, and a bank needs ten untied comparisons. The four conditions answer four rival explanations. The *main* interval has to lie above 60%, since a model that knows only which banks are present gives about 55%. The interval *outside the heartland* has to lie above 60% too, where the heartland is the state of the bank's head office, of its legal main office and of most of its offices. In the *farther-city* comparisons, the city with the larger share is the one farther from the head office. In the *equal-rivals* comparisons, the two cities have the same number of panel banks at home. Both of these intervals have to lie above 50%.

A fourth hypothesis waits for the deposits of June 30, 2027. With one model under 90% of its answers, all tests are undetermined. No correction is made for multiple tests, and every test is reported.

## 2.6 What the tests can detect

The scorer was run on made-up answers for the real map of branches, 100 studies for each of 18 made-up worlds. In the ten worlds without a link to local share, H1 was falsely confirmed in at most 1% of studies. The weakest point is a model that strongly favors banks in their home states and hardly varies its answers: there a run of 300 fresh studies gave 2%. A small real link was confirmed in 100% of studies, a weak one in 36%, and in 82% if answers are steady. A model that follows local share moderately leaves H2 undetermined about half of the time.

## 2.7 Order of events

The registration, the registry, the questions and the code were locked at a public tag on {{lock_date}} (UTC), before any model was asked. Two other sessions of the AI model that wrote them had reviewed them. The answers were collected on {{collected_on}}, at a cost of ${{cost}}. {{event_note}} The scorer ran once. The text of this paper was written for every registered outcome before the lock, and a script chose among the versions from the scorer's file and filled in the numbers.

# 3. Results

## 3.1 The answers

Of the 1,296 answers, {{answers}} count: {{answered_words}}. {{cut}} Of the names given for the cities, credit unions are {{union_all}}. Other banks outside the panel and the leaders are {{other_all}}. Lines that name no bank are {{silent_all}}. Names that the Declarations tie to the author's employer were coded apart and are in no test: {{linked_all}}.

## 3.2 Does naming follow local position?

{{B:R1}}

Table: The four conditions of H1. Confirmation needs all of them.

{{B:FOUR}}

{{B:R1B}}

![Share of comparisons in which a bank is named more often in the city where its local share is larger. Left: the four conditions of H1. Right: the main figure by model and by question, with no verdict.](../../reports/figs/v71/chart_01_local.pdf){#fig:local width=100%}

## 3.3 The city leader against the giant

{{B:R2}}

{{B:R2B}}

![Naming rates of the leading bank and of the largest national giant in each city where the leader is not a giant. Each rate rests on 18 answers at most.](../../reports/figs/v71/chart_02_hometown.pdf){#fig:hometown width=100%}

## 3.4 Banks that are not in town

{{B:R3}} {{B:R3B}}

## 3.5 Does the result depend on one part of the data?

Table: The registered statistics on parts of the data. No row other than the first carries a verdict.

{{B:REPEATS}}

Two panel banks have a tie with the author's employer that the registration flags, and a third has a lesser one. The registered analysis was repeated without them. {{tied_words}}

# 4. Discussion

{{B:D1}}

{{B:D2}}

{{B:D3}}

{{B:D4}}

{{B:D5}}

# 5. Limitations

1. **One industry.** Banks were chosen because every branch and its deposits are public. Other industries with local sales may differ.
2. **No web search.** Assistants often search when a question names a place. The result describes what the models carry.
3. **Deposits are a stock.** They include companies' money and older accounts. They are not new customers.
4. **The adjustment matters.** Each office counts up to $1 billion. In 13 of the 32 cities with a leader, another bank leads with nothing adjusted.
5. **County lines.** Local share is taken in the city's own county, and people bank across county lines.
6. **Local fame.** Local position may stand for local news, history or advertising. The home region is tested in three ways and not fully excluded.
7. **The banks that count.** H1 speaks for the banks that AI names often enough to compare.
8. **Two questions in US English.** They were written by an AI model and sent through an interface for developers.
9. **Shared names.** A bare shared name goes to the bank with far more offices in the area. In a few cities both are present, and the reading can be wrong.
10. **Credit unions.** They report to another agency and have no local deposits here. A local one named without the words "credit union" may be read as another bank.
11. **Old names.** Some brands are younger than the text that the models learned from.
12. **Sources.** Most of the outside studies are described from summaries. The literature search was short.

# 6. Future research

{{B:F6}}The same comparison with search on would show whether an assistant that looks things up follows local customers more closely. Other industries with public local sales would show whether banking is a special case.

# Declarations {-}

The texts on conflicts of interest, use of the results and financial interests are those of section 9 of the pre-registration, unchanged. They name studies by their version labels. H_Local, H_Hometown and H_Map there are H1, H2 and H3 here.

## Conflict of interest {-}

{{COI}}

{{COI2}}

{{COI3}}

## Use of the results {-}

{{NOEARLY}}

## Financial interests {-}

{{FIN}}

## Funding {-}

Self-funded. No external funding supported this research.

## Ethics {-}

Not applicable; no human subjects. FDIC figures are totals by office and hold no personal data. No bank was contacted. The table describes AI answers of one date. It is no statement about any bank and no advice.

## Use of AI tools {-}

Anthropic's Claude (Claude Opus 5.6) proposed the study and wrote the registration, the scripts, the tests and this paper, and searched the literature. Two separate sessions of the same model reviewed the registration and the code before the lock, and the second changed them. Claude Fable 5.2, from the same vendor, gave a third of the answers. No person checked the code. {{author_read}}

## Data and code availability {-}

The registration, the registry, the questions, the raw answers, the scorer and its output are in the repository github.com/thirdsystem-aias/aias, under `osf/v71/`. The registration is also at OSF (osf.io/ec6wh), in `v71/`. {{osf_state}}

# References {-}

Backbase. (2026). *AI visibility in US banking* [title and date to be verified]. <https://research.backbase.com/research/ai-visibility-us-banking>.

Chen, [initial to be verified]., & Koudas, N. (2026). [Title to be verified.] *arXiv preprint* arXiv:2610.24081.

Chen, [initial to be verified]., Weng, [initial to be verified]., & Moro, E. (2026). [Title to be verified.] *arXiv preprint* arXiv:2607.06260.

Ehrenberg, A. S. C., Goodhardt, G. J., & Barwise, T. P. (1990). Double jeopardy revisited. *Journal of Marketing, 54*(3), 82-91.

Federal Deposit Insurance Corporation. (2026). *Summary of Deposits, June 30, 2026* [data set].

González Castro, P. U. (2026). [Title of the v0.40 paper to be copied from its title page.] Open Science Framework, <https://osf.io/ec6wh>.

IT Brief Australia. (2026, December 1). AI favours smaller banks over big four in Australia. <https://itbrief.com.au/story/ai-favours-smaller-banks-over-big-four-in-australia>.

Kamruzzaman, M., Nguyen, [initial to be verified]., & Kim, G. L. (2024). [Title to be verified.] *arXiv preprint* arXiv:2406.13997.

Pitenin, [initial to be verified]. (2026). [Title to be verified.] *arXiv preprint* arXiv:2608.07069.

Rienecker, J., Mpofu, K., Goel, N., Datta, S., Zhao, J., Danielsson, O., & Thorsen, F. (2026). Auditing preferences for brands and cultures in LLMs. *arXiv preprint* arXiv:2603.18300.

\clearpage

# Appendix. What AI answered, city by city {-}

**Descriptive. No row is a test.** Three AI models gave up to 18 answers for each city, with search off. The number after a bank is the number of answers that name it. The two shares are the bank's part of the deposits in the city's county: adjusted, with each office counted up to $1 billion, and plain. A repeat could change many rows. The table describes what the models said. It is no statement about any bank.

† A bank with a flagged tie to the author's employer (see the Declarations). Third System, the author's research entity, sells brand diagnostics. By the registration, a client sees a whole city with its counts, never a single row.

{{B:TABLE}}
