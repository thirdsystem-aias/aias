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

## Entry 3 (after the lock and before v0.80's first call, December 25, 2026): two readings of a brand's place, and plain titles

**Who and how.** A separate session of Claude (Opus 5.6) wrote one more scorer for this study, and for the three others that test on v0.80's answers, from the registrations alone. It froze the program before it opened any scorer of the four. On 234 made-up sets of answers it gave the same words, intervals and numbers of categories for the leads and the gaps as the locked scorer every time. In one of them the right to say "favorite" differed. This entry was made at 21:48 US Central on December 25, 2026. v0.80 hadn't asked its first question.

**What the text leaves open.** Section 4, step 6, compares a brand's place in each AI's own order. It says what happens if two AIs give the brand the same place. It doesn't say which place a brand has when the same AI names several brands equally often.

| Reading | Place of brands that are level in one AI's answers |
|---|---|
| The locked scorer | They share the middle of the places they take: two brands level for second place both have 2.5 |
| The other reading | They share the best of these places: both have 2 |

**The locked scorer's reading counts.** It was public before this entry: the first lines of `favorites_v0_94.py`, locked with the tag, define the place as one, plus the brands named more often, plus half of the others named as often. Nothing in the scorer changes. It is slightly the kinder one to the word favorite: in 240 more made-up sets, 211 of them with leads that repeat, it allowed the word in 2 where the other reading didn't, and never the other way round. A second session, which reviewed this entry, ran the locked arithmetic on 160 sets of its own: the word favorite was the same under both readings in all of them, and the share of step 6 was 3 points higher on average under the locked one. The other main words don't depend on it.

**What will be printed.** The share of step 6 under both readings. If the word favorite is allowed under one reading only, the paper, the report and the site say so. These sentences come after the score.

**SHA-256 of the programs, published with the result**

```
91f15ad02a93046aa6b446243a277d21f9938ce79f90212aa1d245b3e2911e07  blind649.py (as frozen, the other reading)
8551f2185061b2443727b8935d5d5d251a4e90e4a72aada6fb534efafc281dc2  blind649b.py (the locked scorer's reading)
71bca33bc225a51e2138fab2d498b06779f661fcbbea2b2fe15fbc53eddf8dbd  other_reading.py
```

**Plain titles.** The titles of Entry 2 were hard to understand. The report and the site have new ones, one for each ending, and the site has a new line under each. They were written before v0.80's first call. Each title says the registered finding or advice of its ending in plain words, or asks the question if there's none. The paper's title stays.

| Ending | Title |
|---|---|
| The leads repeat | One AI names you far more than the others? Expect it again |
| The leads don't repeat | One AI names you far more than the others? Don't build on it |
| Can't tell, too few leads, no result | One AI names you far more than the others. Will it last? |

A figure of one now reads "1 point". The other sentences, the rules and the choice of the ending are as in Entry 2, and the made-up result files of Entry 2 were run again with these texts. These files replace those of Entry 2, and the others keep their sums:

```
3c1c4ab5fb04b2e928e23b21cf1f616ca279fa66c48eae0ebb95a28e910a1afa  papers/v0_94/kit_v0_94.py
793f2ce7a300a763ec75defab833f8ed8437a7c4d18cfad53d5637209d14657a  reports/brief_v0_94_content.py
e6e9b5db8bd6e997e1bf61067ffe344ab9cc57a8c9b64882e5d54cc406ef2ad2  reports/build_brief_v0_94.py
d8d064e1021686945c4cb163d1bd7a7bb8df08f5813b1e2f140d428dcb67d659  scripts/site_v0_94.py
```

**Effect on the question, the rules and the scorers:** none. There is no result yet.

## Entry 4 (after the result, December 26, 2026): the paper, and what changed in the texts after the score

**What is published with this entry.** The paper of this study, its figures and the programs that fill and build it. The report for brand managers and the site entry aren't public yet. The points below that concern only them say so.

**A promise kept late.** Entry 2 says that the files of the texts become public with the result, and Entry 3 says the same of three programs. The result was published on December 26, 2026, without any of them. The paper's files are public from this entry on, in their present form. The versions with the sums of Entries 2 and 3 and the programs that tested the texts aren't public yet.

**Three programs, as cleaned copies.** The three programs of Entry 3 are published here under other names, and with other notes in their first lines. The originals carried an internal label there and in two of the file names. The arithmetic is the same: a program compared the code of each pair, without the notes and the names, and found no difference. The sums of Entry 3 belong to the originals, so they don't fit these copies, and nobody outside can check that step.

| In Entry 3 | Its sum begins | Published copy |
|---|---|---|
| `blind649.py` | `91f15ad02a93046a…` | `osf/v94/review/separate_scorer_best_place.py` |
| `blind649b.py` | `8551f2185061b244…` | `osf/v94/review/separate_scorer_middle_place.py` |
| `other_reading.py` | `71bca33bc225a51e…` | `osf/v94/review/two_readings.py` |

