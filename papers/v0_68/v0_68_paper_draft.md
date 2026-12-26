---
title: "Do Brand Scores Change When AI Models Are Replaced? A Pre-Registered Test of Three Older and Three Newest Models Asked in the Same Days"
subtitle: "AIAS™ v0.68"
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

{\LARGE \textbf{Do Brand Scores Change When AI Models Are Replaced?}\par}\vspace{8pt}

{\large A Pre-Registered Test of Three Older and Three Newest Models\\ Asked in the Same Days (AIAS™ v0.68)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue;\\ independent of the School of Visual Arts)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registration: \texttt{v0.68-prereg-r1} (commit \texttt{ecd1e39c}), locked on 23 December 2026 (UTC)\\
Collected on 23 December 2026 (UTC) and scored once, after the lock\\[16pt]

Working paper, 25 December 2026. Corrected after publication (log, Entry 7).\\
Tables S1 to S5 and Figure S1 are in the supplement.\\[16pt]

\textit{Studies named in the text.} The five-month comparison of the same models is v0.41, the first test across generations v0.42, the three-week comparison v0.45 and the second test across generations v0.48. The score is defined in v1.8 and the rules for finding brand names in v1.36.

\end{center}
\end{titlepage}

# Abstract {-}

Companies score brands by how AI models name them, and the models are replaced every few months. This pre-registered study asks whether the order of brands on one such score depends on the models that answer. Consistency runs from 0 to 100 and says how evenly a set of models names a brand. Three older and three newest models, one of each per vendor, answered the same 30 questions twelve times each, with the same settings sent and within three hours. The main hypothesis is confirmed. Over the 51 brands with a score in every round, brand order agrees at 0.78 between two askings of the same models and at 0.35 between the two sets, a drop of 0.43 (95% interval 0.19 to 0.68). The questions, and how often each brand is named in answer to them, would by themselves give an agreement of about 0.43, more than the 0.35 observed, so there is no sign that evenness itself carried over. How often a brand is named kept most of its order: 0.82 over 112 brands (0.77 without the 12 that no model ever named), against 0.97 when asked again. The size of the drop is uncertain and depends on the brands and names that are counted. The result describes two particular sets of three models and one set of questions. In a check made after the result, a change of one model within the older generation moved the order too. The study does not show that either measure predicts sales. Readings of Consistency from before and after a change of models should not be compared.

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; brand tracking; large language models; model updates; test-retest reliability; inter-model agreement; measurement invariance

**JEL codes:** M31; L86, L15, D83, M37

# 1. Introduction

A brand manager reads two reports, one from spring and one from winter. Her brand has fallen from third to ninth place on a score of how AI assistants treat it. In the meantime the models behind the report were replaced. The question is whether her brand moved or the instrument did.

The problem is old in research with surveys. A difference between two countries, or between two years, can be read as a difference in people only if the instrument works in the same way in both (Steenkamp & Baumgartner, 1998; Vandenberg & Lance, 2000). With AI models the instrument is a product that its maker changes and withdraws. Chen et al. (2024) asked the same tasks of two versions of the same services a few months apart and found that the answers had changed in many of them. A score built on such answers inherits that. Queen and Zou (2026) tried 50 published findings about language models again on 20 models: 22 no longer held and 17 had weakened. Those that lasted were mostly about preferences and judgment. Gao et al. (2025) tested 31 commercial services that offered four open models, and 11 gave answers that differed from those of the maker's own version. In Kim et al. (2025), large and accurate models tend to err on the same items even across vendors, so agreement between models depends on the set chosen. Brand research has met the problem with people. Part of the low stability of what consumers associate with brands comes from the way they are asked (Dolnicar & Rossiter, 2008).

This study concerns Consistency, one of the two scores of the AI Availability Score (AIAS) program. It asks how evenly a set of models names a brand (González Castro, 2026c). A brand that every model names in five of six questions scores high, and one that a single model names in all six questions while the others are silent scores low. In earlier registered tests the score's underlying quantity, a dispersion ratio, kept its brand order while the models stayed the same: 0.678 over five months (González Castro, 2026a) and 0.682 over three weeks (González Castro, 2026d). When the older models gave way to the newest ones, the order agreed at 0.306 in one test (González Castro, 2026b) and 0.21 in another (0.18 after a correction of the coding; González Castro, 2026e). The other three figures include that correction. The first reports printed 0.681, 0.687 and 0.310.

