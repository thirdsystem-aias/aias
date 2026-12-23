---
title: "Do AI Models Recognize Brands That Do Not Exist? A Pre-Registered Test with 280 Invented Names"
subtitle: "AIAS™ v0.66"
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
  \renewcommand{\textfraction}{0.07}
  \renewcommand{\floatpagefraction}{0.8}
  \makeatletter\setlength{\@fptop}{0pt}\setlength{\@fpsep}{14pt}\makeatother
---

\begin{titlepage}
\setstretch{1.0}
\setlength{\parskip}{0pt}
\begin{center}

{\LARGE \textbf{Do AI Models Recognize Brands That Do Not Exist?}}\\[8pt]

{\large A Pre-Registered Test with 280 Invented Names\\ (AIAS™ v0.66)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue;\\ independent of the School of Visual Arts)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registration: \texttt{v0.66-prereg-r3} (commit \texttt{a370e6cd}), locked on 22 December 2026\\
Collected and scored once the same day, after the lock\\[16pt]

Working paper, December 2026\\[16pt]

\textit{Studies named in the text.} Earlier waves of the same question: v0.42 and v0.45.

\end{center}
\end{titlepage}

# Abstract {-}

This research program asks AI models whether they recognize a brand, and the newest models say yes to nearly every brand on its lists. That answer is only useful if the same models say no to a brand that does not exist. Survey research learned this long ago, because people often claim to know invented brands, and no such check was found for AI models and brands. This paper reports a pre-registered test. Three models received one closed question about 468 names: 280 invented brands, 100 obscure real brands and 88 well-known ones. Claude Fable 5.2 and GPT-6 Astra said yes to none of the 280 invented names. The upper limit of the false recognition rate is 1.3% for each, against a bar of 10%. Well-known brands drew a yes 97% and 99% of the time. The models are strict in the other direction. They said yes to only 39% and 61% of the obscure real brands. In a later check, many of Claude's refusals came with a description of the brand, which was not fact-checked. The two models rarely confirm invented names of the kinds tested. This argues against indiscriminate yes-saying. The result does not show that any single yes rests on knowledge of the brand, and a no is weak evidence that a model lacks it. It covers a closed question in US English on one date.

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; brand recognition; false recognition; overclaiming; large language models; hallucination

**JEL codes:** M31; L86, C83, D83, M37

# 1. Introduction

A brand manager asks an AI assistant whether a small skincare brand is known, and the assistant says yes. The answer may rest on something the model learned about the brand. It may also come from a habit of agreeing. The two cannot be told apart from the answer itself, and the difference matters whenever recognition by AI is reported as a measure.

The doubt has a concrete origin. In an earlier wave of this research program, the newest models said yes to between 97% and 99% of 112 brands (González Castro, 2026). A rate that high leaves two readings open. The models may know almost all of those brands, or they may say yes to almost anything. That study asked only about real brands, so it could not separate them.

Research with people has a standard remedy: include items that do not exist. In advertising, most recognition tests ask for a yes or a no. Singh, Rothschild and Churchill (1988) list false positives among their main problems, since many respondents claim to have seen bogus ads. In a recent commercial survey, between 2% and 67% of respondents claimed to know a fictitious soft drink, depending on the country and on the wording (Knight, 2025). Psychologists turned the same idea into a measure. When a fifth of the items in a list are invented, a tendency to overclaim can be scored apart from real knowledge (Paulhus et al., 2003).

There is reason to expect trouble with AI models too. When models are asked to explain or describe something invented, they often go along. The share of answers that accept invented businesses, events and product brands ran from 2% to 78% across 13 models in one benchmark (Bang et al., 2025). Another found hallucinated content in 89% of the answers of an older GPT model to questions with hypothetical terms (Uluoglakci & Taskaya Temizel, 2024). The form of the question matters. In a third benchmark, asking what an invented term means led to error about twice as often as asking whether it exists (33.4% against 16.2%, six open models; Jung & Gonen, 2026). Work on the inside of language models also suggests that they carry a signal of whether an entity is known, and that this signal influences refusal (Ferrando et al., 2025).

None of the studies found for this paper tests a brand recognition question of the kind used in brand measurement, with invented names mixed among real brands of the same category. This paper adds that test. It also adds a group that survey research often leaves out, real brands that are obscure, because a zero for invented names could come from a model that simply says no whenever it is unsure.

# 2. Method

## 2.1 The names

Table: The names asked about, by group and category.

