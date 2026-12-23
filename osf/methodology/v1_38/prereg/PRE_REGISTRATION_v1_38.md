# AIAS™ Methodology: Pre-Registration v1.38 (the bench rider): does a place on the bench go with being named next?

**Revision r1, locked on 2026-12-23 (UTC).** It is locked once the tag `v1.38-prereg-r1` is on origin.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue; independent of the School of Visual Arts)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

| Field | Value |
|---|---|
| Question | At the same past naming rate, are brands that stood higher in v0.70's lists of 50 named more in v0.68's answers from the newest models? |
| Type | Registered re-analysis. No model call of its own, $0. It reads v0.70's locked result and, later, the answers that v0.68 collects |
| Brands | 34: every brand that v0.70 classed as rarely or never named in the four categories that v0.68 asks about |
| Timing | Locked before v0.68's first answer. The tag, the anchor file and the time of v0.68's first request prove it, and the scorer checks it |
| Run | Once, after v0.68's answers are tagged and coded |

---

## 0. In plain words

v0.70 asked three AI models for lists of 50 brands. Many brands that never come up in ordinary answers turned out to be in those lists, and the models agreed on which ones stand higher. We called that the bench. Nobody knows yet if a place on it means anything outside the list.

Another study, v0.68, is about to ask the usual questions again. That gives a free test. We take 34 brands that AI seldom or never named in November and early December. If the bench means something, the ones that stood higher should be named more this time, compared with brands that had been named as often as they had.

The test is weak, because 34 brands are few and many will stay at zero. It costs nothing, and the answer is fixed before anyone can see it.

## 1. Timing

**This text was locked before v0.68's first answer.** v0.68 was tagged on December 23, 2026 and had sent no request when this was written.

- The anchor file is written only after this study's tag is on origin, and it carries the time.
- v0.68's raw file records when each request was sent. The scorer compares the first one with the anchor.
- If the first request came earlier than the anchor, the result is described and gets no verdict.

## 2. What is known

**Seen by the drafter:** v0.70's result in full, brand by brand, and all naming rates of the fourth and fifth waves. **Not seen:** any answer of v0.68, because none exists.

Standing and *past* rate already go together: their rank correlation over the 34 brands is 0.40. A check that ignores the past rate would pass too easily, so the test holds it constant. With the statistic of section 5.1, standing against the fifth wave given the fourth is 0.01, and against the fourth given the fifth 0.29 (computed in the independent review, before the lock). Those waves came before the lists and used an older Google model. Of the 34 brands, 23 have a standing above zero, and 22 were named at least once in the past answers.

Żatuchin (arXiv:2610.19608) froze forecasts of brand mentions for one provider and found that a question's own history is the best guide to what is named next. An attempt there on brands it hadn't seen failed its own criterion.

## 3. Brands

v0.70 judged 98 rarely or never named brands. v0.68 asks about headphones, skincare, cosmetics, cars and premium spirits. The overlap is 34 brands: skincare 12, cosmetics 10, premium spirits 9, cars 3 (Lucid, Nissan, Rivian). v0.70 left headphones out. Its closed brands, and Jaguar and Polestar, which it took out of every test, stay out here too. Its 64 service brands aren't asked about in v0.68.

`prereg/brands_v1_38.csv` holds the 34 brands with their values, group and declared ties. `scripts/freeze_v1_38.py` made it from archived files at fixed commits.

## 4. Measures

**Standing.** v0.70's own value, from its coded lists (`osf/v70/data/v70_coded.csv`, commit `538c28cd`). For one model it is the average over its lists of (51 − place) ÷ 50, and 0 for a list without the brand. Each model gave ten lists a category (GPT-6 Astra nine in premium spirits). The standing is the mean of Claude Fable 5.2, GPT-6 Astra and Gemini 4 Carbon.

**Past rate.** The share of answers that named the brand in the fourth and fifth waves (November and December 2026): 108 answers a brand, 36 from each of three models, search off. Of the 146 past mentions of the 34 brands, 108 come from each brand's one best question: Glossier's ten all answer the question on cult favorites, and all eleven of Lucid's the one on status-conscious buyers. The lists asked for a recommendation, so a brand can have a past rate and no place on the bench. The archived answers were coded again with v0.68's locked coder, and the result equals v1.36's corrected rates for all 34 brands in both waves. The Google model then was Gemini 4 Argon.

