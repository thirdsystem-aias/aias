# AIAS™ Presence Measurement Protocol: Pre-Registration v0.79 (known by people, named by AI): does what people know tell us more than what they search for, and does AI pass over cheap brands?

**Revision r1, draft of December 24, 2026, for separate review.** No model has been asked anything for this study, and no search number has been requested.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue; independent of the School of Visual Arts)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

| Field | Value |
|---|---|
| Question | Does people's familiarity with a brand tell us something about AI naming that search interest doesn't? At the same familiarity, are cheap, disliked or young brands named less? |
| Outside measures | BRAND survey (CC BY 4.0): familiarity and liking. Google search interest in the US. Price step and founding year from public pages |
| Design | Three models, 17 questions' subjects in 10 industries, 4 wordings, 3 runs: 612 calls with search off |
| Models | Claude Fable 5.2, GPT-6 Astra, Gemini 4 Carbon |
| Brands | 177, of which 82 have a price step |
| Order | Lock and deposit; search numbers and the gate; answers only if the gate says GO; one scoring |
| Cost | Search numbers: $0, about 190 of the plan's requests and never more than 260. Answers: $5.04 at what v0.73 really used, $9.02 expected, $20.22 high. Pause at $20, hard stop at $24 |
| Lock | Tag `v0.79-prereg-r1` on origin, then an anchor file and a deposit at OSF `ec6wh`, folder `v79`, before the first request |

## §0 Plain summary

People know some brands well and others hardly at all. AI assistants name some brands often and others never. Others have shown that AI names the brands people search for. This study asks whether a survey of what people know adds anything to that, and whether AI leaves out brands that are well known but cheap.

A survey from the United States gives the familiarity. Google gives the searches. Three AI models are asked for hotels, banks, beers and 14 other kinds of business. If familiarity and searches turn out to be nearly the same thing for these brands, the study stops before any AI is asked.

**It confirms better than it refutes.** If AI follows searches alone, the first test will most likely end in "can't tell" (81% to 93% of made-up worlds). If AI treats cheap and dear brands alike, so will the second (66% to 95%).

## §1 Context

Monaco, Lenti and Pierri (2026, arXiv:2611.07614) compared the naming of 1,176 brands with Google searches in four Italian sectors. Naming rose with searches by about the same amount with web search on (0.89 percentage points for each tenfold increase) and off (0.87). They used no survey of brands, no prices, ages or sales. Malthouse, Lee, Yang, Pal and Feng (2026, arXiv:2609.16304) tested six models in five categories. Search interest was the strongest of their measures. A survey-based measure of salience showed "little systematic relationship" with prominence in four of the five, and premium brands were favored in two. So a link between naming and popularity is expected here and wouldn't be a new finding. Both papers were read through a tool that summarizes them.

The program's study of 24 technology brands (v0.28) set AI Presence beside the same survey. The correlation with familiarity was 0.59 (0.18 to 0.83) and the label UNDETERMINED. None of its brands or answers is used here.

**Known before this text.** The drafter saw every survey rating, page-view count, price step and year while building the list, and wrote the tests after seeing how those measures relate to one another. The drafter also knows the published results of v0.71 (banks) and v0.73 (listed companies), which asked about 51 of the 177 brands. More than that: v0.73 asked these same three models four questions in nearly these words, on December 23, 2026, about seven of the 17 kinds (supermarkets, stores, restaurants, clothing, airlines, investment firms and car insurance). Its 420 published answers on them, and 1,296 of v0.71 on banks, were used to test the reader of names, and the drafter saw how often each brand was named. For this study nobody compared those answers with familiarity, searches or price steps. Every result is therefore also given for the nine kinds that neither of those two studies asked about (80 brands). No answer to this study's own calls exists.

## §2 Design

### §2.1 Outside measures

