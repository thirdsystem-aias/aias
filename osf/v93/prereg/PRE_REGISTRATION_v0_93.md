# AIAS™ Presence Measurement Protocol: Pre-Registration v0.93. How much of what AI recommends is missing from our brand lists?

**Draft r1 of December 25, 2026, before the lock.** This is a **count without a verdict**. It has no bar and can't be confirmed or falsified. It is also a **re-analysis**. The answers exist, are public, and have been used in other studies (section 2). It adds no answer, calls no model and costs nothing.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue; independent of the School of Visual Arts)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

| Field | Value |
|---|---|
| Question | What share of the brands that three AIs recommend in a category is on our fixed list, and which brands are missing? |
| Data | 2,970 archived answers of v0.75 and v1.28 (December 2026) in 11 categories, three AIs, three runs a question, web search off. 1,596 answers of v1.44 are printed beside them |
| Main figure | Of all brand recommendations in a category, the share that goes to brands on our list, with a 95% interval |
| Verdict | None. Section 2 says why |
| Lock | Tag `v0.93-prereg-r1` on origin, a deposit at OSF `ec6wh`, folder `v93`, then an anchor file. The scorer refuses to run before all three |

## 1. Why

Our scores follow a fixed list of brands in each category. The lists were made from sales rankings or by hand, before anybody saw what AI recommends. A brand that isn't on the list is invisible to us, however often AI names it.

A brand's Presence doesn't suffer from this. It's the share of answers to open questions that name the brand, the questions show no list, and other brands don't enter into it. It still depends on which questions and which AIs are used. **A brand's place does suffer**, and so does any figure that compares it with the rest of the list, such as an average or a share of all mentions. "Third of 24" means third among the brands we thought of. If AI recommends five others more often, the brand is eighth. A missing brand can only push a place down, never up.

## 2. What has been seen of these answers

| Who | What was seen |
|---|---|
| Everybody | The answers and the coding of the listed brands are public. So are the shares of answers that name each listed brand |
| Everybody | v0.75's log says that 41 of its 378 answers on premium spirits name no listed brand (32 in skincare, 21 in makeup, 11 in hotels, none in car insurance), and that its author read the 478 different names in those 41 |
| Everybody | v0.44's published results count some names outside the lists in other answers to other questions: Trader Joe's 43 times, Costco 37 and Whole Foods Market 26 in groceries; Buc-ee's 39 in convenience; Bloomingdale's 39 and Uniqlo 31 in clothing |
| Everybody | v0.75's and v1.28's texts say that chains such as Holiday Inn aren't counted for the group on our list that owns them |
| The AI session that wrote this text | All of the above, from the files. It wrote and tested the reader on made-up answers with made-up brands, then tuned it on 783 answers of v1.29 (skincare, makeup and spirits, other questions). It committed its rules and the scorer (83128ffa) before it opened an answer of v0.75, v1.44 or v1.28. After that it saw the strings of section 3, in alphabetical order and without counts, and which brand each was read as |
| The same session, on the tuning answers | **Coverage in v1.29: about 43% in skincare, 63% in makeup and 38% in spirits.** A repeat of the check of the reader printed the totals. The three lists will almost surely miss here too |

**Why there is no verdict.** The first drafts had one: a list "covers" if its whole interval is at or above 90%, and the study is confirmed if enough lists cover. The bar was fixed before an answer of v0.75, v1.28 or v1.44 was opened and never moved. The rule for the study did move, after the figures for skincare, makeup and spirits were seen: from "at least 9 of 11 lists cover" to "at least 6 of the 8 others". Falsified stayed at three misses.

A review then found that the answer was nearly known. Groceries and hotels will probably miss, from what v0.44 and v1.28 print. With those two gone, all six other lists would have to cover. In made-up answers that happens 16 times in 100 if each of the six truly covers 97%, and 3 times in 100 if each covers 95%. One more miss makes it falsified, and v0.44 also prints often-named brands that our lists of clothing stores and of convenience stores leave out. A verdict that can hardly come out as yes tells the reader nothing. The figures by category do, so we publish those.

Nobody is known to have computed the coverage of the other eight lists. The files are public, so that can't be proved.

## 3. How a recommendation is read

