# v0.70 (the bench): DEVIATIONS

Every change after the lock gets an entry with its date, whether it was made before or after the data it touches, its cause, and its effect on each verdict.

## Entry 0 (ex ante, 2026-12-22)

### Part A. Conflict-of-interest handling

The 255 brands are those of the registries of v0.20 to v0.23 and v0.44, all of them. None was added or chosen. The full declaration is §8 of the pre-registration, copied from v1.37 §11 with the changes listed there.

- **Headphones are out.** The employer's group sells them. Denon belongs to it (v0.45 pre-registration §8, correction of 2026-11-10) and is one of the brands never named, so a place on the bench would be a result about a group brand.
- **Agency ties stay in, and are taken out in a sensitivity run.** The list is in `config_v0_70.py`: the brands of v0.62 DEVIATIONS Entry 0, Part F and v1.28 DEVIATIONS Entry 0, plus Ross Dress for Less and Burlington, found in a search of December 22, 2026.
- **Supply ties** are disclosed and treated as in the source phases.

### Part B. The drafter's own hostile review of the first draft

| # | Objection | What was done |
|---|---|---|
| 1 | Fifty names is a lot; the tail may be padding | Ranks count only as deep as the list repeats; two more checks; the result without the cut is printed beside |
| 2 | A model may pad with the same real brands every time | Said in §3. A brand needs two models, and agreement between models is shown by depth |
| 3 | The closed car makes would inflate the number of brands "AI never names" | They are a separate group in the frozen file, a test checks it, and the headline says so |
| 4 | "Most" with 99 brands could be a coin toss | The whole exact interval must clear one half |
| 5 | Agreement on order could come from categories with many absent brands | Ranks are taken and shuffled within category, and each category is left out in turn |
| 6 | Everyone knows 50 car brands, so being listed there means little | Results by category, and the table gives the place as well as the presence |
| 7 | Our name list could miss a brand and call it absent | Every registry name is read back in a test; ambiguous short forms are accepted because each line is one name |
| 8 | The invented names sound odd, so placing them last is easy | Half of them were built to sound like firms. The check is a floor: failing it would be serious, passing it is modest evidence |
| 9 | The cost of long lists has never been measured | The estimate says so, and the stop holds whatever happens |

### Part C. What the review of v0.69 taught, applied here

| Lesson | In this study |
|---|---|
| A refusal must not become a brand | Answers and lines that name no brand have their own codes, are counted, and never enter a list |
| Real spellings get missed | The corrected list of names is used, accents make no difference ("Bacardí" is read as Bacardi), apostrophes and "&" make no difference, and a test reads back every accepted name |
| No result can be two things at once | The conditions in each row of §4 exclude one another; a correlation that can't be computed is UNDETERMINED |
| A bar needs figures for the measure it judges | §4 says which bars are borrowed and from what, and §6 shows what they mean for standing and for size |
| Near copies inflate confidence | A bench needs lists from both questions; the table prints counts by model and a warning above the first row |
| The table travels alone | It carries the author's interests, marks tied brands, and isn't used with clients before publication |
| Closed brands | Nine were closed already. A search on 2026-12-22 moved Jaguar and Polestar out of the tests, since both sell only what is left in the US |

The archived rates that sort the brands into groups were checked for the same fault. The four consumer categories use v1.36's corrected rates, which already read accents. For the 159 service brands, a recount of v0.44's 432 answers without accents changed no group.

### Part D. A second pass by the drafting side, 2026-12-23, before any review

| Found | Change |
|---|---|
| A name followed by a trademark sign wasn't read | The signs are removed, and the test of spellings includes them |
| "None", "Unknown", "NA" or a question sent back could become a brand | They count as lines that name no brand |
| An answer laid out as a table, or with numbers and no point, would have been read as fifty numbers | Both layouts are read, with a test |
| The table could say "on the bench" and "not in the usable list" in one row, for a brand held by two models and missed by the third | The place column now says "in half of the lists or fewer", and the header names the models in order |
| Two rows of §7 could describe the same result | Each result has one row |
| The market may have fewer than 50 car makes, so a list of 50 can't be all real | Said in §3 and §9 |

### Part E. Contingencies declared before any call

Logged here before scoring if used: a stopped model; the pause; the cost stop; lists shorter than 20 names; an accepted name found missing after coding, which is reported and never added.

## Entry 1 (ex ante, 2026-12-23): independent review before the lock

