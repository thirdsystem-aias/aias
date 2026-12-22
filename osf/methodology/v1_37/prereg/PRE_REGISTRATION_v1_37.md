# AIAS™ Methodology: Pre-Registration v1.37 (rival sets): which brands AI names together, and whether brand size explains it

**Revision r1, written on 2026-12-22 for the lock.** It is locked once the tag `v1.37-prereg-r1` is on origin. The first draft carried the provisional name `rival-sets` (r0, commit `08d69db0`, branch `archive-studies-prereg`).

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue; independent of the School of Visual Arts)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

| Field | Value |
|---|---|
| Type | Re-analysis of archived answers. No model call, no new data, $0 |
| Data | 2,268 answers to buying-situation questions: 13 categories, web search off, December 2026 |
| Scorer | `scripts/score_v1_37.py`, tested on made-up data only |
| Lock and run | `LOCK_NOW.md`. The run needs the tag on origin and the anchor file, and happens once |

## 0. In plain words

When someone asks an AI assistant what to buy, the answer names several brands side by side. Those are the brands a buyer compares. This study asks who ends up next to whom.

Buyer research describes a pattern for people. Brands share their buyers with other brands mostly in line with the size of those brands, so everybody shares most with the leader. That is the Duplication of Purchase law. On top of it sit a few groups of brands that share more than size predicts. They're called clubs here.

Part of that pattern would appear in AI answers even if every brand were named independently of the others: a brand that is named often will often be named next to you. So a good fit to size is the starting point, and the news is in the departures from it. Do particular brands keep turning up together more than their size explains? Do the same ones do it when the questions change? If they do, a brand has real AI rivals to know about. If the clubs change with the question, a competitor list read from one set of questions doesn't carry to another.

No earlier study in the program has looked at which brands are named together.

## 1. Question and lineage

- **RQ1.** How much of who appears together needs nothing beyond how often each brand is named?
- **RQ2.** Do the departures from size repeat on a different set of buying situations?
- **RQ3.** In the categories with price tiers, are brands of one tier named together more than size predicts?

**The law.** Ehrenberg, Uncles and Goodhardt (2004) and Dawes (2008) are sources for the law in human panels. No human benchmark number is used in any rule below.

**The nearest work on AI answers.** Żatuchin (2026) tested, on 50 brands in five industries, whether pairs of brands are named together more or less often than their naming counts and list lengths imply, and found that a minority of pairs are. That study, as far as the program's reading of it goes, doesn't ask how much of the pattern brand size explains, or whether the same pairs return under a different set of buying situations. Those are the two questions here. The reading was automated and partial (section 9).

**In the program.** The answers come from two Coverage studies: v1.29 (González Castro, 2026a) for products and v1.28 (González Castro, 2026b) for services. Two others used pairs of brands for other questions: which of a pair comes first (v1.16), and which is described more warmly (v1.21).

## 2. What has already been seen

**Known before this registration.**

1. Every brand's naming rate and Coverage score on these answers (v1.28, v1.29).
2. In the product categories, Coverage did not carry from one set of situations to the other: the correlation was 0.02 (v1.29, FALSIFIED). This makes it more likely that rivals change with the question too.
3. On these same answers, two runs of one question share far more brands than two different questions do. The gap in Jaccard overlap is 0.42 on set A of the products and 0.22 on set B (v1.29), and between 0.27 and 0.51 in the eight service industries (v1.28). An earlier collection gave 0.41 (v1.12). v1.29 also published the overlap between the paired situations of each cue type. So it is known that questions change which brands are named. These figures are averages over whole lists. They don't say which pairs of brands drive them.
4. On other answers, which brand of a pair comes first (v1.16) and which is described more warmly (v1.21), as program-level correlations.

**Counted for this registration, one brand at a time.** How many brands reach the naming floor, before the floor was chosen. After that, an independent review counted how often some brands appear in these answers only under a short form. The largest counts were e.l.f. Cosmetics (73 answers), NYX Professional Makeup (53), MAC Cosmetics (51), Milani Cosmetics (20) and ZMF Headphones (18). The rule of section 3 was chosen knowing that short names matter here. Its list of forms was written for another study and wasn't changed after these counts.

