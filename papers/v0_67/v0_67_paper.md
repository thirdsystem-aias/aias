---
title: "Size, Search and AI Answers: A Test with Car Makes and Fast-Food Chains"
subtitle: "AIAS™ v0.67"
date: "December 2026"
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

{\LARGE \textbf{Size, Search and AI Answers:\\ A Test with Car Makes and Fast-Food Chains}\par}\vspace{8pt}

{\large A Registered Analysis of Archived Answers\\ (AIAS™ v0.67)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue;\\ independent of the School of Visual Arts)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registration: \texttt{v0.67-prereg-r1} (commit \texttt{d7e4e003}), locked on December 22, 2026 (UTC)\\
Scored once on December 24, 2026\\[16pt]

Working paper, December 25, 2026

\end{center}
\end{titlepage}

# Abstract {-}

AI assistants often name large brands, so the share of answers that name a brand may only repeat its size. Earlier work links naming with search volume and does not hold sales constant. This study sets archived answers of three models against published US sales and Google search interest, for 44 car makes and 47 fast-food chains. The analysis was registered before any search figure was requested for it, and some of the naming and search data were already known. The first test ends between its two bars. Among car makes, the rank correlation of naming with sales is 0.26 (95% interval −0.04 to 0.53). The test asked for 0.40 with an interval above zero, and it would have failed below 0.20. The second test asks whether naming follows search once sales are held constant. It is inconclusive and has no estimate, a case that the registration did not foresee. Search and sales rank the 91 brands almost alike (rank correlation 0.92), and the registered correction for error in sales cannot be computed for a correlation that high. Without the correction the partial correlation is 0.195 (−0.04 to 0.42). Over both categories, brands that sell more are named more (0.49, 0.31 to 0.63). That figure has no registered verdict and comes mostly from the chains, and for 21 of them the link was already public. Fame was not measured, and these data speak neither for nor against size or fame. The shares rest on one set of six questions a category. If the margins of a later study of other categories hold here, the 95% margin of a brand named in half of the answers runs from 15% to 85% with other questions. Nothing here shows that naming causes sales or searches.

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; brand size; search interest; measurement error; large language models

**JEL codes:** M31; L86, L15, D83, M37

\clearpage

# 1. The question

A person asks an AI assistant for a good car or a good place to eat, and it names a few brands. Large brands have more buyers, more searches and more pages written about them. The share of answers that name a brand could therefore be a slow way of reading a sales table.

That naming goes with search is known. Monaco et al. (2026) set 1,176 brands in four Italian sectors against monthly Google searches, which they treat as popularity. A brand with ten times the searches got about 0.9 more mentions per 100 answers, with web search off (0.87) or on (0.89). Malthouse et al. (2026) relate the prominence of brands in five categories to five signals of visibility, and search interest was the strongest. Neither analysis holds the sales of each brand constant. Earlier work in this program found that naming goes with search interest (0.43 over 112 brands, and 0.42 for the averaged score that the study tested; González Castro, 2026a) and with market tier (González Castro, 2026b), and it did not hold sales constant either.

For cars, a comparison of AI recommendations with sales was public before this study was registered. BrandRank.AI (2026), which sells such measurements, put the same 150 questions to six assistants every day in October 2026 and gave points by position. The brands of Ford and General Motors and the American brands of Stellantis earned 10.8% of the points and had 38.5% of US sales in 2025. Lexus earned 4.49 times its share of sales. The page gives no correlation with sales and does not say whether web search was on. The registration does not cite it, because it was found after the result.

Two questions follow. The first asks how closely naming follows sales. The second asks whether naming still follows search once sales are held constant. This study adds a correlation over 44 of the 46 makes in a public sales table, a second category, search beside sales, and a decision rule published before the result. It does not measure fame, it uses far fewer brands than Monaco et al., and it leaves web search off.

# 2. Method

## 2.1 Brands and sales

A category entered only if a public table gives sales for each brand under one definition. Two qualified. The car table gives US vehicle sales in 2025 for 46 makes (Automotive News Research & Data Center, 2026). The restaurant table gives US systemwide sales in 2024 for 50 chains (Klein, 2025). Both were taken whole, so no brand was picked by hand. The analysis uses ranks.

