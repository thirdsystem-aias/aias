# Abstract {-}

A pre-registration fixes a rule before a result. It does not show whether its authors understood what they were measuring. In many of our registrations we also wrote what we expected each test to say, and we had never counted how those expectations did. This study counts 78 of them, from 30 studies of May to December 2026, against a rule that always says "yes, confirmed". {{>a_past}} We knew every result when we wrote the rules, so this part is a re-analysis and no blind test. {{>a_next}} Beating a plain yes would show that we know our own tests. It would not show that any theory is right, and it says nothing about brands or sales.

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

{{>main}}

{{>fixed}}

{{>readings}} {{>january}}

![The lead of our expectations over always saying yes. Only the first row carries the label.](figs/chart_01.pdf){width=100%}

Table: Beside the main figure. No row but the two readings has a label of its own.

| Which tests | Tests | Lead, points | 95% interval |
|:--------------------------------------|---:|---:|:----------------|
{{>BESIDE}}

{{>cant}}

Being right or one step off, on the scale confirmed, in between and falsified, happened in {{near}} of the tests.

Table: Described only. The share confirmed is over the 224 tests with an answer that was not known beforehand. The two shares on the right are over the tests with an expectation.

| Group | Tests | Confirmed | With an expectation | It came true | Yes came true |
|:-------------------------------------|---:|---:|---:|---:|---:|
{{>GROUPS}}

A change over the year can come from other kinds of tests as well as from learning, and small groups move with single tests.

Table: What we said, and how many tests came out in each way. Where two labels were named, their order does not matter.

| We expected | Confirmed | In between | Falsified | Can't tell |
|:-----------------------------|---:|---:|---:|---:|
{{>SAID}}

**How sure we were can't be checked for the past.** Only one of the 78 expectations gives a number for its label. Words such as "lean" have no number behind them. That is a finding on our practice, and the reason for the second part.

# 4. The forecasts

On December 25, 2026 we wrote chances for 24 lines in seven studies, v0.79 to v0.81, v0.85, v0.86, v0.89 and v0.90. Sixteen are on tests and count. The other eight are gates, checks and side lines. For each test the score is the sum of squared distances between the chances and what came, and lower is better. The plain rule gives each ending its share in the public list: 63% confirmed, 22% falsified and 15% undetermined. (These use 27 undetermined results. The study's own file has 26, which gives 64%, 22% and 14%. The locked shares stay, and the score will be printed with both.) The gain is the plain rule's score less ours. It is confirmed if its whole 95% interval is above zero, and falsified if the whole interval is below zero.

{{>next}}

Table: The forecasts as they were locked. Chances in percent; the expected figure stands with its 80% range.

| Study | Line | Our chances | Figure we expected | What came |
|:------|:-----------------------------|:-----------------------------------------|:----------------------|:---------------|
{{>FORECASTS}}

{{>since}}

# 5. What it means

{{>d1}}

The registration says what no result here can show. {{>other_way}} {{>limit}}

# 6. Limits

1. The list holds the tests on the public methodology page, which begins with v0.18. Studies that are not public are not in it.
2. Several sessions of one AI model wrote the registrations with one author. "We" is that team, and it changed over the year.
3. An expectation could be written loosely. "Lean confirmed" and "will be confirmed" count alike.
4. Tests of one study are not independent, and neither are studies that use the same answers.
5. The same AI model wrote most expectations and both readings. Two sessions of one model can misread a text in the same way. The passages are in the public files, so that anybody can code them again.
6. Whether an answer was known beforehand was judged once.

# 7. One of a group of studies

These are the registration's words.

{{>GROUP}}

# Declarations {-}

{{>DECLARATIONS}}

**Data and code.** The registration, the codings with their passages, the forecasts and four scorers are at github.com/thirdsystem-aias/aias, tag `v0.96-prereg-r1`, folder `osf/v96`. The results came after the tag and are on branch `v0.96`, in `osf/v96/data`. All of it is also at OSF (osf.io/ec6wh), folder `v96`.
