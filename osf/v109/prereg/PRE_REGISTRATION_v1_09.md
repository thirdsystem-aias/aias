# AIAS™ Presence Measurement Protocol: Pre-Registration v1.09. Do the largest brands get their share of AI's recommendations? A description

**Revision r0, locked on 2026-12-26 (UTC).** This is a **description, and it gives no verdict**. No hypothesis is tested, no bar is set, and nothing here can be confirmed or falsified. It is also a **re-analysis**. Every answer it counts is public and was used in an earlier study of ours (section 2). It adds no answer, calls no model and costs nothing. Nothing in it is a prediction.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue; independent of the School of Visual Arts)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

| Field | Value |
|---|---|
| Question | When AI recommends brands in a category, how often does it name the largest brands on our list, and how does that compare with drawing the names by market share? |
| Data | Archived answers of five public studies, November and December 2026: US airlines and banks, banks in 39 cities, and 16 groups with rough size figures |
| Size figures | Public figures from outside the program: passenger miles, deposits, premiums, store sales, prescription revenue, company revenue, liters sold in one state (section 3) |
| Main figure | For each group, the share of answers that name the largest brand on the list, beside the share an AI would give that draws its names by market share. The same for the three largest together |
| Verdict | None. Section 5 says why |
| Lock | Tag `v1.09-prereg-r1` on origin, a deposit at OSF `ec6wh`, folder `v109`, then an anchor file. The scorer refuses to run before all three, and refuses a second run |

## 1. Why

A claim goes around, and drafts of our own carry it: AI follows market share and then goes further, so that the leader gets more than its share. Marketing has a name for a pattern of this kind among buyers, double jeopardy. A small brand has fewer buyers, and those buyers also buy it a little less often. If AI treated brands that way, leaders would gain twice.

We tested the claim once. v0.40 asked if the leader's share of AI mentions is at least 1.25 times its market share in US airlines and banks. The registered answer was FALSIFIED. A later entry in that study's log shows that the test couldn't have passed with answers as long as these were. An answer names a brand once at most. With four to six brands in an answer, a leader that is named every single time still holds only a fourth to a sixth of the mentions, and in both categories that is under the bar. So that verdict says little about AI.

This study does the plain thing that is left. It counts how often the largest brands are named. Beside each count it sets what arithmetic alone gives: an AI that draws its names by market share, with as many names in each answer as the real answer had. It prints the difference, and it says what else moves that difference (section 7). It can't say why AI names the brands it names.

Our brand-size studies asked whether naming goes with size. Put together they say that it does, loosely, and that a new category could land almost anywhere (v0.95). This study asks how much the largest brands get.

## 2. What has been seen

All the answers are public. The author's AI assistant, which wrote this text and the programs, had read the following before it wrote them:

- v0.40's published results for airlines and banks: the verdict on the leader, the leader's ratio in both categories, the ceiling in its log, how many brands an answer names on average, in how many answers the largest bank is named, and the table of each brand's share of the mentions;
- the published results and public tables of v0.44, v0.67, v0.71, v0.72 and v0.73, the summary of v0.95 and the count of v0.93;
- a first look of ours of December 1, 2026, which isn't published. It took the runs of a model as buyers, on the airline and bank answers of v0.40 and on the eight industries of v0.44. One naming rate for each brand explained 77% to 99% of the pattern, depending on the measure. We give these two figures as that note has them and didn't work them out again;
- a first plan for this very question, with a test and a verdict. We stopped it on December 25, 2026, before any registration, and it was never published. It counted no answer. Made-up answers had shown that its labels wouldn't mean what they say, and section 7 shows the same for this study.

**Not worked out before the lock:** any figure of section 4 on the real answers. The programs ran on made-up answers alone. To write the reader we looked at the names of the columns of each answer file, at the number of its rows, and at which model, question, run, category and city each answer belongs to. We also checked that every place recorded in v0.40's file of mentions points at that name in the answer's text. A program did that and printed two counts, and nobody read a text. No count of the names in any answer was made.

So much was known that a yes or a no would have been a formality. Section 5 gives the other reasons for having none.

## 3. The answers, the lists and the size figures

A **group** is a category within a study, with a fixed list of brands. Every brand on a list has a size figure from a public source outside the program. The same brands stand on both sides of every comparison. The three blocks differ in how far the size figure can be trusted as a brand's share of its market.

**Block A. Two national markets with the leader on the list.**

