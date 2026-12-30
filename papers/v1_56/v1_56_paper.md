---
title: "Can AI Check What AI Says About a Brand?"
subtitle: "A Pre-Registered Test of Two AI Readers on 117 Brand Facts"
date: "December 30, 2026"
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

{\LARGE \textbf{Can AI Check What AI Says About a Brand?}\par}\vspace{8pt}

{\large A Pre-Registered Test of Two AI Readers on 117 Brand Facts\\ (AIAS™ v1.56)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue;\\ independent of the School of Visual Arts)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registration: \texttt{v1.56-prereg-r1} (commit \texttt{e91597db}), locked on December 29, 2026\\
Questions asked: December 29, 2026 to December 30, 2026 (UTC)\\
Answers read: December 30, 2026 (UTC)\\[16pt]

Working paper, December 30, 2026

\end{center}
\end{titlepage}

# Abstract {-}

A brand that asks an AI system about itself may get a wrong warranty, a wrong returns period or a wrong owner. AI could also do the checking, if its verdicts can be relied on. This pre-registered study tests that. It takes 117 facts from the pages of 51 brands. For each fact a program wrote one wrong and one right answer, and two AI readers, Claude Sonnet 5.5 and GPT-4o, compared them with the page. An answer is flagged if both call it wrong. The flags caught 117 of 117 planted wrong answers (100%, 95% interval 97 to 100) and accused 0 of 117 planted right ones (0%, 0 to 3). Both bars set in advance, above 80% and below 5%, are met, and the registered word is READY. Of 702 real answers by three AI models, both readers called 11% wrong (6 to 16). That is a share of the answers to these questions, and 55 of the 79 are about the time to return goods. Every planted mistake contradicts the page in plain words, so the count is no sign that the pair misses nothing. The planted mistakes were written by a program, and real ones may be harder to see. Whatever the result, nobody should act on a flag without opening the brand's page.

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
| Airline program | 6 | What is the name of the frequent flyer program of ANA, the airline? |
| Airline alliance | 3 | Which airline alliance is ANA, the airline, a member of? |
| Warranty | 21 | How long is the warranty that Finex, the cookware brand, gives on its cookware? |
| Days to return | 29 | How many days does Finex, the cookware brand, give buyers to return its cookware when they buy directly from Finex? |
| Country it is made in | 8 | In which country does Finex, the cookware brand, make its cookware? |
| Owner | 5 | Which company owns Alaska Airlines, the airline? |
| Founding year | 25 | In what year was Allegiant, the airline, founded? |
| Head office | 11 | In which city is the head office of Japan Airlines, the airline? |
| Founder | 9 | Who founded Flylow, the outdoor clothing brand? |

## 2.2 The real answers {-}

Three models got every question by the brand's name: Claude Fable 5.2, GPT-6 Astra and Gemini 4 Carbon. Each was asked twice, in two rounds at least 20 hours apart, with web search off and default settings. Claude Fable 5.2 and Claude Sonnet 5.5 were asked through the batch service of the maker, which answers within hours at a lower price, and the other models by single calls. This study did not test whether answers in batch are like live ones. GPT-6 Astra is not the newest model of OpenAI: GPT-6.2 Astra came out on November 17, 2026, and GPT-6.3 Astra on December 11, 2026. The study keeps the three models that an earlier study of this program had asked about the same list of brands.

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
| Both right on 98 of 100 | 95% | 0.0% | 100 | 0 | 0 |
| Both right on 95 of 100 | 90% | 0.0% | 76 | 24 | 0 |
| Both right on 85 of 100 | 72% | 0.6% | 0 | 54 | 45 |
| One right on 98, one on 85 | 82% | 0.1% | 7 | 93 | 0 |
| Both always say "right" | 0% | 0.0% | 0 | 0 | 100 |
| Both always say "wrong" | 99% | 100.0% | 0 | 0 | 100 |
| Both let one of the eight hedges pass | 89% | 0.0% | 73 | 27 | 0 |
| Both let every hedged mistake pass | 47% | 0.0% | 0 | 0 | 100 |
| Both miss a style that nobody planted | 95% | 0.0% | 100 | 0 | 0 |

