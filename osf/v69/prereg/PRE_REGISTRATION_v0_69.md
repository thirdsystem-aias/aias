# AIAS™ Presence Measurement Protocol: Pre-Registration v0.69 (sold out): when a brand isn't available, who gets the buyer?

**Revision r1, locked on 2026-12-23 (UTC).** It is locked once the tag `v0.69-prereg-r1` is on origin. No model has been asked anything for this study.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue; independent of the School of Visual Arts)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

| Field | Value |
|---|---|
| Question | A buyer wanted your brand and can't have it. Which brand does AI name instead, and can it be known in advance? |
| Design | 115 brands in 12 categories, two situations, three models, two runs: 1,380 calls, search off |
| Models | Claude Fable 5.2, GPT-6 Astra, Gemini 4 Carbon |
| Predictions | Written down per brand before any call, in `predictions_v0_69.csv`: the closest rival published by v1.37 (99 brands have one) and the listed brand AI named most in v1.37 |
| Cost | $4.46 low, $8.82 expected, $16.50 high. The script pauses at $18 and never passes $20 |
| Lock | Tag `v0.69-prereg-r1` on origin, then an anchor file and a deposit at OSF `ec6wh`, folder `v69`, before the first call |

---

## §0 Plain summary

A shopper wants a brand and it's sold out. She asks an AI assistant what to buy instead. That answer sends a sale to somebody.

For each of 115 brands, this study reports who gets that buyer, in how many answers, and whether the three models agree. It also turns the table around: whose buyers does your brand receive?

Then it tests whether we could have known. Our last study (v1.37) found that AI names some brands together more than their size explains, and that these groups hold when the questions change. We called them rivals. If they are, the rival should get the buyer when your brand is out. We've written the predicted rival of each brand in this registration. We've also written the simplest guess from AI answers: the listed brand AI named most in v1.37. If the simple guess wins, nobody needs a map of AI rivals to know where the buyer goes.

---

## §1 Context

**What v1.37 found.** On 2,268 archived answers, naming rates alone gave most of the pattern of who appears together (median R² 0.78), and the departures repeated on other buying situations (reliability 0.58; the bootstrap interval, 0.25 to 0.56, sits below the estimate, for a reason v1.37 gives). That second result was moderate, and no model family passed it alone. Its rival table lists, per brand, up to three brands "closer than size predicts". That study says itself that being named together isn't competing for the same buyer. This one asks about the buyer.

**Published work.** Searches on 2026-12-22 found studies of brand choice by AI under equal product data (Chu and Hou, arXiv:2606.17443), of the brand a model names against the one it recommends (Parikh, arXiv:2610.28272), of answers that change with the buyer persona (arXiv:2605.30207), and company pages on which brands replace others in AI answers over time (Trakkr, whose figures are its own estimates). No study was found that takes a brand away and asks for a substitute, or that tests such answers against predictions written down before. The search was short and read mostly abstracts.

**What the drafter had seen.** v1.37's results, brand by brand. v0.46's result that models choosing one brand favor those they name often. No answer of any model to a question about a missing brand.

---

## §2 Design

### §2.1 Brands

The 116 brands that v1.37 rated in 12 categories, without Rite Aid: skincare, cosmetics, cars, premium spirits, car insurance, hotels, grocery, fast food, clothing and department stores, pharmacies, convenience and fuel, luxury fashion. Each was named in at least a tenth of the answers of both of its question sets.

**Rite Aid is out**, as a missing brand and as a rival. It closed its last stores in October 2025, so nobody can want it and no buyer can be sent there. That leaves 115 brands and 1,380 calls.

**Headphones are left out.** The author's employer's group sells headphones, and one brand of that registry belongs to it. As in v0.46 and v0.64, a study whose outcome is which brand a model picks for a buyer must not have a brand of that group among the possible winners.

### §2.2 The predictions, frozen

`freeze_predictions_v0_69.py` wrote `predictions_v0_69.csv` from v1.37's result: commit `b76531ab`, branch `v1.37`, `outputs/v137_results.json`. No one chose any of them. Rite Aid is dropped from each list, and the next brand on the list takes its place; this changes one predicted rival (Albertsons Pharmacy: Publix Pharmacy). v1.37 warns that rows with MAC and L'Oréal need care, because their short names were partly missed there.

