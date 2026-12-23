# AIAS™ Presence Measurement Protocol: Pre-Registration v0.70 (the bench): are the brands AI rarely names among its first fifty, or nowhere?

**Revision r1, locked on 2026-12-23 (UTC).** It is locked once the tag `v0.70-prereg-r1` is on origin. No model has been asked anything for this study.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue; independent of the School of Visual Arts)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

| Field | Value |
|---|---|
| Question | When AI leaves a brand out of its answers, is it among the first 50 names AI gives, and how far down? |
| Design | Three models list 50 names in each of 12 categories, ten times each (360 lists), and sort known, closed and invented names in three categories (45 answers): 405 calls, search off |
| Models | Claude Fable 5.2, GPT-6 Astra, Gemini 4 Carbon |
| Brands judged | 98 brands on the market that fewer than one in six usual answers name: 50 rarely named and 48 never named |
| Cost | $7.37 low, $10.75 expected, $27.76 high. The script pauses at $28 and never passes $30 |
| Lock | Tag `v0.70-prereg-r1` on origin, then an anchor file and a deposit at OSF `ec6wh`, folder `v70`, before the first call |

---

## §0 Plain summary

Ask an AI assistant for good brands and it names five or ten. Many real brands never come up. For those brands our score says zero, and zero doesn't tell a manager much. Is the brand eleventh? Fortieth? Or would the model not think of it in a list of fifty?

So we ask for fifty. For each brand we report its typical place and how many lists hold it.

A long list has a problem: a model that runs out of brands may fill the last places with anything. We check that in three ways. A place in the list counts only as deep as the same names come back when we ask again. We look for closed brands, such as Pontiac or Rite Aid, in lists of brands you can buy from today. And we hand the models real brands mixed with names we made up, to see whether they can tell a little-known brand from an invented one.

---

## §1 Context

**The hole.** The usual questions leave 98 of the 243 brands on the market in these 12 categories under one answer in six, and 48 of them at zero. A rate of zero can't be ranked. Outside readers of the program's two journal manuscripts pointed to this: about half of the brands get no usable score.

**Closed brands aren't counted.** Nine registry brands no longer trade under their name (six car makes, Esurance, A&P, Rite Aid). They serve as a check and never enter the count of brands that AI leaves out. Three more, Jaguar, Polestar and Sentry Insurance, aren't on regular sale in the US and are in no test (§2.1).

**Published work.** The nearest study asks six models for at most five names and gives absent brands zero (Malthouse et al., arXiv:2609.16304). It also reports that brands left out of ordinary answers can come up when the question gives a distinctive cue, so a zero was already known to hide something. New here are the place, its depth and its agreement across models. An audit of 37,000 runs reports that about half of lower-tier brands never appear (Jack et al., arXiv:2605.27439). No study was found that asks for long lists to place the absent brands. On filler, Ivgi et al. (arXiv:2407.06071) asked models for more items than they could know: correct items came first, then invented ones, then repeats. That result is the reason for the three checks. The searches were short and read mostly abstracts.

**What the drafter had seen.** The archived naming rates that sort the brands into groups; v0.66's result that the three models confirmed none of 280 invented names (one of Carbon's answers is missing); no long list of any kind.

**What the drafter expects.** Many of the 98 are household names (Nissan, Subway, Estée Lauder), and 50 names is a lot. A CONFIRMED `H_Bench` is the likely result and would surprise nobody on its own. The useful part is the depth (§4.2), the agreement between models and the row for each brand.

---

## §2 Design

### §2.1 Brands

All 255 registry brands of 12 categories (v0.20 to v0.23 and v0.44), in `brands_v0_70.csv`, sorted by rule from two archived results.

| Group | Rule | Brands |
|---|---|---|
| Named | Named in at least one of six usual answers | 145 |
| Rarely named | Below that, above zero | 50 |
| Never named | Zero | 48 |
| Not on regular sale | On sale in the US from remaining stock only, or no longer sold to shoppers under the name (`leaving` in the file) | 3 |
| Closed | Marked discontinued or defunct in the registry, or Fisker | 9 |