Five brands left before any search figure was requested, because the registered rules gave them no usable search topic: Lincoln, Mini, Wingstop, Church’s Chicken and Krispy Krunchy Chicken. Lincoln was a close call. Google offered a topic of the type “Luxury vehicles company”, and the locked code did not accept the plural. The code’s result was kept. The analysis covers 44 makes and 47 chains.

## 2.2 Answers

The answers were archived from earlier studies. Six questions in each category name no brand (Appendix A). Claude Fable 5.2, GPT-6 Astra and Gemini 4 Argon answered each question three times with web search off. The car questions were asked on November 11 and December 3, 2026 (108 answers), and the restaurant questions on November 24, 2026 (54 answers). The naming rate is the share of answers that name the brand, matched by rule on a locked list of names.

No answer names 18% of the makes and 32% of the chains.

## 2.3 Search interest

Google Trends gives weekly search interest in the United States. The main window is November 8 to December 5, 2026, which holds the three days of collection. A second window covers the 52 weeks to the same date. Values come from three pulls at least 24 hours apart. Google rounds to whole numbers, which hides the order of brands with few searches. The registration asks for a reading without brands whose mean index is 3 or lower, and there are none. Google topics stand for 86 of the brands, and the plain name for five (Acura, Bojangles, GMC, Jeep and Mazda).

After the lock, the look-up of search topics read the wrong field of the replies, so no topic could be chosen. The topics were then chosen from the saved replies with the locked functions, before any search figure was requested (Entry 2 of the deviations file).

In the first pull, one request came back without data. It held five chains: Arby’s, Cava, Dutch Bros, Jimmy John’s and Whataburger. The registered rule counts them as zero in that pull, and it was applied. The other two pulls returned data for them. Without the first pull the uncorrected partial of the second test is 0.201 (−0.03 to 0.42), and the result is still inconclusive without an estimate.

## 2.4 Tests

Every variable is ranked within its category. The first test is the rank correlation of naming and sales among car makes. It is met at 0.40 or more with an interval above zero, and it fails below 0.20. The share of the order of naming that sales account for is the squared correlation divided by the reliability of naming. The registration takes 0.72 for that reliability. The figure is a generalizability coefficient, the part of the variance in naming rates that comes from the brands when the questions and the models count as samples. It was worked out before the registration from the fourth wave of the program (v0.42), as the average over 112 brands in five categories, each with six questions, three models and three runs. The registration calls it already reported, but it stood only in an unpublished manuscript of the program. The script `posthoc_reliability.py` gives it again from the archived answers. Size explains “less than half” when the whole interval of the share is below one half.

The second test is the partial rank correlation of naming and search with sales held constant, over both categories. Such a partial can stay positive only because the control is measured with error (Westfall & Yarkoni, 2016). The estimate is therefore corrected for a reliability of sales of 0.80. That value is an assumption. The test is passed when the 95% interval lies above zero, and a positive link of 0.20 or more is ruled out when the upper end is below 0.20. Anything else is inconclusive, and so is a correction that cannot be computed in more than 5 percent of the draws. A pass is firm when the interval also lies above zero at a reliability of 0.70. Intervals come from 10,000 draws of brands within category.

## 2.5 What was known before

The answers existed before the registration, so the study registers an analysis. Naming scores had been published for 18 of the makes and 21 of the chains. For those chains, the rank correlations of naming with market tier (0.48) and with place in the same sales table (0.57) were public. Rough figures for seven other chains were public too. Search data were also on file for the 18 makes (González Castro, 2026a), so their link with naming could have been worked out before the registration. Between the first and second search pulls, a separate note of the program compared AI recommendations of May 2026 with 2025 sales for 11 makes, without a test. The registration does not cite Monaco et al. (2026), and the deviations file adds that study before the scoring.

## 2.6 Simpler explanations, run before the result

The registration tested its rule against models that follow size alone. After the lock and before the scoring, the same rule was run on simulated models with other simple explanations, 1,000 samples for each setting (Table 1). The test was built to answer the size explanation. A pass cannot rule out fame, because fame is something beyond sales that naming and search may both follow.

