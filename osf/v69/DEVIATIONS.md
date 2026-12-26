# v0.69 (sold out): DEVIATIONS

Every change after the lock gets an entry with its date, whether it was made before or after the data it touches, its cause, and its effect on each verdict.

## Entry 0 (ex ante, 2026-12-22)

### Part A. Conflict-of-interest handling

The 115 brands come from the registries of v0.20 to v0.23 and v0.44, through v1.37's naming floor. None was added or chosen for this study. The full declaration is §7 of the pre-registration, copied from v1.37 §11 with the changes listed there.

- **Headphones are out.** The employer's group sells them and Denon belongs to it (v0.45 pre-registration §8, correction of 2026-11-10). v0.46 and v0.64 left the category out of their choice tests for the same reason, and this study follows them.
- **Agency ties stay in, and are taken out in a sensitivity run:** Eucerin, BMW, Jack Daniel's, Chevrolet, Bentley and the service units GRO01, HOT03, HOT05, INS13, PHA06, QSR02, QSR06, QSR08, QSR09, QSR10, QSR13 and QSR14 (v0.62 DEVIATIONS Entry 0, Part F; v1.28 DEVIATIONS Entry 0), as far as they are among the 115. The run drops them as missing brands, as predicted rivals and as the most-named brand.
- **Supply ties** (Tesla, Hyundai, tier-2/3 suppliers in cars, Walmart, Kroger, IHG) are disclosed and treated as in the source phases.
- **The per-brand table** puts brand names side by side, tied ones included. One rule makes every row.

### Part B. The drafter's own hostile review of the first draft

| # | Objection | What was done |
|---|---|---|
| 1 | A popular brand would look like a good prediction for everyone | The first test subtracts how often the same brand is named when other brands are missing. A test sends everybody to one brand and checks that nothing is confirmed |
| 2 | Beating chance is too easy; a popular name is the simpler guess | The second primary test sets the rival against the listed brand AI named most in v1.37, and the two are always reported together |
| 3 | The prediction could be adjusted after seeing answers | It is v1.37's published table, copied by script and compared with v1.37's commit in a test |
| 4 | With twelve answers a brand, a row in the table can mislead | The table prints counts, "clear heir" has its own bar (raised in Entry 1), and no row is called significant |
| 5 | The same models made the predictions and give the answers | Said in §6: a pass shows consistency within these models. Predictions rest on other questions, asked days or weeks earlier, and Google's model differs for services |
| 6 | Answers outside our lists would vanish | They are kept by name in the table and counted as misses for both guesses |
| 7 | "Sold out" makes no sense for insurance or a closed store | Each category has its own first situation, and the second is neutral; both are reported apart |
| 8 | A share of 12% could be sold as a success | §5 says that a pass can go with a small share, and the share is printed in the same sentence |
| 9 | 16 brands have no predicted rival | They stay in the table and in the "elsewhere" average, and leave the two tests, by rule |

### Part C. Contingencies declared before any call

Logged here before scoring if used: a stopped model; the pause; the cost stop; a name that the list doesn't accept, seen after coding. Such a name is reported and never added to the tests.

## Entry 1 (ex ante, 2026-12-22): independent review before the lock

A separate session of Claude (Opus 5.6) that had not written the kit reviewed it before the lock. No person reviewed the code. No model had been asked anything. The reviewer regenerated the 116 predictions from v1.37 (commit `b76531ab`) and got the same file, reran the power table, tested the scorer on nine made-up truths and checked the prices on the vendors' pages. Verdict: lock after fixes.

**Changed before the lock**

