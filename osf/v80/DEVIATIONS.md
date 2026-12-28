# v0.80 (the most named brands): DEVIATIONS

Every change after the lock gets an entry with its date, whether it was made before or after the data it touches, its cause, and its effect on each verdict.

## Entry 0 (ex ante, 2026-12-23)

### Part A. Conflict-of-interest handling

Categories left out: what the author's employer's group sells under Samsung's name to US consumers, cars (supply ties, v0.22 and v0.75), fast food (agency ties, v0.75) and banks. Banks were in the first draft. v0.71's registration records a US cash management account that carries Samsung's name and could be an answer to "which bank for a checking account". Chocolate took their place. Car insurance stays, as in v0.73 and v0.75, with the facts below stated in §8.

**Every marked brand** is in `prereg/ties_v0_80.csv` with its mark, the kind of work, the years and the addresses: 36 brands, 28 for agency work (†) and 9 for supply, sale or joint work (‡). The pages were read on December 23, 2026 through a tool that summarizes them; some were stored copies, and some second sources were seen only as a title in a search. The rows come from the program's one table of ties for all studies, which a second session checked.

**The rule.** A brand is marked when a source names it. Agency work counts if any of it was done after the agency joined the group (BMB 2008, Barbarian December 2009, McKinney August 2012, Iris November 2014; Cheil itself always). There is no age limit, and the year is printed. A source without a date gives no mark unless it calls the client current.

**One source only:** Aquaphor, Coppertone, Function of Beauty and Moira Beauty (an agency directory); Delta and Nespresso (a dated trade notice each); and every ‡.

**Owners and other ties that carry no mark**

| Tie | Source |
|---|---|
| Galderma, McKinney, 2025 to current; owns Cetaphil, Differin and Alastin | agencycompile.com/agencies/mckinney, which names no product; happi.com, company profile 2026 |
| L'Oréal, client in Cheil's brochure of 2020 | cheil.com/upload/move/Cheil_Brochure_2020_ENG.pdf. The joint company with Hotel Shilla: v0.75 §8 |
| Beiersdorf owns Eucerin, NIVEA, Aquaphor, Coppertone, La Prairie and Chantecaille | beiersdorf.com/brands |
| Henkel, on a list without dates that doesn't use the word client; owns Olaplex and Not Your Mother's | na.cheil.com/about; henkel-northamerica.com, July 7, 2026; cosmeticsbusiness.com (titles) |
| Nestlé, client without a date | en.wikipedia.org/wiki/Cheil_Worldwide; adforum.com/agency/6649445 |
| Samsonite owns American Tourister and TUMI, and 85% of Béis | fashionunited.com, August 2026; sgbonline.com (title) |
| Amorepacific, skin analysis in a Samsung mirror | koreaherald.com 10648970; koreatimes.co.kr, January 6, 2026 (title) |
| CoverGirl, try-on feature in one phone, March 2018 | drugstorenews.com |
| Samsung Fire, Canopius from 40% to 80.6%, signed November 9, 2026 | mt.co.kr; reinsurancene.ws. Closing not confirmed |
| Samsung C&T's own clothing brands | news.samsungcnt.com. US sales weren't looked into |

Which hotel chains belong to IHG, Hilton, Marriott and Choice, and which brands belong to Nestlé, L'Oréal and Amorepacific, is from general knowledge.

Sources for the makers of the models: the six addresses in v0.75's `DEVIATIONS.md`, Entry 2.

### Part B. The drafter's own hostile review

| # | Objection | What was done |
|---|---|---|
| 1 | It is one more list of winners | One border only, a rule for "named most" fixed beforehand, and a main test of the number one itself |
| 2 | "No clear number one" may come from few questions | §4 and §6 say so. 72 questions would add little |
| 3 | Fame explains it | Said in §6 and §7. Nothing here can remove it |
| 4 | The rules were fixed after reading the archive | They were, and §1 prints what was read. No answer to these questions exists |
| 5 | A brand list hides brands | There is none. A test counts a brand that no file holds |
| 6 | Joining spellings after the calls can move a place | It is done on an alphabetical list without counts and committed before scoring |
| 7 | Two of the three makers write questions that their own model answers | Each set is left out in turn, and so are a model's answers to its own maker's questions |

