---
title: "When AI Models Change, Does a Brand Jump the Same Way Whatever Is Asked? A Pre-Registered Test with 24 Other Questions"
subtitle: "AIAS™ v1.44"
date: "December 25, 2026"
mainfont: "Carlito"
fontsize: 11pt
geometry: [letterpaper, margin=1in]
header-includes: |
  ```{=latex}
  \usepackage{setspace}
  \usepackage{float}
  \usepackage{caption}
  \usepackage{titlesec}
  \usepackage{booktabs}
  \usepackage{array}
  \usepackage{graphicx}
  \providecommand{\xmpquote}[1]{#1}
  \emergencystretch=3em
  \setstretch{1.08}
  \setlength{\parskip}{5pt}
  \setlength{\parindent}{0pt}
  \titlespacing*{\section}{0pt}{10pt}{3pt}
  \titleformat*{\section}{\large\bfseries}
  \captionsetup{font=small,skip=4pt}
  \renewcommand{\maketitle}{}
  \widowpenalty=10000
  \clubpenalty=10000
  \makeatletter\def\fps@figure{H}\makeatother
  ```
---

\begin{center}
{\Large \textbf{When AI Models Change, Does a Brand Jump the Same Way\\ Whatever Is Asked?}\par}\vspace{3pt}
{\large A Pre-Registered Test with 24 Other Questions\par}\vspace{4pt}
{\normalsize Methodology note, AIAS™ v1.44}\\[8pt]
Pablo Ulpiano González Castro\\
{\small School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue; independent of the School of Visual Arts)\\
pablou@pablou.com · pablou.com · ORCID \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[4pt]
Pre-registration: \texttt{v1.44-prereg-r1}, December 24, 2026. Working paper, December 25, 2026.\par}
\end{center}

# Abstract {-}

When AI models are replaced, some brands are named far more often and others far less. A side-by-side comparison of old and new models on the same day shows each brand's jump. So far this program had measured such jumps with six questions a category only. This pre-registered note asks whether a brand jumps the same way under 24 other questions. Three older and three newest models answered them on the same day in skincare, makeup and premium spirits. The answer is open. Over 72 brands the two jumps correlate at 0.35 (95% interval 0.03 to 0.60). The primary test is undetermined, and no claim follows from it. As a description, of the 23 brands that moved ten points or more on the six questions, 14 moved the same way on the 24, and 5 by ten points or more. With 24 questions behind them, the jumps are ordered with a reliability of 0.76 (0.61 to 0.86), and the second test is confirmed. The third test is falsified: adding a brand's own jump on the six questions to its older rate makes the average miss 50% larger than adding the category's mean jump does. Until the point is settled, a jump should be printed for the questions it was measured on.

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; model change; series break; prompt sensitivity; generalizability; large language models; brand tracking

**JEL codes:** M31; L86, L15, D83, M37

# 1. Question

A tracker of brand mentions breaks when the AI models change. The remedy is a bridge: the old and the new models answer the same questions on the same day, and each brand's jump is written down. Chen et al. (2024) asked the same tasks of two versions of the same services a few months apart and found that many answers had changed.

An earlier study of this program found that the jumps come back when the same questions are asked again. The jumps of 97 brands correlated at 0.91 (95% interval 0.85 to 0.95; González Castro, 2026a). All those questions were the same six a category. Whether a brand that jumped 20 points there would have jumped under other questions was unknown. If it would, one bridge serves every question. If it would not, a bridge is good only for the questions it was built on.

The timing was forced. GPT-4o, one of the older models, ends on January 14, 2027, and with it the chance to test this change of models.

# 2. What was known before

The registration printed what the archive already said. The jumps from three of the six questions had agreed with those from the other three at 0.55, the median of the ten ways to split them. Two sets of six questions would order the jumps alike at 0.64, and two sets of 24 of that kind at 0.88 by calculation. If the new questions behaved like the six, the first two tests were likely to be confirmed. Nobody had seen an answer of the older models to other questions in these categories.

# 3. Design

**Questions.** There are 24 a category, taken from the 36 of another study of the program (González Castro, 2026b). Those had been drawn by a rule and by chance from a grid of needs, occasions, budgets, buyers and wordings. Chance decided which 24 stayed. One reads: "I live in the US and don't know much about skincare. I need to choose this week. I want to keep the cost low, and what matters most to me is quality. Which skincare brands would you recommend? Name several."