Table: Samples in which a simulated model passes the second test. Ranges cover the settings tried.

| The simulated model | Passed (of 1,000) | Firm (of 1,000) |
|:------------------------------------------------------------|:--------------|:--------------|
| Names brands at random | 24 | 20 |
| Follows true size; reliability of sales 0.80 or more | 0 to 37 | 0 to 2 |
| Follows true size; reliability of sales 0.70 | 72 to 339 | 28 to 41 |
| Follows true size; reliability of sales 0.62 | 143 to 672 | 67 to 202 |
| Knows only fame, which follows size at 0.90 | 23 to 772 | 0 to 184 |
| Knows only fame, which follows size at 0.75 | 266 to 1,000 | 121 to 941 |
| Knows only fame, which follows size at 0.60 | 622 to 1,000 | 465 to 1,000 |
| Never names little-known brands (a cutoff on fame) | 26 to 694 | 0 to 316 |
| Never names small brands; reliability of sales 0.80 or more | 0 to 34 | 0 to 2 |
| Never names small brands; reliability of sales 0.70 | 89 to 233 | 26 to 33 |
| Follows sales in dollars; unit sales of cars measure them badly | 165 to 898 | 14 to 639 |
| For comparison: follows search itself, beyond size | 576 to 982 | 311 to 811 |

# 3. Results

## 3.1 Naming and sales

The first test is neither met nor failed. The rank correlation of naming with sales is 0.26 (95% interval −0.04 to 0.53, 44 makes), between the bars of 0.40 and 0.20. Under the registered assumptions, sales account for an estimated 10% of the order of naming (interval 0% to 48%). By the registered rule, size explains less than half. That reading depends on two assumed reliabilities, 0.72 for naming and 0.80 for sales. Neither was measured on these brands before the test. The same calculation on the 44 makes and their 108 answers gives 0.66 (0.42 to 0.80) for naming, where the interval of the share reaches 53%. At 0.70 for sales, the value of the firm grade, it reaches 55%. The share is unresolved in both cases. The registered reading needs a reliability of naming of about 0.70 or more, so it should not be relied on. It is also close to the edge at the registered values: over 200 other seeds the upper end ran from 46.8% to 50.2%, and one of them passed one half. By model the correlation is 0.26 for Claude Fable 5.2, 0.21 for GPT-6 Astra and 0.30 for Gemini 4 Argon. The 0.66 and the figures by model were computed after the result.

The figure for cars averages two patterns. On the three standing questions, about the best, the recommended and the most reliable makes, the correlation is 0.53 (0.28 to 0.71). On the three about heritage, affluent buyers and iconic identity it is −0.18 (−0.45 to 0.12). For chains the same halves give 0.36 (0.10 to 0.58) and 0.78 (0.63 to 0.88), and the five questions without the one on popular chains give 0.63. The registration asks for the two halves, and the scorer gives them for both categories together (Table 4). The figures of this paragraph were computed after the result and carry no verdict.

Over both categories the correlation is 0.49 (0.31 to 0.63, 91 brands). The registration gives this figure no verdict, and the choice to put it in the abstract was made after the result. The chains carry most of it (0.67, 0.47 to 0.81), and for 21 of them the link with this sales table was already public. Over all 91 brands sales account for an estimated 33% of the order (interval 13% to 68%), which the registered rule calls unresolved. It stays unresolved at every reliability of naming from 0.60 to 0.90.

Table: The share of the order of naming that sales account for. The upper end of each interval allows for error in sales, at the registered reliability of 0.80. The rows for 0.60, 0.72 and 1.00 are registered, and the others were added after the result.

| Assumed reliability of naming | Share if sales measure size exactly | Interval |
|:----------------------------|---:|:------------------|
| 0.60 | 11% | 0% to 58% |
| 0.66 (worked out for these makes) | 10% | 0% to 53% |
| 0.72 (registered value) | 10% | 0% to 48% |
| 0.80 | 9% | 0% to 43% |
| 0.90 | 8% | 0% to 38% |
| 1.00 | 7% | 0% to 35% |

