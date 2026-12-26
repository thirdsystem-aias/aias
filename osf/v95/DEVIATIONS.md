# v0.95 log. Entries are added in order; after the lock none is edited.

## Entry 0 (before the lock, December 25, 2026): what was done with the real figures
- `freeze_v0_95.py` copied naming and order by size from public commits. It prints the number of brands and of brands ever named in each set. It works out no correlation.
- The tests reproduce published totals from the inputs: v0.72 (0.385), v0.73 (0.489) and seven sets of v0.44. No separate set of v0.72 or v0.73 is printed. Naming against the Amazon ranks of v0.26 wasn't worked out.
- No average, interval or range was worked out on real figures. The scorers were run on made-up inputs of the same shape, and the real run was tried once to see that it refuses without the lock. It did.
- The rules were written with the published figures known (registration, section 2). The floor of 4 named brands was set before the counts were printed, with one exception: that only two rum entries are ever named was known from the paper of v0.72.
- Number: no branch, worktree or tag used v0.95 on December 25, 2026.
- Open: a separate review by a session that didn't write this.

## Entry 1 (before the lock, December 25, 2026): the review
A second session of the same AI model reviewed the kit. It wrote no part of the first draft. No pooled figure was worked out on real data, and no separate figure of the spirits or of the companies was printed.
- **The list, blind.** From the rule in section 3 alone it searched 83 study addresses (81 studies), 80 public papers and 249 registration files on public branches, and arrived at the same six studies and the same reason for leaving out v0.29 and v0.71. It had seen the number of studies and four categories in the text's header before. It missed v0.70, which the first list names and leaves out.
- **A scorer, blind.** Written from sections 4 and 5 before any script was opened, and frozen in a local commit at that point (SHA-256 352308938b2acb677903d106f908b19f38c61aab765ec8478e8e87245fb01af9). On 40 made-up records it gave the first scorer's words every time, and figures within 0.0000001. It is kept unchanged as `review/score3_blind_r0_v0_95.py`. It follows the rule of r0, so its words and its range with sets in studies differ from the rule in force.
- **No verdict.** The bar of 0.30 was chosen with most of the figures known, a no couldn't happen, and a yes would have changed nobody's plan (section 5). The bar and the three words are gone. The study is a summary under a rule fixed beforehand.
- **The range for the next category** used 5 degrees of freedom with sets in studies and 19 (two fewer than the sets) with sets alone. Both now lose two: 4 and 19. A made-up check shows that even so the range holds about nine new categories in ten, and the text says that.
- **v0.26.** Naming in place of recognition may raise the average. The text says so. The first draft printed three figures of v0.26 with recognition and called them published. They aren't: they belong to a correction of v0.26 planned for January 2027. They are out of the text and the scripts, and the repeat that needs them runs after that correction is public. The earlier drafts of this kit, which held them, stay out of the public history, so this branch starts with the present text.
- **Code.** A set without rows is refused by name; before, the scorer stopped with a program error. Tests: 10.

## Entry 2 (after the lock and before the sum, December 25, 2026): the texts for every place where zero can lie

**What.** The paper, the report for managers and the site entry were written on December 25, 2026, for each of the four sentences of section 5 of the registration and for the case in which only figures are printed. They also cover every way in which leaving one study out can call for another sentence, and the later repeat with recognition, there or not. A program takes the figures from `v95_verdicts.json` and `sets_v0_95.csv`, and later from `recognition_repeat_v0_95.json`, and chooses the sentences by fixed conditions. This entry was made at 11:35 US Central on December 25, 2026, and no average existed. A second session of the same AI model, which had written none of the texts, then read them as a critic. Its changes are listed below. They were committed at 11:22 US Central on December 25, 2026, in commit 9accc368, and no average existed then either.

**Read from the registration by program, word for word:** the four sentences and the advice beside them, limit 9, the group of twelve studies (section 9), the statement of interests (section 11) and the references. Where the fourth line says "The same, and we'd look for a fault of ours first", the texts print the third line's advice and then "We'd look for a fault of ours first." A pointer such as "(section 7)" is printed as "(registration, section 7)".

**What the texts add to the registration.** None of it changes a rule or a figure.
1. *Titles* are questions in every case, so that no title says more than its range.
2. *Zero is inside.* The paper adds that this is no evidence that size plays no part.
3. *Every set by name* with its figure, in the report's table and in the paper's appendix. For the spirits, the companies and naming in v0.26 we know of no earlier place where all of them are printed.
4. *Advice* is the registered line and nothing else. If only figures are printed, for which the registration has no advice, the report says not to plan on this summary.
5. The range of the sets alone is printed in the paper with the words that it's no forecast.

**What the second session changed.**
- The paper said that all figures of the single studies were public. The data were. The separate figures of the spirits and naming against the Amazon ranks weren't worked out, as section 2 of the registration says.
- Where the average is above zero and zero lies in the range by only one way of pooling, the paper now says "in at least one way of pooling".
- That fame alone would give such a link is said on the site only where there is a link.
- The texts name the studies without which another sentence would fit.
- A piece of advice of our own is out. "What we found" is now "What came out", since this is no test. The site entry had no caption for its table and has one.

**The promise on early use is met.** v0.72 and v0.73 promise that no result of theirs is used in client or sales material before their paper and full tables are public. The paper on both, "Sales or Fame?", and the two full tables have been public since the morning of December 25, 2026 (branches v0.72 and v0.73 on GitHub, and the paper on thirdsystem.ai). Nothing in this study has to wait for them any more, and the paper says so.

