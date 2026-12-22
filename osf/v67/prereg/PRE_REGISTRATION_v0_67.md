# Pre-registration v0.67 (r1, locked): does inclusion in AI answers carry more than brand size?

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue), independent of the School of Visual Arts
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

**Status:** locked on 2026-12-22 (UTC) as r1 of the registration. No search request had been sent for this study, and no correlation between inclusion and size had been computed.
**Lock:** December 22, 2026: tag `v0.67-prereg-r1`, pushed, with a public deposit of the files in the lock manifest, before the first search request and before the scorer opens an archived answer.
**Cost:** $0. The model answers are archived, and the searches fit the SerpApi plan the author already has (section 5).

## 1. Question

The AIAS™ inclusion rate is the share of answers to open category questions that name a brand. It follows search interest and market tier, and both rise with brand size. None of the earlier studies held measured sales constant, so the simplest rival reading is still open: assistants name big brands, and the rate repeats what sales already say.

1. How closely does inclusion follow brand size?
2. Does inclusion still follow search interest once size is held constant?

Question 2 is the one that can answer the rival reading. Question 1 describes how strong the rival is.

## 2. Categories and units

A category enters only if a public, dated and citable table gives sales for each brand (sales of the company do not count), under one definition, for nearly every brand in the set. Two categories qualify. `SIZE_DATA_AUDIT.md` gives the reasons for the others.

| Category | Units | Size measure | Source | Scored before |
|---|---|---|---|---|
| Cars | 46 makes, every make in the table | US vehicle sales, 2025 | Automotive News Research & Data Center | 18 |
| Fast-food chains | 50 chains, the whole QSR 50 | US systemwide sales, 2024 | QSR magazine, QSR 50, 2025 edition | 21 |

Addresses: https://www.tvb.org/wp-content/uploads/2026/04/AutomotiveNews_AutoSales_FY25.pdf and https://www.qsrmagazine.com/story/the-2025-qsr-50-fast-foods-leading-annual-reportqsr-50-2025/.

The archived questions name no brand, so the answers can be scored for any brand in the category. Each table is therefore taken whole, and no brand is picked by hand. The five discontinued makes of the earlier car list and Fisker have no row in the sales table and are left out. The registries (`registries/cars.csv`, `registries/fast_food_chains.csv`) hold ranks, because the sources do not allow their tables to be copied. The analysis needs only ranks.

**Which units carry which question.** Question 1 rests on the 46 car makes alone. Question 2 uses all 96 units.

## 3. What was already known

The inclusion data exist, so this registers an analysis. It is blind only in the respects listed here.

**The 21 chains scored before.** The deposited results of the breadth study give each chain's inclusion rate, the rank correlation of inclusion with market tier among these chains (0.48), and the rank correlation with the chain's place in the same QSR 50 table used here (0.57). The paper reports the pooled versions over eight industries (0.56 and 0.60) and mean inclusion by tier. For these chains, question 1 has been answered.

**The 29 other chains.** The same file lists the names that fast-food answers gave most often outside the registry, with counts. Seven of the 29 are on it: Raising Cane's, Shake Shack, Whataburger, Five Guys, KFC, Jersey Mike's and Bojangles. Rough inclusion figures for them are therefore public.

**The 46 car makes.** Inclusion has been scored and published for 18. No comparison of car inclusion with sales was found in the car study's registration, paper or report. The other 28 were never scored. Question 1 is therefore open for cars, as far as that record shows, and cars carry it.

**Search interest.** Over 112 consumer brands, the 18 makes among them, inclusion and search interest in June 2026 had a pooled correlation of 0.43. Search data for the 18 makes exist for most of the weeks used here. None has been collected for the other 78 units. The archived files of the earlier study hold inclusion and search data for the same 18 makes, so their link could be worked out before this study. No car-only figure for inclusion and search level was found in that study's results file. It does report car-only figures for inclusion and later change in search.

**The drafter.** The rule for question 2 was chosen from simulated data and committed (5a17694b, December 22, 2026, 8:44 CT) before the drafter opened the chain-level results above. The pooled results had been read earlier. That commit holds sales figures and is not pushed, so outsiders cannot check its time. The registration's public time stamp comes from the tag and the deposit. Three headphone brands' inclusion values were seen by accident; headphones are not used.

## 4. Measures