**Answer text seen by the drafter.** While listing file formats, the first few words of one answer from each of five collections (none of them in these data), and one full May 2026 answer about a single spirits brand, also not in these data.

**The matching check v1.36.** It applies the same list of forms to other answers, those of the program's fourth and fifth waves. When this text was written it had no tag and no result, and its rules had been tried on the third wave only. None of that touches these answers. If it runs first, an entry in `DEVIATIONS.md` says so and states what had been seen.

**Not seen, and not found in the record:** any count of two brands named together in these answers, any fit of the law, any club, any list of rivals. The search was by keyword, over the study documents, papers and scripts on local branches. The independent review also formed no pair on real answers.

**The author.** On record: a message of his of December 22, 2026 quotes the v1.29 result of item 2, and on December 6 he said he had seen the results of v1.26, an earlier collection with the same product situations. The record doesn't say whether he has looked at which brands appear side by side.

## 3. Data

| Block | Categories | Situations | Answers per category |
|---|---|---|---|
| Products | headphones, skincare, cosmetics, cars, premium spirits | set A: 14; set B: 14 others | 252 |
| Services | car insurance, hotels, grocery, fast food, clothing stores, pharmacies, convenience and fuel, luxury fashion | set A: 7; set B: 7 others | 126 |

Each question was asked three times to each of three models: Claude Fable 5.2 and GPT-6 Astra in every category, with Gemini 4 Carbon for products and Gemini 4 Argon for services. In the product block, two different AI authors wrote sets A and B, and the second never saw the first. In the services block, A and B are the two halves of one set, with one situation per cue type in each half. The control questions, which name no situation, are left out.

All inputs are read from git at fixed commits and checked by SHA-256 (`scripts/pins.json`).

**Names.** In headphones, skincare, cosmetics and cars, the published coding accepts only the full registry name. Brands written in a short form in the same answers are missed together, and would then look like a club. This study therefore uses a **corrected coding** as primary, for the tests and for the rival table. It takes the published coding and adds a brand when the answer holds:

- the registry name in another typography (another dash, space, apostrophe or accent), or
- a form that points to that brand alone, from a fixed list ("NYX", "e.l.f.", "Mercedes", "ZMF").

These are classes 1 and 2 of the matching check v1.36, with its rules and its list of 95 forms copied unchanged (`prereg/forms_v1_36.csv`, from commit `04843738`). Ambiguous forms on that list, "MAC" and "Armani" among them, are never added. Nothing is removed from the published coding, and nobody decides a case. If v1.36 later changes its list, this study keeps the copy it locked. The services keep their published coding, which already accepts short forms from their own registries. The rule adds 190 namings to 11,972 (1.6%).

Every test and the rival table are also printed on the **published coding**, side by side.

**Naming floor.** A brand enters RQ1 and RQ3 if it is named in at least 10% of its category's answers. It enters RQ2 if it is named in at least 10% of the answers of set A and also of set B. On the corrected coding that leaves 152 brands for RQ1, and 126 brands and 576 pairs for RQ2 (125 and 571 on the published one). Every category keeps at least five brands.

## 4. Measures

**Size-only expectation.** Within each model, two brands are expected together in proportion to the product of their naming rates. The expectation is summed over models and multiplied by one constant per category, as in the Duplication law. Size is taken within model because two brands would otherwise look like rivals only because one model likes both.

**Fit.** For every ordered pair, the share of brand i's answers that also name brand j is compared with its size-only value. The fit is R² over the pairs of a category. It can be negative.

**Pull.** For every pair, the log of observed over expected co-naming, with 0.5 added to both. Each brand's general tendency to appear in company is then removed (additive brand effects). What is left says which particular brands attract or avoid each other beyond size.

## 5. Tests and bars

