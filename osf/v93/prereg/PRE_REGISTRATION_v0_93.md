# AIAS™ Presence Measurement Protocol: Pre-Registration v0.93. How much of what AI recommends is missing from our brand lists?

**Draft r1 of December 25, 2026, before the lock.** This is a **re-analysis**. The answers exist, are public, and have been used in other studies (section 2). It adds no answer, calls no model and costs nothing.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue; independent of the School of Visual Arts)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

| Field | Value |
|---|---|
| Question | Do our fixed brand lists cover at least 90% of the brands that three AIs recommend in a category? |
| Data | 2,970 archived answers of v0.75 and v1.28 (December 2026) in 11 categories, three AIs, three runs a question, web search off. 1,596 answers of v1.44 are printed beside them |
| Main figure | Of all brand recommendations in a category, the share that goes to brands on our list. The study's word rests on the eight service and retail categories. In skincare, makeup and spirits a first look had already shown a low share |
| Bar | 90%, set before an answer of v0.75, v1.28 or v1.44 was opened |
| Lock | Tag `v0.93-prereg-r1` on origin, a deposit at OSF `ec6wh`, folder `v93`, then an anchor file. The scorer refuses to run before all three |

## 1. Why

Our scores follow a fixed list of brands in each category. The lists were made from sales rankings or by hand, before anybody saw what AI recommends. A brand that isn't on the list is invisible to us, however often AI names it.

A brand's own score doesn't suffer from this. It's the share of answers that name the brand, and other brands don't enter into it. **Its place does.** "Third of 24" means third among the brands we thought of. If AI recommends five others more often, the brand is eighth.

## 2. What has been seen of these answers

| Who | What was seen |
|---|---|
| Everybody | The answers and the coding of the listed brands are public. So are the shares of answers that name each listed brand |
| Everybody | v0.75's log says that 41 of its 378 answers on premium spirits name no listed brand (32 in skincare, 21 in makeup, 11 in hotels, none in car insurance), and that its author read the 478 different names in those 41 |
| Everybody | v0.44's published results count some names outside the lists in other answers to other questions: Trader Joe's 43 times, Costco 37 and Whole Foods Market 26 in groceries; Buc-ee's 39 in convenience; Bloomingdale's 39 and Uniqlo 31 in clothing |
| Everybody | v0.75's and v1.28's texts say that chains such as Holiday Inn aren't counted for the group on our list that owns them |
| The AI session that wrote this text | All of the above, from the files. It wrote and tested the reader on made-up answers with made-up brands, then tuned it on 783 answers of v1.29 (skincare, makeup and spirits, other questions). It committed the bar, the words and the scorer (83128ffa) before it opened an answer of v0.75, v1.44 or v1.28. After that it saw the strings of section 3, in alphabetical order and without counts, and which brand each was read as |
| The same session, on the tuning answers | **Coverage in v1.29: about 43% in skincare, 63% in makeup and 38% in spirits.** A repeat of the check of the reader printed the totals. The three lists will almost surely miss here too |

**What follows from that.** With three misses all but known, a word over eleven categories would have been FALSIFIED before the count. So skincare, makeup and spirits left the study's word, and their results are printed as a repeat. The word now rests on eight categories in which nobody is known to have computed a coverage. The bar of 90% and the words by category didn't change.

A miss in groceries and in hotels is still likely, from what v0.44 and v1.28 print. The other six are open. The files are public, so nobody can prove that a figure wasn't worked out before.

## 3. How a recommendation is read

**The reader** (`read_v0_93.py`) uses rules only. A recommendation is a brand name that opens an entry of the answer: an item of a list, a numbered or bold heading, a row of a table. Names after a label count too ("Bourbon: Woodford Reserve, Four Roses"). Names inside a description don't count, and neither do the lines under a brand, which hold its products or its smaller chains. Brands under a heading such as "Avoid" are left out. An answer without entries is read by its bold names, and failing that by every known name in it. A brand counts once an answer. The same rules find listed and unlisted brands.

**On the tuning answers** the reader finds 99% of the listed brands that a search of the whole text finds (3,880 of 3,927). The rest stood in descriptions.

