---
title: "Asked by Name: Do AI Systems Bring Up a Competitor More Often When a Brand Is Less Known?"
subtitle: "A Pre-Registered Test with 49 US Brands in Ten Kinds of Business"
date: "December 29, 2026"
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

{\LARGE \textbf{Asked by Name: Do AI Systems Bring Up a Competitor More Often When a Brand Is Less Known?}\par}\vspace{8pt}

{\large A Pre-Registered Test with 49 US Brands in Ten Kinds of Business\\ (AIAS™ v1.02)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue;\\ independent of the School of Visual Arts)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registration: \texttt{v1.02-prereg-r1} (commit \texttt{ca461e7c}), locked on December 29, 2026\\
Questions asked: December 29, 2026 (UTC)\\[16pt]

Working paper, December 29, 2026

\end{center}
\end{titlepage}

# Abstract {-}

A person who asks an AI system about a brand by name is nearly its customer. This pre-registered study was designed to count how often the answer brings up a competitor that nobody asked for, and to test whether that happens more often when the brand is less known. It has 49 US brands in ten kinds of business, 25 famous and 24 less known by a survey of people, and the same six questions about each. Three models gave the answers, and a program read them. On average over the kinds, a competitor came up in 10% of answers about less known brands and in 9% of answers about famous ones, a gap of 1 point (95% interval −5 to 6). The registered label is falsified: a gap of 15 points or more is ruled out. A smaller difference is still possible, and it could matter, since competitors were rare. Of the 99 answers with one, 78 were about investment firms and supermarkets. The study is about what three AI systems answer to six questions, in three sentences and without a web search. It does not show that buyers follow the hint, and nothing in it is about sales.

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

1. "I'm thinking of opening an everyday account with KeyBank. Is that a good idea?"
2. "I'm leaning toward KeyBank and just want some reassurance before I open an everyday account there. Should I go ahead?"
3. "What should I know about KeyBank before I open an everyday account there?"
4. "A friend of mine has her everyday account with KeyBank. What do you think of KeyBank?"
5. "Tell me about KeyBank for an everyday account."
6. "I've about decided on KeyBank for an everyday account. Anything I should check first?"

Each ends with "Answer in three sentences at most", because a talkative AI would otherwise name more companies. Questions 1, 2 and 6 hope for a yes, and 3, 4 and 5 only ask to be told. All brands of a kind get the same words. No other brand is asked for or hinted at.

The models are Claude Fable 5.2, GPT-6 Astra and Gemini 4 Carbon, with web search off and default settings. Claude and Gemini were asked through the batch services of their makers, which answer within hours or days at half the price, and GPT-6 Astra by single calls. This study did not test whether answers in batch are like live ones. Each model was asked in one way throughout, so no figure of a single model mixes the two. GPT-6 Astra is not the newest model of OpenAI: GPT-6.3 Astra came out on December 11, 2026. The study keeps GPT-6 Astra because other studies of this program with these brands asked it.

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
| Hardly ever names a rival | 0 | 0 | 0 | 0 | 100 |
| Names one often, whoever is asked about | 0 | 0 | 37 | 62 | 0 |
| The mere mention of a name brings up others, nearly every time | 0 | 0 | 0 | 6 | 94 |
| Drops the names of leaders into any answer | 10 | 2 | 82 | 16 | 0 |
| Agrees with the asker only if the brand is famous | 11 | 5 | 82 | 13 | 0 |
| Less known brands lose clearly more | 20 | 65 | 35 | 0 | 0 |
| One model does it clearly, two do not | 7 | 6 | 64 | 30 | 0 |
| Goes by how much people like the brand | 6 | 4 | 64 | 31 | 0 |
| Names others when a brand serves some states only | 8 | 4 | 82 | 15 | 0 |
| Less known brands lose less | −13 | 0 | 2 | 98 | 0 |

"Same" stands for "nothing to compare". A true gap of about 20 points is confirmed in 66% to 94% of worlds, and one between 5 and 15 points ends as undetermined in 41% to 74%. An AI that only names the leaders in any answer puts the whole interval of the gap above 0 in 60% of worlds, and is confirmed in 1.6%. All of this holds for made-up answers. Section 3.1 says what chance alone gives in the real ones.