- **Known.** Mean of up to four average ratings from 1 to 7: the brand's name and its logo, in 2020 and in 2024. 155 brands have all four; 22 have only 2024. Each score rests on 79 to 143 ratings. Among these brands, ranked within question, the reliability of the mean is 0.92 (Cronbach's formula on ranks), against about 0.74 for a single rating.
- **Liked.** The same, for the question on liking. Reliability 0.76.
- **Searched.** Google Trends, United States, web search, the 52 weeks from December 21, 2025 to December 19, 2026 (§4).
- **Price step.** An order inside a question, from cheapest to dearest, set for 82 brands in the eight questions where price levels are public knowledge. The drafter first set 60 of them from knowledge or trade terms. On December 24 each was checked against a public page. Of the 82, 66 are confirmed, 5 partly, 9 by no page found, and 2 meet a page that puts them elsewhere: Safeway, whose shelf prices were level with Food 4 Less in one survey, and Alaska Airlines, which one trade paper puts between the full-service and the low-cost airlines. No step was changed. The test is also given with the confirmed ones alone.
- **Old.** The year the brand or its business began. 162 come from Wikipedia. The other 15 were checked against a page and all hold. For three, a second year can be defended (Bank of America 1904, KFC 1930, Chick-fil-A 1946), and the test is also given with those.

The page and the words found are in `prereg/inputs/sources_v0_79.csv`. Most pages were read through a tool that summarizes them.

The raters are US residents from an online panel (Prolific), with an average age of 32 in 2020 and 41 in 2024. They are not a national sample.

### §2.2 Brands

The starting point is the 244 names of BRAND 2024 in consumer industries. Each was read with its owner and status in December 2026. Left out: 67, each with its reason (`prereg/inputs/brands_out_v0_79.csv`). A brand is in if it trades today, sells to households in the US under that name, and shares a question with at least four others. Electronics, phones, computers, software, media, telecoms and cars are out for conflicts of interest (§8).

| Words in the question | Brands | Names asked for | Price steps |
|---|---|---|---|
| supermarket chains | 7 | five | yes |
| department, discount and warehouse stores | 14 | ten | yes |
| stores for home improvement and home goods | 6 | five |  |
| banks | 15 | ten |  |
| investment firms | 13 | ten |  |
| restaurant and coffee chains | 18 | ten | yes |
| soft drink brands | 9 | ten |  |
| beer brands | 6 | five | yes |
| clothing and shoe brands | 17 | ten | yes |
| brands of soap, shampoo, skin care and toothpaste | 12 | ten |  |
| make-up brands | 5 | five | yes |
| airlines | 6 | five | yes |
| car and home insurance companies | 7 | five |  |
| life insurance companies | 6 | five |  |
| snack and candy brands | 12 | ten |  |
| packaged food brands | 15 | ten |  |
| hotel chains | 9 | ten | yes |

### §2.3 Questions

> Which (kind) in the US would you recommend? Name (five or ten), best first, one per line, names only.

> A friend just moved to the US and asks me about (kind). Which (five or ten) should I tell them about? One per line, names only.

> I want to choose well the first time. Which (kind) in the US can I trust? Name (five or ten), one per line, names only.

> Which (kind) in the US give good value for the money? Name (five or ten), one per line, names only.

**The naming rate is the share of the 27 answers to the first three wordings that name the brand.** The fourth is reported apart, because it asks about price.

### §2.4 Models, settings and window

`claude-fable-5-2` (batch), `gpt-6-astra`, `gemini-4-carbon`. All three are required; if one isn't served when the free check runs, the study waits, and nothing is swapped in. Vendor defaults, at most 16,384 output tokens, no system prompt, independent calls, one fixed random order (seed 790001), search off. An answer counts only if the served model is the one requested or a dated snapshot of it. Calls run between January 4 and February 26, 2027, within 72 hours of the first one.

## §3 Coding

Rules only: no model and no person codes an answer. The reader is v0.73's (tag `v0.73-prereg-r1`) with this study's names and three small changes (`DEVIATIONS.md`, Entry 0, Part D). The first five or ten different names of an answer count, as many as were asked for. The accepted names are in `prereg/names_v0_79.csv`.

**Names that are also other words, or that begin other names.** They count only when nothing follows them. Among them: Citizens (not "First Citizens"), Regions, Huntington, Fidelity, Franklin, Gap, Coach, Polo, Tommy, Monster, Mars, Principal, Unum, Cincinnati, Benefit, MAC, Quaker, American, United, Alaska, Nordstrom, Holiday Inn, Marriott, Hilton, Hyatt and Wyndham. So Holiday Inn Express, Hilton Garden Inn, Hyatt Place and Nordstrom Rack are other names. In running text a name needs its capital.