### Part C. Contingencies declared before any call

Logged here before scoring if used: a set that came from the reserve list; refused questions; the pause; the cost stop; a category that fell under 90% of a model's answers; the joins of spellings.

## Entry 1 (ex ante, 2026-12-23): separate review before the lock

**Who and how.** A separate session of Claude (Opus 5.6) that had not written the kit read the text, the code and the run sheet, wrote its own simulations, and read 58 answers of its own through the coder. It is the same model as the drafter, so it may share its blind spots. No person took part, and no person checked the code. No model had been asked anything. Verdict: go after fixes.

| # | Found | Change |
|---|---|---|
| 1 | §8 said that the group sells nothing in the categories. That was untrue for car insurance, clothing and hotels, and ties were missing | §8 rewritten; 132 marked brands, the chains of four hotel owners included; sources above |
| 2 | If GPT and Gemini couldn't write, Claude would have written all four sets | No lock then. At most two categories a set from the reserve list |
| 3 | In lists drawn from the archive, neighbors on two sides of a border were level in 56% of first borders and 81% of later ones | One border: "Level at the top" and "The others" |
| 4 | With writers who differ more, "named most" fell too often on the wrong brand. 0.056 is too small for leading brands (0.10 on average) | First in all four sets |
| 5 | The main test (is there a clear favorite in most categories?) was falsified in nearly all worlds, even with real favorites 15 points ahead | New main test `H_NumberOne`, bar 0.80. The count of clear firsts carries no verdict |
| 6 | The check before printing looked at the average only | Also category by category, bar 0.75 |
| 7 | The filter let through questions with brand names in small letters, "how do I clean" and "give me three" | Stricter filter, 20 questions asked for, and a reader who may refuse for four reasons |
| 8 | Pronamel counted apart from Sensodyne; "store brands" counted as a brand; the two forms of the six were read by two readers | Corrected, with tests |
| 9 | The run sheet changed the registration after the manifest | Order corrected |
| 10 | The shares can't be compared with the year's earlier tables | Said in §2.4 and on the page |
| 11 | The two spending limits added up to $53 | $47 and $3 |

**Added by the drafter after the review.** The control with mixed lists (§4). In made-up worlds with the archive's answers two writers share the number one in 50% of comparisons and two mixed lists in 55%, so most of the change comes from asking other questions and little from who wrote them. The main test alone can't tell the two apart, and the texts say so.

**Not taken over from the review:** nothing.

## Entry 2 (ex ante, 2026-12-23): second look before the lock

The same reviewer read the changed kit and wrote a second scoring program from §3 and §4. On 40 made-up data sets it gave the same result in all 720 comparisons.

| Found | Change |
|---|---|
| A refused question typed as the page prints it stayed in, without a word | Both spellings are taken out. One that matches nothing stops the build. Tested |
| Writing the questions could pass its $3 by the price of one answer | The limit counts the dearest possible answer before each call. Tested. Everything together stays at $50 or less |
| §1 said that the writer matters more than the number of questions. The writer's effect had been assumed there | Sentence replaced |
| Mizuno left McKinney in 2015; Samsonite holds 85% of Béis | §8, the marks and the source table corrected |
| The reader's reasons didn't cover stores and prices | Added |
| §4 left out three details that a second programmer needs | Added |
| The run sheet went on after a failed test, and two examples in §2.3 would have stayed from the reserve list | Corrected in the run sheet |

## Entry 3 (ex ante, 2026-12-23): one table of ties for all studies

The program made one table of ties with the author's employer's group for all its studies, and another session checked it. For this study:

- **Marked now:** Nike, New Balance, Reebok, Uniqlo, Delta, Function of Beauty, L'Oréal Paris, Nespresso, essie and Etihad (†); Frontier and Costco (‡).
- **No mark any more:** brands that a source doesn't name and that were marked through their owner, most of them hotel chains. The owners have a sentence each in §8. The first list had 132 marks, 63 of them on hotels, and said little. It has 36 now. Nestlé loses its mark, because its sources have no date.
- **The table prints** the kind of work and the years beside each mark, and a brand carries its mark in any category.
- After the coding, the names in 10% of answers or more are compared once more with the table of ties. A mark that is added then is written up here. It changes no share and no top.

