# v1.04 log. Entries are added in order; after the lock none is edited.

## Entry 0 (before the lock, December 25, 2026): conflicts, and what was looked at

**Conflict of interest.** The general statement of December 24, 2026 stands in section 11 of the registration. v0.80 counts every brand that an answer names, so nobody can say today which brands this study will hold. Its list of ties (`osf/v80/prereg/ties_v0_80.csv`) marks brands that will probably be named, so the statement says "some of those brands are in this study". No brand was left out or chosen for that reason, and no rule here treats a marked brand differently. No new search for ties was made. The three makers of the models are tied to the group as section 11 says.

**Older answers.** v0.93's published codes of v0.75 and v1.28, and v1.29's public answers, read with v0.93's public reader: five categories, the three AIs of v0.80. They had been read before for other questions, and earlier the same day for the idea of this study: 65% of the three names stay among the first five with another kind of question, and 73% are the category's most named brands. No verdict was worked out from them.

**What they were used for.** The forecast of the registration's section 2, and these choices:

| Choice | What was compared | Taken |
|---|---|---|
| Length of the lists | Three and five names | Three. That is what a page would print. Five names is printed beside it |
| Main figure | Swaps won, against one half and against 55%; points between the two names, against 0, 3 and 5 | Points against 0. On made-up AIs it settles more often, both ways, than swaps won against one half. On the older answers a bar of 5 points gave CAN'T TELL in 73% of the draws |
| Cases a category needs | 3, 5 and 10 | 3. With 10, up to half of the categories left when answers followed fame closely |

The first forecast, with lists of three, was made by a trial script that used one AI's answer a question in part of the sets by mistake. It said yes 64%, can't tell 36% and no 0% for the figure taken here. The script in `review/` replaced it and says 52%, 47% and 1%. Both the choice of the figure and that of the bar were made with the first one.

**v0.80.** Its registration, scripts and log were read. No answer of it existed, and no lane of this program had opened one.

**Made-up answers.** The two scorers, the tests and the power table use nothing else.

**The group.** The register's second version, v0.80's Entry 8 and the other registrations say twelve studies. This is the thirteenth and was added after them. They aren't changed.

## Entry 1 (before the lock, December 25, 2026): the review by a separate session

Another session of Claude (Opus 5.6) read the registration and the scripts. It had written none of them. It used made-up answers and the older public ones, and opened no answer of v0.80, because none existed.

**A third scorer.** It was written from the registration's text alone and frozen in a commit before the scripts were opened (`review/blind_v1_04.py`, commit bfd117a1, SHA-256 `26de6751b24c9833a6db3d1bfbc1760b7ca3b1f00e7c56d39675d76cab346073`). `review/compare_v1_04.py` sets it against the study's two scorers on 84 made-up studies of 10 categories: five names an answer, with holes, refusals, level names, short answers, and one AI that refuses most of the time. The word, the main figure, its interval and the figures by category were the same from the first run. Two figures that are only printed beside it weren't, because the text left something open, and the third scorer crashed where a list is empty. The text now says it, and two places of the third scorer were changed to match and are marked. Then all three agreed in all 84.

**What changed in the text and the scripts:**

| Found | Change |
|---|---|
| Very strong habits of each AI give a yes in 98 of 100 made-up studies. The first table stopped at weaker habits (4 of 100). The text asked for a remark if the lead goes away against each AI's own leaders, and didn't say when that is | A fixed rule: a yes without a clear lead over that second rival is marked "only a matter of which AI", with its own row of consequences. Both scorers work it out. In 100 more made-up studies a line, the mark stood on every yes that came from habits alone (1, 77, 100 and 100 yeses, from strong to extreme habits) |
| The forecast hangs on car insurance, and the text said so in half a sentence | The forecast is given again without each category. Without car insurance the own list is 1.4 points ahead instead of 6.8, and a yes comes in 25% of the draws instead of 52% |
| Nothing would have shown whether the result hangs on one category too | Printed beside it: in how many categories the own list is ahead, and which category would change the word if it were left out |
| An answer without brand A has a free place, so the others rise by arithmetic. Does that help A's own list? | It doesn't. Both names of a swap are looked at in the same answers. With fame and luck alone, the own list loses by 5.9 points with five places an answer and by 5.3 without places (`review/free_place_v1_04.py`). The text explains it |
| If fewer than three other brands were named, the scripts filled a list with names that no answer behind it held | Such a list is shorter now. With five names an answer this hardly ever happens |
| Not said: that an answer without a brand counts, how level names are handled against the second rival, and over which brands the shares are taken | Said |
| "Instead of you" can be heard as "took your place" | Section 1 says what it means: named in an answer that doesn't name you |

The power table was run again with the changed scripts and two more lines. The rule for the three words, the bar and the length of the lists are as they were.

**Kept, after a doubt.** The word is a yes in 45 of 100 studies when the own list is really 3.6 points better. So a small gain will probably end as CAN'T TELL. A plain count without a word was considered. The rule stays, because both other words can come out in made-up cases that are plausible, and a count would leave every reader to decide alone whether a few points mean anything.

