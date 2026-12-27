# v1.05 log. Entries are added in order; after the lock none is edited.

## Entry 0 (before the lock, December 25, 2026): conflicts, and what was looked at

**Conflict of interest.** The general statement of December 24, 2026 stands in section 13 of the registration. v0.80 counts every brand that an answer names, so nobody can say today which brands this study will hold. Its list of ties (`osf/v80/prereg/ties_v0_80.csv`) marks brands that will probably be named, so the statement says "some of those brands are in this study". No rule here treats a marked brand differently, and the output names no brand. No new search for ties was made.

**What was looked at.** v0.80's registration, questions, scripts and log, and the published results that section 2 of the registration lists. No answer of any study was opened for this design, old ones included, and no part of it was tried on real answers. What was counted is what is available: the 768 questions by kind.

**The kinds of the questions** were set by the AI session that wrote this text, from the wording alone, before any answer existed. It knew the study's question while it did so. It also wrote the rule, and applied it once.

**What made-up answers changed.** The first trial run used AIs that answer with much luck. There even strong needs moved less than one place. The made-up AIs now answer more steadily, because the same words asked again gave the same first name 82% to 86% of the time in v0.72 and v0.73. Two lines with more luck stay in the table. The bar of one place was set before the first trial and wasn't changed. The mark for the writer was part of the first design.

**The group.** The register's third version, v0.80's Entries 8 and 10 and the other registrations say twelve or thirteen studies. This is the fourteenth and was added after them. They aren't changed.

## Entry 1 (before the lock, December 25, 2026): the review by a separate session

Another session of Claude (Opus 5.6) read the registration and the scripts. It had written none of them. It used v0.80's public questions and made-up answers, and opened no answer of any study.

**The kinds, set a second time.** The session read section 4, with its totals by kind, and the 384 questions of the two outside writers. It set their kinds before it opened the first letters, and its file was hashed first (`review/second_kinds_v1_05.csv`, SHA-256 `6b0f981f8779e3939c48e7290a3e3e2d159764a2924628c8b2ee73bd45eead7c`). The two agree on 345 of 384 questions (90%, kappa 0.79). By the rule of section 11 the other 39 became unclear. No difference was argued away. Special needs went from 253 to 245, money from 79 to 73, other from 15 to 12, and unclear from 37 to 54. Car insurance has ten unclear questions, more than any other category. Every category still has at least 11 special needs. Skincare, shampoo and outdoor jackets have fewer than three money and other questions, so the second gap can rest on 13 categories.

**The main change: a yes can be stopped.** The first draft gave the word THE DOOR OPENS in 100 of 100 made-up studies in which only the writers differed a lot. In 98 of them it put a warning beside the word. That isn't enough. The question is about the need, and a title or a register would carry the yes without its warning. Now the word is THE DOOR OPENS only if the same writers' other questions leave a second gap that is clearly above zero and at least half of the door. Otherwise the word is CAN'T TELL, may be the writer or the money. The bar of one place, the usual five and the main figure are as they were.

**Why half.** The rule was chosen on made-up answers (`review/rule_v1_05.py` and its output `rule_v1_05.txt`). Above zero alone let through a yes in up to 4% of 200 made-up studies a line where the writers did nearly everything, and in 56% where they did most of it. With half, the need has to explain at least as much as the writer and the money.

**What it costs.** If needs are strong and the writers differ a lot too, the test can't say yes. If prices move the names strongly beside strong needs, it said yes in 23 of 100 made-up studies and was stopped in 77. With strong needs alone it said yes in all. A softer rule, above zero alone, would say yes in nearly all of the studies with needs and money. We accept this, because these questions can't take the reasons apart, and a missed yes is better than one that the writers made.

**Also changed:**

| Found | Change |
|---|---|
| The table had no made-up case with writers and needs at work together at full strength, or needs and money | Three lines more, and the whole table run again with the merged kinds |
| "The word if one category is left out" looked at the door alone | It uses the whole rule |
| The text didn't say that only v0.80's usable categories count, or that a brand counts once an answer | It does |
| The forecast gave a yes 60%, a quarter of them with the warning | A yes has 35% now, and CAN'T TELL 58%. The width of the door and the 7% for a narrow one are as they were |
| The texts for each ending called a yes with the warning confirmed | That ending is undetermined |