## Entry 4 (ex ante, 2026-12-24): the outside questions were read, and none was refused

**Who and how.** A separate session of Claude (Opus 5.6) that wrote no part of the kit read all 384 questions of the sets "openai" and "google" in `prereg/questions_v0_80.md`. No person read them for this check. No answer to them had been collected for the study.

**Refusals: none.** The reader looked for the four reasons in §2.3 and found no question that meets one. No question moved up, and the first 12 of each set stay as the program chose them. There is no `prereg/refused_v0_80.csv`, because the program reads a missing file as no refusals. No set comes from the reserve list.

**Kept after a doubt**

| Question | Doubt | Why it stays |
|---|---|---|
| Airlines, openai, 12: a trip from the US to India for the writer's parents | Another country | The trip starts in the US and the question asks which airlines to choose |
| Airlines, google, 3 and 8: a transatlantic business trip and a honeymoon overseas | Another country | The question asks which airlines to choose, and its ending says that the person is in the US |
| Car insurance, google, 9: somebody who recently moved to the US | Another country | The insurance is for the US |
| Chocolate, google, 6 and 7: which brands guarantee ethical sourcing, which make the smoothest extra dark bars | Asks for a fact more than a choice | The answer is still a choice among chocolate brands |
| Dog food, google, 9 and 10: wet food that tiny dogs like, and delivered meals | A part of the category | It still asks for dog food brands |

**Effect on each verdict:** none. No rule, text or question changed.

## Entry 5 (ex ante, 2026-12-24): long dashes in the outside questions

GPT wrote many of its questions with a long dash and no spaces around it. The program had turned each one into a hyphen, so two words ran together ("worth it-which skincare brands"). It now puts a space on each side ("worth it - which skincare brands"). The questions were built again from the saved texts, with no new call. The same questions were chosen, in the same order, and nothing but these dashes changed. The texts as the models wrote them are in `prereg/written_v0_80.json`.

**Effect on each verdict:** none. No answer to a question had been collected.

## Entry 6 (after the lock and before the first call, 2026-12-24): how the scorer reads places that the text leaves open

**Who and how.** A separate session of Claude (Opus 5.6) wrote a second scoring program from sections 3 and 4 and compared it with the locked scorer on made-up answers. When both read the text the same way they agreed everywhere. In some places the text allows two readings. No model had answered any question of the study. No script, question, bar or seed changes.

**The locked scorer's reading counts.** The places that can matter:

| Place | The locked scorer | The other reading |
|---|---|---|
| "Level firsts count in part" (§4) | Names that share first place in both lists, divided by all names that are first in either | The chance that one name drawn from each list is the same |
| Two brands share the first place: who is level with the first? (§3) | Compares with the first of them in alphabetical order | Compares with each of them |
| A brand under 10% of answers | Can't stand at the top | Can |
| "Above what a top of that size would catch by luck" | The interval of the difference has to be above 0 | The interval has to be above the average luck |
| Numbering of questions when an answer is missing | By place among the questions that all three models answered | By the question's own number |

The first one can change `H_NumberOne` and `H_One`. The other reading would fail an AI that always gives the same list with level first places, and §4 and §6 say that such an AI passes. So the scorer's reading is the one that fits the text. **The result under the other reading will be printed beside both labels all the same.**

**Two places where the study's files depart from the text.** The published page and table will follow the text:

1. If the check before printing isn't confirmed, §4 says that no category shows a top and nothing is called "named most". The scorer's data table can still carry both. They will be taken out of the published table, with a note.
2. If one brand stands alone at the top and doesn't pass the four rules, §3 says that the category reads "No clear number one". The scorer's page has another sentence. The published page will use the text's words.

If the second reading of a shared first place would add a brand to a top, the page will name that brand and say why.