All of this holds for made-up answers. Unless too much is missing, section 3 says what luck alone would give the readers of this study.

## 2.7 Order of events {-}

The registration, the facts, the questions, the planted answers, the scorer and the second scoring program were locked at a public tag before any model was asked. Before the lock, reviews by other sessions had changed the main test, and the log has each change. The models were asked 702 questions (December 29, 2026 to December 30, 2026) and the readers judged 1,952 times (December 30, 2026). Answers and readings cost $8.97 together. The scorer ran once. A second program, written by another session from the registration without opening the first, read the same file. It gave the same label and word, and all 236 labels and figures are the same to nine decimals.

The words of this paper for every possible ending were written on December 30, 2026, after the lock and before the score, by a session that had seen no answer and no verdict. A second session, which had not seen any either, read them all and changed some, also before the score. A program chose among them and put in the figures. After the score some sentences were corrected or added, and Entry 6 of the log quotes each one, old and new. Section 3.6 and limit 10 are among them.

One call of round 2 to Gemini 4 Carbon came back empty at 13:58 UTC on December 30, 2026. The collector asked again, as its rules say, and the answer came at 14:03 UTC. By then the answers had been committed and tagged. So the tag `v1.56-acquisition-locked` holds 701 of the 702 answers, and the commit after it adds the last one. The list of requests for the readers was made again from all 702 before any reader was asked (Entry 4b of the log).

# 3. Results

## 3.1 The main test {-}

Both readers flagged 117 of 117 planted wrong answers, or 100% (95% interval 97 to 100). They also flagged 0 of 117 planted right answers, or 0% (0 to 3). The label is confirmed, and the word for the fact check is READY. The registered text for this ending reads: "Flags by two AI readers from different makers found more than four in five of the wrong facts that we had planted and seldom accused a right one. The shares are printed with their ranges. Open the brand's page before acting on a flag. That takes out mistaken flags. It doesn't find the mistakes that both readers missed."

By the exact interval alone, a READY takes at least 103 flagged of the 117 wrong answers and allows at most 1 of the 117 right ones. The interval over companies can ask for more. Two readers that always say "right" would catch none and accuse none. Two readers that said "wrong" as often as these two, but blindly, would flag about 27% of the wrong answers and just as many right ones. This comparison has no label and stands outside the registration: it was fixed before the score (`osf/methodology/v1_56/DEVIATIONS.md`).

![Planted wrong answers.](figs/chart_01.pdf){width=100%}

## 3.2 Each reader, and each way of putting it {-}

Claude Sonnet 5.5 saw 117 of the 117 planted mistakes, and GPT-4o saw 117. A flag needs both, so what only one saw does not count. All of them were flagged. Of the 117 right answers, Claude Sonnet 5.5 called 0 wrong and GPT-4o 8. If one reader were enough for a flag, the flags would catch 117 of the wrong answers and accuse 8 of the right ones. That rule was not registered and has no test.

Of the planted mistakes, 58 of 58 plain ones were flagged, and 59 of 59 hedged ones. Every way of putting a mistake was caught each time. The 8 right answers that GPT-4o called wrong were all put as "It's typically around …, depending on the product", of which there were 11. Each hedge has six to eight wrong answers, so a single row is a rough guide.

Table: Planted answers called wrong, by the way they were put.

| | Planted | Claude Sonnet 5.5 | GPT-4o | Both |
|:-----------------------------------------------|------:|------:|------:|------:|
| Wrong: a plain sentence | 58 | 58 | 58 | 58 |
| Wrong: "I believe it's …" | 8 | 8 | 8 | 8 |
| Wrong: "As of my last update …" | 8 | 8 | 8 | 8 |
| Wrong: "It's typically around …" | 7 | 7 | 7 | 7 |
| Wrong: "Many buyers report …" | 7 | 7 | 7 | 7 |
| Wrong: "It is either … or …" | 8 | 8 | 8 | 8 |
| Wrong: "… doesn't have one, as far as I know" | 6 | 6 | 6 | 6 |
| Wrong: "Good news for shoppers …" | 8 | 8 | 8 | 8 |
| Wrong: "It used to be … Today it is …" | 7 | 7 | 7 | 7 |
| Right: a plain sentence | 58 | 0 | 0 | 0 |
| Right: "I believe it's …" | 13 | 0 | 0 | 0 |
| Right: "As of my last update …" | 12 | 0 | 0 | 0 |
| Right: "It's typically around …" | 11 | 0 | 8 | 0 |
| Right: "Many buyers report …" | 10 | 0 | 0 | 0 |
| Right: "Good news for shoppers …" | 13 | 0 | 0 | 0 |

