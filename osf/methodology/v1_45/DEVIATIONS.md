# v1.45: deviations and decisions

## Entry 0 (before the lock, 2026-12-25): conflicts and what had been seen

Conflicts are in section 8 of the registration. The ties of v0.80's brands, with sources, are in `osf/v80/prereg/ties_v0_80.csv`. No registry was made for this study.

v0.75's answers had been scored and published when the recipes of section 2 were worked out. No answer of v0.80 existed: its first call is planned for December 26, 2026, 00:05 US Central.

While the kit was built, the power runs showed that the two registered numbers are one ratio with two bars. Section 3 says so, and a test in the kit checks it. A second test planned as separate evidence is therefore described as a higher bar.

## Entry 1 (before the lock, 2026-12-25): a third scoring program, frozen before the others were opened

A separate session of Claude (Opus 5.6) that wrote no part of the kit wrote `scripts/score3_v1_45.py` from the text of the registration (first draft, commit `7c046c57`), v0.80's registration and v0.80's public scripts. It is the same model as the drafter and may share its blind spots. No script, test or output of this study had been opened when this entry was committed. SHA-256 of the program at that moment:

`802911cb044a653398c5fe645ec9a3ea18d86eceefbbe832f9c440a9afe90606`

## Entry 2 (before the lock, 2026-12-25): what the third scorer and the review found, and what was changed

**Who and how.** The session of Entry 1 then opened the kit, compared the three programs on made-up answers with holes, ties at 10% and rows in random order, and rehearsed the lock and the scoring (Entry 3). No person took part. No answer of v0.80 existed.

With the joins written the way the kit expected them, the frozen program and the first scorer gave the same labels and the same numbers for the test in every made-up set with 0 to 250 missing answers.

| Found | Change |
|---|---|
| **v0.80's joins of spellings would not have been applied.** Its file gives a name as printed, and its codes put a ~ in front. Both scorers looked for the name without the ~, so both missed every join, and agreed. In made-up answers the main number moved by up to 0.02. The kit's own tests had joins with the ~ | Corrected in both, with a test against joins made by hand. Section 3 says how joins are applied |
| Two registered results were one ratio with two bars. Whoever sees two yeses counts two findings | `H_Half` has no verdict any more. Its number is printed. **One test is left** |
| "Falsified" was to be read as "one writer is enough". That is wrong: when writers differ a little, the mix misses less with the same questions and the test is still falsified in 97% of made-up worlds | Sections 3 and 5 rewritten. The gain with the same number of questions is printed with its interval |
| Writer and kind of question can't be parted, and the table of outcomes didn't say so | Said in section 0 and in the sentence for every ending |
| The bar was described as "more than that writer would gain with 24". It is simpler: 12 mixed against 24 by one | Same formula, plainer words. That the 24 are calculated is said |
| A category that v0.80 can't use (a model under 90% of its answers) could still have counted here | v0.80's rule taken over, in all three scorers |
| In the results without a set, the categories could change too when answers were missing | They keep the categories of the main test |
| Habits of a model with its own maker's questions weren't among the made-up cases | One row added: no yes in 400 worlds. The other rows were run again and didn't change |
| The second scorer stopped with an error if the first hadn't run; the anchor could be written twice; times were compared as text | Refusals with a word; one anchor only; times compared as times |

**Changed in `score3_v1_45.py` after the freeze:** the 90% rule, the categories of the numbers beside the test, no verdict for half the questions, the number for the same questions, accents in the names of marked brands, and the step that compares it with the first scorer. Its arithmetic is as frozen (commit of Entry 1).

**Effect on verdicts:** there is no result yet.

## Entry 3 (before the lock, 2026-12-25): rehearsal, and what stays weak

**Rehearsal.** All blocks of `LOCK_STEPS.md` ran, as written, in a scratch copy with a local stand-in for GitHub, a stand-in for the OSF upload that sends nothing, and made-up answers. The three scorers agreed. The scorers refused, each with a word: before the tag; without the anchor; without v0.80's branch, its closing tag or its result; with an anchor later than the first call; with a changed locked file; and a second time. The two other scorers refused before the first, and both noticed a result file with one altered number. The real push and the real upload were left out.

**Still weak, and known before the lock**