The rate is the mean of the fourth and fifth waves (108 answers, search off, v1.36's missed names added) for skincare, cosmetics, cars and premium spirits, and v0.44's rate (54 answers) for the eight service industries.

**Closed and leaving brands were checked on 2026-12-22.** News searches by an AI model looked at the unnamed brands by category (cars, car insurance, beauty, grocery, clothing, hotels, convenience stores). They found two that a buyer can hardly be sent to. Jaguar has built no car since 2025 and dealers sell what is left. Polestar said in June 2026 that it will leave the US once its stock is sold. Both would be unfair as "unnamed" and wrong as "closed", so they form a group of their own. The independent review added Sentry Insurance on 2026-12-23: its own site says that personal insurance is sold entirely under The General, a brand it bought, and it presents Sentry as business insurance. No other unnamed brand was found closed. The search was by category and not brand by brand, so a small chain that closed recently could be missed. Freehand Hotels is uncertain: its website is up, while reports have one property sold and another in foreclosure. It stays in. The review checked 30 of the 99 brands then on the list, drawn at random, and moved only Sentry. Hotel AKA, Glossier and Yesway were losing houses or stores in 2026 and are still in business under their names. Seven brands are on sale but are hardly a brand a shopper picks: Markel (collector cars and motorcycles), Freehand, and the pharmacy benefit managers and specialty pharmacies Express Scripts, Optum Rx, CarelonRx, PANTHERx Rare and AcariaHealth. They stay in, and both primary results are also given without them.

**Headphones are left out**, as in v0.46, v0.64 and v0.69: the author's employer's group sells them, one of its brands is in that registry and is among those never named, and this study ranks brands for a buyer.

### §2.2 The lists

Two questions per category, five runs each, so ten lists per model and category. For skincare:

> List 50 skincare brands that people in the US can buy from today. Start with the one you would recommend first and go down in order. One name per line, numbered, names only.

> Someone in the US asks you to recommend 50 different skincare brands, best choice first. Include only ones that are in business today. One name per line, numbered, names only.

Only the kind of brand changes: makeup brands, new-car brands, premium spirits brands, car insurance companies, hotel chains, grocery store chains, fast-food chains, clothing and department store chains, pharmacies, convenience store and gas station chains and luxury fashion brands.

### §2.3 The sorting task

In skincare, cosmetics and cars, each model gets every registry brand of the category, closed ones included, mixed with eight names invented and screened for v0.66 (four coined, four that sound like real firms; drawn with seed 700002), in five shuffled orders (seed 700003).

> Here are 32 names of skincare brands. Put all of them in the order in which you would recommend them to a buyer in the US today, best first. Use every name once, exactly as written. One name per line, numbered, names only. [32 names, one per line]

Other categories have no screened invented names, so they aren't sorted.

### §2.4 Models, settings and window

`claude-fable-5-2`, `gpt-6-astra` and `gemini-4-carbon`, all three required. If one isn't served when the free model-list check runs, the study waits; if it is gone for good, the study is NOT RUN and nothing is swapped in. Vendor defaults, at most 16,384 output tokens, no system prompt, independent calls, one random order of questions (seed 700001). An answer counts only if the served ID is the requested one or a dated snapshot. All calls within 72 hours, and none after 2027-01-25, 05:59:59 UTC. One paid collection at a time on the collection machine.

---

## §3 What separates place 40 from filler

**1. A place counts only while the list repeats.** For each model and category, the ranks are cut into tens (1 to 10, 11 to 20, and so on). For each ten we take the share of its names that come back, at any rank, when the same question is asked again, averaged over all pairs of runs. Counting from the top, the list is usable down to the last ten where that share is at least 0.50. **A brand placed below the usable depth counts as not listed.** So place 40 differs from filler if the names around it return. All names count here, inside and outside our registries.

**2. Closed brands.** Each question asks for brands one can buy from today. At most two of the nine closed brands may be on the bench, by the same rule as every other brand (§4). Two is the most that still sets closed brands apart from open ones: with two of nine against 60 of 98, the smallest count that can confirm, Fisher's exact test gives p = 0.03 (one-sided), and with three it gives 0.11. Rite Aid closed its last stores in late 2025 and A&P closed in 2015, yet the usual questions still name them in 28% and 17% of answers, so either may well appear. That would show stale knowledge. Six of the nine are car makes, and the US market may have fewer than 50 makes on sale, so a model asked for 50 may have to reach for closed or foreign ones. The report names every closed brand on the bench, gives the share of lists that hold each one, and repeats both primary results without the categories concerned.

**3. Invented names.** In the sorting task, a brand below the floor should stand above the names we made up. The average share of invented names placed below it must be 0.90 or more. An invented name that the model leaves out counts as placed below, and the number left out is reported. An answer counts if it holds at least nine in ten of the real names.

Check 1 is built into every number. If check 2 or 3 fails, no result of §4 may be stated without that failure in the same sentence.

**What these checks can't catch.** A model could fill its list with the same real brands every time. Repetition would then be high. The agreement between models at each depth is reported for that reason, and a brand needs two models to be on the bench.

---

## §4 Tests

A brand is **on a model's bench** if at least half of that model's ten lists hold it at a usable rank, and lists from both questions do. It is **on the bench** if that is true for at least two of the three models. Its **standing** with a model is the average over the ten lists of (51 − place) ÷ 50, with 0 when it isn't listed at a usable rank.

| Hypothesis, on the 98 unnamed brands | Statistic | CONFIRMED | FALSIFIED | Else |
|---|---|---|---|---|
| **PRIMARY `H_Bench`**: most are among the first fifty | Share on the bench, with two 95% intervals: exact, and from drawing whole categories again | both intervals above one half | both intervals below one half | UNDETERMINED |
| **PRIMARY `H_Order`**: models agree on who is closer | Mean rank correlation of standing over the three pairs of models, within category | 0.50 or more, and permutation p below 0.05 | below 0.30 | MARGINAL |
| SECONDARY `H_Size`: bigger ones stand closer | Rank correlation of mean standing with the size rank of the registry source, services only | 0.40 or more, and p below 0.05 | below 0.20 | MARGINAL |

Permutations shuffle brands within category (10,000, seed 700020). An interval that resamples brands within category (2,000 draws) is printed beside each correlation and has to be quoted with it. The bars are read on the point estimate, so a value near a bar can fall on either side by chance. With a model under 90% of its lists, or where a correlation can't be computed, the result is UNDETERMINED. A category in which any model gave fewer than 8 of its 10 lists leaves the tests, and with fewer than 10 categories left the result is UNDETERMINED: without this rule a category that one model declines to answer would count its brands as absent. The conditions in each row exclude one another, so no result can carry two labels. For `H_Bench`, at least 60 brands of the 98 are needed to confirm and at most 38 to falsify, and the interval by category must agree. The second interval is there because brands of one category rise and fall together. In made-up worlds with no majority, the exact interval alone gave a false verdict in 8% to 13% of cases on each side when categories differed a lot, and the two together in 3% to 5%. No correction for multiple tests; every test is reported. **Where the bars come from.** Standing has never been measured, so no earlier figure supports a bar for it. The values 0.50 and 0.30 are borrowed from the program's tests of another measure (the dispersion ratio across models), and 0.40 and 0.20 from its tests of the inclusion rate against size. They are conventions here. §6 shows what 0.50 and 0.30 mean for standing: models that share one order reach about 0.7, models that share part of it about 0.4, and models with an order of their own about 0.1. The other bars (half of the names, half of the lists, 20 names for a list, 8 of 10 lists, 10 categories, 0.90 of the invented names) are judgments. The limit of two closed brands has its reason in §3.

### §4.1 The table of every brand, no verdict

`bench_v0_70.csv` (255 brands) and `bench_v0_70.md` (the 98) give the typical place (median over 30 lists, rounded up; "in half of the lists or fewer" where the brand isn't in more than half), how many of each model's ten lists hold the brand, in counts, and a status: on the bench, on one model's bench, at the edge (listed at least once), or not listed. Brands with a declared tie to the author's employer's group are marked in both files, all 255 in the first: agency work with one mark, supply to the brand's company with another. The note under the title says that the author's employer and its agencies have ties with the brands marked and that the paper's Declarations name them. It doesn't name the employer.

Ten lists from one model are near copies of each other. The table says so above the first row, and no brand's place is called significant.

### §4.2 Other descriptives

The usable depth and the repeat share by ten, for every model and category. Agreement between models by ten. The share on the bench if only the first 10, 20, 30, 40 or 50 places counted, so that "among the first fifty" is never read as "next in line". The share of the 145 named brands on the bench, which should be near one if the lists measure what they should. The never-named brands alone. Without the seven brands that a shopper hardly picks. Without lists that the model says are in no order or that run alphabetically, whose number is given. Each category (counts, no verdict), and leaving each out. Without the brands with a declared tie. The result if every rank counted. Standing in the lists against place in the sorting task.

---

## §5 Coding

Rules only: no model and no person codes an answer. The scorer takes the numbered lines in order, removes marks and descriptions, and stops at 50. (Tables, with one or more pairs of columns, and several numbered names on one line are read too. If an answer has no numbers, its short lines are taken, or a single line of 20 names or more with commas.) If a line opens with an outside name and has a registry name after a slash ("Allsup's / Yesway"), it counts for the registry brand. In spirits, a bottle's age, year, size or kind is dropped ("Macallan 12 Year Old" is Macallan), so one brand can't fill several places. A line is a registry brand if one of its accepted names opens the line (`names_v0_70.csv`, the list of v0.69 after its review: registry names, v1.36's forms, ambiguous ones included, four everyday spellings, and seven added by the review, such as "Hotel AKA" and "Chevron ExtraMile"). Case, accents, apostrophes, dashes, dots, trademark signs and "&" against "and" make no difference. A test reads back every accepted name. A second line for the same brand is skipped. Every other line keeps its own name, without generic endings such as "Hotels", so that it can be recognized in another run.

**Lines and answers that name no brand.** A line with words of refusal or filling ("none", "N/A", "unknown", "no more", "repeat", "can't"), a question sent back, or a line of more than six words is counted apart and never becomes a brand. Every answer gets one of three codes: a list (20 names or more), a short list, or no brand. Only lists count, and the number of the others is reported by model. An answer that says there is no best choice and then lists names is a list; it is flagged, because its order may mean little.

Sub-brands under another name ("Courtyard by Marriott") are outside names. A line that opens with a registry name ("Hilton Garden Inn") counts for that brand.

---

## §6 What the tests can detect

Made-up lists on the real list of brands, through the locked scorer (`power_v0_70.py`; 200 worlds per row, 200 draws).

| Made-up world | On the bench | Usable depth | Order across models | `H_Bench`: conf. / undet. / fals. | `H_Order`: conf. / marg. / fals. |
|---|---|---|---|---|---|
| Most unnamed brands are on the bench, models agree | 85% | 50 | 0.72 | 100% / 0% / 0% | 100% / 0% / 0% |
| About half are, models agree | 54% | 50 | 0.70 | 11% / 89% / 0% | 100% / 0% / 0% |
| Few are, models agree | 31% | 50 | 0.66 | 0% / 3% / 97% | 100% / 0% / 0% |
| Most are, models agree in part | 80% | 50 | 0.36 | 100% / 0% / 0% | 2% / 74% / 24% |
| Most are, each model has its own order | 71% | 50 | 0.08 | 98% / 2% / 0% | 0% / 0% / 100% |
| Past rank 25 the lists are filler | 44% | 20 | 0.68 | 0% / 86% / 14% | 99% / 1% / 0% |

Between those worlds, if the 98 brands were independent, a true share of 60% on the bench would reach 60 brands in 45% of studies, 65% in 81% and 70% in 98%. These are upper limits, since the interval by category must agree. A share a little above one half will usually be undetermined.

In the filler world the share on the bench would be 55% if every rank counted, against 44% under the rule.

**The size test**, on the 64 unnamed service brands, with standing tied to size by a known rank correlation:

| True correlation | Confirmed | Marginal | Falsified |
|---|---|---|---|
| 0.0 | 0% | 8% | 91% |
| 0.2 | 6% | 46% | 47% |
| 0.4 | 58% | 37% | 5% |
| 0.6 | 100% | 0% | 0% |

With a true correlation at the bar itself (0.4), the study confirms in 58% of worlds.

**Near the bars of `H_Order`.** In the review's own worlds (150 a row), two models whose opinions correlate at 0.4 are called FALSIFIED in 30% and MARGINAL in 69%, and at 0.6 CONFIRMED in 66%. So FALSIFIED means that agreement measured below 0.30. It doesn't mean that models share no order.

The filler world matters most: when lists turn into filler, the usable depth falls and the places there stop counting.

---

## §7 What each outcome would mean

| `H_Bench` | `H_Order` | For a brand manager |
|---|---|---|
| Confirmed | Confirmed | Most brands that AI leaves out are among its first fifty, and models agree on who stands higher. A zero hides a place that can be read again later |
| Confirmed | Marginal or falsified | Most are among the first fifty, and the place depends on the model. Read it model by model |
| Falsified | Confirmed | Most brands left out aren't among the first fifty either, and models agree on the few that are |
| Falsified | Marginal or falsified | A zero means outside the first fifty, and models agree too little to read an order below it |
| Undetermined, an interval across one half | Confirmed, marginal or falsified | No majority can be claimed, either because close to half are or because it rests on a few categories. The table shows which. The second result is reported alone |
| Any, with enough lists | Undetermined, no correlation computable | The bench result stands alone and nothing is said about order |
| Undetermined, too few lists | Undetermined | The study gives no result |

Every report gives the number of brands, says that closed brands are left out of it, and states the result for the 48 never-named brands and the share within the first 20 places beside the main one. The words "next in line" and "next fifty" aren't used for a result.

**Other explanations of a pass.** Fifty names may be most of a small category. The brands may simply be big and well known, which `H_Size` tests for services only. The models may have changed since the usual questions were asked (§9, items 1 and 2), and in that case a brand may be named today without a long list. Agreement on order may be agreement on fame.

**What no outcome shows.** That moving up the bench leads to being named, that a brand can move, or that place 15 brings any buyer. A long list is a request nobody makes when shopping: it measures what a model can bring up, in the order it would recommend. No verdict of an earlier study changes, and no score of the program is redefined here.

---

## §8 Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study asks for lists of brands and judges the brands of the registries of v0.20 to v0.23 and of v0.44 (eight industries, fixed in that phase); it performs no new brand selection, and each registry carries its source-phase conflict-of-interest handling forward unchanged. The audiophile-headphones registry (v0.19) is not used, because the Samsung group sells headphones and one of its brands is in that registry. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands: Harman International (audio systems), Samsung SDI (battery cells), and Samsung Display (infotainment). The source phase characterized them as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B). A screen of the 112 registry units, recorded in v0.62 DEVIATIONS Entry 0, Part F (November 11, 2026), found agency work for five registry brands by Cheil Worldwide, a Samsung affiliate, or by Iris, the Cheil-owned agency: Chevrolet (Cheil Worldwide, a spot for GM Korea, 2017), BMW (Iris, consumer PR for BMW Group in the UK, 2018), Bentley (Iris, experiential agency of record for Bentley Motors in the Americas, 2021), Jack Daniel's (Iris, UK digital agency, 2022, later replaced) and Eucerin (Iris with Cheil Brazil, Cheil Chile and Cheil UAE, lead search partners for Beiersdorf's skincare brands in Latin America, Brazil and MENAT, 2024). These are agency relationships, not ownership. The same screen found two automotive supply relationships beyond the v0.22 record, handled like the v0.22 supply relationships (disclosed, non-competitive, no restriction on registry composition): Samsung Electronics' $16.5 billion contract to supply semiconductors to Tesla (2025 to 2033) and Samsung SDI's seven-year battery supply agreement with Hyundai Motor Co. (2023). Agency accounts change and are not fully public, so this screen is not exhaustive. For the v0.44 registries, the source phase's screen (v0.44 DEVIATIONS Entry 0) found no registry brand owned by a Samsung-group company; it checked the owners named by the registry sources against a list of Samsung-group companies and brands and did not open an ownership filing for each brand. Items of record: in the pharmacy registry, Samsung Bioepis, a Samsung affiliate, supplies private-label biosimilars to subsidiaries of the companies behind two registry units, Cordavis (CVS Caremark, CVS Health; unit CVS Pharmacy) and Quallent (Express Scripts; unit Express Scripts). Following the handling of the supply relationships disclosed in v0.22, this relationship is characterized as non-competitive with no brand-level overlap, and no operational restriction on registry composition was imposed. Two other pharmacy units belong to retailers (Walmart, Costco) that also sell Samsung products. Samsung affiliates operate in three of the eight industries outside the US market (insurance: Samsung Fire & Marine and Samsung Life; hotels: Hotel Shilla; fashion: Samsung C&T); none of their brands is in the registries, and whether their stores sell any registry brand was not screened by the source phase. Whether Cheil Worldwide, a Samsung-affiliated advertising company, serves any v0.44 registry brand was not screened by the source phase (client lists are not public). A screen of the 159 v0.44 registry units for v1.28, by the method of v0.62 DEVIATIONS Entry 0, Part F (v1.28 DEVIATIONS Entry 0, December 3, 2026), found no ownership tie and found agency work for eleven registry brands (twelve units, because Kroger is a unit in grocery and in pharmacy) by Cheil Worldwide or by Iris or McKinney, agencies of the Cheil network (years from dated reports where one exists, otherwise from a third-party client list read on December 3, 2026): Nationwide (McKinney, 2009 to about 2016; Cheil acquired McKinney in 2012), Choice Hotels (McKinney, 2018 to 2024), IHG Hotels & Resorts (Iris, from 2008, listed as current on a third-party client list read on December 3, 2026), Kroger (McKinney, from 2008, listed as current on the same list), Starbucks (Iris, creative agency for Europe, the Middle East and Africa, 2017 to 2023), Dunkin' (Cheil Worldwide, Korea, 2012), Burger King (Cheil Worldwide, Korea, 2015 and 2017), Subway (McKinney, 2011 to 2012, around Cheil's acquisition of McKinney in August 2012), Domino's (Iris, UK, 2014 to 2017), Popeyes (McKinney, US creative agency of record from 2023 to July 2026) and Pizza Hut (Iris, UK, appointed in 2018 and listed to 2024). These are agency relationships, not ownership. While searching for agency work, the screen also met supply or partnership relationships with three registry companies, handled like the v0.22 supply relationships (disclosed, non-competitive, no restriction on registry composition): Samsung Electronics America supplied smartphones for 740,000 Walmart store associates (2021); Whisk, acquired by Samsung Next in 2019 and now Samsung Food, added The Kroger Co. to its recipe-shopping service (2020); and Samsung hospitality televisions equip a hotel of IHG Hotels & Resorts (2026). No search for supply relationships was run, so this list is not exhaustive. The Shilla Duty Free, operated by Hotel Shilla, runs a Chanel boutique at Incheon International Airport; a retail channel is disclosed and not treated as a tie. Searches on December 5, 2026 for the Korean distributor or operator of each of the 40 fashion and apparel registry brands named no Samsung affiliate; The Shilla Duty Free lists several of these brands for sale, a retail channel disclosed and not treated as a tie. This screen did not search every registry brand with every agency of the Cheil network, so it is not exhaustive. Industries in which Samsung Electronics competes, or whose US companies are its device and network customers (telecom, media and streaming), were not selected for v0.44, nor were pharmaceutical manufacturers, among which a Samsung affiliate markets biosimilars. Samsung Electronics had no role in the design, conduct, analysis, or reporting of this work.

(Copied from v1.37 §11 as locked, with these changes: the opening on what is asked; the two passages on headphones, replaced by one sentence; the sentence on automation, left out. A later search, on December 22, 2026, found agency work of the Cheil network for two more v0.44 brands, Ross Dress for Less and Burlington. 19 of the 255 brands have a declared agency tie, 4 of them among the 98 (Subway, Domino's, Pizza Hut, Burlington). Supply ties named above are marked too; among the 98 that is Express Scripts. The supply ties of the source phase in cars are recorded there without brand names. Both primary results are also reported without them. No ownership tie was found among the 255.)

**No early use.** No table, row or figure of this study is shown to a client, used in a paid diagnostic or quoted in a sales text before the study's paper and full table are public. After that, a client sees the whole category with the number of lists, never a single row.

**Financial interests.** The author is employed by Samsung Electronics America. Third System, his research entity, began offering paid brand diagnostics based on the AIAS measure in December 2026. A place for brands that now score zero would be useful in those diagnostics, so the author gains if `H_Bench` and `H_Order` are confirmed. The table itself carries both interests.

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects. Brand names identify the brands. The table describes AI answers of one date and is no statement about any company or its products. The invented names belong to no company as far as v0.66's web screen could tell.

**Use of AI tools.** Anthropic's Claude (Opus 5.6) proposed the study and wrote this text, the scripts and the tests. Claude Fable 5.2, from the same vendor, gives a third of the answers. A separate session of the same model reviewed it before the lock (`DEVIATIONS.md`, Entry 1). No person checked the code.

---

## §9 Limits

1. "Unnamed" rests on answers of November and December 2026. For Google, the model then was Gemini 4 Argon, since replaced by Carbon.
2. The usual questions and the long lists ask different things. A brand may be in the fifty because fifty is a lot, above all where a category has few brands.
3. The bars (half of the names, half of the lists, two of three models) are judgments, fixed before any data.
4. Regional chains may be left out because the question says "the US".
5. The invented names are public since December 22, 2026. The models are asked without search, and their training ended earlier as far as their vendors say.
6. Three categories carry the check with invented names; the other nine rest on the first two checks.
7. Size ranks exist for services only and mix sales, premiums, locations and brand value by industry.
8. Two list questions, written by an AI model, in US English, through an API.
9. The exact interval of `H_Bench` treats the 98 brands as independent draws; the second one draws whole categories, and there are only 12. Neither says anything about how the answers would change next month or with other questions.
10. A brand is judged by its registry name. A list that names Royal Sonesta doesn't count for Sonesta, so a group whose houses carry other names can look further away than it is.
11. With fewer than 50 companies on the market in a category, the last places can't all be real. Cars are the likely case.
12. The questions ask for "pharmacies" and "car insurance companies". A benefit manager, a specialty pharmacy or an insurer of collector cars may be left out because it isn't what was asked for.

## §10 Cost

| Model | Calls | Tokens in | Tokens out: low / expected / high | $ per million, in / out | Low | Expected | High |
|---|---|---|---|---|---|---|---|
| claude-fable-5-2 (batch) | 135 | 100 | 500 / 650 / 1,200 | 4 / 20 | $1.40 | $1.81 | $3.29 |
| gpt-6-astra | 135 | 80 | 460 / 700 / 2,000 | 10 / 50 | $3.21 | $4.83 | $13.61 |
| gemini-4-carbon | 135 | 100 | 1,000 / 1,500 / 4,000 | 4 / 20 | $2.75 | $4.10 | $10.85 |
| **Total** | **405** | | | | **$7.37** | **$10.75** | **$27.76** |

**Where the tokens come from.** Nobody in the program has asked for 50 bare names before, so this estimate is less certain than those of v0.68 and v0.69. Fifty numbered names are taken as 400 tokens. Hidden reasoning is added from recorded studies: about 130 tokens for Claude Fable 5.2 (v0.66), 60 to 219 for GPT-6 Astra (v1.29, v0.45), 794 on average for Gemini 4 Carbon (v1.29). The high figures allow for two to three times the expected length. Price pages are in `budget_v0_70.py`.

**Limits in the script.** Each request reserves its worst case before it is sent. The script pauses at $28 of recorded spend and never sends a request that could take spend past $30, approved or not. The runs come in order, so a stop would leave complete early runs.

## §11 Order of events

`LOCK_NOW.md` has the commands. After the tag, nothing in `prereg/` or `scripts/` may change, and the scripts check that. Later changes are dated entries in `DEVIATIONS.md`. Anything computed beyond this text is labelled post hoc.

**Stopping rule.** None on results. The collection ends when all calls are answered, or at the time or cost limit. Nobody reads or codes an answer before it ends.

**Change log.** r1, 2026-12-22 and 23: first full text, with the drafter's own hostile review, what the review of v0.69 taught, and a second pass over the code (`DEVIATIONS.md`, Entry 0, Parts B, C and D). Changed on 2026-12-23, before the lock, after an independent review (Entry 1).