| Test | Statistic | Confirmed | Falsified |
|---|---|---|---|
| **H1 (primary): naming rates alone describe most of who appears together** | median R² over categories | 0.70 or more | 0.40 or less |
| **H2 (primary): clubs repeat on other situations** | reliability of the pull, set A against set B | 0.50 or more, and p below 0.05 | below 0.30 |
| H3 (secondary): clubs are price tiers | same-tier over cross-tier pull, as a ratio | 1.5 or more, and p below 0.05 | below 1.2 |

Between the bars the result is MARGINAL. Point estimates decide, unrounded.

- **H1** needs nine categories with at least five brands, otherwise UNDETERMINED. Brand size is the naming rate in these same answers, so brands named independently of each other would also give a high R² (0.76 to 0.91 in the made-up worlds of section 7). CONFIRMED is therefore what chance company would give too. It isn't evidence of a law at work, and no report presents it as a finding. A lower value is the news: something beyond naming rates decides who appears together. R² also falls when brands have similar naming rates, so it is reported beside the spread of those rates.
- **H2** correlates the pull of the same pairs in sets A and B, with ranks centred within category and pooled. The value is stepped up to the full set of situations by the Spearman-Brown formula, with the program's bars for split halves (v1.14). The p-value shuffles brand labels within category, 10,000 times, seed 137001. Nine categories are needed.
- **H2 has a companion number with no verdict:** the same reliability when the same questions are asked again (runs 1, 2 and 3). At 0.50 or more, a falsified H2 is labelled "clubs made by the question". Below 0.50, it is labelled "no repeatable clubs".
- **H3** uses headphones, skincare, cosmetics and cars, whose registries fixed their tiers in earlier phases. 10,000 shuffles, seed 137002.
- No correction for multiple tests, as in the rest of the program. Every test is reported.

## 6. What each outcome means

| H1 | H2 | Reading | For a brand manager |
|---|---|---|---|
| Confirmed | Confirmed | Naming rates give most of the pattern, and the departures are clubs that repeat, a pattern also described for human buyers | Track the most-named brands and your club |
| Confirmed | Falsified, no repeatable clubs | Nothing beyond naming rates is needed, and no strong clubs were found | A custom list of AI rivals adds little to the list of most-named brands |
| Confirmed | Falsified, made by the question | Naming rates give most of it, and the departures change with the question | The same, and check the questions that matter to you |
| Falsified | Confirmed | AI keeps its own stable map of rivals | Find your club. Naming rates are the wrong benchmark |
| Falsified | Falsified, made by the question | The question sets the rivals | Don't read AI rivals from one set of questions |
| Falsified | Falsified, no repeatable clubs | Neither account works | No claim about rivals from these data |

The last row is unlikely to occur. It is kept for completeness. A MARGINAL or UNDETERMINED result on either test leaves the two to be reported apart, with no joint claim. A falsified H2, under either label, rules out strong clubs only: weak ones read falsified in 98% of made-up worlds. MARGINAL is what medium clubs mostly give, so it is never read as "no clubs". Every report says both.

**Expectation, stated so it can be wrong.** H1 between the bars or below, H2 below 0.50 with the label "made by the question", and H3 confirmed.

**Consequence.** None for the AIAS score. This study proposes no component, opens no gate and changes no earlier verdict. No bar, floor or form is revised after the run.

## 7. What the test can detect

Made-up worlds went through the locked scorer (`prereg/power_v1_37.json`; 200 worlds per row, 199 shuffles instead of 10,000).

| Made-up world | Same-tier ratio | H1 median R² | H1 confirmed | H2 reliability | H2 confirmed | H2 falsified | H3 confirmed |
|---|---|---|---|---|---|---|---|
| No clubs, naming rates only | 1.00 | 0.82 | 100% | 0.01 | 0% | 100% | 0% |
| No clubs, each model has favourites | 1.00 | 0.91 | 100% | 0.00 | 0% | 100% | 0% |
| No clubs, some lists longer | 1.00 | 0.76 | 92% | 0.02 | 0% | 100% | 0% |
| No clubs, fixed list length | 1.00 | 0.88 | 100% | 0.01 | 0% | 100% | 0% |
| No clubs, three names missed together | 1.00 | 0.82 | 100% | 0.02 | 0% | 98% | 0% |
| Clubs redrawn for each question set | 1.00 | 0.65 | 14% | 0.01 | 0% | 100% | 0% |
| Stable clubs, weak | 1.24 | 0.78 | 92% | 0.14 | 0% | 98% | 0% |
| Stable clubs, medium | 1.73 | 0.59 | 4% | 0.44 | 22% | 4% | 100% |
| Stable clubs, strong | 2.14 | 0.42 | 0% | 0.61 | 90% | 0% | 100% |

