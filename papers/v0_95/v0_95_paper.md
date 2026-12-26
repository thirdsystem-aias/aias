---
title: "How Closely Does AI Naming Follow a Brand's Size?"
subtitle: "AIAS™ v0.95"
date: "25 December 2026. Corrected after publication (log, Entry 4)"
mainfont: "Carlito"
fontsize: 11pt
geometry: [letterpaper, margin=1in]
header-includes: |
  \usepackage{setspace}
  \usepackage{graphicx}
  \usepackage{float}
  \usepackage{caption}
  \usepackage{titlesec}
  \emergencystretch=3em
  \setstretch{1.36}
  \setlength{\parskip}{8pt}
  \setlength{\parindent}{0pt}
  \renewcommand{\maketitle}{}
  \widowpenalty=10000
  \clubpenalty=10000
  \renewcommand{\topfraction}{0.9}
  \makeatletter\def\fps@figure{H}\makeatother
  \usepackage{booktabs}
  \usepackage{array}
---

\begin{titlepage}
\setstretch{1.0}
\setlength{\parskip}{0pt}
\begin{center}

{\LARGE \textbf{How Closely Does AI Naming Follow a Brand's Size?}\par}\vspace{8pt}

{\large A Summary of Six of Our Own Studies, Without a Verdict\\ (AIAS™ v0.95)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue;\\ independent of the School of Visual Arts)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registration: \texttt{v0.95-prereg-r1} (commit \texttt{ee184466})\\[16pt]

Working paper, 25 December 2026. Corrected after publication (log, Entry 4)

\end{center}
\end{titlepage}

# Abstract {-}

Six of our studies set AI answers beside the sales of brands, and each speaks for its own categories. Their figures differ so much that anybody could pick the one that suits a story. This summary puts 21 sets of brands (444 entries) together under one rule, fixed before the pooled figure was worked out. The average rank correlation of naming with size is 0.44, with a 95% interval of 0.27 to 0.57. For a category that we have not looked at, the range is −0.13 to 0.79. The study gives no verdict, because we knew most of the figures when we wrote the rule. It cannot say why: big brands are also better known, and none of the six studies measured fame.

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; market share; brand size; meta-analysis; large language models; prediction interval

**JEL codes:** M31; L81, L86, C18, D83

# 1. Why we put them together

A brand manager asks whether AI simply names the big brands. No single study of ours answers that for all categories, and choosing one by its result would mislead. We therefore fixed one figure for all of them, with a margin that counts the differences between categories, and a range that says how far a new category may fall from the average.

No average can say why naming goes with size. An AI that knew only how famous brands are would give a high figure too, because fame and sales travel together.

# 2. What we did

**Which studies count.** A study counts if it was public on December 25, 2026, if it or its registration sets AI answers beside the sales, share, revenue, deposits, premiums or sales rank of the brands of a category, and if it compares brands with each other. The result plays no part. Of 81 public entries nine had a measure of size, and three of those are out. One repeats another study's figure, one compares a bank with itself in two cities, and one uses brands and sizes of another study again. Six remain: v0.26, v0.40, v0.44, v0.67, v0.72 and v0.73.

**One figure for each set of brands.** A set is a category within a study. Its figure is the rank correlation between the share of answers that name a brand and the brand's size. The same brands count once, and a set needs at least 8 brands, of which at least 4 are ever named. The 21 Amazon ranks of v0.26 that belong to another maker's product are out.

**One study enters with another measure.** v0.26 tested whether AI models recognize a brand, and its published figure was about zero over all 88 brands. This summary uses how often they name the brand, as registered, because the question here is about naming. Over the four sets of v0.26 that gives 0.24, and it may raise the average.

**Two pharmacy networks are out,** because their size was measured in another way. With them the figure for pharmacies is 0.45, as v0.44 published it, in place of 0.52.

**The pooling.** Each correlation is turned into Fisher's z, with its variance after Bonett and Wright (2000), and pooled with random effects. Intervals use the Hartung-Knapp correction (IntHout and others, 2014) and are never made narrower by it. We pool twice. In *sets in studies*, the headline, the sets of one study share a shift. In *sets alone*, every set is a draw of its own. The range for the next category follows Higgins and others (2009).

**How far the range can be trusted.** In made-up studies of the same shape, the headline range held a new category in 88% to 93% of cases when studies differ. We therefore call it a range that should hold about nine new categories in ten.

**What had been seen, and why there is no verdict.** The data of all six studies were public, and we had read most of their published figures. The separate figures of the spirits and of naming against the Amazon ranks had not been worked out. A first draft had a bar at 0.30. We took it out before the lock, because with those figures known a no could not happen, and a yes would have changed nobody's plan. The rule fixes which sentence we may write, by where zero lies in both ways of pooling.

**The text.** This paper was written for every place where zero can lie, before the average was worked out. A program put in the figures and chose the sentences by fixed conditions. What was added after the sum is in the study's log, Entry 4.

# 3. The summary

In our studies AI named bigger brands more on average. In a given category it may not hold. The average is 0.44, with a 95% interval of 0.27 to 0.57, over 21 sets in 6 studies. For a new category the range is −0.13 to 0.79.

The fit puts the shift between studies at zero. So the headline interval is wider than that of the sets alone only because it rests on six studies.

With every set as a draw of its own, the average is 0.44 (0.31 to 0.55). The matching range is 0.02 to 0.73, and we do not give it as a forecast, because in made-up studies it held a new category in as few as 75% of cases.

![The link of naming with size, by study. Each dot is one set of brands.](figs/chart_01.pdf){width=100%}

In 2 of the 21 sets the figure is below zero, so smaller brands are named more there. The closest link is in grocery (0.71), and the lowest figure is in cosmetics (−0.36).

# 4. Beside the summary

**Repeats.** One repeat is still to come: v0.26 with recognition in place of naming, once a correction of that study is public (planned for January 2027).

Table: The same sum with other studies. The last column says where zero lies by both ways of pooling, which decides the sentence.

| Which studies | Average | 95% interval | New category | Zero |
|:-----------------------------------------|---:|:-------------|:--------------|:----------------------|
| **All sets** | 0.44 | 0.27 to 0.57 | −0.13 to 0.79 | average above zero |
| Without v0.26 | 0.48 | 0.29 to 0.63 | −0.09 to 0.81 | average above zero |
| With hotels, convenience stores and fashion | 0.46 | 0.28 to 0.61 | −0.13 to 0.81 | average above zero |
| The four newest studies alone | 0.45 | 0.23 to 0.62 | −0.31 to 0.86 | figures only |
| Without v0.40 | 0.41 | 0.23 to 0.57 | −0.24 to 0.81 | average above zero |
| Without v0.44 | 0.40 | 0.21 to 0.57 | −0.27 to 0.81 | average above zero |
| Without v0.67 | 0.44 | 0.21 to 0.63 | −0.24 to 0.83 | average above zero |
| Without v0.72 | 0.47 | 0.22 to 0.66 | −0.34 to 0.88 | average above zero |
| Without v0.73 | 0.46 | 0.23 to 0.64 | −0.27 to 0.85 | average above zero |

**Other choices.** Some brands were in two studies. There are 12 ways to choose among the studies of the same brands, and the average runs from 0.41 to 0.44 over them. The same reading fits in all of them. With one set left out it runs from 0.42 (without fast food) to 0.48 (without car makes).

Table: The studies one by one. Studies with two sets have no average of their own.

| Study | Average or figures | 95% interval | Sets |
|:-----------------------------------------|:------------------------------|:-------------|---:|
| v0.26, Amazon ranks | 0.24 | −0.43 to 0.75 | 4 |
| v0.40, airlines and banks | airlines 0.61 and banks 0.68 |  |  |
| v0.44, insurance, grocery, pharmacies | 0.64 | 0.06 to 0.90 | 3 |
| v0.67, cars and fast food | car makes 0.26 and fast food 0.67 |  |  |
| v0.72, spirits in Iowa | 0.37 | 0.13 to 0.57 | 6 |
| v0.73, public companies | 0.37 | −0.22 to 0.76 | 4 |

**What goes with the spread.** The first two lines below hang together with the study, since most goods come from two studies, so no cause can be read from them.

Table: How the figure changes between sets, as a difference in Fisher's z. Descriptions only.

| What differs | Difference | 95% interval |
|:-------------------------------------------------------|---:|:-------------|
| Services against goods | 0.35 | 0.08 to 0.61 |
| Size measured in one state or one shop against wider | −0.24 | −0.53 to 0.05 |
| Share of the brands ever named | 0.03 | −0.69 to 0.75 |
| One over the root of the brands less three (small sets) | −0.58 | −3.14 to 1.98 |

**Unseen studies.** All entries are ours, and the rule for including them does not look at the result. It would take 22 unseen sets of 20 brands with no link at all to halve the average of the sets alone.

**The last study scored.** v0.67 was scored on December 24, 2026. The other sets, each as a draw of its own, give a range of 0.02 to 0.71. Both of its sets lie inside it (0.26 and 0.67). Both figures were known, so this is an illustration.

**The ceiling.** Naming and sales are both measured with error, so even a perfect link would not show as 1. If naming has a reliability of 0.72 and sales one of 0.80, the ceiling is 0.76, and the average is 57% of it. Under other assumptions it is 46% to 67%. Brands that are never named tie at zero, and on average those ties allow at most 0.94. The reliabilities are assumptions.

# 5. What it means

The average lies above zero, and in at least one way of pooling the range for a new category includes zero. What holds on average need not hold in the category of a reader, who should measure it before planning on it.

A correlation over brands says nothing on one brand, on cause, or on whether being named sells anything.

# 6. Limits

1. It is one program, with one author, one way of asking and mostly the same three AI makers.
2. The rule was written with most figures known. It fixes how they are put together and cannot make the data new.
3. Six studies are few. The spread between studies is poorly known, and the range is wide for that reason.
4. Eight measures of size stand in one average: miles, deposits, premiums, sales, company revenue, prescriptions, liters in one state and Amazon ranks.
5. The categories are the ones for which public figures exist.
6. Sets cut at the best sellers have less range, which lowers a correlation.
7. The variance of a rank correlation is an approximation, and many ties at zero strain it.
8. Two of the six studies used other models than the four newer ones, most of them older.

# 7. One of a group of studies

These are the registration's words.

On December 25, 2026 we began a group of twelve studies that make no new calls: v0.91 to v0.98 and v1.45 to v1.48. They use answers that the program had collected or was about to collect, and many of them use the same ones. This is one of them. A public register lists all twelve with their question and state: https://osf.io/ec6wh, folder `registers/free_studies_2026-12-25`. We will report every one, whatever it shows, including those that were stopped before a result and those that were joined with another.

Most of the twelve have a rule for a yes or a no. This one has none, so it adds nothing to the register's count of the false yeses to expect. If there were no link, its average would still read above zero in up to 2% of made-up studies (registration, section 7). Any text that quotes this result says that it is one of twelve and gives the address of the register.

Studies that share answers also share their accidents: an odd week or a habit of the three models can move several of them at once. So two of them that agree don't count as two independent confirmations.

# Declarations {-}

**Conflict of interest.** I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some of those brands are in this study. My employer had no role in this research. Harman International, a wholly owned subsidiary of Samsung Electronics, sells headphones, one of the 21 sets. Headphones are among the sets left out one at a time. Samsung Electronics, the parent of my employer, is an investor in Anthropic. Alphabet is one of its five largest customers. Samsung SDS, in which it holds 22.6%, resells Claude and OpenAI's ChatGPT Enterprise. All makers of the measured models are tied to the group in some way, so none is flagged.

**Financial interests.** Third System, the author's research entity, sells brand diagnostics based on the AIAS™ measure. A close link with size could help sell them. So could a loose one, since it would suggest that AI answers add something to size.

**Early use.** v0.72 and v0.73 promise that none of their results goes into client or sales material before their papers and full tables are public. This study keeps that promise for the pooled figure too.

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects.

**Use of AI tools.** Anthropic's Claude (Opus 5.6) proposed the rule and wrote this text, the scripts, both scorers and the tests. The second scorer uses other formulas and no code of the first, but the same session wrote both. A second session of the same model reviewed the kit; it wrote a third scorer from this text alone before it opened the others, and the figures agreed on 40 made-up records (`review/score3_blind_r0_v0_95.py`; `DEVIATIONS.md`, Entry 1). Claude models gave part of the answers in all six studies. Another session of the same model wrote this paper, the report and the site text for every place where zero can lie, before the average was worked out, and a program put in the figures and chose the sentences.

The author takes responsibility for the publication.

**Data and code.** The registration, the inputs with the public address and hash of every source, the scorers and the results are at github.com/thirdsystem-aias/aias, tag `v0.95-prereg-r1`, folder `osf/v95`, and at OSF (osf.io/ec6wh), folder `v95`. The paper on v0.72 and v0.73, "Sales or Fame?", and the full tables of both studies have been public since December 25, 2026, so their promise on early use is met.

# References {-}

Bonett, D. G., and Wright, T. A. (2000). Sample size requirements for estimating Pearson, Kendall and Spearman correlations. *Psychometrika*, 65, 23 to 28.

Higgins, J. P. T., Thompson, S. G., and Spiegelhalter, D. J. (2009). A re-evaluation of random-effects meta-analysis. *Journal of the Royal Statistical Society A*, 172, 137 to 159.

IntHout, J., Ioannidis, J. P. A., and Borm, G. F. (2014). The Hartung-Knapp-Sidik-Jonkman method for random effects meta-analysis is straightforward and considerably outperforms the standard DerSimonian-Laird method. *BMC Medical Research Methodology*, 14, 25. <https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4015721/>

# Appendix. The sets {-}

Table: Every set that counts. The figure is the rank correlation of naming with size.

| Set | Study | Brands | Ever named | Size | Figure |
|:------------------|:------|---:|---:|:------------------------|---:|
| Skincare | v0.26 | 19 | 16 | Amazon sales rank | 0.47 |
| Headphones | v0.26 | 10 | 7 | Amazon sales rank | 0.47 |
| Kitchen knives | v0.26 | 18 | 16 | Amazon sales rank | 0.40 |
| Cosmetics | v0.26 | 17 | 13 | Amazon sales rank | −0.36 |
| Banks | v0.40 | 25 | 21 | share of deposits | 0.68 |
| Airlines | v0.40 | 10 | 10 | share of passenger miles | 0.61 |
| Grocery | v0.44 | 19 | 11 | US sales | 0.71 |
| Car insurance | v0.44 | 22 | 16 | US premiums | 0.64 |
| Pharmacies | v0.44 | 13 | 10 | prescription revenue | 0.52 |
| Fast food | v0.67 | 47 | 32 | US sales | 0.67 |
| Car makes | v0.67 | 44 | 36 | US sales | 0.26 |
| Bourbon | v0.72 | 25 | 11 | liters sold in Iowa | 0.65 |
| Gin | v0.72 | 25 | 8 | liters sold in Iowa | 0.51 |
| Brandy | v0.72 | 18 | 8 | liters sold in Iowa | 0.50 |
| Scotch | v0.72 | 25 | 13 | liters sold in Iowa | 0.21 |
| Tequila | v0.72 | 25 | 7 | liters sold in Iowa | 0.20 |
| Vodka | v0.72 | 25 | 9 | liters sold in Iowa | 0.17 |
| Stores | v0.73 | 13 | 5 | company sales | 0.68 |
| Clothing | v0.73 | 22 | 6 | company sales | 0.41 |
| Furniture | v0.73 | 11 | 6 | company sales | 0.39 |
| Investing | v0.73 | 11 | 9 | company revenue | −0.18 |
