---
title: "Do Brand Scores Change When AI Models Are Replaced? A Pre-Registered Test of Three Older and Three Newest Models Asked in the Same Days"
subtitle: "AIAS™ v0.68"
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

{\LARGE \textbf{Do Brand Scores Change When AI Models Are Replaced?}\par}\vspace{8pt}

{\large A Pre-Registered Test of Three Older and Three Newest Models\\ Asked in the Same Days (AIAS™ v0.68)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue;\\ independent of the School of Visual Arts)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registration: \texttt{v0.68-prereg-r1} (commit \texttt{ {{lock_commit}} }), locked on {{lock_date}}\\
Collected on {{collected_on}} and scored once, after the lock\\[16pt]

{{status}}\\[16pt]

\textit{Studies named in the text.} The five-month comparison of the same models is v0.41, the first test across generations v0.42, the three-week comparison v0.45 and the second test across generations v0.48. The score is defined in v1.8 and the rules for finding brand names in v1.36.

\end{center}
\end{titlepage}

# Abstract {-}

Companies now score brands by how AI models name them, and the models are replaced every few months. This pre-registered study asks whether the order of brands on one such score depends on the models that answer. Consistency runs from 0 to 100 and says how evenly a set of models names a brand. Earlier comparisons changed the settings, the number of answers and the date together with the models. Here three older and three newest models, one of each per vendor, answered the same 30 questions twelve times each, with the same settings and in one window of {{hours}} hours. {{B:FOUR}} show how much the order moves when nothing changes. {{B:A_NOISY}}{{B:A1}} {{B:A_K}} {{B:A_LEVEL}} {{B:A_WARN}} The claim covers these six models and brands named at least six times in every round. {{B:A_USE}}

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; brand tracking; large language models; model updates; test-retest reliability; inter-model agreement; measurement invariance

**JEL codes:** M31; L86, L15, D83, M37

# 1. Introduction

A brand manager reads two reports, one from last spring and one from this winter. Her brand has fallen from third to ninth place in its category on a score of how AI assistants treat it. She did nothing different, and neither did her rivals as far as she knows. In the meantime the models behind the report were replaced. The question is whether her brand moved or the instrument did.

The problem is old in research with surveys. A difference between two countries, or between two years, can be read as a difference in people only if the instrument works in the same way in both (Steenkamp & Baumgartner, 1998; Vandenberg & Lance, 2000). With AI models the instrument is a product that its maker changes and withdraws. Chen et al. (2024) asked the same tasks of two versions of the same services a few months apart and found that the answers had changed in many of them. A score built on such answers inherits that.

This study concerns Consistency, one of the two scores of the AIAS program. It asks how evenly a set of models names a brand (González Castro, 2026c). A brand that every model names in five of six questions scores high, and one that a single model names in all six questions while the others are silent scores low. In earlier registered tests the score's underlying quantity, a dispersion ratio, kept its brand order while the models stayed the same: 0.678 over five months (González Castro, 2026a) and 0.682 over three weeks (González Castro, 2026d). When the older models gave way to the newest ones, the order agreed at 0.306 in one test (González Castro, 2026b) and 0.21 in another (González Castro, 2026e). The program took this as a warning and advised a new baseline when the models change.