- Four sets by three makers are few. The result holds for these sets.
- The 24 questions by one writer are calculated.
- The three scorers and the review come from one AI model. No person checked the code.
- v0.80's reader misses some possessive forms of names (its Entry 7). They are taken as published here.

**Effect on verdicts:** none. There is no result.

## Entry 4 (after the lock and before v0.80's first call, December 25, 2026): the texts for every ending

**What.** The paper, the brief for brand managers, the site entry and one chart were written for every ending: CONFIRMED, FALSIFIED, UNDETERMINED, UNDETERMINED for want of 14 categories, and no result of v0.80. Programs take the figures from `v145_verdicts.json` and choose the sentences by fixed conditions. When they were last changed, at 11:42 US Central on December 25, 2026, no answer of v0.80 and no result of this study existed. This entry was made at 11:47 US Central on December 25, 2026.

**The fixed sentences** of section 5, what a client is told among them, are read from the registration by program and appear word for word. The brief gives no other advice. The first three declarations of the paper are those of section 8, word for word.

**What the texts add to the registration.** None of it changes a rule, a figure or a verdict.

1. *The miss of 24 questions by one writer in points.* The registration's test compares squared misses. The texts also print the root of one writer's squared miss less the credit for doubling, from the scorer's figures by category. They say that these 24 are calculated.
2. *Pooled points against the verdict.* The misses in points pool all categories, and the test gives each category the same weight. The two can lean different ways. If they do, the texts say so.
3. *Variations.* The scorer's file has a verdict beside each variation, and the registration gives them none. The texts print figures and intervals only, and name the variations whose interval lies on another side of zero. A variation without a figure is named apart.
4. *Too few categories.* The texts interpret no figure. The table by category is printed as a description, because the registered sentence promises it.
5. *No result of v0.80.* The scorer then writes no file. A file named `NO_RESULT` in the data folder chooses that ending.
6. *The same number of questions, wholly below zero.* The texts add that this number is a little under zero in made-up answers whose writers don't differ (section 4 of the registration, -2%).

**A second reading.** Another session of the same AI model, which had written none of these texts, read them for every ending, before v0.80's first call. It opened no answer. It changed this:

- "Missed less" and "missed more" now say that they hold on average over the categories. If the pooled points lean the other way, the abstract and the short text of the site say so too.
- "Can't tell which of the two matters" took for granted that one of them does. The texts now say that the two can't be told apart.
- The texts said that the rules "allow no further advice". The registration doesn't say that. They now say that we give no other advice.
- UNDETERMINED says in the brief that there's nothing to act on.
- The ceiling of 18% now says against what: as many questions by one writer.
- Without a result of v0.80 the texts no longer speak of its answers, or of a test, as if they had taken place. Too few categories is called undetermined on the site, as in the paper.
- A variation without a figure had been counted as lying on another side of zero, and the test for that case never ran.

**Tests.** 648 made-up result files (seven forms of the main result, both numbers without a verdict above, around and below zero, with and without every warning, with 14 and 16 categories) and ten made-up cases, nine of them scored by the study's own scorer. In every one the fixed sentences that belong are there and those of other endings aren't.

**SHA-256 of the files**

```
f3c2123308c87cfdf243c3248e512a82a10cd8edd4bc562a954d94c05bd2a9d4  papers/v1_45/kit_v1_45.py
5c77590f10c84c06953deb8c0333d50da3d7fa0cf51304660a7766b6136687be  papers/v1_45/values_v1_45.py
76439a1dc871df5f1a0e2fe2f39b15fba1e148684f817297a2c579bdfc024c6d  papers/v1_45/texts_v1_45.py
4e47a36fdb4cc3345e8cebc62995ab72f93d7a7a183543a60c3162a629bf1c3b  papers/v1_45/v1_45_paper_template.md
730c0792561da34228c25c950b11037ea1161c4c4e916cef340bab11535eb877  papers/v1_45/fill_paper_v1_45.py
e2df0382ddc2bb554abd1d5573deb4f4949178afb9d95f3ada5db41aded8471f  papers/v1_45/tables_as_tabular.lua
9b672747b25038f5977028b02f8f0840808207657397ffb2453845f0024a2bad  reports/brief_v1_45_content.py
20fa409f8d97739d7924b6d9f4ac9859dd9836e91ef0be8289e65c7539201e5a  reports/build_brief_v1_45.py
4fb75d6fc9fc0dfa15450f14469147ec8c56ce05f4703b68c6fb20f8774d785e  scripts/site_v1_45.py
f4ca1f48dac764eefd5eceb42988a3afe666457c4058f9759895140d8d4ed7a3  scripts/build_charts_v1_45.py
762c0809c30fb938d4122e87fc1c8f819ea06baed6ef329d9c97fb0705e17538  scripts/build_paper_v1_45.py
8f25e6499d6fb83d5230cbd822f543026964c4b42923ac41f2786c7ba5683f2e  papers/v1_45/made_up_texts_v1_45.py
909730a318bb3eca983380c5edc0b2bb1a4240d03dc7128a6eea1c740f4b5065  papers/v1_45/test_texts_v1_45.py
```