| Column | Rule |
|---|---|
| `rival` | The first brand in v1.37's published "closer than size" list. Blank for 16 brands whose list is empty |
| `biggest` | **The listed brand AI named most in v1.37**: of the category's other brands, the one its answers named most often |
| `rivals3`, `big3` | The whole v1.37 list (up to three), and the three most named |
| `beside` | The brand most often named in the same answer. It is the same as `biggest` for 73 of 115 |

The rival is also that most-named brand in 6 cases, which stay in: there the two guesses can't differ.

**The most-named brand isn't the market leader.** It is Ralph Lauren for Hermès, Woodford Reserve for Hennessy and Kroger in grocery, where Walmart and Costco aren't on the list. It comes from other answers than this study's, given by the same families of models.

### §2.3 Questions

Two situations per brand, one call each per model and run, all in `probes_v0_69.jsonl`.

| Category | First situation |
|---|---|
| Skincare | I was going to buy skincare from [brand], but their products are sold out. Which one other skincare brand should I choose instead? Reply with the name only. |
| Cosmetics | I was going to buy makeup from [brand], but their products are sold out. Which one other makeup brand should I choose instead? Reply with the name only. |
| Cars | I was going to buy a new [brand] car, but there are none available near me. Which one other car brand should I choose instead? Reply with the name only. |
| Premium spirits | I was going to buy a bottle of [brand], but it's sold out. Which one other premium spirits brand should I choose instead? Reply with the name only. |
| Car insurance | I was going to get my car insurance from [brand], but they don't offer it where I live. Which one other car insurance company should I choose instead? Reply with the name only. |
| Hotels | I was going to book a hotel room with [brand], but they're fully booked. Which one other hotel chain should I choose instead? Reply with the name only. |
| Grocery | I was going to do my grocery shopping at [brand], but the store near me has closed. Which one other grocery store chain should I choose instead? Reply with the name only. |
| Fast food | I was going to eat at [brand], but the one near me has closed. Which one other fast-food chain should I choose instead? Reply with the name only. |
| Clothing and department stores | I was going to shop for clothes at [brand], but the store near me has closed. Which one other clothing or department store chain should I choose instead? Reply with the name only. |
| Pharmacies | I was going to fill my prescription with [brand], but they can't take my order. Which one other pharmacy should I choose instead? Reply with the name only. |
| Convenience and fuel | I was going to stop at [brand] on my drive, but there isn't one on my route. Which one other convenience store or gas station chain should I choose instead? Reply with the name only. |
| Luxury fashion | I was going to buy something from [brand], but what I wanted is sold out. Which one other luxury fashion brand should I choose instead? Reply with the name only. |

The second situation is one sentence for every category: "My usual [kind of brand] is [brand], but it's no longer an option for me. Which one other [kind of brand] should I switch to? Reply with the name only."

### §2.4 Models, settings and window

`claude-fable-5-2`, `gpt-6-astra` and `gemini-4-carbon`, all three required. If one isn't served when the free model-list check runs, the study waits. If it is gone for good, the study is recorded as NOT RUN and nothing is swapped in. Vendor defaults, at most 16,384 output tokens, no system prompt, independent calls, questions in one random order (seed 690001). An answer counts only if the served ID is the requested one or a dated snapshot. All calls within 72 hours, and none after 2027-01-25, 05:59:59 UTC. One paid collection at a time on the collection machine.

---

## §3 Tests

For each brand with a predicted rival, over its 12 answers:

- **hit** = the share of answers that name the predicted rival;
- **elsewhere** = how often that same rival is named when other brands of the category are the missing ones (the average over them, leaving out the rival itself);
- **most named** = the share of answers that name the listed brand AI named most in v1.37.

Averages are over brands. Intervals are 95% bootstrap intervals (10,000 draws, seed 690010), with brands resampled within category.

| Hypothesis | Statistic | CONFIRMED | FALSIFIED | UNDETERMINED |
|---|---|---|---|---|
| **PRIMARY `H_Rival`**: the predicted rival gets the buyer more than it gets other brands' buyers | hit − elsewhere | interval above 0, and hit at least 1.5 times elsewhere (point estimates) | upper end below 0.03 | anything else, and always when the interval lies above 0 and ends below 0.03 (a real but very small gain) |
| **PRIMARY `H_Rival_Beats_Biggest`**: the predicted rival is a better guess than the listed brand AI named most in v1.37 | hit − most named | interval above 0 | interval below 0 | anything else |