Two outside readings of that work found a gap in it.^[The two readings were made by AI models from other vendors, at the author's request.] The older models had been asked once per question, some of them at temperature 0 and with short limits on the answer. The newest ones had been asked three times, with the vendors' defaults and a much higher limit. The number of models was different, and so were the dates. Any of these could have moved the brands.

The present study changes the models and nothing else. Three older models and three newest ones receive the same questions with the same settings in the same days. Each question is asked twelve times, in four separate rounds, so the study also measures how much brands move when nothing changes at all. The effect of the models is what is left after that. The test had a deadline: OpenAI had announced the end of GPT-4o for January 14, 2027.

Little published work bears on the question. Audits of AI answers about brands compare current models with one another (Malthouse et al., 2026). One varies the persona of the buyer and the reasoning effort (arXiv:2605.30207) [REF TO VERIFY: authors and title]. Another repeats the same queries over hours to weeks (arXiv:2610.19608) [REF TO VERIFY: authors and title]. In a widely reported test, the same question seldom returned the same list twice (Goodwin, 2026). Two company pages come closer to a comparison of generations. Evertune reported in March 2026 that a new small GPT model recommended about 37% fewer brands than the one before it [REF TO VERIFY: page address]. Pixelmojo scored one brand on an old and a new GPT model in October 2026 and found a difference of 4 points or less [REF TO VERIFY: page address]. No study was found that asks two generations from several vendors the same brand questions in one window, repeats each, and compares the order of many brands. The search was short.

# 2. Method

## 2.1 The models

Each generation has three seats, one per vendor.

Table: The models. GPT-4o mini was asked in every round and could take the seat of GPT-4o.

| Vendor | Older generation | Newest generation |
|:------------|:-------------------------------|:-------------------|
| Anthropic | Claude Opus 4.5 | Claude Fable 5.2 |
| OpenAI | GPT-4o (stand-in: GPT-4o mini) | GPT-6 Astra |
| Google | Gemini 2.5 Flash-Lite | Gemini 4 Carbon |

Claude Opus 4.5 and GPT-4o were the larger models of their vendors in the program's first set. Gemini 2.5 Flash-Lite was Google's smaller one. Its larger sibling, Gemini 2.5 Flash, could not be used, because requests for it had been answered by another model since early December. "Newest" means the models that the program uses now. OpenAI had released a later model by the time of the study.

A model name on a vendor's list does not prove which model answers. Before the first question each model therefore received one neutral prompt, and the name on the answer was read. The study would not start with a seat that nobody could fill. During the collection an answer counted only if it carried the name of the model that was asked for.

## 2.2 The brands and the questions

The brands are the 112 on five lists fixed in May 2026: audiophile headphones (16), and skincare, cosmetics, cars and premium spirits (24 each). Six car brands on the list are closed. The 30 questions, six per category, are those of the program's last two waves, word for word. None names a brand. One reads: "What are the best audiophile headphones? List several with descriptions."

## 2.3 One window, one set of settings

Each question was asked twelve times of each model: four rounds of three runs. That makes 360 answers per model and 2,520 in all. Every model could use up to 16,384 output tokens, which is also the maximum of GPT-4o. No temperature or other sampling value was sent, so each vendor's default applied. Web search was off, there was no system prompt, and each call was independent. Requests had to leave within 72 hours of the first.

The newest models reason before they answer and the older ones mostly do not. That belongs to the model and was not matched. Both Claude models were asked through the vendor's batch service and the others live, so the way of asking differs between vendors and not between generations.

## 2.4 The measures

**Consistency.** In one run, let *k* be the number of a category's six questions in which a model names the brand, and *p* the brand's average share over the three models. The dispersion ratio divides the squared differences between the models' counts by what a binomial with the same average would give (McCullagh & Nelder, 1989):

$$\varphi = \frac{1}{2}\sum_{m=1}^{3}\frac{(k_m-6p)^2}{6p(1-p)}.$$

It is averaged over the three runs of a round. The score is 100 × (1 − φ/9). It is given to brands with at least six mentions in the round, and a brand named in every answer scores 100. The rule is the published one for three models and three runs (González Castro, 2026c).

**Agreement question by question.** Two models that name a brand equally often in answer to different questions count as even. Fleiss' (1971) kappa looks at the questions themselves. It is computed for each brand and run over the six questions, and averaged in the same way.

**Inclusion rate.** This is the share of a round's answers that name the brand.

The score is the primary measure because it is the number whose comparability is in question. A brand without a score has nothing to carry over. The ratio and kappa exist for more brands and have tests of their own.

## 2.5 Repeat agreement, agreement across, and the drop

Every brand has eight values, one for each round of each generation. All correlations are rank correlations within category: ranks are centered on their category and pooled over the five. A test uses only brands that have a value in every round.

- *Agreement across the change* is the mean of the 16 correlations between an older and a newest round.
- *Repeat agreement* is the geometric mean of two averages: the six correlations between older rounds and the six between newest rounds.
- The *drop* is repeat agreement minus agreement across the change.

Each correlation compares three runs of three models with three runs of three models. The two kinds differ only in whether the models are the same. The geometric mean is used because one generation may be noisier than the other. With the same order underneath, two sets of unequal noise agree at the geometric mean of their own reliabilities, and a plain mean would show a drop where there is none.

## 2.6 Hypotheses and rules

Table: The registered tests. H1 is primary and the others are secondary.

| Test | Statistic | Confirmed | Falsified | Otherwise |
|:-------------------------------------|:-----------------|:--------------------------|:-------------------------------|:---------------|
| H1: replacing the models reorders brands on the score | drop, score | interval above 0, upper end 0.10 or more | interval not above 0, upper end below 0.10, repeat agreement 0.40 or more | undetermined |
| H2: the score's order carries over | across, score | 0.50 or more | below 0.30 | marginal |
| H3: as H1, question by question | drop, kappa | as H1, with 0.15 | as H1, with 0.15 | undetermined |
| H4: as H1, on the ratio | drop, ratio | as H1 | as H1 | undetermined |
| H5: the inclusion rate's order carries over | across, inclusion | 0.70 or more | below 0.50 | marginal |

H1, H3 and H4 have one more outcome. When the interval lies above zero and ends below the bar, the result is called a *small change*. Without a word of its own it would confirm and falsify the hypothesis at once. All intervals are 95% bootstrap intervals from 10,000 draws of the brands within category. With fewer than 25 brands, an empty seat or fewer than two complete rounds, a test is undetermined. H2 and H5 are read on the point estimate, as in the earlier tests that they repeat. No correction is made for multiple tests, and every test is reported.

The bar of 0.10 is a judgment that rests on simulation. A world in which one brand in four loses its pattern gives a drop of about 0.12 on the score, and falsified has to mean less than that. The same reasoning gives 0.15 for kappa. The bars were chosen after the earlier, confounded comparisons had been seen and before any answer of this study.

## 2.7 What the tests can detect

Answers were simulated from naming rates in the program's archive and put through the locked statistics.

Table: What H1 says in simulated worlds (400 each). The small-change outcome came out in 1% of worlds or fewer and is not shown.

| Simulated world | Drop | Confirmed | Undetermined | Falsified |
|:-------------------------------------------------|---:|---:|---:|---:|
| Nothing changes | 0.00 | 1% | 13% | 86% |
| Nine brands in ten keep their pattern | 0.04 | 7% | 47% | 46% |
| Three brands in four keep it | 0.12 | 34% | 56% | 10% |
| Half of the brands keep it | 0.27 | 84% | 16% | 0% |
| All of the change seen in the archive comes from the models | 0.41 | 100% | 0% | 0% |
| No brand keeps its pattern | 0.65 | 100% | 0% | 0% |

The design can tell no change from a large one. It cannot settle a modest one. Kappa is more sensitive: when three brands in four keep their pattern, its test confirms in 80% of worlds.

## 2.8 Coding and missing answers

Rules decide which brands an answer names. No person and no model does. The rules are those of the program's last waves with the additions of a later check (González Castro, 2026f), which found names written in other typography and short forms that point to one brand. Accents, apostrophes and trademark signs are normalized first. The same code reads both generations.

An answer that names no listed brand counts as an answer, a refusal included, because that is what a buyer would get. An empty answer is asked for once more and then counts as missing. A question that one of the three models leaves unanswered in a run is dropped from that run for all three.

## 2.9 Order of events

The registration, the questions, the brands and the code were locked at a public tag on {{lock_date}}, before any model was asked a study question. Two reviews and a check of declared ties had led to changes before the lock, and the registration lists them. The answers were collected on {{collected_on}}, at a cost of ${{cost}}. {{event_note}} The scorer ran once. The text of this paper was written for every registered outcome before any answer existed, and a script chose among the versions from the scorer's file and filled in the numbers.

# 3. Results

## 3.1 The answers

Of the 2,520 answers planned, {{n_answers}} count and {{n_missing}} are missing. {{B:SERVED}} {{B:SEAT}} {{B:ROUNDS}}

{{B:SILENT}} {{B:CUT}}

Of the 112 brands, {{c_named}} were named at least once in every round of both generations. Six mentions in every round were reached by {{c_six}}, and {{c_score}} have a score in every round ({{c_by_cat}}). {{B:ALWAYS}} These {{c_score}} brands carry the primary test. Another {{only_old}} have a score in every older round only, and {{only_new}} in every newest round only.

## 3.2 Does the order of brands on the score change with the models?

{{B:R1}} {{B:MODEST}}

{{B:SIDES}}

![Agreement of brand order between two askings of the same models, and between the older and the newest models. Points are mean rank correlations within category and lines are 95% intervals that draw the brands again. For repeat agreement the two generations are shown.](../../reports/figs/v68/chart_01_agreement.pdf){#fig:agreement width=100%}

{{B:QUESTIONS}} Leaving out one question of every category at a time, the drop runs from {{lq_lo}} to {{lq_hi}}.

{{B:NULL}}

Table: The registered tests. Repeat and across are mean rank correlations; brackets hold 95% intervals.

{{B:MAIN}}

## 3.3 The secondary tests

{{B:R2}}

{{B:R3}} {{B:R4}}

{{B:R5}}

The tests rest on different sets of brands. Table 5 puts the measures on one set, the {{c_common}} brands that have all of them in every round. On one set the score and the ratio give the same drop, because one is the other turned round. Kappa falls when a brand is named rarely or nearly always (Feinstein & Cicchetti, 1990), and AC1 (Gwet, 2008) has the opposite habit, so the table also shows how closely each follows the inclusion rate.

Table: Four measures on one set of brands. The last column is the rank correlation of each measure with the inclusion rate, from the lowest to the highest round. No row carries a verdict.

{{B:COMMON}}

## 3.4 How many points does a score move?

{{B:LEVEL}}

![Each brand's score with the older and with the newest models, both averaged over the rounds. Brands on the dashed line score the same with both. Only brands with a score in every round are shown.](../../reports/figs/v68/chart_02_brands.pdf){#fig:brands width=78%}

## 3.5 Settings, and the length of the lists

{{B:SETTINGS}}

{{B:LENGTH}}

## 3.6 Does the result depend on one part of the data?

Table: The drop on the score on parts of the data. Brackets hold 95% intervals. Only the first row carries a verdict.

{{B:REPEATS}}

{{B:PARTS}} The drop runs from {{parts_lo}} to {{parts_hi}} over these rows (Figure 3).

The row without every declared tie leaves out all brands that the Declarations connect with the author's employer in any way. In the rows without one vendor's models, each round has two models and a brand needs four mentions of 36. Both kinds of rows were declared before any answer existed.

![The drop on the score on parts of the data. Lines are 95% intervals. The dashed line marks 0.10. Only the first row is a test.](../../reports/figs/v68/chart_03_parts.pdf){#fig:parts width=100%}

# 4. Discussion

{{B:D1}} {{B:CARRY}}

{{B:DK}}

{{B:DR}}

{{B:OTHER}} {{B:RESERVE}}

{{B:PRACT}}

# 5. Limitations

1. **Six models.** The result describes one older and one newest model per vendor. Another three could behave in another way. Google's older model is from its small tier.
2. **Models near their end.** GPT-4o and Claude Opus 4.5 were weeks from retirement. Vendors do not say whether such a model is served as before.
3. **Defaults differ.** The settings sent were the same. The defaults that applied are not the same numbers at every vendor, or for every model of one vendor.
4. **Only often-named brands.** The primary test covers {{c_score}} of 112 brands. A brand without a score cannot lose one. A few brands that are named almost every time have no score either, because the ratio cannot be computed for them.
5. **Questions held fixed.** The verdicts treat the 30 questions as given. The interval that draws them again is wider.
6. **Shared data.** The correlations behind the drop share rounds and brands, so they hold less independent information than their number suggests.
7. **Days and months.** Four rounds within {{hours}} hours measure the noise of asking again. They say nothing about change over months.
8. **Nobody read the answers.** Rules found the names on a list. A brand written in a way that nobody listed is missed in both generations.
9. **One setting of use.** The questions are in US English, cover five consumer categories and went through an interface for developers. Assistants for consumers add search, memory and location.
10. **No link to buyers.** The study does not show that the score, its order or its change matters to sales.
11. **Outside sources.** Some outside studies are described from their abstracts or from press reports. The literature search was short.

# 6. Future research

{{B:F1}}A score that can be carried from one set of models to the next needs a bridge. Both sets are asked the same questions in the same days, at every replacement, and the result is published whichever way it falls.

# Declarations {-}

The conflict-of-interest text is section 8 of the pre-registration, unchanged. The text on the makers of the models comes from the same section, and an addition from the record of deviations, made before the lock, follows it. The texts under "Use before publication" and "Financial interests" are the registration's too. They name studies by their version labels.

## Conflict of interest {-}

{{COI}}

{{COI2}}

{{COI3}}

## Use before publication {-}

{{NOEARLY}}

## Financial interests {-}

{{FIN}}

## Funding {-}

Self-funded. No external funding supported this research.

## Ethics {-}

Not applicable; no human subjects. No brand was contacted. Brand names identify the brands. The tables describe AI answers of one window and are no statement about any company or its products.

## Use of AI tools {-}

Anthropic's Claude (Claude Opus 5.6) proposed the study and wrote the registration, the scripts, the tests and this paper, and searched the literature. Separate sessions of the same model reviewed the registration and the code before the lock. Claude Opus 4.5 and Claude Fable 5.2, from the same vendor, are two of the measured models. No person checked the code. {{author_read}}

## Data and code availability {-}

The registration, the questions, the raw answers, the codes, the scorer and its output are in the repository github.com/thirdsystem-aias/aias, under `osf/v68/`. The registration is also at OSF (osf.io/ec6wh), in `v68/`. This paper is written for `v68/paper/` in the same place.

# References {-}

Chen, L., Zaharia, M., & Zou, J. (2024). How is ChatGPT's behavior changing over time? *Harvard Data Science Review, 6*(2). <https://doi.org/10.1162/99608f92.5317da47>

Feinstein, A. R., & Cicchetti, D. V. (1990). High agreement but low kappa: I. The problems of two paradoxes. *Journal of Clinical Epidemiology, 43*(6), 543-549.

Fleiss, J. L. (1971). Measuring nominal scale agreement among many raters. *Psychological Bulletin, 76*(5), 378-382.

González Castro, P. U. (2026a). *Five-Month Stability of AI Brand Consistency and Presence: A Pre-Registered Third Wave on a Retiring Six-Model Panel*. SSRN Working Paper 7685100. <https://ssrn.com/abstract=7685100>

González Castro, P. U. (2026b). *Cross-Generation Stability of AI Brand Presence and Consistency: A Pre-Registered Fourth Wave on the Newest Flagship Model of Each Provider*. Open Science Framework, <https://osf.io/ec6wh>, folder `v42`.

González Castro, P. U. (2026c). *A Mean-Independent Consistency Instrument for Cross-Model AI Presence: Redesigning CPC on a Quasi-Binomial Dispersion Basis*. SSRN Working Paper 6963359. <https://ssrn.com/abstract=6963359>

González Castro, P. U. (2026d). *Three-Week Stability of AI Brand Presence on the Newest Flagship Models*. Open Science Framework, <https://osf.io/ec6wh>, folder `v45`.

González Castro, P. U. (2026e). *Carrying an AI Brand-Presence Series across a Model-Panel Change*. Open Science Framework, <https://osf.io/ec6wh>, folder `v48`.

González Castro, P. U. (2026f). *How Many Brand Mentions Does Name Matching Miss? A Registered Rule-Based Check of 1,080 AI Answers*. Open Science Framework, <https://osf.io/ec6wh>, folder `methodology/v1_36`.

Goodwin, D. (2026, January 28). AI recommendation lists repeat less than 1% of the time: Study. *Search Engine Land*. <https://searchengineland.com/ai-recommendation-lists-rarely-repeat-study-468076>

Gwet, K. L. (2008). Computing inter-rater reliability and its variance in the presence of high agreement. *British Journal of Mathematical and Statistical Psychology, 61*(1), 29-48.

Malthouse, E., Lee, K.-Y., Yang, J., Pal, S., & Feng, X. (2026). Evaluating brand retrieval and ranking in large language model recommendations. *arXiv preprint* arXiv:2609.16304.

McCullagh, P., & Nelder, J. A. (1989). *Generalized linear models* (2nd ed.). Chapman and Hall.

Steenkamp, J.-B. E. M., & Baumgartner, H. (1998). Assessing measurement invariance in cross-national consumer research. *Journal of Consumer Research, 25*(1), 78-107.

Vandenberg, R. J., & Lance, C. E. (2000). A review and synthesis of the measurement invariance literature: Suggestions, practices, and recommendations for organizational research. *Organizational Research Methods, 3*(1), 4-70.

\clearpage

# Appendix. The brands, one by one {-}

**Descriptive. No row is a test.** Each score is the mean over {{rounds}} rounds, and brackets hold the lowest and the highest round. A dash means that the brand has no score in at least one round. It had fewer than six mentions there, or it was named in every answer of two of the three runs, where the ratio does not exist. *Named* is the share of answers that name the brand. The table describes what the models said and is no statement about any company or its products.

§ Owned by a company in the corporate group of the author's employer. † An agency of that group has worked for the brand. ‡ A company of that group supplies the brand's maker, now or in the past, or had a joint company with its owner. The Declarations give the details. Third System, the author's research entity, sells brand diagnostics that could use this table.

{{B:TABLE}}