H2 was never confirmed in the 1,200 worlds without stable clubs. H1 was confirmed in most worlds with no clubs at all, which is why a confirmed H1 is no finding. Strong clubs, where same-club brands appear together about twice as often as cross-club ones, confirm H2 in 90% of worlds. Medium clubs (about 1.7 times) confirm it in 22% and mostly read MARGINAL. Weak ones (about 1.2 times) read falsified, so "no repeatable clubs" means no strong ones, and every report says so. The worlds rate 92 to 150 brands in H2 at the median, around the 126 available.

## 8. Reported beside the tests, with no verdict

- **The published coding, and v1.29's coding before its apostrophe fix:** all three tests on each.
- **Sensitivities for H1 and H2** on the corrected coding: without the 18 units with a declared tie to the author's employer's group; each category left out; each model family alone; size pooled over models; a 5% floor. 2,000 shuffles. A verdict that changes is marked.
- **Products and services apart** for H2, because their sets A and B were built differently. Each block alone is thin.
- **95% intervals** for H1 and H2, resampling situations within set (500 resamples, seed 137003). They don't cover the choice of models or categories. In one made-up world, run on the r0 scorer, the H2 interval sat low around its estimate, because a resampled set repeats some situations and loses others.
- **Company inside one question:** co-naming within a run against co-naming across runs of the same model and question.
- **The rival table:** for each brand, up to three brands closer than size predicts and three further, listed only when both sets agree on the direction. The corrected coding is primary and the published coding is printed beside it.

Only counts and derived figures are published. No answer text is released. Brand names are used to identify the brands. The rival table describes AI answers from December 2026 and is no statement about any company's competitors, products or quality.

## 9. Limits known now

1. Only registry brands are seen. A rival outside the registry is invisible, so the clubs are clubs within our lists.
2. The corrected coding is a floor. MAC Cosmetics, whose short form is ambiguous and stays out, is still missed in about 50 answers. L'Oréal Paris written as "L'Oréal" stays out too. Rows of the rival table with those brands are read with that in mind.
3. Three models, web search off, US English, one month, asked through an API. The two blocks are never pooled within a category.
4. AI models wrote the situations. No person reviewed the second product set.
5. Answers have a limited length, so naming one brand can crowd out another. The category constant absorbs the average crowding only.
6. Brand size here is size inside AI answers. The study says nothing about market share.
7. Being named together is not competing for the same buyer.
8. Sets A and B are different questions to the same three models. A repeat across them says the clubs hold across questions for these models. It says nothing about other models or later versions.
9. Each half of the services block holds one situation of every cue type, so for services "other situations" means other situations of the same types.
10. Some brands sit in two categories (Rare Beauty and Kroger, for example), so the categories aren't fully independent.
11. Żatuchin (2026) was read by an automated reader and only in part. Dawes (2008) was read as an abstract, and of Ehrenberg, Uncles and Goodhardt (2004) only the reference was checked. The papers are read in full before any manuscript of this study describes them further.

## 10. Order of events

1. Lock, tag, push, anchor file and OSF deposit, on the author's go (`LOCK_NOW.md`).
2. `score_v1_37.py --run`, once. It refuses without the tag on origin, if any locked file differs, without the anchor file, or if a result exists.
3. Any later change is a dated entry in `DEVIATIONS.md`. Anything computed beyond this text is labelled post hoc.

**Change log.** r0, 2026-12-22: first draft. r1, same day, after an independent review: short names handled by v1.36's locked rule; the overlap results already seen on these answers added; H1's wording corrected; the nearest study and sources for the law added; the models named; the guard extended to the input file and its pins; seeds renumbered; limits 2 and 8 to 11 added. A companion draft on how AI describes brands (`told-apart`) was dropped after the same review and not run.