**No text calls a sentence confirmed, proven or a finding, and "bigger brands more" never stands without its range.** Tests hold both.

**What was looked at.** The made-up records are drawn at random. Of the real inputs only the number of brands and of brands ever named was used. No average, interval, range or set figure was worked out on real figures.

**Tests.** 175 combinations of where zero lies for the sum and for the studies left out, 25 for the later repeat, 13 cases and 12 drawn records, pooled by the study's own scorer.

**SHA-256 of the files**

```
17a968bc07053c6bdeb09e79e55be1589d56236873f1c74074a784ff146b71f1  papers/v0_95/texts_v0_95.py
356536056108a8c19f19cad0b7d0248e21caec0b8d3fa0b723b6647873bd9fff  papers/v0_95/v0_95_paper_template.md
10da155ad76637ea491c83dc2ede05506f19ee4ffbe689c1a776dfefacc9d3a9  papers/v0_95/texts_kit.py
e2df0382ddc2bb554abd1d5573deb4f4949178afb9d95f3ada5db41aded8471f  papers/v0_95/tables_as_tabular.lua
a7f4b6a41c4410152766c81ea38d4b5eb0b1c6020542a1cee5f0e8cd9e69f574  papers/v0_95/made_up_texts_v0_95.py
1371b4a852dc5d479f616d1135250ce5063ad19a8595c659dc367b4c5e5f6c67  papers/v0_95/test_texts_v0_95.py
```

**If a text changes after this.** The change gets its own entry, with the reason. Corrections of figures, layout and grammar are allowed. No sentence on what the result means is made stronger.

**Effect on the question, the sets, the rules and the scorers:** none.

## Entry 3 (after the sum, December 25, 2026): fixes to the texts, and what was checked

**When.** The summary was public before this entry was made (12:53 US Central on December 25, 2026). Whoever made these changes had seen the result. No figure and no rule is changed.

**Grammar.** "It should hold about nine in ten" left open what the nine are. The report and the site text now say "about nine new categories in ten", as the paper did.

**What was checked.** A program written apart from the scorers worked out the 19 rank correlations that can be made from `brands_v0_95.csv` again, with the counts of brands and of brands ever named, and did both ways of pooling with its own fit. The average, the interval and the range agree to three decimals for all sets and with each study left out, and so do the lowest and the highest average with one set left out. The four figures of v0.40 and v0.67 are the published ones and were taken as they stand.

**Which interval goes with which range.** The headline is *sets in studies*: 0.44, interval 0.27 to 0.57, range -0.13 to 0.79. The interval of the sets alone is 0.31 to 0.55, and its range is 0.02 to 0.73. The two pairs aren't mixed in any text.

**No sentence on what the result means is stronger than before.** The tests of the texts pass.

**SHA-256 of the file that changed**

```
c985278cc396afc1e909e32744bd528a449076e18068d7906ba2f5451e153d79  papers/v0_95/texts_v0_95.py
```

## Entry 4 (after publication, December 25, 2026): what the texts left out

**When and why.** This entry was made at 20:27 US Central on December 25, 2026, after the summary and its texts were public. Another session of the same AI model read the study as an outsider. A second one checked each point against the files. Both knew the result. No figure, no set and no rule is changed.

1. **v0.26 enters with another measure.** That study tested whether AI models recognize a brand, and its published figure was about zero over all 88 brands. This summary uses how often they name the brand. The registration says so, and says that this may raise the average. The paper, the report and the site text only spoke of a repeat to come, and the abstract said that all six studies had set naming beside sales. They now say what was done. Over the four sets of v0.26 the figure with naming is 0.24. Without v0.26 the average is 0.48, as the paper's table already had it.
2. **Two pharmacy networks are out,** Health Mart and Good Neighbor Pharmacy, because their size was measured in another way. The registration mentions two networks, a script names them, and the paper said nothing. With them the figure for pharmacies is 0.45, as v0.44 published it, in place of 0.52.
3. **The two intervals.** The fit puts the shift between studies at zero. So the headline interval is wider than that of the sets alone only because it rests on six studies. The paper now says so.

**Checked and left as it was.** The average with one set left out runs from 0.42 (without fast food) to 0.48 (without car makes) in the headline way of pooling, as printed. With the sets alone it runs from 0.41 to 0.47 (without cosmetics).

**No sentence on what the result means is stronger than before.** The report is now TS-BR-v0.95-r2.

**SHA-256 of the files that changed**

```
b6545bc7b204e1114091da4437587392d4ecc57aea508a77fce2483254b2ebf5  papers/v0_95/texts_v0_95.py
2066e85db437a1ce144775a9559e8ba6ab72ee35a02f196ac067adc63b4b1cc4  papers/v0_95/v0_95_paper_template.md
```

## Entry 5 (after the result, December 25, 2026): a report in plainer words

TS-BR-v0.95-r3 is a report in plainer words. It is now the report on the study's page. Another session of the same AI model wrote it after the result, and a second one worked out its figures again from the public files. No person checked the figures. The earlier versions stay available.

SHA-256 of the PDF: `aa03cdfe158a1d2a6d707e9ad0f3d27a628d1a8d7bd6826507360536161faca9`

**Effect on the questions, the rules, the registered figures and the verdicts:** none.