**Inclusion.** The number of archived answers that name the unit, divided by the number of answers, with web search off. Cars use the waves of November 11 and December 3, 2026, together (6 questions, 3 models, 3 runs, 2 waves: 108 answers). Chains use the collection of November 24, 2026 (54 answers). The models are Claude Fable 5.2, GPT-6 Astra and Gemini 4 Argon. Names are matched as whole words against the aliases in the registries, which were written from the brand names without opening an answer. Common words are matched with their capitals (Ram, Mini, Subway). The aliases of the 21 chains are those already locked. The car aliases are new and may move a few scores of the 18 makes against their published values.

**Size.** The rank in the source table within the category.

**Search interest.** Google Trends, United States, all categories, web search, weekly, as a rank within the category averaged over the pulls.

- **Main window: Sunday, November 8, to Saturday, December 5, 2026.** These four weeks hold all three collection days (November 11, November 24 and December 3), so search and inclusion describe the same moment, as in the earlier studies. The window ends before the December holidays. It does contain Thanksgiving and Black Friday, which can lift both categories.
- **Sensitivity window: the 52 weeks from December 7, 2025, to December 5, 2026.** This matches the yearly basis of the sales figures and evens out the season. One request returns both windows, so it costs nothing extra.

The main window decides the verdict. If the two windows give different results for question 2, both are stated wherever the result is reported.

**From requests to ranks.** Each request returns values from 0 to 100, scaled to its own highest week. Neighboring bundles share one unit, and the ratio of that unit's yearly sums links them. If a link fails, units in earlier (larger) bundles rank above those in later ones. When Google answers that a request has too few searches to show, every unit in it counts as zero for that request. Ranks are expressed as a share of the units present in that pull, so a lost bundle does not move the others.

**Search terms.** A look-up returns suggestions with a title and a type, and no volumes. A suggestion counts when its title begins with the brand name and its type fits.

- **Fitting types.** For cars, a maker type, such as "Automobile make" or "Car company". For chains, a restaurant type, such as "Fast food restaurant" or "Pizza chain". A type such as "Car model" or "Food" does not count.
- **General types** such as "Company" or "Brand" count only for names with one clear meaning.
- **Order.** A fitting type with a title equal to the name comes first, then a fitting type, then a general type with an equal title, then a general type. Ties go to the order Google returned.
- **Two look-up names.** Checkers/Rally's is sent as "Checkers" and Church's Chicken as "Church's". This applies to the look-up only. If no topic fits Church's Chicken, its full name is searched.
- **Ambiguous names.** Eighteen names also mean other things. If the first look-up gives no fitting topic, a second and last one is sent under a name locked here:

| Unit | Second name | Unit | Second name |
|---|---|---|---|
| Ram | Ram Trucks | Chipotle | Chipotle Mexican Grill |
| Lincoln | Lincoln Motor Company | Subway | Subway restaurant |
| Dodge | Dodge automobiles | Jack in the Box | Jack in the Box restaurant |
| Genesis | Genesis Motor | Five Guys | Five Guys Burgers and Fries |
| Mini | MINI car make | Freddy's | Freddy's Frozen Custard |
| Lotus | Lotus Cars | Cava | Cava restaurant |
| Fiat | Fiat Automobiles | Domino's | Domino's Pizza |
| Mitsubishi | Mitsubishi Motors | Sonic Drive-In | Sonic restaurant |
| McLaren | McLaren Automotive | Checkers/Rally's | Checkers and Rally's |

- **When nothing fits.** An ambiguous name gets no search value and leaves the analysis. The bare word is never searched, because it would count other meanings. A clear name is searched as plain text.
- **The 18 makes scored before** keep the terms locked in the earlier study.
- **Last check, before any volume is requested.** The list of terms is committed. A topic whose title or type names a single model, another product, a place or a person is then removed, with the reason recorded, and the unit leaves the analysis. A removed topic is never replaced. The script refuses removals once a volume has been requested.

## 5. Search requests

| Step | Three pulls | Two pulls | One pull |
|---|---|---|---|
| Term look-up (78 units without a locked term) | 78 | 78 | 78 |
| Sizing pull, bundles of five linked by a shared unit | 25 | 25 | 25 |
| Main pulls, bundles matched by size | 75 | 50 | 25 |
| **Planned total** | **178** | **153** | **128** |
| Second look-ups, at most | 18 | 18 | 18 |
| Spare for repeats | 10 | 10 | 10 |
| Kept for the January 1 snapshot | 28 | 28 | 28 |
| **Allowance needed** | **234** | **209** | **184** |