## Entry 2 (after the lock and before v0.80's first call, December 25, 2026): the texts for every ending, and a fourth scorer

**What.** The paper, the report for brand managers, the site entry and one chart were written for every ending of the registration's section 7, for too few categories and for no result of v0.80. Programs take the figures from `v104_verdicts.json` and `v104_swaps.csv` and choose the sentences by fixed conditions. The files were finished at 20:30 US Central on December 25, 2026. This entry was made at 21:50 US Central on December 25, 2026. v0.80 hadn't asked its first question, and no score of this study existed. The files become public with the result, and the sums show that they are the same.

**The fixed sentences** of section 7 and the statement on conflicts of interest are read from the registration by program and appear word for word.

**What the texts add to the registration.** None of it changes a rule, a figure or a word.

1. *Two marks.* "By little" and "only a matter of which AI" stand beside the word wherever it is given. With the second mark, the title gives the registered advice (find out which AI it was). The win of the list stands in the text.
2. *Too few categories.* The word is CAN'T TELL and no average is interpreted. The chart and the table still show the categories that had three cases.
3. *One category.* If the word would change without one category, all three texts name it. If there are several such categories, they name each one.
4. *Two cautions for managers* that go beyond section 7 and promise nothing: ask to see the category's leaders beside a list of your own, and don't say that the brands on it took your place.
5. *Titles.* The titles of the report and the site give the registered advice of the ending in plain words, or ask the question if there's no advice. The paper has one title for every ending.
6. *The leaders' lead.* If the leaders win, the texts give the distance from their side, without a minus sign. The table and the chart keep the sign of the registration, and the texts say so.
7. *Brands.* No brand is named in the paper, the report or the site text. Every case is in the public file.

**The titles**

| Ending | Title |
|---|---|
| Your list tells more | AI left you out. Look at who it named |
| The same, by little | AI left you out. It helps a little to see who it named |
| The same, only a matter of which AI | AI left you out. First find out which AI it was |
| The leaderboard tells more | AI left you out. Look at your category's leaders |
| Can't tell, too few categories, no result | AI left you out. Does it matter who it named? |

**Tests.** 432 made-up result files (nine sizes of the main figure, two widths, four sizes against the second rival, none to three categories on which the word hangs, two signs for lists of five) and nine sets of made-up answers read by the study's own scorer. In each one the sentences that belong are there and those of other endings aren't. The programs stop if a word or a mark doesn't fit its figures. The session that wrote the texts also tested them.

**A second reading.** Another session of the same AI model, which had written neither the study nor these texts, read them for every ending, before v0.80's first call. It opened no answer. It changed this:

- The titles of the report and the site, which were hard to understand, and most sentences around the figures.
- The paper said that the words "hang on a single category" also when there were several, each of which could change them alone.
- Without a result, the report still advised to look at the leaders. It now says that the study gives no advice.
- "1 points", and a lead of the leaders printed as a negative lead of the own list.
- The site named the brand's own list without saying what it is.

**A fourth scorer.** The session that wrote the texts had first written one from the registration's text alone and froze it before it opened the scripts (`blind649.py`, SHA-256 `91f15ad02a93046aa6b446243a277d21f9938ce79f90212aa1d245b3e2911e07`). On 234 made-up sets of answers the word, both marks, the main figure, its interval and the figure against the second rival were the same as the locked scorer's every time.

**SHA-256 of the files**

```
a7fc168a13567e2d0e369229dc6fdffac0b173292c5901a0e1efa3dc92863ef7  papers/v1_04/fill_paper_v1_04.py
47bbb8f583c9e6bba117bff4652caed12fbef36311e16295a3acf507f2f89b9e  papers/v1_04/kit_v1_04.py
4819563356e6d1ab9c44ffed7c23302317db63b2434f6fe41bc7458ed8539b7b  papers/v1_04/made_up_texts_v1_04.py
e2df0382ddc2bb554abd1d5573deb4f4949178afb9d95f3ada5db41aded8471f  papers/v1_04/tables_as_tabular.lua
3202b6a58653c75fdd720b0559cf0da14be8954fbddb0b14a65a5817a2566dac  papers/v1_04/test_texts_v1_04.py
abddd68d37fdaa214e4723714114220b5af8ead79e73ff9f6e702ea263284c73  papers/v1_04/texts_v1_04.py
d3426e4169c09e721b970971dc820a1fba9f0c47bc277823be7e8e210b18e066  papers/v1_04/v1_04_paper_template.md
f99baf40712fd9ab17c3afd5a4422a7fa1842b2dd4f7ab43cdc609d70a860179  papers/v1_04/values_v1_04.py
aa170444543cbbb926c5d9caec3a030251b1ce312552a77ad01c4851f7adfb56  reports/brief_v1_04_content.py
e247d885bb7647a0edf2873fa4210ead1f7d1b8fb8a5fb97037d79e6bb352917  reports/build_brief_v1_04.py
fe13ed4fa3d52908625ee6801df513bd5410ac5c5f751885ee2655c9c4f6659a  scripts/build_charts_v1_04.py
4e0742a7a927fe157e0d4a20f1c4810d223e29017e22f9d51ce140e36ed02a15  scripts/build_paper_v1_04.py
1eed8cab542d059ef60196963e97d1e667ebcaa07edd429b8afedbae7f34345e  scripts/site_v1_04.py
```

