# AIAS™ Presence Measurement Protocol: Pre-Registration v0.95. How closely does AI naming follow a brand's size? Our own studies, put together

**Draft r1 of December 25, 2026, before the lock.** This is a **summary of studies we already know, and it gives no verdict**. Every figure in it comes from our own public studies, and we had read most of them (section 2). What is new is the rule for pooling, written down before the pooled figure is worked out, so that nobody can pick the rule by its result. It adds no answer, calls no model and costs nothing.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue; independent of the School of Visual Arts)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

| Field | Value |
|---|---|
| Question | Within a category, how closely does the share of AI answers that name a brand follow the brand's sales? And what should we expect in a category we haven't looked at? |
| Data | 21 sets of brands (444 entries) from six public studies, May to December 2026 |
| Main figure | The average rank correlation of naming with size, and the range for the next category |
| Verdict | None. We knew too much for a yes or a no to be a test (section 5) |
| Lock | Tag `v0.95-prereg-r1` on origin, a deposit at OSF `ec6wh`, folder `v95`, then an anchor file. The scorer refuses to run before all three |

## 1. Why

A brand manager asks whether AI simply names the big brands. Six of our studies speak to that, and each speaks for its own categories. Their figures run from below zero to 0.7. Anyone can pick the study that suits the story, and so could we. This study fixes one figure for all of them, with a margin that counts the differences between categories, and says how far a new category may fall from it.

No average can say why naming goes with size. Big brands are also better known and written about more. An AI that knew only how famous brands are would give a high figure here too, because fame and sales travel together. None of the six studies measured fame, so this summary can't tell the two apart, whatever it shows.

## 2. What has been seen

All the data are public, and the author's AI assistant, which wrote this text, had read the following before writing the rule:

- the set figures that are published: airlines 0.61 and banks 0.68 (v0.40); car makes 0.26 and fast food 0.67 (v0.67); the eight industries of v0.44, among them car insurance 0.64, grocery 0.71 and pharmacies 0.45 (with two networks that are out here); investment firms, which run the other way at −0.18, restaurants 0.64 and car insurance 0.81 (v0.73);
- the pooled figures of v0.72 (0.39, eight kinds of spirits) and v0.73 (0.49, eight industries);
- the figures of v0.26 for how many AIs *recognize* a brand against its Amazon rank: about zero over all 88 brands, with 21 of the 88 ranks taken from another maker's product. The same figures without those ranks are in a correction of v0.26 that isn't public yet. The drafter had read them. We don't print them here, because they belong to that study and should appear there first.

**Not worked out before the lock:** the average and the range below; the separate figures of the eight spirits, clothing, stores and furniture, as far as these texts and the published papers show; and naming (in place of recognition) against the Amazon ranks of v0.26. The inputs were checked by reproducing published totals, and the check prints no set of v0.72 or v0.73.

From the published figures we expect an average between 0.40 and 0.50, a spread between categories wide enough that zero may lie inside the range for the next one, and an average that is almost surely above zero. The reader should know that we chose the rule with these figures in mind. Four choices could move the figure, and here is which way we think each does:

- The Amazon study is in. That probably lowers the average.
- Its 21 ranks of other makers' products are out. They are known to be wrong, and wrong ranks pull a correlation toward zero.
- It enters with naming in place of recognition. That may raise the average. We do it because the question here is about naming, and because recognition can't rank the brands: in cosmetics all 24 were recognized by all six models. A later repeat uses recognition (section 6).
- The spirits enter by liters, which v0.72 registered as its measure. By dollars its figure was 0.55 in place of 0.39, so this choice lowers the average.

## 3. Which studies count

**The rule.** A study counts if (a) it was public on thirdsystem.ai on December 25, 2026; (b) it, or its registration, sets how AI answers treat the brands of a category beside those brands' sales, market share, revenue, deposits, premiums or sales rank; and (c) the comparison is between brands. The result plays no part. A study found wanting later still counts, without the figures known to be wrong.

**How they were found.** All 81 entries of the site's list of studies were read in their short form. The registrations and papers in the program's repository were then searched for these words, and each hit outside the nine below was looked at for a comparison: market share, revenue, deposits, premiums, sales, sales rank, best seller, passengers, store count, systemwide.