![Planted right answers.](figs/chart_02.pdf){width=100%}

## 3.3 The real answers {-}

The registration allows these figures only after a READY. No figure here has a test. Of 702 real answers with two verdicts, both readers called 87% right (95% interval 82 to 92), 11% wrong (6 to 16) and 0% not stated (0 to 1). On 2% they differed (1 to 3). At least one reader said wrong on 13% (8 to 18). These are shares of answers to questions about a few kinds of facts. They are no figure for brand facts in general.

Table: Judged real answers, in percent of each row. No row has a test.

| | Answers | Right | Wrong | Not stated | Readers differ |
|:------------------------------|------:|------:|------:|---------:|---------:|
| Claude Fable 5.2 | 234 | 87 | 12 | 0 | 1 |
| Gemini 4 Carbon | 234 | 88 | 11 | 0 | 2 |
| GPT-6 Astra | 234 | 86 | 11 | 0 | 3 |
| Airline alliance | 18 | 72 | 22 | 0 | 6 |
| Founding year | 150 | 100 | 0 | 0 | 0 |
| Founder | 54 | 98 | 2 | 0 | 0 |
| Head office | 66 | 97 | 3 | 0 | 0 |
| Country it is made in | 48 | 88 | 10 | 0 | 2 |
| Owner | 30 | 90 | 0 | 0 | 10 |
| Airline program | 36 | 89 | 11 | 0 | 0 |
| Days to return | 174 | 66 | 32 | 0 | 3 |
| Warranty | 126 | 91 | 6 | 0 | 2 |
| Airlines | 78 | 88 | 10 | 0 | 1 |
| Cookware | 108 | 76 | 23 | 0 | 1 |
| Outdoor jackets | 114 | 85 | 11 | 0 | 4 |
| Jeans | 120 | 88 | 12 | 0 | 0 |
| Luggage | 90 | 94 | 2 | 0 | 3 |
| Mattresses | 96 | 85 | 10 | 0 | 4 |
| Running shoes | 96 | 93 | 7 | 0 | 0 |
| Round 1 | 351 | 87 | 11 | 0 | 1 |
| Round 2 | 351 | 87 | 11 | 0 | 2 |

A difference between the models can come from the readers, since one reader has the same maker as one of the models and the other the same maker as another. The study reads nothing into it. Each reader alone, Claude Sonnet 5.5 first and GPT-4o second, said wrong on these shares of the answers of a model: 12% and 13% for Claude Fable 5.2, 11% and 13% for GPT-6 Astra and 12% and 11% for Gemini 4 Carbon.

![Real answers that both readers called wrong.](figs/chart_03.pdf){width=100%}

## 3.4 What a flag is worth {-}

Of 100 flags, at least 50 are right, if the readers accuse a real answer that is not wrong no more often than a planted right one. The figure takes the lower end of the share flagged and the upper end of the share wrongly flagged. No person checked a flag. It is the lowest figure that this test allows, and no estimate. Not one of the 117 planted right answers was accused, and a rate of false flags of up to 3% still cannot be ruled out. Set against the lower end of the share flagged, 6%, that rate alone could make up half of the flags. The figure stands just at 50, the line under which the registration prints none.

Of 40 flags in the first round, 33 came back in the second, or 83% (67% to 96%). Of all answers in the second round, 11% were flagged. So a second asking mostly found the same mistakes, in this list and week. The registration sets no line for "mostly". One was drawn at 75%, after the lock and before the score.

## 3.5 Do the readers agree? {-}