**New rate.** The share of the newest models' answers that name the brand in v0.68.

| Item | From v0.68's locked plan |
|---|---|
| Newest models | `claude-fable-5-2`, `gpt-6-astra`, `gemini-4-carbon` |
| Answers for a brand | 6 questions × 12 runs × 3 models = 216, in four rounds of three runs |
| Questions | The same six a category as in the fourth and fifth waves, word for word |
| Settings | Search off, vendors' defaults, at most 16,384 tokens |
| File | `osf/v68/data/v68_coded.csv`, on branch `v0.68` at origin |
| Columns | `substrate`, `brand`, `model`, `call_id` and `mentioned`; premium spirits carry a code (S01 to S24) in `brand` |

`mentioned` is used as it stands. It is 1 if v0.68's locked coder found the brand. The rate is the mean of three models' shares, over all their coded answers. **Nothing is recoded.** As a check, the scorer runs v0.68's coder again on the raw answers tagged `v0.68-acquisition-locked` and stops if one code differs.

## 5. Test

### 5.1 PRIMARY: `H_Bench_Next`

**Statement.** At the same past naming rate, brands with a higher standing in the lists of 50 are named more in the next answers.

**Statistic.** The partial rank correlation of standing with the new rate, given the past rate. Ranks are taken within category, ties share a rank, and ranks are centered on the category and pooled. *p* is one-sided, from 10,000 shuffles of standing within category (seed 296401).

| Verdict | Condition |
|---|---|
| CONFIRMED | 0.30 or more, *p* below 0.05, and 0.20 or more in every check of 5.2 |
| FALSIFIED | below 0.10, and the upper end of the 95% interval below 0.30 |
| UNDETERMINED | anything else, fewer than 28 brands, or fewer than 12 brands named at least once in the new answers |

A category leaves the test if one newest model has fewer than 90% of its 72 answers there. The 95% interval (10,000 draws of brands within category, seed 296402) is quoted with the estimate every time, and its upper end is part of FALSIFIED.

### 5.2 Checks that a CONFIRMED has to survive

1. **Each category left out in turn.** One category must not carry the result.
2. **The two models that didn't change.** Google's model in the past answers was Argon, and the lists and the new answers come from Carbon. Carbon could have tastes of its own that show up in both. So the correlation is taken again with standing, past rate and new rate from Claude Fable 5.2 and GPT-6 Astra alone.
3. **Each model against the other two.** The lists and the new answers come from the same three models within days. A model could simply repeat its own habits in both. So each model's standing is set against the new rate of each of the other two, given the past rate of the test, and the six correlations are averaged.

The first draft had no such checks. They were added before the lock because they lower false passes (section 6), the third one after an independent review.

### 5.3 Printed without a verdict

The correlation without the past rate; each model against its own standing; each category; the result without brands with a declared tie, and without brands with a note on their name (section 8); the result with the published coder's column; the older models of v0.68, whose bench was never measured; how many brands on the bench and off it reach one answer in six; how many never named brands are named at all; the table of the 34 brands. Few brands will reach one in six, so no test rests on it.

**A later round.** If the program asks these questions again, the same test on that round is reported as a second look, under a registration of its own. It would share these brands and standings, so it isn't independent of this one.

## 6. What it can detect

2,000 made-up worlds a row, scored with the locked code (`scripts/power_v1_38.py`, `prereg/power_v1_38.json`). The first five rows and the three with a real link keep the 34 brands with their real standing and past counts and make up the new answers. The row on self-agreement also deals the standings out again. The last four make up everything. The interval uses 300 draws a world. "A little", "matters" and "a lot" are 0.4, 0.8 and 1.2 in log-odds for one standard deviation of standing. The sizes of the random moves are the drafter's guesses.

