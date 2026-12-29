## Entry 7 (December 29, 2026, after the lock and before the score): the texts for every ending

**What.** The paper, the plain report and the site entry were written for every ending of §6: confirmed, falsified, undetermined (alone, not everywhere, leaders, the list decides), nothing to compare (hardly ever, nearly always) and no result (too few answers, too long, too dear). A short note covers a study that is never run. A program takes the figures from the files of the locked scorer and chooses the sentences by fixed conditions. It gives no label.

**When.** They were first written on December 25, 2026, and changed on December 26, before the lock. The last changes, listed below, came on December 29, after the lock, by a session of Claude Opus 5.6 that had seen no answer, no count and no result, and had not opened the folder of the data. No text says that the words were written before the first answer.

**What stays the same.** These texts touch no question, rule, bar or test, and not the scorers. No file under `osf/v102/` was changed for them, apart from this log. The registered sentences come from the scorer as they are, and a test compares all of them with the registration. The registered row for a brand manager is printed word for word.

**Where the texts say more than §6.** None of it changes a rule, a figure or a label.

1. *Advice first.* The report opens with a box, What to do on Monday, and the site entry with a line for the reader's brand. Both are in plain words of ours, fixed here for every ending. The registered row for a brand manager stands in the box called The numbers. "Ask AI about your own brand by name, and write down who else it names" is offered after every ending but one, also when the study has no result. If a competitor hardly ever comes up, the advice is to look at questions without a brand.
2. *What luck alone gives.* The brands of each kind are dealt by lot into two groups of the same sizes, 2,000 times with a fixed seed (1020003), and the gap is worked out each time. The texts print its average size, the size that 95% of the deals stay within, and how many deals had a gap as large as the study's. This isn't registered. It has no label and changes none.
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

**Gemini in batch.** The paper and the report say which models were asked in batch, and that this study didn't test whether such answers are like live ones.

**Tests.** The program ran on 17 named made-up results, one or more for every ending, and 40 random ones: 1,348 checks, no fault. Each result went through the study's own gate and scorer, from raw lines as the collector writes them. For each one a program built the paper, the report and the site entry and checked the registered sentences, the additions of the scorer, open figures, the place of the advice and the marks of a draft. The pages of the report were built for all of them, and the first page of every kind of ending was looked at. The PDF of the paper was built for five endings, and pages of it were looked at. The session that made the last changes also changed the tests. Nobody else has read them, and no person has checked them.

**What may still change.** Before the score, a correction is a dated entry like this one, with new sums. After the score only layout, grammar, dates and links may change, and one paragraph on something that happened during the calls, copied from a dated entry. The report and the site entry appear with the paper or after it, because §8 allows no early use.

**SHA-256 of the files** (they are on this branch, `v1.02`, from this entry on)

```
5b5ae155e32fb77dd6218985bc89de9306e35547cbde65e6e7bfbb5e17e68b37  papers/v1_02/texts_kit.py
4ea6b6363571c328b6141fd2d819391a0190255b987829f75fd65a95317507f7  papers/v1_02/texts_v1_02.py
339c97682ca4ab5d0bc54247d5aea99ec93180bef8ec8bbb31e43a6a119b03a5  papers/v1_02/v1_02_paper_template.md
0825c434572f5c782e97ebf49da950d9cfd34e26bb7e0b5a3bca5a37c8c127a0  papers/v1_02/tables_as_tabular.lua
ab01479e7352db09d4d146645dc9191ffd9ac9489370a297d9e325356922d213  papers/v1_02/made_up_texts_v1_02.py
fedfe74593dab0c60912103080e4d9c5efb4cad2be266e92453e19b5ef6a8aa1  papers/v1_02/test_texts_v1_02.py
dca13811f824957e0a05ad35306b771036f5bc592c73191ff3c4c7b6ff20f35e  reports/plain/plain_ending.py
```

**Effect on the questions, the rules, the labels and the scorers:** none.