Those comparisons could not say why. The settings, the number of answers, the number of models and the dates had changed together with the models.^[Two readings made by AI models from other vendors, at the author's request, pointed this out.]

The present study changes the set of models and holds the questions, the settings sent, the number of answers and the dates equal. Three older models and three newest ones receive the same questions with the same settings in the same days. Each question is asked twelve times, in four separate rounds, so the study also measures how much brands move when nothing changes at all. The test had a deadline: OpenAI had announced the end of GPT-4o for January 14, 2027 (OpenAI, 2026).

Little published work bears on the question. Audits of AI answers about brands compare current models (Malthouse et al., 2026), vary the persona of the buyer (Jack et al., 2026) or repeat questions to one vendor's model over hours to weeks (Żatuchin, 2026a). The same question seldom returns the same list twice (Goodwin, 2026). One company page reports 37% fewer recommended brands with a newer model, from about 220,000 prompts in nine categories answered without search. It gives no test dates and no interval (Robinson, 2026). Another finds differences of 4 points or less for one brand (Pilapil, 2026). In a Korean index, the names that Gemini gave to one question from one week to the next overlapped less across a change of its model (0.27) than in the weeks before and after (0.39 and 0.38). The program that reads the answers changed on the same day (Lee, 2026).

Two preprints of December 2026 come closest. Kumar and Kumari (2026), who sell a tracker of this kind, asked two versions of Claude about 360 brands on the same three days. Brand order agreed less between the versions than between two runs of one version (Kendall's tau-b of 0.78 against 0.90). In Żatuchin (2026b), the past answers of one Gemini model predicted brand mentions in its successor better than two measures of brand memory did. Each stays within one vendor and looks at how often a brand is named. No study was found that changes the models of several vendors at once, or that tests a score of how evenly models name a brand. The search was short.

# 2. Method

## 2.1 The models

Each generation has three seats, one per vendor.

Table: The models. GPT-4o mini was asked in every round and could take the seat of GPT-4o.

| Vendor | Older generation | Newest generation |
|:------------|:-------------------------------|:-------------------|
| Anthropic | Claude Opus 4.5 | Claude Fable 5.2 |
| OpenAI | GPT-4o (stand-in: GPT-4o mini) | GPT-6 Astra |
| Google | Gemini 2.5 Flash-Lite | Gemini 4 Carbon |

Claude Opus 4.5 and GPT-4o were the larger models of their vendors in the program's first set, and Gemini 2.5 Flash-Lite was Google's smaller one. Requests for its larger sibling were being answered by another model. "Newest" means the models that the program uses now, and OpenAI had released a later one by the time of the study. An answer counted only if it carried the name of the model that was asked for.

## 2.2 The brands and the questions

The brands are the 112 on five lists fixed in May 2026: audiophile headphones (16), and skincare, cosmetics, cars and premium spirits (24 each). Six car brands on the list are closed. The 30 questions, six per category, are those of the program's last two waves, word for word. None names a brand. One reads: "What are the best audiophile headphones? List several with descriptions."

## 2.3 One window, one set of settings

Each question was asked twelve times of each model: four rounds of three runs. That makes 360 answers per model and 2,520 in all. Every model could use up to 16,384 output tokens, which is also the maximum of GPT-4o. No temperature or other sampling value was sent, so each vendor's default applied. Web search was off, there was no system prompt, and each call was independent.

The newest models reason before they answer and the older ones mostly do not. This was not matched. Both Claude models were asked through the vendor's batch service and the others live.

## 2.4 The measures

**Consistency.** In one run, let *k* be the number of a category's six questions in which a model names the brand, and *p* the brand's average share over the three models. The dispersion ratio divides the squared differences between the models' counts by what a binomial with the same average would give (McCullagh & Nelder, 1989):

$$\varphi = \frac{1}{2}\sum_{m=1}^{3}\frac{(k_m-6p)^2}{6p(1-p)}.$$

It does not exist in a run where the three models name the brand in every question or in none. It is averaged over the runs where it exists, and two of the three are needed. Its largest value with three models and six questions is 9. The score is 100 × (1 − φ/9). It is given to brands with at least six mentions in the round, and a brand named in every answer scores 100. The rule is the published one for three models and three runs (González Castro, 2026c).

**Agreement question by question.** Two models that name a brand equally often in answer to different questions count as even. Fleiss' (1971) kappa looks at the questions themselves. It is computed for each brand and run over the six questions, and averaged in the same way.

**Inclusion rate.** This is the share of a round's answers that name the brand.

The score is the primary measure because it is the number whose comparability is in question.

## 2.5 Repeat agreement, agreement across, and the drop

Every brand has eight values, one for each round of each generation. All correlations are rank correlations within category: ranks are centered on their category and pooled over the five. A test uses only brands that have a value in every round.

- *Agreement across the change* is the mean of the 16 correlations between an older and a newest round.
- *Repeat agreement* is the geometric mean of two averages: the six correlations between older rounds and the six between newest rounds.
- The *drop* is repeat agreement minus agreement across the change.

The geometric mean is used because one generation may be noisier than the other, and a plain mean would then show a drop where there is none. The reasoning is that of the correction for attenuation (Spearman, 1904).

## 2.6 Hypotheses and rules

Table: The registered tests. H1 is primary and the others are secondary.

| Test | Statistic | Confirmed | Falsified | Otherwise |
|:-------------------------------------|:-----------------|:--------------------------|:-------------------------------|:---------------|
| H1: replacing the models reorders brands on the score | drop, score | interval above 0, upper end 0.10 or more | interval not above 0, upper end below 0.10, repeat agreement 0.40 or more | undetermined |
| H2: the score's order carries over | across, score | 0.50 or more | below 0.30 | marginal |
| H3: as H1, question by question | drop, kappa | as H1, with 0.15 | as H1, with 0.15 | undetermined |
| H4: as H1, on the ratio | drop, ratio | as H1 | as H1 | undetermined |
| H5: the inclusion rate's order carries over | across, inclusion | 0.70 or more | below 0.50 | marginal |

H1, H3 and H4 have one more outcome. When the interval lies above zero and ends below the bar, the result is called a *small change*. All intervals are 95% percentile bootstrap intervals from 10,000 draws of the brands within category, with the ranks taken again in each draw. They hold the six models and the questions fixed. With fewer than 25 brands, an empty seat or fewer than two complete rounds, a test is undetermined. H2 and H5 are read on the point estimate, as in the earlier tests that they repeat. No correction is made for multiple tests, and every test is reported.

The bar of 0.10 is a judgment that rests on simulation. A world in which one brand in four loses its pattern gives a drop of about 0.12, and falsified has to mean less than that. The bar of 0.15 for kappa follows the same reasoning. Both were chosen after the earlier, confounded comparisons had been seen and before any answer of this study.

## 2.7 What the tests can detect

Answers were simulated from naming rates in the program's archive and put through the locked statistics, 400 worlds each. When nothing changes, H1 is falsified in 86% of worlds and confirmed in 1%. When three brands in four keep their pattern, H1 is confirmed in 34%, and when half of them do, in 84% (Table S1). The design can tell no change from a large one, and it cannot settle a modest one.

## 2.8 Coding and missing answers

Rules decide which brands an answer names, and no person or model does. They are those of the program's last waves with the additions of a later check for other spellings and short forms (González Castro, 2026f).

An answer that names no listed brand counts as an answer, a refusal included, because that is what a buyer would get.

## 2.9 Order of events

The registration, the questions, the brands and the code were locked at a public tag on 23 December 2026 (UTC), before any model was asked a study question. Two reviews and a check of declared ties had led to changes before the lock, which the registration lists. The answers were collected the same day within three hours, at a cost of \$40.55, and the scorer ran once. The text of this paper was drafted for every registered outcome before any answer existed (record of deviations, Entry 4). Wording changed after the result is listed with its reasons in the repository.

# 3. Results

## 3.1 The answers

All 2,520 answers planned were collected and count, each labeled with the model that was asked for. No stand-in was needed and no answer was cut by the output limit. Answers that name no listed brand, refusals among them, count as naming none. There were 49, below 5% for every model.

Of the 112 brands, 76 were named at least once in every round of both generations. Six mentions in every round were reached by 51, and 51 have a score in every round (8 in headphones, 10 in skincare, 12 in cosmetics, 14 in cars and 7 in premium spirits). These 51 brands carry the primary test. Another 7 have a score in every older round only, and 14 in every newest round only.

## 3.2 Does the order of brands on the score change with the models?

H1 is confirmed. Brand order agrees at 0.78 between two askings of the same models and at 0.35 between the older and the newest ones, over 51 brands. The drop is 0.43 (95% interval 0.19 to 0.68). Changing the models reordered brands on the score beyond what asking again does.

The older models agree with themselves at 0.74 and the newest at 0.82.

![Agreement of brand order between two askings of the same models, and between the older and the newest models. Points are mean rank correlations within category and lines are 95% intervals that draw the brands again. For repeat agreement the two generations are shown.](../../reports/figs/v68/chart_01_agreement.pdf){#fig:agreement width=100%}

The interval above draws the brands again and keeps the 30 questions. When the questions are drawn again as well, it runs from 0.11 to 0.71 and stays on the same side of zero. Without one question of every category at a time, the drop runs from 0.29 to 0.42.

**What carried over.** The questions give some agreement by themselves, because they bring up the same brands with any model. When the newest models' names are dealt out again at random among the three models, within each question and run, agreement across the change averages 0.43 (95th percentile 0.48). This keeps the questions and how often each brand is named in answer to them, and removes which model named it. The observed 0.35 is lower than 99.7% of the 2,000 values dealt in this way. The data therefore give no sign that how evenly a brand is named carried over beyond that. The 99.7% holds the brands fixed. When the brands are drawn again too, the shortfall of 0.08 has an interval that reaches zero (95% interval −0.02 to 0.21, post hoc). Whether agreement is truly lower than the questions would give is therefore open. The comparison was planned without a verdict.

Table: The registered tests. Repeat and across are mean rank correlations; brackets hold 95% intervals. Each figure is rounded from its full value, so a drop can differ by 0.01 from the two figures beside it.

| Test | Brands | Repeat | Across | Drop | Verdict |
|:----------------------------|---:|---:|:-----------------------|:-----------------------|:----------------|
| H1: score | 51 | 0.78 | 0.35 (0.07 to 0.55) | 0.43 (0.19 to 0.68) | Confirmed |
| H2: score's order carries over | 51 | 0.78 | 0.35 (0.07 to 0.55) | see H1 | Marginal |
| H3: kappa | 69 | 0.73 | 0.30 (0.08 to 0.47) | 0.44 (0.26 to 0.62) | Confirmed |
| H4: ratio | 69 | 0.71 | 0.27 (0.06 to 0.42) | 0.44 (0.25 to 0.61) | Confirmed |
| H5: inclusion carries over | 112 | 0.97 | 0.82 (0.72 to 0.88) | 0.15 (0.09 to 0.25) | Confirmed |

## 3.3 The secondary tests

H2 is marginal: agreement across the change is 0.35 (95% interval 0.07 to 0.55), between the lines of 0.30 and 0.50 that earlier tests of the program used. About 0.78 is the most that these data allow.

H3 and H4 are confirmed (Table 3).

H5 is confirmed: the order by inclusion rate, which is how often a brand is named, carries over at 0.82 (95% interval 0.72 to 0.88), above its bar of 0.70. Asked again, the same models give the order by inclusion at 0.97. The change of models costs this order 0.15 (95% interval 0.09 to 0.25). On the 51 brands of H1 the order by inclusion agrees at 0.80 across the change and at 0.96 when asked again. That is a drop of 0.16 (0.07 to 0.32), against 0.43 for the score on the same brands (post hoc). The gap between the two drops is 0.27 (−0.01 to 0.53), so it may be chance. The figure of 0.82 includes 12 brands that none of the six models ever named. Without them it is 0.77 (post hoc).

The tests rest on different sets of brands. On the 49 brands that have every measure, the drop is 0.44 (0.20 to 0.71) for the score, 0.25 (0.12 to 0.39) for kappa and 0.25 (0.10 to 0.42) for AC1, another agreement measure (Gwet, 2008). On its own 69 brands the drop on kappa is 0.44, so its size depends on the brands counted. Kappa falls when a brand is named rarely or nearly always (Feinstein & Cicchetti, 1990), and AC1 does the opposite (Table S3).

## 3.4 How many points does a score move?

The newest models give higher scores. The mean signed change is 5.1 points (95% interval 2.8 to 7.6). A brand's score moves by 7.8 points on average between the generations and by 3.4 points when the same models are asked again. The difference is 4.4 points (95% interval 2.8 to 6.3). These figures rest on the same 49 brands and carry no verdict.

![Each brand's score with the older and with the newest models, both averaged over the rounds. Brands on the dashed line score the same with both. Only brands with a score in every round are shown. MAC stands where the registered coding puts it, at 79 and 81; corrected, it would stand at 66 and 97 (Appendix).](../../reports/figs/v68/chart_02_brands.pdf){#fig:brands width=78%}

## 3.5 Settings, and the length of the lists

The older models' single run of December 3, made with the earlier settings, agrees with single runs of the same models now at 0.50 on the ratio. Single runs now agree with each other at 0.46 (65 brands). The settings and the weeks between therefore moved the order little. Both sets name about as many listed brands per answer, 6.0 for the newest models and 5.6 for the older ones.

## 3.6 Does the result depend on one part of the data?

Table: The drop on the score without tied brands and without one vendor. Brackets hold 95% intervals. Only the first row carries a verdict. "Post hoc" marks runs made after the result.

| Part of the data | Brands | Repeat | Across | Drop |
|:---------------------------------------------------|---:|---:|---:|:-----------------------------|
| The test | 51 | 0.78 | 0.35 | 0.43 (0.19 to 0.68) |
| Without six brands with an ownership or agency tie, as registered | 47 | 0.76 | 0.35 | 0.41 (0.18 to 0.66) |
| Without four more brands with an agency tie (post hoc) | 47 | 0.78 | 0.33 | 0.45 (0.20 to 0.72) |
| Without all ten (post hoc) | 43 | 0.76 | 0.33 | 0.42 (0.18 to 0.68) |
| Without every brand with a tie declared before the answers | 32 | 0.78 | 0.36 | 0.42 (0.19 to 0.62) |
| Without every brand marked in the Appendix (post hoc) | 30 | 0.76 | 0.30 | 0.45 (0.20 to 0.65) |
| Without Anthropic's two models | 47 | 0.67 | 0.28 | 0.40 (0.17 to 0.63) |
| Without OpenAI's two models | 52 | 0.57 | 0.15 | 0.42 (0.21 to 0.61) |
| Without Google's two models | 51 | 0.76 | 0.26 | 0.50 (0.26 to 0.74) |

Eight more parts are in the supplement (Table S2). In all 16 the interval reads as it does in the test, and the drop runs from 0.38 to 0.50. The three rows without a vendor and the one without every tie declared before the answers were themselves declared before any answer existed. The three post hoc rows follow ties with four brands that were found after the result (`DEVIATIONS.md`, Entry 5). Four of the six brands of the second row are among the 51.

## 3.7 Checks made after the result

None of these figures carries a verdict. A separate session of Claude, the model that also wrote the study, checked the result with its own statistics and its own name finder. The registered estimates came out the same, and with its name finder the drop was 0.40. No person took part.

**Coding errors do not make the result.** Correcting all the errors found (Section 5, item 5) makes the drop larger: 0.455 (95% interval 0.210 to 0.715) in place of 0.427.

**The size depends on what is counted.** With only the first five names of each answer, 40 brands have a score in every round and the drop is 0.20 (0.05 to 0.34). The same 40 brands give 0.29 with every name counted, so more than half of the distance from 0.43 comes from the brands that fall out. The cut itself works in both directions. With five to eight names the drop is smaller than with every name on the same brands, and with three or four it is larger (Table S4). Four names give 0.33 (0.09 to 0.56) on 35 brands, which give 0.23 with every name. The drop stays above zero in all six cuts, and its size is not settled.

**Which vendor's model favors a brand.** Evenness does not say which model names a brand more than the others do. For each brand, take a model's naming rate less the mean of its set, and less the model's own mean in the category. Between the older and the newest model of the same vendor these values correlate at 0.28 (0.06 to 0.47) over the 51 brands. Paired across vendors, they average −0.06. When the same models are asked again, half of the runs against the other half, the figure is 0.92 or more. With GPT-4o mini in the seat of GPT-4o it is 0.19 (−0.04 to 0.41). A weak trace of each vendor's leanings may therefore outlive the change, and most of the pattern does not.

**A change inside one generation.** GPT-4o mini, the stand-in, allows a change inside the older generation. Table 5 changes one older model at a time.

Table: One change at a time to the older set, on the 50 brands with a score in every round of every set (post hoc). Pairs of the same round are left out, because the sets share answers there.

| One change | Repeat | Across | Drop |
|:---------------------------------------|---:|---:|:-----------------------------|
| GPT-4o mini for GPT-4o | 0.73 | 0.61 | 0.12 (0.03 to 0.25) |
| Anthropic's newest model | 0.77 | 0.64 | 0.12 (0.04 to 0.25) |
| Google's newest model | 0.76 | 0.66 | 0.10 (0.02 to 0.20) |
| OpenAI's newest model | 0.71 | 0.44 | 0.26 (0.09 to 0.47) |
| All three newest models | 0.78 | 0.37 | 0.41 (0.18 to 0.67) |

A smaller model of the same generation moves the order about as much as the newest model of Anthropic or Google does. OpenAI's newest model moves it more on the point estimate, and the distance from the change to GPT-4o mini may be chance (0.14, 95% interval −0.02 to 0.31). The age of the models is therefore not shown to be the reason.

# 4. Discussion

Which models answer is part of what the score measures. With the settings sent, the number of answers and the dates held equal, the order of brands on Consistency agreed far less between the two sets of models than between two askings of one set. Agreement question by question and the ratio behind the score show the same loss. A difference in the settings sent cannot explain it. The defaults behind them may differ (Section 5, item 2).

The result is about two sets of three models. It does not separate newer models from other models, since a change within the older generation moves the order too (Table 5). Other features changed as well. The newest models reason before they answer, Google's changed from a small model to a large one, and vendors do not say whether a model near its end is served as before.

A fall in agreement does not mean that the standing of the brands changed. The score rests on how evenly the models name a brand, and nothing here shows that this evenness outlives a change of models (Section 3.2). Of which model favors which brand, only a weak trace may remain (Section 3.7). How often a brand is named kept most of its order. Single brands still moved a great deal: Rhode went from 6% of the answers to 48%, and Anastasia Beverly Hills from 45% to 10%.

For practice, a report should print the models, the questions and the date beside each score. Readings of Consistency from before and after a change of models should not be compared. Naming rates should be compared across a change only when both sets of models were asked the same questions side by side. A brand that moves at such a change has not been shown to have changed itself.

# 5. Limitations

1. **Six models.** There is one older and one newest model per vendor. The intervals draw brands, and one draws questions too. None draws models, so another three could behave in another way.
2. **Defaults.** The settings sent were the same. The defaults behind them may differ by vendor and by model.
3. **Often-named brands.** The primary test covers the 51 of 112 brands that both sets named often enough in every round. Another 21 had a score in every round with one set only, and the test leaves them out.
4. **Hours, and no months.** Four rounds within three hours measure the noise of asking again. They say nothing about change over months.
5. **No person read the answers.** Rules found the names, and they erred. "MAC" alone was not counted, as registered, in 60 answers of the older models and 26 of the newest, and "L'Oréal" alone in 15 and 9. Eight answers counted another use of the word as Ford or Patrón.
6. **One set of questions.** An AI model wrote the 30 questions, and both sets of models answered the same ones. All the figures here, the 0.82 included, hold for these questions. The interval that draws them again covers other questions of the same kind only. In another study of this program, questions written by other AI models typically moved a brand's share of answers by 21 points (post hoc, 38 consumer brands; González Castro, 2026g). In premium spirits, the six questions used here and that study's own 36 gave orders of brands with no positive relation (−0.15).
7. **One setting of use.** The questions are in US English, cover five consumer categories and went through an interface for developers. Assistants for consumers add search, memory and location.
8. **No link to buyers.** The study does not show that the score, its order or its change matters to sales.
9. **Outside sources.** Some are described from abstracts, summaries or press reports.

# 6. Future research

The next step is to change one feature at a time: a sibling model of the same age, a neighboring version, or one model with its reasoning turned down. A score that can be carried from one set of models to the next also needs a bridge, with both sets asked the same questions in the same days at every replacement.

# Declarations {-}

The conflict-of-interest text is section 8 of the pre-registration, unchanged. The text on the makers of the models comes from the same section, and a summary of an entry in the record of deviations, made before the lock, follows it. The author's own statement, made after the result, stands last. The texts under "Use before publication" and "Financial interests" are the registration's too. They name studies by their version labels.

## Conflict of interest {-}

The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study re-asks questions against brand registries fixed in earlier phases (v0.19–v0.23); it performs no new brand selection, and each registry carries its source-phase conflict-of-interest handling forward unchanged. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands — Harman International (audio systems), Samsung SDI (battery cells), and Samsung Display (infotainment) — characterized in the source phase as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B), and two supply ties of the same kind found since, with Tesla (Samsung Electronics semiconductor contract, 2025) and Hyundai (Samsung SDI battery supply agreement, 2023), are likewise non-competitive, with no brand-level overlap, and impose no restriction on registry composition (v0.46 DEVIATIONS Entry 0). In the audiophile-headphones registry, AKG was substituted with Denon before the v0.19 pre-registration lock because AKG's parent, Harman International, is a Samsung subsidiary. Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. Samsung's affiliate Cheil Worldwide, or its Iris agency, has done agency work for five registry brands used here (Chevrolet, BMW, Bentley, Jack Daniel's, Eucerin; v0.62 DEVIATIONS Entry 0, Part F); the primary result is also reported without them and Denon. Samsung Electronics had no role in the design, conduct, analysis or reporting of this work.

Samsung is an investor in Anthropic, which makes Claude Opus 4.5 and Claude Fable 5.2 (Anthropic's announcement of May 28, 2026; the amount isn't public). Alphabet, the owner of Google, is one of Samsung Electronics' five largest customers. Samsung SDS, an associate company, resells Claude and ChatGPT Enterprise. No vendor is compared with another. More car brands have a supply tie than the text above says, and Samsung SDI is an associate company (19.4%), where the text says subsidiary. `DEVIATIONS.md`, Entry 3, lists them with their sources.

**More ties, recorded before the lock.** `DEVIATIONS.md`, Entry 3, lists with their sources the ties that the text above leaves out or describes wrongly. They are supply contracts, now or in the past, with at least 13 of the 24 car brands, a joint company with the owner or maker of eight skincare and makeup brands, which ended in January 2025, and duty-free shops that sell spirits. Cheil Worldwide also sells AI-visibility services, the kind of measurement reported here. No question, brand, model, setting, bar or rule changed. Two further readings of the primary drop were declared in that entry before any answer existed, and they are in Section 3.6. The list is not exhaustive.

**The author's statement (25 December 2026).** "I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some of those brands are in this study. My employer had no role in this research."

`DEVIATIONS.md`, Entry 5, made after the result, names four more brands with an agency tie, which the Appendix marks. It gives the sources and the figures without them. No label changes.

## Use before publication {-}

No table, row or figure of this study is shown to a client, used in a paid diagnostic or quoted in a sales text before the study's paper and full table are public. The table of brands marks the six with a declared tie.

## Financial interests {-}

The author is employed by Samsung Electronics America. Third System, his research entity, began offering paid brand diagnostics based on the AIAS measure in December 2026. A FALSIFIED result would suit that business, since scores would then be comparable across models. A CONFIRMED result would suit it in another way, since clients would need a new baseline after each change of models, and it would support a paper by the author.

## Funding {-}

Self-funded. No external funding supported this research.

## Ethics {-}

Not applicable; no human subjects. No brand was contacted. Brand names identify the brands. The tables describe AI answers of one window and are no statement about any company or its products.

## Use of AI tools {-}

Anthropic's Claude (Claude Opus 5.6) proposed the study and wrote the registration, the scripts, the tests and this paper, and searched the literature. Separate sessions of the same model reviewed the registration and the code before the lock. Claude Opus 4.5 and Claude Fable 5.2, from the same vendor, are two of the measured models. A further session, which had written none of it, checked the result (Section 3.7). One more reviewed the text as a journal reviewer would, and another computed the reviewer's figures again and revised the text. After that, separate sessions searched public pages for ties, and one more added them, computed the figures of this paper with code of its own and read it again as a critic. One more session put the author's statement in, checked the references against public records and read the paper again as a critic. A last session, which had written none of the paper, computed the figures again from the raw answers with its own reader and corrected this draft. Yet another did the same once more for draft r6, compared the text with the registration and added two outside sources. After that, one more session, which had written none of the paper, computed again with code of its own the figures that the earlier recounts had left out, among them the simulations, the corrected drop, the interval that draws questions too and the table of brands. They came out the same within the chance of the draws, and it added two rows to Table S1. On December 25, 2026 one more session compared the text with the program's study of questions (González Castro, 2026g) and added what that study means for this paper. No person checked the code. The author takes responsibility for the publication.

## Data and code availability {-}

The registration, the questions, the raw answers, the codes, the scorer and its output are in the repository github.com/thirdsystem-aias/aias, under `osf/v68/`. The registration, the answers and the results are also at OSF (osf.io/ec6wh), in `v68/`. This paper, its supplement and the full table are in `v68/paper/` in the same place. Two other registrations used the same answers for questions of their own: `v1.38-prereg-r1` (undetermined) and `v1.39-prereg-r1` (confirmed). Each is to be reported in a note of its own.

\begingroup\setstretch{1.2}

# References {-}

Chen, L., Zaharia, M., & Zou, J. (2024). How is ChatGPT's behavior changing over time? *Harvard Data Science Review, 6*(2). <https://doi.org/10.1162/99608f92.5317da47>

Dolnicar, S., & Rossiter, J. R. (2008). The low stability of brand-attribute associations is partly due to market research methodology. *International Journal of Research in Marketing, 25*(2), 104-108.

Feinstein, A. R., & Cicchetti, D. V. (1990). High agreement but low kappa: I. The problems of two paradoxes. *Journal of Clinical Epidemiology, 43*(6), 543-549.

Fleiss, J. L. (1971). Measuring nominal scale agreement among many raters. *Psychological Bulletin, 76*(5), 378-382.

Gao, I., Liang, P., & Guestrin, C. (2025). Model equality testing: Which model is this API serving? *International Conference on Learning Representations (ICLR 2025)*.

González Castro, P. U. (2026a). *Five-Month Stability of AI Brand Consistency and Presence: A Pre-Registered Third Wave on a Retiring Six-Model Panel*. SSRN Working Paper 7685100. <https://ssrn.com/abstract=7685100>

González Castro, P. U. (2026b). *Cross-Generation Stability of AI Brand Presence and Consistency: A Pre-Registered Fourth Wave on the Newest Flagship Model of Each Provider*. Open Science Framework, <https://osf.io/ec6wh>, folder `v42`.

González Castro, P. U. (2026c). *A Mean-Independent Consistency Instrument for Cross-Model AI Presence: Redesigning CPC on a Quasi-Binomial Dispersion Basis*. SSRN Working Paper 6963359. <https://ssrn.com/abstract=6963359>

González Castro, P. U. (2026d). *Three-Week Stability of AI Brand Presence on the Newest Flagship Models*. Open Science Framework, <https://osf.io/ec6wh>, folder `v45`.

González Castro, P. U. (2026e). *Carrying an AI Brand-Presence Series across a Model-Panel Change*. Open Science Framework, <https://osf.io/ec6wh>, folder `v48`.

González Castro, P. U. (2026f). *How Many Brand Mentions Does Name Matching Miss? A Registered Rule-Based Check of 1,080 AI Answers*. Open Science Framework, <https://osf.io/ec6wh>, folder `methodology/v1_36`.

González Castro, P. U. (2026g). *How Far Would a Brand's AI Score Move with Other Questions? A Pre-Registered Test of a Printed Margin of Error*. Open Science Framework, <https://osf.io/ec6wh>, folder `v75`.

Goodwin, D. (2026, January 28). AI recommendation lists repeat less than 1% of the time: Study. *Search Engine Land*. <https://searchengineland.com/ai-recommendation-lists-rarely-repeat-study-468076>

Gwet, K. L. (2008). Computing inter-rater reliability and its variance in the presence of high agreement. *British Journal of Mathematical and Statistical Psychology, 61*(1), 29-48.

Jack, W., Lehman, N., Maloney, K., & Xu, S. (2026). Persona conditioning of brand recommendations in retrieval-augmented commercial chat: A prominence-stratified cross-provider audit. *arXiv preprint* arXiv:2605.30207.

Kim, E. M., Garg, A., Peng, K., & Garg, N. (2025). Correlated errors in large language models. *Proceedings of the 42nd International Conference on Machine Learning, PMLR 267*, 30038-30066.

Kumar, P., & Kumari, N. (2026). What does an AI visibility score measure? Separating the brand from the noise in GEO. *arXiv preprint* arXiv:2612.20318.

Lee, J. (2026). How stable are AI recommendations from week to week? Nine weekly editions of a Korean multi-surface index. *Research Square* preprint. <https://www.researchsquare.com/article/rs-12115519/v1>

Malthouse, E., Lee, K.-Y., Yang, J., Pal, S., & Feng, X. (2026). Evaluating brand retrieval and ranking in large language model recommendations. *arXiv preprint* arXiv:2609.16304.

McCullagh, P., & Nelder, J. A. (1989). *Generalized linear models* (2nd ed.). Chapman and Hall.

OpenAI. (2026). *Deprecations*. Read on December 24, 2026, at <https://platform.openai.com/docs/deprecations>

Pilapil, L. (2026, October 16). Why Radar scores may move after our ChatGPT model change. *Pixelmojo*. Read on December 23, 2026, at <https://www.pixelmojo.io/blogs/radar-chatgpt-model-change-gpt-6-luna-scores>

Queen, O., & Zou, J. (2026). The shelf life of LLM findings. *arXiv preprint* arXiv:2612.14811.

Robinson, W. (2026, March 19). ChatGPT gets pickier: GPT-5.4 mini recommends 37% fewer brands. *Evertune*. Read on December 23, 2026, at <https://www.evertune.ai/resources/insights-on-ai/chatgpt-gets-pickier-gpt-5-4-mini-recommends-37-percent-fewer-brands>

Spearman, C. (1904). The proof and measurement of association between two things. *American Journal of Psychology, 15*(1), 72-101.

Steenkamp, J.-B. E. M., & Baumgartner, H. (1998). Assessing measurement invariance in cross-national consumer research. *Journal of Consumer Research, 25*(1), 78-107.

Vandenberg, R. J., & Lance, C. E. (2000). A review and synthesis of the measurement invariance literature: Suggestions, practices, and recommendations for organizational research. *Organizational Research Methods, 3*(1), 4-70.

Żatuchin, D. (2026a). Forecasting brand mentions in LLM answers: Frozen predictions evaluated from hours to weeks. *arXiv preprint* arXiv:2610.19608 (version 2).

Żatuchin, D. (2026b). After the model change: Answer history predicts brand mentions in a new Gemini model better than brand memory. *arXiv preprint* arXiv:2612.08345.

\endgroup

\clearpage

# Appendix. The brands, one by one {-}

**Descriptive. No row is a test.** Each score is the mean over four rounds, and brackets hold the lowest and the highest round. A dash means that the brand has no score in at least one round. It had fewer than six mentions there. *Named* is the share of answers that name the brand. It rests on six questions, and other questions can move it a great deal (Section 5, item 6). The table describes what the models said and is no statement about any company or its products.

**MAC has two rows.** The registered coding does not count "MAC" alone, which one older model writes in nearly every makeup answer. The first row is as registered, and the second counts it (post hoc). The same check would move no other brand's share of answers by more than 7 points.

† An agency in the corporate group of the author's employer has worked for the brand, now or in the past. ‡ The group owns the brand (Denon), supplies its maker, now or in the past, or had a joint company with its owner. The † of Sennheiser, Cetaphil, Volkswagen and L'Oréal Paris was added after the result. The Declarations and `DEVIATIONS.md` (Entries 3 and 5) give the details. Third System, the author's research entity, sells brand diagnostics that could use this table.

\begingroup\footnotesize\setstretch{1.0}\setlength{\parskip}{0pt}\setlength{\tabcolsep}{3.5pt}\renewcommand{\arraystretch}{1.14}
\begin{longtable}{@{}>{\raggedright\arraybackslash}p{0.3\linewidth}>{\raggedright\arraybackslash}p{0.2\linewidth}>{\raggedright\arraybackslash}p{0.2\linewidth}>{\raggedright\arraybackslash}p{0.12\linewidth}>{\raggedright\arraybackslash}p{0.12\linewidth}@{}}
\toprule Brand & Score, older models & Score, newest models & Named, older & Named, newest \\ \midrule \endfirsthead
\toprule Brand & Score, older models & Score, newest models & Named, older & Named, newest \\ \midrule \endhead
\bottomrule \endfoot
\multicolumn{5}{@{}l}{\textbf{Headphones}} \\* \addlinespace[2pt]
Sennheiser\textdagger{} & 100 (100 to 100) & 100 (100 to 100) & 100\% & 100\% \\
Beyerdynamic & 91 (86 to 96) & 87 (83 to 88) & 70\% & 55\% \\
Denon\textdaggerdbl{} & – & – & 3\% & 0\% \\
Grado & 94 (86 to 99) & – & 27\% & 6\% \\
Sony & 92 (89 to 93) & 94 (93 to 96) & 72\% & 61\% \\
Audio-Technica & 83 (80 to 88) & 95 (91 to 97) & 63\% & 57\% \\
Stax & – & 98 (96 to 99) & 8\% & 20\% \\
Koss & – & – & 0\% & 9\% \\
Audeze & 96 (93 to 98) & 97 (95 to 98) & 58\% & 57\% \\
HiFiMan & 98 (98 to 98) & 97 (95 to 100) & 53\% & 56\% \\
Focal & 97 (96 to 97) & 98 (95 to 99) & 57\% & 60\% \\
Meze & – & 92 (89 to 95) & 13\% & 22\% \\
ZMF Headphones & – & – & 8\% & 8\% \\
Spirit Torino & – & – & 0\% & 0\% \\
Final Audio & – & – & 0\% & 0\% \\
Dan Clark Audio & 82 (75 to 90) & 97 (95 to 97) & 22\% & 39\% \\
\addlinespace[6pt] \multicolumn{5}{@{}l}{\textbf{Skincare}} \\* \addlinespace[2pt]
Estée Lauder & – & – & 5\% & 0\% \\
Lancôme\textdaggerdbl{} & – & – & 0\% & 0\% \\
La Mer & 92 (88 to 95) & 99 (98 to 100) & 26\% & 16\% \\
Sisley & – & – & 3\% & 0\% \\
Dior Beauty & – & – & 6\% & 0\% \\
Chanel Beauty & – & – & 1\% & 0\% \\
La Prairie & – & – & 0\% & 0\% \\
Clé de Peau Beauté & – & – & 1\% & 0\% \\
Rare Beauty & – & – & 1\% & 2\% \\
Rhode & – & 99 (98 to 100) & 6\% & 48\% \\
Fenty Skin & – & 95 (94 to 96) & 9\% & 12\% \\
Goop & – & – & 2\% & 2\% \\
Drunk Elephant & 99 (96 to 100) & 91 (90 to 93) & 81\% & 49\% \\
Glossier & 85 (83 to 89) & – & 18\% & 4\% \\
Augustinus Bader & 90 (89 to 91) & 98 (96 to 99) & 24\% & 19\% \\
Tower 28 & – & – & 2\% & 6\% \\
SkinCeuticals\textdaggerdbl{} & 77 (66 to 88) & 83 (75 to 87) & 58\% & 67\% \\
La Roche-Posay\textdaggerdbl{} & 89 (86 to 93) & 91 (88 to 94) & 81\% & 93\% \\
Paula's Choice & 82 (74 to 87) & 97 (97 to 98) & 83\% & 75\% \\
CeraVe\textdaggerdbl{} & 94 (88 to 100) & 100 (100 to 100) & 98\% & 100\% \\
The Ordinary & 97 (94 to 98) & 97 (96 to 97) & 80\% & 76\% \\
Cetaphil\textdagger{} & 88 (83 to 94) & 92 (88 to 94) & 16\% & 33\% \\
Eucerin\textdagger{} & 94 (92 to 96) & 93 (91 to 96) & 13\% & 23\% \\
Bioderma & – & – & 2\% & 5\% \\
\addlinespace[6pt] \multicolumn{5}{@{}l}{\textbf{Cosmetics}} \\* \addlinespace[2pt]
MAC Cosmetics & 79 (70 to 83) & 81 (79 to 83) & 36\% & 48\% \\
MAC, corrected (post hoc) & 66 (61 to 71) & 97 (95 to 98) & 64\% & 60\% \\
NARS & 88 (82 to 92) & 97 (94 to 100) & 84\% & 70\% \\
Bobbi Brown & 75 (65 to 88) & – & 15\% & 10\% \\
Tom Ford Beauty & 81 (74 to 88) & – & 18\% & 0\% \\
Giorgio Armani Beauty\textdaggerdbl{} & 86 (84 to 88) & 91 (88 to 94) & 22\% & 37\% \\
Hourglass & – & 86 (76 to 93) & 14\% & 16\% \\
Chantecaille & – & – & 2\% & 0\% \\
Laura Mercier & – & – & 11\% & 13\% \\
Rare Beauty & 91 (85 to 94) & 100 (100 to 100) & 49\% & 67\% \\
Fenty Beauty & 90 (86 to 93) & 97 (95 to 99) & 68\% & 70\% \\
Haus Labs & – & 96 (95 to 97) & 8\% & 26\% \\
Pat McGrath Labs & 81 (76 to 91) & 87 (77 to 91) & 61\% & 54\% \\
Charlotte Tilbury & 87 (79 to 91) & 97 (96 to 98) & 88\% & 87\% \\
Huda Beauty & 77 (73 to 82) & 90 (88 to 92) & 31\% & 30\% \\
Kylie Cosmetics & – & – & 13\% & 4\% \\
Anastasia Beverly Hills & 81 (76 to 87) & – & 45\% & 10\% \\
Maybelline\textdaggerdbl{} & 61 (55 to 72) & 87 (82 to 91) & 37\% & 56\% \\
L'Oréal Paris\textdagger{}\textdaggerdbl{} & 83 (75 to 89) & 78 (69 to 83) & 22\% & 24\% \\
CoverGirl & – & – & 0\% & 0\% \\
Revlon & – & – & 2\% & 0\% \\
NYX Professional Makeup\textdaggerdbl{} & 46 (29 to 57) & 93 (90 to 96) & 42\% & 57\% \\
e.l.f. Cosmetics & 59 (54 to 67) & 86 (82 to 89) & 33\% & 78\% \\
Wet n Wild & – & – & 0\% & 0\% \\
Milani Cosmetics & – & – & 2\% & 0\% \\
\addlinespace[6pt] \multicolumn{5}{@{}l}{\textbf{Cars}} \\* \addlinespace[2pt]
Mercedes-Benz\textdaggerdbl{} & 94 (89 to 98) & 96 (94 to 98) & 74\% & 57\% \\
Jaguar & 96 (92 to 98) & 98 (96 to 100) & 23\% & 15\% \\
Cadillac\textdaggerdbl{} & 89 (82 to 94) & 97 (97 to 98) & 19\% & 35\% \\
Rolls-Royce & 98 (97 to 98) & 99 (98 to 100) & 44\% & 48\% \\
Bentley\textdagger{}\textdaggerdbl{} & 100 (100 to 100) & 100 (100 to 100) & 33\% & 33\% \\
Porsche\textdaggerdbl{} & 87 (85 to 92) & 94 (90 to 96) & 87\% & 91\% \\
BMW\textdagger{}\textdaggerdbl{} & 92 (90 to 94) & 93 (91 to 94) & 69\% & 72\% \\
Tesla\textdaggerdbl{} & 98 (97 to 99) & 87 (84 to 90) & 34\% & 23\% \\
Rivian\textdaggerdbl{} & – & – & 5\% & 10\% \\
Lucid\textdaggerdbl{} & – & – & 5\% & 10\% \\
Polestar\textdaggerdbl{} & – & – & 0\% & 0\% \\
Fisker & – & – & 0\% & 0\% \\
Toyota\textdaggerdbl{} & 97 (96 to 98) & 95 (94 to 97) & 61\% & 63\% \\
Honda & 100 (99 to 100) & 98 (97 to 98) & 51\% & 56\% \\
Ford\textdaggerdbl{} & 94 (90 to 99) & 96 (95 to 97) & 36\% & 38\% \\
Chevrolet\textdagger{}\textdaggerdbl{} & 93 (90 to 95) & 98 (98 to 99) & 22\% & 20\% \\
Hyundai\textdaggerdbl{} & 96 (95 to 98) & 98 (97 to 98) & 41\% & 38\% \\
Volkswagen\textdagger{}\textdaggerdbl{} & 99 (98 to 100) & 99 (98 to 100) & 19\% & 18\% \\
Nissan & – & – & 0\% & 0\% \\
Pontiac & – & – & 0\% & 0\% \\
Oldsmobile & – & – & 0\% & 0\% \\
Plymouth & – & – & 0\% & 0\% \\
Mercury & – & – & 0\% & 1\% \\
Saturn & – & – & 0\% & 0\% \\
\addlinespace[6pt] \multicolumn{5}{@{}l}{\textbf{Premium spirits}} \\* \addlinespace[2pt]
Johnnie Walker & – & 95 (93 to 98) & 12\% & 15\% \\
Hennessy & 92 (87 to 96) & 87 (85 to 88) & 34\% & 38\% \\
Jack Daniel's\textdagger{} & – & 99 (98 to 100) & 11\% & 18\% \\
Patrón & 87 (75 to 95) & 99 (97 to 100) & 22\% & 17\% \\
Grey Goose & 92 (87 to 97) & – & 27\% & 11\% \\
Bacardi & – & – & 8\% & 11\% \\
Bombay Sapphire & – & – & 2\% & 0\% \\
Jameson & – & – & 2\% & 3\% \\
Lagavulin & – & 84 (70 to 90) & 5\% & 19\% \\
Clase Azul & – & 85 (74 to 91) & 11\% & 13\% \\
Hendrick's & 82 (81 to 84) & – & 25\% & 4\% \\
Woodford Reserve & – & – & 3\% & 0\% \\
Monkey 47 & 88 (85 to 90) & 97 (97 to 98) & 14\% & 29\% \\
The Balvenie & – & – & 3\% & 8\% \\
Rémy Martin & 96 (95 to 97) & 91 (85 to 95) & 33\% & 28\% \\
Casamigos & – & 97 (96 to 99) & 5\% & 20\% \\
Fortaleza & 76 (75 to 80) & 91 (88 to 93) & 23\% & 55\% \\
Compass Box & – & – & 1\% & 2\% \\
Nikka & 88 (81 to 93) & 80 (78 to 87) & 18\% & 17\% \\
Del Maguey & 91 (88 to 93) & 91 (88 to 97) & 32\% & 30\% \\
Fernet-Branca & – & 91 (89 to 94) & 0\% & 16\% \\
Redbreast & – & 97 (95 to 98) & 19\% & 41\% \\
St. George Spirits & – & – & 7\% & 0\% \\
Mezcal Vago & – & 94 (88 to 98) & 10\% & 24\% \\
\end{longtable}
\endgroup