Run on v0.80's public codes, `two_readings.py` gives both shares of section 3.2 of the paper: 71% (50.04% to 92%) and 56% (44% to 68%). It also gives the locked scorer's figures for the leads and the gaps. It reads two public files or folders: `osf/v80/data` in the branch `v0.80`, and `osf/methodology/v1_47/prereg/traits_v1_47.csv` in the branch `v1.47`.

**Who and how.** A separate session of Claude (Opus 5.6), which knew the result, read the filled texts against the result file and the registration, before any of them was public. No result, word of the rule, label or scorer changed. No sentence on what the result means was made stronger.

**In every text**

- The number of studies in the group. The texts said twelve, which was right when they were written. The public register lists fifteen by now.
- A sentence that five studies use the same answers of v0.80 (v0.94, v1.04, v1.05, v1.45 and v1.47), so they aren't independent and two that agree aren't two proofs.
- The paper says that sentences were added or reworded after the result, and leads to this log. The report and the site entry will say it too.
- The programs that tested the texts check them as they were before the result. They aren't kept up.
- The program that fills the paper checks that it names the author's employer in the Declarations only. It now looks for that one name. Before, it had a longer list of words. No sentence depends on it.

**In this study**

1. The text for this ending went on to say "That says something too: one AI seldom names a brand 20 points more often than both others". It's gone, and so is its sentence in the paper. The main test can't tell, and that sentence read like a finding.
2. New: what is left of the leads in the seven categories that had enough finds, with its interval. It includes the bar, so these seven don't settle the question either. Without this, seven of eight could read like a near miss.
3. The share of step 6 under two readings, as Entry 3 had promised. Neither allows the word favorite, because the leads aren't shown to repeat.
4. Report only: the line above the title said "One AI's favorites". The registration keeps the word favorite for leads that repeat. The line now says "When AIs disagree on your brand".

**SHA-256 of the files published with this entry**

```
8a4261b085df9c917abf7a98eb35d4a57188e4b8f1f57593c6fe654a5a67ba19  papers/v0_94/figs/chart_01_left.pdf
ab7780085873fac786d9db7e1211853a1c3e726296409e730e0aadadee80d27d  papers/v0_94/fill_paper_v0_94.py
2b7e88e2456f5c9c6173211a3dc76d70e202faa06f95b81e3f6b610e81103b28  papers/v0_94/kit_v0_94.py
df7f6940c75556193cdec642d79e4cf41e22824c52f804ec33e3e03920852b48  papers/v0_94/other_reading_v0_94.json
551c945561ee695bb38cb54223b2122684ae2e148fb210f4388d3604617e1b6f  papers/v0_94/provenance.json
e2df0382ddc2bb554abd1d5573deb4f4949178afb9d95f3ada5db41aded8471f  papers/v0_94/tables_as_tabular.lua
94d86960cf7a314cc777a15ab064779cdd50596bcc3482cff41dbc58eca00e0c  papers/v0_94/texts_v0_94.py
73099ef7d7ab5509d94af6bf40a2ba6ccfb0f8009f310778099dc42dc68f8e09  papers/v0_94/v0_94_paper.md
cd7d733999e24a7806f9b862f85a6d60a499f40e31951184fa42ffeaaf2d899f  papers/v0_94/v0_94_paper.pdf
a85d1b2be1a343ad8dc2d3ab00a584ad316fdae03231000fae2275c46407686c  papers/v0_94/v0_94_paper_template.md
5976a8908a676bf3fd1799271f48015b27e753b3ecec845076421abbd14ce442  papers/v0_94/values_v0_94.py
57173123ef20b1de24d02b9809aeb86e712b11e0c240c78926dd48a9704123ad  scripts/build_charts_v0_94.py
99c163fdf5712d0ed047163972cab657c8d34f1d6acafafd285bb73a3a8e6e94  scripts/build_paper_v0_94.py
4fc75a957426d8859159f3dda399eef4fd3090f15e9bcc7d5852dba4842aa101  osf/v94/review/separate_scorer_best_place.py
22291034a538e895081c7ea90346e0847c659b0a156ab0c0b4c4a9d5290481d9  osf/v94/review/separate_scorer_middle_place.py
971af0a3b3957ea703cf201c1f84dd3d0835ef57b74d1ba9ffdcb6dbd6a3db05  osf/v94/review/two_readings.py
```

**SHA-256 of the files of the report and the site entry, not public yet**

```
db789fbb08abd8dd61fc9cae2c3579f37d2276d9633206780a5d5a4efecc9186  reports/brief_v0_94_content.py
e6e9b5db8bd6e997e1bf61067ffe344ab9cc57a8c9b64882e5d54cc406ef2ad2  reports/build_brief_v0_94.py
d93e8feebec74f614a9cdec2230ec3ef88f8cd069bfa840e6d508cb978cdeb14  scripts/site_v0_94.py
```

If one of these changes before it's published, the change gets its own entry.

**Effect on the question, the rules, the scorers and the result:** none.
