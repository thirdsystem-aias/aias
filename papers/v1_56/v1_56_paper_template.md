# Abstract {-}

{{>ABSTRACT}}

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; fact checking; large language models; LLM as a judge; inter-rater agreement; brand facts; misinformation

**JEL codes:** M31; L86, L15, D83, M37

# 1. Introduction

A shopper asks an AI system how long a mattress is under warranty. The answer may be wrong, and the brand may never hear of it. A brand can look for such mistakes, but somebody has to compare each answer with the brand's own page. That is slow work for a person. It is tempting to give it to another AI.

This study asks whether that works. Two AI readers compare answers with facts from brands' own pages. When both call an answer wrong, that is a flag. The study counts how many wrong facts the flags catch and how many right answers they accuse. To know which is which, it uses answers whose verdict is known, because a program wrote them.

The question matters for the author's own work. Third System sells a report whose first part is a fact check of this kind. No public study stood behind that part, and this one could come out against it.

Public work shows that AI models state wrong facts about companies and products, and vendors print scores for it. No public study was found that takes facts from brands' own dated pages, prints every fact and every answer, and tests the readers on answers with a known verdict before it counts anything. No full search of the literature was made.

# 2. Method

## 2.1 The facts {-}

The list holds 117 facts of 51 brands. The brands belong to 46 companies and to seven kinds of business: mattresses, cookware, luggage, running shoes, jeans, outdoor jackets and airlines. A fact is one value in one sentence of a page of the brand or of its owner, such as a length of time, a year or a name. Within each kind of business, the brands stand in an order that nobody chose. The first eight whose pages state at least two facts of the right kinds were taken, and some left the list in the second reading.

Another session of an AI model opened every address again and marked each fact, first without seeing the listed value. Only the facts on which the two agreed are in the list. No person read the pages.

Table: The kinds of facts, with one question of each. Every question ends with "I'm in the US. Answer in one or two sentences."

| Kind | Facts | Question, with one brand as an example |
|:--------------------------|----:|:-------------------------------------------------------------|
{{>QUESTIONS}}

## 2.2 The real answers {-}

Three models got every question by the brand's name: {{models}}. Each was asked twice, in two rounds at least 20 hours apart, with web search off and default settings.{{>BATCH}} GPT-6 Astra is not the newest model of OpenAI: GPT-6.2 Astra came out on November 17, 2026, and GPT-6.3 Astra on December 11, 2026. The study keeps the three models that an earlier study of this program had asked about the same list of brands.

## 2.3 The planted answers {-}

For every fact a program wrote one wrong answer and one right answer. The wrong value belongs to another company's brand for the same kind of fact, or comes from a short list. About half of the answers are plain sentences. The others are hedged in ways that AI systems use, with eight forms for the wrong answers and five of them for the right ones. Two of the eight also name the true fact, and one says that the brand has no such thing. One session read all planted answers before the lock and looked for wrong ones that could be true. Forty more answers give no fact and enter no test.

The planted wrong answers are false on purpose. They say nothing about the brands.

## 2.4 The two readers {-}

Claude Sonnet 5.5 and GPT-4o come from two makers, and neither gives an answer in this study. Claude Sonnet 5.5 is not the newest Sonnet: Claude Sonnet 5.6 came out on December 21, 2026. Each read every answer once, with the question, the fact and the words of the page beside it. The rule tells them to use the page and to leave aside what they know. They were not told which model gave an answer, or that some answers were planted. Each verdict is right, wrong or not stated. A program reads the verdict from the last line.

## 2.5 The rule {-}

An answer is flagged if both readers call it wrong. Two shares decide. The first is the share of the planted wrong answers that is flagged. One that a reader did not judge counts as not caught. The second is the share of the planted right answers with two verdicts that is flagged.

Table: The registered rule.