## 11. Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study re-analyses archived answers about the brand registries of v0.19 to v0.23 and of v0.44 (eight industries, fixed in that phase); it collects no answer and performs no new brand selection, and each registry carries its source-phase conflict-of-interest handling forward unchanged. Three items of record apply to the omnibus registries. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands: Harman International (audio systems), Samsung SDI (battery cells), and Samsung Display (infotainment). The source phase characterized them as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B). In the audiophile-headphones registry, AKG was substituted with Denon before the v0.19 pre-registration lock because AKG's parent, Harman International, is a Samsung subsidiary. Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. A screen of the 112 registry units, recorded in v0.62 DEVIATIONS Entry 0, Part F (November 11, 2026), found agency work for five registry brands by Cheil Worldwide, a Samsung affiliate, or by Iris, the Cheil-owned agency: Chevrolet (Cheil Worldwide, a spot for GM Korea, 2017), BMW (Iris, consumer PR for BMW Group in the UK, 2018), Bentley (Iris, experiential agency of record for Bentley Motors in the Americas, 2021), Jack Daniel's (Iris, UK digital agency, 2022, later replaced) and Eucerin (Iris with Cheil Brazil, Cheil Chile and Cheil UAE, lead search partners for Beiersdorf's skincare brands in Latin America, Brazil and MENAT, 2024). These are agency relationships, not ownership. The same screen found two automotive supply relationships beyond the v0.22 record, handled like the v0.22 supply relationships (disclosed, non-competitive, no restriction on registry composition): Samsung Electronics' $16.5 billion contract to supply semiconductors to Tesla (2025 to 2033) and Samsung SDI's seven-year battery supply agreement with Hyundai Motor Co. (2023). Agency accounts change and are not fully public, so this screen is not exhaustive. For the v0.44 registries, the source phase's screen (v0.44 DEVIATIONS Entry 0) found no registry brand owned by a Samsung-group company; it checked the owners named by the registry sources against a list of Samsung-group companies and brands and did not open an ownership filing for each brand. Items of record: in the pharmacy registry, Samsung Bioepis, a Samsung affiliate, supplies private-label biosimilars to subsidiaries of the companies behind two registry units, Cordavis (CVS Caremark, CVS Health; unit CVS Pharmacy) and Quallent (Express Scripts; unit Express Scripts). Following the handling of the supply relationships disclosed in v0.22, this relationship is characterized as non-competitive with no brand-level overlap, and no operational restriction on registry composition was imposed. Two other pharmacy units belong to retailers (Walmart, Costco) that also sell Samsung products. Samsung affiliates operate in three of the eight industries outside the US market (insurance: Samsung Fire & Marine and Samsung Life; hotels: Hotel Shilla; fashion: Samsung C&T); none of their brands is in the registries, and whether their stores sell any registry brand was not screened by the source phase. Whether Cheil Worldwide, a Samsung-affiliated advertising company, serves any v0.44 registry brand was not screened by the source phase (client lists are not public). A screen of the 159 v0.44 registry units for v1.28, by the method of v0.62 DEVIATIONS Entry 0, Part F (v1.28 DEVIATIONS Entry 0, December 3, 2026), found no ownership tie and found agency work for eleven registry brands (twelve units, because Kroger is a unit in grocery and in pharmacy) by Cheil Worldwide or by Iris or McKinney, agencies of the Cheil network (years from dated reports where one exists, otherwise from a third-party client list read on December 3, 2026): Nationwide (McKinney, 2009 to about 2016; Cheil acquired McKinney in 2012), Choice Hotels (McKinney, 2018 to 2024), IHG Hotels & Resorts (Iris, from 2008, listed as current on a third-party client list read on December 3, 2026), Kroger (McKinney, from 2008, listed as current on the same list), Starbucks (Iris, creative agency for Europe, the Middle East and Africa, 2017 to 2023), Dunkin' (Cheil Worldwide, Korea, 2012), Burger King (Cheil Worldwide, Korea, 2015 and 2017), Subway (McKinney, 2011 to 2012, around Cheil's acquisition of McKinney in August 2012), Domino's (Iris, UK, 2014 to 2017), Popeyes (McKinney, US creative agency of record from 2023 to July 2026) and Pizza Hut (Iris, UK, appointed in 2018 and listed to 2024). These are agency relationships, not ownership. While searching for agency work, the screen also met supply or partnership relationships with three registry companies, handled like the v0.22 supply relationships (disclosed, non-competitive, no restriction on registry composition): Samsung Electronics America supplied smartphones for 740,000 Walmart store associates (2021); Whisk, acquired by Samsung Next in 2019 and now Samsung Food, added The Kroger Co. to its recipe-shopping service (2020); and Samsung hospitality televisions equip a hotel of IHG Hotels & Resorts (2026). No search for supply relationships was run, so this list is not exhaustive. The Shilla Duty Free, operated by Hotel Shilla, runs a Chanel boutique at Incheon International Airport; a retail channel is disclosed and not treated as a tie. Searches on December 5, 2026 for the Korean distributor or operator of each of the 40 fashion and apparel registry brands named no Samsung affiliate; The Shilla Duty Free lists several of these brands for sale, a retail channel disclosed and not treated as a tie. This screen did not search every registry brand with every agency of the Cheil network, so it is not exhaustive. Industries in which Samsung Electronics competes, or whose US companies are its device and network customers (telecom, media and streaming), were not selected for v0.44, nor were pharmaceutical manufacturers, among which a Samsung affiliate markets biosimilars. Coding and scoring are fully automated against the locked registries; this pre-registration is to be locked and deposited before any outcome of this study is computed; and the author's affiliation played no role in registry construction, acquisition, scoring, or the resulting verdicts. Samsung Electronics had no role in the design, conduct, analysis, or reporting of this work.