1. An answer that names no brand has its own code and can't appear as a brand or an heir.
2. Spellings the coder missed were added ("M·A·C", "Pilot", "Optum", "Loreal", "Mc Donald's"), and a test reads back every accepted name.
3. "The biggest brand" is now "the listed brand AI named most in v1.37". A harder popularity guess, the usual substitute, is reported without a verdict.
4. An interval above zero that ends below 3 points is UNDETERMINED, because the first text let it be confirmed and falsified at once.
5. A clear heir needs two thirds of the answers and at least 8, two models and both situations. The table prints counts, shows ties, says how often the predicted rival was named and lists received buyers from 3 answers on.
6. The table carries the author's interests and marks tied brands. No client sees any of it before publication.
7. Rite Aid is out as a missing brand and as a rival (S1). The reviewer proposed keeping it with a sensitivity run. The study's coordinator chose to remove it, because a chain that closed in October 2025 can't lose or receive a buyer. The predicted rival of Albertsons Pharmacy is now Publix Pharmacy, the next on v1.37's list. The study has 115 brands, 99 predictions and 1,380 calls.
8. Wording of two situations (S2). Insurance: "they don't offer it where I live". Hotels: "I was going to book a hotel room with [brand]".
9. Three more power rows with many answers outside the lists, and that share beside each verdict (S3). The rival explanation of a pass (S4). The commit of v1.37 and its warning on two brands (S5). The undercount of hotels (S6). Joined spellings of outside brands (S7). A clean run without tied brands (S8). `LOCK_NOW.md` repaired (S9). M1 to M7 as proposed. For M5, the verdict file is written last.

10. After the fixes, the reviewer checked the corrected kit and asked for two last edits, made before the lock: "None", "N/A", "Unknown" and an answer with a question mark also count as naming no brand, and the search for keys in the raw file covers more key formats. Neither changes a prediction, a question or a primary statistic.

**Applied in another way, with the reason**

- S2, hotels. The reviewer's "one of [brand]'s hotels" gives "one of Choice Hotels's hotels" and "Four Seasons's hotels". "Book a hotel room with [brand]" reads well for all eight.
- S9, Claude's batches. The collector is generated from v0.66's and its functions aren't changed. `score_v0_69.py --served` counts served models without showing an answer, and `LOCK_NOW.md` asks for it after the first batch. Answers from a wrong model are left out by the coder in any case.
- Names such as `H_Rival_Beats_Biggest` and the column `biggest` stay in the code. The text says what they mean.

**Not changed:** the models, the primary statistics, their bars of 1.5 and 3 points, and every other prediction. Effect on verdicts: none exists yet.

## Entry 2 (post data, 2026-12-23): joined names, answers that decline to choose, and a corrected copy of the table

**When.** Written after the answers were collected, coded and scored (commit `71e8d35d`), with the result known. No locked file, code, score or verdict is changed. The table as scored stays in `data/`.

**How it came up.** A separate session of Claude, and no person, coded the 1,380 answers and computed both tests with its own program, written from the text of the registration, before it opened the scorer. Its codes agree with the locked coder on every answer, and it reaches the same two verdicts. It then read the table row by row. A further Claude session reviewed the drafts of the paper and the report and recomputed the tests again.

**1. Outside names that belong together.** §3.1 joins outside brands that differ by case, an apostrophe, a leading "the" or a generic last word "such as Market". Three pairs stand apart in the table as scored. The corrected copy joins them.

| Row | Names | Joined | What the plan says |
|---|---|---|---|
| Subway | Jersey Mike's (7), Jersey Mike's Subs (5) | 12 of 12, all three models | The scorer's list of last words lacks "Subs". This falls short of what §3.1 meant |
| Panda Express | Pei Wei (7), Pei Wei Asian Kitchen (1) | 8 of 12, exactly the bar, with no answer from Gemini | "Asian Kitchen" is no generic word, so the join goes beyond the plan's letter |
| Clase Azul | Don Julio (6), Don Julio 1942 (3) | 9 of 12, all three models, both situations | The plan doesn't cover a brand and its own bottle. The first check left this pair apart, and the join was decided after it |

Each join gives its row a clear heir.

**2. Answers that decline to choose.** Gemini 4 Carbon said 51 times that no single choice is best and then listed several brands (27 in car insurance, 19 in pharmacies, one each in cars, cosmetics, fast food, grocery and hotels). That is 11% of its 460 answers and 3.7% of all answers. §4 gives an answer to the first listed brand that it names, so each of these counts for the first brand of its list. §4 calls first names that an answer doesn't choose "rare", and for this model they aren't. They stay counted as scored. The corrected copy says, for each brand, how many of its answers are of this kind and what its clear heir would be without them.

**3. Clear heirs, of 115.**

| | As scored | Two spellings joined | All three pairs joined |
|---|---|---|---|
| All answers | 87 | 89 | 90 |
| Without answers that decline to choose | 77 | 79 | 80 |