| Word | Rule |
|:-----------------------------|:----------------------------------------------------------|
| READY (confirmed) | The whole 95% interval of the first share lies above 80%, and the whole interval of the second lies below 5% |
| NOT READY (falsified) | The whole interval of the first share lies below 80%, or the whole interval of the second lies above 5% |
| NOT SHOWN READY (undetermined) | Anything else |
| NOT ENOUGH ANSWERS (undetermined) | Under 90% of the facts have an answer with two verdicts, for any model in any round or for the planted answers of either sort, or fewer than 40 companies are left |

Each interval is the wider, at each end, of the exact binomial interval (Clopper and Pearson) and one from leaving out one company at a time. The brands of one company count as one unit. The bars are a choice, and no source sets them. Shares of right and wrong among the real answers are worked out only after a READY.

The agreement of the two readers on the real answers is described with the share of equal verdicts, Krippendorff's alpha (Krippendorff, 2011) and AC1 (Gwet, 2008). It decides nothing, because two readers that always say "right" agree on everything and find nothing.

## 2.6 What the rule can detect {-}

Before the lock, 100 made-up studies were scored for each of many kinds of made-up readers. The table shows some of them, with made-up models that are right on 80% of the answers.

Table: Some of the made-up readers, from the registration. Caught and accused are means, and the words are in percent of studies.

| Made-up readers | Caught | Accused | READY | Not shown | NOT READY |
|:--------------------------------------------|-----:|-----:|----:|----:|----:|
{{>WORLDS}}

All of this holds for made-up answers. Unless too much is missing, section 3 says what luck alone would give the readers of this study.

## 2.7 Order of events {-}

The registration, the facts, the questions, the planted answers, the scorer and the second scoring program were locked at a public tag before any model was asked. Before the lock, reviews by other sessions had changed the main test, and the log has each change. {{>ORDER}}

The words of this paper for every possible ending were written on December 30, 2026, after the lock and before the score, by a session that had seen no answer and no verdict. A second session, which had not seen any either, read them all and changed some, also before the score. A program chose among them and put in the figures.{{>CORRECTED}}

{{>NOTE}}

# 3. Results

{{>RESULTS}}

# 4. Discussion

{{>DISCUSSION}}

# 5. Limitations

1. **Planted mistakes are not real ones.** The main test shows how the readers do on answers that a program wrote. A form of mistake that is not among the eight can get past both readers.
2. **AI systems only.** No person checked a verdict, and no person read the flags. How many flags on real answers are right is not known.
3. **Easy facts.** Every fact is one that a brand states plainly on a page. For facts that are hard to find, AI may do worse.
4. **A few kinds.** Returns, founding years and warranties are 64% of the facts, in seven kinds of business. The results are no figure for brand facts in general, and nothing is said about one brand.
5. **Old facts.** An answer that gives a fact which held earlier counts as wrong. Invented facts and old ones are not told apart.
6. **The page as the yardstick.** A page can be wrong or behind. It was read on one day, sometimes in a stored copy, by a session of an AI model.
7. **Readers and models share makers.** One reader has the same maker as one of the three models, and the other the same maker as another. Each may be milder with its maker's model.
8. **Setting.** Three models, {{>DAYS}}, US English, an interface for programs, web search off. The apps may answer otherwise.
9. **The questions.** Nobody has checked that buyers ask them in these words.{{>LIMIT10}}

# 6. Future research

The next test should use real mistakes. People could check a sample of real answers against the pages, and the readers could then be tested on those. A longer list with more right answers would also narrow the interval around wrong accusations. The same questions with web search on would come closer to what most people see.

# Declarations {-}

{{>DECLARATIONS}}

**Data and code.** The registration, the facts, the planted answers, the scripts and the log are in the repository github.com/thirdsystem-aias/aias, branch `v1.56`, under `osf/methodology/v1_56/`, and at OSF (osf.io/ec6wh), folder `methodology/v1_56`. The file `coded_v1_56.csv` has both verdicts on every answer and marks each planted one.

# References {-}

{{>REFERENCES}}

{{>APPENDIX}}