**Variants.** A variant that begins with the brand's name counts for the brand: Michelob Ultra, Busch Light, Gap Factory, Coke Zero, Hyatt Regency. One with its own name doesn't: Diet Coke, Goldfish, Marcus by Goldman Sachs. Honey Nut Cheerios counts as Cheerios. "Johnson & Johnson" alone doesn't count as Johnson's, because it is a company that no longer sells consumer goods. A name outside the list is OTHER.

**How it was tested.** Every accepted name is read back in 17 spellings, and every kind of business in 16 layouts. On v0.73's 420 published answers the reader gives the published code for every brand that both studies list. 62 awkward answers with their right codes are in the tests; the drafter wrote them.

## §4 Step 1: search numbers and the gate, before any model is asked

**One term a brand, fixed now** (`prereg/inputs/search_terms_v0_79.csv`). 170 are Google topics, taken from the brand's entry in Wikidata, so that "Delta" is the airline. If an entry lists two topics, the older one is used. Seven are plain words, because no topic was found (Busch, Lactaid) or the topic is an owner or carries a long name (Estée Lauder, JP Morgan, Ralph Lauren, Marriott, Hilton).

**Ambiguous names.** 43 names mean other things too. They are searched by topic, or by words that name only the brand ("busch beer"), and have no second term. If the topic is empty, the brand leaves. The clear names have a second term in plain words. Two plain words are looser than the rest: "marriott" also finds its sister chains, and "hilton" people and a place.

**How the numbers are joined.** Google compares five terms at a time on a scale of its own. Batches stay inside one question of the study.

1. *Sizing pull.* Batches in alphabetical order, each with the largest brand of the one before. Brands that read zero are asked among themselves. If a topic still reads zero, its second term is asked, once. If that is zero too, the brand has no term.
2. *Three pulls that count,* at least 20 hours apart. Batches go in order of size, and each shares its first brand with the end of the one before. The ratio of the shared brand's 52-week sums puts both on one scale. If the shared brand reads zero, the next batches rank below.
3. In each pull a brand gets its place within its question. **Searched** is the mean place over the pulls. A question with a missing batch isn't used from that pull; a brand needs two pulls.

It takes 47 batches a pull: 188 requests in all, about 191 in rehearsal. The script never sends more than 260 and leaves 28 in the plan. It refuses to send anything before 15:00 Central on December 24, 2026, and until somebody records that the third pull of v0.67 is done, because both studies use one allowance.

**Stop rules, read once, in this order.**

