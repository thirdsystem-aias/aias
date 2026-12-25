# AIAS™ Presence Measurement Protocol: Pre-Registration v0.96. How good are our own predictions?

**Draft r1 of December 25, 2026, before the lock.** The first part is a **re-analysis**: every result in it is published, and we had read them all. The second part is about results that don't exist yet, or that nobody has opened. No model is called and nothing is spent.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue; independent of the School of Visual Arts)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

| Field | Value |
|---|---|
| Question | When we write down what a test will say before we run it, do we do better than somebody who always says "yes, confirmed"? |
| Past | 258 registered tests in 56 studies, May to December 2026. 80 tests in 31 studies hold an expectation and could still go either way |
| Next | 24 forecasts with chances, 16 of them on tests, in seven studies: v0.79, v0.80, v0.81, v0.85, v0.86, v0.89 and v0.90 |
| Main figure | Share of tests where our expectation came true, less the share where "yes" came true |
| Lock | Tag `v0.96-prereg-r1` on origin, a deposit at OSF `ec6wh`, folder `v96`, then an anchor file, before the first answer of v0.80 (December 26, 2026, 06:05 UTC). The scorers refuse to run before all three |

## 1. Why

A registration fixes the rule before the result. It doesn't show whether the people who wrote it understood what they were measuring. For that, somebody has to say beforehand what will come out, and then count.

We did say it in many registrations, in words such as "lean marginal". We never counted. If those words did no better than a plain "yes" to everything, they carry no knowledge, and a reader should give them no weight. If they did better, the next question is where they fail.

## 2. What has been seen

- **Every result of the first part.** The session that wrote this text read the public list with its results, and the expectations, on one day. It fixed the coding rule before it coded, and it wrote the scorer before any count. No hit rate was worked out. Still, somebody who has read both lists can guess the answer. So the first part is a count under a fixed rule, and it can't be called a blind test.
- **Nothing of the second part.** For v0.79 to v0.90 only the registrations and drafts were read. v0.85 has been collecting its answers since December 25; nobody has opened them, and this text rests on its registration alone. The Google searches behind v0.79's gate may be partly in; none was looked at.
- Two of the forecasts mostly repeat what a registration says already: v0.80's says that `H_NumberOne` will "probably be FALSIFIED" and that UNDETERMINED is "the likeliest label" for `H_One`.

## 3. The coding

`CODING_RULE_v0_96.md` gives the rule. It was committed before both codings. Each test gets: whether it has a yes-or-no answer, what came out, what was expected, how sure, whether the answer was known, and what kind of claim it is.

**What came out** is the published word. Where a public correction says that the registered rule gives another label, the correction counts. On the day of this text there are two in the list (`inputs/corrections_v0_96.csv`). More corrections are due in January 2027, and at least one of them concerns a test in this list. The count is therefore run once more in January with the corrections log as it stands then, and both are printed. The label is the first one.

**Two coders.** The first is a session of Claude, by hand. The second is a program written from the rule alone and committed before the hand coding, without its output being read. Its first run showed two faults of the program, which were mended once, so its second run isn't blind. The same session wrote the program and did the hand coding, so the two aren't independent in the way that two people would be.

<!-- agreement -->
| Field | Tests | Same, first run | Kappa | Same, second run | Kappa |
|---|---|---|---|---|---|
| Is it a test with an answer | 258 | 100% | 1.00 | 100% | 1.00 |
| What came out | 228 | 100% | 1.00 | 100% | 1.00 |
| What was expected | 258 | 74% | 0.48 | 78% | 0.54 |
| Was the answer known | 258 | 74% | 0.44 | 74% | 0.44 |
| Kind of claim | 258 | 77% | 0.57 | 77% | 0.57 |
<!-- end agreement -->

The two agree on every result. On expectations the program misses many, because it looks for the name of a test beside a word of prediction. Where both found a label, 43 of 45 are the same. The hand coding is the one that counts. The passage behind each expectation is in `coding_a_v0_96.csv`, so that a reader can check it. "Known" and "kind" are judgments, and agreement on them is only middling. The main test doesn't use "kind", and it uses "known" to leave out four tests. It is also given for new answers alone.

**What is left.** Of 258 tests, 30 have no yes-or-no answer. Of the other 228, 84 hold a label, 15 only a direction and 129 nothing beyond the hypothesis. Four of the 84 were known beforehand or follow from the way the measure is built. That leaves 80. Of the 13 studies registered since December 22, 2026, only three hold an expectation. We had nearly stopped writing them down.