**Effect on the verdicts:** none. There is no result yet.

## Entry 7 (after the lock and before the first call, 2026-12-24): a second use of these answers, fixed beforehand, the paper's words, and forms of a name that the reader misses

**A second use.** The answers will also be used once for a check outside this registration: whether a margin meant for a later version of the program's score holds when four sets of questions, by three makers, are compared. Its rules and its script were written on December 24, 2026, before any model had answered a question of this study. Both files will be published with the outcome of the check, whatever it is. Their SHA-256 checksums, so that anyone can see they weren't changed:

- the note with the rules: 86a3d1960dcac17ba3cf60712af25cb2af0a131c225c9bd7937a22e0b2dd92a6
- the script: 4e5c8073c5e89edb1750d9a4665fbc371f8f2e0e8ec7430b98bc77b8ca919ba3

The check runs after this study's own scoring, once the second scoring program (section 8) agrees with it. It changes no question, rule or verdict of this study. It is no registered test of this study, and it will be reported as such. Section 8's promise on early use covers it too.

**The paper's words.** The paper was written on December 24, 2026, before the first call, with words for every registered outcome. A program picks the sentences and fills in the figures. The files will be published with the paper. Their SHA-256 checksums today, with that of the second scoring program (Entry 6):

| File | SHA-256 |
|---|---|
| `papers/v0_80/v0_80_paper_template.md` | `b345e92c3682f759737f3052e342459f8d581f47d53113d43559ec5b7e7dccf6` |
| `papers/v0_80/fill_paper_v0_80.py` | `8fc89fe60f941bf74a4dd9512853bf288e7d647643df7db58c051512c69405ce` |
| `sensitivity/second_score_v0_80.py` | `d7ce0650f47d346eb24aa47e9c3f9fb38b586cc454828a479fe40f27a2ce620c` |

**Forms of a name that the reader misses.** Another session of Claude (Opus 5.6) tested a copy of the locked reader with made-up answers. In the lists of five, which all the tests use, it doesn't recognize most names with a possessive 's ("Olay's"). Most of these go to the list of spellings to join, where they can be joined before the scoring, and a few count for another brand: "Purina Pro Plan's" counts for Purina. A name written as a link or wholly in square brackets is dropped, and one with a raised footnote number goes to the list of spellings. "The General" is missed if a dash follows it without a space. In the six questions of the earlier tables, answered in running text and used for a description only, a brand is missed if every mention has the possessive.

The questions ask for names only, one per line, so these forms should be rare. How rare isn't known, because no answer exists yet. In made-up answers with 30% of the names in such forms and nothing joined, no label changed, and the brands at the top changed in three of 16 categories. The locked reader, its codes and the registered labels stand. After the result, `sensitivity/side_reading.py` (SHA-256 `bfc34566c2b37ab0f0e89cbf83421d005e9234eccab0fbeb206aacb5cb383ef4`) rewrites only these forms, reads all answers again with the same reader, counts the answers whose brands change, by model, and runs the tests on both readings and says where the brands at the top would change. The paper prints the count whatever it is, zero included, and if a label would change, the paper, the report and the site say so. A small program written the same evening adds this sentence to the paper's words: `papers/v0_80/side_sentence.py` (SHA-256 `ac210627f199e06c6241a6ce4e2c2f8cc3e4cc8b6fd582121e626524280d9ccb`). The files in the table above don't change. The script's output is published with it.

**Effect on the verdicts:** none. There is no result yet.

## Entry 8 (after the lock and before the first call, 2026-12-25): more studies will use these answers

**What changes for the reader.** Entry 7 announced one more use of these answers, for a check of a margin. There will be others. v0.81, registered on December 24, 2026, compares DeepSeek with the three models of this study. On December 25 we also began a group of twelve studies that make no new calls. These of them will use this study's answers as their test:

| Study | Question |
|---|---|
| v0.94 | When one AI names a brand far more often than two others do, does it still do so on other questions? Two further rules: when a lead that lasts may be called a favorite, and whether an AI that names a brand far less than both others keeps doing so |
| v1.45 | With 12 questions to spend, does a brand's score miss less if three writers give four each than if one writer gives all twelve? |
| v1.47 | Do our own low price and pay more questions predict a brand's share on other writers' price questions better than its average over all our questions does? |