The ten that need those answers: State Farm, Progressive, GEICO, Allstate, Nationwide, Optum Rx, Walmart Pharmacy, Kroger Pharmacy, Publix Pharmacy and Albertsons Pharmacy.

**4. Marks for one company.** The corrected copy marks 16 rows in which an answer, the predicted rival or a brand whose buyers are received belongs to the same company or group as the row's brand. Each ownership was read on a page of the company or in a dated news report on 2026-12-23; the addresses are in `posthoc/posthoc_v0_69.json`. Only those pairs were checked.

**5. A planned description moves up, and one standard for all guesses.** §3.2 plans the brand most often named beside the missing one, without a verdict. It drew 29.3% of the answers, 13.0 points more than the predicted rival (95% interval 5.0 to 21.1). The paper gives it in the abstract and in the first paragraph of the results. It keeps its status as a description. A count made after the result shows that every guess is uneven: no answer named the predicted rival for 72 of the 99 brands, the most-named brand for 65, or the brand most often named beside for 55.

**6. The usual substitute.** §3.2 doesn't say whether a brand outside the lists may be the usual substitute. The scorer allows listed brands only, and its figure (18.7%) rests on that. The paper says so.

**7. Marks for declared ties outside the 115.** §3.1 promises a mark on every brand with a declared tie to the author's employer's group. The scorer marks only the 115 brands asked about. Chevrolet, Ross Dress for Less, Holiday Inn, Holiday Inn Express and Comfort Inn appear as replacements and are named in §7, or belong to companies named there. The paper, the report and the dashboard file mark them. The table in `data/` and the corrected copy keep the scorer's marks.

**8. A start that was refused.** The first start of the collection stopped before any call. The guard against two paid collections at once matched the text of the command that launched it. Nothing was sent. The collection then started once, at 05:01:52 UTC.

**9. A fact in §8 that was out of date at the lock.** §8, point 9, says that Saks Fifth Avenue is closing stores under bankruptcy. Its owner left bankruptcy in June 2026 under a new name, with 15 Saks Fifth Avenue stores of 33 (FOX 4 News, 2026-06-27). The advice to read that row with care stands.

**10. A source found after the lock.** §1 says that no study was found that takes a brand away and asks for a substitute. A later search found an agency's test that asks ChatGPT and Gemini, twice, for the best alternatives to 500 brands (Suffoletto, Suff Digital, 2026-09-24, suffdigital.com/resources/data-studies/ai-alternatives-same-three-competitors, read on 2026-12-23). It measures how much the lists change and tests no prediction. The paper cites it.

**11. When the text was written.** The paper, the report and the site text were written for every pair of verdicts by an AI session that had not opened the answers or the result. They were committed at 06:53 UTC (`8ec1ef09`), 20 minutes after the result (06:32 UTC), on a separate branch. What changed later is in `papers/v0_69/after_v0_69.py` and in small corrections to the paper's template, which the repository's history shows.

**12. Other checks reported in the paper.** Both comparisons were repeated without the six brands where the two guesses are one brand, and with mutual pairs resampled together; both keep their reading. The brand most often named beside was set against the most-named brand (8.7 points, 2.4 to 15.3). Each brand was dealt answers given for other missing brands of its category: about 12 of 113 would pass the bar of a clear heir with the two runs of a question kept together, and 8 or 9 without.

**Effect on each verdict**

| | As registered | 51 answers counted as naming no brand (post hoc) |
|---|---|---|
| `H_Rival` | CONFIRMED: 16.2% against 3.8%, gain 12.5 points (6.4 to 19.1), with 32.2% of all answers outside the lists | the same reading: 15.8% against 3.6%, gain 12.2 points (6.2 to 18.6), with 32.2% outside |
| `H_Rival_Beats_Biggest` | UNDETERMINED: 16.2% against 20.6%, difference −4.4 points (−12.2 to 3.6), with 32.2% outside | the same reading: 15.8% against 18.4%, difference −2.6 points (−10.3 to 5.1), with 32.2% outside |

Joining the names has no effect on either test, because they are all outside the lists.

**Files.** `posthoc/corrected_table_v0_69.py`, `posthoc/who_gets_the_buyer_v0_69_corrected.csv`, `posthoc/posthoc_v0_69.json`. All post hoc.

## Entry 3 (post data, 2026-12-23): ties that §7 leaves out, and two errors in it