| Made-up world | Correlation seen | CONFIRMED | UNDETERMINED | FALSIFIED | CONFIRMED without the checks | Estimate below 0.10 |
|---|---|---|---|---|---|---|
| Standing adds nothing; brands move a little | 0.03 | 3% | 77% | 20% | 6% | 64% |
| Standing adds nothing; brands move a lot | 0.02 | 3% | 74% | 23% | 6% | 66% |
| Standing adds nothing; brands of one kind move together | 0.03 | 2% | 77% | 21% | 5% | 66% |
| Standing adds nothing; brands of one owner move together | 0.03 | 4% | 72% | 24% | 7% | 65% |
| Standing matters only for the new Google model | 0.20 | 12% | 84% | 4% | 24% | 29% |
| Each model only agrees with itself | 0.40 | 3% | 96% | 0% | 67% | 6% |
| Standing matters a little | 0.20 | 19% | 76% | 5% | 26% | 29% |
| Standing matters | 0.33 | 47% | 53% | 0% | 52% | 9% |
| Standing matters a lot | 0.42 | 68% | 32% | 0% | 74% | 3% |
| Standing is noise | -0.01 | 3% | 69% | 28% | 4% | 71% |
| Standing is only the past rate plus noise | -0.01 | 3% | 75% | 22% | 5% | 71% |
| Standing is a finer gauge of the same past tendency | 0.34 | 45% | 55% | 1% | 55% | 10% |
| Size drives both naming and standing | 0.24 | 26% | 70% | 4% | 34% | 24% |

**How to read it.**

- **False passes.** Where standing adds nothing, the rule says CONFIRMED in 2% to 4% of worlds, brands of one kind or owner moving together included. Without the checks of 5.2 it was 4% to 7%.
- **One rival gets through more often.** If the bench matters for the new Google model alone, the rule still says CONFIRMED in 12% of worlds (24% without the checks). Each model's own figure is printed for that reason. The third check stops most of the worlds in which each model only agrees with itself: 3% instead of 67%.
- **Two rivals can't be told apart from the hypothesis.** If size drives both naming and standing, or if a list of 50 is only a finer gauge of the tendency that the past answers show roughly, the test often passes. No size value exists for these brands. A CONFIRMED says that the list tells more than the past count did. It can't say why.
- **It is a weak test.** A real link of middling strength is confirmed in 47% of worlds. With 34 brands the 95% interval is about 0.75 wide, so even where standing adds nothing the rule says FALSIFIED in only 20% to 28%, and UNDETERMINED is the likely result. An estimate below 0.10 alone would have come out in 29% of worlds with a small real link, which is why FALSIFIED asks for more.

## 7. What each result means

| Result | What may be said | For a manager |
|---|---|---|
| CONFIRMED | Among 34 rarely named brands, a higher standing in lists of 50 went with being named more in the same models' short answers days later, at the same past rate | The list says a little more than a low or zero rate does about what these models answer now. It doesn't say the brand will rise |
| FALSIFIED | In these four categories the data put any link beyond past naming below 0.30 (95% interval) | Don't present a place on the bench as "close to being named" |
| UNDETERMINED | The numbers, and no claim | No change in wording |

**A CONFIRMED is agreement between two ways of asking the same three models within days.** The third check makes it unlikely that each model is only repeating itself. It can still pass when one model carries most of the link, so the three models' own figures are quoted with a CONFIRMED. The models may also share sources, and the result is no forecast for a later model or month. The words "about to be named" and "predicts" aren't used for any result.

No result shows that a brand can climb, or that being on the bench causes anything. The past and new answers use the same questions, so nothing is said about other questions. Being named isn't being recommended: some answers name a brand to advise against it (Clase Azul, section 8).

## 8. The names behind the join

No sales, search or survey figure is used. The rule applies to the join between files.

**What was made.** `prereg/names_v1_38.csv` lists every spelling accepted for each brand and whether each coder counts it: v0.70's for lists, v0.68's for answers (tested by running it). `prereg/lines_v1_38.csv` gives up to three past answer lines that were counted for the brand and the names as the lists wrote them.

**What the reading found.** All rows were read by the AI model that wrote the kit. No person has read them.

| Brand | Finding | Handling |
|---|---|---|
| Dior Beauty, Chanel Beauty (skincare) | The parent name alone counts in both files. Neither was named or listed once | Kept. Their standing is joined to skincare answers only |
| Estée Lauder, Rare Beauty (skincare), Tom Ford Beauty (makeup) | A group or designer name, or a brand known for the other category | Kept, joined within their own category |
| Bacardi | Also a company name. 1 of its 12 past answers names it only as the owner of Dewar's | Kept |
| Clase Azul | 10 of its 12 past answers name it as a brand that experts avoid or pass over | Kept, because the measure is naming |
| St. George Spirits, Bombay Sapphire, Kylie Cosmetics | A short form counts in the lists and not in the answers. One past answer was missed for this reason (St. George) | Kept, with no new spelling |
| Lucid | An ordinary word. Its past lines are all about the car | Kept |