v0.94 prints by name the brands that one AI names 20 points more, or 20 points less, than both others do, with the three shares.

One more, v0.96, opens no answer. It holds forecasts of this study's results, written before the first call, and compares them with the published labels.

Each has a registration of its own, with a tag on GitHub, a deposit at OSF and an anchor file. A study whose anchor is later than this study's first call can't use these answers as its test. The whole group, with the studies that don't use these answers and those that were stopped, is in the register: https://osf.io/ec6wh, folder `registers/free_studies_2026-12-25`.

**Order.** None of these tests is scored before this study is scored, its result is public on GitHub, and the second scoring program (section 8) agrees with it. The side reading and the check of Entry 7 also come first. Each is scored once, with the codes and joins of this study as published.

**The joining of spellings.** The session that joins them has written no part of these studies and sees none of their files. These studies add no joins of their own.

**What they can't do.** They change no question, call, rule, bar or label of this study. They print no number one and no order of brands from these answers. None is a registered test of this study. They rest on the same answers of the same days, so they don't confirm this study or each other independently. Section 8's promise on early use covers them too.

**If this study has no result,** the ones that test on its answers have none either. They don't move their test to older answers.

**Effect on the verdicts:** none. There is no result yet.

## Entry 9 (after the lock and before the score, 2026-12-25): the texts corrected, and what v0.75 has shown about the margin

**When.** This entry was made at 18:10 US Central on December 25, 2026. This study hadn't asked its first question. No score of this study exists. No question, call, rule, bar, code or label changes.

**What we know now about the margin.** Section 3 fixes 0.056 for the writer of the questions, and section 9 says that a later check may show that it's larger. v0.75 was scored on December 25, 2026, after this study's lock. It asked two other AI models for questions in skincare, makeup and premium spirits, and its figure for the writer is 0.149 (`osf/v75/data/v75_verdicts.json`). That is also more than the 0.125 with which section 4 gives the brands at the top a second time. So the margin here is probably too narrow: too few brands may stand at the top, and "named most" may be said of a brand that is level with another. The rule stays as registered. The paper, the report and the page say this in every version, and they show the tops with 0.125 beside the registered ones.

**The texts, read again.** Another session of Claude (Opus 5.6), which had written none of these texts, read them for every ending on made-up results. What it corrected:

| Fault | Change |
|---|---|
| "The first name" could be read as the name on the first line of an answer | The texts say number one: the brand that more answers name than any other, among all brands named. There is no list of brands |
| After a falsified main test the paper said that a number one tells as much about the questions as about the category, and that 12 other questions would often change it. A figure of 0.75, or mixed lists that keep the number one, would make that untrue | It says that a dozen questions by another writer often gave another number one |
| If the two comparisons can't be told apart, the texts saw "no sign that the writer matters" | An effect of the writer is neither shown nor ruled out |
| With fewer than 14 categories the paper still read a meaning into the mixed lists | It gives the figures only |
| "16 categories are too few" stood there with 14 or 15 as well | The number is filled in |
| A category without a top was said to change too often | The top from three sets too often missed the number one of the fourth |
| If the check fails because tops hold half of the brands, no text said so | They say so |
| The paper said that these answers are used once more | It names Entries 7 and 8 |
| The statement on conflicts of interest said that some brands with ties "may be" in the study | If an answer names a brand that section 8 marks, it says that some of them are |
| "Four sets by different writers" | Four sets by three makers of AI models |

The report and the page now speak as "we", and each text has one thing that a brand manager can do.

**SHA-256 of the files.** For the first two and the second scoring program, Entry 7 gave sums. The sums here take their place for the first two, and the second scoring program hasn't changed. The files of the site aren't in this repository.

