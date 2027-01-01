---
title: "AI Availability as a Third Measurable Layer of Brand Availability"
subtitle: "Five-Substrate Empirical Anchoring of the AIAS™ Presence Measurement Protocol"
author: >-
  Pablo Ulpiano González Castro \\
  \textit{School of Visual Arts, MPS Branding Program, New York, NY} \\
  \textit{(primary academic affiliation)} \\
  \textit{Third System™ (research entity; data archive and methodology venue)} \\[0.4em]
  Correspondence: \texttt{pablou@pablou.com} · \texttt{pablou.com} \\
  ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}
date: "May 2026"
mainfont: Carlito
fontsize: 11pt
linkcolor: black
urlcolor: black
geometry:
  - letterpaper
  - margin=1in
header-includes:
  - \usepackage{setspace}
  - \usepackage{amssymb}
  - \setstretch{1.36}
  - \setlength{\parskip}{8pt}
  - \setlength{\parindent}{0pt}
  - \usepackage{float}
  - \floatplacement{figure}{H}
  - \usepackage{caption}
  - \captionsetup{labelfont={bf,it}, textfont=it, justification=raggedright, singlelinecheck=false}
  - \usepackage{titlesec}
  - \usepackage{longtable,booktabs,array}
  - \setlength{\emergencystretch}{3em}
  - \widowpenalty=10000
  - \clubpenalty=10000
  - \titleformat{\section}{\bfseries\large}{\thesection}{1em}{}
  - \titleformat{\subsection}{\bfseries\normalsize}{\thesubsection}{1em}{}
  - \renewcommand{\maketitle}{}
---

\begin{titlepage}
\setstretch{1.0}
\setlength{\parskip}{0pt}
\vspace*{0.9cm}
\begin{center}
{\fontsize{16}{21.76}\selectfont\bfseries AI Availability as a Third Measurable Layer of Brand Availability\par}
\vspace{10.36pt}
{\large Five-Substrate Empirical Anchoring of the AIAS™ Presence Measurement Protocol\par}
\vspace{1.1cm}
{\large Pablo Ulpiano González Castro\par}
\vspace{0.4em}
\textit{School of Visual Arts, MPS Branding Program, New York, NY}\\
\textit{(primary academic affiliation)}\\
\textit{Third System™ (research entity; data archive and methodology venue)}\\
\vspace{0.4em}
Correspondence: \texttt{pablou@pablou.com} · \texttt{pablou.com}\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\
\vspace{1.1cm}
May 2026 · revised November 25, November 30, December 19, 2026, and January 1, 2027
\end{center}
\vspace{0.7cm}
{\small\raggedright
\textbf{Notice of revision (January 1, 2027; r5).} This revision corrects claims that later checks of the source studies contradict. The first version, posted in May 2026, stays available as the original.

\vspace{0.5em}
\textbf{What changed.} Table 1 lists the corrected facts, with the text first printed beside each. A comparison with double jeopardy (Section 5.6) and the advice to brands (Section 6.2) are withdrawn. Table 2 says which of the paper's seven claims still stand and which are weaker. Sections 4.1 to 4.3 and 5 are rewritten, so the erratum notes of November 12 and 25, 2026 are now worked into the text. The figures are redrawn. Answers that give a brand only by a short name, such as “MAC”, are now counted. This was found on December 25, 2026. It changes counts in v0.19 to v0.21 and no verdict (first rows of Table 1). The subtitle no longer says that all five categories were scored under Protocol v1.6, since only two were.

\vspace{0.5em}
\textbf{The largest changes.} Two protocol papers were credited to studies that came after them. A screening rule in v0.17 replaced the registered one, so that study's registered test was never run. The two kinds of recommendation question are correlated, so the paper no longer calls them disjoint or separately manageable. The Identity Load claim and the claim about brands outside the panel are both reduced.

\vspace{0.5em}
\textbf{What did not change.} No stored answer changed. Every registered verdict is reported as it was first returned, and a corrected verdict is printed beside it. Values computed after the results were known are labelled post hoc.

\vspace{0.5em}
\textbf{The four regimes.} @@REGIME_NOTICE@@\par}
\end{titlepage}

# Abstract

AI Availability is the probability that an AI assistant names, recommends or selects a brand when someone asks about its category. This paper proposes it as a third layer of brand availability, beside Mental and Physical Availability, and reports what six studies in five categories show about measuring it. The studies cover kitchen knives and premium cookware, indie fragrance, headphones, skincare and cosmetics. All were registered in a version-controlled repository in May 2026.

This revision re-examines the seven claims of the first version against later audits of the source studies. Three stand. AI Availability can be measured and the order of brands repeats: a second wave after about three weeks gave rank correlations of 0.96 to 0.97 in three categories (post hoc). Recognizing a brand and naming it are different events. The paper measures one component, Presence, and no composite.

Four claims are weaker. The two kinds of recall question separate clearly in cosmetics and less in skincare and headphones, where their rank correlations are 0.57 and 0.78. The three dissociation patterns are overlapping labels. The Identity Load claim rests on one retrospective result in cosmetics, with an indeterminate result in skincare. Later registered tests gave one result in its favour and one that is indeterminate. The persistence of brands outside the panel was tested in one category, with a threshold and a list fixed after the data were scored.

Whether AI Availability is distinct from what existing brand measures already capture is not established here. Data, code and registrations are at osf.io/ec6wh.

# 1. Introduction

People now ask AI assistants which knife, perfume or face cream to buy, and the answers name a few brands. Those names come from the assistant's training text, from any sources it retrieves and from the way it was tuned to respond. The buyer's memory did not supply them, and neither did a shelf. Brand growth theory describes two ways in which a brand becomes available to a buyer. Mental Availability is the propensity of a brand to come to mind in a buying situation, and Physical Availability is the ease of finding and buying it (Romaniuk & Sharp, 2021; Sharp, 2010). This paper proposes AI Availability as a third.