(Copied from v1.28 at tag `v1.28-prereg-r1`, with four listed changes: the opening sentence on what is re-analysed; the sentence saying that no v0.19 or v0.23 unit is used, removed because those units are used here; "for this study" reads "for v1.28" in the screen sentence; and the sentence on automation and the lock. The 18 units with an ownership or agency tie stay in every analysis, and H1 and H2 are also reported without them.)

The employer's group also sells headphones, so the headphones category is one in which it competes. H1 and H2 are reported without that category.

**Financial interests.** The author is employed by Samsung Electronics America. Third System, the author's research entity, began offering paid brand diagnostics based on the AIAS measure in December 2026. A finding about AI rivals could be used in those diagnostics.

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects.

**Use of AI tools.** Anthropic's Claude (Claude Opus 5.6) proposed the question and wrote this text, the scorer and the tests. A separate session of Claude reviewed the first draft. No person checked the forms or the code. Claude Fable 5.2, from the same vendor, wrote a third of the answers.

## References

- Dawes, J. (2008). Regularities in buyer behaviour and brand performance: The case of Australian beer. *Journal of Brand Management, 15*, 198–208.
- Ehrenberg, A. S. C., Uncles, M. D., & Goodhardt, G. J. (2004). Understanding brand performance measures: Using Dirichlet benchmarks. *Journal of Business Research, 57*(12), 1307–1325.
- González Castro, P. U. (2026a). *Does Coverage's Brand Order Hold on a Second Set of Buying Situations? A Pre-Registered Test with an AI-Written Parallel Set* (AIAS Methodology v1.29). Open Science Framework, https://osf.io/ec6wh.
- González Castro, P. U. (2026b). *Identity Load and Coverage in AI Answers about Brands in Eight Industries: A Pre-Registered Follow-Up with New Coverage Answers* (AIAS Methodology v1.28). Open Science Framework, https://osf.io/ec6wh.
- Żatuchin, D. (2026). Who owns the AI recommendation? A multi-industry empirical map of brand category ownership across large language models. *arXiv preprint* arXiv:2606.23057 (version 2, September 23, 2026).