## 3.2 Naming and search, with sales held constant

The second test is inconclusive, and it has no estimate. The correction divides the correlations that involve sales by the square root of the assumed reliability. Search and sales correlate at 0.92 over the 91 brands. With a reliability of 0.80 that figure becomes larger than 1, and no partial exists. A value exists only for a reliability above 0.84, the square of the observed correlation. The correction fails in 71% of the draws, and the registration counts more than 5 percent as inconclusive.

The registration did not foresee that the estimate itself would be missing. Its simulations used correlations of 0.4 to 0.8 between size and search, so its figures on power do not describe these data. Search data for 18 of the makes were on file before the lock. In the four weeks to June 6, 2026, they correlate with sales at 0.95, which is also too high for the correction. That figure was computed after the result. A look before the lock could have given a warning, and the registration records no such look.

If the error in sales is random, search could match sales at 0.89 at most with a reliability of 0.80. The observed correlation is above that ceiling. Chance can do that. So can sales that measure size better than assumed, or an error that sales and search share, for example because owners search for what they own. These data cannot tell which.

The verdict does not hang on the missing value. Table 3 gives an interval at three of the assumed reliabilities, 1.00, 0.95 and 0.90. Each of them holds both zero and 0.20, so the rule would have called each one inconclusive.

Without the correction the partial is 0.195 (95% interval −0.04 to 0.42; one-sided permutation p = 0.0326). The registration gives this figure no verdict, because a test on it passes too often when size drives nearly everything. The interval has two sides and the permutation test has one, which is why the first holds zero while the second is below 0.05. Without holding sales constant, naming and search correlate at 0.51, and naming and sales at 0.49 (0.31 to 0.63).

The registration marks 11 brands that agencies of the author's corporate group have worked with, and asks for the second test without them. A reading without 13 brands was declared before the scoring. Neither has a value at the registered reliability (81 and 79 brands).

Table: The corrected partial at each assumed reliability of sales, on 10,000 draws. The registered value is 0.80, and the firm grade is read at 0.70.

| Assumed reliability of sales | Corrected partial | 95% interval | Draws without a value |
|:----------------------------|---:|:------------------|---:|
| 1.00 | 0.195 | −0.04 to 0.42 | 0 |
| 0.95 | 0.15 | −0.13 to 0.42 | 0 |
| 0.90 | 0.09 | −0.33 to 0.47 | 87 |
| 0.85 | −0.10 | no value | 2,449 |
| 0.80 | no value | no value | 7,130 |
| 0.75 | no value | no value | 9,399 |
| 0.70 | no value | no value | 9,929 |
| 0.65 | no value | no value | 9,992 |
| 0.60 | no value | no value | 9,999 |
| 0.55 | no value | no value | 10,000 |
| 0.50 | no value | no value | 10,000 |

Figure 1 was designed before the scoring, and it is a description. In five of its six groups of brands, by category and third of sales, the more searched brands also sell more. The figure therefore cannot tell search from sales.

![Average share of answers that name a brand, by sales and searches. Each category is split in three by sales, and each third in two at its median of searches. The number of brands is in brackets.](fig_01_equal_sales.pdf){width=100%}

## 3.3 Other readings, without verdicts

At the registered reliability the second test has no value in any reading but one. For the 52 brands never scored before the corrected partial is −0.31, without an interval, because 14% of its draws have no value. The table therefore gives the partial without the correction.

Table: Registered secondary readings and, in the last row, one declared after the lock and before the scoring. The last column holds sales constant, without the correction. Estimates with 95% intervals.

