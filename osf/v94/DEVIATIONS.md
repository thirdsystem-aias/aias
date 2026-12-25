# v0.94 log. Entries are added in order; after the lock none is edited.

## Entry 0 (before the lock, December 25, 2026): what was looked at
- v0.75's published codes of the brands on our lists, to choose the cuts of 20 and 10 points. Cuts of 20, 30, 40 and 50 points were tried for a find. At 30 and above most categories had none.
- The seven brands of the registration's section 2 come from the same codes: a lead of 15 points or more over 36 questions and three runs, in a category that v0.80 asks about. Five more brands reached it in premium spirits, which v0.80 doesn't ask about.
- v0.80's registration, scripts and log. No answer of v0.80 existed.
- The full path of both scorers ran on made-up codes. The scorer refused a commit without v0.80's result.
- Conflict of interest: the general statement of December 24, 2026, and v0.80's list of ties.
- v0.80 prints one brand a category that one AI names far more, without a verdict. This study's list by name uses a stricter rule and may name others.

## Entry 1 (before the lock, December 25, 2026): the review
A separate session of Claude (Opus 5.6), which had written no part of this study, reviewed it. It read v0.75's published codes and v0.80's registration, log and scripts. No answer of v0.80 existed.

**The blind scorer.** It was written from sections 3 to 5 of the first text, before any script was opened, and committed (`review/blind_scorer_v0_94.py`, SHA-256 `00eab417b9d2a91765719aaa0ef99cdcff7920a08851bf9e4b139c74b95f946c`). On 605 made-up studies, with missing answers, ties, blank answers, an absent model, an absent question set and an empty file, it gave the same word, categories, finds and figures as both of the first scorers every time. It is now the core of `score2_v0_94.py`.

**What changed, and why**

| What the review found | What was done |
|---|---|
| The advice "look at the AI that names you far less" had no test behind it: the study measured leads only. Made-up AIs show that lasting leads and lasting gaps can come apart | The other side is measured with the same rules and has its own word. The advice rests on it |
| An AI that keeps to famous names passes in 94 of 100 made-up studies, and its leads would have been called favorites | A rule for the word favorite, from the brand's place in each AI's own order. No made-up AI without habits passed it |
| The likeliest ending wasn't stated | A forecast from v0.75 is in section 2. CAN'T TELL is the likeliest |
| The two noisy others make the main figure run low | Said in the text, and the figure against their average is printed |
| A category that v0.80 can't use could have counted here, and the study would have gone on without a result of v0.80 | It leaves. With fewer than 14 usable categories the word is NO RESULT |
| Nothing compared the anchor with v0.80's first call | The scorer refuses if the anchor is later |
| An AI that names nobody in a category put an empty figure into the result file | Repaired |
| The paragraph on the group of studies was missing, and the conflict statement said "likely to be named" for brands that the text itself names | Added and corrected |

The cuts of 20 and 10 points, the splits, the main word and the number of categories are as the first text had them. The rule for favorite and the other side were chosen on made-up answers. The review also saw how v0.75's brands come out on both (`review/expected_from_v0_75.py`): the share placed higher in the AI's own order runs from 0.51 in hotels to 0.76 in car insurance.

## Entry 2 (after the lock and before the score, December 25, 2026): the texts for every ending

**What.** The paper, the report for brand managers, the site entry and their charts were written for every ending of the registration's section 7. Programs take the figures from `v94_verdicts.json`, `v94_finds.csv` and `v94_favorites.csv` and choose the sentences by fixed conditions. The files were finished at 11:16 US Central on December 25, 2026, when v0.80 hadn't asked its first question. This entry, with their sums, was made at 11:34 US Central on December 25, 2026. v0.80 still hadn't asked its first question. No score of this study existed. The files become public with the result, and the sums show that they are the same.

**The fixed sentences** of section 7 and the statement on conflicts of interest are read from the registration by program and appear word for word.

**What the texts add to the registration.** None of it changes a rule, a figure or a label.

