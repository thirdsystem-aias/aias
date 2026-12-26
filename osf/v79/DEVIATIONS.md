# v0.79 (known by people, named by AI): DEVIATIONS

Every change after the lock gets an entry with its date, whether it was made before or after the data it touches, its cause, and its effect on each verdict.

## Entry 0 (ex ante, 2026-12-24)

### Part A. Conflict-of-interest handling

**The statement.** §8 of the registration has one general statement on the author's employer and no list of ties brand by brand (Entry 3).

**Past employer.** Johnson & Johnson Consumer Health and Kenvue, 2018 to 2023. Lactaid's own page is "published by Kenvue Brands LLC" (https://www.lactaid.com/about-us, read December 24, 2026).

**The makers of the models, and the group's companies.** The paragraphs are those of v0.80 and v0.73, with one sentence on what is asked. Their sources: v0.73's `DEVIATIONS.md`, Entry 0, Part A, and v0.75's, Entry 2. Samsung's three money products: v0.78's registration, §7.

### Part B. The drafter's own hostile review

| # | Objection | What was done |
|---|---|---|
| 1 | "AI names famous brands" is known | It is `H_Known`, a check. The main question is what a survey adds to searches |
| 2 | A primary test that can hardly be refuted | True, and printed in §0 and §6. Changed after the review: a floor of 0.30 and a second main test (Entry 1) |
| 3 | `H_Adds` passes for an AI that follows sales or chatter | §7 allows no sentence about fame as a cause |
| 4 | The gate could be tuned after seeing the search numbers | The lock comes before the first request. The gate is read once |
| 5 | Terms could be picked to help | Topic and words fixed now for every brand |
| 6 | A topic that is alive but wrong passes unseen | It would. After the review the third pull checks every topic against plain words (Entry 1) |
| 7 | The price steps are the drafter's opinion | Each has a source or says that it has none, and the test is given with the confirmed ones alone |
| 8 | The drafter has seen these models answer half of the questions | Said in §1. Every result is also given for the nine kinds that those two studies didn't ask about |
| 9 | A brand's regional reach isn't held constant | An AI that passes over regional names passes no test falsely (§6) |

### Part C. Seen before the lock

Survey ratings, page views, price steps and years. The published answers of v0.71 and v0.73 on eight of the kinds, read by the program that codes names, with the counts for each brand. The checks of the 60 price steps and 15 years. No search number and no answer to this study's calls.

### Part D. The reader

It is `score_v0_73.py` at tag `v0.73-prereg-r1` up to its statistics, with this study's names. Three changes: a dot in the middle of a line between two letters reads as a point ("M·A·C"); "The principal choice" in running text names nobody; "5/3" is Fifth Third. After them the reader gives v0.73's published code on all 420 answers of the kinds that both studies ask about, for the brands that both list. On v0.71's 1,296 bank answers every accepted name found by a plain search of the text was also coded, except "Citizens" inside "First Citizens", which is another bank. Of 61 awkward answers that the drafter wrote, the reader was wrong on 2 before the changes and on none after; one more was added with the third change. The reviewer's 43 answers are in Entry 1.

### Part E. Price steps and years

Of 60 steps that rested on knowledge or trade terms, a page confirms 44, partly 5, none 9, and 2 meet a page that says otherwise. All 15 years hold. `prereg/inputs/sources_v0_79.csv` has the page and the words for each. Pages were read through a tool that summarizes them, some in stored copies.

## Entry 1 (ex ante, 2026-12-24): separate review before the lock

**Who and how.** A separate session of Claude (Opus 5.6) that had written none of the kit read revision r1, the code and the run sheet. It rebuilt the statistics and the made-up worlds with its own code, ran 43 answers of its own through the reader, and read the Wikidata page of 170 topics. It is the same model as the writer, so it may share its blind spots. No person took part. No AI had been asked anything and no search number requested. Verdict: go after fixes. The session that wrote the kit made them.

**The main test changed after a review and before any search number or answer.** The reason is power, and no result was known.