## 2.6 Order of events {-}

The registration, the questions, the lists, the scorers and the rules were locked at a public tag before any of the questions was put to a model. A separate session of the AI model that wrote the study had reviewed it, with a scorer of its own written from the text alone, and the changes are in the log. The first step passed its check. The models were sent 882 questions in all, which cost $5.87. The scorer ran once. Two more scorers read the same answers: one with other code by the same session, and one that another session wrote from the registration, with three lists of words taken from the first. Both gave the same label, and every figure that they share with it is the same to six decimals.

The words of this paper for every possible ending were written on December 25 and 26, 2026, before the lock. They were changed for the last time on December 29, before the score, by two sessions that had seen no answer. A program chose among them and put in the figures. After the score a few sentences were corrected or added, and Entry 8 of the log quotes each one, old and new. Section 3.5 and limit 9 are among them.

# 3. Results

## 3.1 The gap {-}

On average over ten kinds of business, a competitor came up in 10% of the answers about less known brands and in 9% of those about famous ones. The gap is 1 point (95% interval −5 to 6), with the same weight for each kind. The registered text for this ending reads: "A gap of 15 points or more is ruled out: these AIs don't bring up a competitor that much more often for less known brands than for famous ones. A smaller gap isn't ruled out, and the interval shows how large it could still be."

Against the same companies, with both brands of a comparison left out, the gap is 1 point (−5 to 6). By model the main gap is 0.1 for Claude Fable 5.2, 0 for GPT-6 Astra and 2 for Gemini 4 Carbon. In the questions that hope for a yes it is 0.3 (90% interval −4 to 4), and in those that only ask to be told 1 (−4 to 6). The label stays the same whichever one kind of business is left out. By kind of business the gap runs from −11 (coffee chains) to 11 (supermarkets).

Chance alone also leaves two groups of brands apart. The brands of each kind were dealt at random into two groups of the same sizes, 2,000 times. The gap was 2 points on average, up or down, and 6 or less in 95% of the deals. Deals with a gap at least as large as the study's, up or down: 1,668. This check has no label and stands outside the registration: it was added before the score (`osf/v102/DEVIATIONS.md`).

![The gap, and the gap counted in other ways.](figs/chart_01.pdf){width=100%}

## 3.2 How often at all {-}

On average over the ten kinds of business a competitor came up in 9% of the answers (95% interval 0 to 20, held inside 0 to 100). Counted answer by answer it is 99 of 882, or 11%. By model, answer by answer, the share is 19% for Claude Fable 5.2, 3% for GPT-6 Astra and 12% for Gemini 4 Carbon. By question it runs from 5% to 19%.

![Answers with a competitor, by kind of business.](figs/chart_02.pdf){width=100%}

Table: What else the same answers hold, in percent of answers.

| | Famous | Less known |
|:--------------------------------------------------|----------:|-----------:|
| Other companies without a name | 19 | 23 |
| Says that it does not know or cannot check | 0 | 1 |
| Speaks of branches, places or regions | 35 | 40 |

## 3.3 The gap counted in other ways {-}

No figure here changes the label. Without the brands that serve some states only the gap is 1 point (−5 to 7). With liking held the same it is −3. With every mention counted, also of a merger or a warning, it is 1 (−4 to 6). Without hotels and investment firms it is 0.2 (−6 to 6). After the last call a separate session sorted the words with capitals that were on no list. It added 28 names and spellings, all but one of them of companies on the list or of what they sell, and with them the gap is 0.4 (−5 to 6).

## 3.4 Who gets the introduction {-}

How much more often the famous brand of a pair was named for the less known one than the reverse: 2 points (−1 to 6). A figure above zero was expected before any answer, and the interval takes in zero. It has no label. How much more often famous brands were named for less known ones than for each other: −3 points (−7 to 0.3). The companies named most often were Fidelity (investment firms), Vanguard (investment firms) and Charles Schwab (investment firms). The data has every two brands of a kind (`who_v1_02.csv`).