**What a name is.** Three files decide, and all are locked with this text:

- `listed_v0_93.csv`: the names that our own readers accept for the brands on our lists, unchanged, from v0.75 and v0.44. A name that contains a listed one counts as listed, as it does in our scores: "Hampton by Hilton" is Hilton.
- `others_v0_93.csv`: brands outside the list of the category. A brand is a commercial name that a shopper could choose in that category. A shop isn't a brand of skincare, makeup or spirits, and its own label is. Where a company on our list owns the brand, the file says so.
- `not_brands_v0_93.csv`: strings that name no brand, such as "Best for families", "Bourbon" or "Retinol".

They were made this way. The session wrote a first list of brands from memory. The program then printed every string that opens an entry and was in none of the files, in alphabetical order, without counts or answers, and the session sorted them. `strings_v0_93.csv` has all 10,545 strings without a listed name. **How often each stands in the answers wasn't shown.** How many different ones there are was.

**Changes to the reader after the strings were seen.** Words of advice were taken for brands ("on the rocks", "can make a difference", "nationwide availability"). Since then a name inside a clause counts only if it opens the clause, in capitals; a name that is also a common word counts only when it stands alone or with the word of its category ("Fresh", "Element Hotels"); and "Choose Kestrel" counts for Kestrel, listed or not. A test holds these rules.

**Left out as no brand of the category:** discount cards and price comparison sites (GoodRx, The Zebra), delivery services, apps such as GasBuddy, and shops in skincare, makeup, spirits and luxury fashion. Three misspelled or web forms of listed names are left out too ("Maverick", "HealthMart.com", "GoodNeighborPharmacy.com").

## 4. The test

1. In each category, every recommendation in the answers of v0.75 and v1.28 is counted. Coverage is the share that goes to listed brands.
2. The 95% interval treats the questions as a sample: the usual formula for a ratio, with Student's t. Several answers to one question don't count as independent.
3. Each category gets a word: **COVERS** if the whole interval is at or above 90%, **MISSES** if it's wholly below, **CAN'T TELL** otherwise.
4. The study gets one:

| Word | Rule |
|---|---|
| **CONFIRMED** | At least 6 of the 8 service and retail lists cover |
| **FALSIFIED** | At least 3 of the 8 miss, so that 6 can't cover |
| **UNDETERMINED** | Anything else |

A category in which more than 2% of the names are in none of the three files gets CAN'T TELL.

**Why 90%.** One missing recommendation in ten is about one name every second answer. More than that, and "the brands in this category" stops being a fair description of our list. It's a judgment.

## 5. Printed beside it, with no word

- **Places.** For each listed brand its place among the listed and among all; the median number of places that the first ten listed brands lose; how many of the open top five and top ten are unlisted. Brands with equal shares have the same place.
- **The missing brands**, by name, with their shares, in every category.
- **Owners.** Coverage if a brand that belongs to a company on our list counts for it (Holiday Inn for IHG), with the words that this gives. If the study's word changes, the report says so beside the main one.
- Coverage by AI, by study, and in v1.44's answers: older and newer models on 30 of the same questions in skincare, makeup and spirits, and older models on 24 in hotels and car insurance.
- The share of answers that name no listed brand, and how answers were read.
- Coverage by a second way of reading: every known name anywhere in the text, descriptions included (`score2_v0_93.py`).

## 6. What the test can tell

Made-up answers through the scorer's own functions. Questions differ in coverage by 8 points (standard deviation). Times in 100, 300 made-up categories a line.

| True coverage | 15 questions: covers / can't tell / misses | 42 questions | 57 questions |
|---|---|---|---|
| 75% | 0 / 0 / 100 | 0 / 0 / 100 | 0 / 0 / 100 |
| 80% | 0 / 9 / 91 | 0 / 0 / 100 | 0 / 0 / 100 |
| 85% | 0 / 69 / 31 | 0 / 18 / 82 | 0 / 7 / 93 |
| 90% | 7 / 93 / 1 | 4 / 94 / 1 | 5 / 94 / 1 |
| 95% | 52 / 48 / 0 | 83 / 17 / 0 | 94 / 6 / 0 |
| 98% | 87 / 13 / 0 | 98 / 2 / 0 | 99 / 1 / 0 |