**The reader** (`read_v0_93.py`) uses rules only. A recommendation is a brand name that opens an entry of the answer: an item of a list, a numbered or bold heading, a row of a table. Names after a label count too ("Bourbon: Woodford Reserve, Four Roses"). Names inside a description don't count, and neither do the lines under a brand, which hold its products or its smaller chains. Brands under a heading such as "Avoid" are left out. An answer without entries is read by its bold names, and failing that by every known name in it. A brand counts once an answer. The same rules find listed and unlisted brands, with one exception that lifts coverage a little: when a short entry holds a listed name and another one, it counts for the listed brand alone ("Hampton by Hilton").

**On the tuning answers** the reader finds 99% of the listed brands that a search of the whole text finds (3,880 of 3,927). The rest stood in descriptions.

**What a name is.** Three files decide, and all are locked with this text:

- `listed_v0_93.csv`: the names that our own readers accept for the brands on our lists, unchanged, from v0.75 and v0.44. A name that contains a listed one counts as listed, as it does in our scores: "Hampton by Hilton" is Hilton.
- `others_v0_93.csv`: brands outside the list of the category. A brand is a commercial name that a shopper could choose in that category. A shop isn't a brand of skincare, makeup or spirits, and its own label is. Where a company on our list owns the brand, the file says so.
- `not_brands_v0_93.csv`: strings that name no brand, such as "Best for families", "Bourbon" or "Retinol".

They were made this way. The session wrote a first list of brands from memory. The program then printed every string that opens an entry and was in none of the files, in alphabetical order, without counts or answers, and the session sorted them. `strings_v0_93.csv` has all 10,545 strings without a listed name. Of these, 2,902 are in no file: once the brands are known they stand under a brand or inside a description, and the reader passes over them. **How often each stands in the answers wasn't shown.** How many different ones there are was.

**Changes to the reader after the strings were seen.** Words of advice were taken for brands ("on the rocks", "can make a difference", "nationwide availability"). Since then a name inside a clause counts only if it opens the clause, in capitals; a name that is also a common word counts only when it stands alone or with the word of its category ("Fresh", "Element Hotels"); and "Choose Kestrel" counts for Kestrel, listed or not. A test holds these rules. The changes made in the review are in `DEVIATIONS.md`, Entry 1.

**Left out as no brand of the category:** discount cards and price comparison sites (GoodRx, The Zebra), delivery services, apps such as GasBuddy, and shops in skincare, makeup, spirits and luxury fashion. Three misspelled or web forms of listed names are left out too ("Maverick", "HealthMart.com", "GoodNeighborPharmacy.com").

## 4. The count

1. In each category, every recommendation in the answers of v0.75 and v1.28 is counted. Coverage is the share that goes to listed brands.
2. The 95% interval treats the questions as a sample: the usual formula for a ratio, with Student's t. Several answers to one question don't count as independent. A question whose answers name no brand stays in the sample.
3. A category in which more than 2% of the names are in none of the three files gets no figure.

No category and no list is called good or bad.

## 5. Printed beside it

- **Places.** For each listed brand its place among the listed and among all; the median number of places that the first ten listed brands lose; how many of the open top five and top ten are unlisted. Brands with equal shares have the same place.
- **The missing brands**, by name, with their shares, in every category.
- **Owners.** Coverage if a brand that belongs to a company on our list counts for it (Holiday Inn for IHG).
- Coverage by AI, by study, and in v1.44's answers: older and newer models on 30 of the same questions in skincare, makeup and spirits, and older models on 24 in hotels and car insurance.
- The share of answers that name no listed brand, and how answers were read.
- Coverage by a second way of reading: every known name anywhere in the text, descriptions included (`score2_v0_93.py`).

## 6. How exact the figures are

Made-up answers through the scorer's own functions, 1,000 categories a line. Questions differ in coverage by 10 points (standard deviation).

| True coverage | 15 questions: points each way / holds the truth | 42 questions | 57 questions |
|---|---|---|---|
| 40% | 8 / 96 in 100 | 5 / 96 in 100 | 4 / 95 in 100 |
| 60% | 8 / 95 in 100 | 5 / 96 in 100 | 4 / 94 in 100 |
| 70% | 8 / 95 in 100 | 4 / 95 in 100 | 4 / 94 in 100 |
| 80% | 7 / 94 in 100 | 4 / 95 in 100 | 4 / 95 in 100 |
| 90% | 6 / 92 in 100 | 4 / 94 in 100 | 3 / 94 in 100 |
| 95% | 5 / 84 in 100 | 3 / 90 in 100 | 3 / 91 in 100 |
| 98% | 2 / 53 in 100 | 2 / 75 in 100 | 2 / 75 in 100 |

