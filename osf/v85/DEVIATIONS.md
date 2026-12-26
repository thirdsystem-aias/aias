# DEVIATIONS: v0.85 (does your line work on AI?)

Dated entries, oldest first. The registration is `prereg/PRE_REGISTRATION_v0_85.md`.

## Entry 0: conflict of interest (December 25, 2026, before the lock)

The statement of the registration's §8 is the whole of it. No brand of the author's employer or of the group it belongs to is among the brands used. No search for agency or supply ties was made, and none is claimed.

## Entry 1: separate review (December 25, 2026, before the lock)

Done by another session of the same AI model that drafted the study. No model was asked anything. What it did and changed:

1. **Blind scorer.** Written from the registration's text and the layout of the files in `prereg/`, and frozen before any script was opened (SHA-256 `538ea8ccd0426b40b412ccc229ba496322ef42f6032278217284899820205154`). On made-up answers it agreed with the study's scorer on the main label and figure. Seven differences: whether the leader of a category can be a brand outside the list, how places inside a category are scaled, whether "&" cuts a name such as H&M, which full stops cut (not the one in "Carl's Jr."), and whether fame weighs the models the same when answers are missing (five unclear sentences, now clear; for fame the study's scorer was changed); one error in the study's scorer, which gave equal lifts different places when their sums differed in the last digits (now rounded); and one error of the blind scorer itself with a web address in a table. `checks/blind_scorer_v0_85.py` is the version after that.
2. **The ideas.** Read against a rule written down first: an idea names no kind of product, customer, place or company fact that the line doesn't name. 27 of the 158 ideas were reworded, because they leaned on what the brand sells (beef for Wendy's "Always Fresh. Never Frozen.", coffee for Starbucks, treats for Dairy Queen), or pointed to a campaign or a model name. Two lines went out, Arby's and Chrysler's, because nothing is left to ask for. The mark of Auntie Anne's line changed to "can't be checked". The reviewer had seen the brands beside the ideas, so this wasn't a blind reading.
3. **The main test.** An AI that only knows what each brand sells or is known for passes it. The registration now says so in its summary, in §5, and in a fixed sentence after CONFIRMED. The words for FALSIFIED said "hardly more often", which would be wrong for a real gain of six points; they now give the bar. The figure without cars and fast food is printed.
4. **Files.** The public tables listed the lines in the order of people's scores, though without the scores. They're now in the order of the alphabet. Two descriptions of characters weren't on the pages given as their source; both were changed.
5. **An interval.** The error of the partial rank correlation used n - g - 2 and now uses n - g - 3, the usual one.

## Entry 2 (after the lock and before the first call, December 25, 2026): the texts for every ending

**What.** The paper, the report for brand managers and the site entry were written for every ending of the registration's §6: CONFIRMED, FALSIFIED, UNDETERMINED and too few answers, with all three readings beside them. Programs take the figures from `v85_verdicts.json` and `v85_coded.csv` and choose the sentences by fixed conditions. When this was written, at 08:47 US Central on December 25, 2026, the study's data folder held one file, the check that the models are served, and no file of answers.

**The fixed sentences** of §6 are read from the registration by program and appear word for word.

**What the texts add to the registration.** None of it changes a rule, a figure or a label.

1. *A link the other way.* The rule for "little or no link" asks only that the interval ends under 0.30. An interval wholly below zero gets that label too, although better known lines would then lead less. Made-up answers showed it. The label and its sentence stay, and the texts then add that the interval is below zero.
2. *A loss.* If the whole interval of the main figure is below zero, the texts say so beside FALSIFIED.
3. *Four descriptions that the registration doesn't list by name:* on how many ideas the owner is named most, how many lines have a lift of zero or less, how many lines known in 90% of answers have a lift under ten points, and the brand named most on each idea. The last one is needed for §6, which promises that the figures by line show who is recommended; the scorer's table has only the leader.
4. *Too few answers.* The scorer's file still holds figures. The texts name the model and the reason and interpret none of them.
5. *Conflicts of interest.* The registration says that some brands "may be in this study". The texts say that some are, because v0.75's registration, public before this lock, lists ties with brands of this study. The paper also names the ties with the makers of the models, which the registration gives by reference to v0.80.
6. *After a yes.* All texts say that a gain may only mean that an AI knows what the brand sells. The report tells managers not to use it to defend a line or its budget.