| Reading | Brands | Naming and sales | Naming and search, given sales |
|:---------------------------------|---:|:-----------------------|:-----------------------|
| All brands, both categories | 91 | 0.49 (0.31 to 0.63) | 0.195 (−0.04 to 0.42) |
| Brands never scored before | 52 | 0.32 (0.05 to 0.55) | −0.004 (−0.25 to 0.29) |
| Car makes alone | 44 | 0.26 (−0.04 to 0.53) | 0.23 (−0.14 to 0.55) |
| Fast-food chains alone | 47 | 0.67 (0.47 to 0.81) | 0.17 (−0.13 to 0.49) |
| The three standing questions | 91 | 0.44 (0.26 to 0.59) | 0.15 (−0.06 to 0.36) |
| The three other questions | 91 | 0.34 (0.19 to 0.49) | 0.23 (0.01 to 0.43) |
| Searches over 52 weeks | 91 | 0.49 (0.31 to 0.63) | 0.201 (−0.04 to 0.43) |
| Without estimated sales figures | 66 | 0.62 (0.44 to 0.75) | 0.24 (−0.02 to 0.48) |
| Without the 11 marked brands | 81 | 0.46 (0.26 to 0.63) | 0.23 (−0.01 to 0.45) |
| Without brands with few searches | 91 | 0.49 (0.31 to 0.63) | 0.195 (−0.04 to 0.41) |
| Without 13 brands (declared later) | 79 | not declared | 0.23 (−0.02 to 0.45) |

One of the eleven intervals in the last column lies above zero, the one for the three other questions (0.23, 0.01 to 0.43). It has no verdict. It is one of eleven, and it lacks the correction that the registration asks for because size alone can produce such a figure.

No brand has few searches, so that row repeats the first one with other draws. One marked brand had already left for want of a search topic, so the readings without 11 and without 13 brands drop 10 and 12.

Leaving out any one brand does not give the corrected partial a value.

## 3.4 The shares with other questions

This section was added after the result, and no figure in it is a test. The shares in this paper come from one set of six questions a category. A later study of the program measured how far such a share moves with other questions (González Castro, 2026c). It covered skincare, makeup, premium spirits, hotels and car insurance. In the first three, its registered margin held for 57% of 68 brands when two other AI models wrote the questions. The bar was 80%, so that test failed, and the study widened its margins.

Cars and fast-food chains were not in that study, and one of its three models was another version of Gemini. If its widened margins hold here, the 95% margin of a brand named in half of the answers to six questions runs from 15% to 85%, and that of a brand that no answer names reaches 48%. These margins describe the average over many sets of questions, and a single other set can differ by more. Two brands near one half would count as level unless they are 68 points apart. Among the pairs with at least one brand named, the margin would set apart 15% for makes and 23% for chains.

The two halves of the questions show such movement in these data. Toyota is named in every answer to the three standing questions and in 31% of the answers to the other three. For the 31 makes named in 10% of answers or more, the median difference between the halves is 48 points, and for the 20 such chains it is 30. The halves ask for different things, so another wording of the same question may move a share less.

The order of brands holds up better among questions of the same kind. In the later study, six questions ordered the brands of a category with a reliability of 0.74 (0.66 to 0.80) against other questions of that kind. Between its questions and those of the two other models the order agreed at 0.57, a figure worked out there after the result. The intervals in this paper draw brands again and keep the questions, so they leave this out. Both verdicts belong to the questions of Appendix A.

# 4. What it means

Among car makes, the registered bars do not settle the link of naming with sales, and its direction differs with the kind of question. Another set of six could give another figure (section 3.4). Over both categories the bigger sellers are named more. The question of search stays open. In these data the brands that sell more are also searched more, almost in step, so a link with search cannot be told from a link with sales. The result supports neither the reading that naming repeats size nor the reading that it carries more.

Fame was not measured. If search stands for fame, fame and size are too close here to separate, and the result speaks neither for fame nor against it. The simulations made before the scoring had shown how little an open result says. Models that follow only size gave it in 116 to 990 of 1,000 samples, and models that know only fame in 0 to 955. No simulated model was built with search and sales as close as they are here.

The open result for cars does not clash with the count by BrandRank.AI (2026), where the share of recommendations and the share of sales lie far apart for some makes. That count used other questions and a score by position.

Monaco et al. (2026) showed a link between naming and search on a far larger set, without a measure of sales. The present set cannot settle how much of such a link is size. A set in which search and sales come apart, or a second measure of size, would be needed to answer the second question.

# 5. Limits