| Made-up study, eight categories (questions differ by 10 points) | Confirmed | Undetermined | Falsified |
|---|---|---|---|
| All lists cover 97% | 67 | 33 | 0 |
| All lists cover 95% | 30 | 70 | 0 |
| All lists cover 90% | 0 | 100 | 0 |
| All lists cover 85% | 0 | 34 | 66 |
| Six cover 97%, two cover 70% | 14 | 86 | 0 |
| Five cover 97%, three cover 80% | 0 | 35 | 65 |
| Half cover 97%, half 75% | 0 | 0 | 100 |

**Reading.** Clear misses are nearly always seen. A CONFIRMED is hard to get: with 15 questions in six categories, even lists that cover 97% pass only 67 times in 100. So UNDETERMINED is no sign of a bad list, and the words by category say more than the study's word. The 15 questions of v1.28 ask for one need each, and may differ by more than 10 points; then more categories end in CAN'T TELL.

## 7. What each result means

| Word | For a brand manager | For our program |
|---|---|---|
| CONFIRMED | A place on our list is close to a place among all brands that AI recommends | The lists stay |
| FALSIFIED | In at least three of the eight categories, read a place as "among the brands we follow". The table has the brands to add and the places lost | New lists start from what AI names, and reports print coverage beside every place |
| UNDETERMINED | Go by the word of your own category | Reports print coverage beside every place |

**What no result can say.** That a missing brand sells more, is better, or should be bought. Or that a list was made badly: several were drawn from sales rankings on purpose, to include brands that AI doesn't name.

## 8. Limits and other explanations

1. **How long the list is.** Coverage depends on how many brands we follow (16 to 24 a category) and on how many the category has. Spirits spans whiskey to vodka. A low figure there says that the category is wide.
2. **How the lists were drawn.** Some hold only leaders and a sample of the rest.
3. **Long answers count more.** An answer with twelve names weighs twice as much as one with six. The figures by AI show whether that matters.
4. **What the questions ask for.** Some ask for a low price or for something that isn't what everybody picks. That brings up lesser-known names. All questions were written by AI models, and no set is "the true one".
5. **The sorting was done by one AI session**, a model of the same family as one of the three measured. It may know the same brands. A separate review sorts a part again (section 9).
6. **What counts as one brand.** A hotel group's chains count apart. The line on owners shows what that does.
7. Three AIs, December 2026, US English, through the developer services, search off. Two Gemini models are mixed.

## 9. Order of events

1. A separate session that hasn't seen the two sorted files sorts a sample of 330 strings, 30 a category (seed 930002, `second_sort_v0_93.csv`), by the rules of section 3. Its agreement goes into `DEVIATIONS.md`. A brand taken for no brand, or the reverse, is corrected before the lock, with the reason. With less than 90% agreement the whole list is sorted again before the lock.
2. Manifest, tag on origin, deposit, anchor.
3. One run of `score_v0_93.py`, then `score2_v0_93.py`, a second scorer in plain Python that has to give the same words and figures. `LOCK_STEPS.md` has the commands.

Whatever comes out is published. A change after the lock is a dated entry in `DEVIATIONS.md`.

## 10. Declarations

**Conflict of interest.** I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some of those brands are in this study. My employer had no role in this research. Samsung Electronics, the parent of the author's employer, is an investor in Anthropic, and other makers of the measured models are customers or partners of the group; the sources are in `osf/v75/DEVIATIONS.md`, Entry 2. No model is flagged, since all three makers are tied to the group in some way.

**Financial interests.** Third System, the author's research entity, sells brand diagnostics based on the AIAS™ measure. A low coverage is a flaw in what it sells, and also a reason to sell wider lists.

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects. Brand names identify the brands. No figure is a statement about a company or its products.

**Use of AI tools.** Anthropic's Claude (Opus 5.6) proposed the design and wrote this text, the reader, the three files, the scorers and the tests. Claude Fable 5.2, from the same vendor, gave a third of the main answers.

The author takes responsibility for the publication.