**People's scores.** No program of the texts opens the survey's table, and a test holds it. The two rank correlations with the scores are printed, as registered. No score of a line is.

**Tests.** 504 made-up result files (seven forms of the main result, each side reading, with and without every warning) and 14 sets of made-up answers read by the study's own reader and scorer. In every one the fixed sentences that belong are there and no others. The people's scores in them are made up as well.

**SHA-256 of the files**

```
1052a73acd8c7c2d8a243bd7a8032702abefda849265d50d7359616574fa8579  papers/v0_85/values_v0_85.py
7c63344220d275b454d267db4356aefbc4b3e6f0db9a8728df5496bf19e35672  papers/v0_85/texts_v0_85.py
530b00d57a12e833b91300350d0c94a705ac5eb726b7038854e7459011cdd986  papers/v0_85/v0_85_paper_template.md
0f8848eec5b9d58d3a5e92cfdedb33e8771686388ba9ffdc33a2ec74a036926a  papers/v0_85/fill_paper_v0_85.py
e2df0382ddc2bb554abd1d5573deb4f4949178afb9d95f3ada5db41aded8471f  papers/v0_85/tables_as_tabular.lua
ea30746ade2b5ff8501e056548795f4ebc6c524ae4c3105768333cb881f6774a  reports/brief_v0_85_content.py
4061a309e34b4e6d0483f96bd1c23445d4994276001d3b7b968dbb399918a9f4  reports/build_brief_v0_85.py
b8e6ba744a65e87cf197a056755d08316b7d42bb288027e222f0d70ba5d8770b  scripts/site_v0_85.py
26ff40eafb02346771c8e9d0edfd71409937f860daa0f164870881b5ebe0b925  scripts/build_charts_v0_85.py
9020c3d1f8a174206520bfe83029ddf96639c9f0189590412bea075a1a70734d  scripts/build_paper_v0_85.py
122c30449703dafdc1dee1b1b17a8566dfba1779bf2ab330cd6fa5e34c000c8c  papers/v0_85/made_up_v0_85.py
c03bff70cb1dab36fcf79b6724a9ec25bfc0551e3e31ff1e23d1a67fc06e978c  papers/v0_85/test_texts_v0_85.py
```

**If a text changes after this.** The change gets its own entry, with the reason. Corrections of figures, layout and grammar are allowed. No sentence on what the result means is made stronger.

**Effect on the question, the lines, the ideas, the questions, the rules and the scorers:** none.

**Public before the first call.** The files stay with the author until the paper is published.

## Entry 3 (after the first call and before the score, December 25, 2026): corrections of the texts of Entry 2

**What.** Another session of the same AI model that wrote the texts of Entry 2 read them as a critic, on made-up results of every ending. It corrected them while the answers were being collected. It opened, counted and listed no answer. This entry was made at 10:43 US Central on December 25, 2026, and no score existed.

**Why now.** Some sentences were untrue for some results. After the score, a correction could be steered by the result.

**A. Figures, layout and grammar, which Entry 2 allows.**

1. *Counts that were wrong in some cases.* The three models "were each asked" the 568 questions, where the paper said that they answered them. A line rests on "at most" 12 answers, and the line itself on at most six. The count of owners named most is by line, since a line has two ideas. The report's lines that "gain nothing" are now "no gain, or a loss".
2. *Categories left out.* "It changes without cars, hotels and spirits" could mean all three at once. The rule leaves out one at a time, and the text now says so.
3. *Time.* A collection of under 45 minutes would have been printed as "about one hour". It is now given in minutes, from the first call to the last.
4. *Rounding.* Paper and report say that a printed difference can be one point off.
5. *Layout.* The paper's table of categories says which figures are percentages and which are points. The figures at the right of the chart have a heading.
6. *Grammar.* Three places where "line" or "sentence" pointed to the wrong thing, and two models that differ from the average, are worded clearly. A figure below zero is called a difference, where it was called a gain. The bar of ten points is said to be three times the usual share only when it is added to that share.
7. *Voice.* The site text says "we", as all texts of Third System now do. It said "I". Paper and report had no such place, apart from the paper's registered statement of interests, which stays.
8. *Dates.* Paper, report and site text now say that some wording was corrected before the score, without sight of any answer.