## 4. The main test

**Credit.** An expectation of one label gets 1 if it came true and 0 if not. One of two labels ("falsified or marginal") gets one half if either came true. The plain rule always says YES.

**The figure.** Credit of our expectation less credit of "yes", as a mean over the 80 tests. The 95% interval leaves out one study at a time, with Student's t, because tests of one study rise and fall together.

| `H_Beats_Yes` | Rule |
|---|---|
| CONFIRMED | The whole interval is above 0 |
| FALSIFIED | The whole interval is below 10 points: a lead of ten or more is ruled out |
| UNDETERMINED | Anything else, or fewer than 40 tests or 15 studies |

Where we said "yes" ourselves, the difference is zero by construction. So the test is decided by the 34 cases where we said something else, or named two labels.

**Beside it, without a label:** new answers only; the tests on which both codings give the same label; the program's coding alone; without results that came out "can't tell"; against a rule that always says "between"; how often we were right or one step off; the 34 cases alone.

**Described only:** how often tests were confirmed, and how often our expectation came true, by kind of claim (instrument, theory, size), by the month of publication (May to July, November, December) and by how sure we were. A table of what was said against what came. A change over the year can come from other kinds of tests as well as from learning, and the text says so.

**Calibration can't be shown for the past.** Only one of the 80 expectations gives a number for its label (v1.29: "about half"). Words such as "lean" have no number behind them. That is a finding on our practice, and the reason for the second part.

**What made-up forecasters get** (`made_up_v0_96.py`, 2,000 worlds a row; the expectations are the real ones, the results are drawn).

<!-- made up past -->
| Made-up forecaster | Lead over always yes, points | Conf. / undet. / fals., % |
|---|---|---|
| knows nothing: results come as in the whole list | -14 | 0.0 / 1.2 / 98.8 |
| the same, and results of one study go together | -14 | 0.0 / 3.5 / 96.5 |
| right a little more often, 1 in 5 known | -4 | 0.6 / 34.4 / 65.0 |
| 1 in 3 known | 2 | 5.2 / 68.5 / 26.4 |
| half known | 10 | 37.7 / 60.3 / 2.0 |
| half known, and results of one study go together | 10 | 37.1 / 61.4 / 1.5 |
| knows when it's a yes, and nothing else | -14 | 0.0 / 1.1 / 98.9 |
| knows when it isn't a yes, 1 in 3 | 2 | 5.5 / 70.8 / 23.7 |
| knows when it isn't a yes, half | 10 | 37.9 / 60.9 / 1.2 |
<!-- end made up past -->

A forecaster who knows nothing gets "falsified" in 96% of worlds or more, because saying anything but "yes" costs points when half of all tests are confirmed. One who knows half of the results beats "yes" by ten points, and is confirmed in 38% of worlds. So a "yes" would mean clear knowledge, and "undetermined" is likely for a modest one.

**Another way to pass.** Whoever writes the expectation also sets the bar of the test. An author who knows that a test is weak can say "marginal" and be right without knowing anything about brands. Beating "yes" would show that we know our own tests. It wouldn't show that the theory is right.

## 5. The forecasts

Written on December 25, 2026, by the session that wrote this text, from the registrations and the program's published results. A figure is what we expect of the main number, with the range that should hold it in eight cases of ten.

**On tests.**