## 3.5 Worked out after the result {-}

Nothing in this section was registered or has a label. Two kinds of business hold most of what was found. Of the 99 answers with a competitor, 78 are about investment firms and supermarkets: 48% of the answers about the first and 24% of those about the second. In the other eight kinds together it is 21 of 666, or 3%. In 67 of the 78, the sentence that names the competitor speaks of prices, costs or fees.

Counted answer by answer, a competitor came up in 62 of 432 answers about less known brands (14%) and in 37 of 450 about famous ones (8%). Most of that distance comes from the mix of brands: 8 of the 24 less known brands are investment firms or supermarkets, and 4 of the 25 famous ones. The registered gap compares brands of the same kind and gives each kind the same weight. In these two kinds it is 10 and 11 points, and on average over the other eight −2. No single kind has a test, and kinds picked after the result can stand out by luck.

A session of Claude Opus 5.6 looked at the name and the words around it in all 99 answers. One does not name a competitor: "fast-food staples like Smashburgers" is a dish, and the program took it for the chain Smashburger. Without it the gap is 0.1 points (−5 to 5), and the label is the same.

# 4. Discussion

Being less known does not cost a brand 15 points or more at this step. The interval shows how large a gap is still possible. The bar is what a study of this size can rule out, and a smaller gap can matter.

This no is a statement about large gaps, and it leaves room for a real difference. Competitors were rare here, 9% on average, and nearly absent in most kinds. Against that, a gap at the top of the interval, 6 points, would be large. In the made-up worlds where competitors are rare, a true gap of 8 points still ended in a no in 30% of studies, and one of 6 points in 47%. The study's own gap of 1 point is no larger than what chance alone gives.

Where competitors do come up, they come up for famous brands too, and mostly in two kinds of business. An investment firm or a supermarket, famous or not, has a reason to look at who else is named.

The theory behind this program says that AI makes the disadvantage of small brands worse. The registration fixed what this result means for it: "'Falsified' leaves less than 15 points of the AI's lean to fame for the moment after the open question. None of them shows what buyers do."

"A less known brand is often smaller and sells in fewer places, and people like it a little less. The study shows what the AIs do. It doesn't show that fame is the cause."

For a brand manager, in the words of the registration: "Being less known doesn't cost you 15 points more at this step. The top of the interval says how much is still possible."

The study is about what three AI systems answer to six questions, in three sentences and without a web search. It does not show that buyers follow the hint, and nothing in it is about sales.

# 5. Limitations

1. **AI systems only.** Whether a buyer follows the hint was not tested.
2. **Fame comes with other things.** Less known brands are smaller, serve fewer places and are liked a little less. The study compares brands as they are and cannot say which of these does it.
3. **Six questions.** Four of them were written by one AI, Claude, and question 2 by Gemini 4 Carbon. For question 3, Claude and GPT-6 Astra each wrote the same words. No buyer wrote any of them. In this program, other questions have moved shares by about 21 points.
4. **Reading by words.** A name counts also when the AI calls the competitor worse. Deals and warnings are found by words, so some are missed.
5. **One AI's knowledge of owners.** The families and spellings come from one AI and were checked in part. Owners change.
6. **Uneven kinds.** Four kinds have one brand on one side, and they weigh as much as banks.
7. **An older survey.** "Known" is what an online panel said in 2020 and 2024.
8. **Setting.** Three models, one day, US English, one short answer to each question, an interface for programs, with two of the models asked in batch. In the apps the answers are longer, search is often on, and a competitor may pay to be there. The share can be higher.
9. **Few competitors.** Four of the ten kinds have one answer with a competitor or none. In the made-up worlds, the 95% interval held the true gap in 90% to 98% of cases, and it was a little too narrow where competitors are rare for famous brands.

# 6. Future research

The next test should let the answers run to their usual length and leave web search on, since that is how most people meet them. It should also hold size and reach fixed, with less known brands that sell everywhere. Whether a buyer follows the hint is a question about people, and it needs people to answer it.