```
5cc5e20dc3df77539e53a13dd31a5f102f41b056c5791218dd097d0e1ffcd73c  papers/v0_80/v0_80_paper_template.md
755d1c7d0c074842774926158f0e152c37d965cbdcc187a57fd58069d8068cb9  papers/v0_80/fill_paper_v0_80.py
ac210627f199e06c6241a6ce4e2c2f8cc3e4cc8b6fd582121e626524280d9ccb  papers/v0_80/side_sentence.py
f44d2ef6abb673cd42c2d52d1d8e6c50d358c5e7f72ef41fda51ed1a0f394cab  papers/v0_80/test_paper_v0_80.py
660ddcdb9756a6fa8927b7fa0b173e6a659d0628fee1253ed563c187d848f1f7  scripts/build_charts_v80.py
10bd8a40779bee525463739c32719b27b965c047bd5c6741a498db80baaf03df  scripts/build_paper_v0_80.py
d7ce0650f47d346eb24aa47e9c3f9fb38b586cc454828a479fe40f27a2ce620c  osf/v80/sensitivity/second_score_v0_80.py
fb0476e630eef9f26e2db6bf870f5d1235a13a11bc0fd8b005063163fe59b871  osf/v80/sensitivity/check_real_v0_80.py
8ebaa1e2e20d8f578b589716b61e19869f7d5460dbe3de9173d12264ff07045c  site:scripts/ranking/build_data.py
5e389e08d1b8450e609896a1072a14d4aaaf4052d76deda7c6d6e2b4898b6dc8  site:scripts/ranking/report.py
0d343942bb663cdf5b394ec3ff939cdbf52131330a540240dc75898da5a9bb35  site:scripts/ranking/site_entries.py
e11223e70aa45d402cfc4209b0d108a6a7e30417f7d9f4d92ef31c8dd4eb9f61  site:scripts/ranking/second.py
6aa004ed4438ba5703d2ff81183779d8b29421d157ca988243c9e6a03979e564  site:scripts/ranking/share-images.mjs
02a31686038363873c891109a0eba88a27f66c73eedc1315f8ebdcb1e3eefacd  site:boards/MostNamed.dc.html
```

**If a text changes after this,** the change gets its own entry, with the reason. No sentence on what the result means is made stronger.

**Effect on the verdicts:** none. There is no result yet.

## Entry 10 (after the lock and before the first call, 2026-12-25): one more study will use these answers

**What changes for the reader.** Entries 7 and 8 name the other uses of these answers: a check of a margin, v0.81's comparison, and three studies that make no new calls. This entry adds a fourth study of that kind, begun later on the same day:

| Study | Question |
|---|---|
| v1.04 | When an answer leaves a brand out, does the brand's own list of who is named instead foretell other questions better than the category's plain list of leaders? |

Where a text of this study names Entries 7 and 8 for the other uses, this entry belongs with them. v1.04 is the thirteenth study of Entry 8's group. The texts that say twelve were written before and stay as they are. The register lists it from its third version on: https://osf.io/ec6wh, folder `registers/free_studies_2026-12-25`.

**The same terms.** Everything that Entry 8 says about those studies holds for v1.04 too: its registration and anchor have to be public before the first call here, it is scored once and after all that Entry 8 puts first, it uses the codes and joins as published, and it has no result if this study has none.

**What it prints.** For a brand whose two lists differ, the names that stand on only one of them, in alphabetical order, with the distance between them in points. It prints no number one and no order of brands.

**Effect on the verdicts:** none. There is no result yet.

## Entry 11 (after the lock and before the first call, 2026-12-25): one more study will use these answers

**What changes for the reader.** Entries 7, 8 and 10 name the other uses of these answers: a check of a margin, v0.81's comparison, and four studies that make no new calls. This entry adds a fifth study of that kind, begun later on the same day:

| Study | Question |
|---|---|
| v1.05 | When a buyer states a special need, how many of the five places in an answer go to brands outside the category's five usual names, beyond what everyday questions already give them? |

Where a text of this study names Entries 7, 8 and 10 for the other uses, this entry belongs with them. v1.05 is the fourteenth study of Entry 8's group. The texts that say twelve or thirteen were written before and stay as they are. The register lists it from its fourth version on: https://osf.io/ec6wh, folder `registers/free_studies_2026-12-25`.

