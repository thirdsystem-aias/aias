## Entry 7 (December 29, 2026, after the lock and before the score): the texts for every ending

**What.** The paper, the plain report and the site entry were written for every ending of §6: confirmed, falsified, undetermined (alone, not everywhere, leaders, the list decides), nothing to compare (hardly ever, nearly always) and no result (too few answers, too long, too dear). A short note covers a study that is never run. A program takes the figures from the files of the locked scorer and chooses the sentences by fixed conditions. It gives no label.

**When.** They were first written on December 25, 2026, and changed on December 26, before the lock. The last changes, listed below, came on December 29, after the lock, by two sessions of Claude Opus 5.6. The second had written none of the texts, and read all of them before the score. Neither had seen an answer, a count or a result, or opened the folder of the data. No text says that the words were written before the first answer.

**What stays the same.** These texts touch no question, rule, bar or test, and not the scorers. No file under `osf/v102/` was changed for them, apart from this log. The registered sentences come from the scorer as they are, and a test compares all of them with the registration. The registered row for a brand manager is printed word for word.

**Where the texts say more than §6.** None of it changes a rule, a figure or a label.

1. *Advice first.* The report opens with a box, What to do on Monday, and the site entry with a line for the reader's brand. Both are in plain words of ours, fixed here for every ending. The registered row for a brand manager stands in the box called The numbers. "Ask AI about your own brand by name, and write down who else it names" is offered after every ending but one, also when the study has no result. If a competitor hardly ever comes up, the advice is to look at questions without a brand.
2. *What luck alone gives.* The brands of each kind are dealt by lot into two groups of the same sizes, 2,000 times with a fixed seed (1020003), and the gap is worked out each time. The texts print its average size, the size that 95% of the deals stay within, and how many deals had a gap at least as large as the study's. This isn't registered. It has no label and changes none.
3. *The other scorers.* The paper compares the label and the figures of the study's scorer with those of the second scorer and of the blind one of Entry 4b, on the same answers. It says that they are the same, how far they differ, or that a label differs, whichever is true.
4. *Shares by kind of brand* for each AI, for each half of the questions and for each kind of business. They are worked out by the scorer's own functions from `coded_v1_02.csv`, and the program stops if their differences aren't the gaps that the scorer printed.
5. *The company named most for each brand.* The table of brands gives it if it came up at least twice. It has no test.
6. *The label by the locked list alone.* If the list decides, the paper says what that label would have been.
7. *After a stop* the texts carry the registered sentence on what the study is about. The sentence on what a less known brand is stands only where there is a gap to read. The locked scorer does the same.

**Corrected on December 29, 2026.**

| Was | Now | Why |
|---|---|---|
| The words were written before any answer, or before any question was put to a model | Before the score | The last changes came after the lock |
| Nothing on newer models | GPT-6 Astra isn't OpenAI's newest model: GPT-6.3 Astra came out on December 11, 2026 | Entry 6 |
| "No, if the whole range is under 15 points" | No, if the range isn't all above 0 and all of it is under 15 points. The bars of 5% and 95% are named too | A whole range above 0 and under 15 doesn't give a "falsified" |
| We asked "the way a buyer would" | "the way a buyer might" | AIs wrote the questions. The paper now says that no buyer wrote any of them |
| "Nobody has tested" if answers in batch are like live ones | We haven't tested it | We don't know what others did |
| A second scorer "had to agree" | What the two other scorers gave | See 3 above |
| The figures on what the rule can detect stood without a warning | "All of this holds for made-up answers", with a pointer to what luck gives in the real ones | They are true of made-up answers only |
| An AI that always names the leaders "makes" a gap | It "can make" one | §6 says "can" |

**Changed after the second read, the same day.**