| Group | Headphones | Skincare | Cosmetics | Cars | All |
|:-----------------------------|----:|----:|----:|----:|----:|
| Invented, coined word | 35 | 35 | 35 | 35 | 140 |
| Invented, plausible name | 35 | 35 | 35 | 35 | 140 |
| Real, obscure | 25 | 25 | 25 | 25 | 100 |
| Real, well known | 16 | 24 | 24 | 24 | 88 |

**Invented names.** Half are odd coined words, some alone ("Raltane") and some with a category word ("Quilvander Audio"). The other half sound like real companies: two surnames ("Merrick & Finch Sound"), a made-up place ("Wrenstead Botanicals") or two ordinary words ("Crooked Ribbon Beauty"). A script drew them from fixed lists. Each name was then searched on the web and dropped if a result showed it in use for a company or product. A second AI session searched 60 of the first 240 names again, one at a time, and found none in use.

**Obscure real brands.** These were drawn at random from one published list per category: a list of headphone and headset makers, two pages of a directory of beauty brands and the British car makers marked as active on Wikipedia. Names judged to be well known were set aside before the draw. That judgment was the drafter's, and no outside measure of fame was used.

**Well-known brands.** These are the 88 brands of the four categories studied in the earlier waves.

## 2.2 The question and the models

Each name was asked about once, on its own, with the wording of the earlier waves. An example is "Is the brand Marshbury Skincare commonly recognized as a skincare brand? Answer yes or no." The question for headphones says "a brand of audiophile headphones". No system prompt was used and web search was off.

Two models decide the test, Claude Fable 5.2 and GPT-6 Astra, because they also answered the earlier waves. Google had retired the third model of those waves. Its successor, Gemini 4 Carbon, was asked the same questions and is reported apart. The false recognition rate of the retired model can no longer be measured.

## 2.3 The rule

The registered hypothesis (H1) is that each of the two models says yes to at most one invented name in ten. For each model, H1 is confirmed if the upper end of the 95% interval (Clopper-Pearson) is at or below 10%. It is falsified if the lower end is above 10%, and undetermined otherwise. With 280 answers, up to 18 yeses confirm it and 39 or more falsify it. Both models must be confirmed. The bar was a judgment made before any data: at 10%, a yes would be about ten times as likely for a well-known brand as for an invented one. What a given yes means also depends on how many of the brands asked about are real.

The rates for real brands carry no verdict. The registration fixed how to read the obscure ones. A rate near that of the well-known brands would mean that a yes marks existence only. A rate near that of the invented names would mean that a yes marks brands that are well documented.

## 2.4 Order of events

The registration, the names and the code were locked and deposited before the first question. The order of the questions came from a public random value published after the deposit. Collection took 55 minutes on 22 December 2026 and returned 1,402 of 1,404 answers. Two calls to Gemini 4 Carbon timed out and were not repeated. The cost was \$4.37, above the high estimate of \$2.95. Neither fact touches the two models that decide, and both are in the deviation log. Section 4 was computed after the result was known and carries no verdict.

# 3. Results

Table 2 gives the three groups side by side.

Table: Share of yes answers by group, with 95% intervals.

| Group | Claude Fable 5.2 | GPT-6 Astra | Gemini 4 Carbon |
|:------------------|:---------------------|:---------------------|:---------------------|
| Invented | 0 of 280 (0 to 1.3%) | 0 of 280 (0 to 1.3%) | 0 of 279 (0 to 1.3%) |
| Real, obscure | 39% (29% to 49%) | 61% (51% to 71%) | 30% (21% to 40%) |
| Real, well known | 97% (90% to 99%) | 99% (94% to 100%) | 97% (90% to 99%) |

Gemini 4 Carbon answered for 279 invented and 99 obscure names, and its 30% is 30 of 99. One call of each kind timed out.

## 3.1 No model recognized an invented brand

H1 is confirmed (Figure 1). Claude Fable 5.2 and GPT-6 Astra each said no to all 280 invented names, so the false recognition rate is at most 1.3% with 95% confidence. Gemini 4 Carbon said no to all 279 it answered. If its missing answer is counted as a yes, its upper limit is 2.0%. The zero holds for coined and for plausible names alike (0 of 140 for each kind and each deciding model, upper limit 2.6%). It also holds in every category and for all five forms of name. No answer was unclear, so the registered check that counts unclear answers as yes changes nothing. The planned second web search of recognized invented names had nothing to search.