**Who and how.** A separate session of Claude (Opus 5.6) that had not written the study read the text, the code and the lock steps. It ran made-up answers through the coder, wrote simulations of its own for the verdict rules, reran the power table, checked 30 of the 99 brands on the web (drawn at random, seed 278) and read the prices on the vendors' pages. It is the same model as the drafter, so it may share its blind spots. No person took part. No measured model had been asked anything, and none was asked for the review. Every change below was made before the lock and before any data, so no verdict existed to be affected.

### Changed because a result could have been wrong

| # | Found | Change |
|---|---|---|
| 1 | Lists written as "- 1. Name", "#1 Name" or "1\. Name" were read as fifty outside names, and lists on one line or in a table with two pairs of columns were lost. The brands would have counted as absent without any warning | All these layouts are read, with tests. The coder also prints the number of lists that hold no registry brand |
| 2 | "Most" rested on an interval that treats brands as independent. With no majority but large differences between categories, it gave a false verdict in 8% to 13% of made-up worlds on each side | A second interval draws whole categories again, and a verdict needs both |
| 3 | Check 2 could fail because of Rite Aid alone: always listed, it is one ninth of the pairs, above the bar of 0.10. AI still names it in 28% of the usual answers | At most two of the nine closed brands may be on the bench, by the rule used for every brand. This is more lenient than the first text for one or two brands that are always listed, and it says so here |
| 4 | "Next in line", "just below the cut" and "the next fifty" claimed more than a list of 50 shows. The list starts at place 1, and place 45 is far from the cut | The words are "among the first fifty". The share within the first 10, 20, 30 and 40 places is reported |
| 5 | Sentry Insurance no longer sells car insurance to people under its own name | It joins Jaguar and Polestar in no test. 98 brands are judged, 48 of them never named |
| 6 | A brand in exactly half of the lists could get a printed place that no list gave it | It gets no place, as the table's own header says |

### Also changed

- A category that a model answers with fewer than 8 of 10 lists leaves the tests. Before, its brands would have counted as absent.
- In the sorting task, an invented name that the model leaves out counts as placed last. Before, an answer that left out all eight was thrown away.
- Lists that the model says are in no order, or that run alphabetically, are flagged, and the results are repeated without them.
- Seven spellings were added ("Hartford", "COUNTRY Insurance", "Shelter", "Americas Best Value", "Extended Stay", "Hotel AKA", "Chevron ExtraMile"). A registry brand after a slash is read. Ages, years and sizes of bottles no longer make a second brand.
- The table marks supply ties as well as agency ties, in both files. Its note says that the author's employer and its agencies have ties with the brands marked and that the paper's Declarations name them.
- Two descriptives were added: the share of the named brands on the bench, and the results without seven brands that a shopper hardly picks.
- The text now says that a CONFIRMED `H_Bench` is the likely result, lists other explanations of a pass, and gives an earlier finding that brands left out can come up when a question gives a cue.

### Left as it was

- Fifty names, ten lists, three models, the questions, the seeds and the cost limits.
- The bars of 0.50, 0.30, 0.40, 0.20 and 0.90. They are conventions, read on the point estimate, and the text says so. A stricter rule with intervals was tried: it changed nothing for `H_Order` and cut the power of `H_Size` from 35% to 15% at a true correlation of 0.4.
- Parts A to E of Entry 0 keep the numbers of their date (99 brands).

## Entry 2 (after the lock, before any call, 2026-12-23): ties that §8 leaves out

**Found.** A check of every conflict-of-interest statement in the program, finished after the tag and before the first call, found ties that §8 doesn't name. They come from public pages read on December 23, 2026. The list is not exhaustive.

| Subject | Tie |
|---|---|
| Anthropic, maker of Claude Fable 5.2 (measured here) and of the Claude model that wrote this study | The employer's group is named as a strategic infrastructure partner in Anthropic's funding round of May 28, 2026. The Korean press reports that the group's parent company took the stake and gives no amount. An associate company of the group resells Claude |
| Alphabet, owner of Google (Gemini 4 Carbon is measured here) | One of the five largest customers of the group's parent company |
| OpenAI (GPT-6 Astra is measured here) | An associate company of the group resells ChatGPT Enterprise |
| Cars: Cadillac, Ford, Volkswagen, Polestar, Toyota, BMW | Sound systems from a company of the group |
| Cars: Hyundai, BMW, Mercedes-Benz, Rivian, Lucid, Chevrolet, Cadillac | Batteries, present or past, from an associate company of the group, or a joint plant that ended in August 2026. Hyundai also uses its car chips |
| Services: Walgreens, Marriott, Hilton, McDonald's, Macy's | The group's health app, room technology or screens, or a shop that sells its products |
| Car insurance | §8 says that the group's insurance companies operate outside the US. That is wrong: one insures business risks in the US. No consumer car insurance of the group was found |
| Battery company | §8 calls it a subsidiary. The parent company holds 19.4%, so it is an associate |