**A third scorer.** `review/third_v1_05.py` was written from section 4 by the reviewing session, which had read the other two before. So it's another program, but no blind one. `review/compare_v1_05.py` sets the three against each other on 96 made-up studies of 7 to 16 categories with holes, empty and short answers, and rows in a shuffled order. Word, figures, intervals and the stop were the same in all 96.

**Kept, after a doubt.** The everyday questions are eight situations that recur in every category, so they resemble each other more than other questions do. That alone can widen the door. The second gap covers this too, because it leaves the everyday questions out. The grid, another set of plain questions, is printed beside it.

## Entry 2 (after the result, December 26, 2026): the paper, and what changed in the texts after the score

**What is published with this entry.** The paper of this study, its figures and the programs that fill and build it. The report for brand managers and the site entry aren't public yet. The points below that concern only them say so.

**Who and how.** A separate session of Claude (Opus 5.6), which knew the result, read the filled texts against the result file and the registration, before any of them was public. No result, word of the rule, label or scorer changed. No sentence on what the result means was made stronger.

**In every text**

- The number of studies in the group. The texts said fourteen, which was right when they were written. The public register lists fifteen by now.
- A sentence that five studies use the same answers of v0.80 (v0.94, v1.04, v1.05, v1.45 and v1.47), so they aren't independent and two that agree aren't two proofs.
- The paper says that it was written after the result, apart from a draft of the title, the abstract and the main sentences.

**In this study**

Before the first answer there was a draft of the title, the abstract and the main sentences for every ending. It was never published, so nobody can check it from outside. The paper, the report and the site entry were written after the result, by a program that takes every figure from the result file. Against the draft:

1. The draft's title for this ending was "With specific questions other brands get in. We can't say that the need is why". It opened with a finding. The title is now a question.
2. The draft said "the places tend to go to certain brands for a certain need". The rule on that sentence looks only at whether the names follow the question. A question carries its writer and its price too, so the texts now say that the names follow the question, and that this doesn't show that they follow the need.

**SHA-256 of the files published with this entry**

```
6fafc6fba8e20834bc656b227b8d8e4a8bf8b16359e396efd4dddf9924611743  papers/v1_05/figs/chart_01_kinds.pdf
19f63d1907afd1b19e279f43db3fd42294d008fb9602cfb400379861a55ed846  papers/v1_05/figs/chart_02_gap.pdf
3302474841628a7b2dcc67e9970862a321762f50619ecaacc3c56f2288cbd2f9  papers/v1_05/fill_paper_v1_05.py
0cb43b5886f2b02afd76f3b0abc0cbcfa0472e8d75f44c02ce1b298f4fde0b12  papers/v1_05/kit_v1_05.py
31b3a89fb2a5adb42572ba0a31fa7927e3d60a0354f0fc04b37e9c85f0c9e6b6  papers/v1_05/provenance.json
e2df0382ddc2bb554abd1d5573deb4f4949178afb9d95f3ada5db41aded8471f  papers/v1_05/tables_as_tabular.lua
f82689721c472c7e52fba420e34d61dd6e4eaaa12ede4ff97c8d1e442dcb663e  papers/v1_05/v1_05_paper.md
6c98d3ff885bd1eb1f1017a55bc1f7229cbe40a1ff1511c3f10171fca057af54  papers/v1_05/v1_05_paper.pdf
ba22b42c055eff3250a1b4447a10d448735488f288b37154e7e63f3e7fa7c8d2  papers/v1_05/v1_05_paper_template.md
f6ca0657d93facc2a8f5672034335309ffc20d001135138beefb6fdadc6fe2b3  papers/v1_05/values_v1_05.py
d32d88ef0c2baf4efaf7d6cf2fff984dcfb02ae2edfcc9f47cadd72bae65fe57  scripts/build_charts_v1_05.py
3e2e3ad5d313dd7de437682aff031513c978d29d0d7b9e8606c7a6d894fc353b  scripts/build_paper_v1_05.py
```

**SHA-256 of the files of the report and the site entry, not public yet**

```
95fca32c74e1e9637609b4802c1673f8da60c31d9d3879e68683d07fa10c1ef1  reports/brief_v1_05_content.py
4f3e635785b4be7226bbcf64626a7ebaefa619a67fa51c733e4084789b726fbe  reports/build_brief_v1_05.py
c29f7706e06525f0f1717689fcd634d70db5198d5d068e739a83481963b58d90  scripts/site_v1_05.py
```

If one of these changes before it's published, the change gets its own entry.

**Effect on the question, the rules, the scorers and the result:** none.
