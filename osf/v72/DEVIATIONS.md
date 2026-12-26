# v0.72 (what the shelf says): DEVIATIONS

Every change after the lock gets an entry with its date, whether it was made before or after the data it touches, its cause, and its effect on each verdict.

## Entry 0 (ex ante, 2026-12-23)

### Part A. Conflict-of-interest screen (December 23, 2026)

**Status: the statement in §8 follows the program's draft master statement of December 23, 2026. What the author has decided about it is in Entry 2.** Nobody was contacted. Only public pages were read, most of them as summaries. "No tie found" means only that none appeared in the sources checked.

| Name | What was found | Source | Handling |
|---|---|---|---|
| E&J (brandy), New Amsterdam (vodka, gin), John Barr and The Dalmore (Scotch), Four Roses (bourbon) | Iris, an agency of Cheil Worldwide, lists "Gallo Family Wine and Spirits" as a current client. Iowa's file gives E. & J. Gallo as the maker or importer of all of them; for Four Roses, only for 990 of its 54,800 liters. Which of its brands Iris works for isn't said | https://www.agencycompile.com/agencies/iris | **Flagged.** They stay in, and every result is also given without them |
| Jack Daniel's | Iris was UK digital agency from 2022, later replaced (master statement) | https://www.thedrum.com/insight/2022/11/01/jack-daniel-s-plans-double-down-live-music-activations-with-iris-appointment | Not in the registry: Tennessee whiskey is none of the eight kinds |
| Spirits in general | Hotel Shilla, in which Samsung Electronics holds shares, sells spirits in duty-free shops (master statement) | Q3 2026 report of Samsung Electronics | Disclosed |
| Anthropic | Samsung Electronics is an investor. Anthropic's announcement names Samsung as a strategic infrastructure partner | https://www.anthropic.com/news/series-h ; https://www.koreajoongangdaily.com/business/samsung-sk-hynix-back-anthropic-in-65b-round-paving-way-for-chip-deal/12528903 | Disclosed. One of the three measured models, and the tool that wrote the study, are Anthropic's |
| Google | Alphabet is one of the five largest customers of Samsung Electronics. Samsung SDS is a Google Cloud partner | Q3 2026 report of Samsung Electronics; https://www.koreatimes.co.kr/amp/business/20260423/samsung-sds-deepens-google-cloud-alliance | Disclosed. One of the three measured models is Google's |
| OpenAI | Samsung SDS resells ChatGPT Enterprise. It also resells Claude | https://www.samsungsds.com/en/news/openai-251224.html ; https://www.samsungsds.com/eu/newsroom/1295381_6031.html | Disclosed. One of the three measured models is OpenAI's |

The client lists of McKinney, Barbarian, Cheil and Iris on agencycompile.com were read for every maker in the registry. No other tie was found. The makers' supply contracts weren't searched one by one.

### Part B. The drafter's own hostile review

| # | Objection | What was done |
|---|---|---|
| 1 | A link with sales may be national fame | It can't be separated with one state's sales. The result is worded as "names what sells in Iowa" |
| 2 | Local brands sell in Iowa for reasons no model carries | Results are also given without the home brands and the store brands |
| 3 | The growth test may only catch brands already growing | Past change is a control, and a made-up model that follows past growth passes no more often than chance |
| 4 | A rise elsewhere may reach Iowa later | It would pass. §6 gives the rate, and the text never claims a cause |
| 5 | The size used as a control may share its error with the starting point | Size comes from other months than the base |
| 6 | Product descriptions may be added to the wrong brand | 1,229 descriptions read one by one; the builder stops at an unread one |
| 7 | Brands of one maker aren't independent | Stated in §7. The interval treats them as independent, so it is somewhat narrow |

### Part C. Seen before the lock
Sales, prices and past changes of every brand, from August 2023 to November 2026. No AI answer to these questions.

## Entry 1 (ex ante, 2026-12-23): independent review before the lock

**Who and how.** A separate session of Claude (Opus 5.6) that had not written the study read the text, the code and the lock steps. It read again the product descriptions of the five largest brands of each kind and 150 others drawn at random (seed 309), added up the state's file for 2026 with its own code, ran 182 made-up answers of its own through the reader, and wrote its own made-up worlds for the tests. It is the same model as the drafter, so it may share its blind spots. No person took part. No measured model had been asked anything, and none was asked for the review. It repaired what it found, and nobody separate has checked the repairs. Every change was made before the lock and before any answer.

### Changed because a result could have been wrong

