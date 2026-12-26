# v1.44 (the bridge on other questions): DEVIATIONS

Every change after the lock gets an entry with its date, whether it was made before or after the data it touches, its cause, and its effect on each verdict.

## Entry 0 (ex ante, 2026-12-23)

### Part A. Conflict-of-interest handling

No brand is added or chosen. The brands are v0.75's: the registries of v0.20, v0.21 and v0.23, and two industries of v0.44. Headphones and cars are out, as in v0.75. §8 of the pre-registration has one general statement on the author's employer, the ties that are closer to this study, and the paragraph on the makers of the models. No brand carries a mark (Entry 1e).

### Part B. The drafter's own hostile review

| # | Objection | What was done |
|---|---|---|
| 1 | The answer is half known. Splitting the six in two already shows that jumps depend on the question | Printed in §1 with the verdicts to expect. New are the other kind of question, the size, and the rule |
| 2 | If the newest models simply name famous brands more, jumps agree across questions and no brand has one of its own | A cubic curve in the older rate is taken out on both sides. In 1,200 made-up worlds of this kind the primary test never confirmed |
| 3 | One vendor or one category can carry the figure | Each is left out in turn. The bar went from v1.39's 0.30 to 0.50 after made-up worlds showed what 0.30 lets through |
| 4 | `H_Bridge_24` passes in worlds where only fame moves brands | True, and said in §4.2. It answers whether a jump repeats, whatever its cause |
| 5 | The newest side could have come from v0.75 for free | Weighed in §2.3. Same day costs more and closes the objection. The cheaper route is looked at afterwards |
| 6 | The older models are asked about two industries that no test uses | It costs 35 cents and can't be done later. Said in §2.2 |
| 7 | A script could read v0.75's answers by accident | The builder refuses that path. `--later` refuses until both studies have verdicts. A test checks that no other script names the folder |
| 8 | A result could hang on a seed | Verdicts use no random number. The two seeds choose the questions and their order, before any answer |
| 9 | Intervals are too wide, so UNDETERMINED is likely when the truth is in the middle | Seen by the drafter and left as it was. The separate review found the cause and put it right (Entry 1) |
| 10 | A jump on six questions is noisy, so "size" is below 1 by construction | Printed in §7, and the size isn't read as shrinkage |
| 11 | The reader of v0.75 was called free of losses | Not quite. On v0.68's answers it missed "Nars" three times and "rhode" twice. Fixed here. v0.75 is locked and keeps its list |
| 12 | The author gains from the result | From any of them, and §8 says how |

### Part C. Where outside figures were read

| Figure | File, at tag or commit |
|---|---|
| 0.91 (0.85 to 0.95) | `osf/methodology/v1_39/data/v139_verdicts.json`, branch `v1.39` |
| Bars 0.50, 0.30, 20%, 10% | v1.39 pre-registration, sections 5.1 and 5.3 |
| Bars 0.70, 0.50; 0.49 in premium spirits; planned tokens of the newest models | v0.75 pre-registration, tag `v0.75-prereg-r1`, sections 4, 1 and 10 |
| Jumps on the six questions | `osf/v68/data/v68_raw.jsonl`, tag `v0.68-acquisition-locked`, read again with this study's reader |
| End dates and prices | The vendors' live pages, 2026-12-24, 03:05 to 03:27 UTC, and Google's end dates again at 03:40 UTC; addresses in §2.5 and in `budget_v1_44.py` |

### Part D. Contingencies declared before any call

Logged here before scoring if used: a stand-in taking a seat; an empty seat; a stopped model; the pause at $20; the stop at $24; a question or category that left the tests; answers cut at the limit; an accepted name found missing after coding, which is reported and never added.

### Part E. One slip of the drafter

On December 23, 2026 the drafter ran the script that sends the questions once, with its run flag, to see it refuse. It refused, because its window wasn't open, and nothing was sent. No answer exists. It hasn't been started since, and it isn't to be started before the steps of `LOCK_STEPS.md`.

## Entry 1 (ex ante, 2026-12-23): separate review before the lock