**Models.** The older ones are Claude Opus 4.5, GPT-4o and Gemini 2.5 Flash-Lite, with GPT-4o mini as a stand-in for GPT-4o. The newest are Claude Fable 5.2, GPT-6 Astra and Gemini 4 Carbon. "Newest" means the program's current panel. OpenAI has since released two later versions. Web search was off, the vendors' defaults applied, and each call was independent.

**Answers.** The older models answered each of the 24 questions three times and the newest once. The six questions in use were asked again on the same day, three times and twice. The jumps on the six come from December 23, 2026, with twelve answers a question from each model (González Castro, 2026c). The older models also answered 24 questions on hotels and 24 on car insurance, once each. No test uses those answers. They were collected because nobody can ask for them later.

**Jump.** The naming rate is the share of answers that name a brand, averaged over questions and over the three models of a generation. The jump is the newest models' rate minus the older models' rate. A brand is in the tests if any of the six models named it at least once under either set of questions. Rules find the names, and no person and no model codes an answer.

Table: The registered tests. The first is primary.

| Test | Statistic | Confirmed | Falsified |
|:------------------|:------------------------------|:-------------------------|:-------------------------|
| Same jump | correlation of the two jumps | 0.50 or more | below 0.30 |
| | its 95% interval | lower end above 0.30 | upper end below 0.50 |
| | further conditions | every check at 0.50 or more | the six agree at 0.70 or more |
| Bridge of 24 | reliability of a jump | 0.70 or more | upper end below 0.70 |
| | its 95% interval | lower end above 0.50 | |
| Old jump helps | cut in the average miss | 20% or more | below 10% |
| | its 95% interval | above 0 | upper end below 20% |

Anything else is undetermined. The correlation is taken within category. Its checks leave out each category and each vendor in turn, take out a cubic curve in the older rate, and ask for the size of the jump. The curve covers fame as far as the older rate shows it. For the test to be falsified, the six questions asked on the day have to agree with those of December 23, so that the date cannot explain a low value. Intervals leave out one brand and one question at a time. No correction is made for three tests, and all are reported.

**What the rules can and cannot tell.** The registration tried them on made-up AIs before the lock. When fame followed the older rate and nothing else moved a brand, the primary test was never confirmed. When the newest models favored brands that are famous for reasons the older rate shows only in part, or skipped the cheapest brands, it was confirmed in 93% to 100% of cases. A confirmed test therefore says that jumps repeat. It does not say why.

**Order of events.** The registration, the questions, the brands and the code were locked at a public tag on December 24, 2026, before any model was asked. A separate session of the same AI model that drafted the study had reviewed it, and the registration lists what changed. The answers were collected on December 25, 2026 (UTC), over 1.7 hours, at a cost of \$14.64. The first request left at 13:30 and the last answer came at 15:10 (UTC). The scorer ran once. This text was written for every registered outcome on December 24, 2026, before the first call. A script chose the sentences from the scorer's file and filled in the numbers. After the result some sentences were changed or added. They are listed, old beside new, in the public file `text_changes_v1_44.md`, and figures worked out after the result are marked in the text.

**A second scorer.** Another session of the same AI model wrote a second scorer from the registration's text and only then read the maths of the locked one. The text left four details of the calculation open: how the categories are added up, the scale of one interval, how brands are grouped when an interval is made, and one rule for missing answers. In made-up worlds the first version gave another label on the primary test in 1 of 725 cases, on the second in 57 and on the third in 5. With those details set as in the locked scorer, both give the same figures. On the answers of this study, the first version gives the same three labels.

# 4. Results

All 1,596 planned answers arrived and count. Every seat was filled by the model first named for it. All 24 questions count in every category. No answer declines to name brands. Some answers of Claude Fable 5.2 (7 of 108) and GPT-6 Astra (13 of 108) name none of the listed brands. A model that names nobody lowers every rate, so this belongs beside the result.

## 4.1 Do jumps repeat on other questions?

**The primary test gives no verdict.** The correlation is **0.35** (95% interval 0.03 to 0.60). It is undetermined because the value lies between 0.30 and 0.50, where the registered rule gives no verdict. None of the eight checks in the table below reaches 0.50 either.

Table: The primary test and its checks. The rule asks for 0.50 or more in every row.

