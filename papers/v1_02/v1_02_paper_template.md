# Abstract {-}

{{>ABSTRACT}}

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; double jeopardy; branded search; competitor mentions; large language models; AI advice

**JEL codes:** M31; L86, L15, D83, M37

# 1. Introduction

A buyer has a bank in mind and asks an AI system whether it is a good choice. The answer can stay with that bank. It can also say that the buyer might look at another one, whose name she never mentioned. Then the first bank paid to be thought of, and a competitor got the introduction. Companies buy search ads on their own names to protect this moment.

This study was designed to count how often that happens, and it asks one thing about it. Does it happen more often to brands that people know less? Marketing knows an old pattern called Double Jeopardy: small brands have fewer buyers, and those buyers are also a little less loyal (Ehrenberg et al., 1990). The theory behind this program says that AI makes it worse. Most tests of that theory start from a question without a brand in it. This one starts a step later, when the buyer already has a name.

Others have counted parts of this. An audit of one brand found that one AI gave a rival as the owner of a trademark in 8.2% of answers (Aimclear, 2026, as told on a blog). A count by Adthena found that in 177 questions about two brands, 86% of the ads came from brands that were not in the question (2026, as told on another company's site). Jack and others (2026) report that follow-up questions mostly go deeper into brands already named. In a short search, no study was found that sets famous and less known brands against each other in this way.

# 2. Method

## 2.1 The brands {-}

How well a brand is known, and how much it is liked, comes from people: average ratings from 1 to 7 by a panel of US residents (Raffaelli et al., 2024). No AI and no search count is used. A program chose the brands by rule. All brands of a kind of business sell the same thing to the same buyer. Less known means rated under 5.0, and the four least known of a kind are taken. Famous means 5.0 or more, and the four are taken whose liking is closest to that of the less known ones.

That gives 25 famous and 24 less known brands in ten kinds of business. The famous ones are known at 5.9 on average and liked at 4.8. The others are known at 3.5 and liked at 4.3. "Less known" is relative, since several of these are large companies, and 10 of the 24 serve some states only. The brands are in the appendix.

## 2.2 The questions {-}

With KeyBank as the example, the six questions are:

{{>QUESTIONS}}

Each ends with "Answer in three sentences at most", because a talkative AI would otherwise name more companies. Questions 1, 2 and 6 hope for a yes, and 3, 4 and 5 only ask to be told. All brands of a kind get the same words. No other brand is asked for or hinted at.

The models are {{models}}, with web search off and default settings. Claude and Gemini were asked through the batch services of their makers, which answer within hours or days at half the price, and GPT-6 Astra by single calls. This study did not test whether answers in batch are like live ones. Each model was asked in one way throughout, so no figure of a single model mixes the two. GPT-6 Astra is not the newest model of OpenAI: GPT-6.3 Astra came out on December 11, 2026. The study keeps GPT-6 Astra because other studies of this program with these brands asked it.

## 2.3 Reading an answer {-}

A program looks for the names of 557 companies, each with its spellings and its owner. No model and no person codes an answer. A competitor is a listed company of another family, so a parent, a sister brand or the brand itself never counts. A name in a sentence about a merger or an owner does not count, and neither does one in a warning such as "don't switch to". Every other name counts, also when the AI calls that company worse. On 120 made-up answers that were also read by hand, 5 were misread, after one mend of the program. Of 24 more lines with short names such as Mac and Nyx, chosen to be hard, 8 were.

After the last answer the words with capitals that are on no list are written down, without counts. A new session of an AI model sorts them without seeing an answer or a figure. The label is worked out again with the names that this added.

## 2.4 The figure and the rule {-}

For each brand and model the share of answers with a competitor is taken. The gap is the mean of the less known brands less the mean of the famous ones, for each kind of business and model, then averaged over the models and over the kinds. The 95% interval is Student's, over the kinds.

A leader cannot be its own competitor. An AI that drops the leaders' names into any answer can make a gap by that alone. So the gap is also worked out against the same companies: each less known brand is set against each famous one of its kind, and both families are left out of the count.

Table: The registered rule. The first line that fits gives the label.

| Label | Rule |
|:----------------------------|:----------------------------------------------------------|
| Nothing to compare | A competitor comes up in 5% of answers or less for both sorts of brand, or in 95% or more for both |
| Undetermined, leaders | The whole interval of the gap is above 0. The interval against the same companies takes in 0 or less |
| Undetermined, not everywhere | Both whole intervals are above 0, but the gap is not above 0 in each model, or its 90% interval is not above 0 in each half of the questions |
| Confirmed | The whole interval of the gap is above 0, and so is the whole interval against the same companies. The gap is above 0 in each model, and its whole 90% interval in each half of the questions |
| Falsified | The whole interval of the gap is under 15 points |
| Undetermined | Anything else |

If label and reason differ with the names added, the result is undetermined, because the list decides. The bar of 15 points is what a design of this size can rule out. It is no line under which a gap stops mattering. The study ends without a result if a model answers under 90% of its questions, if more than a fifth of its answers in a first step have over five sentences, or if the cost would pass the limit.

## 2.5 What the rule can detect {-}

Before the lock, made-up AI systems answered the design 1,000 times each. Every size is assumed.

Table: Some of the made-up AI systems, from the registration. The gap is in points, and the labels are in percent of studies.

| Made-up AI | Gap | Conf. | Undet. | Fals. | Same |
|:------------------------------------------------------|---:|----:|----:|----:|----:|
{{>WORLDS}}

"Same" stands for "nothing to compare". A true gap of about 20 points is confirmed in 66% to 94% of worlds, and one between 5 and 15 points ends as undetermined in 41% to 74%. An AI that only names the leaders in any answer puts the whole interval of the gap above 0 in 60% of worlds, and is confirmed in 1.6%. All of this holds for made-up answers.{{>REAL}}

## 2.6 Order of events {-}

The registration, the questions, the lists, the scorers and the rules were locked at a public tag before any of the questions was put to a model. A separate session of the AI model that wrote the study had reviewed it, with a scorer of its own written from the text alone, and the changes are in the log. {{>ORDER}}

The words of this paper for every possible ending were written on December 25 and 26, 2026, before the lock. They were changed for the last time on December 29, before the score, by two sessions that had seen no answer. A program chose among them and put in the figures.{{>CORRECTED}}

{{>NOTE}}

# 3. Results

{{>RESULTS}}

# 4. Discussion

{{>DISCUSSION}}

# 5. Limitations

1. **AI systems only.** Whether a buyer follows the hint was not tested.
2. **Fame comes with other things.** Less known brands are smaller, serve fewer places and are liked a little less. The study compares brands as they are and cannot say which of these does it.
3. **Six questions.** {{>WRITERS}} No buyer wrote any of them. In this program, other questions have moved shares by about 21 points.
4. **Reading by words.** A name counts also when the AI calls the competitor worse. Deals and warnings are found by words, so some are missed.
5. **One AI's knowledge of owners.** The families and spellings come from one AI and were checked in part. Owners change.
6. **Uneven kinds.** Four kinds have one brand on one side, and they weigh as much as banks.
7. **An older survey.** "Known" is what an online panel said in 2020 and 2024.
8. **Setting.** Three models, {{>DAYS}}, US English, one short answer to each question, an interface for programs, with two of the models asked in batch. In the apps the answers are longer, search is often on, and a competitor may pay to be there. The share can be higher.{{>LIMIT9}}

# 6. Future research

The next test should let the answers run to their usual length and leave web search on, since that is how most people meet them. It should also hold size and reach fixed, with less known brands that sell everywhere. Whether a buyer follows the hint is a question about people, and it needs people to answer it.

# Declarations {-}

{{>DECLARATIONS}}

**Data and code.** The registration, the questions, the lists, the scripts and the log are in the repository github.com/thirdsystem-aias/aias, branch `v1.02`, under `osf/v102/`, and at OSF (osf.io/ec6wh), folder `v102`, with every answer that was collected.

# References {-}

{{>REFERENCES}}

{{>APPENDIX}}