**Who.** Another session of Claude Opus 5.6, the same model as the drafter, so it may share its blind spots. It wrote code of its own from the text, got the drafter's 13 rows again within chance, and read the reader, the code, the declarations and the dates. No person took part and no model was asked anything. Verdict: go after fixes. The drafter's session made the changes, before the lock.

| # | Found | Changed |
|---|---|---|
| 1 | The intervals counted the noise of one brand on one question twice. In the study's own worlds the primary and the third test held the long-run mean in 97% to 100% | Two-way correction in `stats_v1_44.py`. Now 92% to 98%. FALSIFIED can be reached: 42%, where it was 11%, if no brand has a jump of its own. The third test is CONFIRMED in 37% of archive-like worlds, where it was 18%. The bridge's interval stays |
| 2 | A low result couldn't be told from the date | The six are asked again on the day (older models 3 times, newest 2). FALSIFIED also needs 0.70 between December's and January's jumps on the six. Paid for by asking the newest models the 24 once |
| 3 | The curve covers only the fame that the older rate shows. Outside fame and price pass | §6.1 prints the five worlds. §5 words CONFIRMED as "jumps repeat". A note marks the case in which only the curve fails |
| 4 | A second try needed a change to a locked script, and would have started the money at zero | No second try |
| 5 | §8 missed two ties, a pointer to sources, and called a changed paragraph approved | The four edits, with the sentences taken from the locked records of v1.39 and v0.75 |
| 6 | "Can't be done after January 14" was too strong | "For this change of models" |
| 7 | The middle has no verdict | §6.3 |
| 8 | Size is about 0.64 even when everything is shared | Said beside the rule in §4.1 |
| 9 | A stop for money could empty a seat | Five blocks in a new order. A seat counts on the older models' first two repeats. A test stops a made-up run past the limit and finds the first three blocks complete |
| 10 | The pause comes in the middle | The author can give his word for $24 in advance |
| 11 | The run sheet lacked keys, sleep and what to do at a stop | Added |
| 12 | The third test is of little use to whoever has asked the new questions | Said in §5 |

**Differences from what the review proposed.** It had hotels and car insurance last, with three repeats. They come third, because nobody can ask them later, and a third repeat of the 24 can be missed. They're asked once: priced with v0.68's recorded lengths, the review's version reaches $24.46 if every answer is as long as v0.68's 90th percentile, and the stop stays at $24. This version reaches $23.46.

**Checked again with the study's own scripts after the changes:** the power table, now with 29 worlds; the whole made-up run from text to verdicts; the pause, the stop and the resume; the high case.

## Entry 1b (ex ante, 2026-12-23): withdrawn

It added a mark for one brand's agency tie. Entry 1e took its place. The first text is in the git history of this file.

## Entry 1c (ex ante, 2026-12-23): second look at the changes

Another session of Claude Opus 5.6, which had made neither the study nor the changes, checked all six points with code of its own. The primary interval agrees to ten decimals and the bridge's exactly. All six passed. It started no script that sends questions.

| Found | Changed, before the lock |
|---|---|
| The run sheet forbade starting the sending script and asked for its dry run | Only its run flag is forbidden before its turn |
| In the third test, two equal jumps differed by about 0.00000000000000001 in the computer, and got a sign at random. The interval's ends moved by up to 0.002 in the archive-like world and 0.02 under pure noise | Differences are rounded at the twelfth decimal, with a test. The power table was run again |
| "A stop for money cuts repeats only" has a limit | Said in §2.4 |
| The check for keys in the raw file had no command | Added to `LOCK_STEPS.md` |
| A test read a branch, which can be deleted | It reads the commit |

## Entry 1d (ex ante, 2026-12-23): withdrawn

It compared the brands with a table of ties. Entry 1e took its place. The first text is in the git history of this file.

## Entry 1e (ex ante, 2026-12-24): one general statement in place of lists and marks, and an earlier window

Made before the lock and before any call. No answer to this study exists.

**The statement.** The author decided that new studies carry one general statement on his employer and no list of ties brand by brand.