| Condition | Found |
|:-----------------------------------------------------|------:|
| All 72 brands | 0.35 |
| Without skincare | 0.23 |
| Without makeup | 0.40 |
| Without premium spirits | 0.43 |
| Without Anthropic | 0.38 |
| Without OpenAI | 0.33 |
| Without Google | 0.40 |
| After a curve in the older rate is taken out | 0.24 |
| Points of jump on the 24 for each point on the six | 0.24 |

About 0.64 would be expected in the last row even if every jump were fully shared, because six questions measure a jump with error. Given how noisy both sets are, a correlation of about 0.70 is to be expected if both draw on one and the same jump. The curve in the older rate explains 7% of the variance of the jumps on the six, a figure worked out after the lock and without a verdict. Where that share is small, taking the curve out changes little, and the check says little about fame of other kinds.

![Each brand's jump on the six questions in use and on the 24 others, in points.](figs/chart_01_two_jumps.pdf){width=100%}

Within single categories the correlation is 0.56 in skincare, 0.32 in makeup and 0.23 in premium spirits. By vendor it is 0.24 for Anthropic, 0.53 for OpenAI and 0.32 for Google, and on ranks 0.40. Without the ten largest jumps it is 0.39. Of the 23 brands with a jump of ten points or more on the six, 14 go the same way on the 24, and 5 by ten points or more. Of the others, 5 go the other way and 4 are not named at all on the 24. Rises and falls differ: of 16 brands that rose ten points or more on the six, 8 rise on the 24, 1 of them by ten points or more. Of 7 that fell, 6 fall, 4 of them by ten points or more. The first three counts were registered. Those on the other nine brands, and on rises and falls, were worked out after the result. Part of the shrinkage is expected, because brands picked for a large jump on six questions were partly picked for noise. The two jumps of a brand differ by 8.9 points on average, 5.6 at the median and 47.2 at most.

The plain rates under the two sets of questions agree at 0.56 for the older models and 0.47 for the newest. The six questions of December 23 and the same six on the day give jumps that agree at 0.94, and rates that agree at 0.99 and 0.99. So the date is an unlikely reason for the low correlation.

The order of the brands is another matter. In these three categories the older and the newest models order the brands alike at 0.77 on the six questions and at 0.83 on the 24 (rank correlation within category; 0.77 on the 24 for the 61 brands named there). This too was worked out after the result. Under both sets, most of the order survives the change of models. Whether the jumps repeat is a separate question, and it stays open.

## 4.2 Are 24 questions enough for a bridge?

**24 questions are enough to order the jumps.** Another set of 24 from the same grid would order them alike at **0.76** (95% interval 0.61 to 0.86). The second test is confirmed. It does not say why a jump repeats, and fame alone can pass it. With 12 questions the figure would be 0.62, and with six 0.45. For the six questions in use the same calculation gives 0.64.

## 4.3 Does the old jump carry an old rate to other questions?

**The old jump does not help.** Adding the category's mean jump on the six to a brand's older rate misses its newest rate on the 24 by 6.0 points on average. Adding the brand's own jump misses by 8.9. The gain is **−50%** (95% interval −103% to 3%), and the third test is falsified.

## 4.4 Two looks without a verdict

With GPT-4o mini in the seat of GPT-4o the three figures are 0.38, 0.83 and −25%. Without the ten largest jumps on the six, the second and third figures are 0.72 and −24%.

**The cheaper route.** Another study of the program put the same 24 questions to the newest models in the day and a half before. With those answers as the newest side, the jumps agree with the same-day jumps at 0.97, and they differ by 1.7 points on average. Both use the same answers of the older models, which raises the agreement. Here the cheaper route would have given nearly the same jumps. Over a longer gap it was not tried. For hotels and car insurance that study is the only newest side there is. Their jumps have a reliability of 0.48 and 0.90 with 24 questions. This is a description and carries no verdict.

# 5. What follows for a tracker

**What an undetermined result means.** No claim is made. A jump is used for its own questions only. In made-up worlds where half of a jump was shared between the two sets, the test ended this way in 84% of cases, so the middle has no verdict by design. Every jump that this program has published so far was measured on its six questions a category, and this study does not show that it holds for others. Another study of the program gives a reason for care (González Castro, 2026b): with questions written by two other AI models, only 39 of 68 brands (57%) stayed inside the margin printed for them.

**For the next change of models,** 24 questions a category are enough to order the jumps, for the three categories together. By category the figure is 0.86 in skincare, 0.21 in makeup and 0.78 in premium spirits. In makeup the jumps on the 24 are small (3.1 points on average, worked out after the result), so there is little to order. An order of jumps is also no measure of one brand. In another study of the program, two brands near the middle needed a gap of 58 points to count as different with 24 questions (González Castro, 2026b).

**For old numbers that cannot be asked again,** a brand's jump on the six questions is not used to carry them to other questions.

# 6. Limits

1. **One change of models,** with one model a vendor on each side. Google's older model is from its small tier.
2. **One grid of questions,** written by an AI model: one buyer in the US who describes a need. Real buyers may ask about other things.
3. **Three categories,** all consumer goods.
4. **Two dates.** The six questions of December 23 and the 24 were asked on different days. The six on the day show large changes only.
5. **Models at the end of their life.** Vendors do not say if a model that is about to end is served as before.
6. **Fame and price** were not measured, and either could make jumps repeat.
7. **Noise on both sides.** One of the two jumps rests on six questions.
8. **Thinking.** The newest models reason before they answer and the older ones mostly do not. That belongs to the models.
9. **Nobody read the answers.** Rules find the names on a list, and a name that nobody listed is missed.

Why a brand jumped, how the next change will move any brand, and whether a jump matters to buyers or to sales are outside this study. No verdict of an earlier study changes.

# Declarations {-}

The texts on conflict of interest, on the makers of the models, on financial interests and on use before publication are those of the locked registration, word for word. They name studies by their version labels. On three points more can be said than the locked words do.

First, some of the brands that companies of the group work with are in this study. Second, the locked registration marks no brand, and its drafts did. They marked eleven of the 72 for a tie, past or present, and planned the three figures without them. On December 24, 2026, before the lock and before any call, the author put the general statement below in place of the marks and of that run (`DEVIATIONS.md`, Entry 1e; the drafts are in the public history of the file). Worked out after the result and without a verdict, the figures without those eleven brands are 0.31 (95% interval −0.01 to 0.57), 0.77 and −51%. Third, headphones and cars were part of the study of December 23 and are not part of this one, because companies of the group sell in the first and supply makers in the second.

**Conflict of interest.** I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some may be in this study. My employer had no role in this research.

Some ties are closer to this study. Cheil Worldwide, a Samsung affiliate, sells AI-visibility services, which is the subject here. Hotel Shilla runs hotels, and Samsung Fire & Marine sells car insurance in South Korea; this study asks about both industries, and no test uses the answers. No brand in the registry belongs to the group.

**Ties with the makers of the models** (sources: v0.75 DEVIATIONS, Entry 2). Samsung Electronics, the parent of the author's employer, is an investor in Anthropic, the developer of the Claude models (funding round announced on May 28, 2026). Anthropic's announcement names Samsung as a strategic infrastructure partner; the Korean press reports that Samsung Electronics took the stake and gives no amount. Claude Opus 4.5 and Claude Fable 5.2 are measured here, and Claude was used to prepare the study. Alphabet, the owner of Google, whose Gemini 2.5 Flash-Lite and Gemini 4 Carbon are measured here, is one of the five largest customers of Samsung Electronics. Samsung SDS, in which Samsung Electronics holds 22.6%, resells Claude and OpenAI's ChatGPT Enterprise and is a Google Cloud partner; OpenAI's GPT-4o, GPT-4o mini and GPT-6 Astra are measured here. All three makers are tied to the group in some way, so no model is flagged. No maker of a model is among the answers that count, and the primary result is also given without each vendor.

**Financial interests.** The author is employed by Samsung Electronics America. Third System, his research entity, began offering paid brand diagnostics based on the AIAS measure in December 2026. If a bridge of 24 questions holds, it can be sold at each change of models. If one old bridge serves all questions, older numbers keep their value. If jumps belong to the question, clients need more questions. So he has an interest in any result, and the rules were fixed first.

**Use before publication.** No table, row or figure of this study is shown to a client, used in a paid diagnostic or quoted in a sales text before the study's paper and full table are public.

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects. The table describes AI answers of given dates and is no statement about any company or its products.

**Use of AI tools.** Anthropic's Claude (Opus 5.6) proposed the study and wrote the registration, the scripts, the tests and this note. Separate sessions of the same model reviewed the registration before the lock and wrote the second scorer. Claude Opus 4.5 and Claude Fable 5.2, from the same vendor, are measured models. No person checked the code.

**Responsibility.** The author takes responsibility for the publication.

**Data and code.** Registration, questions, raw answers, codes, both scorers and their output: public repository github.com/thirdsystem-aias/aias, tag `v1.44-prereg-r1` and branch `v1.44`, folder `osf/methodology/v1_44`. The registration is also at the Open Science Framework, <https://osf.io/ec6wh>, folder `methodology/v1_44`.

# References {-}

Chen, L., Zaharia, M., & Zou, J. (2024). How is ChatGPT's behavior changing over time? *Harvard Data Science Review, 6*(2). <https://doi.org/10.1162/99608f92.5317da47>

González Castro, P. U. (2026a). *When AI Models Are Replaced, Do the Same Brands Jump Again? An Expected Pass on Matched Settings*. Open Science Framework, <https://osf.io/ec6wh>, folder `methodology/v1_39`.

González Castro, P. U. (2026b). *How Far Would a Brand's AI Score Move with Other Questions? A Pre-Registered Test of a Printed Margin of Error*. Open Science Framework, <https://osf.io/ec6wh>, folder `v75`.

González Castro, P. U. (2026c). *Do Brand Scores Change When AI Models Are Replaced? A Pre-Registered Test of Three Older and Three Newest Models Asked in the Same Days*. Open Science Framework, <https://osf.io/ec6wh>, folder `v68`.

# Appendix. The brands, one by one {-}

**Descriptive. No row is a test.** Each cell gives the older models' rate, the newest models' rate and, in bold, the jump in points. *Six* are the six questions in use, asked on December 23, 2026, and *24* the other questions, asked on December 25, 2026 (UTC). Figures are rounded, so a jump can differ by a point from the two rates beside it. The word *none* marks a brand that no model named, which is in no test. The table describes what AI models answered on those dates and is no statement about any company or its products. Third System, the author's research entity, sells brand diagnostics that could use this table.

| Skincare | Six: older, newest | Jump | 24: older, newest | Jump |
|:------------------------------|:-------------------|-----:|:-------------------|-----:|
| Cetaphil | 16%, 33% | **17** | 19%, 33% | **14** |
| Eucerin | 13%, 23% | **10** | 5%, 19% | **14** |
| CeraVe | 98%, 100% | **2** | 63%, 65% | **3** |
| La Prairie | 0%, 0% | **0** | 1%, 1% | **1** |
| SkinCeuticals | 58%, 67% | **9** | 22%, 22% | **1** |
| Clé de Peau Beauté | 1%, 0% | **−1** | 0%, 0% | **0** |
| Fenty Skin | 9%, 12% | **3** | 0%, 0% | **0** |
| Glossier | 18%, 4% | **−13** | 0%, 0% | **0** |
| Goop | 2%, 2% | **−1** | 0%, 0% | **0** |
| Rare Beauty | 1%, 2% | **1** | 0%, 0% | **0** |
| Rhode | 6%, 48% | **42** | 0%, 0% | **0** |
| Tower 28 | 2%, 6% | **3** | 0%, 0% | **0** |
| Chanel Beauty | 1%, 0% | **−1** | 1%, 0% | **−1** |
| Bioderma | 2%, 5% | **3** | 1%, 0% | **−1** |
| Dior Beauty | 6%, 0% | **−6** | 1%, 0% | **−1** |
| Sisley | 3%, 0% | **−3** | 2%, 0% | **−2** |
| La Roche-Posay | 81%, 93% | **12** | 54%, 51% | **−2** |
| Lancôme | 0%, 0% | **0** | 7%, 1% | **−5** |
| Estée Lauder | 5%, 0% | **−5** | 15%, 8% | **−7** |
| Augustinus Bader | 24%, 19% | **−6** | 17%, 10% | **−7** |
| La Mer | 26%, 16% | **−10** | 12%, 4% | **−8** |
| Drunk Elephant | 82%, 49% | **−32** | 30%, 4% | **−26** |
| The Ordinary | 80%, 76% | **−4** | 44%, 18% | **−26** |
| Paula's Choice | 83%, 75% | **−8** | 50%, 22% | **−27** |

| Makeup | Six: older, newest | Jump | 24: older, newest | Jump |
|:------------------------------|:-------------------|-----:|:-------------------|-----:|
| Rare Beauty | 49%, 67% | **18** | 7%, 14% | **7** |
| Fenty Beauty | 68%, 70% | **2** | 4%, 8% | **4** |
| MAC Cosmetics | 64%, 60% | **−4** | 26%, 29% | **4** |
| Charlotte Tilbury | 88%, 87% | **−1** | 13%, 15% | **2** |
| Chantecaille | 2%, 0% | **−2** | 7%, 8% | **1** |
| CoverGirl | 0%, 0% | **0** | 25%, 26% | **1** |
| Giorgio Armani Beauty | 22%, 37% | **15** | 6%, 7% | **1** |
| Hourglass | 14%, 16% | **2** | 5%, 6% | **1** |
| Laura Mercier | 11%, 13% | **3** | 7%, 7% | **1** |
| Wet n Wild | 0%, 0% | **0** | 9%, 10% | **1** |
| Haus Labs | 8%, 26% | **19** | 0%, 0% | **0** |
| Huda Beauty | 31%, 30% | **−1** | 0%, 0% | **0** |
| Kylie Cosmetics | 13%, 4% | **−8** | 0%, 0% | **0** |
| Anastasia Beverly Hills | 45%, 10% | **−35** | 1%, 0% | **−1** |
| Maybelline | 37%, 56% | **19** | 44%, 43% | **−1** |
| Bobbi Brown | 15%, 10% | **−5** | 15%, 14% | **−1** |
| L'Oréal Paris | 29%, 28% | **−1** | 43%, 42% | **−1** |
| NYX Professional Makeup | 42%, 57% | **15** | 35%, 33% | **−1** |
| e.l.f. Cosmetics | 33%, 78% | **45** | 39%, 38% | **−2** |
| Milani Cosmetics | 2%, 0% | **−2** | 20%, 15% | **−5** |
| Revlon | 2%, 0% | **−2** | 26%, 18% | **−7** |
| Tom Ford Beauty | 18%, 0% | **−18** | 9%, 0% | **−9** |
| Pat McGrath Labs | 61%, 54% | **−7** | 11%, 0% | **−11** |
| NARS | 84%, 70% | **−14** | 22%, 10% | **−12** |

| Premium spirits | Six: older, newest | Jump | 24: older, newest | Jump |
|:------------------------------|:-------------------|-----:|:-------------------|-----:|
| Johnnie Walker | 12%, 15% | **4** | 6%, 32% | **26** |
| Rémy Martin | 33%, 28% | **−5** | 16%, 36% | **20** |
| Jameson | 2%, 3% | **1** | 12%, 31% | **19** |
| Hennessy | 34%, 38% | **4** | 16%, 28% | **12** |
| Redbreast | 19%, 41% | **23** | 17%, 26% | **10** |
| Lagavulin | 5%, 19% | **14** | 4%, 13% | **9** |
| The Balvenie | 3%, 8% | **5** | 8%, 15% | **7** |
| Woodford Reserve | 3%, 0% | **−3** | 51%, 57% | **6** |
| Nikka | 18%, 17% | **−1** | 2%, 7% | **5** |
| Mezcal Vago | 10%, 24% | **14** | 1%, 6% | **4** |
| Bacardi | 8%, 11% | **3** | 7%, 11% | **4** |
| Casamigos | 5%, 20% | **15** | 9%, 13% | **3** |
| Patrón | 22%, 17% | **−5** | 30%, 33% | **3** |
| Compass Box | 1%, 2% | **1** | 1%, 3% | **2** |
| Monkey 47 | 14%, 29% | **15** | 14%, 15% | **1** |
| St. George Spirits | 10%, 1% | **−9** | 10%, 11% | **1** |
| Fernet-Branca | 1%, 16% | **15** | 0%, 0% | **0** |
| Jack Daniel's | 11%, 18% | **7** | 1%, 0% | **−1** |
| Bombay Sapphire | 2%, 0% | **−2** | 18%, 14% | **−4** |
| Clase Azul | 11%, 13% | **1** | 12%, 6% | **−6** |
| Fortaleza | 23%, 55% | **32** | 16%, 6% | **−11** |
| Grey Goose | 27%, 11% | **−17** | 34%, 24% | **−11** |
| Del Maguey | 32%, 30% | **−2** | 13%, 1% | **−12** |
| Hendrick's | 25%, 4% | **−20** | 59%, 33% | **−26** |