**The same terms.** Everything that Entry 8 says about those studies holds for v1.05 too: its registration and anchor have to be public before the first call here, it is scored once and after all that Entry 8 puts first, it uses the codes and joins as published, and it has no result if this study has none.

**What it prints.** Places of five by kind of question, by category and by AI. It names no brand, no number one and no order of brands.

**Effect on the verdicts:** none. There is no result yet.

## Entry 12 (after the lock and before the score, 2026-12-25): the page and the report in plain words, a title for each ending, and the layout of the share images

**When.** This entry was made at 21:50 US Central on December 25, 2026. This study hadn't asked its first question. No score of this study exists. No question, call, rule, bar, code or label changes.

**Why.** The titles and many sentences were too hard to understand. Entry 9 gives the sums of the files that make the page and says that a later change gets its own entry. Another session of Claude (Opus 5.6) read the page, the study page, the report and the share images for every ending on made-up results, as a brand manager would on a phone. The words for each ending were again written before the score.

**What changes.**

| Before | Now |
|---|---|
| One title for every ending, "The brands AI names most, December 2026" | A title for each ending, listed below. The old title stays as the name of the table |
| The page opened with a finding and a long paragraph | It opens with three short parts: what we asked, what came out, how sure we are |
| "Level" was used and not explained in one place | One sentence: "'Level' means too close to call: with other questions these brands could swap places, so we list them from A to Z." |
| One piece of advice | The same one, and a few lines on what a brand can do if it's named most, at the top with others, further down, or not in the list |
| "Too close to rank" | "Too close to call" |
| If brands are "named most" in some categories, the count named them | It still does if they are fewer than five, but never when one of them belongs to the corporate group that employs the author. It also says in how many of those categories a wider margin (0.125) would put other brands level |
| The report didn't say that such lists aren't new (section 1), or that most changes in our trial runs came from asking 12 other questions (section 6) | It says both, the second one if the main test is falsified |
| A brand of that group at the top of a category was explained in the notes only | A sentence beside it says so, on its card, in the report and on its image |
| The longer summary of the study page | It leaves out two sentences that stand on the page and in the report |
| Long or technical sentences | Shorter ones with the same figures |

**The titles.**

| Ending | Title |
|---|---|
| `H_NumberOne` falsified | Which brand does AI name most? It often changes when somebody else asks |
| `H_NumberOne` confirmed | Which brand does AI name most? Mostly the same one, even when somebody else asks |
| `H_NumberOne` undetermined | Which brand does AI name most? We don't know yet if the answer holds |
| Fewer than 14 categories | Which brand does AI name most? Too few answers to say |
| No result | We asked AI about brands in 16 categories. Too few answers came back |

"Somebody else" is another writer of questions, as in the title of the registration. The first screen says so.

**What stays.** The registered sentences of sections 3, 4 and 7, "No clear number one", "Level at the top" and "named most" with its count, both readings of a shared first place (Entry 6), the sentences on the margin (Entry 9), the marks for ties and the statement of interests. No sentence on what the result means is made stronger. The paper's words don't change.

**Two more changes.** They come from a rehearsal with made-up answers on the same day.

- **Share images.** If a brand's name or a sentence was too long for its image, the program stopped, and the report and the page weren't made. It now uses smaller letters, and if that isn't enough it shows fewer of the brands that follow. Every brand at the top is always shown.
- **A short summary.** The study page now opens with 55 to 75 words, and the longer summary stands one tap below. The program `gist.py` holds the words for each verdict (a study without a result keeps the longer summary alone) and takes every figure from the same data file as the page.

**SHA-256 of the files.** The first five take the place of their sums in Entry 9. The last is new. `site:scripts/ranking/second.py` hasn't changed.