| Step | Studies |
|---|---|
| Public entries | 81 |
| No measure of size beside AI answers | 72 |
| With one | 9 |
| Out: repeats another study's figure | v0.29 (repeats v0.26) |
| Out: compares a bank with itself in two cities, not banks with each other | v0.71 (AI named the bank more where its share was at least double in 98% of comparisons that weren't ties) |
| Out: the brands and size measures of v0.44 again, only those that AI rarely names, by their place in long lists | v0.70 (0.47) |
| **In** | **v0.26, v0.40, v0.44, v0.67, v0.72, v0.73** |

Two of the three left out had a high figure and one a figure near zero. A second session of the same AI searched the site's study pages, the public papers and 249 registration files on public branches from the rule alone, before it opened this list, and arrived at the same six studies. It hadn't noticed v0.70, which this table names. Two studies whose publication is held aren't used. Their registrations were searched for the same words and hold none of them. One more registered study of ours sets AI answers beside search and sales in cars, airlines, banks and software. It is still collecting, has no result, and isn't on the site's list, so it isn't counted. Its naming figures for airlines and banks are those of v0.40. The Shift pages of the site set AI share beside market share with answers of our studies; they aren't a study of their own. All 81 entries are ours, so this is a summary of one program and doesn't speak for the work of others.

## 4. One figure for each independent set of brands

A set is a category within a study. Its figure is the rank correlation between the share of answers that name a brand and the brand's size, with ties averaged. Correlations are given so that above zero means that bigger brands are named more.

| Set | Study | Brands | Ever named | Size |
|---|---|---|---|---|
| Airlines, banks | v0.40 | 10, 25 | 10, 21 | US passenger miles; US deposits |
| Car makes, fast food | v0.67 | 44, 47 | 36, 32 | US sales |
| Car insurance, grocery, pharmacies | v0.44 | 22, 19, 13 | 16, 11, 10 | US premiums, sales, prescription revenue |
| Clothing, stores, furniture, investment firms | v0.73 | 22, 13, 11, 11 | 6, 5, 6, 9 | Company sales |
| Vodka, bourbon, Scotch, tequila, gin, brandy | v0.72 | 25, 25, 25, 25, 25, 18 | 9, 11, 13, 7, 8, 8 | Liters sold in Iowa |
| Kitchen knives, headphones, skincare, cosmetics | v0.26 | 18, 10, 19, 17 | 16, 7, 16, 13 | Amazon sales rank of one product |

**Rules.**

1. **The same brands count once.** Where two studies cover the same category, the study with more brands in it counts, and with a tie the later one. So airlines come from v0.40 (10 against 9), fast food from v0.67 (47 against 25 and 21), car insurance and grocery from v0.44, clothing and stores from v0.73 (35 against 16). Section 6 tries every other choice.
2. **At least 8 brands, at least 4 of them ever named.** With fewer, one or two brands make the figure. This takes out rum (2 named) and Canadian whisky (3). Rum's two named entries are large brands, so leaving it out doesn't flatter the average.
3. **Size means sales.** Hotels (locations and rooms), convenience stores (number of stores) and fashion (brand value, then a popularity index) in v0.44 aren't sales and enter one repeat only.
4. **v0.26 with naming.** It tested recognition. Here the share of answers that name the brand is used, from the study that supplied each category (v0.16, v0.19, v0.20, v0.21). The 21 ranks that belong to another maker's product are out (the list is in `config_v0_95.py`; the product titles are public). So are the four from a second Amazon list, because two lists aren't on one scale; one of the four is also among the 21. The rank is that of one product, read once.
5. **v0.40 and v0.67** enter with the correlations they published. The other sets are worked out from `prereg/inputs/brands_v0_95.csv`, which holds, for each brand, the share of answers and its place by size (1 is the smallest). `sources_v0_95.csv` gives the public commit and the hash of every file used.

A few names appear in two sets: a grocery chain with a pharmacy, a spirits name sold in two kinds. They are counted in both, as in the studies.

## 5. The test

Each correlation is turned into Fisher's z, with variance (1 + r²/2) / (brands − 3) (Bonett and Wright 2000). Random effects, with the spread between sets fitted by REML. The intervals use the Hartung-Knapp correction, which is the right one for few studies (IntHout and others 2014), and never let it make an interval narrower. They are 95% intervals.

The pooling is done twice:

- **Sets alone.** Every set is one draw. Average: Student's t with 20 degrees of freedom. Next category: 19.
- **Sets in studies.** Sets of one study share its questions, models, weeks and measure of size, so each study has a shift of its own and each set another. Both spreads are fitted. Average: Student's t with 5 degrees of freedom, for six studies. Next category: 4, one fewer, as with the sets alone (Higgins and others 2009).

**Why there is no verdict.** A first draft set a bar: a yes if both intervals lay above 0.30, a no if both lay below. We took it out before the lock, for three reasons. With the figures of section 2 known, a no couldn't happen: in made-up studies with a true average of 0.40 to 0.50 it came up in 0%. Whether a yes came up depended mostly on how much six studies happen to differ (11% to 18% at 0.40, 39% to 88% at 0.50). And nobody would act on it, because a brand manager does the same thing on either side of 0.30. A bar chosen by people who know the figures tests nothing.

**What we will say.** The headline is the average and the range of *sets in studies*, both as figures, with the other pair beside them. The sentence depends on where zero lies, by both ways of pooling:

| Average | Range for the next category | Sentence | What a brand manager can do with it |
|---|---|---|---|
| above zero | above zero | "In our studies AI named bigger brands more, and we'd expect that in a new category too, somewhere between [low] and [high]." | Expect size to count. Look for the brands that are named more or less than their size, starting with your own |
| above zero | zero is inside | "In our studies AI named bigger brands more on average. In a given category it may not hold." | Don't assume it. Measure your category before you plan on it |
| zero is inside | either | "Put together, our studies don't show that AI names bigger brands more." | Treat size as no guide to AI answers |
| below zero | either | "In our studies AI named smaller brands more on average." | The same, and we'd look for a fault of ours first |

We expect one of the first two rows. None of these sentences is called confirmed, proven or a finding of a test, by us or in any text of ours. "AI names bigger brands more" isn't written without its range. With fewer than 10 sets or 5 studies only the figures are printed.

## 6. Printed beside

1. **Repeats:** without v0.26; without each other study in turn; the four newest studies alone (without v0.26 and v0.40), as figures without a sentence, since four are under the floor of five; with hotels, convenience stores and fashion. If another sentence of section 5 fits without v0.26, or without any other single study, the report says so in the same paragraph as the result.
   **One repeat comes later:** v0.26 with recognition in place of naming, for kitchen knives, headphones and skincare, each with the figure and the number of brands that the correction of v0.26 gives without the 21 ranks. Cosmetics is out, since every brand there was recognized by every model. The correction is planned for January 2027. Once it's public its figures are copied, with their address, into `data/recognition_v0_26.csv`, and `recognition_v0_95.py`, which is locked with this text, works out the repeat. Until then every text on the result says that this repeat is still to come. If another sentence then fits, a dated note says so beside the headline.
2. **Other choices of study** for the same brands: all combinations (12), with the lowest and highest average. Also the average with each set left out.
3. **What might explain the spread:** services against goods; size measured in one state or one shop against wider; the share of brands ever named. The first two hang together with the study, since most goods come from v0.72 and v0.26, so no cause can be read from them. Whether a category is local or national can't be tested: grocery and banks are the only sets here with many regional brands. The figures by study are printed too.
4. **Selective reporting:** the table of section 3; whether sets with few brands give higher figures; and how many unseen sets of 20 brands with no link at all it would take to halve the average of the sets alone.
5. **The last study scored.** v0.67 was scored on December 24, 2026. Its two sets are placed on the range that the other sets give. Both figures were known, so this is an illustration.
6. **The ceiling.** Naming and sales are both measured with error, so even a perfect link wouldn't show as 1. v0.67 assumed a reliability of 0.72 for naming and 0.80 for sales, which puts the ceiling at 0.76. The average is given as a part of it, and over other ceilings. These reliabilities are assumptions. Brands that are never named tie at zero and lower the ceiling again: the average of the highest figure that those ties allow is printed.

## 7. How far the figures can be trusted

Made-up studies with the real numbers of sets, brands and never-named brands (`made_up_v0_95.py`, 300 a row, seed 950001). "Strength" is how closely the made-up AI follows size before the ties at zero; "true average" is what remains after them. The spreads are standard deviations of z.

| Strength | Spread: studies, sets | True average | Average reads above zero | Next category reads above zero | Average inside its interval: alone, in studies | New category inside its range: alone, in studies | Half width of the interval: alone, in studies |
|---|---|---|---|---|---|---|---|
| 0.00 | 0.00, 0.00 | 0.00 | 0% | 0% | 98%, 100% | 98%, 100% | 0.11, 0.15 |
| 0.00 | 0.15, 0.15 | 0.00 | 2% | 0% | 90%, 98% | 82%, 92% | 0.14, 0.20 |
| 0.15 | 0.10, 0.10 | 0.13 | 25% | 11% | 94%, 99% | 79%, 90% | 0.12, 0.17 |
| 0.30 | 0.00, 0.00 | 0.27 | 97% | 68% | 99%, 99% | 96%, 99% | 0.11, 0.14 |
| 0.33 | 0.10, 0.10 | 0.29 | 92% | 40% | 93%, 99% | 79%, 90% | 0.12, 0.16 |
| 0.33 | 0.20, 0.15 | 0.29 | 66% | 12% | 86%, 97% | 82%, 93% | 0.13, 0.21 |
| 0.45 | 0.00, 0.00 | 0.41 | 100% | 86% | 99%, 99% | 94%, 99% | 0.10, 0.13 |
| 0.45 | 0.10, 0.10 | 0.40 | 100% | 58% | 93%, 98% | 78%, 89% | 0.11, 0.15 |
| 0.45 | 0.20, 0.15 | 0.40 | 92% | 25% | 86%, 97% | 82%, 91% | 0.12, 0.20 |
| 0.55 | 0.00, 0.00 | 0.50 | 100% | 95% | 98%, 99% | 91%, 98% | 0.09, 0.12 |
| 0.55 | 0.10, 0.10 | 0.49 | 100% | 80% | 93%, 97% | 78%, 90% | 0.10, 0.14 |
| 0.55 | 0.20, 0.15 | 0.49 | 99% | 35% | 86%, 97% | 81%, 91% | 0.11, 0.18 |
| 0.55 | 0.10, 0.25 | 0.49 | 100% | 30% | 93%, 97% | 86%, 93% | 0.12, 0.17 |
| 0.65 | 0.05, 0.05 | 0.59 | 100% | 98% | 96%, 99% | 81%, 93% | 0.08, 0.11 |
| 0.65 | 0.10, 0.10 | 0.59 | 100% | 91% | 92%, 98% | 75%, 88% | 0.09, 0.12 |
| 0.65 | 0.20, 0.15 | 0.59 | 100% | 60% | 87%, 96% | 79%, 91% | 0.10, 0.16 |

**Reading.** With no link at all, the average read above zero in 0% to 2% of the made-up studies. When studies differ, the interval of *sets in studies* held the true average in 96% to 99%, and the interval of the sets alone in as few as 86%, which is why the first one is the headline.

**The range isn't a full 95% range.** A new category of a new study fell inside the range of *sets in studies* in 88% to 93% of the cases when studies differ, and inside the range of the sets alone in 75% to 86%. Six studies are too few to know how much studies differ. So we call the first one a range that should hold about nine new categories in ten, and we don't give the second one as a forecast.

**Simpler explanations.** An AI that knows only fame gives any of these rows, depending on how closely fame follows sales. Models that share habits, or a habit of one study's questions, move all the sets of that study together; that is the spread between studies.

## 8. The next category: how the range can be tested

The range is a forecast, so new categories can prove it wrong. We looked at whether v0.80 can serve. Its answers (16 categories, to be collected from December 26, 2026) hold no measure of size. Three of its categories with public sales or size tables, car insurance, airlines and hotels, are already in our studies. The others would need a table of sales by brand, fixed before its answers are opened, and we have none. So **v0.80 is no test of this range**, and nothing here will be read from it.

For any later study of ours that sets naming beside sales in a category that isn't in section 4, with 8 brands or more and 4 ever named, this rule holds: its z is compared with the average of *sets in studies*, plus or minus Student's t (4 degrees of freedom) times the root of (variance of the average + both spreads + the new set's own variance). Outside is a miss. One set can hardly miss: with 20 brands its own chance adds about 0.24 to the standard deviation of z. So we count misses over all later sets and say nothing on the range before there are five. More than one miss in the first five would mean that the range is too narrow. With a range that holds nine in ten, that happens by luck in about 8% of cases if the sets are independent.

## 9. One of a group of studies

On December 25, 2026 we began a group of twelve studies that make no new calls: v0.91 to v0.98 and v1.45 to v1.48. They use answers that the program had collected or was about to collect, and many of them use the same ones. This is one of them. A public register lists all twelve with their question and state: https://osf.io/ec6wh, folder `registers/free_studies_2026-12-25`. We will report every one, whatever it shows, including those that were stopped before a result and those that were joined with another.

Most of the twelve have a rule for a yes or a no. This one has none, so it adds nothing to the register's count of the false yeses to expect. If there were no link, its average would still read above zero in up to 2% of made-up studies (section 7). Any text that quotes this result says that it is one of twelve and gives the address of the register.

Studies that share answers also share their accidents: an odd week or a habit of the three models can move several of them at once. So two of them that agree don't count as two independent confirmations.

## 10. Limits

1. It's one program, with one author, one way of asking and mostly the same three AI makers.
2. All figures were public and most were known to the drafter. The registration fixes the rule and can't make the data new.
3. Six studies are few. The spread between studies is poorly known, and the range is wide for that reason.
4. Eight different measures of size stand in one average: miles, deposits, premiums, sales, company revenue, prescriptions, liters in one state and Amazon ranks. Some include sales in other countries or other lines of business.
5. The categories are the ones for which public figures exist. Skincare, cosmetics and headphones have only Amazon ranks.
6. The brands of each set were picked by each study's rule: whole tables, best sellers or listed companies. Sets cut at the best sellers have less range, which lowers the correlation.
7. The variance of a rank correlation is an approximation, and many ties at zero strain it. Section 7 uses the same ties.
8. v0.40 and v0.26 used other models than the four newer studies, most of them older. The repeats show the average without them.
9. A correlation over brands says nothing on one brand, on cause, or on whether being named sells anything.

## 11. Declarations

**Conflict of interest.** I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some of those brands are in this study. My employer had no role in this research. Harman International, a wholly owned subsidiary of Samsung Electronics, sells headphones, one of the 21 sets. Headphones are among the sets left out one at a time. Samsung Electronics, the parent of my employer, is an investor in Anthropic. Alphabet is one of its five largest customers. Samsung SDS, in which it holds 22.6%, resells Claude and OpenAI's ChatGPT Enterprise. All makers of the measured models are tied to the group in some way, so none is flagged.

**Financial interests.** Third System, the author's research entity, sells brand diagnostics based on the AIAS™ measure. A close link with size could help sell them. So could a loose one, since it would suggest that AI answers add something to size.

**Early use.** v0.72 and v0.73 promise that none of their results goes into client or sales material before their papers and full tables are public. This study keeps that promise for the pooled figure too.

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects.

**Use of AI tools.** Anthropic's Claude (Opus 5.6) proposed the rule and wrote this text, the scripts, both scorers and the tests. The second scorer uses other formulas and no code of the first, but the same session wrote both. A second session of the same model reviewed the kit; it wrote a third scorer from this text alone before it opened the others, and the figures agreed on 40 made-up records (`review/score3_blind_r0_v0_95.py`; `DEVIATIONS.md`, Entry 1). Claude models gave part of the answers in all six studies.

The author takes responsibility for the publication.

## 12. References

Bonett, D. G., and Wright, T. A. (2000). Sample size requirements for estimating Pearson, Kendall and Spearman correlations. *Psychometrika*, 65, 23 to 28.
Higgins, J. P. T., Thompson, S. G., and Spiegelhalter, D. J. (2009). A re-evaluation of random-effects meta-analysis. *Journal of the Royal Statistical Society A*, 172, 137 to 159.
IntHout, J., Ioannidis, J. P. A., and Borm, G. F. (2014). The Hartung-Knapp-Sidik-Jonkman method for random effects meta-analysis is straightforward and considerably outperforms the standard DerSimonian-Laird method. *BMC Medical Research Methodology*, 14, 25. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4015721/

**Change log.** r0, December 25, 2026: first draft, with a bar at 0.30. r1, the same day, after the review and before any pooled figure was worked out: no bar and no verdict; the range for the next category with 4 degrees of freedom in place of 5; how often the range holds a new category; the choices that may raise or lower the average; the repeat with recognition waits for the correction of v0.26; the group of studies.