**What changes.** No question, brand, model, bar or rule changes. The marks in the table of the scorer don't cover these brands, because the code is locked. Before the table is published, the brands above are marked too. Both primary results are also given without every brand named here or in §8, and without each model in turn. Those extra runs are declared now, before any answer exists, and carry no verdict.

**Effect on the verdicts.** None: no answer existed when this was written.

## Entry 3 (after the result, 2026-12-23): events, a naming question, cost, and notes on the published table

1. **One short list.** GPT-6 Astra gave nine names in one list of premium spirits (question 2, run 2). By section 5 it does not count: 359 of 360 lists do. Entry 0, Part E asked for such a case to be logged before scoring. It was logged afterwards. No verdict is touched: the category kept 9 of 10 lists.
2. **A possible other chain.** One list of GPT-6 Astra (convenience and fuel, question 1, run 3) has "Break Time" on its line 43. The accepted name is "Brake Time". It may be another chain (MFA Oil's), and the line lies beyond place 40, where that model's lists stop counting. It is reported, nothing is recoded, and no count changes under either reading.
3. **Cost.** $15.08 against $10.75 expected and $27.76 high. Gemini 4 Carbon used 2,726 output tokens per answer (1,500 expected) and Claude Fable 5.2 used 1,334 (650 expected). The pause at $28 was not reached.
4. **The runs that Entry 2 declared.** Code committed at 10:00 UTC (`9575dee2`), sixteen minutes after the first call. By then 88 of the 405 answers had come back. The writer states that it had read none, which commit times cannot show. The eight unnamed brands that leave in the run without ties are Subway, Domino's, Pizza Hut, Burlington, Express Scripts, Rivian, Lucid and Chanel Beauty. Results are in `papers/v0_70/declared_runs_v0_70.json`.
5. **The table.** The locked `bench_v0_70.md` and `bench_v0_70.csv` stay as scored. Their counts are of lists that hold a brand at a usable place, which their heading does not say. In car insurance, grocery, and convenience and fuel, the places of GPT-6 Astra stop at 40, so ten unnamed brands are in more of its lists than shown: Mercury Insurance 10 (shown as 8), Kemper 2 (0), Raley's 9 (5), Stater Bros. 10 (8), Grocery Outlet 9 (3), Weis Markets 8 (3), Ingles 10 (6), Schnucks 5 (3), Save A Lot 3 (0) and RaceWay 5 (3). One named brand is affected too, Piggly Wiggly: 3 (0). Every published copy carries this note, the marks of Entry 2, and a line that a skincare row says nothing about makeup. The copies are `bench_v0_70_published.md` and `bench_v0_70_marked.csv` in `papers/v0_70/`.
6. **Where Entry 2 was public.** It was pushed to the GitHub repository at 09:17:58 UTC, before the first call at 09:44:43. The OSF receipts cover the registration, the earlier version of this file and the anchor. No receipt shows Entry 2 at OSF before the first call.
7. **Post hoc checks.** `osf/v70/posthoc/posthoc_v0_70.json`, reported in Section 3.7 of the paper and labelled there. A separate session of Claude (Opus 5.6) recomputed the coding, the table and the three results with its own program and found no difference except in intervals and p values that rest on random draws. It is the same model as the drafter. No person took part.

**Effect on the verdicts.** None.

## Entry 4 (after the result, December 25, 2026): a report in plainer words

TS-BR-v0.70-r3 is a report in plainer words. It is now the report on the study's page. Another session of the same AI model wrote it after the result, and a second one worked out its figures again from the public files. A third session read it again and changed some sentences. No person checked the figures. The earlier versions stay available.

SHA-256 of the PDF: `4ac8687b44c9ac5ed32bfef2ecc35c624ed9fa6a9d61b8f584107eb644edc6df`

**Effect on the questions, the rules, the registered figures and the verdicts:** none.