| # | Found | Change |
|---|---|---|
| M1 | A few topics that are alive but wrong make `H_Adds` pass falsely for an AI that follows searches only: in 7% of worlds with 5% of topics wrong, 25% with 10%, 70% with 20% (tie 0.6). That two pulls agree doesn't show it | Pull 3 uses plain words. A brand further apart than a third of its question leaves the tests that use searches. The mean of both is used, and their correlation replaces the assumed reliability of 0.90 in the gate. 150 brands before the check, 130 after it |
| M2 | "Can't tell" in 81% to 93% when searches are all that matters. More answers don't help | Second main test `H_Closer`. Floor of 0.30 for `H_Adds`, read in the plain version, and for `H_Cheap`, which is now secondary |
| M3 | A large brand with an empty topic could be ranked last, in 36 of 128 worlds, with all pulls agreeing | Its words are asked beside the largest brand first. A shared brand that reads zero on one side no longer sends what follows below. Tested with the largest brand of each question |
| M4 | "Search counts are enough" could print for an AI that follows neither | Said only when `H_Closer` says searches |
| M5 | A young panel can make old brands pass `H_Old` | In the text and in §6 |
| M6 | No ending if the cap is used up; the commands after a STOP didn't work | STOP: SEARCH NUMBERS INCOMPLETE, with a last day; a full block in the run sheet |
| S1, S2 | Rivals of `H_Cheap`: the kind of place, prestigious names, more searches for dear brands. Many ties in price steps | Two side runs, the text, three rows in §6, §9 |
| S3 | Mars is a bar, a company and a name | Out of the tests on searches and age |
| S4 | Some topics are owners | Named in §4 |
| S5 | 8 names missed in 5 of 43 answers | The clear ones added; the answers are in the tests. "Mars Wrigley" stays a company |
| S6 | The sign-off for v0.67's pull stored a person's name | It takes "author" or "operator" and nothing else |
| S7 | A link above 1 was printed as 1.00 | "1.00 or more" |
| S8 | No row for Courtyard; owners with a mark not named | Row and sentence added |

**Not taken over:** nothing. **Different in detail:** seven brands whose topic is a company or a long name were asked for in words only in r1. Five of them now have a topic too, so that the check works for them. The words for ambiguous names are the drafter's choice, read by the reviewer in the second look (Entry 2).

**Papers in §1.** Both PDFs were opened on December 24, 2026. The figures quoted are in them: 1,176 brands, four sectors, 0.87 and 0.89 (Monaco et al., Table C.2); six models, five categories, search interest the strongest, "little systematic relationship", two of five (Malthouse et al.). "A survey-based measure" was taken out, because the paper says BrandZ salience and doesn't say how it is made.

## Entry 2 (ex ante, 2026-12-24): second look before the lock

The same reviewer read revision r2. His own program for `H_Closer` gave the same figures and labels in 300 of 300 made-up worlds, and the order of the brands didn't depend on the quarter of a point used in the joins. No search number was requested and no AI was asked.

| Found | Change |
|---|---|
| The gate counted files, and a request that failed three times leaves one. It could be read for good with a question missing | Only requests that came back whole count, for the gate and before the next pull. Until the cap or the last day the gate refuses, and then it says STOP: SEARCH NUMBERS INCOMPLETE. Tested |
| Ten plain words also find something else, or hold a hyphen that Google may read as "exclude" | Raymond James, Truist, Prudential, The Hartford, Cincinnati, American Eagle, Sherwin-Williams, Coca-Cola, Oral-B and Chick-fil-A changed. The first three count as ambiguous now. The power and gate tables were run again |
| Words with a second word may find far fewer searches | Said in §4, with two rows in the gate's table |
| STOP: TOO FEW BRANDS printed one count of two | Both are printed |
| "Added little" when the bar is 0.30 | "Added less than 0.30" |
| The revision is r3 and the tag says r1 | Explained in the header |

## Entry 3 (ex ante, 2026-12-24): one general statement in place of lists and marks, and an earlier window

Made before the lock, before any search number and before any call.

**The statement.** The author decided that new studies carry one general statement on his employer and no list of ties brand by brand.

| Removed | What stands there now |
|---|---|
| In §8: the lists of agency work, supply and sale, and the names without a mark | The statement; the stores that sell Samsung products, in a sentence; the past employer |
| `ties_v0_79.csv`, and the column `mark` in `brands_v0_79.csv` | Nothing |
| The marks in the table of results | Nothing |
| **A side run for each test:** without the 33 marked brands | A run without the five brands of a past employer. The runs without each question were there before, stores and home stores included |

No brand, question, search term, gate, bar or verdict rule changed. Side runs never have a say in a verdict.

**The window.** Calls may start on December 26, 2026, 06:00 UTC, where the draft had January 4, 2027. The later date came from the queue of studies. What does hold the calls back is the design: three pulls of search numbers at least 20 hours apart, and a gate that is read before any AI is asked. The 52 weeks of the search numbers ended on December 19 and don't move.