| Removed | What stands there now |
|---|---|
| In §8: v0.68's locked paragraph, the category paragraphs and the sentences on single brands | The statement, and the ties that touch the subject or an industry of the study |
| The two columns of ties in `brands_v1_44.csv` | Nothing. The rows, names and order are v0.75's |
| The mark and the note beside a brand in the table of results | Nothing |
| **A robustness run:** the three figures without the eleven marked brands | Nothing. It rested on the marks. The runs without each category, without each vendor and without the ten largest jumps stay |

No question, brand, test, bar or verdict rule changed. The removed run never had a say in a verdict.

**The window.** Calls may start on December 25, 2026, 00:00 US Central, where the draft had December 28. No scientific reason held the study back. An earlier day is better: less time passes since December 23, when the six were asked before. The last day, January 10, 2027, stays. §2.3 now says that v0.75's answers would be only days older. That weakens the case for asking the newest models again. What stays of it: both sides under the same conditions, and the six on the same day. The made-up worlds with a date effect (§6.2) are unchanged.

## Entry 1f (ex ante, 2026-12-24): a last read before the lock

Another session of Claude Opus 5.6, which had written none of the study, compared the text with the code after Entry 1e, ran the tests and the dry run again, and read the vendors' prices and end dates on their pages. Prices and dates stand. No question, model, brand, test, bar or limit changed.

| Found | Changed, before the lock |
|---|---|
| The text calls GPT-6 Astra "newest", and OpenAI has released two later versions (its API changelog: November 17 and December 11, 2026) | §9 says what "newest" means, as v0.68's registration did. The model stays, because the jumps on the six were measured with it |
| §10 spoke of a dollar under $25, and the limit is $24 | The seven neutral prompts cost a few cents and aren't in the count of $24. §10 says so |
| The run sheet had v0.80 starting on the evening of December 26 | It is planned from 00:05 that day |

## Entry 2: the author's decision

**December 24, 2026, 10:12 US Central, before the lock.** The author was given a short description of the study (what it asks, its cost, its dates and what its conflict text says) and was asked for a yes to running it at $24 at most and to that conflict text. He answered for this study and five other requests together: "All these look good". That is recorded as his yes to three things: the study runs now; it may spend up to $24, so the pause at $20 is approved in advance; and §8 stands as it is.

**The lock** is on December 24, 2026, before any answer of v0.75 is coded or scored. On that day the end dates of GPT-4o and GPT-4o mini were read again (January 14, 2027). OpenAI's price page no longer lists GPT-6 Astra, GPT-4o or GPT-4o mini, so their prices rest on the model pages read between December 18 and 20. The limit of $24 holds in any case.

## Entry 3 (after the lock, before coding and scoring, 2026-12-24): a second scorer, and four details that the text leaves open

Written on December 24, 2026, before the first call. No test, bar, question or script changes, and the locked scorer decides every label.

**A second scorer.** Another session of Claude (Opus 5.6) wrote one from the registration's text, before it had read the locked scorer's maths (`sensitivity/SECOND_SCORER.md`). It is the same model that wrote the study, so it may share its blind spots, and no person checked it. Its first version differed in four details that the text doesn't settle. The locked script is part of the registration and settles them:

| Section | Detail | As locked | The first version |
|---|---|---|---|
| 3 | How t and e are "added up over the three categories" | Weighted by the number of brands less one | Plain sum |
| 4 | Scale of the bridge's interval | Fisher's, as for the correlation | The reliability's own |
| 4 | "Each brand is left out in turn" | Within its category, and the three parts are added | Over all brands at once |
| 4.1 | December's six against the six on the day, when one of the six is missing on the day | All six of December are kept | The same questions on both sides |

**Effect on made-up answers.** In 725 made-up draws (25 in each of the 29 worlds of section 6) the first version gave another label on `H_Same_Jump` in 1, on `H_Bridge_24` in 57 and on `H_Old_Bridge_Helps` in 5. With the four details as locked, both scorers give the same figures in all 725. No question is missing in these draws, so the counts say nothing about the fourth detail. The labels of the first version on the real answers will be reported beside the registered ones.

**The curve check.** On the jumps of December 23, a cubic curve in the older rate explains only 7% to 8% of the variance between brands. So on the six questions taking the curve out changes little, and passing this check will say little about fame. The registration's §6.1 already says that fame of other kinds, and price, pass the primary test. The rule stays as it is. The share is printed in the paper as a figure worked out after the lock.

