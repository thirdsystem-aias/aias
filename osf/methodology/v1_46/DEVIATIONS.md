# v1.46 DEVIATIONS

## Entry 0 (ex ante, 2026-12-25): what was known before the lock

- **Tuning.** All seven counts were run on v0.75, v1.29 and v1.44 in five categories before the text was written. The first run of the rule picked another way of counting by 0.008; the line on level ways came after it (registration, section 3).
- **The test answers.** They were opened by program to check that they load. Printed: 1,584 answers, the numbers of brands and questions by category, and 0 differences in 6,264 cells against v0.44's published codes. The first two lines of v1.29's table of codes were also printed: one answer on headphones, two brands. No rate and no figure of the test was printed.
- **Conflict of interest.** The lists of brands are those of v0.44, v0.19 and v0.22, unchanged, and their records of ties stand. Denon and the supply ties of car brands are named in section 11 of the registration.
- **Review.** See Entry 1.

## Entry 1 (before the lock, 2026-12-25): what a separate review changed

A second AI session, which wrote none of the study, reviewed it. It computed no figure of the test.

- **A scorer from the text alone.** It was committed before the other scripts were opened (`review/score_blind_v1_46.py`, kept as it was). It agreed on the figure, the interval and the pairs of the plain share. It read "the set" in step 6 as both sets together, where the first two scorers take the question's own set. In 80 made-up studies that changed 21 words. The step now says which set. The meaning is that of the first scorer, which is also how the pairs were counted in the choice. `scripts/score3_v1_46.py` is the same scorer with that reading corrected, and it runs after the other two.
- **The question.** The title asked whether the share of mentions depends less on who wrote the questions. The test can't tell writers from chance differences between questions, so the title now asks what the test answers (section 6).
- **The choice.** Section 3 now says what the line on level ways did. The share within each answer is printed beside the winner in all eight categories.
- **What the share of mentions hides** has its own table (section 7).
- **What had been seen.** v1.29 published the average number of listed brands an answer for each of its two sets, over five categories together. The first text didn't say so. Nor did it say that two lines of codes had been on the screen.
- **Made-up AIs.** Four lines were added to `power_v1_46.json`, with the coverage of the interval. The eight earlier lines are unchanged to the last digit.
- **Declarations.** The ties with the makers of the models were missing.
- **Not changed:** the way of counting that is tested, the data, the figure, the bar and the rule for the word.

## Entry 2 (after the lock and before the score, December 25, 2026): the texts for every ending

**What.** The paper, the brief for brand managers, the site entry and one chart were written for every ending: CONFIRMED, FALSIFIED, UNDETERMINED, and UNDETERMINED for want of six categories. Programs take the figures from `v146_verdict.json` and choose the sentences by fixed conditions. When they were last changed, at 11:42 US Central on December 25, 2026, the study hadn't been scored. The sessions that wrote and read the texts opened no answer and worked out no figure of the study. This entry was made at 11:47 US Central on December 25, 2026.

**The fixed sentences** of section 7 are read from the registration by program and appear word for word, without their pointers to sections and lines of the registration ("section 6", "line 1"). The brief gives no other advice. The first three declarations of the paper are those of section 11, word for word.

**What the texts add to the registration.** None of it changes a rule, a figure or a word.

1. *Listed brands an answer.* Section 6 says that a difference of less than about two standard errors between the two sets can be chance between questions. The texts count the categories with two standard errors or more.
2. *All seven ways in the services.* The rule of section 3 is applied to the scorer's table, and the way that it would pick there is named. The texts say that this was seen after the choice and is no test of it.
3. *The share within each answer.* "Better" and "worse" are said only if the two ways are over 5% apart, the registered line for level ways. If the share within each answer moved less by under 5%, the texts say that too, because the registration promises to say when it does better.
4. *Why it is undetermined.* The texts say which part of the rule isn't met: the interval, the bar or the pairs told apart. If the bar is missed and the whole interval is below 1, they say that the share of mentions moves a little less.
5. *Falsified with an interval wholly below or above 1.* The texts say that a gain of under 10% remains, or that the share of mentions moves more.
6. *Variations.* The scorer's file has a word beside each variation, and the registration gives them none. The texts print figures only, and name those on the other side of the bar. A variation without a figure is named apart.
7. *Too few categories.* The texts interpret no figure.