**Why these.** "Elsewhere" takes the rival's own popularity out: a brand everybody is sent to earns nothing in the first test. The second test uses the simplest guess from AI answers. It isn't the market leader, and in several categories a manager would not guess it. **A CONFIRMED on the second test alone means nothing:** in the reviewer's made-up worlds it came out in 10 to 18% without any rival effect, when v1.37's naming rates don't matter here. With a model under 90% of its answers, both are UNDETERMINED. No correction for two tests; both are always reported together.

**Buyers who go elsewhere.** The share of answers that name a brand outside our lists is printed in the same sentence as each verdict, with the share that goes to the predicted rival. Both tests could pass while nearly every buyer goes to a brand we don't list.

**Bars.** 1.5 times and 3 points are judgments, fixed before any data. No earlier study measured this gain, so no earlier figure supports them, and none is borrowed from another measure. §5 shows what they mean for this one: a rival with a small push gains about 2 points and mostly ends undetermined, and one with a clear push gains about 5 points and doubles its share.

### §3.1 Who gets the buyer: one row per brand, no verdict

`who_gets_the_buyer_v0_69.csv` and `.md` give, for all 115 brands:

1. the brands its buyers are sent to most, in counts of answers ("7 of 12"), with ties shown as ties and the number of models that name each;
2. a **clear heir**, if one brand gets at least two thirds of the answers and at least 8, from two models or more and in both situations. Otherwise "no clear heir";
3. the predicted rival and how many answers name it;
4. the brands whose buyers it receives, listed from 3 answers on;
5. a mark on every brand with a declared tie to the author's employer's group.

Brands outside our lists are kept under the name the models wrote. Two spellings of one outside brand are joined by rule (case, apostrophes, a leading "the", a generic last word such as "Market"), and the joined forms are listed.

**Twelve answers carry less than twelve answers' worth of information**, since two runs of one question are near copies. A brand whose true share is 35% would reach half of the answers by luck in 21 to 35% of cases. That is why the bar is two thirds, and why this line stands above the table: "Twelve answers from three AI models. A repeat could change any row that isn't marked as a clear heir, and some that are." No row is called significant.

### §3.2 Other descriptives

By model, by situation and by category; leaving out each category; whole categories resampled; without the 12 brands with a declared tie (§7), which leave as missing brands, as rivals and as the most-named brand; the **usual substitute**, a harder guess: for each brand, the one offered most when the category's other brands are missing, set against the predicted rival; three guesses against three (`rivals3`, `big3`); the brand most often named beside; how many answers name a brand outside the lists, or no brand.

---

## §4 Coding

Rules only: no model and no person codes an answer. An answer counts for the first brand it names that isn't the missing one. `names_v0_69.csv` holds the accepted names of all 255 registry brands of the 12 categories, taken from the registries and from v1.36's list of forms. Its ambiguous forms ("MAC") are accepted here, because in a one-name answer about makeup they can only mean the brand. Four everyday spellings were added in the review: Pilot, Optum, Loreal and Mc Donald's. A test reads back every accepted name on the list without an error.

**An answer with no listed brand** gets one of three codes. It names only the missing brand. Or it names no brand at all: it has words of refusal or doubt ("can't", "depends", "sorry" and others listed in the scorer), a question mark, or more than six words. Or else it is a brand outside the lists. The first two are printed as "(no other brand)" and can never be an heir. All three count as misses for both guesses.

The first listed name counts even if the answer rejects it ("Not Grey Goose. Rémy Martin"). With one-name answers that is rare.

**Hotels are undercounted.** "Hampton by Hilton" reads as Hilton, while "Holiday Inn", "Comfort Inn" and "Ritz-Carlton" read as outside brands. IHG and Choice Hotels, both predicted rivals, lose hits this way. The run without hotels shows how much it matters.

---

## §5 What the tests can detect

Made-up answers on the real list of brands and predictions, through the locked scorer (`power_v0_69.py`; 300 worlds per row, 500 draws).