1. *Two sides.* Each has its own sentences. The advice on which AI to work on first appears only if gaps repeat, whatever the leads do.
2. *A figure under zero.* If the average lead left is below zero, the texts say that on average nothing of the lead is left. The same holds for the gaps.
3. *Too few leads.* The texts say that there were too few to test, as section 4 asks. They add that this is news of its own only if at least half of the usable categories lacked three leads. No average is interpreted. The chart and the paper's table still show the categories that had three finds.
4. *The names.* The paper lists all of them. The report shows at most 70 on each side, the largest, and says so if there are more. The order is alphabetical, by category and brand, and the texts say that it's no ranking. If either side has any word but THEY REPEAT, the list opens with a warning.
5. *One thing to do.* The report opens its advice with it: the registered sentence on the gaps if gaps repeat, and otherwise the caution of point 6.
6. *One caution for managers* that goes beyond section 7 and promises nothing: ask to see a difference between AIs on a second set of questions before acting on it.
7. *Categories left out and the seven leads named beforehand* are given in the paper, without a verdict.

**A second reading.** A separate session of the same AI model, which had written none of the texts, read them for every ending on made-up results and corrected them. The main corrections: an average under 10 points no longer says what "most" leads do; the warning over the list of names now depends on both sides; the names stand in alphabetical order, with a sentence that this is no ranking; a study without a result no longer says that something was measured; the paper lists the program's method papers and the study its cuts were chosen on.

**Every text** says that this is one of twelve studies and gives the address of their register.

**Tests.** 25 made-up result files (every ending of the leads with every ending of the other side, with and without the word favorite) and eight sets of made-up answers read by the study's own scorer. In each one the sentences that belong are there and those of other endings aren't. The programs stop if a label doesn't fit its figures.

**SHA-256 of the files**

```
68d59922c43e829b17a15981e9667ec6ce57403ef16569a1d7e912f5fa9dac45  papers/v0_94/kit_v0_94.py
6663a036dd91c5d3f4388a75c43a32c2fb85a4e4e86ccde21838dad2f0cc45b5  papers/v0_94/values_v0_94.py
cf85a355c15385e0fc20f6850b7575d9779e75ba700eb757c1f87e0784e49411  papers/v0_94/texts_v0_94.py
561944c590f70f1c9905404618b2db748398eeff23c5fe1901217a2a172cdec1  papers/v0_94/v0_94_paper_template.md
b9fa027d460c7a2dcd53c2d7dd44d27f54f5c2146cc62d237d19ff9aaff84dec  papers/v0_94/fill_paper_v0_94.py
e2df0382ddc2bb554abd1d5573deb4f4949178afb9d95f3ada5db41aded8471f  papers/v0_94/tables_as_tabular.lua
0bf2f07d5bea3b4a2ba451a4521a5b49d7534704f06e4db33d1659cd23b40a1b  reports/brief_v0_94_content.py
9641aaf5e9cecd7ee24eb639a3fbc2dc3ee785fd6e8ce1f08d6b139014a0c458  reports/build_brief_v0_94.py
bbb12d586d761ab00378179d3f092e7f5f72533ebdb47fdbb76e341e563a36a6  scripts/site_v0_94.py
57173123ef20b1de24d02b9809aeb86e712b11e0c240c78926dd48a9704123ad  scripts/build_charts_v0_94.py
99c163fdf5712d0ed047163972cab657c8d34f1d6acafafd285bb73a3a8e6e94  scripts/build_paper_v0_94.py
f4ce511b465e6a7e0a222b71127af4c0af54e4b94f9d7c2742d6d72565db3027  papers/v0_94/made_up_texts_v0_94.py
eeea8e30499b4a9b6b1bfb32375568b6c5524b11f277bd97d3a9b9974419139f  papers/v0_94/test_texts_v0_94.py
```

**If a text changes after this.** The change gets its own entry, with the reason. Corrections of figures, layout and grammar are allowed. No sentence on what the result means is made stronger.

**Effect on the question, the rules and the scorers:** none.