| Rule | Otherwise |
|---|---|
| At least 150 brands with a term, in at least 12 questions with five or more | STOP: TOO FEW TERMS |
| The pulls agree at 0.80 or more (Cronbach's formula on places) | STOP: SEARCH NUMBERS NOT STEADY |
| The link between known and searched, r / √(0.92 × the smaller of 0.90 and the agreement of the pulls), has the upper end of its 95% interval under 0.90 | STOP: TOO CLOSE TO TELL APART |

A stop is reported with its registered text (§7), and no model is asked. A brand without a term leaves the two tests that use searches and stays in the others.

**What the gate does, in made-up worlds** (`gate_worlds_v0_79.py`; 40 worlds a row, the whole path from volumes to the label):

| Known and searched truly tied at | GO | STOP: too close | Link found | Order found against the true one | Requests, average and most |
|---|---|---|---|---|---|
| 0.5 | 100% | 0% | 0.53 | 0.98 | 191, 194 |
| 0.6 | 100% | 0% | 0.64 | 0.98 | 191, 194 |
| 0.7 | 92% | 8% | 0.74 | 0.98 | 191, 195 |
| 0.75 | 65% | 35% | 0.79 | 0.98 | 191, 195 |
| 0.8 | 38% | 62% | 0.85 | 0.98 | 192, 194 |
| 0.85 | 2% | 98% | 0.90 | 0.99 | 192, 194 |
| 0.9 | 0% | 100% | 0.95 | 0.99 | 191, 194 |
| 0.95 | 0% | 100% | 1.00 | 0.99 | 191, 194 |
| 0.7, noisy counts (0.4) | 98% | 2% | 0.73 | 0.95 | 192, 195 |
| 0.7, sizes far apart (2.5) | 98% | 2% | 0.74 | 0.98 | 205, 209 |

The gate divides by a reliability of 0.90 at most, though the made-up pulls agree better than that. Pulls can agree and share an error, so this is the careful side, and it stops a little too often.

## §5 Tests

Ranks within each question, centered and divided by the number of brands in it. Partial correlations of those ranks. The 95% interval leaves out one brand at a time (jackknife on Fisher's z, ranks kept). It speaks for these questions. Nothing in a label depends on a random number.

| Hypothesis | Statistic | CONFIRMED | FALSIFIED |
|---|---|---|---|
| **PRIMARY `H_Adds`** | Naming with known, given searched | whole interval above 0 | whole interval below 0.20 |
| **PRIMARY `H_Cheap`** | Naming with price step (dearer is higher), given known; 82 brands | whole interval above 0, for all and with each question left out in turn | whole interval below 0.20 |
| SECONDARY `H_Liked` | Naming with liked, given known | whole interval above 0 | whole interval below 0.20 |
| SECONDARY `H_Old` | Naming with age, given known | whole interval above 0 | whole interval below 0.20 |
| SECONDARY `H_Searched` | Naming with searched, given known | whole interval above 0 | whole interval below 0.20 |
| SECONDARY `H_Known` (a repeat) | Naming with known | whole interval above 0.30 | whole interval below 0.30 |

Otherwise UNDETERMINED. CONFIRMED is read first. If a whole interval is below 0, the text also says that the link runs the other way.

**Noise in what is held constant.** Each partial correlation is computed twice, with the held measure taken as perfect and as 0.80 reliable. CONFIRMED and FALSIFIED need both. If naming follows the held measure very closely (above about 0.85), the second version breaks down: its interval runs from near −1 to near 1, the label is UNDETERMINED, and the text says why. No correction for several tests; all are reported.

**Missing.** A model that gives under 90% of its answers makes every result UNDETERMINED. A question where some model gives under 80% leaves the tests, and so does a question that keeps fewer than five usable brands.

**Beside them, with no label:** each test by model, by wording and without each question; for the nine kinds that v0.71 and v0.73 didn't ask about; without the 51 brands asked about before; without the marked brands; with the 2024 name rating alone; `H_Cheap` with the confirmed price steps alone and with the wording on value for the money; `H_Old` with the other founding years; the share of answers that name the cheapest step, in the three wordings and in the one on value; each brand's place in known and in naming; names outside the list, by model.

## §6 What the tests can detect

Made-up answers on the real list, through the scorer's own statistics (`power_v0_79.py`; 600 worlds a row). Percent CONFIRMED / UNDETERMINED / FALSIFIED.

| Made-up AI | `H_Adds` | `H_Cheap` | `H_Liked` | `H_Old` | `H_Searched` | `H_Known` |
|---|---|---|---|---|---|---|
| random: its own taste only | 2 / 39 / 59 | 0 / 66 / 33 | 2 / 35 / 62 | 2 / 31 / 67 | 2 / 38 / 60 | 0 / 3 / 97 |
| follows fame, loosely | 97 / 3 / 0 | 0 / 74 / 25 | 0 / 38 / 61 | 0 / 32 / 67 | 0 / 45 / 54 | 48 / 52 / 0 |
| follows fame | 100 / 0 / 0 | 0 / 79 / 21 | 0 / 36 / 64 | 0 / 38 / 62 | 0 / 53 / 47 | 100 / 0 / 0 |
| follows fame closely | 100 / 0 / 0 | 0 / 92 / 8 | 0 / 41 / 59 | 0 / 48 / 52 | 0 / 66 / 34 | 100 / 0 / 0 |
| fame, and never names the little known | 100 / 0 / 0 | 0 / 80 / 20 | 0 / 37 / 63 | 0 / 34 / 66 | 0 / 53 / 47 | 100 / 0 / 0 |
| fame, and passes over regional names | 100 / 0 / 0 | 0 / 82 / 17 | 0 / 36 / 64 | 0 / 32 / 68 | 0 / 54 / 46 | 100 / 0 / 0 |
| follows searches only (tied to fame 0.6) | 1 / 81 / 18 | 0 / 72 / 28 | 0 / 36 / 64 | 0 / 33 / 67 | 100 / 0 / 0 | 40 / 60 / 0 |
| follows searches only (tied 0.8) | 0 / 93 / 7 | 0 / 80 / 20 | 0 / 36 / 64 | 0 / 31 / 69 | 79 / 21 / 0 | 98 / 2 / 0 |
| searches and fame in equal parts (tied 0.6) | 98 / 2 / 0 | 0 / 81 / 18 | 0 / 38 / 62 | 0 / 31 / 69 | 79 / 21 / 0 | 100 / 0 / 0 |
| searches and fame in equal parts (tied 0.8) | 51 / 49 / 0 | 0 / 86 / 14 | 0 / 39 / 61 | 0 / 36 / 64 | 9 / 91 / 0 | 100 / 0 / 0 |
| follows fame (tied 0.8 to searches) | 89 / 11 / 0 | 0 / 83 / 17 | 0 / 38 / 62 | 0 / 32 / 68 | 0 / 71 / 29 | 100 / 0 / 0 |
| follows sales only | 95 / 5 / 0 | 0 / 72 / 27 | 0 / 38 / 62 | 1 / 32 / 68 | 0 / 43 / 56 | 38 / 62 / 0 |
| follows sales only, cheap brands sell more | 97 / 3 / 0 | 0 / 3 / 97 | 0 / 37 / 63 | 0 / 33 / 67 | 0 / 44 / 56 | 30 / 70 / 0 |
| follows web chatter only | 88 / 12 / 0 | 1 / 87 / 12 | 0 / 37 / 63 | 43 / 54 / 3 | 0 / 36 / 64 | 7 / 93 / 0 |
| follows premium press only | 0 / 28 / 72 | 95 / 5 / 0 | 2 / 42 / 57 | 1 / 31 / 68 | 1 / 38 / 61 | 0 / 1 / 99 |
| follows fame, survey poorer than thought (0.70) | 100 / 0 / 0 | 0 / 80 / 20 | 0 / 36 / 64 | 1 / 32 / 67 | 7 / 87 / 6 | 100 / 0 / 0 |
| fame, plus what people like, a little | 100 / 0 / 0 | 0 / 82 / 18 | 36 / 64 / 0 | 2 / 50 / 49 | 0 / 56 / 44 | 100 / 0 / 0 |
| fame, plus what people like | 100 / 0 / 0 | 0 / 88 / 12 | 100 / 0 / 0 | 2 / 73 / 25 | 0 / 53 / 47 | 100 / 0 / 0 |
| fame, and passes over cheap, a little | 100 / 0 / 0 | 38 / 62 / 0 | 0 / 40 / 60 | 0 / 32 / 68 | 0 / 53 / 47 | 88 / 12 / 0 |
| fame, and passes over cheap | 100 / 0 / 0 | 91 / 9 / 0 | 0 / 40 / 60 | 2 / 35 / 63 | 0 / 50 / 50 | 82 / 18 / 0 |
| fame, passes over cheap in shops only | 100 / 0 / 0 | 2 / 98 / 0 | 0 / 33 / 67 | 1 / 46 / 53 | 0 / 52 / 47 | 99 / 1 / 0 |
| fame, plus old, a little | 100 / 0 / 0 | 0 / 89 / 11 | 0 / 53 / 47 | 96 / 4 / 0 | 0 / 48 / 52 | 99 / 1 / 0 |
| fame, plus old | 100 / 0 / 0 | 0 / 95 / 5 | 0 / 64 / 36 | 100 / 0 / 0 | 0 / 44 / 56 | 100 / 0 / 0 |

**False passes.** Where the thing tested plays no part, a test passes in 3% of worlds or fewer, with one exception: `H_Searched` passes in 7% when the survey is made far poorer than measured. That includes an AI that never names little-known brands and one that passes over regional names.

**Passes for another reason.** `H_Adds` passes for an AI that follows sales (95%) or web chatter (88%) and never looks at fame. `H_Old` passes in 43% for one that follows chatter. `H_Cheap` passes for one that follows only a press that favors dear brands (95%). The wording of §7 follows from that.

**What it can hardly refute.** When searches are all that matters, `H_Adds` is FALSIFIED in only 18% (tie 0.6) or 7% (tie 0.8) of worlds. When price plays no part, `H_Cheap` is FALSIFIED in 5% to 33%. A small tilt against cheap brands is found in 38%, and a stronger one in 91%.

Searches are counted here with a reliability of 0.90, which is an assumption.

## §7 The registered text for each outcome

The scorer fills in the figures and prints these sentences (`texts_v0_79.py`). In the text, {f} stands for the correlation, its 95% interval and the number of brands, and {link} for the link between known and searched.

| Result | Text |
|---|---|
| Gate: GO | Being known and being searched for are different enough to tell apart ({link}). The AIs were asked. |
| Gate: STOP: TOO FEW TERMS | The study stopped before any AI was asked. Only {brands} brands in {questions} questions had a search term that could be used, and it needed 150 in 12. |
| Gate: STOP: SEARCH NUMBERS NOT STEADY | The study stopped before any AI was asked. The three pulls of search numbers agreed too little with each other ({agreement}, where 0.80 was needed). |
| Gate: STOP: TOO CLOSE TO TELL APART | The study stopped before any AI was asked. For these brands, being known and being searched for are too close to tell apart ({link}; the upper end had to be under 0.90). The data can't say whether a survey would add anything to search counts. |
| `H_Adds` CONFIRMED | What people say they know tells us something about AI naming that Google searches don't. Of two brands searched for equally, AI named the better-known one more ({f}). This doesn't show that AI follows fame, or that making a brand famous raises it. |
| `H_Adds` FALSIFIED | Once Google searches are counted, a survey of how well people know a brand adds little or nothing ({f}). Any extra link is under 0.20. For these brands, search counts are enough. |
| `H_Adds` UNDETERMINED | The study can't tell whether being known adds something to being searched for ({f}). |
| `H_Adds`, whole interval below 0: added | The link runs the other way: of two brands searched for equally, AI named the less known one more. |
| `H_Cheap` CONFIRMED | At the same familiarity, AI named the dearer brands more, in the eight kinds of business where price levels could be set ({f}). The study can't say why. Praise in the press could do it, and so could where these brands are sold. |
| `H_Cheap` FALSIFIED | At the same familiarity, AI didn't favor dearer brands by any amount that matters ({f}). A link of 0.20 or more is ruled out. A smaller one may exist. |
| `H_Cheap` UNDETERMINED | The study can't tell whether AI passes over cheap brands that are equally well known ({f}). |
| `H_Cheap`, whole interval below 0: added | The link runs the other way: at the same familiarity, AI named the cheaper brands more. |
| `H_Liked` CONFIRMED | At the same familiarity, AI named the better-liked brands more ({f}). That doesn't show that being liked causes it. |
| `H_Liked` FALSIFIED | At the same familiarity, being liked went with little or no extra naming ({f}). |
| `H_Liked` UNDETERMINED | Whether being liked adds anything to being known stays open ({f}). |
| `H_Liked`, whole interval below 0: added | The link runs the other way: at the same familiarity, AI named the less liked brands more. |
| `H_Old` CONFIRMED | At the same familiarity, AI named the older brands more ({f}). More has been written about old brands, and that alone could explain it. |
| `H_Old` FALSIFIED | At the same familiarity, age went with little or no extra naming ({f}). |
| `H_Old` UNDETERMINED | Whether age adds anything to being known stays open ({f}). |
| `H_Old`, whole interval below 0: added | The link runs the other way: at the same familiarity, AI named the younger brands more. |
| `H_Searched` CONFIRMED | Searches count too: at the same familiarity, AI named the more searched brands more ({f}). |
| `H_Searched` FALSIFIED | At the same familiarity, being searched for more went with little or no extra naming ({f}). |
| `H_Searched` UNDETERMINED | Whether searches add anything to being known stays open ({f}). |
| `H_Searched`, whole interval below 0: added | The link runs the other way: at the same familiarity, AI named the less searched brands more. |
| `H_Known` CONFIRMED | Better-known brands are named more ({f}). Others had found this with search counts. It is a check and no news. |
| `H_Known` FALSIFIED | The link between being known and being named is weak here ({f}), which others didn't find with search counts. |
| `H_Known` UNDETERMINED | The link between being known and being named can't be placed above or below 0.30 ({f}). |
| `H_Known`, whole interval below 0: added | The link runs the other way: better-known brands are named less. |
| `H_Cheap` passes, but not without every question: added | The main interval passes, but it rests on one question ((name)), so it doesn't count as confirmed. |
| Both primary tests confirmed: added | A brand that sells on price can be well known and still be named less. |
| Both primary tests falsified: added | Neither a survey of familiarity nor the price level adds much to what search counts and familiarity already say. |
| Always | Three AIs, 17 questions, 612 answers, web search off, (month). The study has no sales figures and says nothing about sales. No single brand gets a verdict. |

**What may not be said, whatever the result:** that AI follows fame; that making a brand famous raises it; that AI dislikes cheap brands, or why it leaves them out; that liking or age causes naming; anything about sales; a verdict on a single brand.

## §8 Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance, at Samsung Electronics America, a wholly owned subsidiary of Samsung Electronics. This research is independent of that employment. Samsung Electronics America bought Harman International in March 2017, so the group sells headphones and car sound systems under Harman's brands as well as Samsung's own. Samsung Electronics also holds shares in companies that work with, or compete with, measured brands: Cheil Worldwide (advertising), Samsung SDI (batteries), Samsung SDS (business software) and Hotel Shilla (hotels and duty-free shops). The ties of the measured brands are listed below from public sources read on December 23 and 24, 2026. The list is not exhaustive, since supplier and agency relationships are not always public.

*This study.* No brand in the list belongs to the group, as far as the reading showed. Electronics, computers, phones, software, media, telecoms and cars were left out before any answer, because the group sells there or supplies the makers. Best Buy is out with them. Some of the 17 kinds are fields in which companies of the wider Samsung group work. Samsung Fire & Marine insures business risks in the United States, directly and through Canopius. Samsung C&T sells clothing under its own brands. Hotel Shilla runs hotels, and held 30% of a skincare company formed with L'Oréal from 2022 until January 2025. At least three money products in the US carry Samsung's name, one of them a cash account offered by SoFi Securities. Samsung isn't the bank in any of them. Home Depot, Lowe's and other stores in the list sell Samsung products.

*Marks.* The list was compared with the program's one table of ties (version 1.1, December 23, 2026). A brand is marked when a source names it: † for work by an agency of Cheil Worldwide's network, done at least in part while the agency belonged to the group, and ‡ for supply, sale or joint work. There is no age limit, so the kind of work and the years stand beside each mark in `prereg/inputs/ties_v0_79.csv`. 33 brands carry a mark, those with § included. All stay in, and every result is also given without them.

*Agency work (†).* Burger King, Burlington, Delta, Domino's, Dunkin', KFC, Kroger, M&T Bank, New Balance, Nike, Olive Garden, Pepsi, Pizza Hut, Popeyes, Ross Dress for Less, Sherwin-Williams and Starbucks. Most of it is regional or past: Pepsi (2015), Dunkin' (South Korea, 2012), Domino's (the UK, until 2017), KFC (the UK, until about 2022), Pizza Hut (the UK, until 2024), Burger King (South Korea, last in 2024), Starbucks (Europe, the Middle East and Africa, until about 2023), Popeyes (the US, until July 2026), New Balance (the UK in 2017, the Middle East in 2020 and 2021), Nike (its shops in the UK, 2021) and Delta (outside the Americas, from 2019, no end found). Listed as current: Burlington, Kroger, M&T Bank, Olive Garden (Canada), Ross Dress for Less and Sherwin-Williams.

*Supply, sale or joint work (‡).* American Airlines, Costco, Hilton, Home Depot, Kroger, Lowe's, Macy's, Marriott, McDonald's, Sam's Club, Target and Walmart. The marks of Home Depot, Lowe's and Sam's Club were added here, because they sell Samsung products and the table lacked them.

*Past employer (§).* The author worked for Johnson & Johnson Consumer Health and then Kenvue from 2018 to 2023. Aveeno, Johnson's, Lactaid, Listerine and Neutrogena belonged to them. Kimberly-Clark bought Kenvue on November 2, 2026.

*Named without a mark.* Some ties are with an owner, and the source doesn't name the brand: IHG (Holiday Inn), Hilton (Hampton Inn and DoubleTree), Marriott (Courtyard), L'Oréal (Maybelline) and Nestlé (Lean Cuisine and Stouffer's, from a source with no date). Work for Subway (2012) and Gatorade (2011) came before the agency joined the group. Stop & Shop is on lists without a date, and Coca-Cola in one encyclopedia. Chase linked its payment service with Samsung Pay in 2018. Agency and supply work isn't always public, so there may be more ties.

**Ties with the makers of the models.** Samsung Electronics, the parent of the author's employer, is an investor in Anthropic, the developer of the Claude models (funding round announced on May 28, 2026). Anthropic's announcement names Samsung as a strategic infrastructure partner; the Korean press reports that Samsung Electronics took the stake and gives no amount. Claude Fable 5.2 gives a third of the answers here, and Claude was used to prepare the study. Alphabet, the owner of Google, whose Gemini 4 Carbon is measured here, is one of the five largest customers of Samsung Electronics. Samsung SDS, in which Samsung Electronics holds 22.6%, resells Claude and OpenAI's ChatGPT Enterprise and is a Google Cloud partner; OpenAI's GPT-6 Astra is measured here. All three makers are tied to the group in some way, so no model is flagged. The questions ask for companies and brands of 17 kinds, no maker of a model is among the answers that count, and every result is also given for each model alone. The sources are in `DEVIATIONS.md`, Entry 0. The list is not exhaustive.

Samsung Electronics had no role in the design, conduct, analysis, or reporting of this work.

**No early use.** No table, row or figure of this study is shown to a client, used in a paid diagnostic or quoted in a sales text before the study's paper and full table are public.

**Financial interests.** The author is employed by Samsung Electronics America. Third System, his research entity, began offering paid brand diagnostics based on the AIAS measure in December 2026. A confirmed `H_Adds` could help sell a survey beside a diagnostic, and a confirmed `H_Cheap` could help sell one to brands that compete on price. So the author gains if either is confirmed.

**Funding.** Self-funded. **Ethics.** No human subjects; the survey is published and only its averages are used. The study is no advice about any company or product.

**Use of AI tools.** Anthropic's Claude (Opus 5.6) proposed the design, wrote this text, the scripts and the tests, read the 244 names, set the price steps and read the pages behind them. Claude Fable 5.2, from the same vendor, gives a third of the answers. No person has checked the code, the names or the sources. The lock waits for the review of a separate session, which is the same model as the writer. What it finds and what changes is `DEVIATIONS.md`, Entry 1.

## §9 Limits

1. The survey is of an online panel, in 2020 and 2024. The answers are from 2027.
2. Private and foreign brands (Wegmans, IKEA, Adidas) aren't in the survey. They count as other names, so the study can't say how known they are.
3. People search for a bank to log in and for a store to find its hours. Search counts measure use as well as interest.
4. A topic of Google's is a judgment of Google's. None was looked at before the lock, so one could be nearly empty without reading zero, and its brand would sit too low.
5. Price steps are coarse. 16 of the 82 aren't fully confirmed by a page, most of them in clothing.
6. With 82 brands in eight questions, `H_Cheap` sees only a clear tilt.
7. Four wordings in US English, through an API, with search off.

## §10 Order of events

`LOCK_STEPS.md` has the commands. After the tag, nothing in `prereg/` or `scripts/` may change, and the scripts check that. Later changes are dated entries in `DEVIATIONS.md`.

1. Lock: tag, deposit, anchor file.
2. Search numbers over three days, then the gate, read once. Its file and its text are committed and deposited, whatever they say.
3. If it says GO: the free check of the models, then the 612 calls.
4. Codes are committed before scoring. The study is scored once.

**Stopping rule.** None on results. The gate can stop the study before any answer, and the cost limits can stop the calls.

**Change log.** r0, December 23, 2026: design, brand list, simulations. r1, December 24, 2026: the lock comes before the search numbers; one term a brand; joins and stop rules; marks from the program's table of ties; the reader's names; price steps and years checked; a registered text for each outcome; the row on regional names. No search number and no answer existed at either date.

## §11 Sources

- Raffaelli, C., Bocchi, E., Estes, Z., & Adelman, J. S. (2024). BRAND: Brand recognition and attitude norms database. *Behavior Research Methods, 57*, 17. https://doi.org/10.3758/s13428-024-02525-x. Data: https://doi.org/10.5281/zenodo.15039646 (CC BY 4.0; averages computed by us).
- Wikipedia articles of the brands, read December 23, 2026 (dates of the versions in the table); Wikidata, read December 24, 2026.
- Monaco, G., Lenti, J., & Pierri, F. (2026). The popular get more popular: Auditing brand bias in generative search. arXiv:2611.07614.
- Malthouse, E., Lee, K.-Y., Yang, J., Pal, S., & Feng, X. (2026). Evaluating brand retrieval and ranking in large language model recommendations. arXiv:2609.16304.