**A second reading.** Another session of the same AI model, which had written none of these texts, read them for every ending, before the score. It changed this:

- The site's sentence for UNDETERMINED said that we can't settle which count is steadier. That is false where the whole interval is below 1. It now gives the figure and the word.
- The texts explained a gain by longer lists. The registration says that most of it isn't about long lists. They now speak of the listed brands an answer names.
- If CONFIRMED, the site names the number of listed brands an answer beside the share of answers, as section 7 asks. The abstract says that the share of mentions is never printed alone.
- The one line of the site and the brief say that a move is set against the gaps between brands. Without that, a share of 8% would seem steadier than one of 40% merely for being smaller.
- The share within each answer is printed on the site too, and its pairs told apart stand beside those of the plain share.
- The texts said that the rules "allow no further advice". The registration doesn't say that. They now say that we give no other advice.
- The brief explains "v0.75" and "Presence", which stand in the registered sentence.
- A variation without a figure had been counted as lying on the other side of the bar.
- Too few categories is called undetermined on the site, as in the paper.

**Tests.** 2,160 made-up result files (ten forms of the main result with every form of the readings beside it, with six and eight categories) and ten sets of made-up answers scored by the study's own scorer. In every one the fixed sentences that belong are there and those of other endings aren't.

**SHA-256 of the files**

```
804555694f5d815e1941ba8fbaece0d5df3c4d38d81d90c9a9808f1e5bf3481e  papers/v1_46/kit_v1_46.py
904a8e2a760ce3363785cf9bc380708c648934b8348c04b9f0e985e45926c483  papers/v1_46/values_v1_46.py
70931b5db9c21d6b5f2fd6543a5950a3e6b42b0421ab3a64f789384d7d46ed76  papers/v1_46/texts_v1_46.py
e4f1114c59f1563d9cb75b638756f833d71e7ec0cd0b819829bbdba448ae85dd  papers/v1_46/v1_46_paper_template.md
ef5d042aaaa8eef5ccdd7bbe58c029a909dea6b24d93feacd4c030877d22d6fb  papers/v1_46/fill_paper_v1_46.py
e2df0382ddc2bb554abd1d5573deb4f4949178afb9d95f3ada5db41aded8471f  papers/v1_46/tables_as_tabular.lua
24a63b30367e512f9dd414f8c3ce710b6aadaa76738ea5a842177e05c9d79886  reports/brief_v1_46_content.py
539d874508c8817d8cab651dc57b1196b005bed4b0d8eac7588936ac07b91975  reports/build_brief_v1_46.py
059e8ae3a76235b865819d47e411703c1c859e5605718fed8858accb0a6fd898  scripts/site_v1_46.py
53c73d4aa88fba422256b490bb6eac69679e087a85af350057110f83aa27ee22  scripts/build_charts_v1_46.py
f627bdc00f3bf725992d5d8cf7f0413fa3222314c85b0f5a0c11c10f90d27ef6  scripts/build_paper_v1_46.py
c2d07c8888393ac7fcc27a4bad90953be1fc0c66df5893089228efd2420cd1e4  papers/v1_46/made_up_texts_v1_46.py
eaa3631c796e2fe40ce5400823fd9fe90809e0bbe59ac5758b63484c322dbcce  papers/v1_46/test_texts_v1_46.py
```

**If a text changes after this.** The change gets its own entry, with the reason. Corrections of figures, layout and grammar are allowed. No sentence on what the result means is made stronger.

**Effect on the question, the data, the rules and the scorers:** none.

## Entry 3 (after the score, December 25, 2026): one row beside the test, and corrections to the texts