**Reading.** The interval is meant to hold the truth 95 times in 100. Near 100% it does so less often, because a share can't go above 100 and most questions stand at the top. So a figure above 90% is read with care: its lower end may be too high. The 15 questions of v1.28 ask for one need each and may differ more than this; then the intervals are wider.

## 7. What a reader can do with it

- **A brand manager.** Read Presence as it stands. Read a place as "among the brands we follow", and look at the coverage of your category beside it. The table has the missing brands and the places lost.
- **Our program.** Reports print coverage beside every place. New lists start from what AI names.

**What no figure here can say.** That a missing brand sells more, is better, or should be bought. Or that a list was made badly: several were drawn from sales rankings on purpose, to include brands that AI doesn't name.

## 8. Limits and other explanations

1. **How long the list is.** Coverage depends on how many brands we follow (16 to 24 a category) and on how many the category has. Spirits spans whiskey to vodka. A low figure there says that the category is wide.
2. **How the lists were drawn.** Some hold only leaders and a sample of the rest.
3. **Long answers count more.** An answer with twelve names weighs twice as much as one with six. The figures by AI show whether that matters.
4. **What the questions ask for.** Some ask for a low price or for something that isn't what everybody picks. That brings up lesser-known names. All questions were written by AI models, and no set is "the true one".
5. **The sorting was done by one AI session**, a model of the same family as one of the three measured. It may know the same brands. A separate session sorted 330 strings again, and both agree on 99% (`DEVIATIONS.md`, Entry 1). It was the same model, so a brand that this model doesn't know can be missed twice.
6. **What counts as one brand.** A hotel group's chains count apart. The line on owners shows what that does.
7. Three AIs, December 2026, US English, through the developer services, search off. Two Gemini models are mixed.

## 9. Order of events

1. Done: the second sort of 330 strings (30 a category, seed 930002), its agreement and the corrections (`DEVIATIONS.md`, Entry 1).
2. Manifest, tag on origin, deposit, anchor.
3. One run of `score_v0_93.py`, then `score2_v0_93.py`, a second scorer in plain Python that has to give the same figures. `LOCK_STEPS.md` has the commands.

All figures are published, whatever they are. A change after the lock is a dated entry in `DEVIATIONS.md`.

## 10. One of a group of studies

On December 25, 2026 we began a group of twelve studies that make no new calls: v0.91 to v0.98 and v1.45 to v1.48. They use answers that the program had collected or was about to collect, and many of them use the same ones. This is one of them. A public register lists all twelve with their question and state: https://osf.io/ec6wh, folder `registers/free_studies_2026-12-25`. We will report every one, whatever it shows, including those that were stopped before a result and those that were joined with another.

This one has no rule for a yes or a no, so it adds nothing to the number of false yeses to expect in the group. Any text that quotes it says that it is one of twelve and gives the address of the register. Studies that share answers also share their accidents: an odd week or a habit of the three models can move several of them at once.

These answers had been read before for other questions, by the program itself, in v0.75, v1.28 and v1.44. This is a new analysis of old answers.

## 11. Declarations

**Conflict of interest.** I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some of those brands are in this study. My employer had no role in this research. Samsung Electronics, the parent of the author's employer, is an investor in Anthropic, and other makers of the measured models are customers or partners of the group; the sources are in `osf/v75/DEVIATIONS.md`, Entry 2. No model is flagged, since all three makers are tied to the group in some way.

**Financial interests.** Third System, the author's research entity, sells brand diagnostics based on the AIAS™ measure. A low coverage is a flaw in what it sells, and also a reason to sell wider lists.

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects. Brand names identify the brands. No figure is a statement about a company or its products.

**Use of AI tools.** Anthropic's Claude (Opus 5.6) proposed the design and wrote this text, the reader, the three files, the scorers and the tests. Claude Fable 5.2, from the same vendor, gave a third of the main answers.

The author takes responsibility for the publication.