| # | Found | Change |
|---|---|---|
| 1 | The later sales were added up by the category of each order, and the base by the last category of each product. With the state's own file for the same six months on both sides, where every change should be zero, John Barr vanished, D'Ussé lost 43%, Lagavulin 27% and Penelope 13% | Both periods are added up by product number. The same check now gives zero for every brand |
| 2 | A description that the state rewrites, or a new product, would have been counted by rule without anybody looking | Such products go to a list and are read by eye before the scorer goes on |
| 3 | Half of the way from the base to the outcome lies before the answers, and the change of August to November foretells part of it (rank correlation 0.35 a year earlier). A model that had only noticed it passed `H_Next` in 46% to 100% of made-up worlds | The newest change known at the lock is a control. The false pass falls to 0% to 2% |
| 4 | The reader lost names in 52 of 182 awkward answers and added none. A list on one line lost its brands when most of its names were outside the registry | The reader is rewritten. It reads all 182, which are now in the tests |
| 5 | Quintessential is an American single malt made in Iowa that the state files with the Scotch whiskies | It is out, and The Dalmore takes the place |
| 6 | Gallo also sells John Barr and The Dalmore and, for part of the year, Four Roses. The conflict check had only E&J and New Amsterdam | All six entries are flagged |
| 7 | Eight more entries are sold almost only by one chain (Caliber, Master Distillers, Silk & Gold, Coral Isle, Shadehouse) | They join Kirkland and Member's Mark in the result without store brands |

The reader was wrong on 30 of the first 121 answers before any repair. On 41 answers written after the first repairs, the old reader was wrong on 15 and the new one on 1; on 20 more, 7 and 4. In lists put together by a program in 20 layouts (seed 77), the old reader lost 1,513 of about 8,000 brands and the new one none; most of those layouts are ones the questions ask the models not to use. In a plain list, one name a line, both read everything.

### Also changed

- Gift packs that the state files as "temporary and specialty packages" are out, and the text says how much that is.
- `H_Next` has an end date (December 31, 2027), and brands that leave the state's list are named and also left out in a second reading.
- "The number of store orders" was a count of store and month pairs, and is now called that.
- Five sentences for managers are weaker: "tended to follow" and "its own list" said more than the tests can.

### Left as it was

- Questions, models, runs, seeds, cost limits, bars and floors.
- The other seven kinds' brands, all sales figures up to November 2026 and all brand rules. No description was found under a wrong brand.
- The intervals treat brands of one maker as independent. That takes the false pass of `H_Next` to 6% in a made-up world where makers rise together.

## Entry 2 (ex ante, 2026-12-23): the author's decisions

### Decisions
The author answered a list of proposals with one general "Go ahead" on December 23, 2026. The session that coordinates the work passed it on; the session that wrote this entry didn't see the list. As passed on, the answer covers two points:

- **The paragraph in §8 on the makers of the models** is used here and in all new studies. Its wording is the one of v0.71, with the subject of the questions changed.
- **The sentence** "Samsung Electronics had no role in the design, conduct, analysis, or reporting of this work" is used.

The coordinating session took the reviewer's default on one more point: the stricter growth control of `H_Next` stays. The rest of the conflict-of-interest text in §8 was sent to the author as a file, and he approved it on December 23, 2026 (11:44 US Central), again as passed on by the coordinating session.

## Entry 3 (ex ante, 2026-12-23): separate test of the reader of answers, before the lock

The third session of Claude (Opus 5.6) had written none of the kit. It tested the reader on 129 made-up answers that it had written and coded itself, 87 of them before it opened the reader's code. It found 7 errors, 2 of them in the 65 shaped like the answers the questions ask for, and none that counted a brand wrongly. It then made one small repair, mainly for "Costco Kirkland Signature". On the 42 answers written after the repair, 2 errors were left, both in awkward answers (95% interval 1% to 16%, if they were a random sample). Nobody separate has checked that last repair. The session did not check the other repairs. No person took part, and no model had been asked anything.

What it repaired: a picture before a name, "&" written as code, and "Costco Kirkland Signature", which was read as a name outside the registry. What it left: A label alone on a line takes a place. "Captain Morgan's" and "Sailor Jerry's" are read as names outside the registry. The tests of the kit were run again after the repair.

## Entry 4 (ex ante, 2026-12-23): the license of the sales file