**B. Sentences that say less than before.** Entry 2 doesn't list this kind of change by name. It rules out stronger sentences, and none of these is stronger.

1. *Confirmed, with the middle line under the bar.* The texts said that a minority of lines carries the average. The figures only show that fewer than half of the lines reach the bar, and the texts now say that. The titles of the report and the site text then say "some brands".
2. *Confirmed.* The paper said that two readings beside the label "narrow this a little". That is untrue if neither gives a clear result. It now says that they can't settle it.
3. *Falsified.* The titles said "little more". A gain of eight points would be large for a small brand, so they now say "under ten points more". "Its result fits that advice" is out of the paper. The site text said that the test "failed", which could be read as a broken test, and now says "is falsified".
4. *Falsified.* The sentence that a model can know a line and still not recommend the brand appears only if there are such lines. It now gives their number and speaks of a gain under ten points.
5. *Known lines.* If no known line has a lift under ten points, the texts say so, and the sentence on two different jobs or matters is left out of the paper and the report.
6. *Averages.* The report speaks of the brands "on average", where it seemed to promise something about the reader's own brand. The paper's discussion and the site text say so too.
7. *Falsified.* The paper's discussion gave "about one answer of twenty" as if the answers had shown it. It comes from the made-up model of the registration, and the text now says so.
8. *The method.* The models "are asked to recommend" a brand. Lines "were expected" to be near their ceiling. The ideas follow their rule on extra facts by intention. The reading for practice "follows" the registered one, since the paper adds words of its own.

**Left as it was.** After FALSIFIED with an interval above zero, the texts say "if at all" or "if anything" and also "There is a gain, and it's under ten points." The registered sentences do the same. Taking the first words out would make the texts firmer, so they stay.

**The registered sentences of §6** are the same, word for word. No condition of a label and no figure of the scorer is touched.

**Tests.** The 504 made-up result files and 14 sets of made-up answers of Entry 2 pass again, with three new tests for the points above.

**SHA-256 of the files, which replace those of Entry 2**

```
3fa32385bfbcaa6aec6e0580bd7ccf12aeb79a9a63ee1e8825b43ff8dd875465  papers/v0_85/values_v0_85.py
1b368078fd48bb9422910179d4857d7cb80339dd238ffec9c27a9df56302353d  papers/v0_85/texts_v0_85.py
9e91b14ee4804450ff9cfbea6e3f7993b3c8fb3329bb9e3986abe92ebc55ce0c  papers/v0_85/v0_85_paper_template.md
0f8848eec5b9d58d3a5e92cfdedb33e8771686388ba9ffdc33a2ec74a036926a  papers/v0_85/fill_paper_v0_85.py
e2df0382ddc2bb554abd1d5573deb4f4949178afb9d95f3ada5db41aded8471f  papers/v0_85/tables_as_tabular.lua
8941e8d96113c92f89664da75f03af36dc8c2abf0732d55d8c7b566d6d184f4e  reports/brief_v0_85_content.py
4061a309e34b4e6d0483f96bd1c23445d4994276001d3b7b968dbb399918a9f4  reports/build_brief_v0_85.py
60f7b8809acda052b3ace7795ef3dc56f84f8cd846e114a47b1bcf2949fddea3  scripts/site_v0_85.py
f5ab5378b46a7f49f8ec9c32756afc6d3a3b58fce90d6392031e18e622b664c4  scripts/build_charts_v0_85.py
9020c3d1f8a174206520bfe83029ddf96639c9f0189590412bea075a1a70734d  scripts/build_paper_v0_85.py
122c30449703dafdc1dee1b1b17a8566dfba1779bf2ab330cd6fa5e34c000c8c  papers/v0_85/made_up_v0_85.py
94d583c5a5dc9ae1fe6b0848a82af118b4f808a8979e15a0baf69b5a1d942190  papers/v0_85/test_texts_v0_85.py
```

Of these, 5 are unchanged: `fill_paper_v0_85.py`, `tables_as_tabular.lua`, `build_brief_v0_85.py`, `build_paper_v0_85.py`, `made_up_v0_85.py`.

**Effect on the question, the lines, the ideas, the questions, the rules and the scorers:** none.

## Entry 4 (after the score, December 25, 2026): corrections of names, grammar and layout, and a check made after the result