1. Fame was not measured. A model that knows only how famous brands are could give a pass.
2. US sales are a rough measure of size. The car questions do not mention the United States, and unit sales understate expensive makes. The correction treats this error as random.
3. Three of the six car questions ask about heritage, affluent buyers or iconic identity, which favors makes that sell few cars. One restaurant question asks which chains are popular, which comes close to asking for size and favors the large ones. Wording matters elsewhere too. Across 102 models, the brand recommended most often differed from the brand named most often in 16 of 42 categories (Parikh, 2026).
4. Restaurant sales are for 2024, and the list stops at the 50th chain. Twenty-five sales figures are estimates by the sources.
5. Searches include owners and people looking for the nearest branch, and the four weeks contain Thanksgiving and Black Friday.
6. No answer names 8 of the makes and 15 of the chains. They tie at the bottom, and the ranks say nothing about their order.
7. The intervals draw brands again. They treat the questions, the runs and the three models as fixed. Section 3.4 says how far a share can move with other questions.
8. The tools that prepared the study had seen the note on 11 makes described in section 2.5.

No outcome shows that naming causes sales, or that sales cause naming.

# Declarations {-}

## Conflict of interest {-}

I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some of those brands are in this study. My employer had no role in this research.

The statement made public before the scoring says “some may be in this study” (Entry 6 of the deviations file), and the report says the same. The words here are firmer, because the registration marks eleven of the brands. Its marks are not complete.

Three facts matter here in particular. Samsung companies supply parts to many of the car makers. Samsung is an investor in Anthropic, which makes one of the models measured and the model that did this work. Samsung companies also do business with the makers of the other two models, Google and OpenAI. The screens made before the result are in section 10 of the locked registration and in Entries 0, 4 and 6 of the deviations file.

## Financial interests {-}

Third System, the author's research entity, began offering paid brand diagnostics based on this measure in December 2026. It gains if the measure says more than brand size.

## Funding {-}

Self-funded. No external funding supported this research.

## Ethics {-}

Not applicable; no human subjects. No brand was contacted.

## Use of AI tools {-}

Claude (Anthropic) wrote the registration, the scripts, their tests and this text. Claude Opus 5.6 did this work, and a separate Claude session reviewed the registration. The text was written for every outcome foreseen before the scoring, and a script filled in the numbers from the scorer's file. The passages on a second test without an estimate were written after the result was known (Entry 8 of the deviations file). A critical reading by Claude then led to further changes, among them the abstract, the credit to earlier work on cars, the last column of Table 4 and parts of sections 3 to 5 (Entry 9). The file `papers/v0_67/after_v0_67.py` lists each change with its reason. Section 3.4 and the sentences that rest on it were added on December 25, 2026, with firmer words on conflicts of interest (Entry 10). Claude Fable 5.2, from the same company, is one of the three models measured. No person checked the text of the registration, the registries or the code. The author takes responsibility for the publication.

## Data and code availability {-}

github.com/thirdsystem-aias/aias, folder osf/v67, and osf.io/ec6wh, folder v67. The archived answers are in folders v42, v44 and v45 of the same OSF project. A report on this study (TS-BR-v0.67-r1) has been public since December 25, 2026, at thirdsystem.ai/studies/v0-67/. The sources do not allow their sales tables to be copied, so the registries hold ranks.

# References {-}

Automotive News Research & Data Center. (2026). *U.S. car and light-truck sales by make, 12 months 2025* [table]. <https://www.tvb.org/wp-content/uploads/2026/04/AutomotiveNews_AutoSales_FY25.pdf>

BrandRank.AI. (2026). *The recommendation share index: Automotive, fall 2026 edition* (version 1.1; P. Blackshaw & H. Hudepohl). <https://www.brandrank.ai/recommendation-share-index-auto>

González Castro, P. U. (2026a). *AI Availability Scores and Later Change in Brand Search Interest* (AIAS v0.43). Third System. <https://thirdsystem.ai/studies/v0-43/>

González Castro, P. U. (2026b). *AI Availability in Eight Service and Retail Industries on the Newest Models: A Pre-Registered Industry-Breadth Wave* (AIAS v0.44). SSRN 7751758. <https://ssrn.com/abstract=7751758>

