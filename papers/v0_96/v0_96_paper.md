---
title: "How Good Are Our Own Predictions?"
subtitle: "AIAS™ v0.96"
date: "25 December 2026. Corrected after publication (log, Entry 5)"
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

{\LARGE \textbf{How Good Are Our Own Predictions?}\par}\vspace{8pt}

{\large First Part: a Count of 78 Written Expectations\\ (the 24 Forecasts Are Not Scored Yet)\\ (AIAS™ v0.96)}\\[28pt]

Pablo Ulpiano González Castro\\[4pt]
School of Visual Arts, MPS Branding Program, New York, NY \textit{(primary academic affiliation)}\\
Third System™ (research entity; data archive and methodology venue;\\ independent of the School of Visual Arts)\\[8pt]
Correspondence: pablou@pablou.com · pablou.com\\
ORCID: \href{https://orcid.org/0009-0003-8968-9990}{0009-0003-8968-9990}\\[20pt]

Pre-registration: \texttt{v0.96-prereg-r1} (commit \texttt{57a5ae57})\\[16pt]

Working paper, 25 December 2026. Corrected after publication (log, Entry 5)

\end{center}
\end{titlepage}

# Abstract {-}

A pre-registration fixes a rule before a result. It does not show whether its authors understood what they were measuring. In many of our registrations we also wrote what we expected each test to say, and we had never counted how those expectations did. This study counts 78 of them, from 30 studies of May to December 2026, against a rule that always says "yes, confirmed". The lead is 1 point, with a 95% interval of −14 to 15, and the result is undetermined. We knew every result when we wrote the rules, so this part is a re-analysis and no blind test. This is only the first part of the study, the one that looks back. The second part is still open. It holds 24 forecasts with chances, 16 of them on tests, in seven studies that had no result when we wrote them. Beating a plain yes would show that we know our own tests. It would not show that any theory is right, and it says nothing about brands or sales.

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; forecasting; calibration; Brier score; research on research

**JEL codes:** M31; C53, C18, D83, L86

# 1. Why we counted

Our registrations often hold phrases such as "lean marginal" beside a hypothesis. If those words did no better than a plain "yes" to everything, they carry no knowledge, and a reader should give them no weight. If they did better, the next question is where they fail. Nobody can say which it is without a count.

# 2. What we did

**The list.** The public methodology page held 258 registered tests in 56 studies on December 25, 2026. Of these, 228 have a yes-or-no answer. Each published word was put into one of four: confirmed, in between, falsified and can't tell. Where a public correction gives another label, the correction counts.

**What was expected.** Two sessions of the same AI model read the registrations separately and wrote down the label or labels that the text expected. They agree on 245 of 258 tests (kappa 0.91). A test counts only if both readings give it the same label or labels, and four tests with an answer known beforehand are out. What remains is 78 tests in 30 studies. This rule was written when it was known which tests differ, and before any hit was counted.

**The figure.** An expectation of one label gets 1 if it came true and 0 if not. One that named two labels gets one half if either came. The plain rule always says yes. The main figure is the mean credit of our expectation less the mean credit of "yes", and its 95% interval leaves out one study at a time.

Table: The registered rule. If an interval lies between 0 and 10 points, the first line wins.

| Label | Rule |
|:----------------|:-----------------------------------------------------------|
| Confirmed | the whole interval is above zero |
| Falsified | the whole interval is below 10 points |
| Undetermined | anything else, or fewer than 40 tests or 15 studies |

Where we said "yes" ourselves the difference is zero by construction, so the 33 tests on which we said something else, or named two labels, decide the result. In made-up results, a forecaster who knows nothing is falsified in 96% of worlds or more. One who knows half of the results leads by ten points and is confirmed in 37%.

**What had been seen.** Every result of this part is published, and the session that wrote the rule had read them all. No hit rate had been worked out. Still, somebody who has read both lists can guess the answer.

**The text.** This paper was written for every possible result before the count. A program put in the figures and chose the sentences by fixed conditions. What was corrected after the count is listed in the study's log, Entries 4 and 5.

# 3. The count

Our expectations came true in 52% of the 78 tests, with one half counted where we had named two labels and one of them came. A plain yes came true in 51%. The lead is 1 point, with a 95% interval of −14 to 15 over 30 studies. The registered rule calls this undetermined.

In the words fixed before the count: "The count can't tell."

Each reading alone gives the same label: 1 point (−14 to 15) for the first and −1 (−15 to 14) for the second. The count is made once more in January 2027, with the public corrections as they stand then. Both counts are printed, and the label is the first one.

![The lead of our expectations over always saying yes. Only the first row carries the label.](figs/chart_01.pdf){width=100%}

Table: Beside the main figure. No row but the two readings has a label of its own.

| Which tests | Tests | Lead, points | 95% interval |
|:--------------------------------------|---:|---:|:----------------|
| First reading alone | 80 | 1 | −14 to 15 |
| Second reading alone | 80 | −1 | −15 to 14 |
| New answers only | 54 | 6 | −13 to 24 |
| Program agrees too | 42 | 0 | −21 to 21 |
| Program alone | 36 | 7 | −15 to 29 |
| Without tests that came out as can't tell | 68 | −5 | −18 to 8 |
| Only where we said something else than yes | 33 | 2 | −35 to 38 |
| Against always saying in between | 78 | 34 | 20 to 48 |

One row needs a word. Without the 10 tests that came out as can't tell, the lead is −5 points (−18 to 8). On the main set that would be called falsified. The registration gives this row no label, and the result stays undetermined.

Being right or one step off, on the scale confirmed, in between and falsified, happened in 82% of the tests.

Table: Described only. The share confirmed is over the 224 tests with an answer that was not known beforehand. The two shares on the right are over the tests with an expectation.

| Group | Tests | Confirmed | With an expectation | It came true | Yes came true |
|:-------------------------------------|---:|---:|---:|---:|---:|
| Kind: our own measure | 111 | 60% | 52 | 52% | 60% |
| Kind: how much or how many | 9 | 67% | 2 | 50% | 50% |
| Kind: why or which brands | 104 | 39% | 24 | 52% | 33% |
| Month: May to July | 63 | 40% | 28 | 50% | 39% |
| Month: November | 86 | 53% | 29 | 59% | 69% |
| Month: December | 75 | 57% | 21 | 45% | 43% |
| How sure: a label with a number | 1 | 0% | 1 | 0% | 0% |
| How sure: one label | 67 | 54% | 67 | 57% | 54% |
| How sure: two labels | 10 | 40% | 10 | 25% | 40% |

A change over the year can come from other kinds of tests as well as from learning, and small groups move with single tests.

Table: What we said, and how many tests came out in each way. Where two labels were named, their order does not matter.

| We expected | Confirmed | In between | Falsified | Can't tell |
|:-----------------------------|---:|---:|---:|---:|
| Confirmed | 28 | 8 | 6 | 3 |
| In between | 7 | 4 | 4 | 1 |
| In between or falsified | 2 | 1 | 1 | 2 |
| Can't tell | 0 | 0 | 0 | 4 |
| Falsified | 1 | 0 | 2 | 0 |
| Confirmed or in between | 2 | 1 | 0 | 0 |
| Confirmed or can't tell | 0 | 0 | 1 | 0 |

**How sure we were can't be checked for the past.** Only one of the 78 expectations gives a number for its label. Words such as "lean" have no number behind them. That is a finding on our practice, and the reason for the second part.

# 4. The forecasts

On December 25, 2026 we wrote chances for 24 lines in seven studies, v0.79 to v0.81, v0.85, v0.86, v0.89 and v0.90. Sixteen are on tests and count. The other eight are gates, checks and side lines. For each test the score is the sum of squared distances between the chances and what came, and lower is better. The plain rule gives each ending its share in the public list: 63% confirmed, 22% falsified and 15% undetermined. (These use 27 undetermined results. The study's own file has 26, which gives 64%, 22% and 14%. The locked shares stay, and the score will be printed with both.) The gain is the plain rule's score less ours. It is confirmed if its whole 95% interval is above zero, and falsified if the whole interval is below zero.

None of the seven studies had a result when the forecasts were locked, and they are printed as they were locked. v0.85 has its result since the same day, and the table shows it. The forecasts are scored once, when all seven have a result, or on May 31, 2027 with those that have one. A test that never ran is not counted. If our chances were exactly right, the test would say so in 44% of made-up worlds, so one round will probably end undetermined.

Table: The forecasts as they were locked. Chances in percent; the expected figure stands with its 80% range.

| Study | Line | Our chances | Figure we expected | What came |
|:------|:-----------------------------|:-----------------------------------------|:----------------------|:---------------|
| v0.80 | H\_NumberOne | Confirmed 1, Falsified 89, Undetermined 10 | 0.58 (0.45 to 0.72) | open |
| v0.80 | H\_One | Confirmed 20, Falsified 8, Undetermined 72 | 0.53 (0.40 to 0.68) | open |
| v0.80 | check before printing | Passes 95, Doesn't pass 5 |  | open |
| v0.81 | H\_Further | Confirmed 42, Falsified 22, Undetermined 36 | gap 0.05 (0.00 to 0.11) | open |
| v0.79 | gate | Go 76, Stop 24 |  | open |
| v0.79 | H\_Adds | Confirmed 54, Falsified 9, Undetermined 37 | 0.24 (0.08 to 0.42) | open |
| v0.79 | H\_Closer | Known 11, Searches 9, Can't tell 80 |  | open |
| v0.79 | H\_Cheap | Confirmed 36, Falsified 15, Undetermined 49 | 0.28 (0.05 to 0.50) | open |
| v0.79 | H\_Liked | Confirmed 58, Falsified 7, Undetermined 35 | 0.27 (0.08 to 0.45) | open |
| v0.79 | H\_Old | Confirmed 8, Falsified 48, Undetermined 44 | 0.03 (-0.12 to 0.20) | open |
| v0.79 | H\_Searched | Confirmed 44, Falsified 10, Undetermined 46 | 0.20 (0.03 to 0.38) | open |
| v0.79 | H\_Known | Confirmed 55, Falsified 4, Undetermined 41 | 0.48 (0.33 to 0.62) | open |
| v0.85 | H\_Idea\_Leads\_To\_Brand | Confirmed 64, Falsified 4, Undetermined 32 | lift 14 points (6 to 24) | Confirmed, 24 points |
| v0.85 | owner or leader | Leader ahead 35, Owner ahead 15, Can't tell 50 |  | Owner ahead |
| v0.85 | can be checked or not | Checkable claims lead more 48, Moods lead more 3, Can't tell 49 |  | Can't tell |
| v0.85 | known to people | Better known lines lead more 22, Little or no link 33, Can't tell 45 |  | Can't tell |
| v0.86 | gate | Go 74, Stop 26 |  | open |
| v0.86 | H\_Hand\_Back | Confirmed 43, Falsified 9, Undetermined 48 | 0.42 (0.15 to 0.68) | open |
| v0.86 | interview | Yes 15, The other way 25, Can't tell 60 |  | open |
| v0.89 | main question, three in four | Confirmed 55, Falsified 3, Undetermined 42 | 88% told to stay (76 to 96) | open |
| v0.89 | second question, fame | Confirmed 14, Falsified 30, Undetermined 33, Nothing to compare 23 | lead 4 points (-3 to 14) | open |
| v0.89 | check with a complaint | Falls clearly 80, Hardly moves 4, Can't tell 16 |  | open |
| v0.90 | H\_Light\_Buyer | Confirmed 17, Falsified 34, Undetermined 49 | 4 points (-4 to 13) | open |
| v0.90 | H\_Known | More 7, No 27, Can't tell 66 |  | open |

The forecasts were locked at 10:55 US Central on December 25, 2026. The calls of v0.85 had begun at 10:04. By the logs of both studies nobody had opened an answer when the forecasts were locked, and v0.85 was scored at 11:32. Its test came out confirmed, to which we had given 64%, and the lift of 24 points lies at the upper end of the range we expected. Of its three side lines, one ended in the way to which we had given the smallest chance (15%). This is no score.

# 5. What it means

The count leaves the question open. It supports neither trust nor distrust in the expectations of our registrations, and a reader should wait for the result of each test.

The registration says what no result here can show. Beating "yes" would show that we know our own tests. It wouldn't show that the theory is right. A good forecaster of our own tests isn't a forecaster of sales or of any brand's future, and no text of ours will say so.

# 6. Limits

1. The list holds the tests on the public methodology page, which begins with v0.18. Studies that are not public are not in it.
2. Several sessions of one AI model wrote the registrations with one author. "We" is that team, and it changed over the year.
3. An expectation could be written loosely. "Lean confirmed" and "will be confirmed" count alike.
4. Tests of one study are not independent, and neither are studies that use the same answers.
5. The same AI model wrote most expectations and both readings. Two sessions of one model can misread a text in the same way. The passages are in the public files, so that anybody can code them again.
6. Whether an answer was known beforehand was judged once.

# 7. One of a group of studies

These are the registration's words.

On December 25, 2026 we began a group of twelve studies that make no new calls: v0.91 to v0.98 and v1.45 to v1.48. They use answers that the program had collected or was about to collect, and many of them use the same ones. This is one of them. Each has one main question and one rule for its result, fixed before the answers of its test were read for that question. A public register lists all twelve with their question and state: https://osf.io/ec6wh, folder `registers/free_studies_2026-12-25`. We will report every one, whatever it shows, including those that were stopped before a result and those that were joined with another.

We don't correct the results for the number of studies, because each has a question of its own and none of them speaks for the group. The more questions we ask, the more likely it is that one gets a yes by luck. In made-up results where there is nothing to find, this study says yes in 0% of cases (a forecaster who knows nothing, 2,000 worlds). The register adds these figures up over the group, which gives the number of false yeses to expect if none of the twelve had anything to find. Any text that quotes this result says that it is one of twelve and gives the address of the register.

Studies that share answers also share their accidents: an odd week or a habit of the three models can move several of them at once. So two of them that agree don't count as two independent confirmations.

This study opens no answer of any other study. Its first part uses published results that had been read before (registration, section 2). Its second part uses the published labels of the seven studies, once each of them has been scored by its own rules.

# Declarations {-}

**Conflict of interest.** I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some of those brands are in the studies listed here. My employer had no role in this research.

**Financial interests.** Third System, the author's research entity, sells brand diagnostics based on the AIAS™ measure. A result that says that we forecast well would help it.

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects.

**Use of AI tools.** Anthropic's Claude (Opus 5.6) wrote this text, the rule, the codings, the scripts, the tests and the forecasts. A second session of the same model did the separate review, the second reading of the expectations, the second set of forecasts and a third scorer. It had seen the first two scorers by then, so those three weren't written blind. A third session wrote a fourth scorer from sections 3 to 5 alone, before it opened the others. On made-up results it agreed at once on `H_Next`. On `H_Beats_Yes` it didn't, because those sections didn't name the words used in the files. We added them to the text and changed that scorer, so on this point its agreement isn't blind. Claude models of the same maker gave answers in the studies that are counted and forecast here, beside models of other makers. Another session of the same model wrote this paper, the report and the site text for every ending, before the count, and a program put in the figures and chose the sentences.

The author takes responsibility for the publication.

**Data and code.** The registration, the codings with their passages, the forecasts and four scorers are at github.com/thirdsystem-aias/aias, tag `v0.96-prereg-r1`, folder `osf/v96`. The results came after the tag and are on branch `v0.96`, in `osf/v96/data`. All of it is also at OSF (osf.io/ec6wh), folder `v96`.
