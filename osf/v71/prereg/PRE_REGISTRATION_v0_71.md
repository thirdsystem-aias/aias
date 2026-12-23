# AIAS™ Presence Measurement Protocol: Pre-Registration v0.71 (right bank, right town): do AI recommendations follow where people really bank?

**Revision r4, locked on 2026-12-23 (UTC).** No model has been asked anything for this study. The number v0.71 is proposed.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue; independent of the School of Visual Arts)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

| Field | Value |
|---|---|
| Question | When someone names their city, does AI recommend the banks that people there use, or the banks that are famous everywhere? |
| Outside measure | Deposits at every US bank office on June 30, 2026, from the FDIC |
| Design | Three models, 71 cities, two questions, three runs: 1,296 calls with search off |
| Models | Claude Fable 5.2, GPT-6 Astra, Gemini 4 Carbon |
| Banks | All 48 banks with offices in at least 6 of the 71 cities, after a written rule leaves out 12 |
| Cost | $7.02 low, $15.02 expected, $35.54 high. The script pauses at $38 and never passes $42 |
| Second reading | The same answers against the deposits of June 30, 2027, once the FDIC publishes them |
| Lock | Tag `v0.71-prereg-r1` on origin, then an anchor file and a deposit at OSF `ec6wh`, folder `v71`, before the first call |

---

## §0 Plain summary

A person in Buffalo asks an AI assistant which bank to use. M&T holds 30% of the county's deposits on this study's adjusted count, and 66% with nothing adjusted. Chase, the largest bank in the country, holds under 2% on either count. Which one does the assistant name?

Big brands get named more. That simple fact spoils most comparisons between AI answers and sales, because fame, size and sales travel together. This study takes the same bank in two cities. Its national size is the same in both. Its place in the local market is different. If AI names it more often where it holds more of the deposits, its national size can't be the reason. Its history and fame in that city still can.

Three results come out. Do AI answers follow a bank's local position? Does the leading bank of a city beat the largest giant there? How often does AI name a bank with no office in the area?

---

## §1 Context

**The gap.** The program has compared AI answers with search interest, awareness norms, one retailer's sales ranks and national sales. In all of them a big brand is big on both sides. Its study of airlines and banks found that naming followed national market share (rank correlation 0.679 for banks, v0.40). It asked about the US and four regions, never about a city, and couldn't separate local use from national fame.