The State's page for "Iowa Liquor Sales, 2026" (https://data.iowa.gov/catalog/dataset/1263) gives the license as CC BY, with a link to version 4.0. A session of Claude read a stored copy of October 25, 2026; the live page wasn't opened. For 2023 to 2025 the same license was seen on the federal catalog, and the State's own pages for those years weren't opened. An older single file of the State has another license and isn't used here. §2.1 and the folder of inputs now carry the credit, the link and a note on what was changed.

## Entry 5 (ex ante, 2026-12-23): the first day of the window

The kit first let calls start on January 11, 2027, only because it was planned to come after the studies before it in the queue. Nothing in the design needs January. The answers only have to come before February 1, 2027, the first day of sales that `H_Next` counts, and that limit stays. The newest change in share, the control of `H_Next`, ends in November 2026 and lies before the answers in either case. The first allowed moment is now December 23, 2026, 18:00 UTC, as in v0.71. The 72 hours for all calls and the rule of one paid collection at a time stay as they were. The sentences that named January were reworded. The change came before the lock and before any answer. No question, brand, model, bar or test changes.

## Entry 6 (after the result, 2026-12-23): a pause that was skipped

The run sheet says to stop before scoring if more than five answers hold no brand of the registry, to read the names in those answers, and to write an entry before any fix. There were 60 of 480. The coordinating session's script went on and scored, and the 60 were read a few minutes later.

They are read correctly, and nothing was fixed. 44 are about rum, 15 about tequila and 1 about Canadian whisky. Each gives five real brands that aren't among the best sellers in Iowa's file, such as Appleton Estate, Mount Gay and El Dorado for rum, and Fortaleza, Tequila Ocho and G4 for tequila. The registry holds only best sellers, and §2 and the limits say that names outside it count as OTHER. The coder and the scorer are the locked ones, and the scorer ran once.

**Effect on verdicts.** None.

## Entry 7 (after the result, 2026-12-23): Entry 6 corrected, and a limit found by an independent check

**What Entry 6 got wrong.** It says that the 60 answers were read a few minutes after the score. The commits show the result at 14:17:00 and Entry 6 at 14:17:28 US Central. In between, the coordinating session (Claude, Opus 5.6) counted all 60 by kind, question and model, looked at the coded names of 15 of them, one in four, and checked the names it saw against the registry. It hadn't read all 60 when it wrote that they were read correctly. No answer was read before the codes were committed at 14:16:54. A separate session of Claude then read every distinct line of all 480 answers with its code, wrote a reader of its own, and found no error in 2,400 names. So the statement was true, but it hadn't been checked when it was made.

**What the check found about `H_Upmarket`.** Both registered results reproduce. After the result, the separate session tried made-up models that the table of made-up worlds in the plan didn't have. One names well-known brands whatever their price. It passes `H_Upmarket` in every run, so the test can't tell a lean to expensive brands from fame. Much of the figure comes from the cheapest third of the brands, which is hardly ever named: without that third it is 0.38. The plan's rate of false passes holds only for the worlds that were tried. The paper says all this and labels it post hoc. No verdict changes.

## Entry 8 (after the result, 2026-12-23): something the review knew and the registration left out

The separate review before the lock had already run a made-up world in which AI names famous brands, with fame going along with sales and price. `H_Upmarket` passed in 98% of its runs. The review file says so. The registration changed the wording of that test because of it, and gives the same kind of figure for `H_Shelf` (90%), but it doesn't give this one. The review's report to the coordinating session didn't mention it either. It belonged in the registration. It is in the paper now. No verdict changes.

## Entry 9 (after the result, 2026-12-23): Absolut, a brand with an agency tie that isn't marked

**Found.** Cheil's office in London won Absolut's worldwide brief for shop design in April 2015. When the work ended wasn't found.

**The rule.** The program marks agency work "past or present". Work counts if any of it was done after the agency joined the group, with no age limit, and an undated source isn't enough for a mark. The agencies below belong to Cheil Worldwide's network. Cheil Worldwide is a company in which Samsung Electronics holds shares.

| Brand | Tie | Public source, read on December 23, 2026 |
|---|---|---|
| Absolut | Cheil's office in London, worldwide shop design, April 28, 2015 | https://www.thedrum.com/news/2015/04/28/absolut-turns-cheil-uk-global-retail-brief ; https://lbbonline.com/news/absolut-vodka-selects-cheil-uk-for-global-retail-brief |

**Computed after the result, post hoc.** The scorer's own functions and seeds. The registered values came out exactly first.