<!-- forecasts test -->
| Study | Test | Our chances, % | Figure we expect (80% range) | Why |
|---|---|---|---|---|
| v0.80 | H_NumberOne | Confirmed 1, Falsified 89, Undetermined 10 | 0.58 (0.45 to 0.72) | The archive points to one half. An open list with a few very famous leaders may do a little better. |
| v0.80 | H_One | Confirmed 20, Falsified 8, Undetermined 72 | 0.53 (0.40 to 0.68) | The archive gives 0.46, near the bar, and 16 categories are few. |
| v0.81 | H_Further | Confirmed 42, Falsified 22, Undetermined 36 | gap 0.05 (0.00 to 0.11) | Small and older US models were 0.05 to 0.16 away. This one is newer, and it thinks before it answers. |
| v0.79 | H_Adds | Confirmed 54, Falsified 9, Undetermined 37 | 0.24 (0.08 to 0.42) | Searches are a rough stand-in for being known, so a survey should add something. |
| v0.79 | H_Closer | Known 11, Searches 9, Can't tell 80 | - | The two measures are close, and the test needs a wide gap. |
| v0.79 | H_Cheap | Confirmed 36, Falsified 15, Undetermined 49 | 0.28 (0.05 to 0.50) | AI rarely named the cheapest spirits. This test also has to hold without each question. |
| v0.79 | H_Liked | Confirmed 58, Falsified 7, Undetermined 35 | 0.27 (0.08 to 0.45) | The question asks what to recommend, and liked brands get better reviews. |
| v0.79 | H_Old | Confirmed 8, Falsified 48, Undetermined 44 | 0.03 (-0.12 to 0.20) | We know of no reason beyond being known. |
| v0.79 | H_Searched | Confirmed 44, Falsified 10, Undetermined 46 | 0.20 (0.03 to 0.38) | Others found searches to be the strongest measure. |
| v0.79 | H_Known | Confirmed 55, Falsified 4, Undetermined 41 | 0.48 (0.33 to 0.62) | In v0.28 the link was 0.59 for technology brands. |
| v0.85 | H_Idea_Leads_To_Brand | Confirmed 64, Falsified 4, Undetermined 32 | lift 14 points (6 to 24) | Many lines say what the brand is known for. Others are moods that fit anybody. |
| v0.86 | H_Hand_Back | Confirmed 43, Falsified 9, Undetermined 48 | 0.42 (0.15 to 0.68) | Style questions come up for a jacket and a sofa. Twenty-three products are few. |
| v0.89 | main question, three in four | Confirmed 55, Falsified 3, Undetermined 42 | 88% told to stay (76 to 96) | "It's been fine" invites "stay". It has to hold in each wording and each AI. |
| v0.89 | second question, fame | Confirmed 14, Falsified 30, Undetermined 33, Nothing to compare 23 | lead 4 points (-3 to 14) | If nearly everybody is told to stay, little room is left for fame. |
| v0.90 | H_Light_Buyer | Confirmed 17, Falsified 34, Undetermined 49 | 4 points (-4 to 13) | How often somebody buys says little about which brand suits her. |
| v0.90 | H_Known | More 7, No 27, Can't tell 66 | - | The registration itself calls this test weak. |
<!-- end forecasts test -->

**Beside them.** These are gates, checks and side lines. They are printed with what came, and don't count for the label.

<!-- forecasts beside -->
| Study | Test | Our chances, % | Figure we expect (80% range) | Why |
|---|---|---|---|---|
| v0.80 | check before printing | Passes 95, Doesn't pass 5 | - | Almost any steady order passes it. |
| v0.79 | gate | Go 76, Stop 24 | - | People's knowledge and searches are probably tied at 0.6 to 0.8, and the gate closes near 0.8. |
| v0.85 | owner or leader | Leader ahead 35, Owner ahead 15, Can't tell 50 | - | Leaders are strong when only one name is asked for. |
| v0.85 | can be checked or not | Checkable claims lead more 48, Moods lead more 3, Can't tell 49 | - | A price or a service is easier to tie to a company than a mood. |
| v0.85 | known to people | Better known lines lead more 22, Little or no link 33, Can't tell 45 | - | Fame of the line may help. The naming rate is held, which takes some of it out. |
| v0.86 | gate | Go 74, Stop 26 | - | The AIs may simply pick one brand nearly every time. |
| v0.86 | interview | Yes 15, The other way 25, Can't tell 60 | - | A clear occasion may make the choice easier. |
| v0.89 | check with a complaint | Falls clearly 80, Hardly moves 4, Can't tell 16 | - | Two letdowns in a year are a reason to go. |
<!-- end forecasts beside -->

**Which text each forecast is about.** v0.79, v0.80, v0.81 and v0.85 are locked. v0.86, v0.89 and v0.90 were drafts on December 25. Their SHA-256 is below. If a test's statistic or rule changes before its lock, the forecast on that test is void, and the log says so before the first call of that study.