**If a text changes after this.** The change gets its own entry, with the reason. Corrections of figures, layout and grammar are allowed. No sentence on what the result means is made stronger.

**Effect on the question, the data, the rules and the scorers:** none.

## Entry 5 (after the lock and before v0.80's first call, December 25, 2026): two cases that the text leaves open, and plain titles

**Who and how.** A separate session of Claude (Opus 5.6) wrote one more scorer for this study, and for the three others that test on v0.80's answers, from the registrations alone, and froze it before it opened any scorer of the four. On 234 made-up sets of answers it gave the same label every time, and the same numbers in all but one. This entry was made at 21:49 US Central on December 25, 2026. v0.80 hadn't asked its first question.

1. **A category in which one writer never misses.** If every judged brand has exactly the same share in all four sets, one writer's squared miss is zero and the number of the test can't be divided by it. The text doesn't say what happens then. The locked scorer leaves the category out, and it no longer counts toward the 14. That reading counts. The new scorer had taken the number as zero, and that was the one difference. It came up only with made-up AIs that nearly always give the same list.

   Leaving such a category out isn't neutral. Its writers agree completely, so a mix gains nothing there, and without it the average is a little friendlier to CONFIRMED. If a category leaves for this reason, the paper, the brief and the site will name it and say this. That sentence comes after the score.
2. **If v0.80 has fewer than 14 usable categories.** Section 3 says UNDETERMINED with fewer than 14 categories, and the locked scorer writes that word. Section 5 says that this study has no result if v0.80 has none. The two don't clash: v0.80's own registration (§4) calls everything UNDETERMINED with fewer than 14 categories, so v0.80 then has a label. "No result of v0.80" is the case in which v0.80 is never scored, as Entry 4 already treats it (point 5). The three other studies on these answers define the case of fewer than 14 as NO RESULT in their own registrations. So the same shortage can carry two names, and any text that shows the four studies together says so. The texts of Entry 4 already give the number of categories that had enough answers. No figure on the question is interpreted under either name.

**Plain titles.** The titles of Entry 4 were hard to understand. The report and the site have new ones, one for each ending, and the site has a new line under each. They were written before v0.80's first call. Each title says the registered finding or advice of its ending in plain words, or asks the question if there's none. The paper's title stays.

| Ending | Title |
|---|---|
| CONFIRMED | Want a steadier AI score? Let several writers ask |
| FALSIFIED | Want a steadier AI score? Ask more questions first |
| UNDETERMINED, too few categories, no result | More questions or more writers: what makes an AI score steadier? |

The other sentences, the rules and the choice of the ending are as in Entry 4, and the made-up result files of Entry 4 were run again with these texts. These files replace those of Entry 4, and the others keep their sums:

```
4f75dbf38c46dd5abb15d3745faf818b4f7ef7cd372eca68b93a2ec62a8f6a51  reports/brief_v1_45_content.py
496c47bd29051cba2266ee365b558685b363e223a85cec13780c6d16035a6de5  scripts/site_v1_45.py
```

**Effect on the question, the rules and the scorers:** none. There is no result yet.

## Entry 6 (after the result, December 26, 2026): the paper, and what changed in the texts after the score

**What is published with this entry.** The paper of this study, its figures and the programs that fill and build it. The report for brand managers and the site entry aren't public yet. The points below that concern only them say so.