**What.** The score was made once, at 11:32 US Central on December 25, 2026, and the three scorers agree. Another session of the same AI model then worked out every figure of the paper, the report and the site text again with its own code, from the answers. All of them are right, with the two exceptions in B. It read the filled texts as a critic and looked at every page. This entry was made at 12:53 US Central on December 25, 2026.

**No rule, label, lift or interval changes. No sentence on what the result means is made stronger.** The scorer's files stay as they are.

**A. Display, grammar and layout.**

1. "1 points" is now "1 point". The scorer's own page, `data/outcome_v0_85.md`, keeps "1 points".
2. Names outside the list were printed from the reader's small letters. "Louis Xiii" is now "Louis XIII", and "H And M" is "H&M".
3. "3 level" is gone. The table names all brands that share the first place on an idea.
4. The headings over the tables of lines say that they hold what three AI models answered. The paper's list of ideas says that the ideas are no statement about any company, and that none of the claims was checked. Rows with a company's name could be read alone, and this makes such a reading harder.
5. The paper's Appendix B starts on a new page with its first table. Its heading stood alone at the foot of a page.
6. Paper, report and site text say that names and grammar were corrected after the score. The site text says that numbers are rounded.

**B. Two figures.**

1. *Time.* The calls took 1.45 hours from the first to the last. The paper said "about one hour" and now says "about an hour and a half".
2. *The Macallan.* The answers write this brand, which is outside the list, with and without "The", and the reader counted two brands. In the row of Jack Daniel's line the brand named most now has 58%, where the table said 42%. The brand is the same. No other row, no lift and no leader of a category changes.

The scorer's page gives made-up lines a brand in 62% of answers and the paper in 63%. The figure is 62.5%, and the two round a half differently.

**C. A check made after the result, outside the registration.** Before the score, the names outside the list were printed and none was joined to a listed brand. The list itself counts some hotel names with their owner, such as Hampton with Hilton. Four other hotel names were left as they are: Kimpton (four answers), Six Senses (two), Westin and Miraval (one each). Four Volkswagen models (Golf, Jetta, Passat, New Beetle) stand in one answer that also names Volkswagen. `papers/v0_85/posthoc_joins_v0_85.py` counts them with their owners and runs the study's own scorer again.

| Figure | As scored | Kimpton, Westin and the Volkswagen models joined | Six Senses and Miraval joined as well |
|---|---|---|---|
| Lift | 23.8 (15.1 to 32.5) | 23.8 (15.1 to 32.5) | 23.9 (15.2 to 32.6) |
| Lift in hotels | 24.3 | 23.6 | 25.7 |
| Leader less owner | -15.9 (-30.7 to -1.0) | -15.8 (-30.6 to -0.9) | -15.9 (-30.7 to -1.0) |
| Claims that can be checked less the others | 9.8 (-9.7 to 29.3) | 9.8 (-9.7 to 29.2) | 9.5 (-9.9 to 29.0) |
| The line's owner named and no other | 83.5% | 83.7% | 83.7% |

Every label stays the same, also without each category. In the table of lines, Marriott alone would be named most on the idea of Hyatt's line with the first join, and Hyatt and Marriott together, as printed, with the second. The two rank correlations with people's scores were worked out for neither join. The paper prints this check in section 3.8.

**D. The split between the lines, said sooner.** The average of 24 points stands beside a middle line of 1 point, and 38 of the 77 lines have a lift of zero or less. All three texts said so further down. The report's first paragraph, the paper's abstract and the site's summary now say it as well. The report's first number says that it is an average. The abstract said that the question "has not been tested" and now says that no such study was found, as the introduction does. These sentences were written after the result was known, and each says less than before.

**Tests.** The 504 made-up result files and 14 sets of made-up answers pass again, with one new test for the names.

**SHA-256 of the files, which replace those of Entry 3**

