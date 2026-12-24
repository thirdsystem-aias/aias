# v1.44 (the bridge on other questions): DEVIATIONS

Every change after the lock gets an entry with its date, whether it was made before or after the data it touches, its cause, and its effect on each verdict.

## Entry 0 (ex ante, 2026-12-23)

### Part A. Conflict-of-interest handling

No brand is added or chosen. The brands are v0.75's: the registries of v0.20, v0.21 and v0.23, and two industries of v0.44. Headphones and cars are out, as in v0.75. §8 of the pre-registration holds v0.68's locked paragraph word for word, the category paragraphs of the statement of December 23, 2026, and the paragraph on the makers of the models. Eleven brands of the three tested categories have a declared tie, past or present. They stay in, are marked in the table, and the three figures are repeated without them.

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

## Entry 1b (ex ante, 2026-12-23): Cetaphil gets the mark

A check made for v0.75 by another session found an agency tie that the program's earlier lists leave out. Cheil Worldwide is a company in which Samsung Electronics holds shares.

| Fact | Public source, read on December 23, 2026 by that session |
|---|---|
| Barbarian, owned by Cheil Worldwide, was named Cetaphil's global digital agency | LBB, November 18, 2020, https://lbbonline.com/news/barbarian-wins-global-cetaphil-digital-business ; MediaPost, November 23, 2020, https://www.mediapost.com/publications/article/358023/cetaphil-taps-barbarian-as-global-digital-agency.html |
| Barbarian's parent was Cheil Worldwide before that date | MediaPost, March 13, 2018, https://www.mediapost.com/publications/article/315929/barbarian-wins-aor-duties-for-loreals-essie.html |
| Galderma, Cetaphil's owner, is listed as a client of McKinney, also part of Cheil, from 2025 to "Current" | One agency directory, https://www.agencycompile.com/agencies/mckinney/clients . It doesn't say for which product |

When Barbarian's work ended wasn't found. **Changed, before the lock and before any answer:** the sentence in §8, the mark in the table and in `brands_v1_44.csv`, and the three figures without marked brands, which now leave out Cetaphil too. No question, brand, test, bar or rule changed.

## Entry 1c (ex ante, 2026-12-23): second look at the changes

Another session of Claude Opus 5.6, which had made neither the study nor the changes, checked all six points with code of its own. The primary interval agrees to ten decimals and the bridge's exactly. All six passed. It started no script that sends questions.

| Found | Changed, before the lock |
|---|---|
| The run sheet forbade starting the sending script and asked for its dry run | Only its run flag is forbidden before its turn |
| In the third test, two equal jumps differed by about 0.00000000000000001 in the computer, and got a sign at random. The interval's ends moved by up to 0.002 in the archive-like world and 0.02 under pure noise | Differences are rounded at the twelfth decimal, with a test. The power table was run again |
| "A stop for money cuts repeats only" has a limit | Said in §2.4 |
| The check for keys in the raw file had no command | Added to `LOCK_STEPS.md` |
| A test read a branch, which can be deleted | It reads the commit |

## Entry 1d (ex ante, 2026-12-23): the lists compared with one table of ties

The program now has one table of ties for all studies, checked by a second session. All 115 brands of `brands_v1_44.csv` were run against it.

| Brand | Found | Source | In this study |
|---|---|---|---|
| L'Oréal Paris | Cheil India got the shopper marketing of one hair color line, Casting Crème Gloss, April 2013. End not found | https://www.afaqs.com/news/advertising/37334_cheil-india-wins-disney-and-loreal-paris-shopper-marketing-mandate ; https://www.campaignindia.in/article/cheil-to-handle-shopper-marketing-and-digital-campaigns-for-disney-loreal/418532 | Agency mark in the brand file, sentence in §8. It was already marked for the joint company of 2022 to 2025, so the figures without marked brands leave out the same eleven brands as before |
| CoverGirl | Try-on feature in Samsung's Galaxy S9 and S9+, March 2018 | https://drugstorenews.com/beauty/covergirl-samsung-galaxy-modiface-makeup | Sentence in §8, no mark |
| Johnnie Walker | Campaigns by Iris in 2010 and, at the latest, September 2014. Cheil bought its first stake in Iris in November 2014 | Campaign Asia, September 9, 2010; Ads of the World, September 2014; MediaPost, November 25, 2014 | Sentence in §8, no mark |
| La Prairie, Chantecaille; Woodford Reserve; Hennessy | Agency work for another brand of the same owner (Eucerin; Jack Daniel's), or for the company that sells the brand in China (2013 and 2014) | Named in the table of ties | Listed here, no mark |
| Hilton, Marriott, IHG | Supply: screens or a smart-room project, 2017 to 2026 | As in v0.75 §8 | Already declared and marked in the brand file. In no test |

The other marks were found in place. A brand that isn't in the table of ties may still have one. The table of brands now says beside each mark what stands behind it and when. No question, brand, test, bar or rule changed.

## Entry 2: the author's decision

Not given yet. The lock waits for it. It has to cover five things: running the study; the sentences added in Entries 1b and 1d; spend up to $24, with the pause at $20 approved in advance or not; the sentences of the paragraph on the makers of the models that were changed after he approved it for v0.75; and the date of the lock.