**The texts.** The paper, the report and the site page were written for every registered outcome on December 24, 2026, before the first call. A program picks the sentences and fills in the numbers. `sensitivity/text_versions_v1_44.sha256` holds the checksums of the files that make them. The files themselves will be published with the paper.

**Effect on each verdict:** none. There is no result yet.

## Entry 4 (after the result, 2026-12-25): the texts, the later look, and figures worked out after the result

No verdict, bar, test or registered figure changes. The result was public (commit `91158d63`) before any of this was made.

**An independent recount.** A separate session of Claude (Opus 5.6) worked the main figures out again from the codes with code of its own. It got the same values: 0.35 for `H_Same_Jump`, 0.76 for `H_Bridge_24`, −50% for `H_Old_Bridge_Helps`, 0.94 for the six questions in December against the same six on the day, and 23, 14 and 5 for the brands that moved ten points or more. It didn't rebuild the registered intervals. The second scorer had already done that.

**The later look (section 4.4), without a verdict.** v0.75 was scored on December 25, 2026, so `--later` ran with its answers (`data/v144_later.json`). The jumps agree with the same-day ones at 0.97 and differ by 1.7 points on average. Both sets of jumps use the same answers of the older models, which raises the agreement. v0.75's answers came in the day and a half before this study's.

**Worked out after the result** (`sensitivity/after_result_v1_44.py`), and marked so in the texts:

| Figure | Value |
|---|---|
| Of the 23 brands that moved ten points or more on the six: the other way on the 24; never named there | 5; 4 |
| Of the 16 of these that rose: rose on the 24; by ten points or more | 8; 1 |
| Of the 7 that fell: fell on the 24; by ten points or more | 6; 4 |
| Average size of a jump on the 24, in points: skincare; makeup; premium spirits | 6.1; 3.1; 8.4 |
| Older and newest models order the brands alike, rank correlation within category: on the six; on the 24; on the 24 over the 61 brands named there | 0.77; 0.83; 0.77 |

**The texts.** The sentences written before the first call were kept, with the edits that `sensitivity/text_changes_v1_44.md` lists, old beside new, with the reason. `sensitivity/text_versions_r2_v1_44.sha256` holds the new checksums. The conflict statement of the report and the site page now says that some of the brands that companies of the group work with are in this study, where the locked text says that some may be. The first drafts of the registration had marked eleven of them (Entry 1e).

**A review of the texts.** Another session of Claude (Opus 5.6), which had written none of them, worked out the three registered intervals from the codes with code of its own and got the same ends to four decimals. It read the raw answers again with the locked reader: 1,596 rows, none different. Its text changes are in the second part of `text_changes_v1_44.md`.

**The figures without the eleven brands.** The drafts of the registration planned them, and Entry 1e took them out before the lock. They are given now (`sensitivity/without_marked_v1_44.py`), after the result and without a verdict, because a reader of the drafts would ask: 0.31 (95% interval −0.01 to 0.57), 0.77 (0.61 to 0.87) and −51% (−121% to 19.6%), over 61 brands. By the registered rules each would get the label it has with all 72. The lower end of the first interval is then below zero.

**A note on the results file.** `data/v144_verdicts.json` has the word NaN in one place: the comparison of the six on the day with December's, for the run with GPT-4o mini, which the scorer does not work out. Strict readers of JSON stop there. The file stays as the scorer wrote it.

**What it means for jumps already published.** By section 5, a bridge is used for its own questions only. Every jump that the program has published was measured on its six questions a category, and this study doesn't show that it holds for others. No verdict of an earlier study changes.

## Entry 5 (after the result, December 25, 2026): a report in plainer words

TS-BR-v1.44-r2 is a report in plainer words. It is now the report on the study's page. Another session of the same AI model wrote it after the result, and a second one worked out its figures again from the public files. No person checked the figures. The earlier version stays available.

SHA-256 of the PDF: `e9b64dbb0bc2307ed3326c05e5d6c47cddfe8ec4b0f0e0f54406cfdca8d0bb35`

**Effect on the questions, the rules, the registered figures and the verdicts:** none.