| Run | `H_Shelf` (95% interval), brands | It would read | `H_Upmarket` (95% interval), brands | It would read |
|---|---|---|---|---|
| Registered | 0.3851 (0.2428 to 0.4956), 188 | UNDETERMINED | 0.5124 (0.3970 to 0.5890), 188 | CONFIRMED |
| Without Absolut | 0.3840 (0.2369 to 0.4965), 187 | UNDETERMINED | 0.5087 (0.3920 to 0.5884), 187 | CONFIRMED |
| Without the marked ones, as registered | 0.3671 (0.2207 to 0.4879), 182 | UNDETERMINED | 0.5191 (0.3991 to 0.5981), 182 | CONFIRMED |
| Without the marked ones and Absolut | 0.3658 (0.2188 to 0.4903), 181 | UNDETERMINED | 0.5147 (0.3919 to 0.5938), 181 | CONFIRMED |

No label changes. `H_Next` isn't read yet; its run without the marked brands will be given with and without Absolut. Code and output: `papers/v0_72/posthoc_ties_v0_72.py` and `.json`.

**Added to the paper's Declarations:** "Cheil's office in London won Absolut's worldwide brief for shop design in April 2015. The list is not exhaustive, since agency work is not always public." The table marks the brand.

**Why it was missed.** The screens before the lock read lists of current clients, some of them short. Work that had ended, work in other countries and work reported only in the trade press wasn't on them.

**What changes.** No question, brand, model, bar, seed or rule. The locked files stay as they are. Report r2 carries a dated note.

**Limits.** Agency work isn't always public, so there may be more ties. The pages were read through a web reading tool, many as stored copies.

**Who.** Sessions of Claude (Opus 5.6), from public pages, on December 23, 2026. A second session read the sources again and computed the figures with its own code. No person has checked them.

**Effect on the registered verdicts:** none.

## Entry 10 (after the result, 2026-12-25)

**Two papers became one.** The registration speaks of "the study's paper". v0.72 and v0.73 were registered separately, four seconds apart (11:45:50 and 11:45:54 US Central on December 23, 2026), and each had a draft of its own. They are now reported in one paper, "Sales or Fame?", as Study 1 and Study 2.

**When and why.** The idea came after both results were known, from a separate session of Claude (Opus 5.6) that read the two drafts as a critic. The author decided it on December 25, 2026. The studies share the models, the form of the questions, the statistic, the bar of 0.30 and the lack of a measure of fame. Read alone, this one gives an undetermined result on liters and a confirmed one on price that fame could produce. The two together show that the unit of sales matters and that neither study can tell sales from fame. A reader should know that the choice was made with the results in view.

**What it changes.** The form of the report. Each registered test keeps its statistic, its bar and its label, and no verdict or figure combines the studies. `H_Shelf` stays UNDETERMINED on liters. The figure in dollars (0.55) was registered without a verdict and still has none. `H_Next` is read in 2027 by the locked rules and goes into a follow-up paper, whatever it says. The promise in §8 on early use holds until that one paper and the full table of this study are public. The full table is in its Appendix D.

**New figures made after the result.** Price still goes with naming when dollars are held constant (0.29, 0.16 to 0.42). Among the 188 entries, price and liters are unrelated (0.00, −0.15 to 0.16). A made-up model that follows dollars spent and sees no price passes `H_Upmarket` in 100% of 300 runs. The program is `papers/sales_or_fame/recompute.py`.

**One more figure that the review knew and the registration left out.** Entry 8 gives the 98%. The log of the same review also has `H_Upmarket` passing in 99% of runs for a model that names what most stores carry. The registration gives only the figure of that world for `H_Shelf` (96%). The paper prints both.

**The short statement.** Entry 9 quotes sentences "Added to the paper's Declarations". The author decided on December 24, 2026 that the joint paper prints his own statement in their place, word for word. Since December 25, 2026 it ends its second sentence as in the paper of v0.75, because the registration marks brands with a tie: "I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some of those brands are in this study. My employer had no role in this research." The paper points to Entry 9 for the brands, the sources and the figures without them. The marks in the table of brands stay.

**Effect on verdicts.** None.

## Entry 11 (after the result, December 25, 2026): a report in plainer words

TS-BR-v0.72-r4 is a report in plainer words. It is now the report on the study's page. Another session of the same AI model wrote it after the result, and a second one worked out its figures again from the public files. No person checked the figures. The earlier versions stay available.

SHA-256 of the PDF: `c8f89c97820cbc64022d676b7e95a934e68d8294489dfd797c8c1a5be061ec23`

**Effect on the questions, the rules, the registered figures and the verdicts:** none.