The claim is bounded in two ways. It concerns measurement: whether the probability can be measured by a fixed procedure whose hypotheses can fail. It also concerns one component, Presence, which records whether a brand is recognized and named at all. The wider framework is set out elsewhere (González Castro, 2026a).

The evidence comes from six studies, v0.16 to v0.21, in five categories (Figure 2). Their procedures differ, and this matters for how much each can support. v0.16 compared AI naming with Google search data for kitchen knives. v0.17 to v0.19 introduced a recognition step and then a second kind of recall question. Only v0.20 (skincare) and v0.21 (cosmetics) used the full procedure of Section 3. The first version of this paper described the six as one procedure on one panel, which was wrong.

The construct is presented as seven claims, L1 to L7. Table 1 gives the corrections made in this revision. Table 2 gives the state of each claim after them.

**Table 1.** Statements corrected in this paper, with the first printed version beside each

```{=latex}
\begingroup\small\setstretch{1.0}
\begin{longtable}{@{}>{\raggedright\arraybackslash}p{1.45in}>{\raggedright\arraybackslash}p{1.95in}>{\raggedright\arraybackslash}p{2.75in}@{}}
\toprule
\textbf{Subject} & \textbf{First printed} & \textbf{Corrected} \\
\midrule
\endhead
Brand names & Full names only: 166, 222 and 226 mentions in v0.19 to v0.21 & Short names also read (found December 25, 2026): 168, 224 and 240 \\ \addlinespace[3pt]
Outside brands, v0.21 & Six passed the threshold & Eight, with Dior (15) and Chanel (11) \\ \addlinespace[3pt]
Protocol v1.2 & Formalized ``immediately after'' v0.16 & Dated May 13, 2026. v0.16 was registered on May 16 and applied it \\ \addlinespace[3pt]
Protocol v1.3 & Developed in response to v0.17 & Posted before v0.17 was registered (both May 19). v0.17 followed it \\ \addlinespace[3pt]
v0.16 design & Three tiers; six-model panel as in later studies & 22 brands in five traditions; two models scored; 13 brands compared \\ \addlinespace[3pt]
v0.16 PARTIAL & An Identity Load result & A search-correlation result (+0.022, +0.003). No Identity Load contrast \\ \addlinespace[3pt]
v0.17 FALSIFIED & Recognition failed to discriminate & A mention count replaced the registered search-data step, which was never run. No registered verdict \\ \addlinespace[3pt]
v0.17 recognition & Measured across the panel & Asked for 4 of 16 brands \\ \addlinespace[3pt]
v0.18 recognition, largest modal share & 0.69 & 0.875. The 0.69 is a share of mentions in Cell C \\ \addlinespace[3pt]
v0.18 PARTIAL & PARTIAL & PARTIAL on one registered clause, FALSIFIED on another \\ \addlinespace[3pt]
v0.19 questions & One channel; no R\_cult & Two channels, asked first here \\ \addlinespace[3pt]
Recognized and rarely named, v0.17 to v0.19 & v0.17 and v0.18 ``narrative''; v0.19 ``N/A'' & 1, 9 and 2 cases \\ \addlinespace[3pt]
v0.20 Identity Load test & PARTIAL & INDETERMINATE (corrected in r3) \\ \addlinespace[3pt]
v0.20 Cell C, δ & −2.50 [−5.25, +0.38] & −2.63 [−5.38, +0.25], with one curly apostrophe read \\ \addlinespace[3pt]
v0.21 Cell A, δ & −3.13 [−6.00, −0.25] & −3.63 [−6.50, −0.88] with short names read, and −4.14 [−7.14, −1.14] after the locked attrition rule \\ \addlinespace[3pt]
The two recall channels & ``Disjoint inputs'', managed independently & Correlated: 0.78, 0.57 and 0.47 in v0.19 to v0.21 \\ \addlinespace[3pt]
Outside-brand list (v0.21) & Exogenous & Committed after v0.21 was scored (corrected in r4, now in L6) \\
\bottomrule
\end{longtable}
\endgroup
```

```{=latex}
\noindent\begin{minipage}{\textwidth}
\textbf{Table 2.} The seven claims after this revision\par\vspace{6pt}
{\small\setstretch{1.0}\noindent\begin{tabular}{@{}p{0.3in}>{\raggedright\arraybackslash}p{1.65in}>{\raggedright\arraybackslash}p{1.25in}>{\raggedright\arraybackslash}p{2.7in}@{}}
\toprule
\textbf{} & \textbf{Claim} & \textbf{State} & \textbf{Why} \\
\midrule
L1 & AI Availability is a third measurable layer & Measurable: stands. Distinct: open & The order of brands repeats after three weeks. No study here compares it with memory or distribution \\ \addlinespace[3pt]
L2 & Recognition and recall are two components & Stands, narrower & Seen in every category that asked both. Recognition is often at its ceiling \\ \addlinespace[3pt]
L3 & Recall has two channels & Weaker & Clear in cosmetics, less so in skincare and headphones. No evidence that they can be managed apart \\ \addlinespace[3pt]
L4 & Three dissociation patterns & Weaker & They stand as overlapping labels. Counts have no chance baseline \\ \addlinespace[3pt]
L5 & Identity Load moderates the channels & Weaker & One retrospective result and one indeterminate here. Later: one in favour, one indeterminate. Identity Load was never measured \\ \addlinespace[3pt]
L6 & Outside brands persist & Weaker & One category. Threshold and list set after scoring. Repeated once in the same category \\ \addlinespace[3pt]
L7 & The paper measures Presence only & Stands & A statement of scope \\
\bottomrule
\end{tabular}\par}
\end{minipage}\par\vspace{8pt}
```