```
0e16b066d9a36bbc58593da3457c087fdd5f7cfca0f02ca370605d6f0a0cb14e  papers/v0_85/values_v0_85.py
b89349f4f8cd21543f9b5d5bc082f6acffeffaf087f73a13685335f5d324a4c5  papers/v0_85/texts_v0_85.py
25f71ae3573d7b3ce83c53b9f89016e384df386877dba50f04765b8ba5d48d52  papers/v0_85/v0_85_paper_template.md
baddafecf2c6ae6b4f7ee303cdc9e3bf059f2526da91115f0f79ef9a647fbf68  papers/v0_85/fill_paper_v0_85.py
47a99c50b533bf0b2a65f48193eaf9fa1cb4f9406f67bb6758bd6e7cee669cbc  papers/v0_85/posthoc_joins_v0_85.py
e289589d8f5f25c575ad6242aca312f063dcc3c8134ae50436415c2465f47c01  papers/v0_85/posthoc_joins_v0_85.json
e2df0382ddc2bb554abd1d5573deb4f4949178afb9d95f3ada5db41aded8471f  papers/v0_85/tables_as_tabular.lua
4d123e0d4da5b63575fb9a32e9b89074644193afbf684203c5d1621a49e9fd11  reports/brief_v0_85_content.py
4061a309e34b4e6d0483f96bd1c23445d4994276001d3b7b968dbb399918a9f4  reports/build_brief_v0_85.py
6eaa35a738c06681a553b946169869a459e96de5c8bec10f23cbf5dc5743f397  scripts/site_v0_85.py
f5ab5378b46a7f49f8ec9c32756afc6d3a3b58fce90d6392031e18e622b664c4  scripts/build_charts_v0_85.py
9020c3d1f8a174206520bfe83029ddf96639c9f0189590412bea075a1a70734d  scripts/build_paper_v0_85.py
122c30449703dafdc1dee1b1b17a8566dfba1779bf2ab330cd6fa5e34c000c8c  papers/v0_85/made_up_v0_85.py
b2fbf73e8e29c7181883130d1d7124c3e059046f9a995823256af73c0ea4e14f  papers/v0_85/test_texts_v0_85.py
```

**Effect on the question, the lines, the ideas, the questions, the rules and the scorers:** none.

## Entry 5 (after publication, December 25, 2026): a source, a figure and a call

**When and why.** This entry was made at 20:27 US Central on December 25, 2026, after the result and its texts were public. Another session of the same AI model read the study as an outsider. A second one checked each point against the source and the files. No label, lift, interval or rule is changed.

1. **A source was told wrongly.** The paper said that an image model "still produced recognizable cars after the badge was removed" (Malarz et al., 2025). In that paper (arXiv:2512.13953, version 2, section 6) the badges were removed from 99 finished images of BMW cars, and a model that reads images still recognized the brand every time. The registration had it right.
2. **What a correlation holds.** The paper gave 0.49 (0.29 to 0.65) for people's scores and the models' knowledge of a line "inside the categories". The figure also holds the brand's usual naming rate, and the paper didn't say so. Without that it is 0.46 (0.25 to 0.63). This figure carries no label. `posthoc_fame_v0_85.py` works out both and prints no score of a line.
3. **One call.** A call to Gemini 4 Carbon timed out and was sent again, as the steps of the study provide. The raw file has both rows. The paper said that the models answered all 1,704 calls, which is true, and now adds that a failed call was sent again.

The report has none of the three and stays as it was, TS-BR-v0.85-r1. On the site only the paper changes.

**SHA-256 of the files that changed**

```
a4ea8b478d1128fe176cfc8e7a158a03b58ed708817a477db650becac8ddeda9  papers/v0_85/texts_v0_85.py
f27bb9adc218eead6cd9cae233ecbd9f8d4353a9d51113c84572af0d1d09b9a2  papers/v0_85/v0_85_paper_template.md
69e4ef2937195fdc9b230203587d59cfd2f48d82c77a080579efcbaf3f1a30a3  papers/v0_85/posthoc_fame_v0_85.py
f69615a6150b44abf1c54e26900e550324b0acc9f1e7194276e2ffefcd077ed7  papers/v0_85/posthoc_fame_v0_85.json
```

## Entry 6 (after the result, December 25, 2026): a report in plainer words

TS-BR-v0.85-r2 is a report in plainer words. It is now the report on the study's page. Another session of the same AI model wrote it after the result, and a second one worked out its figures again from the public files. No person checked the figures. The earlier version stays available.

SHA-256 of the PDF: `eeabfc41502f795aa554b0b0c6cd4cd42fb2f7b143a4458d5da509d25e33f1d1`

**Effect on the questions, the rules, the registered figures and the verdicts:** none.
