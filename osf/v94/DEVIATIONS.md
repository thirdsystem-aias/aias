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