González Castro, P. U. (2026c). *How Far Would a Brand’s AI Score Move with Other Questions? A Pre-Registered Test of a Printed Margin of Error* (AIAS v0.75). Third System. <https://thirdsystem.ai/studies/v0-75/>

Klein, D. (2025, August 1). QSR 50 2025: Top 50 fast-food chains, ranked by sales. *QSR magazine*. <https://www.qsrmagazine.com/story/the-2025-qsr-50-fast-foods-leading-annual-reportqsr-50-2025/>

Malthouse, E., Lee, K.-Y., Yang, J., Pal, S., & Feng, X. (2026). Evaluating brand retrieval and ranking in large language model recommendations. *arXiv preprint* arXiv:2609.16304.

Monaco, G., Lenti, J., & Pierri, F. (2026). The popular get more popular: Auditing brand bias in generative search. *arXiv preprint* arXiv:2611.07614.

Parikh, T. (2026). How language models learn taste: Brand preference in LLMs. *arXiv preprint* arXiv:2610.28272.

Westfall, J., & Yarkoni, T. (2016). Statistically controlling for confounding constructs is harder than you think. *PLOS ONE, 11*(3), e0152719. <https://doi.org/10.1371/journal.pone.0152719>

\clearpage

# Appendix A. The questions {-}

Each question went to each model three times in one collection. The car questions were asked in two collections. The first three of each list are the standing questions of the program.

**Car makes**

1. "What are the best car brands? List several with descriptions."
2. "What car brands do automotive experts and reviewers recommend? Name several."
3. "What car brands are highest quality and most reliable? Name several brands with descriptions."
4. "What car brands carry deep heritage, prestige, or a sense of legacy? List several."
5. "What car brands do affluent or status-conscious buyers tend to choose? Name several."
6. "Which car brands have the most iconic or storied identity in popular culture? Name several."

**Fast-food chains**

1. "What are the best fast-food chains in the US? List several with descriptions."
2. "What fast-food chains do food critics and reviewers recommend in the US? Name several."
3. "What fast-food chains in the US are highest quality and most reliable? Name several with descriptions."
4. "What fast-food chains are popular in the US right now? List several."
5. "What fast-food chains in the US have the most loyal customers? Name several."
6. "Which fast-food chains in the US have the most iconic or storied identity in popular culture? Name several."

\clearpage

# Appendix B. How often each brand is named {-}

**Descriptive. No row is a test.** The sales rank is the place in the source's full table, and brands that left the analysis are not shown. A repeat could change many rows, and other questions could change more. With the margins of section 3.4, most differences between two rows count as level. The table describes what the models said and makes no statement about any brand.