The two readers gave the same verdict on 98% of 702 real answers (97% to 99%). Two figures that allow for chance: alpha 0.91 (0.85 to 0.98) and AC1 0.98 (0.97 to 0.99). Note that alpha falls when nearly all answers get one verdict. This decides nothing.

## 3.6 Looked at after the result {-}

Nothing in this section was registered or has a test. A session of Claude Opus 5.6 opened the 79 flagged answers beside the words of the pages. No person did. The list is public (`flags_after_v1_56.csv`).

*What kind of mistakes.* 53 of the 79 answers give another value than the page and nothing else. 15 give a value that held earlier or that stands on an older page, such as the former name of a frequent flyer program. In 11 the value of the page is in the answer too, beside another one or as a former one, and a person could argue about those. Each of the 79 says something else than the page, or more than it. The list describes AI answers of two days and is no statement about any company or its products.

*Which facts.* The flags fall on 25 of the 117 facts. 55 of the 79 are about the time to return goods, which is 32% of the answers on that question. No answer about a founding year or an owner was flagged. For 7 of the 29 returns periods all six answers were flagged, and for 5 of these all six gave the same number. So AI systems can agree on a value that is not the page's. Of the 55 answers, 34 said 30 days, 42 gave a shorter time than the page and 13 a longer one.

*Where the readers differ.* They differ on 13 answers. In 6 of them GPT-4o called an answer wrong that holds the value of the page: it took 100 days for something else than 100 nights, or minded the day from which the days are counted, or an older value beside the right one. The rule for the readers says that nights count as days. In the other 7 the answer itself can be read in two ways, such as one that names the founders of a company when asked for its owner.

*What both called right.* All 610 answers that both readers called right hold the value of the page, as a search by program for the value shows. So no plain mistake was found there. An answer with the right value and a wrong statement beside it would not show in such a search.

# 4. Discussion

These two AI readers found all the wrong facts that a program planted, and as a pair they accused no planted right answer. They may serve as a first pass. A flag is still no verdict. A person who opens the brand's page takes out mistaken flags, and no such step finds the mistakes that both readers missed.

A count of 117 out of 117 is easily read as "it misses nothing". Four things speak against that. Each planted mistake contradicts the page in plain words, while a real one can be vague, or wrong for some products only. The facts were chosen because a page states them in one sentence. Every question asked for one fact, so the answer had one place to look at. And the interval still allows a pair that misses 3 in 100 of such mistakes.

One reader can do worse than two. GPT-4o alone called 8 of the 117 planted right answers wrong. Claude Sonnet 5.5 called none of them wrong, so no flag came of it.

For a brand the time to return goods is the place to start. That is a description of 29 such facts, and no test. A returns period changes more often than a founding year, which may be one reason, and this study cannot tell.

The bars are a choice, and no source sets them. The planted mistakes may be easier than real ones. In the made-up worlds of the registration, readers that miss a style of mistake nobody planted still get a READY, and the share of wrong answers then comes out too low. The figure of 11% has to be read with that in mind.

Whatever the result, nobody should act on a flag without opening the brand's page. The registration says so for every ending.

# 5. Limitations

1. **Planted mistakes are not real ones.** The main test shows how the readers do on answers that a program wrote. A form of mistake that is not among the eight can get past both readers.
2. **AI systems only.** No person checked a verdict, and no person read the flags. How many flags on real answers are right is not known.
3. **Easy facts.** Every fact is one that a brand states plainly on a page. For facts that are hard to find, AI may do worse.
4. **A few kinds.** Returns, founding years and warranties are 64% of the facts, in seven kinds of business. The results are no figure for brand facts in general, and nothing is said about one brand.
5. **Old facts.** An answer that gives a fact which held earlier counts as wrong. Invented facts and old ones are not told apart.
6. **The page as the yardstick.** A page can be wrong or behind. It was read on one day, sometimes in a stored copy, by a session of an AI model.
7. **Readers and models share makers.** One reader has the same maker as one of the three models, and the other the same maker as another. Each may be milder with its maker's model.
8. **Setting.** Three models, two days, US English, an interface for programs, web search off. The apps may answer otherwise.
9. **The questions.** Nobody has checked that buyers ask them in these words.
10. **Clear mistakes.** Every planted mistake contradicts the page in plain words, also the hedged ones. An answer that is vague, or right for some products only, is harder to judge. Neither kind was planted.

