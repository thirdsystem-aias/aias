# v1.47 log. Entries are added in order; after the lock none is edited.

## Entry 0 (before the lock, December 25, 2026): what was done with real answers, and what was tried

- **Used for tuning:** the coded answers of v0.75 (grid and archive) and v1.44 (older models), by `scripts/tune_v1_47.py`. All were public and had been scored for their own studies. The drafter looked at brand by trait effects in v0.75 and at the misses on the archive's situations and on today's six questions before writing the rules.
- **Read before the rules:** v0.80's registration, its log and its questions. No answer of v0.80 existed.
- **Tried and dropped.** Traits for being in a hurry, having been let down and being in one's thirties (little or no effect in v0.75). Predicting today's six questions (best, popular, critics, celebrities, hidden gems) from the grid: the model missed a little less than the brand's average on most of them and more on some, and both missed by 20 to 47 points on most. So nothing is claimed about such questions. A rule that would offer a figure for one brand if a margin of 20 points held is now a printed figure without a label, because no made-up world in which price moves brands reached it.
- **A finding of the tuning that weakens the idea.** On the archive's low price questions the plain average of our own low price questions missed by less than the model (19.1 against 21.7 points). It became the second test.
- **Second scorer.** Written from the registration's text in plain Python, by the same session that wrote the first. On 40 made-up sets of answers both gave the same labels and figures. No other session has reviewed this kit yet.
- **Conflict of interest.** The general statement of December 24, 2026, with "some of those brands are in this study", because v0.80's registration marks ties. The makers of the models: v0.80's registration, section 8.

## Entry 1 (before the lock, December 25, 2026): a separate review, and what it changed

A session of Claude (Opus 5.6) that had written no part of the kit reviewed it. No answer of v0.80 existed. Entry 0 describes the first draft; this entry wins where they differ.

- **The main test.** The first draft tested the model against the brand's average and called the study a prediction "from what the questions ask for". Its test only covers price, and on older answers the plain average of our own questions of the same price did better than the model. So the title and the texts now say price, the figure for the same price is the main test, and the model is the second. Both choices rest on answers seen before (section 3).
- **The traits, coded blind.** The reviewer coded the 384 questions of the other makers by hand before opening the program's codes. SHA-256 of that file: `308f21647bff7eb9da23bb22dbc4922e879fdd6b1660e8499bd4e5eac589636b`. It had read the totals for each price in the draft (117 and 48). Two codes of 1,152 differed. The rule is now written in words in section 4. One question changed: `coffee-google-09` asks for mid-priced coffee, so it is no low price question. The low price questions are 116.
- **The second scorer.** The reviewer wrote one from the text before opening the scripts (SHA-256 `a35dcae9621ed9dbcaced3db9c1050f00e8d50f62998061aeade33e9b990a5e4`) and ran it against the first on 60 made-up sets of answers with holes and ties. 58 agreed. In the two others one model had no answers on one price in two categories, and the first scorer divided by zero. A price now counts only with three of our own questions as well. The reviewer's program, changed for the new main test, replaces the earlier second scorer. After that change the two were no longer written blind.
- **Five names.** v0.80 asks for five names, and the older answers are free text. The tuning now also counts only the first five names of each older answer. The order of the methods is the same, the misses move by about two points or less, and the margin comes from that count.
- **The margin** now stands around the figure for the same price, and its size was worked out again (0.96 × √( p(1 − p) )).
- **If v0.80 fails.** Categories that v0.80 can't use are out. Without a result of v0.80, or with fewer than 14 usable categories, the study prints NO RESULT.
- **The anchor's time.** The scorer refuses if v0.80's first call came before this study's anchor.
- **Side figures** no longer carry labels.
- **One statement was wrong.** The draft said that none of v0.80's 48 questions asks for the best. The word is in many of them, always with a need or a price. Section 4 says so now.

## Entry 2 (after the lock and before the score, December 25, 2026): the texts for every ending

**What.** The paper, the report for brand managers, the site entry and their charts were written for every ending of the registration's section 7. Programs take the figures from `v147_verdicts.json` and `v147_brands.csv` and choose the sentences by fixed conditions. The files were finished at 11:16 US Central on December 25, 2026, when v0.80 hadn't asked its first question. This entry, with their sums, was made at 11:34 US Central on December 25, 2026. v0.80 still hadn't asked its first question. No score of this study existed. The files become public with the result, and the sums show that they are the same.

**The fixed sentences** of section 7 and the statement on conflicts of interest are read from the registration by program and appear word for word.

**What the texts add to the registration.** None of it changes a rule, a figure or a label.