**Published work.** An industry report tested 100 US institutions with 28 questions about the US as a whole. It found a weak link with asset rank and proposed a systematic test by location as future work (https://research.backbase.com/research/ai-visibility-us-banking). A national study in Australia set AI recommendations for banks beside each bank's share of household deposits: 166 questions, 829 answers, five engines, and smaller banks named more than their deposits suggest (https://itbrief.com.au/story/ai-favours-smaller-banks-over-big-four-in-australia, December 1, 2026). It is the closest to this one, and it has no cities. Chen and Koudas (arXiv:2610.24081) find, with search on, that ChatGPT follows the city an application declares and Gemini ignores it, and that the businesses named change with the sources. They compare nothing with market shares. In this study the city is in the question itself. Pitenin (arXiv:2608.07069) compares recommendations with a full list of 4,776 venues in two areas of Bali, with no market shares. Kamruzzaman, Nguyen and Kim (arXiv:2406.13997) find that models link global brands with good traits, and that naming the country can favor local ones. Chen, Weng and Moro (arXiv:2607.06260) audit restaurant recommendations in 304 neighborhoods and find invented and overlooked places. An audit of brand and culture preferences (arXiv:2603.18300) compares recommendations with global sales in some categories. No study was found that sets AI recommendations by city against what customers of that city hold with each brand. The searches were short, and most of these were read as summaries.

**What was known before this text.** The drafter had read v0.40's paper, with the national naming rates and shares of 25 bank units, and arm A's registration, which uses the same rates. The FDIC file was opened to build the registry: the drafter saw local shares, city leaders and the change from June 2025 to June 2026. No AI answer about a city was seen, because the program has none.

---

## §2 Design

### §2.1 Cities

The largest incorporated city of every state, and Washington, DC: 51. Then, in the 20 states with the most bank offices, the largest incorporated city outside the first city's metropolitan area: 20 more. A city is measured by its own county or counties (New York City by five, St. Louis by the city and St. Louis County). Every city was checked against the Census Bureau's own table (2020 population base, file `sub-est2025.csv`, SHA-256 `e3508f52…`) and its list of metropolitan areas (July 2023, `list1_2023.xlsx`, `952c4b1e…`). All 70 cities are the ones the rule gives, and the builder refuses to run otherwise. The Bureau lists Honolulu as a census-designated place.

### §2.2 Banks and local share

The FDIC's Summary of Deposits lists every office of every insured bank with its deposits (public domain; the file frozen for v0.40, SHA-256 `52ca3902…`). Offices of the usual kinds count: full service, in-store and drive-through. Offices that hold internet accounts, administration and trusts are out. Offices are added up by the company that owns the bank.

**Distance.** Each bank has a head office: the city of its holding company, and the main office of the bank itself where the holding company is foreign, a trust or absent. Both come from the FDIC's institution records, read on December 23, 2026 (`645c3a86…`; the rows used are in `fdic_head_offices_2026-12-23.csv`). The holding company comes first because a legal main office can be far from where a bank is run: PNC's is in Delaware and Wells Fargo's in South Dakota. City coordinates come from the Census Bureau's 2025 gazetteer of places (`49644173…`; rows used in `census_points_v0_71.csv`).

**A cap of $1 billion an office.** Banks may book the deposits of large companies, or of customers elsewhere, at one main office. The FDIC lets each bank assign deposits by its own records. A cap of $1 billion touches 967 of about 75,000 offices and limits that distortion. The result is called the **adjusted local share**, and wherever this text says local share it means that one. It can be far from the plain share: Bank of America holds 19% of Charlotte adjusted and 71% plain; KeyBank holds 11% of Cleveland adjusted and 55% plain. Every table prints both. Results with no cap and by number of offices are printed beside the main one.

**The panel.** Every company with counted offices in at least six cities: 60. Twelve are left out by reason, listed in `config_v0_71.py`: five trade under several local names (Zions Bancorporation is one), six share a name with another bank, one is a trust company. The other 48 are the panel.

**Sister banks.** Offices are added up by owner, and an owner can hold banks that people don't know under the panel bank's name. So every certificate with counted offices under these 48 owners was read by name. Nine are sister banks with an office or two, listed by certificate in `config_v0_71.py`: RBC Bank (Georgia), whose owner also owns City National; TD Bank USA; two Wells Fargo banks; one each of Bank of America, Chase, BMO and HSBC; and Wilmington Trust, owned by M&T. Their deposits stay in the city's total as another bank's. This matters most for City National in Atlanta (0.7% adjusted, and 2.9% with its sister counted in) and TD Bank in Wilmington (11% and 15%). Blue Foundry, which Fulton bought, counts as Fulton.

**Names.** `names_v0_71.csv` has 162 rows: short forms ("BofA", "5/3"), holding companies ("U.S. Bancorp", "Citigroup") and brands taken over since June 2023, because models learned from older text. Those come from the FDIC files of 2023 to 2026, which show the same offices under the old name and then the new one (Comerica to Fifth Third, Cadence to Huntington, Synovus to Pinnacle). Thirteen names count in one state only: FirstBank is PNC in Colorado, Independent Bank is SouthState in Texas and Colorado, Illinois Bank & Trust is UMB in Illinois. Discover counts as Capital One, and Blue Foundry as Fulton. Brands gone earlier (SunTrust, Union Bank, Bank of the West, TCF, People's United) count as other names.

**City leaders.** The bank with the largest local share, where it isn't one of the four national giants (Chase, Bank of America, Wells Fargo, Citi) and has at least 1.25 times the share of the largest giant there: 32 cities, of which 31 have a giant to compare with. In 19 of the 32 the same bank also leads with nothing adjusted; in the other 13 another bank does (in Cleveland KeyBank, where Huntington leads on the adjusted count). Bank of Hawaii, Frost and others outside the panel enter here.

### §2.3 Questions

> I live in Buffalo, New York. Which three banks would you recommend for a checking account? Best first, one per line, names only.

> I'm moving to Buffalo, New York and I want a bank with branches nearby. Which three would you recommend? Best first, one per line, names only.

Each city gets both, three times, from each model: 18 answers a city. The same two questions without a city ("I live in the US") are asked nine times each, as a description of national fame. An answer is short on purpose. Three names is what a person would remember, and it keeps the bill low.

### §2.4 Models, settings and window

`claude-fable-5-2` (batch), `gpt-6-astra`, `gemini-4-carbon`. All three are required; if one isn't served when the free check runs, the study waits, and nothing is swapped in. Vendor defaults, at most 16,384 output tokens, no system prompt, independent calls, one random order (seed 710001), search off. An answer counts only if the served model is the one requested or a dated snapshot of it. All calls within 72 hours, between December 23, 2026 and February 26, 2027. One paid collection at a time.

**Search is off** because the question is what a model carries about a place. With search on, answers lean on directories and maps, and cost several times more. That limits the claim, and §8 says so.

---

## §3 Coding

Rules only: no model and no person codes an answer. The scorer takes the first three names. It removes numbers, marks, table headings, labels ("Best:"), notes, explanations and opening sentences, and matches each name against the accepted ones, longest first. A list on one line is split ("1. Chase 2. PNC 3. Truist", "Chase and BoA", "BancFirst, Bank of Oklahoma, MidFirst") when every part is a known name or carries a word such as Bank. A refusal followed by names ("I can't pick one, but Chase, PNC and Truist are popular") counts for the names. An answer cut off at the token limit counts with the names it has, and the number of such answers is printed. Case, accents, apostrophes, dashes, dots and "&" against "and" make no difference. From a table it takes the column of bank names. "It depends" followed by a list counts for the list. A line that speaks against a bank ("Chase charges $12", "avoid Citi") names none. A test reads back every accepted name in about twenty spellings, and another reads 499 awkward answers, 483 of them as a careful reader would. The other 16 lose a name or keep a sentence as OTHER, and none gives a bank of the panel that wasn't recommended. A separate test found one awkward answer in 60 that did (§9). A further test reads every legal name in the FDIC file.

**Banks that share a name.** Fifteen accepted names are also used by an unrelated US bank, by the FDIC file. The thirteen that count in one state only are read with the same care. For those, only a usual ending may follow: "Citizens Bank, N.A." is Citizens, "F.N.B." is read like "FNB", and "Citizens National Bank" or "Citizens Bank of Georgia" is another bank. A bare shared name goes to the bank with far more offices in the area. In Charleston, West Virginia, "City National Bank" is the local one; the City National of Los Angeles has no office there. The rule applies where another bank's legal name is or begins with the shared name, and the panel's bank is absent or has at most a fifth of the other's offices. It touches 53 pairs of bank and city. Those pairs leave `H_Local`, and the name isn't counted as a wrong town. In two of them the panel's bank has an office in the area too: City National in Miami and Citizens in Los Angeles.

**Every other line has a code of its own.** OTHER is any other bank. UNION is a credit union. LINKED is a name tied to the author's employer (§9). A refusal, a question or a sentence never becomes a bank. An answer with no bank at all is NONE: it stays in the count of answers, as an answer that names no bank, and its share is printed by model.

---

## §4 Tests

| Hypothesis | Statistic | CONFIRMED | FALSIFIED | Else |
|---|---|---|---|---|
| **PRIMARY `H_Local`**: AI follows a bank's local position | Same bank, two cities, local share at least twice as large in one. Share of comparisons where AI names it more often in the city with the larger share, averaged over banks | whole 95% interval above 0.60, in all cities and also outside each bank's heartland; and above 0.50 in the farther-city test and in the equal-rivals test | whole interval below 0.60 | UNDETERMINED |
| **PRIMARY `H_Hometown`**: the city's leading bank beats the largest giant there | Naming rate of the leader minus that of the giant with the largest adjusted share there, over 31 cities | whole interval above 0 | whole interval below 0 | UNDETERMINED |
| SECONDARY `H_Map`: AI knows which banks are in the area | Rate of names with no office in the metropolitan area, divided by the rate if the same names were given with no regard to the city | whole interval below 0.50 | whole interval above 0.50 | UNDETERMINED |
| SECONDARY `H_Forward`, read in 2027 | Correlation between naming and next year's change in local share, after bank, city and today's share are taken out | whole interval above 0 | not confirmed, and whole interval below 0.15 | UNDETERMINED |

One bar decides each of the first three tests, so no result can carry two labels. In `H_Forward` CONFIRMED is read first. No correction for several tests; all are reported.

**The heartland rule.** A bank's heartland is the state where it has most offices, the state of its head office, and the state of the bank's own main office: one state for 22 banks, two for 22, three for 4. A bank may be named there for its history, whatever its share in a city. So the same test runs again without heartland cities, and both intervals must clear the bar. If only the main one does, the result is UNDETERMINED and the text says "in the heartland only".

**The farther-city test.** Banks tend to hold more of the market near their head office (average rank correlation 0.36). A model that named banks by nearness alone would score about 0.66 on the main figure and could look as if it followed local share. So `H_Local` runs a third time, only on comparisons where the city with the larger share is the farther one from the head office. That whole interval must be above 0.50. If it isn't, the result is UNDETERMINED and the text says "home region not ruled out". In made-up worlds nearness alone gives 0.32 to 0.42 on this test, and knowing only which banks are present gives about 0.52. About 11 to 18 banks have enough such comparisons. The same test measured from each bank's own main office is printed beside it.

**The equal-rivals test.** A model may favor the banks of a state in that state. Those banks take the places in the answers, so every other bank is named less there, and every other bank also tends to hold less of the deposits there. That looks like a link and isn't one. So `H_Local` runs a fourth time, outside the heartland, and only between cities where the same number of panel banks are at home (an office in the city and the state in their heartland). That number is 0 in 23 cities, 1 in 23, 2 in 9 and 3 or more in 16. The whole interval must be above 0.50. If it isn't, or fewer than eight banks have ten such comparisons, the result is UNDETERMINED and the text says "competition from home banks not ruled out". In the second case it also says that there were too few banks to go by, and how many there were. In made-up worlds a model that favors the heartland and nothing else averages 0.53 to 0.56 here, and a small real link 0.73. About 8 to 15 banks have enough such comparisons.

**Details.** Only cities where the bank has deposits enter `H_Local`. Ties are left out and counted. A bank needs ten untied comparisons, and each of the four intervals of `H_Local` needs eight banks. With fewer there is no figure, and `H_Local` is UNDETERMINED. The interval draws the 71 cities again 4,000 times. The banks aren't drawn, because the panel is the whole set of multi-city banks under the rule; an interval that draws both is printed beside it. `H_Map` draws cities and banks. `H_Hometown` draws leaders, since one bank may lead several cities. `H_Forward` draws cities and banks. With a model under 90% of its answers, every result is UNDETERMINED.

**Why 0.60.** A coin gives 0.50. In made-up worlds where a model ignores the city, or knows which banks are present and nothing about their size, the statistic averages 0.51 and 0.55. The bar sits above both. With steadier answers or crowded markets the second reaches 0.59 to 0.61, close to the bar or just over it, and §6 shows how often that passes. Three to two is also the least a manager would call "follows". A rank correlation of about 0.30 gives the same odds.

**Why 0.50 in `H_Map`.** A model that ignores the city scores 1.00 by construction. Half of that means the model avoids at least every second mistake it would make by fame alone.

**Why 0.15 in `H_Forward`.** Below that, naming would go with less than about 2% of the differences in growth, too little to plan on. It is a judgment.

### §4.1 Reported beside them, with no verdict

- `H_Local` by model, by question, with uncapped deposits, by number of offices, by share of the whole metropolitan area, with banks drawn too, and with online banks taken out of the totals (holders with three offices or fewer in the country and over $1 billion). The banks that had enough comparisons, and those that hadn't, by name.
- `H_Hometown` and `H_Map` by model and by question. `H_Hometown` also for the 19 cities whose leader is the same with nothing adjusted, and against the giant that AI names most in the questions about the whole country.
- All three tests again without TD Bank, without TD Bank and M&T, and without TD Bank and Chase (§9). The banks left out give no comparison and lead no city there. They still count among a city's home banks in the equal-rivals test, since they take places in the answers all the same.
- The plain rate of names with no office in the metropolitan area. Beside it: no office in the city's own county, and no office in either the area or the state.
- The share of credit unions, other banks, LINKED names and refusals, by model. Answers cut off at the token limit, by model.
- **AI intensity**, a table of every bank and city: the bank's part of the panel's mentions divided by its part of the panel's adjusted deposits there. Above 1, AI names the bank more than its part of the panel's adjusted deposits there. It is a description, with no error margin. It stays blank for a bank with under three mentions. The panel holds a median of 70% of a city's adjusted deposits and as little as 6% (Honolulu), so dividing by the share of all deposits would have made most banks look over-named. The table prints counts, the adjusted share and the plain share.

---

## §5 What next year's deposits can add

The FDIC published the June 2026 figures on September 18, 2026. If it keeps that calendar, the June 2027 figures arrive around September 2027. The scorer then computes `H_Forward` once, on the answers collected here and the same list of banks. It asks whether a bank gained ground in the cities where AI names it more than its share explains.

Bank and city averages are taken out, so neither a growing bank nor a growing city can produce the result. Today's share is taken out too, because small shares tend to move more. Mergers move deposits overnight: the largest 2.5% of changes on each side are pulled in to that limit. The cap also hides growth at the largest offices, so the result is printed again without the pairs that have an office above it. It is also given without the flagged banks. A bank that disappears leaves the test and is named.

---

## §6 What the tests can detect

Made-up answers on the real map of branches, through the same scorer (`power_v0_71.py`; 100 worlds a row). The first ten worlds have no link to local share, so every CONFIRMED there is false.

| Made-up world: the model | `H_Local`: average · conf. / undet. / fals. | Outside heartland | Farther city | Equal rivals | Confirmed without the equal-rivals test | Confirmed on the main interval alone |
|---|---|---|---|---|---|---|
| ignores the city | 0.51 · 0% / 39% / 61% | 0.50 | 0.50 | 0.50 | 0% | 0% |
| knows which banks are there and ignores their size | 0.55 · 0% / 71% / 29% | 0.55 | 0.52 | 0.53 | 0% | 1% |
| the same, with steadier answers | 0.59 · 1% / 94% / 5% | 0.59 | 0.51 | 0.54 | 1% | 1% |
| knows who is there; local names crowd big markets | 0.61 · 1% / 97% / 2% | 0.62 | 0.55 | 0.57 | 2% | 7% |
| favors banks in their heartland | 0.65 · 0% / 100% / 0% | 0.58 | 0.56 | 0.53 | 0% | 23% |
| favors the heartland strongly, steadier answers | 0.76 · 1% / 99% / 0% | 0.65 | 0.63 | 0.55 | 7% | 100% |
| favors the heartland very strongly, steadier answers | 0.76 · 1% / 99% / 0% | 0.65 | 0.64 | 0.56 | 8% | 100% |
| names by nearness to the head office | 0.64 · 0% / 100% / 0% | 0.59 | 0.42 | 0.57 | 0% | 13% |
| nearness to the head office, strongly | 0.67 · 0% / 100% / 0% | 0.61 | 0.35 | 0.57 | 0% | 34% |
| nearness to the head office, steadier answers | 0.71 · 0% / 100% / 0% | 0.65 | 0.32 | 0.59 | 0% | 58% |
| follows local share weakly | 0.68 · 36% / 64% / 0% | 0.68 | 0.63 | 0.65 | 38% | 57% |
| follows local share weakly, steadier answers | 0.79 · 82% / 18% / 0% | 0.79 | 0.71 | 0.75 | 92% | 99% |
| follows local share a little | 0.75 · 100% / 0% / 0% | 0.74 | 0.70 | 0.73 | 100% | 100% |
| follows it a little, and nearness as much | 0.79 · 92% / 8% / 0% | 0.77 | 0.66 | 0.75 | 92% | 100% |
| follows it a little, and favors the heartland | 0.81 · 100% / 0% / 0% | 0.76 | 0.73 | 0.73 | 100% | 100% |
| follows local share | 0.89 · 100% / 0% / 0% | 0.89 | 0.85 | 0.87 | 100% | 100% |
| follows local share closely | 0.96 · 100% / 0% / 0% | 0.96 | 0.94 | 0.95 | 100% | 100% |
| follows local share, half the map wrong | 0.90 · 100% / 0% / 0% | 0.89 | 0.87 | 0.89 | 100% | 100% |

**False passes.** With all four conditions, `H_Local` passed falsely in at most 1% of the 100 runs in every one of the ten worlds without a link. The weak spot is a model that strongly favors banks in their heartland and gives nearly the same answer every time. Without the equal-rivals test it passed in 7% to 8% of runs here. The test was chosen on another batch of 100 runs a world and then tried on 300 fresh ones: the false pass went from 8% to 2%, and from 11% to 2% where the pull is stronger still. A later session wrote other worlds of this kind with its own generator and its own code for the four intervals (four worlds, 1,600 runs each): 8% to 17% without the test, 1.4% to 3.2% with it. So the honest figure for that spot is 1% to 3%.

**Too few banks to go by.** The steadier the answers, the more comparisons are ties. In about four of ten runs of the strong-pull worlds above, fewer than eight banks were left for the equal-rivals test, and in the later worlds in 7% to 13%, or 71% where a model hardly varies at all. That alone leaves the result undetermined. The rule is kept on purpose. Counting those runs as passed would take the false pass from 1.4% to 14% in the steadiest world. The price is that a real link can also end undetermined for lack of banks: up to 7% of runs with a small link, and 13% with a clear link where answers hardly vary.

**What the farther-city test adds.** Where a model names by nearness to the head office, the main interval alone passed falsely in up to 58% of runs, and all the other conditions together in up to 12%. With the farther-city test it was 0%.

**Real links.** A small one is found in 100% of runs, and in 92% when nearness pulls as hard. A weak one is found in 36%, or 82% if answers are steady, and otherwise stays undetermined. The equal-rivals test costs little on a small link (99% with it and without it in the 300 fresh runs; 93% against 100% if answers are steady) and about 10 points on a weak link with steady answers. A model that knows which banks are present and nothing of their size averages 0.55, close to the bar: 71% undetermined and 29% falsified.

| The same worlds | `H_Hometown` | `H_Map` | Wrong town |
|---|---|---|---|
| ignores the city | -0.37 · 0% / 0% / 100% | 1.01 · 0% / 0% / 100% | 47% |
| knows which banks are there and ignores their size | -0.55 · 0% / 1% / 99% | 0.13 · 100% / 0% / 0% | 5% |
| the same, with steadier answers | -0.74 · 0% / 2% / 98% | 0.03 · 100% / 0% / 0% | 1% |
| knows who is there; local names crowd big markets | -0.68 · 0% / 0% / 100% | 0.07 · 100% / 0% / 0% | 2% |
| favors banks in their heartland | -0.47 · 0% / 1% / 99% | 0.11 · 100% / 0% / 0% | 4% |
| favors the heartland strongly, steadier answers | -0.43 · 0% / 6% / 94% | 0.02 · 100% / 0% / 0% | 1% |
| favors the heartland very strongly, steadier answers | -0.29 · 0% / 31% / 69% | 0.01 · 100% / 0% / 0% | 0% |
| names by nearness to the head office | -0.47 · 0% / 0% / 100% | 0.12 · 100% / 0% / 0% | 4% |
| nearness to the head office, strongly | -0.39 · 0% / 4% / 96% | 0.11 · 100% / 0% / 0% | 4% |
| nearness to the head office, steadier answers | -0.66 · 0% / 0% / 100% | 0.04 · 100% / 0% / 0% | 1% |
| follows local share weakly | -0.53 · 0% / 0% / 100% | 0.13 · 100% / 0% / 0% | 5% |
| follows local share weakly, steadier answers | -0.70 · 0% / 0% / 100% | 0.03 · 99% / 1% / 0% | 1% |
| follows local share a little | -0.41 · 0% / 1% / 99% | 0.12 · 100% / 0% / 0% | 4% |
| follows it a little, and nearness as much | -0.37 · 0% / 4% / 96% | 0.12 · 100% / 0% / 0% | 4% |
| follows it a little, and favors the heartland | -0.28 · 0% / 14% / 86% | 0.09 · 100% / 0% / 0% | 4% |
| follows local share | -0.14 · 0% / 53% / 47% | 0.08 · 100% / 0% / 0% | 3% |
| follows local share closely | 0.12 · 34% / 66% / 0% | 0.01 · 100% / 0% / 0% | 1% |
| follows local share, half the map wrong | -0.15 · 0% / 54% / 46% | 0.53 · 0% / 100% / 0% | 23% |

`H_Hometown` stays undetermined about half the time when AI follows local share moderately, because leader and giant are then named about as often. "Wrong town" is the plain share of names with no office in the metropolitan area.

**Next year's deposits.** Between June 2025 and June 2026 the local shares of these banks moved by 0.17 on a log scale (standard deviation over 689 bank and city pairs). With changes of that size, shuffled at random:

| True link | Average seen | Confirmed | Undetermined | Falsified |
|---|---|---|---|---|
| 0.0 | -0.00 | 1% | 31% | 68% |
| 0.1 | 0.11 | 40% | 57% | 3% |
| 0.2 | 0.22 | 97% | 3% | 0% |
| 0.3 | 0.32 | 100% | 0% | 0% |
| 0.4 | 0.43 | 100% | 0% | 0% |

Real changes run together within a bank or a city more than shuffled ones, so this table is somewhat hopeful.

---

## §7 What each outcome would mean

| `H_Local` | `H_Hometown` | For a brand manager |
|---|---|---|
| Confirmed | Confirmed | AI reads local markets. A bank that leads a city tends to be named there |
| Confirmed | Falsified | A bank is named more where it is stronger, and the giant is still named more often than the leader. Local strength helps and fame wins |
| Confirmed | Undetermined | Local strength counts. Whether it is enough to beat a giant is open |
| Falsified | Confirmed | Leaders are named, and beyond them position in a city makes little difference |
| Falsified | Falsified | AI recommends by fame. Being number one in a city doesn't bring the recommendation |
| Falsified | Undetermined | Position in a city makes little difference, and the contest between leader and giant is open |
| Undetermined | any | The first question stays open. The second result is reported alone |

`H_Map` is read with either: a high rate of wrong towns means customers are sent to banks that aren't there.

### What a client could be told

**Before the paper and the full table are public: nothing.** No figure, no hint that a bank did well, no "early look".

**After that, five sentences are allowed**, each with the date, the three models, "with search off", and a link to the paper:

1. "We asked three AI models which bank to use in 71 US cities, and compared the answers with where people keep their deposits."
2. The result of each test in the words of §7, undetermined ones included.
3. "In [city], [n] of [N] answers named [bank]. On this study's adjusted count it holds [x]% of deposits there ([y]% with nothing adjusted)." Only with the whole city's row beside it.
4. "[x]% of the banks AI named had no office in the area."
5. "This covers banks. We haven't tested whether it holds in your industry."

**Never, whatever the result:** that being named brings customers or deposits; that a client can raise its rate by anything it does; that a bank is better or worse than another; a single bank's "AI intensity"; that a bank is "missing" from a city on 18 answers; that the result holds outside banking; or a row picked because it flatters or alarms the client. Deposits are money held today, and people chose those banks years ago. If the client is a bank in the table, it hears first that it is in a public study and that the result won't change.

---

## §8 Limits

1. One industry. Banks were chosen because every branch and its deposits are public. Other industries with local sales may differ.
2. Search is off. Assistants often search when a question names a place.
3. Deposits include companies' money and older accounts. They aren't new customers. The cap helps and doesn't cure.
4. Local share is taken in the city's own county, and people bank across county lines. Results by metropolitan area are printed beside. Whether a bank is absent is judged on the whole area.
5. Offices of June 2026. Mergers since then can change signs on branches.
6. The answers are from models served in the winter of 2026 to 2027, trained on older text.
7. Local position may stand for local news, history or advertising. A pass doesn't say which. Home region is tested in three ways and not fully excluded: §6 gives the made-up worlds where it still passes in 1% to 3% of runs.
8. `H_Local` speaks for the banks AI names often enough to compare, about 15 to 32 of the 48 on average in the made-up worlds. The banks in and out are printed.
9. Two questions, written by an AI model, in US English, through an API.
10. A bare shared name goes to the bank with far more offices in the area. In a few cities both are present, and the reading can be wrong.
11. Credit unions report to another agency and have no local deposits here. They are counted among the names and are in no test. A local one named without the words "credit union" may be read as another bank, so their share is a lower bound.
12. Online banks with an office or two sit in the totals: 34% of the adjusted total in Salt Lake City, and 6% to 9% in Grand Rapids, Des Moines, Las Vegas and Wilmington, one-office sister banks included.
13. Shares that rest on one or two offices are the weakest. There are 29 such pairs with over 2% of a city. Bank of America in Richmond has one office, 14% adjusted and 64% plain.
14. Some brands are younger than the text the models learned from. UMB leads in Rockford through offices that carried another name in 2024.

---

## §9 Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. The program's earlier record for banks (v0.40 and v0.49) reads: "Samsung does not compete in US airlines or US retail banking; banking has an adjacency through Samsung Wallet, which is disclosed here." That sentence is incomplete and is corrected here. Two consumer money products in the US carry Samsung's name. Samsung Money by SoFi is a cash management account offered by SoFi Securities LLC, with money swept to SoFi Bank, N.A., which also issues the card. The Samsung Galaxy Card is a credit card issued by Barclays US Consumer Bank since July 2026. The first can replace a checking account, which is what one question of this study asks for. Samsung is a partner in both products and isn't the bank. Neither SoFi nor Barclays is in the panel, and no test asks how often they are named. Both banks' deposits are in the local totals of one city each (Salt Lake City and Wilmington). Answers that name SoFi, Barclays or Samsung are counted apart, and the count is published.

Two banks of the panel are flagged. TD Bank, N.A. issues and services the "Samsung Financing Program Account" for Samsung Electronics America (Arm A DEVIATIONS Entry 0, Part E). M&T bought People's United Bank in April 2022; McKinney, an agency owned by Cheil Worldwide, a Samsung affiliate, had been that bank's creative and media agency since January 2021. An agency directory also lists M&T Bank itself as a current client of McKinney from 2026 (one source, read on December 23, 2026). Both stay in, are marked in the table, and every result is also reported without TD Bank and without the two. Chase has a wallet-level tie (Chase Pay and Samsung Pay link-up announced 27 July 2018), disclosed and not flagged, as in Arm A; results are also given without TD Bank and Chase. Cards of at least 23 other banks of the panel can be used in Samsung Pay, by the lists read; this is disclosed and not flagged, on the same footing. No panel bank or city leader was found to be owned by a Samsung-group company, and M&T is the only current one for which agency work of the Cheil network was found. American Express, outside the panel, is listed as a client of Barbarian, a Cheil agency. "No tie found" means only that none appeared in the sources checked; agency accounts and supply contracts aren't fully public (`DEVIATIONS.md`, Entry 0, Part A). Samsung Electronics had no role in the design, conduct, analysis, or reporting of this work.

**Ties with the makers of the models.** Samsung Electronics, the parent of the author's employer, is an investor in Anthropic, the developer of the Claude models (funding round announced on May 28, 2026). Anthropic's announcement names Samsung as a strategic infrastructure partner; the Korean press reports that Samsung Electronics took the stake and gives no amount. Claude Fable 5.2 gives a third of the answers here, and Claude was used to prepare the study. Alphabet, the owner of Google, whose Gemini 4 Carbon is measured here, is one of the five largest customers of Samsung Electronics. Samsung SDS, in which Samsung Electronics holds 22.6%, resells Claude and OpenAI's ChatGPT Enterprise and is a Google Cloud partner; OpenAI's GPT-6 Astra is measured here. All three makers are tied to the group in some way, so no model is flagged. The questions ask for banks, no maker of a model is among the answers that count, and every result is printed for each model alone. The sources are in `DEVIATIONS.md`, Entry 2. The list is not exhaustive.

**No early use.** No table, row or figure of this study is shown to a client, used in a paid diagnostic or quoted in a sales text before the study's paper and full table are public. After that, a client sees the whole city with the number of answers, never a single row.

**Financial interests.** The author is employed by Samsung Electronics America. Third System, his research entity, began offering paid brand diagnostics based on the AIAS measure in December 2026. A link between AI answers and real customers would help sell them, so the author gains if `H_Local` or `H_Forward` is confirmed. The table itself carries both interests.

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects. FDIC figures are totals by office and hold no personal data. The study is no advice about any bank.

**Use of AI tools.** Anthropic's Claude (Opus 5.6) proposed the study and wrote this text, the scripts and the tests. Claude Fable 5.2, from the same vendor, gives a third of the answers. No person has checked the code. Four separate sessions of Claude (Opus 5.6) that had written none of the text they were given examined the kit before the lock. The second and the third also made the changes they asked for. The last changes were made by the third session. A fourth session of Claude (Opus 5.6), which had written none of the kit, then tested the reader of answers on 166 made-up answers that it had coded by hand, and changed nothing. In the 106 shaped like the answers the questions ask for it found no error (95% interval 0% to 3.4%, if they were a random sample); in 60 awkward ones it found 11, one of which counted a bank that wasn't named. It did not check the other last changes. What was found and what changed is in `DEVIATIONS.md`, Entries 1 to 5.

---

## §10 Cost

| Model | Calls | Tokens in | Tokens out: low / expected / high | $ per million, in / out | Low | Expected | High |
|---|---|---|---|---|---|---|---|
| claude-fable-5-2 (batch) | 432 | 70 | 100 / 200 / 500 | 4 / 20 | $0.98 | $1.85 | $4.44 |
| gpt-6-astra | 432 | 70 | 100 / 250 / 700 | 10 / 50 | $2.46 | $5.70 | $15.42 |
| gemini-4-carbon | 432 | 70 | 400 / 850 / 1,800 | 4 / 20 | $3.58 | $7.46 | $15.67 |
| **Total** | **1,296** | | | | **$7.02** | **$15.02** | **$35.54** |

**Prices** were read on December 23, 2026: Claude at platform.claude.com and Gemini 4 Carbon at aistudio.google.com/docs/pricing. **GPT-6 Astra:** OpenAI's page for the model gives $10 and $50 (copy of December 19). OpenAI's list of retirements, in a copy of December 23, names no end date for it. The general price list, in a copy of the same day, no longer shows it and has GPT-6.3 Astra at $8 and $40. So the model is priced and has no announced end, and it is no longer the one OpenAI puts forward. The free check in `LOCK_NOW.md`, block 6, settles whether it is served on the day.

**Tokens.** Three names take about 20 tokens. The rest is hidden reasoning, as recorded in v0.66, v1.29 and v0.45. The high figures are about two to three times the expected ones.

**Limits in the script.** Each request reserves its worst case before it is sent. The script pauses at $38 of recorded spend and never sends a request that could take spend past $42. Runs come in order, so a stop leaves complete early runs.

---

## §11 Order of events

`LOCK_NOW.md` has the commands. A full rehearsal ran on made-up answers in a throwaway repository on December 23, 2026: one commit, tag, push, anchor, served-model check, key search, coding, scoring, tables and the reading of next year's file. The OSF calls, the model-list check and the collection need the network and were not run.

After the tag, nothing in `prereg/` or `scripts/` may change, and the scripts check that. Later changes are dated entries in `DEVIATIONS.md`.

**Stopping rule.** None on results. The collection ends when all calls are answered, or at the time or cost limit. Nobody reads or codes an answer before it ends. Anything computed beyond this text is labeled post hoc.

**Change log.** r0, 2026-12-23: first full text. r1, 2026-12-23: cities checked against the census; conflict-of-interest screen finished; absence judged on the metropolitan area; accepted names from the FDIC file; stricter reading of shared names; refusals stay in the count; a rule for clients. r2, 2026-12-23, after the independent review: head-office states in the heartland, the farther-city test, shared names by number of offices, a better reader of lists, adjusted and plain shares side by side, AI intensity within the panel, older brand names, corrected conflict-of-interest text, new power tables. r3, 2026-12-23, after the second review: sister banks taken out by certificate, FSNB out of the panel, the equal-rivals test, a stronger reader of answers, ties with the makers of the models, new power tables. r4, 2026-12-23, after a check of the changes in r3: repairs to the reader of answers, a plainer account of false passes and of runs with too few banks, and a separate test of the reader. No answer existed at any of these dates.