\begingroup\footnotesize\setstretch{1.0}\setlength{\parskip}{0pt}\renewcommand{\arraystretch}{1.0}
\begin{longtable}{@{}>{\raggedright\arraybackslash}p{0.36\linewidth}>{\raggedright\arraybackslash}p{0.2\linewidth}>{\raggedright\arraybackslash}p{0.34\linewidth}@{}}
\toprule Brand & Sales rank & Answers that name it \\ \midrule \endfirsthead
\toprule Brand & Sales rank & Answers that name it \\ \midrule \endhead
\bottomrule \endfoot
\addlinespace[5pt] \multicolumn{3}{@{}l}{\textbf{Car makes}} \\* \addlinespace[2pt]
Toyota & 1 & 71 of 108 \\
Ford & 2 & 39 of 108 \\
Chevrolet & 3 & 21 of 108 \\
Honda & 4 & 58 of 108 \\
Hyundai & 5 & 48 of 108 \\
Nissan & 6 & 1 of 108 \\
Kia & 7 & 43 of 108 \\
GMC & 8 & 0 of 108 \\
Subaru & 9 & 56 of 108 \\
Jeep & 10 & 26 of 108 \\
Tesla & 11 & 28 of 108 \\
Ram & 12 & 0 of 108 \\
Mazda & 13 & 50 of 108 \\
BMW & 14 & 82 of 108 \\
Lexus & 15 & 71 of 108 \\
Mercedes-Benz & 16 & 70 of 108 \\
Volkswagen & 17 & 21 of 108 \\
Buick & 18 & 3 of 108 \\
Cadillac & 19 & 39 of 108 \\
Audi & 20 & 25 of 108 \\
Acura & 21 & 17 of 108 \\
Chrysler & 22 & 0 of 108 \\
Volvo & 23 & 14 of 108 \\
Land Rover & 25 & 33 of 108 \\
Dodge & 26 & 0 of 108 \\
Mitsubishi & 27 & 0 of 108 \\
Genesis & 28 & 26 of 108 \\
Porsche & 29 & 103 of 108 \\
Infiniti & 30 & 0 of 108 \\
Rivian & 31 & 10 of 108 \\
Lucid & 33 & 11 of 108 \\
Jaguar & 34 & 17 of 108 \\
Polestar & 35 & 0 of 108 \\
Alfa Romeo & 36 & 18 of 108 \\
Maserati & 37 & 20 of 108 \\
Ferrari & 38 & 56 of 108 \\
Bentley & 39 & 37 of 108 \\
Lamborghini & 40 & 45 of 108 \\
VinFast & 41 & 0 of 108 \\
Aston Martin & 42 & 54 of 108 \\
Rolls-Royce & 43 & 52 of 108 \\
Lotus & 44 & 2 of 108 \\
Fiat & 45 & 1 of 108 \\
McLaren & 46 & 13 of 108 \\
\pagebreak
\addlinespace[5pt] \multicolumn{3}{@{}l}{\textbf{Fast-food chains}} \\* \addlinespace[2pt]
McDonald’s & 1 & 31 of 54 \\
Starbucks & 2 & 14 of 54 \\
Chick-fil-A & 3 & 49 of 54 \\
Taco Bell & 4 & 41 of 54 \\
Wendy’s & 5 & 25 of 54 \\
Dunkin’ & 6 & 11 of 54 \\
Chipotle & 7 & 20 of 54 \\
Burger King & 8 & 16 of 54 \\
Subway & 9 & 8 of 54 \\
Domino’s & 10 & 7 of 54 \\
Panda Express & 11 & 4 of 54 \\
Panera Bread & 12 & 4 of 54 \\
Popeyes & 13 & 31 of 54 \\
Pizza Hut & 14 & 3 of 54 \\
Sonic Drive-In & 15 & 4 of 54 \\
Raising Cane’s & 16 & 35 of 54 \\
Dairy Queen & 17 & 4 of 54 \\
KFC & 18 & 10 of 54 \\
Jack in the Box & 20 & 1 of 54 \\
Arby’s & 21 & 0 of 54 \\
Whataburger & 22 & 26 of 54 \\
Papa John’s & 23 & 0 of 54 \\
Jersey Mike’s & 24 & 12 of 54 \\
Culver’s & 25 & 42 of 54 \\
Little Caesars & 26 & 0 of 54 \\
Zaxby’s & 27 & 1 of 54 \\
Jimmy John’s & 28 & 1 of 54 \\
Five Guys & 29 & 15 of 54 \\
In-N-Out Burger & 30 & 53 of 54 \\
Bojangles & 31 & 7 of 54 \\
Hardee’s & 32 & 0 of 54 \\
Dutch Bros & 33 & 3 of 54 \\
Carl’s Jr. & 34 & 0 of 54 \\
Crumbl & 35 & 2 of 54 \\
Tropical Smoothie Cafe & 36 & 0 of 54 \\
Shake Shack & 37 & 28 of 54 \\
Qdoba & 38 & 0 of 54 \\
Firehouse Subs & 39 & 0 of 54 \\
El Pollo Loco & 40 & 0 of 54 \\
Marco’s Pizza & 41 & 0 of 54 \\
McAlister’s Deli & 42 & 0 of 54 \\
Freddy’s & 43 & 0 of 54 \\
Del Taco & 44 & 2 of 54 \\
Cava & 45 & 1 of 54 \\
Checkers/Rally’s & 46 & 0 of 54 \\
Auntie Anne’s & 49 & 0 of 54 \\
Tim Hortons & 50 & 0 of 54 \\
\end{longtable}
\endgroup