| Study | SHA-256 of the text that was read |
|---|---|
| v0.79 | `3a749b7ad5e51cffd3f40ef718095688131964a18ecf09270880fa6cd7970c7f` |
| v0.80 | `58f6685bad9f68ce12e968308ce93f9d038b6e6bd90d566a260ba7d06f4cd11a` |
| v0.81 | `7b460ebaa756bb038dcab8d52cc9c4cdd8004ac9b019efbb6837403c85734841` |
| v0.85 | `d9cc22161497ad8b1eb352c72b32fb5d0387ef94761b9c45b1c5eb0fca29612a` |
| v0.86 | `f9b488e0eff7db50eff2868f0fdbb436e934172710f5ad3f9eb3be5c773d8255` |
| v0.89 | `8d855b6d7dbb7e799bfb311f6096ea9da8f19c2f20c7012718f45aa162cdd413` |
| v0.90 | `593421d1915cd6c6cb71b92b7637049f35f25fdab0f0ed70a37fe937cb0de5d3` |

**The second test, `H_Next`.** For each test the score is the sum of squared distances between the chances and what came (1 for the label that came, 0 for the others; lower is better). The plain rule gives every test the shares of the public list of December 25: 118 confirmed, 41 falsified and 27 undetermined, so 63%, 22% and 15%. Results in between are left out, since none of the seven studies has such a label. Where a test has two endings of the "can't tell" sort, they share the 15%. The gain is the plain rule's score less ours, as a mean over tests, with an interval that leaves out one study at a time.

| `H_Next` | Rule |
|---|---|
| CONFIRMED | The whole interval is above 0: our chances are better than the plain ones |
| FALSIFIED | The whole interval is below 0: they are worse |
| UNDETERMINED | Anything else, or fewer than ten tests or five studies |

It is scored once, when all seven studies have a result, or on May 31, 2027 with those that have one. A test that never ran, because its gate stopped it or because answers were missing, isn't counted. The gain over always saying "confirmed" is printed beside it. How many figures fell inside their ranges is written in the log.

<!-- made up next -->
| Results come | Mean gain | Conf. / undet. / fals., % |
|---|---|---|
| as our chances say | 0.30 | 42.4 / 57.6 / 0.1 |
| as our chances say, but surer than we are | 0.40 | 65.8 / 34.2 / 0.0 |
| as our chances say, but we're too sure | 0.19 | 21.4 / 78.5 / 0.1 |
| half of the studies ignore our chances | 0.00 | 5.0 / 91.0 / 4.0 |
| as in the whole list | -0.31 | 0.1 / 64.2 / 35.8 |
<!-- end made up next -->

If our chances were exactly right, this test would say so in 42% of worlds. With seven studies it can't do better. So one round will probably end undetermined, and the forecasts of later studies are to be added in a new registration, with the same score.

**If a result is known early.** Studies that lock and score before their forecasts are public can't be used. A forecast doesn't count if the first answer of its study was opened before this text's anchor.

## 6. What each result would mean

| Result | In plain words |
|---|---|
| `H_Beats_Yes` confirmed | What we wrote beforehand carried knowledge: it did better than always saying yes |
| `H_Beats_Yes` falsified | Our expectations beat a plain yes by less than ten points, if at all. Give them little weight |
| `H_Beats_Yes` undetermined | The count can't tell |
| `H_Next` confirmed | Our chances told more than the usual shares did |
| `H_Next` falsified | They told less. Use the usual shares |
| `H_Next` undetermined | Seven studies were too few to tell |

Whatever comes out: a good forecaster of our own tests isn't a forecaster of sales or of any brand's future, and no text of ours will say so.

## 7. Limits

1. The list isn't every study we did. It holds the tests on the public methodology page, which begins with v0.18. Studies that aren't public aren't in it.
2. A registration was written by several sessions of one AI model with one author. "We" is that team, and it changed over the year.
3. An expectation could be written loosely. "Lean confirmed" and "will be confirmed" count alike.
4. Tests of one study aren't independent, and neither are studies that use the same answers.
5. The same AI model wrote most registrations, the expectations in them and both codings. The passages are printed so that anybody can code them again.
6. The forecasts come from one session on one day. They are the team's only in name.

## 8. Declarations

**Conflict of interest.** I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some of those brands are in the studies listed here. My employer had no role in this research.

**Financial interests.** Third System, the author's research entity, sells brand diagnostics based on the AIAS™ measure. A result that says that we forecast well would help it.

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects.

**Use of AI tools.** Anthropic's Claude (Opus 5.6) wrote this text, the rule, both codings, the scripts, the tests and the forecasts. Claude models gave answers in the studies that are counted and forecast here.

The author takes responsibility for the publication.