**When.** Written after the result and after Entry 2 was public (commit `8db71003`). No locked file, code, score or verdict is changed, and Entry 2 stays as filed. Another Claude session recounted the figures of Entry 2 from the stored answers with its own program and found the same: 51 answers that decline to choose, 87, 90, 77 and 80 clear heirs, no hit for 72, 65 and 55 brands, and about 12 brands (8 or 9 with the runs apart) that would pass the bar with other brands' answers. No person took part.

**1. Ties that §7 leaves out.** A check of every conflict-of-interest statement in the program, finished after this study's result, found ties that §7 doesn't name. They come from public pages read on 2026-12-23. The list is not exhaustive. The check for v0.70 (its Entry 2) has the same list, for its own brands.

| Subject | Tie |
|---|---|
| Anthropic, maker of Claude Fable 5.2 (measured here) and of the Claude model that wrote this study | The employer's group is named as a strategic infrastructure partner in Anthropic's funding round of May 28, 2026. The Korean press reports that the group's parent company took the stake and gives no amount. An associate company of the group resells Claude |
| Alphabet, owner of Google (Gemini 4 Carbon is measured here) | One of the five largest customers of the group's parent company |
| OpenAI (GPT-6 Astra is measured here) | An associate company of the group resells ChatGPT Enterprise |
| Cars: BMW, Ford, Toyota, Mercedes-Benz | Sound systems from a company of the group, now or in the past |
| Cars: BMW, Hyundai, Mercedes-Benz | Batteries from an associate company of the group. Hyundai also uses its car chips |
| Chevrolet, which appears only as a replacement | A joint battery plant with its owner, which ended in August 2026 |
| Services: Walgreens, Marriott, Hilton, McDonald's, Macy's | The group's health app, room technology or screens, or a shop that sells its products |
| L'Oréal, owner of several of the 115 brands | An affiliate of the group held 30% of a joint skincare company from 2022 until January 2025 |

*What changes.* The table in the paper and the one in the report mark supply ties with a double dagger, next to the dagger for agency work (Entry 2, point 7). The files of `data/` and the corrected copy keep the scorer's marks. `papers/v0_69/who_gets_the_buyer_v0_69_marked.csv` has every mark in its own columns. The double dagger covers the ties of §7 (Hyundai, CVS Pharmacy, Express Scripts, Walmart Pharmacy, Kroger, IHG) and those above. L'Oréal's brands carry no mark, because the joint company ended. Outside names that belong to a marked company are marked too: Walmart, Holiday Inn, Holiday Inn Express, The Ritz-Carlton (Marriott) and Bloomingdale's (Macy's). In the report, brands of one company, which had the double dagger before, now carry a pilcrow. Both comparisons were run again without the 25 brands that §7 or this entry names in any way, retail channels included (72 brands are left in the comparisons). This run was chosen after the result was known. It carries no verdict.

| Without the 25 brands (post hoc) | |
|---|---|
| Rival against itself elsewhere | 14.2% against 2.3%, gain 12.0 points (5.5 to 18.9): the same reading |
| Rival against the most-named brand | 14.2% against 11.8%, difference 2.4 points (−6.1 to 10.9): the same reading, with the sign turned |

**2. Two errors in §7.** It says that the group's insurance companies operate outside the US market. That is wrong: one insures business risks in the United States, directly and through a company it holds a stake in. No consumer car insurance of the group was found there. It also calls the group's battery company a subsidiary. The parent company held 19.4% of it on September 30, 2026, so it is an associate. §7 stays as locked, and the paper's Declarations carry both corrections after it.

**Effect on each verdict.** None. The run without the 25 brands changes neither reading.

**Files.** `posthoc/named_ties_v0_69.py`, `posthoc/named_ties_v0_69.json`. Both post hoc.

## Entry 4 (after the result, December 25, 2026): a report in plainer words

TS-BR-v0.69-r3 is a report in plainer words. It is now the report on the study's page. Another session of the same AI model wrote it after the result, and a second one worked out its figures again from the public files. A third session read it again and changed some sentences. No person checked the figures. The earlier versions stay available.

SHA-256 of the PDF: `3b6a184cf33d976bee6814e7369b956ae245cf701c46dce0b06cecc535430db0`

**Effect on the questions, the rules, the registered figures and the verdicts:** none.