**Why.** The study was scored on December 25, 2026 (commit 1379f2d1), and the texts of Entry 2 were filled from `v146_verdict.json`. Another session of the same AI model then worked out the figures again from the public answers with a program of its own. The main figure, its interval, the eight categories, the pairs told apart and ten of the eleven variations agree to nine decimals. So do six of the seven ways of counting in the services. The seventh, the odds, wasn't worked out again. One variation doesn't agree with the text of the registration.

**One row isn't what the registration describes.** Section 4 asks for the result "with every brand named at least once". The scorers' row `brands from 0%` holds every brand of the lists, because a floor of zero lets a share of zero in. Of 156 brands, 26 were in no answer. All three scorers read it that way, so their agreement couldn't show it. By the words of the registration the row is:

| | Figure | Pairs, plain share | Pairs, share of mentions |
|---|---|---|---|
| As scored, all 156 brands | 0.8803 (0.7343 to 1.0555) | 64.9% | 64.2% |
| Brands named at least once, 130 | 0.8796 (0.7324 to 1.0564) | 64.4% | 63.4% |

Both round to 0.88 (0.73 to 1.06). The row has no verdict. The paper now calls the scored row what it is and gives the other figure beside it. `posthoc/named_v1_46.py` works it out with the scorer's own functions. The scorer's file stays as it is.

**Two roundings in the registration.** Section 6 prints 0.91 for line 2 and 28 for line 9. The file `power_v1_46.json` has 0.9155 and 28.5, and the paper prints 0.92 and 29. The caption now says so.

**Corrections to the texts.** No sentence on what the result means is stronger than before.
1. *Which average.* The average moves of 0.50 and 0.44 are geometric means. The paper said "on average", and a reader who averages the table gets 0.54 and 0.47.
2. *Seven of eight.* The share of mentions moves less in seven of the eight categories, and by 10% or more in only three. The paper and the brief now say both.
3. *The third scorer.* The paper said that it was written from the registration alone. It now adds that it read one word in another way and was corrected before the lock (Entry 1).
4. *Grammar.* "In 1 of them" is "in one of them".
5. *Site.* The entry no longer lists the categories as industries, because the site gives none for studies of method.
6. The texts point to this entry.

**SHA-256 of the files that changed or are new**

```
be63ab8e7ededf92b9790b4d4133455e9f7ae96b50dedb388a208d6d137cfeab  papers/v1_46/test_texts_v1_46.py
047180cf3bb135c705b38881f22b1384bad6a002a71c6c0cd8c34be5e58355aa  papers/v1_46/texts_v1_46.py
69ae585270321c96290dfdc8ce0cfc52e6af3b5405d36b280773d01153a297c9  papers/v1_46/v1_46_paper_template.md
b37faf2662ee0d12771184044c9962089ea3ed9303778135c9472ce9f99f49ff  papers/v1_46/values_v1_46.py
2fb74e4816535af6f4812c858f786056e5f16fb9c9953a7e584bd9d339046530  reports/brief_v1_46_content.py
2080ee13019857ff18981447e93777d6282a9bc90b01358518fe05dd34cd67d6  scripts/site_v1_46.py
7befabcef5d32ef67f356f2fe122fd1f780d92d9e167392592f3062d0694dc19  osf/methodology/v1_46/posthoc/named_v1_46.py
d7eef89e45849ae323e9c0eb91de7273325480cd4544b24ec1e8e6223bb8cc0c  osf/methodology/v1_46/posthoc/named_v1_46.json
```

The other files of Entry 2 are as they were.

**Effect on the question, the data, the rules, the scorers and the word:** none.

## Entry 4 (after the result, December 25, 2026): a report in plainer words

TS-BR-v1.46-r2 is a report in plainer words. It is now the report on the study's page. Another session of the same AI model wrote it after the result, and a second one worked out its figures again from the public files. No person checked the figures. The earlier version stays available.

SHA-256 of the PDF: `bf3e5598a1a2ee7d889a47a3aef670d1282cb5684a1f716f2df5388d72ec9d59`

**Effect on the questions, the rules, the registered figures and the verdicts:** none.