1. *Why the label.* A yes needs two intervals and a no can come from either. The texts say which one decided. If the figure for the same price beats the average and still does worse than one figure for all brands, no text says that the average was closer.
2. *The second test after a no.* Its label is printed in the paper as "not read", as section 5 has it. The site says NOT READ, and the report leaves it out.
3. *Too few categories.* The label is UNDETERMINED for all three tests. The texts give the count and interpret no figure.
4. *Three counts that the registration doesn't list:* the categories in which the split came closer, the judged brands, and the questions of each price that count.
5. *Figures without a label.* Those that rest on fewer than 12 categories have no cut, because the scorer gives none. With all answers in, that's so for ready to pay more alone.
6. *Two cautions for managers* that go beyond section 7 and promise nothing: ask how many questions a share for one kind of buyer rests on and who wrote them, and don't change a price or a message because of this study.
7. *One thing to do.* The report opens its advice with it: after a yes, two shares can be looked at side by side as a picture of the category; after anything else, one share is enough.
8. *Brands.* No brand is named in the paper, the report or the site text. Every judged brand is in the public file.

**A second reading.** A separate session of the same AI model, which had written none of the texts, read them for every ending on made-up results and corrected them. The main corrections: a small gain is no longer called none; the words "the plain average" in the sentences on the model are explained, because a reader would take them for the brand's average; the report's first lines say that the figure is too rough for one brand when it is; a study without a result no longer says that something was tested; the paper lists the program's method papers.

**Every text** says that this is one of twelve studies and gives the address of their register.

**Tests.** 144 made-up result files (eight ways to reach the main label, each label of the two other tests, a needed margin above and under 20 points) and seven sets of made-up answers read by the study's own scorer. In each one the sentences that belong are there and those of other endings aren't. The programs stop if a label doesn't fit its figures.

**SHA-256 of the files**

```
d14715b548fbfde5ff20bfe6ad579cd3fc5b1212ab5ee9fb2aa5f0add50920f0  papers/v1_47/kit_v1_47.py
04e693c82a4bafe019a28cc3413cddf490d8d8f925852ff2342d9d03f03da65c  papers/v1_47/values_v1_47.py
cf61187821dceacbf8277ba603733b7b07d6dfaa9cdf3dfd3a3cb359b8ec0c55  papers/v1_47/texts_v1_47.py
1be07118f4671120d845e69fc54dbdd031ce95d40687a3de11882e3d0a71e065  papers/v1_47/v1_47_paper_template.md
07af5c0c41f09b3e1cd540f151dea543b2770cd728bff6d5edf55d73288f1f24  papers/v1_47/fill_paper_v1_47.py
e2df0382ddc2bb554abd1d5573deb4f4949178afb9d95f3ada5db41aded8471f  papers/v1_47/tables_as_tabular.lua
9276326f178c852d5605359a9eac1b59ed1e3a4a9a8856dc592600db3685307a  reports/brief_v1_47_content.py
4c927f373354e6bf1b36679057f37cf8ca93c2f9b719828d8bc16ff2c702f0b3  reports/build_brief_v1_47.py
8b3237ad942fb0827145e547b88ba6dfb87f08d2c20dea532b0cdfe0ad4cfaab  scripts/site_v1_47.py
07870516c385f53ef4a32eb6965a308bc8712ec794881c8a4aac0765a36c8066  scripts/build_charts_v1_47.py
5985fef2b19fbda739317a6fe6bed881e3d2099d1cc7f014998dc141c9004ac3  scripts/build_paper_v1_47.py
97f8cf22296047d9a3541022fa24dd34232c4561f3cfade1cb9a1ce4f9b2cb0a  papers/v1_47/made_up_texts_v1_47.py
3e8a85a8f5fc63b330b19f987da04f80359909346f01a8430b0b1297edf68388  papers/v1_47/test_texts_v1_47.py
```

**If a text changes after this.** The change gets its own entry, with the reason. Corrections of figures, layout and grammar are allowed. No sentence on what the result means is made stronger.

**Effect on the question, the rules and the scorers:** none.

## Entry 3 (after the lock and before v0.80's first call, December 25, 2026): one more scorer, and plain titles

**One more scorer.** A separate session of Claude (Opus 5.6) wrote one for this study, and for the three others that test on v0.80's answers, from the registrations alone, and froze it before it opened any scorer of the four (`blind649.py`, SHA-256 `91f15ad02a93046aa6b446243a277d21f9938ce79f90212aa1d245b3e2911e07`). On 234 made-up sets of answers its labels and figures were those of the locked scorer every time. It found nothing that the text leaves open. This entry was made at 21:49 US Central on December 25, 2026. v0.80 hadn't asked its first question.

**Plain titles.** The titles of Entry 2 were hard to understand. The report and the site have new ones, one for each ending, and the site has a new line under each. They were written before v0.80's first call. Each title says the registered finding or advice of its ending in plain words, or asks the question if there's none. The paper's title stays.

| Ending | Title |
|---|---|
| CONFIRMED | Cheap or premium: two AI scores tell you more than one |
| FALSIFIED | Cheap or premium? Stay with one AI score |
| UNDETERMINED, too few categories, NO RESULT | Cheap or premium: do you need an AI score for each? |

A figure of one now reads "1 point". The other sentences, the rules and the choice of the ending are as in Entry 2, and the made-up result files of Entry 2 were run again with these texts. These files replace those of Entry 2, and the others keep their sums:

```
bc49db98391313424d1e32b318a64e11581ae34dc466642c4b26b239b3116b73  papers/v1_47/kit_v1_47.py
fc03543b1fef94e80a093745cd33658b196f34cf378eb108cfa1a863ab61d257  reports/brief_v1_47_content.py
5027a53aefffabf0ff11c9511b5b17e96d2305831b4157f78f6f6a3ac8fd09f2  reports/build_brief_v1_47.py
19dc91549f4224e64d9e6141196eabfdbba013960b2b0fa7bed3bb5223ebc081  scripts/site_v1_47.py
```

**Effect on the question, the rules and the scorers:** none. There is no result yet.

## Entry 4 (after the result, December 26, 2026): the paper, and what changed in the texts after the score

**What is published with this entry.** The paper of this study, its figures and the programs that fill and build it. The report for brand managers and the site entry aren't public yet. The points below that concern only them say so.

**A promise kept late.** Entry 2 says that the files of the texts become public with the result. The result was published on December 26, 2026, without them. The paper's files are public from this entry on, in their present form. The versions with the sums of Entries 2 and 3 and the programs that tested the texts aren't public yet.

**Who and how.** A separate session of Claude (Opus 5.6), which knew the result, read the filled texts against the result file and the registration, before any of them was public. No result, word of the rule, label or scorer changed. No sentence on what the result means was made stronger.

**In every text**

- The number of studies in the group. The texts said twelve, which was right when they were written. The public register lists fifteen by now.
- A sentence that five studies use the same answers of v0.80 (v0.94, v1.04, v1.05, v1.45 and v1.47), so they aren't independent and two that agree aren't two proofs.
- The paper says that sentences were added or reworded after the result, and leads to this log. The report and the site entry will say it too.
- The programs that tested the texts check them as they were before the result. They aren't kept up.
- The program that fills the paper checks that it names the author's employer in the Declarations only. It now looks for that one name. Before, it had a longer list of words. No sentence depends on it.

**In this study**

1. The registered sentence on the small model speaks of "the plain average", which there means the share for the same price. The paper keeps the registered sentence and explains it. The report and the site entry say it in their own words.
2. Report only: the first page gives the points first and the percentage second, since the points are easier to read. The figures are the same.
3. Report only, among its limits: on the others' questions that ask for neither price, one share for all questions came closer. The paper had this already.

**SHA-256 of the files published with this entry**

```
e065e1374cbfb673232352a1722c45073c0c36cfb6d466f38d75cccdcdd25e57  papers/v1_47/figs/chart_01_miss.pdf
bd1e362a2e317e8f9c259ce7632015bef0e7bce3a6f7599fdfc7dda7a57be241  papers/v1_47/fill_paper_v1_47.py
a9d4b9b3e8874782d8a2a2387e771bc5e12b538d25dade947d0e1eb433d70e60  papers/v1_47/kit_v1_47.py
b10f6283aa6f6c8beb5f72f569c825eef304f2732ef422c628694a2f336ab876  papers/v1_47/provenance.json
e2df0382ddc2bb554abd1d5573deb4f4949178afb9d95f3ada5db41aded8471f  papers/v1_47/tables_as_tabular.lua
cf61187821dceacbf8277ba603733b7b07d6dfaa9cdf3dfd3a3cb359b8ec0c55  papers/v1_47/texts_v1_47.py
d0a869862f2a0630bb7be0a00c87755bb8f600a08bed8152ac29066240a48feb  papers/v1_47/v1_47_paper.md
179d974962febf80b873d0b956004e4424e0878d002e8a33dc701053948485e8  papers/v1_47/v1_47_paper.pdf
c6696a1e7504c1ca58509ab1901fb499fdd4bc07b2dd27a503f1a7f4c7f6c2a5  papers/v1_47/v1_47_paper_template.md
04e693c82a4bafe019a28cc3413cddf490d8d8f925852ff2342d9d03f03da65c  papers/v1_47/values_v1_47.py
07870516c385f53ef4a32eb6965a308bc8712ec794881c8a4aac0765a36c8066  scripts/build_charts_v1_47.py
5985fef2b19fbda739317a6fe6bed881e3d2099d1cc7f014998dc141c9004ac3  scripts/build_paper_v1_47.py
```

**SHA-256 of the files of the report and the site entry, not public yet**

```
b84c3bfac04cbfa2816e4b9e325ed9394d9e8eda81030d3f2b893e7d573e2335  reports/brief_v1_47_content.py
5027a53aefffabf0ff11c9511b5b17e96d2305831b4157f78f6f6a3ac8fd09f2  reports/build_brief_v1_47.py
3e1fd951b1b366f99a9cd649ba65a174a3a82f762fb9ac5e100616f933a97917  scripts/site_v1_47.py
```

If one of these changes before it's published, the change gets its own entry.

**Effect on the question, the rules, the scorers and the result:** none.