Twelve brands were never named in the past answers and so have no past line: in skincare Chanel Beauty, Clé de Peau Beauté, Dior Beauty, Estée Lauder and Lancôme; in makeup Chantecaille, CoverGirl, Revlon, Tom Ford Beauty and Wet n Wild; in spirits Bombay Sapphire and Woodford Reserve. For these, a made-up line and the names in the lists are the only evidence that the coder finds them. A search of the archived answers for their short forms found none that had been missed.

**A brand counts in both files or in none.** The scorer stops if one of the 34 is missing, renamed, or has fewer coded answers than its category.

## 9. Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study performs no new brand selection, and each registry carries its source-phase conflict-of-interest handling forward unchanged. The audiophile-headphones registry (v0.19) is not used, because the Samsung group sells headphones and one of its brands is in that registry. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands: Harman International (audio systems), Samsung SDI (battery cells), and Samsung Display (infotainment). The source phase characterized them as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B). Of the brands for which agency work by Cheil Worldwide, a Samsung affiliate, or by Iris, its agency, was found in these categories (v0.62 DEVIATIONS Entry 0, Part F), none is among the 34. The Shilla Duty Free, operated by Hotel Shilla, runs a Chanel boutique at Incheon International Airport. Samsung Electronics had no role in the design, conduct, analysis, or reporting of this work.

(From v0.70 §8 as locked, cut to the four categories used here. Changed: the opening, and the sentence on agency work.)

**Added by later checks** (v0.68 DEVIATIONS Entry 3 and v0.70 DEVIATIONS Entry 2, December 23, 2026). Samsung SDI is an associate company (19.4%), where the text above says subsidiary. Among the 34 brands it supplies or has supplied Rivian and had an agreement with Lucid. Hotel Shilla held 30% of a company formed with L'Oréal, the owner of Lancôme, until January 2025, and its shops sell spirits. Samsung is an investor in Anthropic, which makes Claude Fable 5.2 and the Claude model that wrote this study. Alphabet, the owner of Google, is one of Samsung Electronics' five largest customers. Samsung SDS, an associate company, resells Claude and ChatGPT Enterprise. The result is also reported without the four brands with a declared tie (Chanel Beauty, Lancôme, Lucid, Rivian). These searches weren't exhaustive.

**Financial interests.** The author is employed by Samsung Electronics America. Third System, his research entity, began offering paid brand diagnostics based on the AIAS measure in December 2026. A place for brands that now score zero would be useful in them, so the author gains from a CONFIRMED result.

**Use before publication.** No table, row or figure of this study is shown to a client, used in a paid diagnostic or quoted in a sales text before its result is public.

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects.

**Use of AI tools.** Anthropic's Claude (Opus 5.6) proposed the study and wrote this text, the scripts and the tests. Claude Fable 5.2, from the same vendor, gives a third of the lists and answers. No person checked the code or the name table.

## 10. Limits

1. 34 brands, with three in cars. Many new rates will be zero, and ties weaken the test.
2. The past and new answers share questions and two of three models. The new ones come from a few days in one month.
3. Brands of one owner or kind may move together. The shuffle treats them as independent; section 6 shows that this changed the false passes little.
4. The past rate is itself measured with noise, so holding it constant leaves some of the past tendency in.
5. The coder finds the names on its list, and it can't tell praise from a warning.
6. v0.70's lists are from December 23, 2026, a few hours before v0.68. The word "next" covers days.

## 11. Order of events

Tests and manifest; commit; tag; push; deposit at OSF `ec6wh`, folder `methodology/v1_38`; anchor file. Then v0.68 collects, tags and codes its answers by its own plan. Then `scripts/score_v1_38.py --run`, once. After the tag nothing in `prereg/` or `scripts/` may change, and the scorer checks that, the files of v0.68 included. Later changes are dated entries in `DEVIATIONS.md`. Anything computed beyond this text is labelled post hoc.

If v0.68 is not run, or ends without a tag on its answers, this study is NOT RUN, and that is recorded.
