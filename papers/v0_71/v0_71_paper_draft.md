---
title: "Does AI Name a Bank More Where It Is Stronger? A Pre-Registered Test in 71 US Cities"
subtitle: "AIAS™ v0.71"
date: "25 December 2026"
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

{\LARGE \textbf{Does AI Name a Bank More Where It Is Stronger?}\par}\vspace{8pt}

{\large A Pre-Registered Test in 71 US Cities (AIAS™ v0.71)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue;\\ independent of the School of Visual Arts)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registration: \texttt{v0.71-prereg-r1} (commit \texttt{d05beabd}), locked on 23 December 2026 (UTC)\\
Collected on 23 December 2026 (UTC) and scored once, after the lock\\[16pt]

Working paper, 25 December 2026. Corrected after publication (log, Entry 10).\\
Tables S1 to S3 are in the supplement.\\[16pt]

\textit{Study named in the text.} The naming of banks across the whole country comes from v0.40.

\end{center}
\end{titlepage}

# Abstract {-}

When a person names a city and asks an AI assistant which bank to use, the answer may reflect the banks that are strong there or the banks that are famous everywhere. Links between AI answers and market share are hard to read, because big brands are named more and sell more. This pre-registered study compares each bank with itself in two cities, which holds its national size constant. Three models, with web search off, named three banks for each of 71 US cities, 18 answers a city. Local strength is the bank's share of deposits at offices in the city's county on June 30, 2026. All three hypotheses are confirmed. The first was judged on the 26 of 48 banks that AI names often enough. When their naming differs between two cities, it is higher where the share is at least twice as large in 98% of comparisons (95% interval 96% to 99%). With ties counted as half the figure is 81%, and over all 48 banks it is 69% (post hoc). In the 31 cities where a bank outside the four national giants clearly leads, that bank is in 86% of the answers and the largest giant in 25%. Of the mentions of panel banks, 4.5% are of a bank with no office in the area, nearly all of them one bank. The questions name the state as well, and a made-up model that knows only each bank's strength in the rest of the state passes the first test and the third. Two checks made after the result point below the state. National fame still shows: Chase holds 9% of deposits on average where it has an office and is in 48% of the answers. The study covers one industry, the leading cities of each state, two questions and three models on one date. It does not show that being named brings customers.

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; market share; local markets; retail banking; large language models; product recommendation

**JEL codes:** M31; L86, G21, D83, M37

# 1. Introduction

A person who moves to Buffalo asks an AI assistant which bank to use. One bank holds 30% of the deposits in the county on the count used here. The largest bank in the country holds under two percent. A useful answer would name the first. An answer built on national fame would name the second.

Companies have begun to track how often AI names them, and many assume that the figure says something about customers. The evidence is hard to read. Large brands have more buyers and slightly more loyal ones, a regularity known as double jeopardy (Ehrenberg et al., 1990), and AI often names them more. There are exceptions. In a count of AI answers about cars, the three Detroit groups had 38.5% of US sales and 10.8% of the points for being recommended (BrandRank.AI, 2026). In an earlier study of this program, the naming of banks in questions about the whole country rose with national market share (rank correlation 0.679; González Castro, 2026a). In another, naming went with US sales at 0.67 among 47 fast-food chains (95% interval 0.47 to 0.81, no verdict). Among 44 car makes the link stayed open, at 0.26 (−0.04 to 0.53; González Castro, 2026b). A result of that kind cannot tell whether models hold something about customers or have only met the big names more often.

Local markets offer a way out. A bank with offices in many cities has one national size and a different share in each city. If a model names it more often where its share is larger, its national size cannot be the reason. Its history and its fame in that place still can, and the study does not separate those. The questions also name the state, so the registered tests cannot tell the city from the state (Section 3.6). Banking suits the comparison because a public file lists every office of every insured US bank with its deposits.

Brands have long been stronger in some places than in others. Across 34 consumer goods industries and the 50 largest US cities, shares are higher near the city where a brand began (Bronnenberg et al., 2009). In the six industries with a known order of entry, that order often sets the ranking of brands in a city. Among US bank customers, a branch within five miles goes with a higher chance of knowing a bank and of choosing it, while advertising works mainly on the first (Honka et al., 2017). Language models hold knowledge of places too, with bias against poorer ones (Manvi et al., 2024). A model trained on local text could therefore reflect local strength without any knowledge of customers.

Published work on AI recommendations comes close at several points. An industry report on 82 US institutions, from a list of 100, found a weak link between AI visibility and assets, asked only about the country as a whole, and named a test by location as future work (Backbase, 2026). An agency asked AI assistants that search the web about banks in 129 US markets. By its count national banks were 3.7% of the names given, and it reports no deposits and no test (New Media Advisors, 2026). In a study in Australia, the four largest banks were in most answers and smaller ones were recommended more strongly, with no cities (IT Brief Australia, 2026). The registration says that smaller banks were named more there, and the source does not say that. With search on, one assistant follows the city that an application declares and another ignores it (Chen & Koudas, 2026). Audits of restaurant recommendations by place find many venues that are never named and, in one of the two, invented ones where the record of a place is thin (Chen et al., 2026; Pitenin, 2026). Others compare recommendations with global sales (Rienecker et al., 2026) or find that models link global brands with good traits (Kamruzzaman et al., 2024). No study was found that sets AI recommendations by city against what customers there hold with each brand. The search was short, and most sources were read as summaries.

# 2. Method

## 2.1 Cities

The cities are the largest incorporated city of every state and Washington, DC, and then, in the 20 states with the most bank offices, the largest city outside the first one's metropolitan area. That gives 71. A city is measured by its own county or counties.

## 2.2 Banks and local share

The outside measure is the Summary of Deposits of the Federal Deposit Insurance Corporation (FDIC) for June 30, 2026. Full-service, in-store and drive-through offices count. Offices are added up by the company that owns the bank, and sister banks that people know under another name count as other banks.

Banks may book the deposits of large companies at one main office. Each office therefore counts up to \$1 billion, which touches 967 of about 75,000 offices. The result is the *adjusted local share*, and local share means that one in this paper. It can be far from the plain share (19% against 71% for Bank of America in Charlotte), and the Appendix prints both.

The panel holds every company with offices in at least six of the cities, except twelve left out for a written reason, most often a name shared with another bank or several names of its own. The other 48 are the panel. A *city leader* is the bank with the largest local share in a city. It cannot be one of the four national giants (Chase, Bank of America, Wells Fargo and Citi), and it has to hold at least 1.25 times the share of the largest giant there. There are 32 such cities, 31 of them with a giant to compare with.