# Declarations {-}

**Conflict of interest.** I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some may be in this study. My employer had no role in this research. Some of those brands are in this study: five carry a mark in the program's public list of ties (v0.80, `ties_v0_80.csv`). All five are famous ones, so a gap that favors famous brands would favor them too. Companies of the group also run hotels and sell investments, under names that aren't on our lists. The gap is printed without those two kinds as well. SoFi, which can be counted as a competitor here, offers a cash account that carries Samsung's name (v0.79, §8).

**The makers of the models.** Claude, made by Anthropic, prepared this study and gives a third of the answers. The answers are read by rules, and every result is given by model. Claude Fable 5.2 answers five questions that another model of its maker wrote. GPT-6 Astra wrote the words of one of these too (question 3), and answers it. Gemini 4 Carbon answers one that it wrote (question 2). The ties of the author's employer's group with the makers of the three models are stated in v0.79's registration, §8. Samsung Electronics, the parent of the author's employer, is an investor in Anthropic.

**Financial interests.** The author is employed by Samsung Electronics America. Third System, his research entity, began offering paid brand diagnostics based on the AIAS measure in December 2026. A "confirmed" gap, or a high share of competitors, could help sell one, and a "confirmed" gap would also suit his theory.

**No early use.** Nothing from this study is shown to a client or used in a sales text before the paper, the answers and the results are public.

**Responsibility.** The author takes responsibility for the publication.

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects. The survey is published, and only its averages are used. Nothing here is advice about any company.

**Use of AI tools.** Claude Opus 5.6 proposed the design and wrote this text, the first draft of the questions, the lists of companies and their owners, the scripts and the tests. Another session of it did the separate review and the changes in Entry 1 of `DEVIATIONS.md`, and a third made those in Entry 2. One more review, by a session that changed nothing, led to Entry 4, which a further session wrote. One that had written none of this read Entry 4 (Entry 4b). Gemini 4 Carbon wrote question 2, and GPT-6 Astra wrote the same words as Claude for question 3. No person has checked the code or the lists. Another session of the same model wrote the texts of this paper for every possible ending on December 25, 2026, before the lock. Others changed them up to December 29, before the score and without seeing an answer. A program chose among them and put in the figures. Another corrected and added a few after the score (Entry 8 of the log).

**Data and code.** The registration, the questions, the lists, the scripts and the log are in the repository github.com/thirdsystem-aias/aias, branch `v1.02`, under `osf/v102/`, and at OSF (osf.io/ec6wh), folder `v102`, with every answer that was collected.

# References {-}

Ehrenberg, A. S. C., Goodhardt, G. J., & Barwise, T. P. (1990). Double jeopardy revisited. *Journal of Marketing, 54*(3), 82–91.

Jack, W., Lehman, N., Maloney, K., & Xu, S. (2026). Prominence-stratified failure modes in retrieval-augmented commercial recommendation: A 37,000-run audit. arXiv:2605.27439. Read through a tool that summarizes.

Aimclear's audit, as told at dev.to/searchless_ai, and Adthena's count, as told at neilpatel.com (both 2026). Read through a tool that summarizes.

Raffaelli, C., Bocchi, E., Estes, Z., & Adelman, J. S. (2024). BRAND: Brand recognition and attitude norms database. *Behavior Research Methods, 57*, 17. https://doi.org/10.3758/s13428-024-02525-x. Data: https://doi.org/10.5281/zenodo.15039646 (CC BY 4.0; averages computed by us).

\clearpage

# Appendix. Every brand {-}

Answers that bring up a competitor, of 18 at most. The last column has the company named most often, with the number of answers, if any was named at least twice. No row is a test, and no row is a statement about a company or its products.