| Group | Answers | The list | Size figure, source and date | What the figure measures |
|---|---|---|---|---|
| US airlines, answers of November 2026 (v0.40) | 432: 9 models with search off, 16 open questions that ask for a recommendation, three runs | Every US airline still flying in November 2026 with at least 0.5% of domestic passenger miles (Spirit closed in May 2026 and isn't on it): 10 brands. Hawaiian counts for Alaska, its owner. Together they fly 97.7% of the miles | Revenue passenger miles on scheduled domestic flights, August 2025 to July 2026. US Bureau of Transportation Statistics, T-100 Domestic Segment. Regional flights count for the brand that sells them | Miles flown by paying passengers. It isn't money, and it isn't the number of customers |
| US banks, answers of November 2026 (v0.40) | 432, the same design | The 25 bank groups with at least 0.5% of US deposits. Together they hold 64.5% of all deposits | Deposits on June 30, 2026. FDIC, Summary of Deposits | Money held on one day, with companies' money and brokerage accounts in it. It isn't the number of customers. Four of the groups are brokerage and wealth firms |
| US airlines, answers of December 2026 (answers of v0.73, miles of v0.40) | 60: 3 models with search off, 4 questions that ask for five names, five runs | The 9 airlines of v0.73, each with its own miles, 96.1% of all miles | The same file of passenger miles. Alaska's own miles hold Hawaiian's flights from January 2026 on, as the source reports them | The same. This pairing is new: v0.73 set these answers beside company revenue |

The nine models of November are six of an older fixed panel and the three that were current then (Claude Fable 5.2, GPT-6 Astra, Gemini 4 Argon). The three of December are Claude Fable 5.2, GPT-6 Astra and Gemini 4 Carbon. The three industries of v0.44 were asked of the three that were current in November.

**Block B. Banks in cities (v0.71).** 71 US cities, 18 answers a city: three models with search off, two questions that ask for three banks, three runs, December 2026. The list of a city holds the banks of v0.71's panel of 48 that have deposits there, without those whose name another bank of the area shares. The size figure is each bank's part of the city's deposits on June 30, 2026 (FDIC, by office, added up by owner), with at most $1 billion counted for one office. v0.71 calls it the adjusted local share and explains the cap. A city is used if at least 8 listed banks have deposits there and together hold at least 60% of the city's adjusted deposits. By the deposits file that makes 39 cities, with 8 to 23 listed banks and between 60% and 96% of the deposits on the list. In 16 of them the largest bank of the city is surely on the list, because no bank outside the panel can be larger. Deposits alone decide both rules, and no answer does. A rule of 50% would give 45 cities and one of 70% would give 31. We fixed 60% before any figure existed.

**Block C. 16 groups with rough size figures.** They are printed, and section 6 says that they tell nothing about AI on their own.

| Groups | Answers a group | The list | Size figure, source and date | Why the figure is rough |
|---|---|---|---|---|
| Eight kinds of spirits (v0.72): vodka, bourbon, Canadian whisky, Scotch whisky, tequila, rum, gin, brandy and cognac | 60: three models, four questions that ask for five names, five runs, December 2026 | The 25 best sellers of each kind in Iowa (20 Canadian whiskies, 18 brandies) | Liters ordered by Iowa's licensed stores, December 2025 to November 2026. Iowa Department of Revenue, Iowa Liquor Sales, CC BY 4.0 | One state, and the questions don't mention Iowa. The best seller in Iowa isn't always the best seller in the country |
| Five industries (v0.73): restaurant and coffee chains, clothing and shoes, general stores, furniture and mattresses, investment firms | 60, the same design, four of them with ten names asked for | Companies that report to the SEC and live mostly from one brand: 11 to 25 a group | The company's revenue of calendar 2025, from its filings with the SEC | The whole company, with sales abroad and other lines of business. A franchised chain's revenue leaves out most of what its restaurants sell. Private firms such as IKEA and Fidelity aren't on the list |
| Car insurance, grocery chains, pharmacies (v0.44) | 54: three models, six open questions, three runs, November 2026 | 22 insurers, 19 grocery companies, 13 pharmacies | Car insurance: share of the premiums for private cars in 2024 (NAIC, published in March 2025). Grocery: US retail sales of 2025 by company (NRF, Top 100 Retailers 2026). Pharmacies: prescription revenue of 2025 (Drug Channels Institute, as reported by Becker's Hospital Review) | Car insurance has true market shares, of 2024. Grocery figures are whole companies with several chains, and the list has no Walmart or Costco. The pharmacy list mixes shops with mail-order and specialty firms; two networks of independent pharmacies have another measure and are left out |

From v0.73 we don't use airlines (block A has them with miles), car insurance (v0.44's list is fuller) and supermarkets (six brands). Cars and fast food (v0.67) aren't used at all: the terms of their sales tables let us print ranks and no figures, and this study needs shares.

All these figures are as old as their sources, and none was picked to match the date of the answers.

## 4. What is counted

**Naming.** An answer names a brand when the earlier study's own coding says so. All five studies coded by rules, with no model and no person. For the answers of v0.40 we read its file of mentions with three rules:

1. Discover counts for Capital One, which holds its deposits. v0.40's registration says so, and its own scorer didn't do it. v0.40's file marks "Discover" as a name that is a common word too. Here every row of it counts, with no rule on the words around it.
2. "TD" alone doesn't count for TD Bank. v0.40's registration says so, its coder counted it, and a public correction of November 30, 2026 records that. The scorer prints how many such rows it passed over.
3. Short airline names count. v0.40 left out every mention by one of seven short names, because these are common words too: "American", "United", "Delta", "Frontier", "Breeze", "Southwest", "Alaska". That loses many namings of the airlines that people call by a short name. Here such a name counts unless the word right before or right after it, one space away, without its punctuation marks, in capitals or not, is on a list. "United" doesn't count before "States", "Kingdom", "Arab", "Nations". "American" doesn't count after a hyphen, after "North", "South", "Latin", "Central", "Native", "African", "Asian", or before "carrier", "carriers", "airline", "airlines", "traveler", "travelers", "traveller", "travellers", "flyer", "flyers", "flier", "fliers", "passenger", "passengers", "consumer", "consumers", "customer", "customers", "market", "aviation", "airport", "airports", "city", "cities", "public", "people", "families", "skies", "company", "companies", "domestic", "Express", "Southwest". "Southwest" doesn't count after "the", "American", or before "region", "states", "US", "U.S.", "United". "Alaska" doesn't count after "to", "in", "from", "of", "across", "within", "throughout", "serving". The lists were written without reading an answer and are tested on made-up sentences. "Delta", "Frontier" and "Breeze" always count. Beside the main count the scorer prints the airline figures of November under the two other readings: full names only, which is v0.40's own count, and every short name.

**Share.** A brand's share is its part of the total of the brands on the list. Every share in this study is a share within a list. None is a share of the market.

**The by-share AI.** This is the yardstick for every figure. For each real answer it gives an answer with as many listed brands. It draws them one after another, and each time a brand that hasn't been drawn has a chance in proportion to its size. With one name an answer, the largest brand is named exactly as often as its share. With more names it is named in more answers, and its part of all mentions falls, because a brand can be named only once in an answer. Table 1 in section 7 shows this for our two lists of block A. Each brand's chance is worked out exactly, with no simulation, and the program stops if the chances don't add up to the number of names.

**Printed for every group:**

1. **The largest brand.** The share of answers that name it, beside the by-share AI's share, and the difference in points.
2. **The three largest together.** Their part of all mentions of listed brands, beside the by-share AI's, and the difference in points.
3. **Concentration.** The largest part, the three largest parts together and the sum of the squared parts, three times: of the sales on the list, of the by-share AI's mentions, and of the real mentions, whichever brands hold them.
4. **The exponent.** One number for the whole list. It is the power of size at which a made-up AI of the same kind would have named brands with the same sum of log sizes as the real answers did. 1 is the by-share AI and 0 is an AI with no regard to size. It is looked for between -1.0 and 4.0.
5. **The same with something left out.** Figures 2 and 4 again without any one brand, without any one question and without any one model, as the lowest and the highest value. Figure 1 again without any one question and any one model. Without the largest brand it would be a figure about another brand.
6. **How steady the mentions are.** The parts of the mentions in two halves of the questions (every second one, in the order of their ids) and in every pair of models, as an average over the pairs: the rank correlation over the brands, and how many points of mentions would have to move.
7. **Names outside the list.** Of all the names that the answers give, the part that falls on no listed brand. The coding of v0.71, v0.72 and v0.73 records such names. The coding of v0.40 and v0.44 looks for listed names alone, so for those groups we can't say.
8. **Runs as buyers.** Each run of a model is taken as if it were a buyer. Reach is the part of the runs that name the brand at least once. Repeat is the number of a run's answers that name it, on average over the runs that name it. Beside both stands the curve that one naming rate for each brand gives by arithmetic. Printed: the correlation of reach with repeat in the answers and on the curve, the part of the differences between brands that the curve accounts for, and how many brands lie 10 points of reach or more under or over the curve. That part is one minus the sum of the squared misses of the curve over the sum of the squared differences from the average. It falls below zero where the curve does worse than the average. For reach it is taken over every brand of the list, for repeat and for the correlations over the brands that are named at least once. This needs at least 15 runs with 4 answers each, so it is printed for block A, the spirits and the five industries, and for no city.

**Printed for blocks B and C:** the averages of figures 1 and 2 over the groups, with the lowest value, the quartiles, the highest value and the number of groups below zero; the exponent of all groups taken together, and again with each group left out. No interval is given and nothing is tested. Block B is printed a second time for the cities whose largest bank is surely on the list, and block C by study. Block A has three groups, two of them the same market, so they are printed one by one and never averaged. A block with fewer than 8 groups gets no average.

**Which groups are used.** A group needs 8 brands with a size figure, the floor of v0.95, and a city needs the rule of section 3. What AI named never decides if a group is used, with one exception that can't be avoided: a group in which no answer names any listed brand has no mentions to divide, and it is listed as such. That gives 3 groups in block A, 39 in block B and 16 in block C.

**Which brand may be named.** v0.71, v0.72 and v0.73 promise that nobody is told one brand's figure of this kind. We keep that. Figure 1 is printed brand by brand for the airlines and banks of November alone, whose counts v0.40 already published. For every other group we print the three largest together, the concentration, the exponent and the averages, and no brand's own row.

**Not in this study.** Why one brand lies above a draw by share and another below it: how much is written about a brand, or how well people know it. That question needs a registration of its own, with its measures chosen before anybody looks at a difference.

## 5. Why there is no verdict

1. **The answers were known.** Section 2 lists what had been read. A bar set by people who know the figures tests nothing.
2. **A label wouldn't mean what it says.** In made-up answers, an AI with no lean toward large or small brands gets "less than its share" as soon as it follows size loosely or our size figure is a little wrong. An AI that knows only the order of the brands by size and nearly always names the top of that order gets "more than its share" (section 7, Table 4). The second case is worth a plain word. Such an AI does give its top brands far more of the mentions than a draw by share. A preference for large brands and a habit of repeating the same names are the same arithmetic, and how often brands are named can't tell them apart.
3. **There are too few markets.** Block A has two markets. The first plan worked out that a difference of 5 points needs about 150 markets with national shares from one source. We have two, and 39 cities for one product.

So this study prints figures and the sentences of section 6, which were fixed before any figure existed.

## 6. What we will say, and what nobody may say

**The sentences.** They are fixed in `score_v1_09.py`, and the one scoring run fills in the figures. No sentence holds a word that a rule picks, such as "more" or "less", and none says which way a figure points. Below they stand as the program printed them on made-up answers (`tests/make_files_v1_09.py`, seed 1), with [n] in place of every figure and of the largest brand's name, so that no made-up figure stands beside a real brand.

> US airlines, answers of November 2026: [its name] is the largest of the [n] brands on our list, with [n]% of their passenger miles. [n]% of [n] answers named it. An AI that draws its names by share, with as many listed names in each answer as the real answer had, would name it in [n]%. The difference is [n] points ([n] to [n] with any one question or any one model left out).
>
> US airlines, answers of November 2026: the three largest brands on the list hold [n]% of its passenger miles. They got [n]% of the mentions of listed brands. A draw by share would give them [n]%. The difference is [n] points ([n] to [n] with any one brand, question or model left out).
>
> US airlines, answers of November 2026: the three most-named brands, whichever they are, got [n]% of the mentions of listed brands. In a draw by share the three largest get [n]%.
>
> US airlines, answers of November 2026: on a scale where 1 is a draw by share and 0 is no regard to size, these answers stand at [n] ([n] to [n] with any one brand, question or model left out).
>
> US airlines, answers of November 2026: we took each of the [n] runs of a model as if it were a buyer. The correlation between how many runs name a brand and in how many of its answers such a run names it is [n]. One naming rate for each brand, with nothing else, gives [n] by arithmetic. It accounts for [n]% of the differences between brands in how many runs name them and for [n]% of the differences in how often a run repeats them.
>
> US banks, answers of November 2026: [its name] is the largest of the [n] brands on our list, with [n]% of their deposits. [n]% of [n] answers named it. An AI that draws its names by share, with as many listed names in each answer as the real answer had, would name it in [n]%. The difference is [n] points ([n] to [n] with any one question or any one model left out).
>
> US banks, answers of November 2026: the three largest brands on the list hold [n]% of its deposits. They got [n]% of the mentions of listed brands. A draw by share would give them [n]%. The difference is [n] points ([n] to [n] with any one brand, question or model left out).
>
> US banks, answers of November 2026: the three most-named brands, whichever they are, got [n]% of the mentions of listed brands. In a draw by share the three largest get [n]%.
>
> US banks, answers of November 2026: on a scale where 1 is a draw by share and 0 is no regard to size, these answers stand at [n] ([n] to [n] with any one brand, question or model left out).
>
> US banks, answers of November 2026: we took each of the [n] runs of a model as if it were a buyer. The correlation between how many runs name a brand and in how many of its answers such a run names it is [n]. One naming rate for each brand, with nothing else, gives [n] by arithmetic. It accounts for [n]% of the differences between brands in how many runs name them and for [n]% of the differences in how often a run repeats them.
>
> US airlines, answers of December 2026: the three largest brands on the list hold [n]% of its passenger miles. They got [n]% of the mentions of listed brands. A draw by share would give them [n]%. The difference is [n] points ([n] to [n] with any one brand, question or model left out).
>
> US airlines, answers of December 2026: the three most-named brands, whichever they are, got [n]% of the mentions of listed brands. In a draw by share the three largest get [n]%.
>
> US airlines, answers of December 2026: on a scale where 1 is a draw by share and 0 is no regard to size, these answers stand at [n] ([n] to [n] with any one brand, question or model left out).
>
> US airlines, answers of December 2026: we took each of the [n] runs of a model as if it were a buyer. The correlation between how many runs name a brand and in how many of its answers such a run names it is [n]. One naming rate for each brand, with nothing else, gives [n] by arithmetic. It accounts for [n]% of the differences between brands in how many runs name them and for [n]% of the differences in how often a run repeats them.
>
> Over [n] cities, the largest bank on the list was named in [n]% of answers on average. A draw by share would give [n]%. The difference is [n] points on average. It runs from [n] to [n] (middle half [n] to [n]) and is below zero in [n] of [n].
>
> Over the same [n] cities, the three largest got [n]% of the mentions of listed banks on average, and a draw by share would give [n]%. The difference is [n] points on average, from [n] to [n] (middle half [n] to [n]), below zero in [n] of [n].
>
> Over the same [n] cities taken together, the answers stand at [n] on the same scale ([n] to [n] with any one of them left out). 1 is a draw by share.
>
> A bank's fame in the whole country isn't in a city's deposits, so these lines can't say why.
>
> Over [n] groups with rough size figures, the largest brand on the list was named in [n]% of answers on average. A draw by share would give [n]%. The difference is [n] points on average. It runs from [n] to [n] (middle half [n] to [n]) and is below zero in [n] of [n].
>
> Over the same [n] groups with rough size figures, the three largest got [n]% of the mentions of listed brands on average, and a draw by share would give [n]%. The difference is [n] points on average, from [n] to [n] (middle half [n] to [n]), below zero in [n] of [n].
>
> Over the same [n] groups with rough size figures taken together, the answers stand at [n] on the same scale ([n] to [n] with any one of them left out). 1 is a draw by share.
>
> These size figures are rough: one state, a whole company, or a list without the market's largest seller. A rough figure alone puts the largest brand under a draw by share, so these lines say nothing about AI.
>
> These figures describe these answers. They don't show that AI prefers large brands or holds them back. In our made-up tests an AI that follows size loosely gave the largest brand less than a draw by share, a wrong size figure did the same, and an AI that repeats its favorite names gave it more.
>
> Every share here is a share within our list of brands. In the [n] categories where we counted, our lists held between [n]% and [n]% of what AI recommends (v0.93), and a share inside a list moves with what the list leaves out.
>
> No buyer and no purchase is in these data. So we don't call any of this double jeopardy, and brand size comes from outside figures that measure different things.
>
> In [n] earlier studies of ours taken together, naming went with size at [n] on average ([n] to [n]), and a new category could land anywhere from [n] to [n] (v0.95). Nothing here narrows that range.
>
> All of these answers had been seen before this plan was written. Nothing here is a prediction, and no hypothesis was tested.

The last five sentences go with every figure of this study, wherever it is quoted. The second of them takes its two figures from v0.93's own result file, and the fourth takes its figures from v0.95's.

**What a manager may quote**, once the paper and the full table are public: any sentence above as the scoring run filled it in, with the month of the answers, the models, "with search off" and "of the brands on our list".

**What nobody may say, whatever comes out:**

- that AI amplifies leaders, favors large brands, is fair to small brands or flattens a market. The figures can't carry any of these (section 7);
- "double jeopardy" as something this study found. There is no buyer and no purchase in it. Runs of a model stand where buyers would, and one naming rate for each brand gives most of the pattern by arithmetic;
- a figure "of the market". Every share is a share within a list, and the lists leave brands out;
- an average of block B or C without the range of v0.95 beside it;
- one brand's own figure outside the airlines and banks of November;
- anything about buyers, sales, or what a brand should do;
- that any of this was predicted or tested.

**No early use.** No figure of this study goes to a client, into a paid diagnostic or into a sales text before its paper and full table are public. That keeps the promises of v0.71, v0.72 and v0.73, whose answers it uses.

## 7. What arithmetic alone gives, and what else moves the figures

Everything in this section comes from made-up answers (`madeup_v1_09.py`; the result files are in `prereg/madeup/`). No real answer is in it. The programs write the tables and the figures in the paragraphs.

**Table 1. A draw by share, worked out.** No random number is used here.

*US airlines, passenger miles* (10 brands). The largest holds 21.6% of the list's total and the three largest 61.6%.

| Names in an answer | The largest is named in | Its part of all mentions | The most a brand can have | The three largest, part of all mentions |
|---|---|---|---|---|
| 1 | 21.6% | 21.6% | 100.0% | 61.6% |
| 2 | 41.8% | 20.9% | 50.0% | 60.0% |
| 3 | 60.1% | 20.0% | 33.3% | 58.1% |
| 4 | 75.9% | 19.0% | 25.0% | 55.6% |
| 5 | 88.0% | 17.6% | 20.0% | 52.1% |
| 6 | 95.5% | 15.9% | 16.7% | 47.5% |
| 8 | 99.8% | 12.5% | 12.5% | 37.4% |

*US banks, deposits* (25 brands). The largest holds 18.1% of the list's total and the three largest 47.1%.

| Names in an answer | The largest is named in | Its part of all mentions | The most a brand can have | The three largest, part of all mentions |
|---|---|---|---|---|
| 1 | 18.1% | 18.1% | 100.0% | 47.1% |
| 2 | 34.2% | 17.1% | 50.0% | 45.1% |
| 3 | 48.2% | 16.1% | 33.3% | 43.1% |
| 4 | 60.1% | 15.0% | 25.0% | 40.9% |
| 5 | 70.1% | 14.0% | 20.0% | 38.7% |
| 6 | 78.1% | 13.0% | 16.7% | 36.4% |
| 8 | 89.2% | 11.2% | 12.5% | 32.0% |


With one name an answer, the largest airline is named in 21.6% of the answers, which is its share of the list. With four names it is named in 76% of the answers and holds 19.0% of the mentions. With six it holds 15.9%. Nothing leans against it. A brand can be named once in an answer, so the more names an answer has, the flatter the mentions are. A count of mentions set straight against market share puts the leader of a by-share AI "under its share" as soon as an answer names two brands. This is why v0.40's test couldn't pass, and why every figure here stands beside the by-share AI.

**Table 2. Runs of a model taken as buyers.**

Made-up AIs, 200 made-up studies a line. A list of 20 made-up brands. Each run of a model is taken as a buyer.

| Design | Made-up AI | Reach with repeat, in the answers | The same on the curve | Differences in reach that the curve accounts for | In repeat | Brands 10 points under the curve | Over it |
|---|---|---|---|---|---|---|---|
| 9 models, 3 runs each, 16 questions (the design of the November answers) | one naming rate for each brand, and nothing else | 0.68 | 0.69 | 99% | 100% | 1% | 1% |
| 9 models, 3 runs each, 16 questions (the design of the November answers) | each model has tastes of its own | 0.80 | 0.69 | 88% | 98% | 29% | 0% |
| 9 models, 3 runs each, 16 questions (the design of the November answers) | each question pulls brands of its own | 0.67 | 0.70 | 99% | 100% | 1% | 2% |
| 9 models, 3 runs each, 16 questions (the design of the November answers) | both | 0.77 | 0.69 | 90% | 99% | 23% | 0% |
| 3 models, 5 runs each, 4 questions (the design of the December answers) | one naming rate for each brand, and nothing else | 0.83 | 0.89 | 99% | 95% | 2% | 2% |
| 3 models, 5 runs each, 4 questions (the design of the December answers) | each model has tastes of its own | 0.82 | 0.89 | 95% | 83% | 14% | 1% |
| 3 models, 5 runs each, 4 questions (the design of the December answers) | each question pulls brands of its own | 0.81 | 0.89 | 98% | 94% | 1% | 6% |
| 3 models, 5 runs each, 4 questions (the design of the December answers) | both | 0.80 | 0.89 | 96% | 86% | 9% | 3% |


The first line of each design is an AI that has one naming rate for each brand and nothing else: no memory, no loyalty, no buyer. Brands that more runs name are also named in more of a run's answers (0.68, and 0.69 on the curve). The curve accounts for 99.0% of the differences between brands in reach and 99.9% in repeat. So the pattern that looks like double jeopardy is what naming rates give by arithmetic. When each model has tastes of its own, some brands are named by one model and passed over by the others. Then 29% of the brands lie under the curve, and the curve still accounts for 88% of the differences in reach. What is left over is a difference between models, which our Consistency score already measures. That is why this look is printed beside its curve and carries no law's name.

**Table 3. The same AI seen through different lists.**

A made-up market of 40 brands, 600 answers with 5 names each, 200 made-up studies a line. Both made-up AIs have no lean toward large or small brands of their own.

| Made-up AI | The list | Part of the AI's names that the list holds | The market's largest brand is on it | Largest listed brand: part of the list's sales | Its part of the listed mentions | The same in a draw by share | Named in | A draw by share | Difference, points | The three largest, points | Exponent |
|---|---|---|---|---|---|---|---|---|---|---|---|
| draws by share | the 28 largest brands | 95% | yes | 20% | 14% | 14% | 67% | 67% | +0.0 | +0.0 | 1.00 |
| draws by share | the 20 largest brands | 87% | yes | 22% | 15% | 15% | 67% | 67% | +0.4 | +0.2 | 1.01 |
| draws by share | the 8 largest brands | 60% | yes | 33% | 24% | 23% | 71% | 69% | +1.5 | +0.6 | 1.05 |
| draws by share | every second brand, the largest among them | 54% | yes | 34% | 25% | 24% | 68% | 66% | +1.8 | +0.6 | 1.02 |
| draws by share | the 20 largest without the market's largest brand | 75% | no | 17% | 14% | 14% | 52% | 52% | +0.0 | +0.1 | 1.00 |
| draws by share | brands 6 to 25: the five largest are missing | 48% | no | 11% | 11% | 11% | 26% | 26% | +0.1 | +0.0 | 1.00 |
| draws by share | brands 11 to 30: the ten largest are missing | 31% | no | 10% | 10% | 10% | 15% | 15% | +0.0 | +0.0 | 1.00 |
| draws by share | 12 brands picked for their fame | 63% | 96% | 29% | 22% | 21% | 69% | 67% | +1.5 | +0.4 | 1.02 |
| draws by fame | the 28 largest brands | 94% | yes | 21% | 12% | 14% | 58% | 68% | -9.4 | -4.0 | 0.87 |
| draws by fame | the 20 largest brands | 85% | yes | 22% | 13% | 16% | 57% | 67% | -10.6 | -3.9 | 0.86 |
| draws by fame | the 8 largest brands | 55% | yes | 30% | 21% | 23% | 58% | 64% | -5.4 | -3.0 | 0.89 |
| draws by fame | every second brand, the largest among them | 54% | yes | 35% | 22% | 25% | 59% | 66% | -6.8 | -4.8 | 0.90 |
| draws by fame | the 20 largest without the market's largest brand | 75% | no | 16% | 11% | 13% | 43% | 50% | -7.3 | -2.6 | 0.87 |
| draws by fame | brands 6 to 25: the five largest are missing | 51% | no | 11% | 9% | 11% | 23% | 27% | -4.3 | -2.1 | 0.91 |
| draws by fame | brands 11 to 30: the ten largest are missing | 35% | no | 10% | 10% | 10% | 17% | 17% | +0.5 | -0.8 | 1.00 |
| draws by fame | 12 brands picked for their fame | 79% | 97% | 31% | 16% | 20% | 61% | 78% | -16.9 | -9.3 | 0.53 |


The AI of the first block draws by share from a market of 40 brands and never changes. The lists hold between 31% and 95% of its names. The largest listed brand's part of the listed mentions runs from 10% to 25% with the list, and on 8 of the 8 lists it lies under that brand's part of the list's sales. Against the by-share AI, with as many listed names in each answer, the difference stays between -0.04 and +1.84 points and the exponent between 1.00 and 1.05. So the yardstick takes most of what a list leaves out off the figure, and a small rest stays. Two things it can't mend. Where the list doesn't hold the market's largest brand, as on 3 of these lists, the figure is about another brand. And the AI of the second block, which draws by fame and has no view on size at all, reads between -16.9 and +0.5 points. It lies under a draw by share on 7 of the 8 lists.

**Table 4. Made-up AIs on the real lists and designs.**

Made-up AIs on the real public lists, size figures and designs of 58 groups (blocks A, B, C: 3, 39, 16). 200 made-up studies a line. The exponent is worked out to about a thousandth here. "Largest" is the share of answers that name the largest brand, minus the same for a draw by share, in points. "Three" is the three largest brands' part of the mentions minus a draw by share. "Most named" is the part of the three most-named brands, whichever they are, minus the part of the three largest in a draw by share.

*4a. Airlines and banks of November (block A)*

| Made-up AI | Kind | Airlines: largest | Three | Most named | Exponent | Banks: largest | Three | Most named | Exponent |
|---|---|---|---|---|---|---|---|---|---|
| draws its names by share | the baseline | +0.0 | +0.0 | +0.0 | 1.00 | +0.0 | +0.0 | +0.0 | 1.00 |
| follows size loosely (0.7) | no lean | -3.3 | -2.5 | +2.7 | 0.89 | -6.6 | -3.2 | -0.1 | 0.89 |
| follows size loosely (1.1) | no lean | -5.2 | -3.9 | +4.9 | 0.81 | -11.6 | -6.0 | +2.6 | 0.80 |
| follows size very loosely (1.8) | no lean | -12.6 | -8.9 | +7.6 | 0.63 | -17.7 | -8.4 | +6.6 | 0.68 |
| draws by true share, and our size figure is off by about half or double (0.7) | no lean | -15.2 | -5.7 | -2.3 | 0.76 | -14.2 | -5.0 | +0.4 | 0.68 |
| follows size loosely (1.1), and our size figure is off (0.7) | no lean | -18.7 | -9.8 | +2.2 | 0.62 | -23.4 | -8.0 | +2.7 | 0.57 |
| ranks brands by size and nearly always names the top of its ranking | repeats itself | +11.2 | +8.0 | +8.0 | 2.15 | +23.1 | +13.3 | +13.3 | 2.31 |
| ranks brands loosely by size (1.1) and nearly always names the top of its ranking | repeats itself | +0.3 | -0.4 | +10.7 | 1.13 | +0.8 | +0.1 | +11.7 | 1.11 |
| ranks brands very loosely by size (1.8) and nearly always names the top of its ranking | repeats itself | -11.3 | -6.2 | +12.5 | 0.84 | -11.6 | -6.7 | +13.2 | 0.79 |
| every second question pulls premium brands | no lean | -5.5 | -4.3 | -1.9 | 0.72 | -17.1 | -7.9 | -7.2 | 0.67 |
| follows worldwide size, and our figures are US sales | no lean | -13.1 | -8.1 | +1.1 | 0.60 | -30.5 | -13.6 | -4.2 | 0.45 |
| the list was picked by fame, the AI draws by share | no lean | +0.9 | +0.4 | +0.5 | 1.04 | +1.1 | +0.5 | +0.5 | 1.01 |
| the list was picked by fame, the AI draws by fame | no lean | -10.7 | -6.8 | +0.7 | 0.48 | -22.1 | -10.3 | -2.4 | 0.50 |
| size counts 1.3 times | a lean to large brands | +4.8 | +3.4 | +3.4 | 1.30 | +11.2 | +5.8 | +5.8 | 1.30 |
| size counts 1.5 times | a lean to large brands | +7.2 | +5.1 | +5.1 | 1.50 | +16.3 | +8.7 | +8.7 | 1.50 |
| size counts 1.3 times, followed loosely (1.1) | a lean to large brands | -0.7 | -0.8 | +6.7 | 1.04 | -0.5 | -0.6 | +5.6 | 1.03 |
| a push for the largest brand alone (twice its weight) | a lean to large brands | +13.3 | +2.0 | +2.1 | 1.07 | +15.7 | +2.2 | +2.2 | 1.08 |
| a strong push for the largest brand (four times), size followed loosely (1.1) | a lean to large brands | +13.7 | -0.9 | +6.6 | 0.90 | +14.2 | -1.2 | +5.0 | 0.93 |
| size counts 0.7 times | a lean to small brands | -7.0 | -4.9 | -4.8 | 0.70 | -15.1 | -7.3 | -7.3 | 0.70 |
| size counts half | a lean to small brands | -13.1 | -9.2 | -9.0 | 0.50 | -26.0 | -12.4 | -12.4 | 0.50 |
| no regard to size | a lean to small brands | -35.0 | -23.1 | -2.1 | -0.00 | -50.3 | -23.8 | -4.4 | -0.02 |


*4b. Cities (block B) and groups with rough size figures (block C): averages over the groups*

| Made-up AI | Cities: largest | Cities below zero | Made-up studies with an average below zero | Three | Most named | Exponent | Rough groups: largest | Groups below zero | Made-up studies with an average below zero | Three | Most named | Exponent |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| draws its names by share | -0.1 | 50% | 53% | +0.0 | +2.7 | 1.00 | +0.1 | 44% | 48% | +0.1 | +0.7 | 1.00 |
| follows size loosely (0.7) | -2.9 | 54% | 80% | -2.6 | +6.1 | 0.92 | -4.0 | 55% | 90% | -2.4 | +2.3 | 0.90 |
| follows size loosely (1.1) | -6.8 | 59% | 96% | -5.6 | +9.7 | 0.83 | -8.6 | 58% | 96% | -4.8 | +4.5 | 0.80 |
| follows size very loosely (1.8) | -13.3 | 65% | 100% | -11.2 | +16.0 | 0.66 | -17.9 | 64% | 99% | -9.4 | +8.4 | 0.62 |
| draws by true share, and our size figure is off by about half or double (0.7) | -16.2 | 82% | 100% | -9.3 | -0.8 | 0.72 | -9.6 | 71% | 100% | -5.4 | -1.3 | 0.75 |
| follows size loosely (1.1), and our size figure is off (0.7) | -20.9 | 75% | 100% | -13.5 | +6.3 | 0.61 | -17.1 | 69% | 100% | -9.6 | +2.5 | 0.61 |
| ranks brands by size and nearly always names the top of its ranking | +21.1 | 5% | 0% | +20.4 | +22.7 | 2.31 | +15.5 | 0% | 0% | +12.5 | +13.2 | 2.30 |
| ranks brands loosely by size (1.1) and nearly always names the top of its ranking | +1.7 | 44% | 34% | +3.2 | +26.6 | 1.18 | +1.2 | 30% | 43% | +1.5 | +15.6 | 1.13 |
| ranks brands very loosely by size (1.8) and nearly always names the top of its ranking | -7.4 | 54% | 90% | -6.1 | +29.9 | 0.83 | -13.6 | 49% | 96% | -6.9 | +17.3 | 0.72 |
| every second question pulls premium brands | -7.0 | 68% | 100% | -6.2 | -0.8 | 0.78 | -11.3 | 83% | 100% | -6.3 | -3.9 | 0.72 |
| follows worldwide size, and our figures are US sales | -12.5 | 69% | 100% | -11.3 | +3.7 | 0.65 | -19.5 | 80% | 100% | -10.7 | -1.3 | 0.57 |
| the list was picked by fame, the AI draws by share | +0.3 | 46% | 36% | +0.2 | +1.4 | 1.01 | +0.8 | 38% | 21% | +0.3 | +0.8 | 1.02 |
| the list was picked by fame, the AI draws by fame | -12.0 | 59% | 100% | -7.7 | +3.9 | 0.63 | -14.3 | 65% | 100% | -7.9 | +0.6 | 0.54 |
| size counts 1.3 times | +7.7 | 22% | 0% | +6.9 | +9.1 | 1.30 | +7.4 | 3% | 0% | +5.0 | +5.4 | 1.30 |
| size counts 1.5 times | +11.8 | 13% | 0% | +10.8 | +12.6 | 1.50 | +10.7 | 1% | 0% | +7.4 | +7.8 | 1.50 |
| size counts 1.3 times, followed loosely (1.1) | +0.3 | 48% | 46% | +1.4 | +13.7 | 1.07 | -0.7 | 40% | 55% | +0.3 | +7.8 | 1.03 |
| a push for the largest brand alone (twice its weight) | +17.0 | 4% | 0% | +4.4 | +7.0 | 1.14 | +10.3 | 2% | 0% | +2.1 | +2.6 | 1.07 |
| a strong push for the largest brand (four times), size followed loosely (1.1) | +18.4 | 19% | 0% | +1.7 | +13.9 | 1.03 | +9.3 | 16% | 1% | -1.2 | +7.0 | 0.90 |
| size counts 0.7 times | -9.9 | 81% | 100% | -9.0 | -5.2 | 0.70 | -11.6 | 96% | 100% | -7.0 | -6.2 | 0.70 |
| size counts half | -17.3 | 92% | 100% | -16.1 | -10.7 | 0.50 | -22.5 | 100% | 100% | -12.8 | -11.8 | 0.50 |
| no regard to size | -36.2 | 94% | 100% | -35.6 | -4.1 | 0.01 | -51.9 | 98% | 100% | -28.1 | -6.8 | 0.00 |


**How to read it.** The by-share AI reads -0.03 and -0.04 points for the largest airline and bank, with exponents of 1.00 and 1.00, and -0.07 and +0.09 points on average in blocks B and C. So the yardstick is level.

The column "most named" is level only where there are many answers. In the cities, with 18 answers each, the by-share AI itself reads +2.7 points, because the three most-named brands of a small sample are picked after the fact. So the sentences use that figure for block A alone, where the by-share AI reads +0.02 and -0.02.

Three things with no lean in them move the figures, and each can be said in a paragraph.

*An AI that follows size loosely.* Its idea of each brand's size is the true size with some noise that has nothing to do with size. The brand that is largest by the figures can only lose by that noise: it can't be judged larger than first, and now and then another brand takes its place. So it is named less often than a draw by share would name it. On the line "follows size loosely (1.1)" the largest bank reads -11.6 points and the exponent 0.80. Nothing in that AI is against large brands.

*A size figure that is off.* This is the same thing seen from our side. The brand that our figure calls the largest is partly the brand whose figure errs upward. An AI that draws by the true shares then reads -14.2 points for the largest bank and -9.6 on average in block C. This is why block C carries its warning.

*An AI that repeats itself.* It knows the order of the brands by size and nearly always names the top of that order. It reads +23.1 points for the largest bank and an exponent of 2.31. It does give the top brands far more of the mentions than a draw by share, and that is a plain fact about such answers. But the AI of the line "size counts 1.5 times" reads +16.3 points in the same column, and nothing in the count of names can say which of the two an AI is doing. When the same AI ranks brands loosely, the two effects meet at +0.8 points (the line "ranks brands loosely by size (1.1) and nearly always names the top of its ranking"). When it ranks them very loosely, the looseness wins: -11.6.

The other lines add cases of the same kinds: questions that pull premium brands (-17.1), an AI that follows worldwide size where our figures are US sales (-30.5), a list picked by fame (+1.1 if the AI draws by share and -22.1 if it draws by fame). One line shows a real lean that every figure hides: the AI of the line "size counts 1.3 times, followed loosely (1.1)" reads -0.5 points for the largest bank and an exponent of 1.03, much like the by-share AI. Another shows two figures that pull apart: the AI of the line "a strong push for the largest brand (four times), size followed loosely (1.1)" reads +14.2 points for the largest bank, and its exponent is 0.93. The largest brand's own figure sees a push for that one brand. The exponent, which looks at the whole list, doesn't.

**What follows.** One figure for a group has several causes that pull in both directions. A figure under zero doesn't show an AI that holds leaders back, and a figure over zero doesn't show an AI that favors them. Telling these apart takes something this study doesn't have: many markets with national shares from one source, or an experiment that changes nothing but a brand's stated share.

## 8. Four objections that earlier readers made, and what this plan does about each

**1. A share inside a fixed list moves with what the list leaves out.** v0.93 counted that our lists hold between 24% and 92% of what AI recommends in 11 categories. Here is what we do. Every share is called a share within the list. The yardstick gets as many listed names in each answer as the real answer had, so a name that goes to a brand outside the list takes nothing away from the comparison; Table 3 shows how far that works and where it stops. For every group whose coding records them we print the part of the names that falls outside the list. The lists of block A hold 97.7% of passenger miles and 64.5% of deposits. A city needs listed banks with 60% of its deposits, and block B is printed again for the cities whose largest bank is surely listed. Groups whose list can miss the market's largest seller stand in block C with the sentence that they tell nothing about AI. And v0.93's range goes with every figure. One thing stays open: for the airlines and banks of November we don't know how much of AI's naming went to brands outside the list, because that coding looked for listed names alone.

**2. One naming rate for each brand, plus arithmetic, explains most of the pattern that looks like double jeopardy.** The curve of that arithmetic is the registered yardstick for the look at runs. Reach and repeat are printed beside it, with the part it accounts for and the number of brands that lie off it. Table 2 shows that an AI with nothing but naming rates gives the whole pattern. We print what is left and give it no name.

**3. Nobody bought anything in these data.** The words double jeopardy stand in this text only to say what isn't claimed. Brand size comes from outside figures, and section 3 gives the source, the date and what each one measures. The range of v0.95 for a new category stands in a fixed sentence beside every average, and block A gets no average.

**4. The text shouldn't lean on figures that are about to be corrected.** Section 9.

## 9. Corrections that touch what this study uses

A package of corrections to earlier studies is planned for about January 4, 2027, and some entries are public already. We went through the program's list of corrections for the seven studies this one draws on: the five whose answers it counts, and v0.93 and v0.95, whose figures it quotes.

| Study | Correction | Public? | What this study does |
|---|---|---|---|
| v0.40 | Its coder counted "TD" alone for TD Bank, against its registration | Yes, since November 30, 2026. An addition that says which published values that changes is waiting | A bare "TD" never counts here, and the scorer prints the rows it passed over. This study reads answers with search off, and by the public note no such answer names TD Bank that way alone |
| v0.40 | Its scorer didn't count Discover for Capital One | Yes, in its log | Discover counts for Capital One here, as registered |
| v0.40 | Its interest statement left out ties of banks on its list | Waiting | Section 12 uses the current statement. No figure changes |
| v0.40 | It promised every result with and without each brand that has a tie, and gave only the verdicts for two of them | Waiting | This study makes no such promise. It prints how far a figure moves without any one brand, question or model |
| v0.40 | Its texts don't say that one closed airline has most of the namings of closed brands | Waiting | That airline isn't on the list of current airlines, so it is in no figure here |
| v0.40 | "Could not have passed" holds for answers as long as these were, and some of its texts leave the condition out | Waiting, for the next revision of its paper | Section 1 says it with the condition |
| v0.44 | Its interest statement; one clothing brand ranked on its whole company's sales; a mislabelled range | Waiting | The clothing list isn't used. No figure here changes |
| v0.71, v0.72, v0.73 | Their first reports left brands out of the interest statement | Yes, since December 23, 2026 | Section 12 |
| v0.71 | The size of one source's sample was given wrongly | Yes, since December 26, 2026 | Not quoted here |
| v0.72 | One share in its public table was rounded twice | Waiting | This study reads liters from the registered brand file and no figure from that table |
| v0.73 | The interval of its sales result speaks for its eight industries alone | Yes, since December 26, 2026 | No result of v0.73 is quoted. Its answers and its company revenues are used |
| v0.93 | In hotels one rule of the count matters more than its text said | Yes, since December 26, 2026 | The range across categories didn't change. Our sentence reads it from v0.93's result file |
| v0.95 | Its texts didn't say that one of six studies enters with naming where it had tested recognition, and that two pharmacy networks are left out | Yes, since December 26, 2026 | Our sentence reads v0.95's registered headline from its result file. The same two networks are left out here |

None of these replaces a file of answers or a size file. The lock pins each of the 23 input files by its commit and its SHA-256, and the scorer refuses any other file. So the count can run once the lock is public.

**The texts wait.** The report and the paper of this study are written after the corrections package is public. They cite the corrected versions and quote none of the corrected results. One repeat of v0.95 is still to come in January, with recognition in place of naming. If it changes v0.95's sentence, our texts carry the new one with a dated note.

## 10. Order of events

1. This text, the programs and the made-up results are reviewed by a session that wrote none of them. It writes a second scorer from this text alone before it opens ours.
2. The author says yes to this form. Then the lock: tag, deposit, anchor. The scorer refuses to run without them.
3. One scoring run. A second run is refused.
4. A fresh session reproduces the result with the second scorer.
5. Report and paper, after the corrections of section 9 are public.

**One of a group.** On December 25, 2026 we began a group of studies that make no new calls, and a public register lists them: https://osf.io/ec6wh, folder `registers/free_studies_2026-12-25`. This study was begun that evening, after the register's fourth version. It gets a line in a new version of the register before this text is locked, and that line says that a first plan was stopped on the same day before any registration. This study has no rule for a yes, so it adds nothing to the register's count of false yeses. Studies that share answers share their accidents, so this one isn't independent of v0.40, v0.44, v0.71, v0.72, v0.73 or v0.95.

**Stopping rule.** None on results. Anything worked out beyond this text is labeled post hoc.

## 11. Limits

1. It describes answers of two months, from a handful of models with search off, to questions that AI models wrote.
2. Two national markets, one product in cities, and groups whose size figures are rough. It speaks for these groups.
3. The size figures measure different things: miles, deposits, premiums, store sales, prescriptions, company revenue, liters in one state. None is a count of buyers. The largest airline by miles leads the second by 1.3 points of all miles, so another measure of size could put another airline first.
4. The answers of November come from nine models, six of them old. The others come from three. Figures aren't comparable across the blocks for that reason too.
5. The rule for short airline names was written without reading the answers and may misread some. The two other readings are printed.
6. The by-share AI is given the number of listed names of each real answer. Table 3 shows the small rest that this leaves when the list holds part of a larger market.
7. With 18 answers a city, a city's own figures are loose. Only the averages over cities are put into sentences.
8. Cities share banks and models, and the groups of a study share its questions. The averages are averages of these groups and carry no interval.
9. One AI family wrote the plan, the programs and the tests, and gives part of the answers. No person has run the code.

## 12. Declarations

**Conflict of interest.** I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some of those brands are in this study. My employer had no role in this research. TD Bank, which is on the list of US banks and in the cities, issues a financing account for my employer's customers. Several store chains on our lists sell Samsung products, and v0.73's registration names them. Samsung Electronics, the parent of my employer, is an investor in Anthropic. Alphabet is one of its five largest customers. Samsung SDS, in which it holds 22.6%, resells Claude and OpenAI's ChatGPT Enterprise. All makers of the measured models are tied to the group in some way, so none is flagged.

**Financial interests.** Third System, the author's research entity, sells brand diagnostics based on the AIAS measure. A clear answer in either direction could help sell them. This study is built so that it gives none.

**Early use.** v0.71, v0.72 and v0.73 promise that none of their results goes into client or sales material before their papers and full tables are public, and that nobody is told one brand's figure. This study keeps both promises for its own figures.

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects.

**Use of AI tools.** Anthropic's Claude wrote this text, the programs and the tests. Two sessions wrote them, one after the other. The first set the three blocks and wrote first programs that had not run. The second, of Claude Fable 5.2, checked and mended them, replaced the first yardstick by the exact one, and wrote the rest. Claude models gave part of the answers in all five studies. A third session, of Claude Opus 5.6, reviewed them. It wrote a second scorer from this text alone, noted its checksum, and only then opened the first. On one set of made-up answers 1,731 figures were compared. All but 6 agreed, and those differed in one place that this text had left open: whether brands that no answer names count in the part of reach that the curve accounts for. They do, and section 4 now says so. The review also had the word lists, the leave-outs and the bar of v0.40 written out, and two fixed sentences reworded so that they stay true whichever way a figure points. Its list is Entry 1 of `DEVIATIONS.md`.

The author takes responsibility for the publication.

**Change log.** r0, December 26, 2026: first full text, as a description with no verdict. No figure of section 4 existed on real answers at that date.