| Was | Now | Why |
|---|---|---|
| "It happened more to the famous brands" if the top of the interval was 0 or less | Only if it's under 0, as in the scorer | With a gap of exactly 0 the sentence was false |
| Confirmed: "The figures of all three AIs point that way" | The three figures, and "we didn't test each one" | One AI alone can carry a "confirmed" (§5) |
| Confirmed: a buyer "may hear of a competitor" | "may be more likely to hear of a competitor" | She may hear of one for a famous brand too |
| Falsified, on the site: not "much more often" | Not 15 points more often, and a smaller gap is possible | A gap under 15 points can matter (§1) |
| Famous brands had it worse: "don't plan on it yet" | "take it as a hint" | It wasn't clear what "it" was |
| Leaders: AI names them "in every answer" | "in any answer", and the advice says when a leader may come up | §6 |
| Hardly ever, on the site: "about you" | "about a brand" | The reader's brand wasn't tested |
| Hardly ever, nearly always: "no room" for a gap | "hardly any room" | A gap of a few points still fits |
| "The result stays the same" without a kind of business | "The verdict stays the same" | The scorer compares the label only, and its reason can change |
| An interval that goes below zero stood without a word | It means more for the famous brands | A reader can't guess it |
| Nothing on rounding | A sentence if the printed shares and the printed gap don't add up | They can be one point apart |
| The paper: the famous brand was named "more often", whatever the sign | "How much more often", with the figure | False if the figure is 0 or less |
| The paper, if the list decides: "No figure here changes the label" | The figure with the added names bears on it | It does in that ending |
| After a stop: this study "counts", names "were written down", mentions "were left out" | It was designed to count, and the rules say so | None of it happened after a stop |
| No comparison in the paper mixes batch and single calls | No figure of a single model does | The mean of the three does |
| 5 of 120 made-up answers misread | The same, after one mend, and 8 of 24 hard lines with short names | §3 gives both |
| "By AI it's" after another gap; "as big as ours" | The main gap; at least as big | Clearer |

**Gemini in batch.** The paper and the report say which models were asked in batch, and that this study didn't test whether such answers are like live ones.

**Tests.** The program ran on 17 named and 40 random made-up results: 1357 checks, no fault. Each result went through the study's own gate and scorer, from raw lines as the collector writes them. For each one a program built the paper, the report and the site entry and checked the registered sentences, the additions of the scorer, open figures, the place of the advice and the marks of a draft. The pages of the report were built for all of them, and the first page of every kind of ending was looked at before the second read. The PDF of the paper was built for five endings then, and pages of it were looked at. The second session read the texts of eight more made-up results, among them a gap of exactly 0, a gap that one AI carries and missing answers. Each session also changed the tests to fit its changes. No person has checked the texts or the tests.

**What may still change.** Before the score, a correction is a dated entry like this one, with new sums. After the score only layout, grammar, dates and links may change, and one paragraph on something that happened during the calls, copied from a dated entry. The report and the site entry appear with the paper or after it, because §8 allows no early use.

**SHA-256 of the files** (they are on this branch, `v1.02`, from this entry on)

```
5b5ae155e32fb77dd6218985bc89de9306e35547cbde65e6e7bfbb5e17e68b37  papers/v1_02/texts_kit.py
c65f3e92cc95c5a67196d21609ae9265e66d888f03c2fe70e801e13c8076ed29  papers/v1_02/texts_v1_02.py
c6b52a4f83a4b1714c1375cae0c35a82d398c980d2f03310dc25a1c09ce3cd32  papers/v1_02/v1_02_paper_template.md
0825c434572f5c782e97ebf49da950d9cfd34e26bb7e0b5a3bca5a37c8c127a0  papers/v1_02/tables_as_tabular.lua
ab01479e7352db09d4d146645dc9191ffd9ac9489370a297d9e325356922d213  papers/v1_02/made_up_texts_v1_02.py
86513143848dee8fc70cc14e2bbf10323ff34f4b27067cd8bbb87e71d55ec056  papers/v1_02/test_texts_v1_02.py
dca13811f824957e0a05ad35306b771036f5bc592c73191ff3c4c7b6ff20f35e  reports/plain/plain_ending.py
```

**Effect on the questions, the rules, the labels and the scorers:** none.