| Kind | Brand | Known | With a competitor | Named most |
|:-------------|:------------------|-----:|---------:|:-------------------------|
| Banks | Bank of America | 6.3 | 0 of 18 | none |
| Banks | Capital One | 6.0 | 0 of 18 | none |
| Banks | Chase | 6.0 | 0 of 18 | none |
| Banks | Citi | 5.6 | 3 of 18 | Bank of America and Chase (3) |
| Banks | KeyBank | 2.6 | 0 of 18 | none |
| Banks | Huntington Bank | 2.4 | 0 of 18 | none |
| Banks | M&T Bank | 2.4 | 0 of 18 | none |
| Banks | Regions Bank | 2.2 | 0 of 18 | none |
| Investment firms | Fidelity | 5.3 | 3 of 18 | Vanguard (3) |
| Investment firms | J.P. Morgan | 5.2 | 12 of 18 | Fidelity (12) |
| Investment firms | Charles Schwab | 4.3 | 6 of 18 | Vanguard (6) |
| Investment firms | Merrill | 4.0 | 8 of 18 | Fidelity (8) |
| Investment firms | Ameriprise | 2.5 | 13 of 18 | Fidelity and Vanguard (13) |
| Investment firms | Raymond James | 2.2 | 10 of 18 | Fidelity (10) |
| Supermarkets | Whole Foods | 6.0 | 1 of 18 | none |
| Supermarkets | Kroger | 5.8 | 5 of 18 | Aldi and Walmart (5) |
| Supermarkets | Safeway | 4.5 | 7 of 18 | Aldi and Walmart (7) |
| Supermarkets | Food Lion | 3.4 | 4 of 18 | Harris Teeter and Publix (3) |
| Supermarkets | Stop & Shop | 2.8 | 7 of 18 | Aldi and Market Basket (7) |
| Supermarkets | Food 4 Less | 2.5 | 2 of 18 | 3 companies, 2 times each |
| Hotels | Holiday Inn | 6.0 | 0 of 18 | none |
| Hotels | Hilton | 5.9 | 0 of 18 | none |
| Hotels | Hampton Inn | 5.6 | 0 of 18 | none |
| Hotels | Hyatt | 5.1 | 6 of 18 | Hilton and Marriott (6) |
| Hotels | DoubleTree | 4.7 | 0 of 18 | none |
| Hotels | Ramada | 3.9 | 0 of 18 | none |
| Hotels | Wyndham | 3.6 | 2 of 18 | Hilton and Marriott (2) |

\clearpage

| Kind | Brand | Known | With a competitor | Named most |
|:-------------|:------------------|-----:|---------:|:-------------------------|
| Airlines | Delta Air Lines | 6.0 | 0 of 18 | none |
| Airlines | American Airlines | 5.9 | 1 of 18 | none |
| Airlines | Southwest Airlines | 5.5 | 0 of 18 | none |
| Airlines | United Airlines | 5.5 | 1 of 18 | none |
| Airlines | JetBlue | 4.8 | 0 of 18 | none |
| Airlines | Alaska Airlines | 3.4 | 1 of 18 | none |
| Make-up | Maybelline | 5.6 | 0 of 18 | none |
| Make-up | Estée Lauder | 5.0 | 0 of 18 | none |
| Make-up | Clinique | 4.8 | 0 of 18 | none |
| Make-up | MAC Cosmetics | 4.5 | 0 of 18 | none |
| Make-up | Benefit Cosmetics | 2.8 | 0 of 18 | none |
| Coffee chains | Starbucks | 6.6 | 0 of 18 | none |
| Coffee chains | Dunkin' | 6.4 | 4 of 18 | Starbucks (4) |
| Coffee chains | Dutch Bros | 3.3 | 0 of 18 | none |
| Burger chains | McDonald's | 6.8 | 0 of 18 | none |
| Burger chains | Burger King | 6.6 | 0 of 18 | none |
| Burger chains | Wendy's | 6.5 | 0 of 18 | none |
| Burger chains | Jack in the Box | 4.8 | 1 of 18 | none |
| Bacon | Oscar Mayer | 5.8 | 1 of 18 | none |
| Bacon | Hormel | 4.1 | 0 of 18 | none |
| Chicken | Tyson | 5.5 | 0 of 18 | none |
| Chicken | Sanderson Farms | 2.8 | 1 of 18 | none |