**If a text changes after this.** The change gets its own entry, with the reason. Corrections of figures, layout and grammar are allowed. No sentence on what the result means is made stronger.

**Effect on the question, the rules and the scorers:** none.

## Entry 3 (after the result, December 26, 2026): the paper, and what changed in the texts after the score

**What is published with this entry.** The paper of this study, its figures and the programs that fill and build it. The report for brand managers and the site entry aren't public yet. The points below that concern only them say so.

**A promise kept late.** Entry 2 says that the files of the texts become public with the result. The result was published on December 26, 2026, without them. The paper's files are public from this entry on, in their present form. The versions with the sums of Entry 2 and the programs that tested the texts aren't public yet.

**Who and how.** A separate session of Claude (Opus 5.6), which knew the result, read the filled texts against the result file and the registration, before any of them was public. No result, word of the rule, label or scorer changed. No sentence on what the result means was made stronger.

**In every text**

- The number of studies in the group. The texts said thirteen, which was right when they were written. The public register lists fifteen by now.
- A sentence that five studies use the same answers of v0.80 (v0.94, v1.04, v1.05, v1.45 and v1.47), so they aren't independent and two that agree aren't two proofs.
- The paper says that sentences were added or reworded after the result, and leads to this log. The report and the site entry will say it too.
- The programs that tested the texts check them as they were before the result. They aren't kept up.
- The program that fills the paper checks that it names the author's employer in the Declarations only. It now looks for that one name. Before, it had a longer list of words. No sentence depends on it.

**In this study**

1. The report had a paragraph "A small gain mostly ends this way". It read as if there were a small gain. It now says that an open result isn't a tie, and doesn't show that a brand's own list is a little better. The paper's discussion says the same.
2. The paper's file carried its title twice, once as the subtitle.
3. Report only: the first page showed the number of categories in which the own list was ahead. That leans to one side under a result that can't tell. It now shows how many names of each list came back. The number of categories stays in the paper.
4. Report only: a third page has every category. It also gives the side count with lists of five names, whose range lies above zero, and says that it has no verdict and doesn't change the result. The paper had it already.
5. The paper quotes a registered sentence that has quotation marks of its own. They are single ones now, so that the two pairs can be told apart.

**SHA-256 of the files published with this entry**

```
dbe8b34e73429ecebc8e38f9db1f27fd90d45bdc8c39f08c6c9d33acca95d134  papers/v1_04/figs/chart_01_points.pdf
53044aa3ebe1728f4ec78b6da7b8e7d633436b9f4ab42cfc0d624c6ac880e532  papers/v1_04/fill_paper_v1_04.py
eff1780c38b2e008946d999cb09641ac4c1542831dfde4901188c0881ef57dce  papers/v1_04/kit_v1_04.py
92fdf975c1da2753bcdcc6939413cc5a9e8bc7422e426520b1fb319057fc99bb  papers/v1_04/provenance.json
e2df0382ddc2bb554abd1d5573deb4f4949178afb9d95f3ada5db41aded8471f  papers/v1_04/tables_as_tabular.lua
5ff4abc3484f69d514106a0e992b1b72d482bbec92bd094736b26b10ef1a95b5  papers/v1_04/texts_v1_04.py
14b181962726cf8a7ce7a58574f10117d03452b2fedfb0dbf6cdd94d6804868c  papers/v1_04/v1_04_paper.md
a7559841a0925f35bd77fdf9eb9cc25563633117fdb538afd6b890c82fad1ef5  papers/v1_04/v1_04_paper.pdf
5022ebc984a79ef43ca9a368d9cc20fadf26c1836a37a09bea37f974b3cdaaf7  papers/v1_04/v1_04_paper_template.md
f99baf40712fd9ab17c3afd5a4422a7fa1842b2dd4f7ab43cdc609d70a860179  papers/v1_04/values_v1_04.py
fe13ed4fa3d52908625ee6801df513bd5410ac5c5f751885ee2655c9c4f6659a  scripts/build_charts_v1_04.py
4e0742a7a927fe157e0d4a20f1c4810d223e29017e22f9d51ce140e36ed02a15  scripts/build_paper_v1_04.py
```

**SHA-256 of the files of the report and the site entry, not public yet**

```
03168ffecfdddcefd5ba625c9fc32d505644b601411ca81a5a2bc71f8558e951  reports/brief_v1_04_content.py
765fe6e94b937b9df367b9b154167b137e57b9ba924a80c32f2ccde604c8ef68  reports/build_brief_v1_04.py
1fbfe4e0fc50ebb687dab5176c5431b58aaea3c491e07f705b6d910dc5b0115d  scripts/site_v1_04.py
```

If one of these changes before it's published, the change gets its own entry.

**Effect on the question, the rules, the scorers and the result:** none.