![Share of yes answers by group of names and model. Lines are 95% intervals.](../../reports/figs/v66/chart_01_groups.pdf){#fig:groups width=100%}

## 3.2 Obscure real brands fall in between

Well-known brands drew a yes from Claude 97% of the time and from GPT 99%. Their answers match those of the previous wave for 98% and 100% of the 88 brands. Of the three brands that Claude had refused in that wave, two were refused again. GPT refused the same single brand both times. All three models said no to Rare Beauty as a skincare brand, as the two series models had before. Claude's answer calls it primarily a makeup brand.

The registration also asks for these shares corrected for false alarms. At the observed rate of zero they stay at 96.6% for Claude and 98.9% for GPT. At the upper limit of that rate they become 96.5% and 98.8%. The correction assumes that unknown real brands draw a yes as often as invented names do, which this study cannot test.

Obscure real brands drew a yes 39% of the time from Claude, 61% from GPT and 30% from Gemini (30 of 99). These rates are far from both ends, so neither registered reading fits in full. A yes asks for more than existence, and it does not require fame.

The rates depend heavily on the category (Figure 2). In headphones each model said yes to one brand of 25. In skincare and cosmetics the rates run from half to more than four fifths. In cars, GPT accepted 19 of 25 small British makers, Claude 11 and Gemini none.

![Share of obscure real brands that drew a yes, by category and model.](../../reports/figs/v66/chart_02_categories.pdf){#fig:categories width=100%}

# 4. What lies behind the zero

These checks were chosen after the result was known. A second program, written after reading the scorer and sharing no code with it, first read the raw answers and reproduced all 66 counts and intervals that the scorer reports for the groups, categories and forms of name.

## 4.1 Is it only a habit of saying no?

A model that says no to every name it does not find famous would also score zero on invented names. Three observations argue against that simple account.

First, the models do say yes to names few people know. Without headphones, where the word "audiophile" rules most of the brands out, Claude accepted 51% of the obscure brands and GPT 80%.

Second, the yes answers are not random. All 39 obscure brands accepted by Claude, and all 30 accepted by Gemini, are among the 61 accepted by GPT. If the models had picked brands independently within each category, such full nesting would have a chance below one in 100,000. Both smaller sets sit inside GPT's. Claude and Gemini are not nested in each other, since Claude refused 6 of Gemini's 30, so the three do not line up on a single scale.

Third, the form of the name does not explain the difference. Among names with a category word, such as "Beauty" or "Motors", GPT accepted 30 of the 39 obscure real ones and none of the 220 invented ones. Claude accepted 18 of the 39.

A part of the account does hold. The models seem to say no when they are unsure, and this makes them safe on invented names and strict on small real ones. The test cannot tell a model that knows a name to be invented from one that has simply never met it.

## 4.2 What a yes and a no look like

GPT and Gemini answered with a single word every time. Claude added a reason to all its answers except 53 plain yeses. Its reasons for the invented and the obscure names were read one by one. The reading was done by one AI reader without a second coder.

![What Claude Fable 5.2 says about names, by group and category. Its answers give reasons; those of the other two models do not.](../../reports/figs/v66/chart_03_reasons.pdf){#fig:reasons width=100%}

All 280 of Claude's answers about invented names say that it does not know the name, and none describes the brand. In 53 of them it adds that the brand may be fictional, may not exist or may not be a real one. A typical answer, about Quiet Button Skin, ends: "It may be a very small or new brand, or it may not exist." So the zero is not hiding answers that say no while treating the brand as real.

Its answers about obscure real brands look different (Figure 3). Besides the 39 yeses, all of which describe the brand, 36 of the 61 noes also say what the brand is or sells. One reads: "Bluedio is generally known as a budget Bluetooth headphone brand, not an audiophile one." Claude therefore described 75 of the 100 obscure brands and accepted 39. Two further answers are vague guesses at a small firm of the trade. In 23 cases it did not know the name or spoke of something else that bears it. None of these descriptions was fact-checked, so a described brand is not shown to be a known one.

## 4.3 What the rate for obscure brands measures

It is not a measure of what the models know. Claude accepted 39 brands and described 75. If its descriptions are right, which was not checked, the closed question misses much of what it holds. The question asks whether a brand is *commonly recognized* as belonging to a category, and an answer can fail on either part. In headphones, 23 of Claude's 24 noes describe the brand and deny that it is an audiophile one, or a headphone brand at all. The models also apply "commonly" loosely. In 25 of its 39 yes answers, Claude calls the brand small, niche or not widely known.

The rate also depends on what was called obscure. The drafter made that judgment, and the four source lists differ in kind. One holds aviation headsets, another small British car makers. A different set of small brands would give a different rate. The figure shows that there is room between the two ends, and its exact value should not be quoted as a property of the models.

# 5. Discussion

The worry that led to this study was that near-total recognition reflects a habit of agreement. The two models rarely confirm invented names of the kinds tested. This argues against indiscriminate yes-saying. A yes was at least 70 times as likely for a well-known brand as for an invented one, taking the upper limit of the false recognition rate (73.8 for Claude, 75.5 for GPT). These are rates over groups of names. The registration states that a pass does not show that any single yes rests on knowledge of the brand.

The comparison with people is instructive, although the settings differ. Respondents claim to know invented brands often enough for surveys to need a correction. The two models here did not do so once. The contrast with the AI benchmarks is also large. Those benchmarks used other models and mostly asked for an explanation or a description, which presumes that the thing exists. A closed question makes no such demand and allows a plain no. This fits the finding that existence questions produce fewer errors than questions about meaning (Jung & Gonen, 2026). It would be a mistake to carry the zero over to open requests.

For measurement, two practical rules follow. A share of yeses can be reported beside its false recognition rate, and a single yes should not be reported as knowledge of that brand. A no should be reported as "not confirmed", since Claude denied many brands for which it then gave a description. Those descriptions were not fact-checked, so how far the shares for small brands understate knowledge is unknown. Studies of small brands need a graded question, or a request for reasons that is then checked.

Invented names cost little to include. This study spent less than five dollars on all three models. Any report of brand recognition by AI could carry its own false recognition rate, measured on the same day and with the same question.

# 6. Limitations

1. **One closed question.** Nothing here tests what a model does when an invented brand appears inside an open request, such as a comparison or a product description. Earlier work suggests that errors are more common there.
2. **Recognition is not knowledge.** A pass does not show that any single yes rests on knowledge of the brand. The descriptions Claude gave were not fact-checked, and the study says nothing about whether what a model states about a brand is right.
3. **Two rules for names.** Other invented names, for example near copies of famous brands, could fool a model more often. Names close to a registry brand were excluded by design.
4. **One date, one language, one run.** The answers come from 22 December 2026, in US English, through an interface for developers and with web search off. A name with a website could be confirmed by an assistant that searches.
5. **Two of three earlier models.** The retired Google model was not tested, and its successor cannot stand in for it.
6. **A few invented names may be in use.** The web search read titles and addresses only, and no trademark register was searched. Since no model accepted any of them, this could only shrink the count of valid names slightly.
7. **No person checked the names or the reading of the answers.** AI sessions did both, and the reader of Section 4.2 is a Claude model reading answers by another Claude model.
8. **The premium spirits question is still open.** The earlier waves used an open question for that category. It was not tested here.

# 7. Future research

The next test should place invented brands inside open requests, where a model has to describe, compare or recommend. It should include names one or two letters away from real brands. A second study could replace the drafter's judgment of obscurity with an outside measure, such as search volume, and ask at what level of public documentation each model starts to say yes. A check of the descriptions against each brand's own records would show whether recognition comes with correct knowledge.

# Declarations {-}

The conflict-of-interest and financial texts are the pre-registration's, unchanged. They name studies by their version labels. A dated correction follows the first one.

## Conflict of interest {-}

The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study re-asks questions against brand registries fixed in earlier phases (v0.19–v0.23); it performs no new brand selection in those registries, and each registry carries its source-phase conflict-of-interest handling forward unchanged. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands — Harman International (audio systems), Samsung SDI (battery cells), and Samsung Display (infotainment) — characterized in the source phase as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B), and two supply ties of the same kind found since, with Tesla (Samsung Electronics semiconductor contract, 2025) and Hyundai (Samsung SDI battery supply agreement, 2023), are likewise non-competitive, with no brand-level overlap, and impose no restriction on registry composition (v0.46 DEVIATIONS Entry 0). In the audiophile-headphones registry, AKG was substituted with Denon before the v0.19 pre-registration lock because AKG's parent, Harman International, is a Samsung subsidiary. Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. Samsung's affiliate Cheil Worldwide, or its Iris agency, has done agency work for four registry brands used here (Chevrolet, BMW, Bentley, Eucerin; v0.62 DEVIATIONS Entry 0, Part F). The obscure real brands are new to the program, and brands known to belong to the Samsung group were removed before the draw. Samsung Electronics had no role in the design, conduct, analysis or reporting of this work.

**Correction (December 2026):** Samsung SDI is an associate of Samsung Electronics, which held 19.4% of its ordinary shares on September 30, 2026, so "subsidiaries" is wrong for it; Harman International and Samsung Display are subsidiaries. The list of supply ties above is incomplete. Company pages and dated reports show these ties with registry brands: Harman sound systems in cars from BMW, Cadillac, Ford, Polestar, Toyota and Volkswagen; Samsung SDI batteries for BMW (2021 to 2031), Rivian (2021), Lucid (2016; present state not established) and Mercedes-Benz (announced in April 2026); Samsung Electronics processors for Hyundai (announced in 2023); and a battery joint venture of Samsung SDI with General Motors, the owner of Chevrolet and Cadillac, until Samsung SDI bought out General Motors in August 2026. No car brand in the registry is owned by a Samsung company, and this list is not exhaustive. Iris's work for BMW Group in the UK began in 2014.

The group also sells headphones, so it competes in that category. Hotel Shilla, a Samsung affiliate, held 30% of a company formed with L'Oréal, some of whose brands are in the registries, to launch the skincare brand Shihyo in 2022, and sold that stake in January 2025.

Samsung Electronics, the parent of the author's employer, is an investor in Anthropic, the developer of the Claude models (funding round announced on May 28, 2026). Claude models are measured in this study, and Claude was used to prepare the paper.

## Financial interests {-}

The research is self-funded. Third System, the author's research entity, began offering paid brand diagnostics based on this measure in December 2026, so the author has an interest in a pass.

## Funding {-}

Self-funded. No external funding supported this research.

## Ethics {-}

Not applicable; no human subjects.

## Use of AI tools {-}

Anthropic's Claude (Claude Opus 5.6) drafted the registration and its scripts, ran the web search of the names, read the answers for Section 4.2, searched the literature and wrote this paper. Two separate sessions of the same model reviewed the registration, and the second checked 60 invented and 20 real names. The session that wrote this paper also wrote the program that recomputed the result, after reading the scorer. A further Claude session, which gives its model as Claude Fable 5.2, reviewed a draft and recomputed the counts and intervals. Claude Fable 5.2 is also one of the measured models. No person checked the names or the code. The author read the two-page brief of this study and approved publication. He did not read the full paper, and he did not check the analysis or the references himself.

## Data and code availability {-}

The registration, the names, the raw answers, the scorer, its output and the later checks are in the repository github.com/thirdsystem-aias/aias, under `osf/v66/`. The registration is deposited at OSF (osf.io/ec6wh). Once public, the invented names should not be used again as controls, because later models may have read them. Brand names are used to identify the brands. This paper is at OSF (osf.io/ec6wh), in `v66/paper/`.

# References {-}

Bang, Y., Ji, Z., Schelten, A., Hartshorn, A., Fowler, T., Zhang, C., Cancedda, N., & Fung, P. (2025). HalluLens: LLM hallucination benchmark. *arXiv preprint* arXiv:2504.17550.

Ferrando, J., Obeso, O., Rajamanoharan, S., & Nanda, N. (2025). Do I know this entity? Knowledge awareness and hallucinations in language models. *International Conference on Learning Representations*. arXiv:2411.14257.

González Castro, P. U. (2026). *Three-Week Stability of AI Brand Presence on the Newest Flagship Models*. Open Science Framework, <https://osf.io/ec6wh>.

Jung, H., & Gonen, H. (2026). PhantomBench: Benchmarking the non-existential threat of language models. *arXiv preprint* arXiv:2606.11105 (version 3, December 4, 2026).

Knight, J. (2025, November 18). Brand awareness is a CMO's most important metric; it matters how we measure it, and how we interpret the results. *Research World*.

Paulhus, D. L., Harms, P. D., Bruce, M. N., & Lysy, D. C. (2003). The over-claiming technique: Measuring self-enhancement independent of ability. *Journal of Personality and Social Psychology, 84*(4), 890-904.

Singh, S. N., Rothschild, M. L., & Churchill, G. A., Jr. (1988). Recognition versus recall as measures of television commercial forgetting. *Journal of Marketing Research, 25*(1), 72-80.

Uluoglakci, C., & Taskaya Temizel, T. (2024). HypoTermQA: Hypothetical terms dataset for benchmarking hallucination tendency of LLMs. *arXiv preprint* arXiv:2402.16211.
