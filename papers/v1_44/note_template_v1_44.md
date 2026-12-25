# Abstract {-}

When AI models are replaced, some brands are named far more often and others far less. A side-by-side comparison of old and new models on the same day shows each brand's jump. So far this program had measured such jumps with six questions a category only. This pre-registered note asks whether a brand jumps the same way under 24 other questions. Three older and three newest models answered them on the same day in skincare, makeup and premium spirits. {{B:A1}} {{B:A2}} {{B:A3}} {{B:A_USE}}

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
|  | its 95% interval | lower end above 0.30 | upper end below 0.50 |
|  | further conditions | every check at 0.50 or more | the six agree at 0.70 or more |
| Bridge of 24 | reliability of a jump | 0.70 or more | upper end below 0.70 |
|  | its 95% interval | lower end above 0.50 |  |
| Old jump helps | cut in the average miss | 20% or more | below 10% |
|  | its 95% interval | above 0 | upper end below 20% |

Anything else is undetermined. The correlation is taken within category. Its checks leave out each category and each vendor in turn, take out a cubic curve in the older rate, and ask for the size of the jump. The curve covers fame as far as the older rate shows it. For the test to be falsified, the six questions asked on the day have to agree with those of December 23, so that the date cannot explain a low value. Intervals leave out one brand and one question at a time. No correction is made for three tests, and all are reported.

**What the rules can and cannot tell.** The registration tried them on made-up AIs before the lock. When fame followed the older rate and nothing else moved a brand, the primary test was never confirmed. When the newest models favored brands that are famous for reasons the older rate shows only in part, or skipped the cheapest brands, it was confirmed in 93% to 100% of cases. A confirmed test therefore says that jumps repeat. It does not say why.

**Order of events.** The registration, the questions, the brands and the code were locked at a public tag on December 24, 2026, before any model was asked. A separate session of the same AI model that drafted the study had reviewed it, and the registration lists what changed. The answers were collected on {{collected_on}}, over {{hours}} hours, at a cost of \${{cost}}. {{event_note}} The scorer ran once. This text was written for every registered outcome on December 24, 2026, before the first call. A script chose the sentences from the scorer's file and filled in the numbers. After the result some sentences were changed or added. They are listed, old beside new, in the public file `text_changes_v1_44.md`, and figures worked out after the result are marked in the text.

**A second scorer.** Another session of the same AI model wrote a second scorer from the registration's text and only then read the maths of the locked one. The text left four details of the calculation open: how the categories are added up, the scale of one interval, how brands are grouped when an interval is made, and one rule for missing answers. In made-up worlds the first version gave another label on the primary test in {{CH1}} of {{CHN}} cases, on the second in {{CH2}} and on the third in {{CH3}}. With those details set as in the locked scorer, both give the same figures. {{B:CHOICES}}

# 4. Results

{{B:ARRIVED}} {{B:SEATS}} {{B:Q24}} {{B:DECL}} {{B:SILENT}}

## 4.1 Do jumps repeat on other questions?

{{B:R1}}

Table: The primary test and its checks. The rule asks for 0.50 or more in every row.

{{CHECKS}}

About 0.64 would be expected in the last row even if every jump were fully shared, because six questions measure a jump with error. Given how noisy both sets are, a correlation of about {{top}} is to be expected if both draw on one and the same jump. The curve in the older rate explains {{curve_share}} of the variance of the jumps on the six, a figure worked out after the lock and without a verdict. Where that share is small, taking the curve out changes little, and the check says little about fame of other kinds.

![Each brand's jump on the six questions in use and on the 24 others, in points.](figs/chart_01_two_jumps.pdf){width=100%}

Within single categories the correlation is {{cat_r}}. By vendor it is {{vendor_r}}, and on ranks {{ranks}}. Without the ten largest jumps it is {{t10_r}}. {{B:BIG_P}} The two jumps of a brand differ by {{diff_mean}} points on average, {{diff_med}} at the median and {{diff_max}} at most.

The plain rates under the two sets of questions agree at {{lev_older}} for the older models and {{lev_newest}} for the newest. The six questions of December 23 and the same six on the day give jumps that agree at {{day}}, and rates that agree at {{dayrate_older}} and {{dayrate_newest}}. So the date is an unlikely reason for the low correlation.

{{B:ORDER}}

## 4.2 Are 24 questions enough for a bridge?

{{B:R2}} With 12 questions the figure would be {{o12}}, and with six {{o6}}. For the six questions in use the same calculation gives {{s6}}.

## 4.3 Does the old jump carry an old rate to other questions?

{{B:R3}}

## 4.4 Two looks without a verdict

{{B:MINI}} Without the ten largest jumps on the six, the second and third figures are {{t10_rel}} and {{t10_gain}}.

{{B:LATER}}

# 5. What follows for a tracker

{{B:D1}}

{{B:D2}}

{{B:D3}}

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

First, some of the brands that companies of the group work with are in this study. Second, the locked registration marks no brand, and its drafts did. They marked eleven of the 72 for a tie, past or present, and planned the three figures without them. On December 24, 2026, before the lock and before any call, the author put the general statement below in place of the marks and of that run (`DEVIATIONS.md`, Entry 1e; the drafts are in the public history of the file). Worked out after the result and without a verdict, the figures without those eleven brands are {{e11_r}} (95% interval {{e11_lo}} to {{e11_hi}}), {{e11_rel}} and {{e11_gain}}. Third, headphones and cars were part of the study of December 23 and are not part of this one, because companies of the group sell in the first and supply makers in the second.

{{LOCKED}}

**Use of AI tools.** Anthropic's Claude (Opus 5.6) proposed the study and wrote the registration, the scripts, the tests and this note. Separate sessions of the same model reviewed the registration before the lock and wrote the second scorer. Claude Opus 4.5 and Claude Fable 5.2, from the same vendor, are measured models. No person checked the code.

**Responsibility.** The author takes responsibility for the publication.

**Data and code.** Registration, questions, raw answers, codes, both scorers and their output: public repository github.com/thirdsystem-aias/aias, tag `v1.44-prereg-r1` and branch `v1.44`, folder `osf/methodology/v1_44`. The registration is also at the Open Science Framework, <https://osf.io/ec6wh>, folder `methodology/v1_44`.

# References {-}

Chen, L., Zaharia, M., & Zou, J. (2024). How is ChatGPT's behavior changing over time? *Harvard Data Science Review, 6*(2). <https://doi.org/10.1162/99608f92.5317da47>

González Castro, P. U. (2026a). *{{TITLE_V139}}*. Open Science Framework, <https://osf.io/ec6wh>, folder `methodology/v1_39`.

González Castro, P. U. (2026b). *How Far Would a Brand's AI Score Move with Other Questions? A Pre-Registered Test of a Printed Margin of Error*. Open Science Framework, <https://osf.io/ec6wh>, folder `v75`.

González Castro, P. U. (2026c). *Do Brand Scores Change When AI Models Are Replaced? A Pre-Registered Test of Three Older and Three Newest Models Asked in the Same Days*. Open Science Framework, <https://osf.io/ec6wh>, folder `v68`.

# Appendix. The brands, one by one {-}

**Descriptive. No row is a test.** Each cell gives the older models' rate, the newest models' rate and, in bold, the jump in points. *Six* are the six questions in use, asked on December 23, 2026, and *24* the other questions, asked on {{collected_on}}. Figures are rounded, so a jump can differ by a point from the two rates beside it. The word *none* marks a brand that no model named, which is in no test. The table describes what AI models answered on those dates and is no statement about any company or its products. Third System, the author's research entity, sells brand diagnostics that could use this table.

{{TABLE}}