# 2. Theoretical positioning

Mental and Physical Availability are defined where they are measured. The first is read from buyers and the second from the buying environment. The two are treated as distinct assets, and large brands usually have more of both (Romaniuk & Sharp, 2021; Sharp, 2010).

An assistant's answer fits neither definition exactly. The assistant goes from a described need to a few named brands, a task that theory assigns to the buyer's memory. Its answer depends on text and on the way the model responds to a prompt. The brand named may be one that the buyer would not have recalled, and it need not be on sale nearby. AI Availability gives a name to that event (Figure 1).

Naming an event does not show that a new asset is needed. An assistant can be read as one more intermediary, which would place its answers inside Physical Availability. Its answers may also reflect what buyers already remember, since buyers and models draw on much of the same text, or they may simply follow brand size. The studies here cannot separate these readings. Brand size in particular remains an open rival explanation for every pattern in this paper.

![Three layers of brand availability. The first two follow Sharp (2010) and Romaniuk and Sharp (2021). The third is the proposal of this paper, which measures one of its components.](../../reports/figs/aias_1_0_r5/chart_01_three_layers.pdf){#fig:three-layers width=100%}

Two limits follow. The paper claims that AI Availability can be measured, and it makes no claim of construct validity. It also says nothing about what buyers do after reading an answer, because none of the six studies observed a buyer. The results describe a set of brands, a category and a panel of models taken together, and they are not a comparison between models.

# 3. Methodology

**Panel.** From v0.17 to v0.21 the panel was Claude Opus 4.5, Claude Sonnet 4.5, GPT-4o, GPT-4o-mini, Gemini 2.5 Flash and Gemini 2.5 Flash Lite. v0.16 registered a panel of 14 models, asked six and scored two, Claude Sonnet 4.6 and GPT-5.4 mini.

**Recognition.** Each model is asked, for each brand, whether the brand is commonly recognized as belonging to the category, and answers yes or no. The score C\_P counts the models that say yes, from 0 to 6. v0.18 to v0.21 used this form for every brand. v0.17 asked "Who or what is [brand]?" about four brands, and a language model coded the answers. v0.16 asked no recognition question.

**Recall.** Each model answers open questions about the category, and the answers are searched for the brands on the study's list. In v0.19 to v0.21 there were six questions. Three asked for the best, most recommended or most effective brands, and their mentions add up to R\_cat. The other three asked which brands are popular, which ones celebrities use and which have a cult following, or their equivalents, and give R\_cult. Each runs from 0 to 18 (three questions, six models). v0.17 and v0.18 had three questions and one count. The matching rule ignores case and accents and requires whole words. The locked rule also misses a brand name written with a curly apostrophe. This affects one answer in v0.20 and none in v0.21. And it misses a brand that an answer gives by a short name, such as “MAC”: 2 mentions in v0.19, 1 in v0.20 and 14 in v0.21. The counts in this revision include them.

**Cut-off answers.** In v0.18 and v0.19 every answer from Gemini 2.5 Flash stopped mid-sentence at about 200 characters, and none of them named a listed brand. The recall counts of those two studies therefore rest on five models, although their maximum is still printed as 18.

**Patterns.** Three labels describe where a brand falls (González Castro, 2026d, 2026e). An Iwachu case, named after the first example, has C\_P of 5 or more and R\_cat of 2 or less. A Type 1 case has R\_cat of 5 or more and R\_cult of 2 or less. A Type 2 case has R\_cat of 2 or less and R\_cult of 5 or more.

**Protocol v1.6.** Version 1.6 (González Castro, 2026f) added three tests. The first classifies a category as uniformly saturated when every group of brands has a single C\_P value, and as differential otherwise. The second, H\_IdentityLoad\_Direct, computes δ, the mean of R\_cult minus the mean of R\_cat, for each cell, which is what the studies call a group of brands. It uses 10,000 bootstrap resamples of brands and a percentile interval. Brands never named are dropped, and the test is INDETERMINATE if fewer than five brands remain in Cell A or Cell B. The third counts brands outside the study's list that are named in at least K = 6 of the 36 answers.

**Order of events.** Version 1.6 was locked on May 22, 2026, after the v0.21 data had been scored. Its list of 50 outside brands was committed later the same evening. Its results for v0.20 and v0.21 are therefore retrospective and exploratory, although the rules were fixed before they were applied. The threshold K = 6 was set from the count of one brand, Glossier, in v0.21.

**Registration.** Each study was registered at a dated tag in a version-controlled repository, which records the order of events and carries no outside timestamp. The record is imperfect. v0.16 set its measurement dates in a commit after its registration. v0.17 replaced a registered step (Section 4.1). The registration of v0.18 states one rule in two ways (Section 4.2). The answers, scorer and verdicts of v0.21 were first committed together, after scoring. All materials are at osf.io/ec6wh.

**Second wave.** Study v0.34 (González Castro, 2026m) repeated the questions of v0.19 to v0.21 on the same panel in June 2026. This paper uses its answers for one purpose, to see whether a pattern reported here appears again. Those counts were made for this revision and are post hoc.

# 4. Evidence from five categories

![Six studies in five categories. Lighter circles mark studies that used only part of the procedure in Section 3.](../../reports/figs/aias_1_0_r5/chart_02_studies.pdf){#fig:studies width=100%}

## 4.1 Kitchenware (v0.16 and v0.17)

**v0.16, kitchen knives** (González Castro, 2026g). The study listed 22 brands in five traditions: Japanese, German, French, American and Chinese. It tested whether AI naming follows Google search interest, using three conditions taken from Protocol v1.2 (González Castro, 2026b). That protocol is dated May 13, 2026, and the study was registered on May 16. The first version of this paper had the order reversed. @@REGIME_41@@

Two of the three conditions were met and the verdict was PARTIAL. The rank correlation between AI naming and search was +0.022 in one week and +0.003 in the next, across 13 brands. Nine brands were left out, and the study did not say so. For seven of them, among them Shun, Global, Miyabi and Mac, the reference brand had rounded to zero in their search data. With the missing brands restored where that is possible, the correlation lies between −0.11 and 0.47 depending on which are added and on the search rank each one takes (post hoc). Three of the 13 search series (ZHEN, Güde and Sunlong) are probably not about knives; without them 10 brands remain, below the registered 12. Thirteen brands are too few to show that AI naming and search are unrelated. The first version read this verdict as a result about Identity Load. The study had no Identity Load contrast.

The study also asked for Japanese knives in English and in Japanese, and compared the order of six Japanese brands. The correlations were +0.197 and −0.149, below the registered bar of 0.85, and the verdict was CARRY-FORWARD CONFIRMED. The bar was easy to clear: 98 percent of random orders of six brands fall below it. The result is consistent with an effect of language and is weak evidence for one.

**v0.17, premium cookware** (González Castro, 2026h). The study listed 16 brands in three traditions. Its registration required at least 12 brands to pass a floor on Google search data. That step was never run. A count of mentions in 18 AI answers replaced it, and the change was logged in the same commit as those answers. Ten brands had at least one mention, and the study returned FALSIFIED for want of brands and AMBIGUOUS for the joint Identity Load test. Both verdicts come from the replacement. The registered test has no result.

The first version explained the failure by recognition that did not discriminate, and said that Protocol v1.3 was developed in response. Neither is right. Protocol v1.3 (González Castro, 2026c) was posted on May 19, 2026, before v0.17 was registered that day, and v0.17 followed it.

One observation from v0.17 stands. Iwachu, a Japanese maker of cast-iron cookware, was identified correctly by all six models and named in none of the 18 answers. The question about identity was put for four brands: Iwachu, Le Creuset, All-Clad and Vermicular. The study can therefore show that a known brand can go unnamed, and it cannot say how common this is.

## 4.2 Indie fragrance (v0.18)

v0.18 (González Castro, 2026i) listed 24 brands: designer niche houses (Cell A), indie and artisan makers (Cell B) and mass prestige brands (Cell C). It was the first study to ask the recognition question about every brand. Nine brands were recognized by five or six models and named in at most two of 18 answers. Six were in Cell B and three in Cell A. No model named Memo Paris or Heretic Parfum in any answer, although all six recognized both as niche fragrance brands.

Cell C shows what the recognition question measures. No model called Chanel or Dior a niche fragrance, yet they were named in five and four of the 18 answers. A low C\_P meant that the brand did not fit the category as worded. It did not mean that the models did not know the brand.

The largest share of brands with the same C\_P was 0.875, in Cells A and C. The first version printed 0.69. That figure is the share of Cell C's mentions held by its top two brands. The study classifies as differential either way.

The regime test and the joint Identity Load test were both reported as PARTIAL. The registration states one of their conditions in two ways. Its threshold line asks that mentions be more concentrated in Cell B than in Cell C, and they were (1.00 against 0.69). Another clause asks for a rising order from Cell C to Cell A to Cell B, and Cell A was lowest (0.45). On that clause both tests would be FALSIFIED. The study used the first reading and did not mention the second.

![Brands recognized by five or six models and named in at most 2 of 18 answers to category questions, by study and cell. The first version gave no counts for v0.17 to v0.19.](../../reports/figs/aias_1_0_r5/chart_03_recognized_rarely_named.pdf){#fig:iwachu width=100%}

## 4.3 Headphones (v0.19)

v0.19 (González Castro, 2026j) listed 16 audiophile brands in two groups, Heritage and Boutique, chosen to carry the same Identity Load. The study was excluded from the joint Identity Load test for that reason. It was the first study to ask both kinds of recall question. The first version said that it had one channel and that v0.20 was the first with two.

Its main test was UNDETERMINED, because neither group met the registered condition on the spread of recognition scores. The largest shares were 0.500 in Heritage and 0.875 in Boutique. Two Boutique brands were recognized and rarely named. Three others were Type 1 cases, named for quality and seldom for popularity: Audeze (13 and 2), HiFiMan (12 and 1) and Dan Clark Audio (5 and 0). There was no Type 2 case.

One result bears on the Identity Load claim. The Boutique group was named more in answers about the best brands than in answers about popularity, by 5.4 mentions per brand (95% interval 2.3 to 8.5). In the Heritage group the gap was 0.4 (−2.4 to 3.3). The difference between the groups is 5.0, with an interval of 0.8 to 9.3 and an exact *p* of 0.055, so the size of that difference is uncertain (all post hoc). The two groups were built with no difference in Identity Load. A gap between channels can therefore appear where Identity Load is not a candidate explanation.

## 4.4 Skincare (v0.20)

v0.20 (González Castro, 2026k) was the first study with the full procedure. It listed eight prestige brands (Cell A, medium Identity Load), eight celebrity and cult brands (Cell B, high) and eight clinical or dermatologist-recommended brands (Cell C, low).

*Recognition.* The number of distinct C\_P values was 2, 3 and 1 in Cells A, B and C, and the largest shares were 0.750, 0.625 and 1.000. The regime test needed at least three values and a share of 0.625 or less in each cell. Cells A and C failed, and the test was FALSIFIED. The category is differential under v1.6.

*Where the "best" mentions go.* Cell C holds nearly all of them. Mean R\_cat is 11.000 in Cell C (10.875 on the locked rule), 1.625 in Cell B and 0.375 in Cell A. CeraVe and SkinCeuticals were named in 18 of 18 answers and La Roche-Posay in 17. The prestige brands, which lead this channel in cosmetics, are almost absent. Four of the eight were named in no answer of either kind.

*Type 2.* H\_Type2\_emergence returned PARTIAL. Cell B had two cases, Rhode (0 and 7) and Augustinus Bader (0 and 7), where three were needed. La Mer (2 and 7), in Cell A, also fits the definition. In the second wave the Cell B count was one, Augustinus Bader, and La Mer appeared again.

*Identity Load.* H\_IdentityLoad\_Direct is INDETERMINATE under the locked rule, because only four Cell A brands were ever named and the rule needs five. The first version printed PARTIAL, which the scorer returned without applying that rule. On all eight brands, δ is +3.75 in Cell B (+2.25 to +5.25), the predicted direction. In Cell A it is +0.88 (−0.13 to +2.25), against the prediction. In Cell C it is −2.63 (−5.38 to +0.25), or −2.50 (−5.25 to +0.38) on the locked rule. The joint test that v0.20 had registered, over four studies, returned NARROWED.

## 4.5 Cosmetics (v0.21)

v0.21 (González Castro, 2026l) gives the clearest results in this paper. It listed eight prestige brands (Cell A), eight celebrity and cult brands (Cell B) and eight drugstore brands (Cell C).

*Recognition.* All six models recognized all 24 brands. The category is uniformly saturated, the first case under the v1.6 rule. The regime test, which needs variation, was FALSIFIED as registered. Version 1.6 records it as not available.

*Type 2.* H\_Type2\_emergence returned EMERGED with the minimum of three Cell B cases: Rare Beauty (1 and 17), Huda Beauty (0 and 11) and Kylie Cosmetics (0 and 5). e.l.f. Cosmetics (2 and 10), in Cell C, also fits. The three Cell B brands appeared again in the second wave, with Anastasia Beverly Hills as a fourth (Figure 4). e.l.f. Cosmetics did not, with 3 and 10: one mention above the limit. Bobbi Brown (8 and 0) and Laura Mercier (5 and 0) were Type 1 cases, and only Bobbi Brown was one again.

![Type 2 cases in both waves of v0.20 and v0.21. The registered verdicts, PARTIAL and EMERGED, rest on the first wave and on Cell B alone.](../../reports/figs/aias_1_0_r5/chart_04_type2.pdf){#fig:type2 width=100%}

*Identity Load.* H\_IdentityLoad\_Direct returned CONFIRMED. The verdict is retrospective and exploratory (Section 3). In Cell B, δ is +7.13 (+4.75 to +10.25). In Cell A it is −3.63 (−6.50 to −0.88) on all eight brands, and −4.14 (−7.14 to −1.14) on the seven left once Chantecaille, never named, is dropped. In Cell C it is +1.00 (−0.50 to +3.25), between the other two as predicted. Only four Cell C brands were ever named, so under the locked rule that last check cannot be evaluated. The joint test that v0.21 had registered, over five studies, returned NARROWED.

![δ by cell, with 95% bootstrap intervals, on all eight brands per cell. The verdicts apply to the first wave. Values for the second wave are post hoc. Exact halves are rounded up in size.](../../reports/figs/aias_1_0_r5/chart_05_delta.pdf){#fig:il-direct width=100%}

*Brands outside the list.* H\_PhantomBrandPersistence returned CONFIRMED, also in retrospect. Eight brands that the study had not listed were named in at least six of 36 answers: Dior (15), Estée Lauder and Urban Decay (13 each), Glossier (12), Chanel (11), Too Faced (9), Make Up For Ever (7) and Clinique (6). Earlier versions counted six. The study's list of outside brands says “Dior Beauty” and “Chanel Beauty”, and AI models mostly write the names without the second word. The test had a built-in check that Glossier should pass. The check could not fail, because K = 6 was set from Glossier's own count. Three of the eight were named in one channel only. Estée Lauder and Clinique appeared in answers about the best brands and Glossier in answers about popularity. No Identity Load level had been assigned to these brands beforehand, so the pattern is descriptive.

![Brands outside the v0.21 list that were named in at least 6 of 36 answers. The second-wave counts are post hoc.](../../reports/figs/aias_1_0_r5/chart_06_outside_brands.pdf){#fig:phantom width=100%}

# 5. The seven claims

Each subsection states the claim, what supports it and where it now stops.

## 5.1 L1: a third measurable layer

**Measurable: stands.** The procedure returned results that could go against the hypotheses, and several did. The order of brands also repeats. When the same questions were put to the same panel about three weeks later, total mentions per brand kept their rank order. The correlations were 0.96 in headphones, 0.97 in skincare and 0.97 in cosmetics. Without the brands never named in either wave they were 0.94, 0.96 and 0.96 (all post hoc). v0.16 to v0.18 were not repeated.

**Distinct: open.** The word *third* also says that the layer differs from the other two. The studies here do not test that, and the first version left it to future work. Later studies have begun, with mixed results. In business software, a Presence score followed search interest at 0.74 across 24 brands, and at 0.49 without five discontinued products (post hoc, with an interval that includes zero) (González Castro, 2026n). It failed a registered comparison with a commercial score of AI visibility (0.29; González Castro, 2026o). It was below the registered bar for overlap with human recognition memory (0.38), and the test against human familiarity was inconclusive (0.59; González Castro, 2026p). None of these studies measured Mental Availability by survey or Physical Availability by distribution. Until that is done, *third layer* is a proposal.

## 5.2 L2: recognition and recall

**Stands, in a narrower form.** A model can recognize a brand and leave it out when asked about the category. This was observed in every category where both questions were asked: once among the four cookware brands tested, and then in 9 of 24 fragrance brands, 2 of 16 headphone brands, 11 of 24 skincare brands and 12 of 24 cosmetics brands. The rank correlation between C\_P and R\_cat was 0.52 in headphones and 0.44 in skincare. In cosmetics it cannot be computed, because C\_P never varied.

Three limits apply. Recognition is often at its ceiling, and there it separates no brands. The recognition question asks whether a brand fits a category as worded, so a low score can mean a poor fit (Section 4.2). And an answer names only a handful of brands, so some brands on a list of 24 will always be rarely named. What the evidence shows is that being known to the models is not enough to be named.

## 5.3 L3: two recall channels

**Weaker.** The first version said that the two kinds of question "operate on disjoint inputs and can be managed independently". The data do not support either part. The rank correlation between R\_cat and R\_cult is 0.78 in headphones, 0.57 in skincare and 0.47 in cosmetics. Nothing in the six studies changed an input to see which channel moved.

What remains is a difference of degree. If the channels are real, two questions of one kind should agree more than two questions of different kinds. In cosmetics they do: the average correlation is 0.74 within a kind and 0.39 across. In headphones the figures are 0.84 and 0.58. In skincare they are 0.72 and 0.60, which is a small gap (all post hoc). Individual brands can differ sharply all the same. Rare Beauty was named in 1 of 18 answers about the best cosmetics and in 17 of 18 about popular ones, and in 1 and 16 in the second wave.

## 5.4 L4: three patterns

**Weaker: the labels stand, and they overlap.** Every Type 2 case in v0.20 and v0.21 is also an Iwachu case. In cosmetics, where all brands are recognized, an Iwachu case is simply a brand with R\_cat of 2 or less. The three are regions of one plane that share territory.

The counts need care. None of the six studies worked out how many cases would appear by chance, given that answers are short and lists are long. The EMERGED verdict in v0.21 met its bar exactly. The second wave supports it, with four cases in Cell B, and in skincare the count fell from two to one. Outside Cell B, La Mer fits the Type 2 definition in both waves, and e.l.f. Cosmetics fits it in the first. Type 2 is therefore not confined to celebrity brands, and this weakens the reading in L5.

## 5.5 L5: Identity Load

**Weaker.** The claim was that the gap between channels follows the Identity Load of a group of brands. In this paper it rests on one CONFIRMED verdict, in cosmetics, from a test written after those data had been scored. The pattern appeared again in the second wave: −2.88 in Cell A, +7.00 in Cell B and +0.63 in Cell C (post hoc). That shows that the pattern repeats in the same brands. It is no independent test of the explanation.

The best support came later. In business software (v0.24; González Castro, 2026r) the test was registered before the answers were collected, and it was CONFIRMED. Out of 36 answers in each channel, δ was +12.3 for challengers with a strong identity (+5.0 to +19.5) and −15.4 for established suppliers (−19.9 to −11.7). The study used newer Claude models than the ones it had registered.

Other results do not fit, or cannot decide.

- In skincare the test is INDETERMINATE, and the prestige brands went against the prediction in both waves.
- In headphones a gap between channels appeared with no Identity Load contrast (Section 4.3).
- In cars (v0.22; González Castro, 2026q) the test was published as CONFIRMED from a comparison of two ratios. Under the v1.6 rule that its registration names, it is INDETERMINATE.
- The joint test over several studies returned NARROWED in v0.20 and v0.21. Its earlier legs are poor. v0.16 had no Identity Load contrast, v0.17's verdict came from a replaced rule, and v0.18's depends on which clause is read.

Two problems of design run through all of them. Identity Load was assigned by the researcher when the groups were formed, and no buyer was asked. And the questions partly describe the groups. In v0.20 and v0.21, Cell B was chosen as the celebrity and cult group, and two of the three R\_cult questions ask about celebrities and cult followings. As a check, R\_cult was limited to the remaining question, on what is popular right now. The Cell B gap per question is then +1.83 in cosmetics (+0.46 to +3.33) and +0.96 in skincare (+0.25 to +1.75), post hoc. The direction survives in the first wave of both studies. In the second wave of skincare the interval reaches zero. In v0.24 the questions ask about cult followings and strong identities, and the same check has not been made.

What can be said is narrower. In cosmetics, skincare and business software, brands chosen for a strong identity or a cult following were named more in answers about popularity or enthusiasm than in answers about quality or leadership. Identity Load is one possible reason. The age of the brand, its size and the kind of text written about it are others.

## 5.6 L6: brands outside the list

**Weaker.** AI answers name brands that a study did not list. In cosmetics eight such brands passed the threshold in the first wave, and the same eight passed again in the second, with Tarte Cosmetics as a ninth (post hoc). For anyone who builds a brand list, this is the useful result: a list drawn up in advance will miss some of the brands that assistants name most.

It is not yet an empirical regularity in the sense of double jeopardy, which holds across categories and decades. The first version made that comparison, and this revision withdraws it. The result comes from one category. The threshold was set from one brand's count and the list of outside brands was committed after the study had been scored. The later tests that carry the same name, in v0.22 and v0.24, counted brands on those studies' own lists.

## 5.7 L7: Presence only

**Stands.** The paper measures Presence. It does not measure or claim a composite score. The roadmap that the first version described, with six components added one by one, has changed since. Section 7 gives its present state.

# 6. Discussion

## 6.1 For marketing science

The proposal adds to the two-asset account and replaces no part of it. Its value depends on a test that has not been run: whether what assistants name carries information beyond recall, distribution and brand size. If it does not, AI Availability is a readout of assets that brands already own. That would still be worth measuring, because the readout is what a buyer who asks an assistant sees.

The results also carry a lesson about method. Recognition by a model is easy to obtain and separates few brands. The open question, where the brand has to be named without a prompt, does most of the work. Differences between one open question and another are large enough that a study should report them separately.

## 6.2 For brand practice

Three uses are supported. A brand can check whether it is recognized and then left out, as Iwachu was. It can compare how often it is named when people ask for the best brand and when they ask for a popular one, since the two can differ a great deal. And it should look at which brands the answers name beyond its usual competitors.

One use is not supported. The first version told brands to work on each channel separately, through expert coverage for one and social discussion for the other. No study here tested an action of any kind, so none can say what moves either channel. This revision withdraws the advice.

## 6.3 Limitations

- **Procedure.** Only two of the six studies used the full procedure. Counts should not be compared across all six.
- **Models.** One panel of six models from three providers was used from v0.17 on. In v0.18 and v0.19 one of the six gave answers too short to name a brand.
- **Brands.** The lists were chosen by hand within groups, and the groups reflect the researcher's view. Each group has eight brands or fewer. The intervals resample brands only and treat questions and models as fixed.
- **Rival explanations.** Brand size was not measured, and it could explain why some brands are named and others are not.
- **Retrospective tests.** The Identity Load and outside-brand tests were written after the v0.21 data had been scored. Everything labelled post hoc was computed for this or an earlier revision, with the results known.
- **Records.** The answers behind v0.16 are not in the archive, so its AI side cannot be recomputed. The recognition answers of v0.17 were coded by a model.
- **Language.** All questions were in English, except part of v0.16.
- **Buyers.** No study observed what people do with an answer.

# 7. Future research

The first version set out a program. Part of it has since been done.

*Validity.* The first results are summarized in Section 5.1. The deciding study would collect, for the same brands, recall from a buyer survey, distribution, market share and repeated AI answers.

*Components.* The program now reports two scores, Presence and Consistency. Coverage was published as a third in December 2026 and withdrawn as a score on December 22, 2026, because the order of brands changed with the buying situations asked about. Sentiment was tested and could not be separated from Presence. Grounding is planned.

*Languages.* Newer models have since been asked in Spanish, Korean and Simplified Chinese (osf.io/ec6wh/v62).

*Identity Load.* The claim needs a scale answered by buyers, groups assigned from that scale, questions whose wording does not describe the groups, and a registration that comes before the data.

*Brands outside the list.* The test needs a list and a threshold fixed in advance, in a category that has not been measured.

# References

```{=latex}
\begingroup\raggedright
```

González Castro, P. U. (2026a). AI Availability: Extending Mental and Physical Availability into Algorithmic Retrieval. *SSRN Working Paper*. https://ssrn.com/abstract=6659000

González Castro, P. U. (2026b). The AIAS Presence Measurement Protocol: Methodological Notes on Construct Validity and the Four-Regime Taxonomy (v1.2). *SSRN Working Paper*. https://ssrn.com/abstract=6761698

González Castro, P. U. (2026c). The AIAS Presence Measurement Protocol: Phase A Pivot-Validation Specification (v1.3). *SSRN Working Paper*. https://ssrn.com/abstract=6797679

González Castro, P. U. (2026d). The AIAS Presence Measurement Protocol: Recognition × Recall Decomposition and Multi-Component AI Availability (v1.4). *SSRN Working Paper*. https://ssrn.com/abstract=6799479

González Castro, P. U. (2026e). The AIAS Presence Measurement Protocol: Multi-Statistic C2 and Two-Channel Recall Decomposition (v1.5). *SSRN Working Paper*. https://ssrn.com/abstract=6810758

González Castro, P. U. (2026f). The AIAS Presence Measurement Protocol: Substrate Pre-Screening, Independent Moderator Pathway, and Phantom Brand Persistence Phase B Extension (v1.6). *SSRN Working Paper*. https://ssrn.com/abstract=6816340

González Castro, P. U. (2026g). Regime 4 Boundary and Discourse-Language Carryforward on the Kitchen-Knives Substrate (v0.16). *SSRN Working Paper*. https://ssrn.com/abstract=6791999

González Castro, P. U. (2026h). Panel Inadequacy and Recognition × Recall Dissociation on the Premium Kitchenware Substrate (v0.17). *SSRN Working Paper*. https://ssrn.com/abstract=6802261

González Castro, P. U. (2026i). Identity-Load Moderator Test and Recognition × Recall Dissociation Generalization on an English-Language Indie Fragrance Substrate (v0.18). *SSRN Working Paper*. https://ssrn.com/abstract=6806558

González Castro, P. U. (2026j). Recognition Ceiling, Dissociation Replication, and Cultural-Channel Asymmetry on an Audiophile Headphones Substrate (v0.19). *SSRN Working Paper*. https://ssrn.com/abstract=6809182

González Castro, P. U. (2026k). Type 2 Emergence and First Prospective v1.5 C2 Calibration on a Skincare IL-Gradient Substrate (v0.20). *SSRN Working Paper*. https://ssrn.com/abstract=6811441

González Castro, P. U. (2026l). Type 2 Confirmation, Recognition Ceiling, and Phantom Brand Persistence on a Cosmetics IL-Gradient Substrate (v0.21). *SSRN Working Paper*. https://ssrn.com/abstract=6815378

González Castro, P. U. (2026m). Two-Wave Temporal Stability of an AI Brand-Recall Consistency Quantity (v0.34). *SSRN Working Paper*. https://ssrn.com/abstract=6915458

González Castro, P. U. (2026n). B2B SaaS Construct Validity (v0.25). Deposited at the Open Science Framework, https://osf.io/ec6wh/ (folder v25).

González Castro, P. U. (2026o). A Pre-Registered Null on AI Share-of-Voice (v0.27). *SSRN Working Paper*. https://ssrn.com/abstract=6854758

González Castro, P. U. (2026p). AI Availability is Not Reducible to Recognition Memory and is Underpowered Against Familiarity at *n* = 24 (v0.28). *SSRN Working Paper*. https://ssrn.com/abstract=6865478

González Castro, P. U. (2026q). Phantom Brand Persistence on a Heritage-Saturated Automotive Substrate: Cell D\_Defunct as Pure-Phantom Upper-Bound Test (v0.22). *SSRN Working Paper*. https://ssrn.com/abstract=6829118

González Castro, P. U. (2026r). Your Marketing Language Is Now the Machine's Language (v0.24). *SSRN Working Paper*. https://ssrn.com/abstract=6838802

Romaniuk, J., & Sharp, B. (2021). *How Brands Grow Part 2 (Revised edition): Including Emerging Markets, Services, Durables, B2B and Luxury Brands*. Oxford University Press.

Sharp, B. (2010). *How Brands Grow: What Marketers Don't Know*. Oxford University Press.

```{=latex}
\par\endgroup
```

# Declarations

**Declaration of interest.** The author is employed by Samsung Electronics America (Director, Corporate Brand Creative and Governance). The AIAS™ Presence Measurement Protocol and the synthesis work reported here are the author’s independent academic research, conducted outside the scope of employment, in the author’s role as faculty at the School of Visual Arts MPS Branding Program and founder of Third System. Samsung had no role in the design, execution, analysis, or interpretation of this work. The synthesis introduces no new panel; it uses the phase registries of v0.16–v0.21. As first posted, this declaration stated that each phase’s COI screen confirmed that no brand in the phase panel is affiliated with Samsung; that statement was wrong. Four registries include brands with ties to the Samsung group, as the program’s records state. Headphones (v0.19). AKG was replaced by Denon in the v0.19 headphones registry before the pre-registration lock, to avoid the appearance of a conflict of interest, because AKG belongs to Harman International, a subsidiary of Samsung Electronics since March 2017 (the acquisition was agreed in November 2016). Denon has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo (HARMAN press release, Business Wire, September 23, 2025). The v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026 (osf.io/ec6wh/v19/, ERRATUM_COI_2026-11-24.md). Fragrance (v0.18). The v0.18 records hold no brand-level conflict-of-interest screen. A screen of the 24 v0.18 brands, recorded in v0.63 DEVIATIONS Entry 0, item 5 (November 11, 2026), found one tie. Ellis Brooklyn (Cell B) was launched exclusively in Korea by Samsung C&T’s fashion division through LABEL C (Asia Economy, December 28, 2022). Samsung C&T’s fashion division later withdrew from LABEL C (Dealsite, March 17, 2025); whether the distribution continued is not established. This is a distribution relationship, not ownership. No tie was found for the other 23 brands in the sources checked, which is not a finding that they are unaffiliated (osf.io/ec6wh/v18/, ERRATUM_COI_2026-11-11.md). Kitchenware (v0.17). Hestan (American cell) also sells home appliances, including ranges, wall ovens, refrigeration and ventilation (Hestan, home.hestan.com and hestanappliances.com, read November 11, 2026). Home appliances are a Samsung Electronics product category. This was not noticed until November 10, 2026 (osf.io/ec6wh/v17/, ERRATUM_COI_2026-11-11.md). Skincare (v0.20). Added (December 3, 2026): a screen recorded in v0.62 DEVIATIONS Entry 0, Part F (November 11, 2026), found that Iris, the Cheil-owned agency, with Cheil Brazil, Cheil Chile and Cheil UAE (Cheil Worldwide is a Samsung affiliate), was appointed lead search partner for Beiersdorf’s skincare brands including Eucerin in Latin America, Brazil and MENAT in 2024 (lbbonline, December 19, 2024). This is an agency relationship, not ownership. Agency accounts change and are not fully public, so this screen is not exhaustive. Added (December 24, 2026): I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some may be in this study. My employer had no role in this research. Samsung Electronics, the parent of the author’s employer, is an investor in Anthropic, the developer of the Claude models (funding round announced on May 28, 2026). Claude models are measured in this study, and Claude was used to prepare the paper. None of these ties changes a result reported here. Apart from the AKG substitution, the author’s affiliation played no role in registry construction, scoring, or the resulting verdicts.

**Financial interests.** Apart from the employment declared above, the author held no shares, paid position or patent in any entity whose interests the results could affect when this revision was posted. Since December 16, 2026, his website, thirdsystem.ai, has offered paid brand diagnostics based on the AIAS measure, to be provided by a company, Third System, that he is setting up. It had no clients when this revision was posted. Third System is independent of the School of Visual Arts.

**Funder.** Self-funded.

**Ethics.** Not applicable; no human subjects. The research uses publicly accessible LLM APIs queried with non-personal, category-anchored prompts.

**Data and code availability.** Registrations, answers, scoring code and verdicts are at osf.io/ec6wh, folders v16 to v21, and the second wave is in folder v34. The methodology papers are in methodology/v1_2 to methodology/v1_6. The first version of this synthesis is locked at tags `aias-1-0-data-locked`, `aias-1-0-charts-locked` and `aias-1-0-paper-locked`. The values recomputed for this revision are in `aias_1_0_r5_recompute.json` and `aias_1_0_r5_recompute_additions.json` (folder aias_1_0), with the scripts that produced them.

**Trademark notice.** AIAS™ and Third System™ are trademarks of the research program.

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. For the revision of January 1, 2027, Claude Opus 5.6 recomputed the values, redrew the figures and drafted the text. The author takes responsibility for the publication.