## Entry 4 (ex ante, 2026-12-24): a last read before the lock

Another session of Claude (Opus 5.6), which had written none of the kit, compared the text with the code after Entry 3, ran the tests and the dry run again, and read the vendors' prices on their pages. Two dates in the registration had no time zone. §2.4 now says US Central, and the last day of the gate in §4 says UTC, as in the code. Nothing else changed.

## Entry 5 (ex ante, 2026-12-24): the author's decision and his interests

**December 24, 2026, US Central, before the lock.** The author was given a short description of the study (what it asks, its cost, its dates and what its conflict text says) and was asked for a yes to running it at $24 at most and to that conflict text. At 10:12 he answered for this study and five other requests together: "All these look good". That is recorded as his yes, so the pause at $20 is approved in advance.

At 10:28 he answered a question about interests. Neither he nor his immediate family holds shares, stock awards or a pension in Johnson & Johnson, Kenvue, Kimberly-Clark, a maker of the models or another brand that the program measures, and none of them has a paid role there. His job at Samsung Electronics America is stated in §8.

## Entry 6 (after the lock, before the gate, 2026-12-24): a second scorer, the texts for every outcome, and forms of a name that the reader misses

**When.** Written on December 24, 2026, after pull 1 and before pull 2. The gate hasn't been read and no AI has been asked. The session that wrote this opened no search number. No locked file, question, rule or bar changes.

**A second scorer.** A separate session of Claude (Opus 5.6) wrote a program from the registration's text, the format of the files and the names of the scorer's functions. It hadn't opened the scorer, the gate's code or the reader. It had seen the printed result of a made-up rehearsal. It is the same model that wrote the study, so it may share its blind spots. The program joins the searches, reads the gate, reads the names in the answers and runs the seven tests by itself. On 12 made-up studies it gave the gate's result every time. With its own readings it gave the same seven verdicts in seven of the eight that were scored. In the other, two secondary tests came out otherwise (`H_Cheap` FALSIFIED and `H_Searched` CONFIRMED, both UNDETERMINED in the locked scorer). The text leaves these places open:

| Place in the text | Second scorer, own reading | Locked scorer |
|---|---|---|
| The interval that "leaves out one brand at a time" | 1.96 standard errors; a question's mean stays when one of its brands leaves | the t value; the mean moves. These intervals are wider |
| The place of a brand "from 0 to 1" | (rank - 1) / (n - 1) | (rank - 1/2) / n |
| "A question where some model gives under 80%" | over four wordings | over the three wordings of the naming rate |
| "The first five or ten different names" | a repeated name outside the list counts once | it counts each time |

The locked scorer decides. With its four readings the second scorer gives the same figures to 0.001. The first version was then corrected: it stopped with an error when a question had no answers left, and it misread names in some of the kit's 105 awkward answers. It now reads 104 of them right, and gives the published codes on 300 answers of v0.73. It runs on the gate and on the result before any text is written. If a verdict differs, everything stops, and the next entry says why. If its own readings give another verdict, the paper says so.

**One registered sentence is left out in one case.** If an AI gives under 90% of its answers, every test is UNDETERMINED. The locked program could then still add that a link "runs the other way". The report, the page and the paper leave that sentence out in this case, because with so few answers no test is read. The file `outcome_v0_79.md` stays as the program writes it.

**The texts.** The report, the study page and the paper were written for every outcome: the four stops of the gate, a study that is never run, too few answers from an AI, and the nine pairs of the two main tests with each result of the others. A program picks them by the labels and fills in the figures. The files will be published with the paper. Their SHA-256 checksums:

| File | SHA-256 |
|---|---|
| `papers/v0_79/checks/second_scorer_as_first_written.py` | `3b0bcb9522ba5194ee160ccdfe0c1a46b3c96849de510a871bfb0f146ac505fd` |
| `papers/v0_79/checks/second_scorer_v0_79.py` | `ff8fed1b3e692dac2c41a8f8d0205a1863edb8f1e412967ad0dede3c04fd7d6b` |
| `papers/v0_79/values_v0_79.py` | `c0af3a43087004635569816172c41b4dacb22c000f0bf766e63d6771784ea771` |
| `papers/v0_79/readout_v0_79.py` | `406c00dcb90ca1b05471c93bd3c29fbd6411aba51b016f63d1fa01c839024c47` |
| `papers/v0_79/paper_texts_v0_79.py` | `bea6c19bafad4fa811282405c026511e89cd140281373de746e7129173f87a43` |
| `papers/v0_79/fill_v0_79.py` | `110c6a643ca56c4be437a8b0572e45d4d3de6306102291f177bd9258687342f3` |
| `reports/build_brief_v0_79.py` | `6e8620a5de5142e39ad2755d5a0b23ad78649189c7dc617425cc3b7937c67505` |