The requests were planned for SerpApi's free plan (250 searches a month, 50 an hour). The author's account has a larger monthly plan, with 1,000 searches left when read on December 22, 2026, before the lock. The remaining allowance is read on the lock day with a free call that does not count (`acquire_search.py account`). The largest design that fits is used and recorded before the first request. The smallest design that works is one pull. With less than that, the study waits for the renewal, because dropping units would change the test. If the plan renews by January 1, the 28 need not be kept. The script reads the allowance again before each step and does not start a step it cannot finish. If the allowance runs short after the start, the last pull is dropped.

**Failed requests never end the study.** A request is tried up to three times in a run. If it still fails, the step is run once more, with up to three more tries. All failed tries are kept. After a second failed run:

- a look-up counts as having no suggestions, and the rule above applies;
- a sizing bundle is passed over, and its new units are bundled last, in alphabetical order;
- a bundle of a main pull is missing in that pull, and its units use the other pulls.

A main pull is closed once the next one starts.

Main pulls are at least 24 hours apart. The script waits 75 seconds between requests.

## 6. Analysis

Every variable is ranked within its category, with ties given their average rank, and centered. Correlations pool the categories in use. Intervals are 95% percentile bootstrap intervals (10,000 draws) that resample units within category and rank them again. Seeds: 960001 (question 1), 960002 (question 2), 960003 (secondary). The scoring runs once.

### Question 1, on the 46 car makes

The statistic is the rank correlation of inclusion and sales.

- **Met:** 0.40 or more, with an interval above zero. Market tier had to reach 0.40 in the breadth study.
- **Failed:** below 0.20.
- **Between:** anything else.

The share of the order that size explains is reported as the squared correlation divided by the reliability of inclusion (0.72, the generalizability coefficient already reported for the same design; 0.60 and 1.00 are shown too). Its interval is widened for error in sales: the lower end treats sales as a perfect measure of size, and the upper end divides again by 0.80. Size explains "most of it" when the whole interval is above one half and "less than half" when the whole interval is below. In simulation this share stayed unresolved in more than nine samples of ten unless size mattered very much or very little. It should be read as an estimate with a wide interval.

### Question 2, on all 96 units