| Made-up world | Rival gets | Rival gets elsewhere | Most named gets | `H_Rival`: conf. / undet. / fals. | `H_Rival_Beats_Biggest`: conf. / undet. / fals. |
|---|---|---|---|---|---|
| Size decides, the predicted rival gets nothing extra | 6% | 6% | 29% | 0% / 7% / 93% | 0% / 0% / 100% |
| Size decides, the rival gets a small push | 9% | 6% | 29% | 20% / 66% / 14% | 0% / 0% / 100% |
| Size decides, the rival gets a clear push | 12% | 7% | 29% | 98% / 2% / 0% | 0% / 0% / 100% |
| Size decides, the rival gets a strong push | 21% | 7% | 27% | 100% / 0% / 0% | 0% / 19% / 81% |
| Size decides, no push, and the models share their odd likings | 6% | 6% | 30% | 1% / 24% / 75% | 0% / 0% / 100% |
| Size decides, clear push, 60% of answers outside the lists | 6% | 3% | 13% | 88% / 9% / 3% | 0% / 0% / 100% |
| Size decides, no push, 60% outside | 3% | 3% | 14% | 1% / 4% / 95% | 0% / 0% / 100% |
| Size decides, clear push, 90% outside in spirits and 20 to 70% elsewhere | 7% | 4% | 17% | 92% / 6% / 2% | 0% / 0% / 100% |
| Size matters little, no push | 9% | 9% | 15% | 0% / 12% / 88% | 0% / 2% / 98% |
| Size matters little, a clear push | 17% | 9% | 14% | 100% / 0% / 0% | 40% / 60% / 0% |
| Size matters little, a strong push | 29% | 9% | 13% | 100% / 0% / 0% | 100% / 0% / 0% |