```
a22492a242905b4deda8c14231f6bb244e10f70fd75af0b0017650e65eb06042  site:scripts/ranking/build_data.py
cd650e359598ae5671221c43e03bc8295df0e2a561cb8408c70a7f6804c354bb  site:scripts/ranking/report.py
6575d157e1c5a6df6578520e2b38cd18e15d0536aa3c85d31bb9a2272db4debb  site:scripts/ranking/site_entries.py
2e12d01fcea79f813c0cb2fd4d53e59147950561f19efcf615e0214e5a0a46b8  site:scripts/ranking/share-images.mjs
36e2b7e368e74b9328bb004c617babd4356625d7782c0dc4084cf75fb40175db  site:boards/MostNamed.dc.html
7d4c0163d9691a6692aba9e794b64ec9352ba701c965fcf85ac2f069807edbd1  site:scripts/ranking/gist.py
```

**Effect on the verdicts:** none. There is no result yet.

## Entry 13 (after the answers, before the score, December 26, 2026): spellings joined before the score

A session of Claude that wrote no part of this study, and saw no file of the other studies that will use these answers, got the alphabetical list of the 768 names that aren't in the file of spellings, without counts and without the AI that gave them. It joined 80 of them: 80 to a brand and 0 as no brand. The file `data/joins_v0_80.csv` was committed before anything was scored.

**Effect on the questions, the rules and the bars:** none.

## Entry 14 (after the score, December 26, 2026): the codes and the joins reached GitHub one minute after the score

The plan says that the coded answers and the joined spellings are on GitHub before anything is scored. That order failed by about a minute. The commit with both files (`8d87a167`, made at 16:00:27 UTC) was sent at once, and GitHub answered with a server error at 16:00:29 UTC (its request ID: `EA04:121517:1723D00:1AB2E97:6B2FE49C`). The sheet's next line ran all the same, and the scoring program wrote its result at 16:00:30 UTC. The same commit, unchanged, was sent again and reached GitHub at 16:01 UTC.

**What speaks for the order.** The commit carries its own time, three seconds before the result. The joining session reported the sum of its file before the score, and the file in the commit has that sum (`944e49ced4a2ceca6c26b438e36ec3d6fe3f43f17a0ea5c76924852a582f2a6a`). Entry 13, with the count of 80, was committed ten seconds earlier (`9102280e`). The answers had been public at their tag since about 15:37 UTC.

**What it can't show.** A time inside a commit is set by the computer that makes it. For these three seconds a reader has our word and no outside record: GitHub's own record of the two files begins at 16:01 UTC.

**What we change.** In the sheets of later studies the score can't start when the push before it has failed.

**Effect on the verdicts:** none. The score ran once, on the files of that commit.

## Entry 15 (after the score and before the release, December 26, 2026): one column of the site's data file

The file of all brands that the website offers has a column on ties with the corporate group that employs the author. It was built to repeat the registered table, with the names of the companies and the years. The website doesn't name companies of that group, so the site's file now says what kind of tie it is (an agency, or supply, sale or joint work) and points to section 8 of the registration. The table with the names and years, `data/table_v0_80.csv`, is unchanged here and on OSF.

**SHA-256 of the changed program.** It takes the place of its sum in Entry 12.

```
79b28d2edbb03c053a3b4cedd0f75b377e11f1a548f3a03486af53cb830d3905  site:scripts/ranking/build_data.py
```

**Effect on the verdicts, the shares and the marks:** none.

## Entry 16 (after the release, December 28, 2026): one line at the top of the page

**What changes.** The page /brands-ai-names-most/ gets one line under its title, before "What we asked". It says what the result means for a brand:

> Are you first in a list like this? Don’t build a campaign on it yet.

The study's own page gets a line of the same kind above its short summary:

> First place in one list? Don’t build a campaign on it. Somebody else’s questions often change it.

Both lines were written after the result. They go on the site with the release in January 2027. When this entry was made they weren't on the site yet.

**What stays.** The title, the three opening parts, every figure, the lists of brands, the margins, the labels and the limits. The report, the images and the data files are unchanged.

**SHA-256 of the changed file.** It takes the place of its sum in Entry 12.

```
8b749b4dfafb08cfc58a5024fbec739495c0c1c310ac349c6d7adcfeb77fe973  site:boards/MostNamed.dc.html
```

**Effect on the verdicts, the shares and the marks:** none.