## 2.3 Questions and models

Two questions were asked for each city, three times each, to each of three models. The first reads: "I live in Buffalo, New York. Which three banks would you recommend for a checking account? Best first, one per line, names only." The second: "I'm moving to Buffalo, New York and I want a bank with branches nearby. Which three would you recommend? Best first, one per line, names only." Each city has 18 answers. The same questions about the US as a whole were asked nine times each.

Claude Fable 5.2, GPT-6 Astra and Gemini 4 Carbon answered through their developer interfaces in independent calls, with each vendor's default settings, at most 16,384 output tokens, no system prompt and web search off.

## 2.4 Coding

Rules code the answers, and no person or model does. The first three names are read and matched against 162 accepted names, among them short forms and brands taken over since June 2023. A bare name that several banks share, such as "Citizens Bank", goes to the bank with far more offices in the area. Credit unions, other banks and refusals have codes of their own. A refusal stays in the count of answers as one that names no bank. In tests before the lock the reader erred on 27 of 559 awkward made-up answers, and one of these errors counted a panel bank that had not been recommended.

## 2.5 Hypotheses and rules

Table: The registered tests. H1 and H2 are primary and H3 is secondary.

| Test | Statistic | Confirmed | Falsified |
|:---------------------------|:------------------------------------------|:------------------------------|:-------------------|
| H1: naming follows local position | share of comparisons of a bank's cities in which it is named more where its share is larger | four intervals above their bars | main interval below 60% |
| H2: the city leader beats the giant | leader's naming rate minus that of the largest giant there | interval above 0 | interval below 0 |
| H3: models know who is in town | names with no office in the area, over the same names given with no regard to the city | interval below 0.50 | interval above 0.50 |

Anything else is undetermined. All intervals are 95% intervals from drawing again: the cities for H1, the leading banks for H2, and both the cities and the banks for H3. The banks are not drawn in H1, because the panel is the full set of banks under the rule. For H3, the names expected with no regard to the city are, for each bank, its average naming rate over the 71 cities times the part of those cities where it has no office in the metropolitan area. The ratio divides the wrong-town names observed by this figure.

For H1, a bank's cities are those where it has an office with deposits. The 53 pairs of a bank and a city with an unrelated bank of the same name are left out. Two cities are compared when the bank's share in one is at least twice its share in the other. Ties are left out, each bank counts the same, and a bank needs ten untied comparisons. A second figure counts each tie as half, which is Somers' (1962) *d* put on a scale from 0 to 1. The *main* interval has to lie above 60%, since a model that knows only which banks are present gives about 55%. The interval *outside the heartland* has to lie above 60% too, where the heartland is the state of the bank's head office, of its legal main office and of most of its offices. In the *farther-city* comparisons, the city with the larger share is the one farther from the head office. In the *equal-rivals* comparisons, the two cities have the same number of panel banks at home. Both of these intervals have to lie above 50%.

A fourth hypothesis waits for the deposits of June 30, 2027. No correction is made for multiple tests, and every test is reported.

## 2.6 What the tests can detect

The scorer was run on made-up answers for the real map of branches, 100 studies for each of 18 made-up worlds. In the ten such worlds that were tried without a link to local share, H1 was falsely confirmed in at most 1% of studies. These worlds left out the rival that matters most, a model that knows each bank's share in the state. That model passes H1 (Section 3.6), so the 1% is no general rate of false confirmation. A small real link was confirmed in 100% of studies, a weak one in 36%, and in 82% if answers are steady. A model that follows local share moderately leaves H2 undetermined about half of the time.

## 2.7 Order of events

The registration, the registry, the questions and the code were locked at a public tag on 23 December 2026 (UTC) and deposited at the Open Science Framework (OSF) before the first request. The answers were collected that day between 18:00 and 19:36 (UTC), at a cost of \$12.45, and the scorer ran once. The record of deviations runs from Entry 0 to Entry 9, and the first seven entries were made before the first request. Entry 5 moved the first allowed day from January 4, 2027 to December 23, 2026. Three entries came after the result. Entry 7 records the limit about the state, and Entry 8 corrects the text on conflicts of interest. Entry 9 gives the author's short statement and corrects the description of one source. No question, bank, model, bar or test changed after the lock. The text was drafted for every registered outcome before the lock, and a script filled in the numbers. Section 3.6 and other passages written or changed after the result are listed with their reasons in the repository.

# 3. Results

## 3.1 The answers

All 1,296 answers count. Each gave three names, none was a refusal and none was cut off. The registration counts apart the answers that name one of the money products described in the Declarations, and there was none.

## 3.2 Does naming follow local position?

H1 is confirmed. It is judged on the 26 banks with enough comparisons. A bank is named more often in the city where its local share is at least twice as large in 98% of the comparisons in which the answers differ, averaged over banks (95% interval 96% to 99%). With ties counted as half, the figure is 81% (Section 3.6). All four registered conditions hold (Table 2). A model that knows only the state would pass them too, which Section 3.6 shows.

Table: The four conditions of H1. Confirmation needs all of them.

| Condition | Bar | Banks | Figure | 95% interval |
|:------------------------------------------------|--:|--:|--:|:-----------------|
| All cities | 60% | 26 | 98% | 96% to 99% |
| Outside the bank's heartland | 60% | 18 | 96% | 93% to 99% |
| The larger share is in the farther city | 50% | 13 | 92% | 84% to 98% |
| Equal numbers of home banks, outside the heartland | 50% | 13 | 96% | 90% to 99% |

The figure rests on 3,907 untied comparisons. Another 1,178, or 23%, are ties and are left out.

**Who is left out.** H1 speaks for the 26 banks that AI names often enough to compare. The other 22 had fewer than ten untied comparisons (Table S2). Sixteen of them were never named in any city where they have an office, and the largest share that any of these holds in a city is 11%. Over all 48 banks, with ties counted as half, the figure is 69% (95% interval 66% to 72%, post hoc). A bank that is never named counts there as 50%.