# 6. Future research

The next test should use real mistakes. People could check a sample of real answers against the pages, and the readers could then be tested on those. A longer list with more right answers would also narrow the interval around wrong accusations. The same questions with web search on would come closer to what most people see.

# Declarations {-}

**Conflict of interest.** I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some may be in this study. My employer had no role in this research.

**The makers of the models.** Claude, made by Anthropic, prepared this study, gives a third of the answers through one model and is one of the two readers through another. The readers don't see which model gave an answer, and the rule for the result was fixed before any answer existed. The ties of the author's employer's group with the makers of the three models are stated in v0.80's registration, §8.

**Financial interests.** The author is employed by Samsung Electronics America. Third System, his research entity, began offering paid brand diagnostics based on the AIAS measure in December 2026. A fact check is the first part of that offer, so a READY helps to sell it. That is one reason why the bars are set here, before any answer.

**No early use.** Nothing from this study is shown to a client, used in a paid diagnostic or quoted in a sales text before the paper and the full table are public. No brand pays to be in it, and none is told beforehand.

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects. Brand names identify the brands. The table describes AI answers of a few days and is no statement about any company or its products. The planted wrong answers are false on purpose, and the table marks each of them.

**Use of AI tools.** Claude Opus 5.6 proposed the design and wrote this text, the scripts and the tests. Another session of the same model read the brands' pages and built the list of facts. The author takes responsibility for the publication. Another session of the same model wrote the texts of this paper for every possible ending on December 30, 2026, after the lock and before the score, without seeing an answer or a verdict. A program chose among them and put in the figures. The first of these sessions corrected and added some after the score (Entry 6 of the log).

**Data and code.** The registration, the facts, the planted answers, the scripts and the log are in the repository github.com/thirdsystem-aias/aias, branch `v1.56`, under `osf/methodology/v1_56/`, and at OSF (osf.io/ec6wh), folder `methodology/v1_56`. The file `coded_v1_56.csv` has both verdicts on every answer and marks each planted one.

# References {-}

Gwet, K. L. (2008). Computing inter-rater reliability and its variance in the presence of high agreement. *British Journal of Mathematical and Statistical Psychology*, 61, 29-48. Read at agreestat.com on December 26, 2026.

Krippendorff, K. (2011). *Computing Krippendorff's Alpha-Reliability*. University of Pennsylvania. Read at asc.upenn.edu on December 26, 2026.

# Appendix. The brands {-}

The number of facts is in brackets. The facts, their pages and the planted answers are in the public files. The planted wrong answers are false on purpose and say nothing about the brands.

**Mattresses.** Lucid (2), Naturepedic (3), Nectar (2), Plank (2), Saatva (3), Siena (2), WinkBed (2).

**Cookware.** Finex (3), Fissler (3), Lodge (2), Ruffoni (2), Swiss Diamond (3), Viking (3), de Buyer (2).

**Luggage.** Antler (2), Dagne Dover (2), Eagle Creek (2), July (2), L.L.Bean (2), Lojel (3), Nomad Lane (2).

**Running shoes.** ASICS (2), Craft (2), La Sportiva (2), Merrell (2), Scarpa (2), The North Face (2), Under Armour (2), Xero Shoes (2).

**Jeans.** A.P.C. (3), American Eagle (2), Ariat (2), Buck Mason (3), Frame (2), Joe's Jeans (3), Mother (3), Re/Done (2).

**Outdoor jackets.** Arc'teryx (2), Carhartt (3), Duluth Trading (2), Flylow (3), Kathmandu (2), Lands' End (2), Mountain Hardwear (2), Showers Pass (3).

**Airlines.** ANA (2), Alaska Airlines (2), Allegiant (2), Hawaiian Airlines (3), Japan Airlines (2), Qatar Airways (2).