**Forms of a name that the reader misses.** Another session of Claude (Opus 5.6) tested a copy of the locked reader with made-up answers. It doesn't recognize most names with a possessive 's: "Kroger's" counts as a name outside the list. Names that count only when nothing follows them (Gap, Marriott and others) are also missed if a long or short dash follows without a space. A name written as a link or wholly in brackets is dropped, and a raised footnote number hides the name before it.

The questions ask for names only, one per line, so these forms should be rare. How rare isn't known, because no AI has been asked. This study has no step that joins spellings, so a missed name stays missed. In made-up answers with 30% of the names in such forms, no label changed. The locked reader, its codes and the registered labels stand. After the result, `sensitivity/side_reading.py` (SHA-256 `bfc34566c2b37ab0f0e89cbf83421d005e9234eccab0fbeb206aacb5cb383ef4`) rewrites only these forms, reads all answers again with the same reader, counts the answers whose brands change, by model, and runs the tests on both readings. The paper prints the count whatever it is, zero included, and if a label would change, the paper, the report and the site say so. Two small programs written the same evening add this sentence to the texts: `papers/v0_79/side_sentence.py` (SHA-256 `ac210627f199e06c6241a6ce4e2c2f8cc3e4cc8b6fd582121e626524280d9ccb`) and `papers/v0_79/fill_with_side_v0_79.py` (SHA-256 `ffcc4fce4f98892cbc5eec0d441343ed1ae7b08a2ea7b3f1c64ea2ac9aee5171`). The files in the table above don't change. The script's output is published with it.

**Effect on the questions, rules, scorer and verdicts:** none. One sentence of the texts is left out in the case named above. No verdict exists.

## Entry 7 (after the lock and before the gate, 2026-12-25): two corrections in the texts of the report and the page

**When.** This entry was made at 18:15 US Central on December 25, 2026, before the gate was read and before any AI was asked. No question, rule, bar, code or label changes, and no registered sentence.

Another session of Claude (Opus 5.6), which had written none of these texts, read them for every outcome on made-up results.

1. *Advice that contradicted itself.* If naming goes closer with the survey and the survey's extra link isn't confirmed, the report told a brand manager to use a survey and, in the next paragraph, not to buy one. It now says: set a survey beside your search numbers if you already have one, and don't buy one for this alone. The report has one piece of advice, under "One thing to do".
2. *Voice.* The study page says "we", as the report does.

After a falsified first test the advice no longer adds that a smaller extra link may exist, because the link can also run the other way. The registered sentence, which says it, stays in the report.

**SHA-256 of the files.** Only `readout_v0_79.py` and the tests differ from the files of Entry 6.

```
c0af3a43087004635569816172c41b4dacb22c000f0bf766e63d6771784ea771  papers/v0_79/values_v0_79.py
2a840b7042ea1ecb4e7230ff56faad4339f193005124a46142149805ec99b84d  papers/v0_79/readout_v0_79.py
bea6c19bafad4fa811282405c026511e89cd140281373de746e7129173f87a43  papers/v0_79/paper_texts_v0_79.py
110c6a643ca56c4be437a8b0572e45d4d3de6306102291f177bd9258687342f3  papers/v0_79/fill_v0_79.py
ffcc4fce4f98892cbc5eec0d441343ed1ae7b08a2ea7b3f1c64ea2ac9aee5171  papers/v0_79/fill_with_side_v0_79.py
ac210627f199e06c6241a6ce4e2c2f8cc3e4cc8b6fd582121e626524280d9ccb  papers/v0_79/side_sentence.py
cb84bbb6c54041a393470b8d208d6fc35072af2813526472c8dca44740e236eb  papers/v0_79/test_fill_v0_79.py
6e8620a5de5142e39ad2755d5a0b23ad78649189c7dc617425cc3b7937c67505  reports/build_brief_v0_79.py
eee231338f63fcda814c967b78eba2987ca91eb2c3ad79ae5645387af2e0e91f  scripts/build_paper_v0_79.py
```

**Effect on the questions, rules, scorer and verdicts:** none. No verdict exists.