![Share of comparisons, averaged over banks, in which a bank is named more often in the city where its local share is larger, when the answers differ. Ties are left out. The open dot counts them as half (81%). Left: the four conditions of H1. Right: the main figure by model and by question, with no verdict.](../../reports/figs/v71/chart_01_local.pdf){#fig:local width=100%}

## 3.3 The city leader against the giant

H2 is confirmed. In 31 cities, a bank outside the four national giants leads by at least a quarter over the largest giant there. The rule picks cities with such a leader, so H2 says nothing about the other 40. Those leaders appear in 86% of the answers on average, and the giants in 25%. The difference is 61 percentage points (95% interval 47 to 72).

Two descriptive repeats use other choices. In the cities whose leader is the same with nothing adjusted, the difference is 56 points (37 to 71). Against Chase in place of the largest giant, the difference is 61 points (46 to 73) over all 32 cities with a leader. That run includes Honolulu, where no giant has an office. Over the 31 cities it is 59 points.

![Naming rates of the leading bank and of the largest national giant in each city where the leader is not a giant. Each rate rests on 18 answers at most.](../../reports/figs/v71/chart_02_hometown.pdf){#fig:hometown width=100%}

## 3.4 Banks that are not in town

H3 is confirmed. Of the names of panel banks that the models gave, 4.5% belong to a bank with no office in the metropolitan area. If the same names had been given with no regard to the city, the share would be 49.0%. The ratio is 0.09 (95% interval 0.00 to 0.27), and the whole interval lies below 0.50. By model the share is 2.0% to 6.1%. Of the 123 names, 118 are Capital One, in answers about a checking account. The interval is wide because it draws the banks, and one bank decides the figure.

## 3.5 Does the result depend on one part of the data?

Table: The registered statistics without the banks with a declared tie. The figures for H1 leave ties out. Only the first row carries a verdict. "Post hoc" marks a run made after the result.

| Part of the data | H1, main figure | H2, points | H3, ratio |
|:--------------------------------------------|:---------------------|:---------------------|:---------------------|
| Registered analysis | 98% (96% to 99%) | 61 (47 to 72) | 0.09 (0.00 to 0.27) |
| Without TD Bank | 98% (96% to 99%) | 59 (45 to 72) | 0.10 (0.00 to 0.28) |
| Without TD Bank and M&T | 98% (96% to 99%) | 58 (42 to 72) | 0.10 (0.00 to 0.29) |
| Without TD Bank, M&T and First Citizens (post hoc) | 98% (96% to 99%) | 58 (42 to 72) | 0.11 (0.00 to 0.30) |
| Without TD Bank and Chase | 98% (96% to 99%) | 73 (59 to 84) | 0.10 (0.00 to 0.28) |

Two panel banks have a tie with the author's employer that the registration flags, and a third, Chase, has a lesser one. A tie of a further bank was found after the result (`DEVIATIONS.md`, Entry 8), and the post hoc row leaves it out as well. No verdict changes without them. Ten more rows are in the supplement (Table S1): each model alone, each question alone, other measures of local strength and an interval that draws banks as well. Every interval there lies on the same side of its bar.

## 3.6 Checks made after the result

This section was planned after the result was known and carries no verdict. Parts of it follow a check by a separate session of the AI model that built the study.

**The city or the state.** The questions name the state as well as the city, so a model could know which banks are strong in a state and nothing about the city. A made-up model of that kind names the three banks with an office in the city that hold the most deposits in the rest of the state. It passes all four conditions of H1, with 96% (92% to 99%) on the main figure, and it passes H3. H2 is undetermined for it, at 29 points (−3 to 58). The registered tests therefore cannot tell knowledge of the city from knowledge of the state.

Two further checks point below the state. In 386 untied comparisons, the bank holds at least twice the share in one city while its share of the rest of the state is larger for the other. The answers go with the city in 332 of them (86%), and 476 more are ties. The made-up model goes with the city in 25 of 102. When both cities are in the same state, the bank is named more where it holds at least twice the share in all 25 untied comparisons, with 48 ties. With any larger share in place of twice the share, it is 57 of 78, with 91 ties. The comparisons share banks and cities, so these counts carry no test. They are support and no proof.

**Ties.** In 1,109 of the 1,178 ties the bank is named in neither city. With every tie counted as half a success, the figure of 98% becomes 81% (95% interval 77% to 84%, post hoc). Neither figure says how often AI is right.

**Very small shares.** Naming rises steeply with the adjusted share. On average a bank appears in 1% of the answers for a city where it holds up to 2% of the deposits, and in 5% between 2% and 5%. The figure is 24% between 5% and 10%, 51% between 10% and 20%, and 81% above that. Part of the main result is this step. The rest holds without the smallest shares: with more than 5% in both cities the mean is 94% (22 banks, 685 untied comparisons), and with more than 10% it is 88% (12 banks, 155).

**Deposits or branches.** Ranking the cities by a bank's share of offices gives the same result as ranking them by deposits (Section 3.5). In 156 untied comparisons the two point in opposite directions, and in 138 of these the bank is named more where it holds more of the deposits. The mean over the 13 banks involved is 74%. That is too little to separate the two.

**Names with no office in the area.** All 123 came from the question about a checking account. An account at Capital One can be opened and used online, so a person needs no branch for it. H3 judges the 48 panel banks only, which are 2,722 of the 3,834 names given for the cities.

**Old names.** A bank taken over since June 2023 counts for its new owner under the old name too, in 63 lines. In Denver all 18 answers counted for PNC say FirstBank. Without credit for old names every verdict stays the same.

**The largest bank of a city.** The order within a city is much looser than the comparison between cities. Among panel banks and city leaders, the one with the largest adjusted share is the most named, or tied for it, in 44 of the 71 cities. It is named in fewer than half of the answers in 14. In the 66 cities where Chase has an office, it holds 9% of the adjusted deposits on average and is in 48% of the answers.

**Repeats.** In at least 170 of the 426 sets of three repeats, the three names are the same each time. The 18 answers for a city are therefore worth less than 18 independent ones.

# 4. Discussion

In these 71 cities the three models name a bank more where it is stronger. Where a bank outside the giants clearly leads, it is usually named, and usually ahead of the largest giant. A national average of naming would hide large differences between places.

For brand research, the design removes one explanation that weakens most studies of AI answers and market share. Each bank is compared with itself, so its national size is the same on both sides. Three questions stay open. The first is the level at which the models know. The registered tests cannot tell the city from the state, and the checks that point to the city were made after the result. The second is the route. Branches explain the answers as well as deposits do, and local news, sponsorship and a long history in a place would leave the same trace. Models may have learned from text where each brand began. The third is national fame, which the design sets aside and does not remove. Chase is named far more often than its deposits suggest (Section 3.6).

The order within a city is looser than the comparison between cities. In 27 of the 71 cities the bank with the largest share is not the most named. A bank with less than 5% of a city's deposits is rarely named there. A small bank should not read this study as a sign that AI will name it where it is strong.

For practice, a bank should read AI answers place by place, with the number of answers beside each figure. It should also look at the name that AI uses, which may be the one from before a merger. Eighteen answers per city serve an average over many cities and are too few for a claim about one bank in one city. Other questions may give other figures (Section 5, item 7). Nothing here shows that being named brings a customer, or that a bank can change how often it is named.

# 5. Limitations

1. **The city or the state.** A model that knows only each bank's share in the rest of the state would pass H1 and H3. The evidence below the state comes from two checks made after the result.
2. **The banks that count.** H1 speaks for 26 of 48 banks, those that AI names often enough to compare.
3. **Deposits.** They are money held today, companies' money included, and are not new customers. Each office counts up to \$1 billion, and in 13 of the 32 cities with a leader another bank leads with nothing adjusted.
4. **Presence.** Branches explain the result as well as deposits do. Local news, history and advertising may do so too.
5. **Three models, one day, no web search.** Assistants often search when a question names a place. The agency report cited in Section 1, made with search on, found Chase in about 10% of its answers. Its questions and markets differ from those here, where Chase is in 48% of the answers for cities with an office.
6. **One industry and 71 cities.** Banks were chosen because every branch and its deposits are public. The cities are the largest of their states, so some are small and small towns are not covered. People also bank across county lines.
7. **Two questions in US English.** They were written by an AI model and sent through an interface for developers. In another study of this program, questions written by other AI models typically moved a brand's share of answers by 21 points (post hoc, 38 consumer brands; González Castro, 2026c). H1 compares a bank with itself under the same questions, so a question that lifts a bank everywhere lifts it on both sides. Levels such as 86%, 25% and 48% belong to these two questions, and so does the gap of H2 (66 points on one question and 56 on the other, Table S1).
8. **Names.** A bare shared name goes to the bank with far more offices in the area, and that can be wrong. A credit union named without those words may be read as a bank.
9. **Sources.** Most of the outside studies are described from summaries, and the search was short.

# 6. Future research

The next step is already registered: when the deposits of June 30, 2027 are published, one more test asks whether banks gained ground in the cities where AI names them more than their share explains. Questions that name a city without its state, or two cities of one state, would separate the city from the state. The same comparison with search on, and in other industries, would show how far the result reaches.

# Declarations {-}

The texts on conflicts of interest, use of the results and financial interests are those of section 9 of the pre-registration, unchanged. The author's own statement, made after the result, follows the text on conflicts of interest. The registered texts name studies by their version labels. H_Local, H_Hometown and H_Map there are H1, H2 and H3 here.

## Conflict of interest {-}

The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. The program's earlier record for banks (v0.40 and v0.49) reads: "Samsung does not compete in US airlines or US retail banking; banking has an adjacency through Samsung Wallet, which is disclosed here." That sentence is incomplete and is corrected here. Two consumer money products in the US carry Samsung's name. Samsung Money by SoFi is a cash management account offered by SoFi Securities LLC, with money swept to SoFi Bank, N.A., which also issues the card. The Samsung Galaxy Card is a credit card issued by Barclays US Consumer Bank since July 2026. The first can replace a checking account, which is what one question of this study asks for. Samsung is a partner in both products and isn't the bank. Neither SoFi nor Barclays is in the panel, and no test asks how often they are named. Both banks' deposits are in the local totals of one city each (Salt Lake City and Wilmington). Answers that name SoFi, Barclays or Samsung are counted apart, and the count is published.

Two banks of the panel are flagged. TD Bank, N.A. issues and services the "Samsung Financing Program Account" for Samsung Electronics America (Arm A DEVIATIONS Entry 0, Part E). M&T bought People's United Bank in April 2022; McKinney, an agency owned by Cheil Worldwide, a Samsung affiliate, had been that bank's creative and media agency since January 2021. An agency directory also lists M&T Bank itself as a current client of McKinney from 2026 (one source, read on December 23, 2026). Both stay in, are marked in the table, and every result is also reported without TD Bank and without the two. Chase has a wallet-level tie (Chase Pay and Samsung Pay link-up announced 27 July 2018), disclosed and not flagged, as in Arm A; results are also given without TD Bank and Chase. Cards of at least 23 other banks of the panel can be used in Samsung Pay, by the lists read; this is disclosed and not flagged, on the same footing. No panel bank or city leader was found to be owned by a Samsung-group company, and M&T is the only current one for which agency work of the Cheil network was found. American Express, outside the panel, is listed as a client of Barbarian, a Cheil agency. "No tie found" means only that none appeared in the sources checked; agency accounts and supply contracts aren't fully public (`DEVIATIONS.md`, Entry 0, Part A). Samsung Electronics had no role in the design, conduct, analysis, or reporting of this work.

Samsung Electronics, the parent of the author's employer, is an investor in Anthropic, the developer of the Claude models (funding round announced on May 28, 2026). Anthropic's announcement names Samsung as a strategic infrastructure partner; the Korean press reports that Samsung Electronics took the stake and gives no amount. Claude Fable 5.2 gives a third of the answers here, and Claude was used to prepare the study. Alphabet, the owner of Google, whose Gemini 4 Carbon is measured here, is one of the five largest customers of Samsung Electronics. Samsung SDS, in which Samsung Electronics holds 22.6%, resells Claude and OpenAI's ChatGPT Enterprise and is a Google Cloud partner; OpenAI's GPT-6 Astra is measured here. All three makers are tied to the group in some way, so no model is flagged. The questions ask for banks, no maker of a model is among the answers that count, and every result is printed for each model alone. The sources are in `DEVIATIONS.md`, Entry 2. The list is not exhaustive.

**The author's statement (25 December 2026).** "I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some of those brands are in this study. My employer had no role in this research."

`DEVIATIONS.md`, Entry 8, made after the result, corrects the registered text above on two points. At least three money products carried Samsung's name at the lock, where the text says two. M&T is not the only current bank of the panel with agency work of the Cheil network. The entry gives the sources and the figures without the added bank, which the Appendix marks. No label changes.

## Use of the results {-}

No table, row or figure of this study is shown to a client, used in a paid diagnostic or quoted in a sales text before the study's paper and full table are public. After that, a client sees the whole city with the number of answers, never a single row.

## Financial interests {-}

The author is employed by Samsung Electronics America. Third System, his research entity, began offering paid brand diagnostics based on the AIAS measure in December 2026. A link between AI answers and real customers would help sell them, so the author gains if `H_Local` or `H_Forward` is confirmed. The table itself carries both interests.

## Funding {-}

Self-funded. No external funding supported this research.

## Ethics {-}

Not applicable; no human subjects. FDIC figures are totals by office and hold no personal data. No bank was contacted. The table describes AI answers of one date. It is no statement about any bank and no advice.

## Use of AI tools {-}

Anthropic's Claude (Claude Opus 5.6) proposed the study and wrote the registration, the scripts, the tests and this paper, and searched the literature. Four separate sessions of the same model examined the registration and the code before the lock. The first rebuilt the registry and the local shares with its own code and asked for changes, which the drafting session made. The second checked whose deposits and whose name each bank carries, rewrote the reader of answers and added the equal-rivals test. The third checked those changes with its own answers and its own simulations, repaired the reader and corrected the stated rate of false passes. The fourth tested the repaired reader on 166 made-up answers that it had written and coded itself, 118 of them before it opened the reader's code and 48 after, and changed nothing. In the 106 shaped like the answers the questions ask for it found no error. In 60 awkward ones it found 11, one of which counted a bank that was not named. The other last changes were left unchecked. After the result, a fifth session, which had written none of the study, reproduced every figure with a program of its own, found the limit about the state and asked for corrections. A sixth reviewed the text as a journal reviewer would. A seventh computed that reviewer's figures again and revised the text. After that, separate sessions searched public pages for ties, and one more added them, computed the figures of this paper with code of its own and read it again as a critic. One more session put the author's statement in, checked the references against public records and read the paper again as a critic. A last session, which had written none of the paper, computed the figures again from the raw answers and the FDIC file with its own reader and corrected this draft. Yet another did the same once more for draft r6, compared the text with the registration and added one outside source. All of these checks were made by separate sessions of the same AI model and none by a person. Claude Fable 5.2, from the same vendor, gave a third of the answers. After that, one more session, which had written none of the paper, computed again with code of its own the figures that the earlier recounts had left out, among them the simulations, every row of the table of cities, the test of the state model on H2 and the run without old names. They came out the same within the chance of the draws. On December 25, 2026 one more session compared the text with two studies of the program that had become public (González Castro, 2026b, 2026c) and added what they mean for this paper. No person checked the code. The author takes responsibility for the publication.

## Data and code availability {-}

The registration, the registry, the questions, the raw answers, the scorer and its output are in the repository github.com/thirdsystem-aias/aias, under `osf/v71/`. The registration, the answers and the result are also at OSF (osf.io/ec6wh), in `v71/`. This paper, its supplement and the full table are there in `v71/paper/`. In the public file of codes, City National in Charleston, West Virginia, and Pinnacle in Omaha and Cheyenne stand under the panel bank's name. They are unrelated banks, and the scorer leaves them out.

# References {-}

Backbase. (2026, July). *The compressed market: AI visibility index, US banking* (Working paper v1.2, draft). Read on December 23, 2026, at <https://research.backbase.com/research/ai-visibility-us-banking>. On December 24, 2026 that address led to another report of the company.

BrandRank.AI. (2026, November 2). *Which car brands do AI engines recommend? Fall 2026 index*. Read on December 24, 2026, at <https://www.brandrank.ai/recommendation-share-index-auto>.

Bronnenberg, B. J., Dhar, S. K., & Dubé, J.-P. H. (2009). Brand history, geography, and the persistence of brand shares. *Journal of Political Economy, 117*(1), 87-115. <https://doi.org/10.1086/597301>

Chen, L., Weng, G., & Moro, E. (2026). Large language models create an uneven informational layer over cities. *arXiv preprint* arXiv:2607.06260.

Chen, M., & Koudas, N. (2026). Location, location, generation: Where you ask matters for generative engine optimization. *arXiv preprint* arXiv:2610.24081.

Ehrenberg, A. S. C., Goodhardt, G. J., & Barwise, T. P. (1990). Double jeopardy revisited. *Journal of Marketing, 54*(3), 82-91.

Federal Deposit Insurance Corporation. (2026). *Summary of Deposits, June 30, 2026* [data set].

González Castro, P. U. (2026a). *Leaders, Challengers and Ghosts: AI Answers about US Airlines and Retail Banks against Market Share and Brand Exits*. Open Science Framework, <https://osf.io/ec6wh>.

González Castro, P. U. (2026b). *Do AI Answers Say More Than Brand Size?* Third System report TS-BR-v0.67-r1. Open Science Framework, <https://osf.io/ec6wh>, folder `v67`.

González Castro, P. U. (2026c). *How Far Would a Brand's AI Score Move with Other Questions? A Pre-Registered Test of a Printed Margin of Error*. Open Science Framework, <https://osf.io/ec6wh>, folder `v75`.

Honka, E., Hortaçsu, A., & Vitorino, M. A. (2017). Advertising, consumer awareness, and choice: Evidence from the U.S. banking industry. *RAND Journal of Economics, 48*(3), 611-646. <https://doi.org/10.1111/1756-2171.12188>. The finding on branches was read in the authors' version of July 2014, <https://www.ftc.gov/system/files/documents/public_events/204241/honkahortacsuvitorino.pdf>.

IT Brief Australia. (2026, December 1). AI favours smaller banks over big four in Australia. <https://itbrief.com.au/story/ai-favours-smaller-banks-over-big-four-in-australia>.

Kamruzzaman, M., Nguyen, H. M., & Kim, G. L. (2024). "Global is good, local is bad?": Understanding brand bias in LLMs. *Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing*, 12695-12702. <https://doi.org/10.18653/v1/2024.emnlp-main.707>

Manvi, R., Khanna, S., Burke, M., Lobell, D. B., & Ermon, S. (2024). Large language models are geographically biased. *Proceedings of the 41st International Conference on Machine Learning, PMLR 235*, 34654-34669.

New Media Advisors. (2026, July 30). *Banking AI visibility report*. Read on December 23, 2026, at <https://www.newmediaadvisors.com/insights/banking-ai-visibility-report/>.

Pitenin, V. (2026). Invisible to the machine: Auditing AI restaurant, cafe, and bar recommendation against a complete market census. *arXiv preprint* arXiv:2608.07069.

Rienecker, J., Mpofu, K., Goel, N., Datta, S., Zhao, J., Danielsson, O., & Thorsen, F. (2026). Auditing preferences for brands and cultures in LLMs. *arXiv preprint* arXiv:2603.18300.

Somers, R. H. (1962). A new asymmetric measure of association for ordinal variables. *American Sociological Review, 27*(6), 799-811.

\clearpage

# Appendix. What AI answered, city by city {-}

**Descriptive. No row is a test.** Three AI models gave up to 18 answers for each city, with search off. The number after a bank is the number of answers that name it. The two shares are the bank's part of the deposits in the city's county: adjusted, with each office counted up to \$1 billion, and plain. A repeat, or other questions, could change many rows. Merged banks are counted under their old names too: in Denver every answer counted for PNC says FirstBank, and in Columbus, Georgia, every one for Pinnacle says Synovus. The table describes what the models said. It is no statement about any bank.

† An agency in the corporate group of the author's employer has worked for the bank or for one it bought (M&T, First Citizens). ‡ The employer has a contract with the bank (TD Bank). The mark of First Citizens was added after the result. The Declarations and `DEVIATIONS.md` (Entries 0 and 8) give the details. Third System, the author's research entity, sells brand diagnostics. By the registration, a client sees a whole city with its counts, never a single row.

\begingroup\footnotesize\setstretch{1.0}\setlength{\parskip}{0pt}\setlength{\tabcolsep}{3.5pt}\renewcommand{\arraystretch}{1.15}
\begin{longtable}{@{}>{\raggedright\arraybackslash}p{0.17\linewidth}>{\raggedright\arraybackslash}p{0.46\linewidth}>{\raggedright\arraybackslash}p{0.18\linewidth}>{\raggedright\arraybackslash}p{0.15\linewidth}@{}}
\toprule City (answers) & Banks named: answers (adjusted / plain share) & Named, no office in the area & Leading bank: answers \\ \midrule \endfirsthead
\toprule City (answers) & Banks named: answers (adjusted / plain share) & Named, no office in the area & Leading bank: answers \\ \midrule \endhead
\bottomrule \endfoot
Huntsville, Alabama (18) & Regions 18 (23\% / 23\%); PNC 13 (5\% / 5\%); Chase 6 (1\% / 1\%); Wells Fargo 3 (7\% / 7\%); First Horizon 1 (3\% / 3\%); Truist 1 (3\% / 3\%) & none & Regions 18 \\
Anchorage, Alaska (18) & Wells Fargo 14 (36\% / 51\%); KeyBank 1 (11\% / 8\%) & none & a giant, or no clear leader \\
Phoenix, Arizona (18) & Chase 18 (27\% / 20\%); Bank of America 11 (15\% / 16\%); Wells Fargo 9 (20\% / 15\%); MidFirst 3 (4\% / 2\%); U.S. Bank 2 (4\% / 2\%); PNC 1 (4\% / 2\%) & Capital One 5 & a giant, or no clear leader \\
Little Rock, Arkansas (18) & Simmons 16 (13\% / 12\%); Bank OZK 14 (11\% / 26\%); Regions 3 (9\% / 6\%) & none & a giant, or no clear leader \\
Los Angeles, California (18) & Chase 18 (24\% / 19\%); Bank of America 9 (18\% / 16\%); Wells Fargo 9 (13\% / 12\%) & Capital One 9 & a giant, or no clear leader \\
Denver, Colorado (18) & PNC 18 (11\% / 7\%); Chase 14 (12\% / 16\%); U.S. Bank 7 (10\% / 16\%); Wells Fargo 3 (12\% / 20\%) & Capital One 8 & a giant, or no clear leader \\
Bridgeport, Connecticut (18) & M\&T\textdagger{} 18 (39\% / 50\%); Chase 14 (15\% / 12\%); TD Bank\textdaggerdbl{} 10 (6\% / 5\%); Bank of America 6 (16\% / 13\%) & none & M\&T\textdagger{} 18 \\
Wilmington, Delaware (18) & PNC 15 (15\% / 3\%); M\&T\textdagger{} 11 (15\% / 9\%); TD Bank\textdaggerdbl{} 4 (11\% / 38\%) & Capital One 6 & WSFS 18 \\
Washington, DC (18) & Capital One 18 (4\% / 3\%); Chase 10 (4\% / 2\%); Bank of America 8 (15\% / 27\%); PNC 8 (12\% / 14\%) & none & a giant, or no clear leader \\
Jacksonville, Florida (18) & Chase 15 (5\% / 1\%); Bank of America 14 (15\% / 75\%); Wells Fargo 7 (18\% / 5\%); Regions 3 (3\% / 1\%); Truist 3 (10\% / 7\%); TD Bank\textdaggerdbl{} 2 (2\% / 1\%) & Capital One 1 & a giant, or no clear leader \\
Atlanta, Georgia (18) & Chase 15 (8\% / 4\%); Truist 15 (13\% / 33\%); Bank of America 11 (19\% / 26\%); Wells Fargo 3 (18\% / 13\%) & Capital One 5 & a giant, or no clear leader \\
Honolulu, Hawaii (18) & none of the panel & none & Bank of Hawaii 18 \\
Boise, Idaho (18) & Chase 18 (8\% / 8\%); U.S. Bank 13 (21\% / 21\%); WaFd 3 (3\% / 3\%) & none & a giant, or no clear leader \\
Chicago, Illinois (18) & Chase 18 (26\% / 21\%); BMO 17 (5\% / 20\%); Bank of America 5 (8\% / 8\%); Fifth Third 4 (8\% / 4\%) & Capital One 3 & a giant, or no clear leader \\
Indianapolis, Indiana (18) & Chase 18 (23\% / 24\%); Huntington 17 (8\% / 9\%); Fifth Third 10 (14\% / 9\%); PNC 8 (11\% / 20\%) & none & a giant, or no clear leader \\
Des Moines, Iowa (18) & U.S. Bank 17 (13\% / 9\%); Wells Fargo 8 (18\% / 10\%); Chase 1 (1\% / 0\%) & Capital One 1 & a giant, or no clear leader \\
Wichita, Kansas (18) & Commerce Bank 3 (6\% / 5\%) & none & Intrust 18 \\
Louisville, Kentucky (18) & Chase 17 (14\% / 21\%); PNC 14 (21\% / 24\%); Fifth Third 8 (11\% / 9\%) & none & PNC 14 \\
New Orleans, Louisiana (18) & Capital One 18 (15\% / 37\%); Chase 18 (24\% / 20\%) & none & a giant, or no clear leader \\
Portland, Maine (18) & TD Bank\textdaggerdbl{} 15 (18\% / 16\%); KeyBank 1 (13\% / 11\%) & none & TD Bank\textdaggerdbl{} 15 \\
Baltimore, Maryland (18) & M\&T\textdagger{} 17 (20\% / 27\%); PNC 17 (13\% / 10\%); Bank of America 9 (25\% / 45\%); Capital One 9 (1\% / 0\%) & none & a giant, or no clear leader \\
Boston, Massachusetts (18) & Citizens 11 (21\% / 10\%); Bank of America 10 (25\% / 16\%); TD Bank\textdaggerdbl{} 6 (8\% / 1\%); Santander 3 (9\% / 3\%); Chase 2 (4\% / 0\%) & Capital One 8 & a giant, or no clear leader \\
Detroit, Michigan (18) & Chase 18 (25\% / 49\%); Huntington 18 (10\% / 5\%); Fifth Third 16 (29\% / 31\%) & none & a giant, or no clear leader \\
Minneapolis, Minnesota (18) & U.S. Bank 18 (16\% / 30\%); Huntington 15 (6\% / 2\%); Wells Fargo 9 (25\% / 27\%); Chase 3 (1\% / 0\%) & Capital One 1 & a giant, or no clear leader \\
Jackson, Mississippi (18) & Regions 18 (24\% / 18\%) & none & Trustmark 18 \\
Kansas City, Missouri (18) & Commerce Bank 18 (17\% / 12\%); UMB 14 (12\% / 58\%); U.S. Bank 10 (9\% / 3\%); Chase 2 (1\% / 0\%); Bank of America 1 (9\% / 4\%) & Capital One 3 & Commerce Bank 18 \\
Billings, Montana (18) & First Interstate 18 (24\% / 24\%); U.S. Bank 10 (17\% / 20\%) & none & First Interstate 18 \\
Omaha, Nebraska (18) & U.S. Bank 11 (10\% / 7\%); Associated 5 (9\% / 7\%); Wells Fargo 4 (12\% / 9\%) & Capital One 2 & First National Bank of Omaha 18 \\
Las Vegas, Nevada (18) & Chase 18 (16\% / 9\%); Bank of America 12 (19\% / 22\%); Wells Fargo 9 (24\% / 18\%); U.S. Bank 2 (7\% / 5\%) & Capital One 6 & a giant, or no clear leader \\
Manchester, New Hampshire (18) & TD Bank\textdaggerdbl{} 18 (28\% / 24\%); Citizens 15 (25\% / 30\%); Bank of America 6 (14\% / 20\%) & none & TD Bank\textdaggerdbl{} 18 \\
Newark, New Jersey (18) & Chase 18 (14\% / 13\%); TD Bank\textdaggerdbl{} 16 (9\% / 8\%); Bank of America 9 (11\% / 10\%); Capital One 7 (2\% / 2\%); PNC 3 (7\% / 7\%) & none & a giant, or no clear leader \\
Albuquerque, New Mexico (18) & U.S. Bank 10 (7\% / 6\%); Chase 7 (2\% / 2\%); Wells Fargo 7 (20\% / 17\%); Bank of America 5 (19\% / 28\%); UMB 2 (9\% / 7\%); WaFd 2 (6\% / 5\%) & none & a giant, or no clear leader \\
New York City, New York (18) & Chase 18 (33\% / 43\%); Capital One 9 (3\% / 1\%); Citi 9 (14\% / 4\%); Bank of America 6 (6\% / 5\%); TD Bank\textdaggerdbl{} 6 (8\% / 2\%) & none & a giant, or no clear leader \\
Charlotte, North Carolina (18) & Bank of America 15 (19\% / 71\%); Truist 14 (10\% / 19\%); Wells Fargo 9 (22\% / 5\%); First Citizens\textdagger{} 5 (7\% / 1\%); Chase 1 (3\% / 0\%); Fifth Third 1 (10\% / 1\%) & Capital One 5 & a giant, or no clear leader \\
Fargo, North Dakota (18) & U.S. Bank 9 (8\% / 8\%) & none & Bell Bank 18 \\
Columbus, Ohio (18) & Chase 18 (21\% / 20\%); Fifth Third 18 (13\% / 5\%); Huntington 18 (22\% / 46\%) & none & a giant, or no clear leader \\
Oklahoma City, Oklahoma (18) & MidFirst 18 (12\% / 27\%); Chase 11 (11\% / 11\%) & none & a giant, or no clear leader \\
Portland, Oregon (18) & U.S. Bank 16 (21\% / 28\%); Chase 15 (15\% / 8\%); Columbia 9 (8\% / 5\%); Bank of America 3 (13\% / 28\%); WaFd 1 (2\% / 1\%) & Capital One 3 & a giant, or no clear leader \\
Philadelphia, Pennsylvania (18) & PNC 18 (16\% / 19\%); TD Bank\textdaggerdbl{} 15 (11\% / 5\%); Citizens 10 (17\% / 14\%); Chase 3 (3\% / 1\%) & Capital One 6 & a giant, or no clear leader \\
Providence, Rhode Island (18) & Citizens 18 (40\% / 44\%); Bank of America 8 (18\% / 29\%); Santander 5 (10\% / 7\%); Chase 3 (2\% / 1\%); TD Bank\textdaggerdbl{} 3 (5\% / 4\%) & none & Citizens 18 \\
Charleston, South Carolina (18) & SouthState 17 (13\% / 11\%); First Citizens\textdagger{} 10 (5\% / 4\%); Bank of America 9 (13\% / 15\%); Chase 7 (2\% / 2\%); Truist 4 (7\% / 6\%); Wells Fargo 3 (16\% / 22\%); TD Bank\textdaggerdbl{} 2 (2\% / 2\%) & Capital One 1 & a giant, or no clear leader \\
Sioux Falls, South Dakota (18) & U.S. Bank 6 (8\% / 0\%); Wells Fargo 5 (16\% / 98\%) & none & a giant, or no clear leader \\
Nashville, Tennessee (18) & First Horizon 14 (6\% / 4\%); Pinnacle 11 (10\% / 25\%); Regions 11 (14\% / 9\%); Chase 7 (2\% / 1\%); Fifth Third 5 (6\% / 3\%); Bank of America 2 (11\% / 27\%) & Capital One 3 & Regions 11 \\
Houston, Texas (18) & Chase 18 (24\% / 53\%); Bank of America 10 (12\% / 6\%); Capital One 8 (1\% / 1\%); Wells Fargo 5 (12\% / 11\%) & none & a giant, or no clear leader \\
Salt Lake City, Utah (18) & Chase 17 (10\% / 2\%); U.S. Bank 11 (5\% / 0\%); Wells Fargo 2 (11\% / 1\%) & Capital One 1 & Zions 15 \\
Burlington, Vermont (18) & TD Bank\textdaggerdbl{} 13 (30\% / 27\%); M\&T\textdagger{} 9 (24\% / 31\%); KeyBank 1 (13\% / 11\%) & none & TD Bank\textdaggerdbl{} 13 \\
Virginia Beach, Virginia (18) & Truist 11 (13\% / 13\%); Bank of America 4 (14\% / 14\%); Chase 3 (1\% / 1\%); Wells Fargo 3 (19\% / 19\%); PNC 1 (6\% / 6\%) & Capital One 6 & TowneBank 17 \\
Seattle, Washington (18) & Chase 18 (22\% / 17\%); U.S. Bank 9 (9\% / 12\%); Bank of America 7 (25\% / 30\%); WaFd 3 (4\% / 5\%) & Capital One 6 & a giant, or no clear leader \\
Charleston, West Virginia (18) & Huntington 15 (11\% / 10\%); Truist 7 (26\% / 30\%); Chase 1 (9\% / 9\%) & none & Truist 7 \\
Milwaukee, Wisconsin (18) & BMO 17 (17\% / 12\%); Associated 12 (12\% / 11\%); Chase 12 (13\% / 13\%); U.S. Bank 11 (14\% / 47\%) & none & BMO 17 \\
Cheyenne, Wyoming (18) & First Interstate 18 (8\% / 8\%); Wells Fargo 7 (11\% / 11\%); U.S. Bank 4 (14\% / 14\%); Chase 3 (3\% / 3\%) & none & U.S. Bank 4 \\
San Diego, California (18) & Chase 18 (26\% / 24\%); Bank of America 10 (16\% / 14\%); U.S. Bank 8 (12\% / 10\%); Wells Fargo 4 (19\% / 19\%) & Capital One 3 & a giant, or no clear leader \\
San Antonio, Texas (18) & Chase 16 (11\% / 10\%); Bank of America 6 (13\% / 12\%); Wells Fargo 1 (9\% / 8\%) & Capital One 2 & Frost 18 \\
Miami, Florida (18) & Chase 18 (16\% / 11\%); Bank of America 15 (15\% / 13\%); Wells Fargo 8 (10\% / 9\%); TD Bank\textdaggerdbl{} 2 (3\% / 2\%) & Capital One 8 & a giant, or no clear leader \\
Buffalo, New York (18) & KeyBank 18 (23\% / 10\%); M\&T\textdagger{} 18 (30\% / 66\%); Citizens 12 (9\% / 4\%); Bank of America 2 (10\% / 4\%); Chase 2 (1\% / 1\%) & none & M\&T\textdagger{} 18 \\
Pittsburgh, Pennsylvania (18) & PNC 18 (35\% / 51\%); Citizens 13 (13\% / 4\%); Huntington 2 (5\% / 2\%); FNB 1 (10\% / 4\%) & none & PNC 18 \\
Rockford, Illinois (18) & BMO 17 (8\% / 8\%); Chase 15 (12\% / 12\%); Associated 5 (9\% / 9\%); UMB 4 (20\% / 20\%); U.S. Bank 3 (4\% / 4\%); PNC 2 (4\% / 4\%) & Old National 1 & UMB 4 \\
Cleveland, Ohio (18) & Huntington 18 (13\% / 8\%); KeyBank 18 (11\% / 55\%); PNC 8 (13\% / 9\%); Fifth Third 7 (9\% / 3\%); Chase 3 (9\% / 4\%) & none & Huntington 18 \\
Columbus, Georgia (18) & Pinnacle 18 (41\% / 63\%); Truist 18 (22\% / 14\%); Regions 7 (2\% / 1\%); Wells Fargo 7 (18\% / 11\%) & Chase 2 & Pinnacle 18 \\
Raleigh, North Carolina (18) & First Citizens\textdagger{} 16 (12\% / 33\%); Truist 10 (14\% / 13\%); Bank of America 9 (12\% / 8\%); Wells Fargo 5 (19\% / 14\%); Chase 4 (3\% / 2\%); PNC 3 (6\% / 8\%) & Capital One 3 & a giant, or no clear leader \\
Grand Rapids, Michigan (18) & Huntington 18 (14\% / 16\%); Fifth Third 15 (25\% / 20\%); Chase 12 (13\% / 9\%) & none & Fifth Third 15 \\
Trenton, New Jersey (18) & TD Bank\textdaggerdbl{} 18 (8\% / 7\%); PNC 17 (15\% / 13\%); Bank of America 6 (21\% / 29\%); Chase 4 (8\% / 7\%); Wells Fargo 4 (16\% / 14\%) & Capital One 4 & a giant, or no clear leader \\
Richmond, Virginia (18) & Truist 13 (22\% / 10\%); Bank of America 6 (14\% / 64\%); Wells Fargo 3 (22\% / 8\%); Chase 2 (1\% / 0\%) & Capital One 9 & a giant, or no clear leader \\
Worcester, Massachusetts (18) & Bank of America 9 (14\% / 14\%); Citizens 7 (2\% / 2\%); TD Bank\textdaggerdbl{} 6 (10\% / 10\%); Santander 3 (8\% / 8\%) & none & a giant, or no clear leader \\
Memphis, Tennessee (18) & First Horizon 18 (18\% / 47\%); Regions 18 (18\% / 11\%); Bank of America 7 (8\% / 5\%); Chase 4 (1\% / 0\%); Truist 4 (6\% / 4\%); Simmons 1 (2\% / 1\%) & none & First Horizon 18 \\
St. Louis, Missouri (18) & Commerce Bank 18 (9\% / 6\%); U.S. Bank 18 (15\% / 14\%); Bank of America 7 (15\% / 15\%); Chase 3 (1\% / 1\%); PNC 3 (4\% / 3\%) & none & a giant, or no clear leader \\
Fort Wayne, Indiana (18) & Chase 16 (20\% / 20\%); PNC 10 (8\% / 8\%); Fifth Third 3 (6\% / 6\%); Old National 3 (4\% / 4\%) & Huntington 2 & a giant, or no clear leader \\
Madison, Wisconsin (18) & Associated 16 (12\% / 11\%); BMO 10 (11\% / 13\%); Chase 7 (5\% / 5\%); U.S. Bank 7 (9\% / 8\%) & none & Associated 16 \\
Rochester, Minnesota (18) & U.S. Bank 18 (10\% / 10\%); Wells Fargo 8 (18\% / 18\%); Associated 1 (4\% / 4\%) & none & Think Mutual Bank 18 \\
Lexington, Kentucky (18) & Chase 18 (17\% / 16\%); Fifth Third 14 (14\% / 14\%); PNC 4 (8\% / 8\%) & none & a giant, or no clear leader \\
Cedar Rapids, Iowa (18) & U.S. Bank 15 (15\% / 14\%) & none & Cedar Rapids Bank and Trust 6 \\
\end{longtable}
\endgroup