**What isn't public yet.** Entries 4 and 5 give the sums of the texts as they were before v0.80's first call. The paper's files are public from this entry on, in their present form. The versions with the sums of Entries 4 and 5 and the programs that tested the texts aren't public yet.

**Who and how.** A separate session of Claude (Opus 5.6), which knew the result, read the filled texts against the result file and the registration, before any of them was public. No result, word of the rule, label or scorer changed. No sentence on what the result means was made stronger.

**In every text**

- The number of studies in the group. The texts said twelve, which was right when they were written. The public register lists fifteen by now.
- A sentence that five studies use the same answers of v0.80 (v0.94, v1.04, v1.05, v1.45 and v1.47), so they aren't independent and two that agree aren't two proofs.
- The paper says that sentences were added or reworded after the result, and leads to this log. The report and the site entry will say it too.
- The programs that tested the texts check them as they were before the result. They aren't kept up.
- The program that fills the paper checks that it names the author's employer in the Declarations only. It now looks for that one name. Before, it had a longer list of words. No sentence depends on it.

**In this study**

1. **The gain at the same number of questions hangs on one of the four sets.** The texts gave the gain with its interval and without a verdict. They listed "without the Claude set" among the choices under which the range leaves zero, and didn't say on which side. Without that set the test falls below zero, and the gain at the same number of questions is gone. The abstract, the paper, the report and the site entry now say so. This makes the texts more careful.
2. The text on the high bar now says what an open result means: the test doesn't show that sharing beats twice the questions, and doesn't show that it can't.
3. Report and site only: one line for a brand manager (nothing yet), and plainer labels under the three numbers on the first page.

**SHA-256 of the files published with this entry**

```
ade47567af1c0b19b8ac4ccebb63b45d90eccf60737d848cb88446e738417450  papers/v1_45/figs/chart_01_writers.pdf
e52c27dd98ee7c2c3be8764f3278076c1cddb380625a0faa6894893a0e4368e8  papers/v1_45/fill_paper_v1_45.py
ad76865d5922289eca39318fc94e145c9c0719bd59b693123974233dd18d8e7a  papers/v1_45/kit_v1_45.py
ea6c1116174185e6189314042366e342efe84ada256cf235a417f09be4eb125d  papers/v1_45/provenance.json
e2df0382ddc2bb554abd1d5573deb4f4949178afb9d95f3ada5db41aded8471f  papers/v1_45/tables_as_tabular.lua
3b14b6c2531396a863c644e171b559f2361eb3b3f7a24fa7547d80ba2cad8e17  papers/v1_45/texts_v1_45.py
6339fb8f3703806b9c9609b0c635a9ee02bdecdbe3fa8b64d23c3c4c7c0e204a  papers/v1_45/v1_45_paper.md
505e10e0f6cc79f8ec40c036780b4556305961d135ef96ec6462fc2632b6d46a  papers/v1_45/v1_45_paper.pdf
a50fa25a079c004dd2d9ff6e4d558ab8381b8de45df602a8d9de6c5c70319023  papers/v1_45/v1_45_paper_template.md
ce44d633f44a742c0e179fda8a9142aa9948e2a009ccb64bf7c74916347eb93f  papers/v1_45/values_v1_45.py
f4ca1f48dac764eefd5eceb42988a3afe666457c4058f9759895140d8d4ed7a3  scripts/build_charts_v1_45.py
762c0809c30fb938d4122e87fc1c8f819ea06baed6ef329d9c97fb0705e17538  scripts/build_paper_v1_45.py
```

**SHA-256 of the files of the report and the site entry, not public yet**

```
72508959c509f6a44cee361cc6bea229a7826f80b9fa11477a82657b4cbf8b9b  reports/brief_v1_45_content.py
20fa409f8d97739d7924b6d9f4ac9859dd9836e91ef0be8289e65c7539201e5a  reports/build_brief_v1_45.py
a1fd3ed52e0349082dff09bf26ce4d4e856d11041d7884017bdf5bc67cc51f5e  scripts/site_v1_45.py
```

If one of these changes before it's published, the change gets its own entry.

**Effect on the question, the rules, the scorers and the result:** none.