The statistic is the partial correlation of inclusion and search interest with size held constant, corrected for error in the size measure. A partial correlation can stay positive only because the control is measured with error (Westfall and Yarkoni 2016, https://doi.org/10.1371/journal.pone.0152719). The correction divides the two correlations that involve size by the square root of an assumed reliability of 0.80.

- **Passed:** the interval of the corrected partial lies above zero.
- **Ruled out at 0.20:** its upper end is below 0.20.
- **Inconclusive:** anything else. This includes the case where the correction cannot be computed in more than 5 percent of draws.

A result that meets both of the first two conditions counts as passed. A pass is graded.

- **Firm:** the interval also lies above zero at an assumed reliability of 0.70.
- **Holds only if sales measure size well:** it does not.

**The headline of any pass is the flip point:** the lowest reliability at which the interval still lies above zero, given in the same sentence as the result.

Reported beside it, with no verdict: the uncorrected partial with its interval and one-sided permutation p-value, and the corrected partial at every reliability from 1.00 to 0.50 in steps of 0.05. A result of "ruled out" also reports the uncorrected interval, since the correction overshoots when sales are a good measure.

### How the rule was chosen

The rule of draft r0 tested the uncorrected partial. It passed too often when size drove nearly everything, so 20 candidate rules were compared on simulated data (`scripts/rule_tradeoff.py`). Each candidate assumed a reliability (1.00, 0.90, 0.80 or 0.70) and set a bar for the estimate (0 to 0.40).

The selection rule was written before the run. Keep the candidates whose highest false-pass rate over 24 null worlds has an upper 95% limit of 10 percent or less, with sales at a true reliability of 0.80. Among those take the highest average power. On a tie within one point take the lower bar. In the null worlds search adds nothing beyond true size; size and search correlate at 0.4 to 0.8, size drives inclusion weakly to almost completely, and few or most units are never named.

| Assumed reliability | Bar | Highest false-pass rate | Average power | Highest false-pass rate if the truth is 0.70 |
|---|---|---|---|---|
| 1.00 | 0 | 92% | 94% | 99% |
| 1.00 | 0.40 | 38% | 56% | 72% |
| 0.90 | 0 | 44% | 89% | 86% |
| 0.90 | 0.40 | 13% | 50% | 47% |
| **0.80** | **0** | **4%** | **79%** | **32%** |
| 0.80 | 0.30 | 4% | 68% | 31% |
| 0.80 | 0.40 | 2% | 42% | 18% |
| 0.70 | 0 | 2% | 58% | 3% |

Average power covers six worlds with a true partial between 0.24 and 0.56. All 20 candidates are in `prereg/rule_tradeoff.json`. Raising the bar alone never brought false passes under 10 percent. Bars of 0.10 and 0.20 gave the same result as 0 at a reliability of 0.80, so the interval does the work and the lower bar was kept.

**Is 0.80 a fair value?** It is an assumption. A second measure of size could estimate it, but none was found for cars. Two checks on the size data alone speak to it. Car ranks in 2024 and 2025 correlate at 0.99, so the ranking itself is steady. For the 50 chains, sales and number of outlets correlate at 0.79 (95% interval about 0.66 to 0.88), so a value of 0.70 is not excluded. No comparable check exists for cars. The false-pass limit holds only while the true value is about 0.80 or higher. At 0.70 the rule passes falsely in up to about a third of samples in the worst world (32% in this run, 31% and 35% in the review's), and the firm grade in up to about 4%. Draft r1 gave 19 percent here because it tried only milder worlds; the review found the error, and a new run over all 24 worlds confirmed it.

### What the study can detect

Simulated data, 1,000 samples per row, search and size correlated at 0.6. "At 0.70" to "at 1.00" is the true reliability of sales.

| True partial | Passed at 0.70 | Passed at 0.80 | Passed at 0.90 | Passed at 1.00 | Firm at 0.80 | Ruled out at 0.80 |
|---|---|---|---|---|---|---|
| 0.01 | 5% | 2% | 1% | 0% | 1% | 37% |
| 0.14 | 32% | 19% | 10% | 3% | 8% | 6% |
| 0.23 | 66% | 46% | 30% | 15% | 21% | 1% |
| 0.29 | 78% | 61% | 44% | 25% | 33% | 0% |
| 0.35 | 88% | 77% | 58% | 37% | 43% | 0% |
| 0.41 | 95% | 88% | 74% | 55% | 58% | 0% |
| 0.56 | 99% | 98% | 93% | 83% | 78% | 0% |

Power reaches 80 percent at a true partial of about 0.36. If sales are a better measure than assumed (0.90), the correction overshoots and the figure is about 0.44. The firm grade needs more: 58% of samples reach it at a true partial of 0.41 and 78% at 0.56. If sales measure size without error, a true partial of 0.24 is wrongly ruled out in about 6% of samples. The price of the safer rule is that a modest link beyond size will probably come out inconclusive. For question 1, a true correlation of 0.59 meets the bar in 87 percent of samples.

### Secondary analyses, without verdicts

1. The 57 units never scored in a study, for both questions.
2. Each category alone, for both questions.
3. The three standing questions and the three others apart. One fast-food question asks which chains are popular, which comes close to asking for size. The last three car questions ask about heritage, affluent buyers and iconic identity.
4. The 52-week search window.
5. Without the 25 units whose sales the sources mark as estimates.
6. Without the 11 units with an agency tie to a Samsung affiliate.
7. The lowest and highest corrected partial when one unit is left out.
8. Without the units whose mean weekly index in the main window is 3 or lower, where rounding hides the order. They are named, and their number is reported by category.

### Small samples and missing data

A unit with no search value in all of the pulls used leaves the analysis and is named. A unit with a value in some pulls uses those. Question 1 is labeled exploratory with fewer than 40 complete makes. Question 2 is labeled exploratory with fewer than 80 complete units or fewer than 35 in either category. The share of units that no answer names is reported by category.

## 7. What each outcome would mean

| Question 2 | Reading |
|---|---|
| Passed, firm | In these two categories inclusion shares something with search interest that US sales do not carry, and error in sales is unlikely to explain it. |
| Passed, holds only if sales measure size well | The same link appears, but brand size remains a possible explanation if sales measure size at a reliability below the flip point. |
| Ruled out at 0.20 | Whatever inclusion shares with search beyond size is small. The brand-size reading gains support here. |
| Inconclusive | The question stays open, and the interval says how open. |

Question 1 sets the tone. If it is met, inclusion does follow size among car makes and the rival had to be tested. If it fails, sales account for little of the order there.

No outcome shows that inclusion causes sales or that sales cause inclusion. Search interest is itself moved by advertising and news. The results cover two US categories and three models.

**Label.** Both tests are registered before their analysis on inclusion data that already exist. Papers must say which scores were known (section 3).

## 8. Limits

1. The car questions do not mention the United States, and size is US sales. A make that sells mostly elsewhere looks small here.
2. Fast-food sales are for 2024, and the answers date from November 2026.
3. Fifteen car figures and ten chain figures are estimates by the sources. Mercedes-Benz is retail only.
4. The QSR 50 is a top-50 list, so its range of sizes is cut at the bottom. Chains outside it that answers name are not scored.
5. The intervals resample brands and treat questions, runs and models as fixed.
6. Searches include owners and people looking for the nearest branch, which ties search to size.
7. If sales measure size with a reliability of 0.70, false passes can reach about a third. The firm grade is meant for that case.
8. The correction treats error in sales as random. Unit sales understate makes with high prices or large sales abroad, and those makes may also be searched and named more. Such error works like a lower reliability and may not stop at 0.70.
9. Half of the car questions ask about prestige, which favors makes that sell few cars.

## 9. Before the lock

`LOCK_STEPS.md` lists the steps in order. Done: second reading of both tables, terms pages, conflict-of-interest screen, search script with a dry run, draft manifest. The independent review of r1 is closed in this draft. The study number is v0.67 (v0.66 is another study of December 22, 2026).

## 10. Declarations

**Conflict of interest.** The author is employed by Samsung Electronics America (Director, Corporate Brand Creative and Governance). Samsung had no role in this work. From the locked declaration of the automotive study, on the 18 makes scored before: "Samsung subsidiaries hold tier-2/3 component supply relationships with several brands in the v0.22 registry: Harman International (audio systems) supplies Mercedes-Benz, BMW, and other premium automotive OEMs; Samsung SDI (battery cells) supplies BMW (i-series), Volkswagen Group brands including Bentley and Porsche (Stellantis-adjacent platforms), and others; Samsung Display (infotainment) supplies Mercedes-Benz and BMW. Tesla and Polestar also have tangential Samsung-component exposure at the parts level. These are non-competitive supply relationships; Samsung Electronics America does not produce or market passenger car brands and has no brand-level competitive overlap with any v0.22 registry entry. The COI was screened and documented in DEVIATIONS Entry 0 (Part B) of the pre-registration module; no operational restriction on registry composition was imposed." The later screen of November 11, 2026 found agency ties for Chevrolet, BMW and Bentley and supply contracts with Tesla and Hyundai. The 57 new units were screened on December 22, 2026 (Entry 0 in `DEVIATIONS.md`). None was found to be owned by a Samsung company. Six units have or had an agency in the network of Cheil Worldwide, a Samsung affiliate. McKinney was named agency of record for Little Caesars in November 2019 and was Popeyes' US creative agency from April 2023 until 2026. Iris worked in the UK for Mini (from 2012; global campaigns and public relations were still with it in 2016, and UK consumer public relations in 2018), Domino's (2012 to 2017), KFC (from 2017; it declined to compete again in 2021) and Pizza Hut's delivery business (from 2018). A second search the same day, for another study, found two more among the chains scored before: Starbucks (Iris, Europe, the Middle East and Africa until August 2022; Asia Pacific from November 2017, end not found) and Burger King (Cheil Worldwide, campaigns in South Korea in 2015 and 2024). Cheil has held a stake in Iris since November 2014. These are agency relationships, and none involves ownership. Samsung companies supply, or have agreed to supply, many of the car makers. Samsung Electronics also sells menu screens and kiosks to restaurants. No unit was removed; question 2 is also reported without the 11 units that have an agency tie.

**Financial interest.** Third System, the author's research entity, began offering paid brand diagnostics based on this measure in December 2026.

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects.

**Use of AI tools.** Claude (Anthropic) wrote this registration. Claude Opus 5.6 searched the public sources and drafted the text, the registries, the scripts and their tests, and a separate Claude session reviewed them. On December 22, 2026, the author approved locking and running the study from a short description of the plan. He did not check the text, the registries or the code himself.