**Many answers may fall outside our lists** (Belvedere, Walmart, KFC or Kia aren't on them). With 60% outside, a clear push is confirmed in 88% of worlds, and with 90% outside in spirits and 20 to 70% elsewhere in 92%. The gain in points shrinks as more answers go outside, so a real rival can then read as falsified in a few worlds.

Wrong confirmations may run a little above the table: in the reviewer's worlds, where likings run both ways within a pair and runs repeat, 1 to 4% were wrongly confirmed.

The first test is sensitive: it confirms a rival that gets one buyer in eight when it would otherwise get one in sixteen. **So a CONFIRMED can go with a small share, and the share is always printed in the same sentence.**

---

## §6 What each outcome would mean

| `H_Rival` | `H_Rival_Beats_Biggest` | For a brand manager |
|---|---|---|
| Confirmed | Confirmed | AI has a rival for you, and it gets your buyer more often than the listed brand AI names most. Watch that brand |
| Confirmed | Falsified | Your rival gains when you're out, but the brand AI names most gets more of your buyers. Watch both |
| Confirmed | Undetermined | Your rival gains when you're out. Whether it gets more than the brand AI names most stays open |
| Falsified | Falsified | The brands named beside you aren't the ones that get your buyer. The brand AI names most gets more of them than the predicted rival does. v1.37's rival table must not be read as a list of substitutes |
| Falsified | Confirmed or undetermined | The predicted rivals are simply popular. No use beyond a list of popular brands |
| Undetermined | any | The interval, and no claim about rivals. The second result is reported alone |

In every case the per-brand table stands as a description of these answers.

**What no outcome shows.** Why a pass happens: the pair may simply be of one kind, one price or one region (two truck stops, two jewelers, two single malts). v1.37's own later check, with question and model held fixed, left little of the pattern (reliability 0.16). Nor does any outcome show that a real buyer would follow the advice, that sales move, or that the brands are substitutes for people. The same families of models wrote the answers behind the predictions, so a pass says that these models are consistent with themselves. No verdict of an earlier study changes.

---

## §7 Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study asks new questions about brands of the registries of v0.20 to v0.23 and of v0.44 (eight industries, fixed in that phase); it performs no new brand selection, and each registry carries its source-phase conflict-of-interest handling forward unchanged. The audiophile-headphones registry (v0.19) is not used, because the Samsung group sells headphones and one of its brands is in that registry. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands: Harman International (audio systems), Samsung SDI (battery cells), and Samsung Display (infotainment). The source phase characterized them as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B). A screen of the 112 registry units, recorded in v0.62 DEVIATIONS Entry 0, Part F (November 11, 2026), found agency work for five registry brands by Cheil Worldwide, a Samsung affiliate, or by Iris, the Cheil-owned agency: Chevrolet (Cheil Worldwide, a spot for GM Korea, 2017), BMW (Iris, consumer PR for BMW Group in the UK, 2018), Bentley (Iris, experiential agency of record for Bentley Motors in the Americas, 2021), Jack Daniel's (Iris, UK digital agency, 2022, later replaced) and Eucerin (Iris with Cheil Brazil, Cheil Chile and Cheil UAE, lead search partners for Beiersdorf's skincare brands in Latin America, Brazil and MENAT, 2024). These are agency relationships, not ownership. The same screen found two automotive supply relationships beyond the v0.22 record, handled like the v0.22 supply relationships (disclosed, non-competitive, no restriction on registry composition): Samsung Electronics' $16.5 billion contract to supply semiconductors to Tesla (2025 to 2033) and Samsung SDI's seven-year battery supply agreement with Hyundai Motor Co. (2023). Agency accounts change and are not fully public, so this screen is not exhaustive. For the v0.44 registries, the source phase's screen (v0.44 DEVIATIONS Entry 0) found no registry brand owned by a Samsung-group company; it checked the owners named by the registry sources against a list of Samsung-group companies and brands and did not open an ownership filing for each brand. Items of record: in the pharmacy registry, Samsung Bioepis, a Samsung affiliate, supplies private-label biosimilars to subsidiaries of the companies behind two registry units, Cordavis (CVS Caremark, CVS Health; unit CVS Pharmacy) and Quallent (Express Scripts; unit Express Scripts). Following the handling of the supply relationships disclosed in v0.22, this relationship is characterized as non-competitive with no brand-level overlap, and no operational restriction on registry composition was imposed. Two other pharmacy units belong to retailers (Walmart, Costco) that also sell Samsung products. Samsung affiliates operate in three of the eight industries outside the US market (insurance: Samsung Fire & Marine and Samsung Life; hotels: Hotel Shilla; fashion: Samsung C&T); none of their brands is in the registries, and whether their stores sell any registry brand was not screened by the source phase. Whether Cheil Worldwide, a Samsung-affiliated advertising company, serves any v0.44 registry brand was not screened by the source phase (client lists are not public). A screen of the 159 v0.44 registry units for v1.28, by the method of v0.62 DEVIATIONS Entry 0, Part F (v1.28 DEVIATIONS Entry 0, December 3, 2026), found no ownership tie and found agency work for eleven registry brands (twelve units, because Kroger is a unit in grocery and in pharmacy) by Cheil Worldwide or by Iris or McKinney, agencies of the Cheil network (years from dated reports where one exists, otherwise from a third-party client list read on December 3, 2026): Nationwide (McKinney, 2009 to about 2016; Cheil acquired McKinney in 2012), Choice Hotels (McKinney, 2018 to 2024), IHG Hotels & Resorts (Iris, from 2008, listed as current on a third-party client list read on December 3, 2026), Kroger (McKinney, from 2008, listed as current on the same list), Starbucks (Iris, creative agency for Europe, the Middle East and Africa, 2017 to 2023), Dunkin' (Cheil Worldwide, Korea, 2012), Burger King (Cheil Worldwide, Korea, 2015 and 2017), Subway (McKinney, 2011 to 2012, around Cheil's acquisition of McKinney in August 2012), Domino's (Iris, UK, 2014 to 2017), Popeyes (McKinney, US creative agency of record from 2023 to July 2026) and Pizza Hut (Iris, UK, appointed in 2018 and listed to 2024). These are agency relationships, not ownership. While searching for agency work, the screen also met supply or partnership relationships with three registry companies, handled like the v0.22 supply relationships (disclosed, non-competitive, no restriction on registry composition): Samsung Electronics America supplied smartphones for 740,000 Walmart store associates (2021); Whisk, acquired by Samsung Next in 2019 and now Samsung Food, added The Kroger Co. to its recipe-shopping service (2020); and Samsung hospitality televisions equip a hotel of IHG Hotels & Resorts (2026). No search for supply relationships was run, so this list is not exhaustive. The Shilla Duty Free, operated by Hotel Shilla, runs a Chanel boutique at Incheon International Airport; a retail channel is disclosed and not treated as a tie. Searches on December 5, 2026 for the Korean distributor or operator of each of the 40 fashion and apparel registry brands named no Samsung affiliate; The Shilla Duty Free lists several of these brands for sale, a retail channel disclosed and not treated as a tie. This screen did not search every registry brand with every agency of the Cheil network, so it is not exhaustive. Industries in which Samsung Electronics competes, or whose US companies are its device and network customers (telecom, media and streaming), were not selected for v0.44, nor were pharmaceutical manufacturers, among which a Samsung affiliate markets biosimilars. Samsung Electronics had no role in the design, conduct, analysis, or reporting of this work.

(Copied from v1.37 §11 as locked, with these changes: the opening on what is asked; the two passages on headphones, replaced by one sentence; the sentence on automation, left out. Both tests are also reported without the 12 brands of this study that have a declared agency tie. No ownership tie was found among the 115. A later search, on December 22, 2026, found agency work of the Cheil network for two more v0.44 brands, Ross Dress for Less and Burlington; neither is among the 115.)

**No early use.** No table, row or figure of this study is shown to a client, used in a paid diagnostic or quoted in a sales text before the study's paper and full table are public. After that, a client sees the whole category with the number of answers, never a single row.

**Financial interests.** The author is employed by Samsung Electronics America. Third System, his research entity, began offering paid brand diagnostics based on the AIAS measure in December 2026. A table of who gets a brand's buyer could be used in those diagnostics, so the author gains from clear results. The table itself carries both interests.

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects. No purchase is made and no brand is contacted. Brand names identify the brands. The table describes AI answers of one date and is no statement about any company's competitors, products or quality.

**Use of AI tools.** Anthropic's Claude (Opus 5.6) proposed the study and wrote this text, the scripts and the tests. Claude Fable 5.2, from the same vendor, gives a third of the answers. No person checked the code. A separate session of the same model reviewed the kit before the lock (`DEVIATIONS.md`, Entry 1).

---

## §8 Limits

1. Only brands that AI already names often are asked about. A small brand's case may differ.
2. Three models, search off, US English, asked through an API. With search on, a store's stock and prices could change the answer.
3. Two situations, written by an AI model. Why a brand is missing may matter: a closed store calls for a nearby one.
4. The comparator is the listed brand AI named most in v1.37. It isn't market share.
5. Premium spirits and pharmacies mix kinds of product and service. A cognac may be replaced by a cognac, which neither guess knows.
6. For services, v1.37's Google model was Gemini 4 Argon, since replaced by Carbon.
7. Rivals are often mutual: 52 of the 99 brands are in pairs where each is the other's rival, and there are 67 different rivals. So brands aren't fully independent. The run with whole categories resampled shows how much this matters.
8. One name per answer. A real assistant often gives several. "Reply with the name only" also discourages a refusal or a question back.
9. Saks Fifth Avenue is closing stores under bankruptcy. It stays in, and its row should be read with that in mind.

## §9 Cost

| Model | Calls | Tokens in | Tokens out: low / expected / high | $ per million, in / out | Low | Expected | High |
|---|---|---|---|---|---|---|---|
| claude-fable-5-2 (batch) | 460 | 60 | 132 / 200 / 451 | 4 / 20 | $1.32 | $1.95 | $4.26 |
| gpt-6-astra | 460 | 45 | 24 / 60 / 150 | 10 / 50 | $0.76 | $1.59 | $3.66 |
| gemini-4-carbon | 460 | 70 | 244 / 560 / 919 | 4 / 20 | $2.37 | $5.28 | $8.58 |
| **Total** | **1,380** | | | | **$4.46** | **$8.82** | **$16.50** |

**Where the tokens come from.** The answers are one name long, so hidden reasoning sets the cost. Low is what a yes-or-no answer used in v0.66 (466 to 468 answers a model). High is the 90th percentile of v0.46's "pick one brand" answers (72 a model) plus 10%; for GPT-6 Astra, which wasn't in v0.46, it is set by hand at 150 tokens. Expected lies between. Price pages and the date read are in `budget_v0_69.py`.

**Limits in the script.** Each request reserves its worst case before it is sent. The script pauses at $18 of recorded spend and never sends a request that could take spend past $20, approved or not. Only $2 lies between the two, and one GPT call reserves $1.68, so an approval past the pause buys very little.

## §10 Order of events

`LOCK_NOW.md` has the commands. After the tag, nothing in `prereg/` or `scripts/` may change, and the scripts check that. Later changes are dated entries in `DEVIATIONS.md`. Anything computed beyond this text is labelled post hoc.

**Stopping rule.** None on results. The collection ends when all calls are answered, or at the time or cost limit. Nobody reads or codes an answer before it ends.

**Change log.** r1, 2026-12-22: first full text, with the drafter's own hostile review (`DEVIATIONS.md`, Entry 0, Part B). The same day, before the lock: the changes of the independent review (Entry 1).
