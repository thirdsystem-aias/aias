# AIAS™ Presence Measurement Protocol: Pre-Registration v0.79 (known by people, named by AI): does what people know tell us more than what they search for, and which of the two goes closer with naming?

**Revision r3, draft of December 24, 2026, after a separate review and a second look.** No model has been asked anything for this study, and no search number has been requested.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue; independent of the School of Visual Arts)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

| Field | Value |
|---|---|
| Question | Does people's familiarity with a brand tell us something about AI naming that search interest doesn't? Which of the two goes closer with it? Beside that: at the same familiarity, are cheap, disliked or young brands named less? |
| Outside measures | BRAND survey (CC BY 4.0): familiarity and liking. Google search interest in the US. Price step and founding year from public pages |
| Design | Three models, 17 questions' subjects in 10 industries, 4 wordings, 3 runs: 612 calls with search off |
| Models | Claude Fable 5.2, GPT-6 Astra, Gemini 4 Carbon |
| Brands | 177, of which 82 have a price step |
| Order | Lock and deposit; search numbers and the gate; answers only if the gate says GO; one scoring |
| Cost | Search numbers: $0, about 191 of the plan's requests and never more than 260. Answers: $5.04 at what v0.73 really used, $9.02 expected, $20.22 high. Pause at $20, hard stop at $24 |
| Lock | Tag `v0.79-prereg-r1` on origin (the number in the tag counts locks, and this is the first), then an anchor file and a deposit at OSF `ec6wh`, folder `v79`, before the first request |

## §0 Plain summary

People know some brands well and others hardly at all. AI assistants name some brands often and others never. Others have shown that AI names the brands people search for. This study asks whether a survey of what people know adds anything to that, and which of the two goes closer with what AI names. It also looks at cheap brands: are they named less than others that are equally well known?

A survey from the United States gives the familiarity. Google gives the searches. Three AI models are asked for hotels, banks, beers and 14 other kinds of business. If familiarity and searches turn out to be nearly the same thing for these brands, the study stops before any AI is asked.

**What it can tell.** It depends on how different the two are. If familiarity and searches are tied at 0.6 and AI follows searches alone, the study says that searches are closer in 90% of made-up worlds. If AI follows what people know, it says that the survey adds something in 100%, and that it is closer in 81%. At a tie of 0.8 those three fall to 30%, 73% and 27%, and the study then mostly stops at the gate. For cheap brands it sees only a clear tilt.

## §1 Context

Monaco, Lenti and Pierri (2026, arXiv:2611.07614) compared the naming of 1,176 brands with Google searches in four Italian sectors. Naming rose with searches by about the same amount with web search on (0.89 percentage points for each tenfold increase) and off (0.87). A model listed the brands in each answer, and only brands named five times or more entered. The paper reports no survey of the public, and no prices, ages or sales of the brands. Malthouse, Lee, Yang, Pal and Feng (2026, arXiv:2609.16304) tested six models in five categories. Search interest was the strongest of their measures. Salience, a measure from Kantar's BrandZ, showed "little systematic relationship" with prominence in four of the five categories and an inconsistent one in cruises. Premium brands were favored in two. So a link between naming and popularity is expected here and wouldn't be a new finding. The figures quoted were checked against both PDFs on December 24, 2026.

The program's study of 24 technology brands (v0.28) set AI Presence beside the same survey. The correlation with familiarity was 0.59 (0.18 to 0.83) and the label UNDETERMINED. None of its brands or answers is used here.

**Known before this text.** The drafter saw every survey rating, page-view count, price step and year while building the list, and wrote the tests after seeing how those measures relate to one another. The drafter also knows the published results of v0.71 (banks) and v0.73 (listed companies), which asked about 51 of the 177 brands. v0.73 also asked these same three models four questions in nearly these words, on December 23, 2026, about seven of the 17 kinds (supermarkets, stores, restaurants, clothing, airlines, investment firms and car insurance). Its 420 published answers on them, and 1,296 of v0.71 on banks, were used to test the reader of names, and the drafter saw how often each brand was named. For this study nobody compared those answers with familiarity, searches or price steps. Every result is therefore also given for the nine kinds that neither of those two studies asked about (80 brands). No answer to this study's own calls exists.

## §2 Design

### §2.1 Outside measures

- **Known.** Mean of up to four average ratings from 1 to 7: the brand's name and its logo, in 2020 and in 2024. 155 brands have all four; 22 have only 2024. Each score rests on 79 to 143 ratings. Among these brands, ranked within question, the reliability of the mean is 0.92 (Cronbach's formula on ranks), against about 0.74 for a single rating.
- **Liked.** The same, for the question on liking. Reliability 0.76.
- **Searched.** Google Trends, United States, web search, the 52 weeks from December 21, 2025 to December 19, 2026, asked for in two ways (§4).
- **Price step.** An order inside a question, from cheapest to dearest, set for 82 brands in the eight questions where price levels are public knowledge. The drafter first set 60 of them from knowledge or trade terms. On December 24 each was checked against a public page. Of the 82, 66 are confirmed, 5 partly, 9 by no page found, and 2 meet a page that puts them elsewhere: Safeway, whose shelf prices were level with Food 4 Less in one survey, and Alaska Airlines, which one trade paper puts between the full-service and the low-cost airlines. No step was changed. The test is also given with the confirmed ones alone.
- **Old.** The year the brand or its business began. 162 come from Wikipedia. The other 15 were checked against a page and all hold. For three, a second year can be defended (Bank of America 1904, KFC 1930, Chick-fil-A 1946), and the test is also given with those. Mars leaves this test: the year is the chocolate bar's, and most people know the name as the company's.

The page and the words found are in `prereg/inputs/sources_v0_79.csv`. Most pages were read through a tool that summarizes them.

The raters are US residents from an online panel (Prolific), with an average age of 32 in 2020 and 41 in 2024. They are not a national sample. A single rating rests on about 30 to 40 people.

**The survey is uneven.** Where nearly everybody knows every brand, it says little about who is better known. The table gives, for the brands with all four ratings, how steady the mean is.

| Question | Lowest and highest, of 7 | Reliability |
|---|---|---|
| supermarkets | 2.5 to 6.0 | 0.98 |
| stores | 5.1 to 6.8 | 0.92 |
| home stores | 3.8 to 6.6 | 0.97 |
| banks | 2.2 to 6.3 | 0.98 |
| investment firms | 1.8 to 5.3 | 0.96 |
| restaurants | 3.3 to 6.8 | 0.77 |
| soft drinks | 6.0 to 6.8 | 0.84 |
| beers | 4.5 to 6.3 | 0.88 |
| clothing | 5.1 to 6.6 | 0.89 |
| personal care | 5.2 to 6.6 | 0.77 |
| make-up | 2.8 to 5.6 | 0.92 |
| airlines | 3.4 to 6.0 | 0.88 |
| car and home insurance | 1.8 to 6.1 | 0.97 |
| life insurance | 1.6 to 5.3 | 0.98 |
| snacks and sweets | 3.7 to 6.7 | 0.91 |
| packaged food | 2.8 to 6.4 | 0.94 |
| hotels | 3.6 to 6.0 | 0.98 |

The name rating of some brands moved by more than a point in four years: Sherwin-Williams from 3.6 to 5.4; M·A·C from 4.8 to 3.4; Capital One from 4.9 to 6.1; Alaska Airlines from 3.2 to 4.4.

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

**Names that are also other words, or that begin other names.** They count only when nothing follows them. Among them: Citizens (not "First Citizens"), Regions, Huntington, Fidelity, Franklin, Gap, Coach, Polo, Tommy, Monster, Mars, Principal, Unum, Cincinnati, Benefit, MAC, Quaker, American, United, Alaska, Nordstrom, Holiday Inn, Marriott, Hilton, Hyatt and Wyndham. So Holiday Inn Express, Hilton Garden Inn, Hyatt Place and Nordstrom Rack are other names. In running text a name needs its capital. A brand in brackets after another name ("General Mills (Cheerios)") doesn't count, and neither does "Mars Wrigley". "Mars Inc." does.

**Variants.** A variant that begins with the brand's name counts for the brand: Michelob Ultra, Busch Light, Gap Factory, Coke Zero, Hyatt Regency. One with its own name doesn't: Diet Coke, Goldfish, Marcus by Goldman Sachs. A few flavors that stand before the brand are accepted by name (Honey Nut Cheerios, Cool Ranch Doritos, Flamin' Hot Cheetos, Baked Lay's); others are missed. "Johnson & Johnson" alone doesn't count as Johnson's, because it is a company that no longer sells consumer goods. A name outside the list is OTHER.

**How it was tested.** Every accepted name is read back in 17 spellings, and every kind of business in 16 layouts. On v0.73's 420 published answers the reader gives the published code for every brand that both studies list. 62 awkward answers written by the drafter and 43 by the separate reviewer are in the tests with their right codes. On those 43 the reader first missed 8 names in 5 answers and never credited a wrong brand; the clear ones were added.

## §4 Step 1: search numbers and the gate, before any model is asked

**Two ways of asking, fixed now** (`prereg/inputs/search_terms_v0_79.csv`). A Google topic is Google's own judgment of what a search is about. A topic can be alive and still be the wrong one, or nearly empty. So every brand is asked for twice: by topic, and in plain words.

- **Topic.** 174 topics come from the brand's entry in Wikidata, so that "Delta" is the airline. If an entry lists two, the older one is used. The reviewer read the Wikidata pages of 170 and found each on the page of the right company or brand. That doesn't show how Google fills them.
- **Words.** The brand's name, or the name with a second word where it means other things ("delta airlines", "chase bank", "subway restaurant"). Such words find fewer searches than the brand has, some of them far fewer ("gap store", "coach purse", "spam meat", "burlington coat factory"). Others also find something else: "citizens bank", "us bank" and "wells fargo" find stadiums or arenas too. Hyphens are left out, because Google may read them as "exclude".
- **Busch and Lactaid** have no topic and are asked for in the same words each time, so they have no check. **Mars** has no term: the topic is the bar, and the survey showed a name that most people take for the company.
- **Owners.** For ten brands the topic is a company or carries a long name: Levi's, Gap (whose owner also has Old Navy), Hershey's, U.S. Bank, Tyson, Estée Lauder, JP Morgan (whose owner also has Chase), Ralph Lauren, Marriott and Hilton. In words, "marriott" also finds sister chains such as Courtyard, which is in the same question.

**How the numbers are joined.** Google compares five terms at a time on a scale of its own. Batches stay inside one question of the study.

1. *Sizing pull, by topic.* Batches in alphabetical order, each with the largest brand of the one before. Brands that read zero are asked among themselves. If a topic is empty, the brand's words are asked beside the largest brand of the question, and then among the rest. A brand saved in this way is asked for in words in all three pulls. If its words read zero too, it has no search number.
2. *Three pulls that count,* at least 20 hours apart. **Pulls 1 and 2 use the topics, pull 3 the words.** Batches go in order of size, and each shares its first brand with the end of the one before. The ratio of the shared brand's 52-week sums puts both on one scale. A shared brand that reads zero on one side is taken as a quarter of a point a week there. If it reads zero on both, the next batches rank below.
3. In each pull a brand gets its place within its question, from 0 to 1. The place by topic is the mean of pulls 1 and 2, and the next pull starts only when the one before is whole. A request that failed is asked again.
4. **The check.** A brand whose places by topic and by words differ by more than a third of its question leaves the tests that use searches, and is listed. For the rest, **searched** is the mean of the two places.

It takes 47 batches a pull: 188 requests in all, 191 on average in rehearsal and 216 at most. The script never sends more than 260 and leaves 28 in the plan. It refuses to send anything before 15:00 Central on December 24, 2026, and until the operator records that the third pull of v0.67 is done, because both studies use one allowance.

**Stop rules, read once, in this order.**

| Rule | Otherwise |
|---|---|
| All three pulls are whole. If they can't be finished, the gate is read when the 260 requests are used or after February 5, 2027 | STOP: SEARCH NUMBERS INCOMPLETE |
| At least 150 brands with both numbers before the check, and at least 130 after it, in at least 12 questions with five or more | STOP: TOO FEW BRANDS |
| Pulls 1 and 2 agree at 0.80 or more (correlation of places) | STOP: SEARCH NUMBERS NOT STEADY |
| The link between known and searched, r / √(0.92 × R), has the upper end of its 95% interval under 0.90. R is the reliability of the mean of topic and words, 2w / (1 + w), where w is their correlation before the check; at most 0.90 | STOP: TOO CLOSE TO TELL APART |

That pulls 1 and 2 agree shows only that Google repeats itself. A wrong topic agrees with itself. The correlation of topic and words is printed as the honest measure.

A stop is reported with its registered text (§7), and no model is asked. A brand without a search number leaves the tests that use searches and stays in the others.

**What the gate does, in made-up worlds** (`gate_worlds_v0_79.py`; 100 worlds a row, the whole path from volumes to the label). A wrong topic has nothing to do with its brand and reads low. Words carry an error of their own, and words with a second word read lower.

| Known and searched truly tied at | GO | STOP: too close | STOP: too few | STOP: not steady | Link found | Topic with words | Brands used | Wrong topics caught | Requests |
|---|---|---|---|---|---|---|---|---|---|
| 0.5 | 100% | 0% | 0% | 0% | 0.54 | 0.84 | 164 |  | 191 |
| 0.6 | 100% | 0% | 0% | 0% | 0.64 | 0.85 | 164 |  | 191 |
| 0.7 | 92% | 8% | 0% | 0% | 0.74 | 0.85 | 165 |  | 191 |
| 0.75 | 72% | 28% | 0% | 0% | 0.79 | 0.86 | 165 |  | 191 |
| 0.8 | 37% | 63% | 0% | 0% | 0.84 | 0.86 | 166 |  | 191 |
| 0.85 | 2% | 98% | 0% | 0% | 0.89 | 0.86 | 167 |  | 191 |
| 0.9 | 0% | 100% | 0% | 0% | 0.94 | 0.87 | 167 |  | 191 |
| 0.95 | 0% | 100% | 0% | 0% | 0.99 | 0.88 | 169 |  | 191 |
| 0.7, noisy counts (0.4) | 82% | 8% | 0% | 10% | 0.74 | 0.79 | 158 |  | 192 |
| 0.7, sizes far apart (2.5) | 98% | 2% | 0% | 0% | 0.73 | 0.79 | 159 |  | 207 |
| 0.6, 5% of topics wrong | 100% | 0% | 0% | 0% | 0.65 | 0.78 | 158 | 53% | 192 |
| 0.6, 10% of topics wrong | 99% | 1% | 0% | 0% | 0.66 | 0.72 | 152 | 50% | 193 |
| 0.7, 10% of topics wrong | 71% | 28% | 1% | 0% | 0.76 | 0.73 | 153 | 51% | 193 |
| 0.6, 20% of topics wrong | 77% | 14% | 9% | 0% | 0.69 | 0.61 | 141 | 47% | 195 |
| 0.6, poor words (0.9) | 88% | 4% | 8% | 0% | 0.67 | 0.66 | 141 |  | 191 |
| 0.7, words with a second word find 10 times fewer | 70% | 30% | 0% | 0% | 0.78 | 0.74 | 151 |  | 191 |
| 0.7, words with a second word find 30 times fewer | 54% | 45% | 1% | 0% | 0.79 | 0.70 | 146 |  | 191 |

When words with a second word find far fewer searches, the gate stops more often, as the last two rows show. In the second look's own worlds such words made no AI that follows searches alone pass `H_Adds` (100 worlds).

The check catches only part of the wrong topics. The rest are averaged with their words, and §6 shows what is left of the harm. How many topics are really wrong isn't known.

## §5 Tests

Ranks within each question, centered and divided by the number of brands in it. Partial correlations of those ranks. The 95% interval leaves out one brand at a time (jackknife on Fisher's z, ranks kept). It speaks for these questions. Nothing in a label depends on a random number.

| Hypothesis | Statistic | CONFIRMED | FALSIFIED |
|---|---|---|---|
| **MAIN `H_Adds`** | Naming with known, given searched | whole interval above 0, in both versions | whole interval below 0.30, in the plain version |
| **MAIN `H_Closer`** | r(naming, known) / √0.92 minus r(naming, searched) / √R, for R = 1.00 and 0.80 | KNOWN: whole interval above 0 in both | SEARCHES: whole interval below 0 in both |
| SECONDARY `H_Cheap` | Naming with price step (dearer is higher), given known; 82 brands | whole interval above 0, for all and with each question left out in turn | whole interval below 0.30 |
| SECONDARY `H_Liked` | Naming with liked, given known | whole interval above 0 | whole interval below 0.20 |
| SECONDARY `H_Old` | Naming with age, given known | whole interval above 0 | whole interval below 0.20 |
| SECONDARY `H_Searched` | Naming with searched, given known | whole interval above 0 | whole interval below 0.20 |
| SECONDARY `H_Known` (a repeat) | Naming with known | whole interval above 0.30 | whole interval below 0.30 |

Otherwise UNDETERMINED. CONFIRMED is read first. If a whole interval is below 0, the text also says that the link runs the other way. `H_Closer` has three endings: known is closer, searches are closer, or it can't be told.

**Why two main tests.** `H_Adds` asks whether a survey adds anything. It can hardly say "nothing", so `H_Closer` asks which of the two is the better guide, and either side can win. The two are read together (§7).

**Noise in what is held constant.** Each partial correlation is computed twice, with the held measure taken as perfect and as 0.80 reliable. CONFIRMED needs both. FALSIFIED needs both too, except for `H_Adds`: noise in the searches can only push that figure up, so the plain version is the careful one. If naming follows the held measure very closely (above about 0.85), the second version breaks down: its interval runs from near −1 to near 1, and the text says so. No correction for several tests; all are reported.

**Missing.** A model that gives under 90% of its answers makes every result UNDETERMINED. A question where some model gives under 80% leaves the tests, and so does a question that keeps fewer than five usable brands.

**Beside them, with no label:** each test by model, by wording and without each question; for the nine kinds that v0.71 and v0.73 didn't ask about; without the 51 brands asked about before; without the marked brands; with the 2024 name rating alone; `H_Cheap` with the confirmed price steps alone, with searches held equal too, without fast food and dollar stores, and with the wording on value for the money; `H_Old` with the other founding years; the share of answers that name the cheapest step, in the three wordings and in the one on value; each brand's place in known and in naming; names outside the list, by model.

## §6 What the tests can detect

Made-up answers on the real list, through the scorer's own statistics (`power_v0_79.py`; 600 worlds a row). Percent CONFIRMED / UNDETERMINED / FALSIFIED; for `H_Closer`, known / can't tell / searches. Searches go through the check of §4: topics are counted with a reliability of 0.90 and words with 0.80, which are assumptions.

| Made-up AI | `H_Adds` | `H_Closer` | `H_Cheap` | `H_Liked` | `H_Old` | `H_Searched` | `H_Known` |
|---|---|---|---|---|---|---|---|
| random: its own taste only | 1 / 5 / 93 | 2 / 97 / 1 | 0 / 32 / 68 | 1 / 36 / 64 | 3 / 33 / 64 | 2 / 46 / 52 | 0 / 4 / 96 |
| follows fame, loosely | 92 / 8 / 0 | 43 / 57 / 0 | 0 / 37 / 62 | 0 / 38 / 61 | 2 / 29 / 69 | 0 / 53 / 47 | 44 / 56 / 0 |
| follows fame | 100 / 0 / 0 | 81 / 19 / 0 | 0 / 54 / 46 | 0 / 35 / 65 | 0 / 36 / 64 | 0 / 59 / 41 | 100 / 0 / 0 |
| follows fame closely | 100 / 0 / 0 | 99 / 1 / 0 | 0 / 81 / 19 | 0 / 38 / 62 | 0 / 45 / 54 | 0 / 74 / 26 | 100 / 0 / 0 |
| fame, and never names the little known | 100 / 0 / 0 | 85 / 15 / 0 | 0 / 48 / 52 | 0 / 33 / 67 | 1 / 30 / 69 | 0 / 58 / 42 | 100 / 0 / 0 |
| fame, and passes over regional names | 100 / 0 / 0 | 79 / 21 / 0 | 0 / 56 / 44 | 0 / 36 / 64 | 0 / 30 / 69 | 0 / 63 / 37 | 100 / 0 / 0 |
| follows searches only (tied to fame 0.6) | 0 / 31 / 69 | 0 / 10 / 90 | 0 / 39 / 61 | 0 / 36 / 64 | 1 / 36 / 63 | 100 / 0 / 0 | 39 / 61 / 0 |
| follows searches only (tied 0.8) | 0 / 57 / 43 | 0 / 70 / 30 | 0 / 49 / 51 | 0 / 35 / 65 | 1 / 31 / 68 | 73 / 27 / 0 | 98 / 2 / 0 |
| searches and fame in equal parts (tied 0.6) | 84 / 16 / 0 | 0 / 99 / 0 | 0 / 55 / 45 | 0 / 38 / 62 | 0 / 31 / 68 | 73 / 27 / 0 | 100 / 0 / 0 |
| searches and fame in equal parts (tied 0.8) | 22 / 78 / 0 | 0 / 100 / 0 | 0 / 61 / 39 | 0 / 40 / 60 | 0 / 37 / 63 | 6 / 94 / 0 | 100 / 0 / 0 |
| follows fame (tied 0.8 to searches) | 73 / 27 / 0 | 27 / 73 / 0 | 0 / 49 / 51 | 0 / 40 / 60 | 1 / 33 / 66 | 0 / 75 / 25 | 100 / 0 / 0 |
| mostly searches, a little fame (tied 0.6) | 6 / 78 / 15 | 0 / 50 / 50 | 0 / 46 / 54 | 0 / 35 / 65 | 1 / 33 / 67 | 99 / 1 / 0 | 85 / 15 / 0 |
| mostly fame, a little search (tied 0.6) | 100 / 0 / 0 | 19 / 81 / 0 | 0 / 60 / 40 | 0 / 38 / 62 | 1 / 34 / 65 | 25 / 75 / 0 | 100 / 0 / 0 |
| follows sales only | 88 / 12 / 0 | 34 / 66 / 0 | 1 / 40 / 59 | 0 / 36 / 64 | 1 / 33 / 66 | 0 / 56 / 43 | 36 / 64 / 0 |
| follows sales only, cheap brands sell more | 88 / 12 / 0 | 39 / 61 / 0 | 0 / 0 / 100 | 0 / 35 / 65 | 0 / 28 / 71 | 0 / 51 / 49 | 34 / 66 / 0 |
| follows web chatter only | 85 / 13 / 2 | 40 / 60 / 0 | 1 / 55 / 44 | 0 / 36 / 64 | 36 / 60 / 4 | 0 / 37 / 63 | 8 / 92 / 0 |
| follows premium press only | 1 / 2 / 97 | 1 / 96 / 3 | 96 / 4 / 0 | 2 / 44 / 54 | 2 / 32 / 66 | 2 / 47 / 52 | 0 / 2 / 98 |
| follows fame, survey poorer than thought (0.70) | 100 / 0 / 0 | 54 / 46 / 0 | 0 / 50 / 50 | 0 / 35 / 65 | 1 / 33 / 66 | 5 / 90 / 5 | 100 / 0 / 0 |
| fame, plus what people like, a little | 100 / 0 / 0 | 90 / 10 / 0 | 0 / 55 / 45 | 39 / 61 / 0 | 1 / 52 / 47 | 0 / 63 / 37 | 100 / 0 / 0 |
| fame, plus what people like | 100 / 0 / 0 | 98 / 2 / 0 | 0 / 54 / 46 | 100 / 0 / 0 | 2 / 77 / 21 | 0 / 67 / 32 | 100 / 0 / 0 |
| fame, and passes over cheap, a little | 96 / 4 / 0 | 59 / 41 / 0 | 38 / 62 / 1 | 0 / 38 / 62 | 1 / 34 / 65 | 0 / 57 / 43 | 87 / 13 / 0 |
| fame, and passes over cheap | 98 / 2 / 0 | 52 / 48 / 0 | 92 / 8 / 0 | 0 / 40 / 60 | 0 / 34 / 66 | 0 / 54 / 46 | 80 / 20 / 0 |
| fame, passes over cheap in shops only | 99 / 1 / 0 | 70 / 30 / 0 | 2 / 92 / 6 | 0 / 33 / 67 | 2 / 46 / 52 | 0 / 60 / 40 | 99 / 1 / 0 |
| fame, passes over fast food and dollar stores | 98 / 2 / 0 | 62 / 38 / 0 | 5 / 91 / 4 | 0 / 43 / 57 | 0 / 16 / 84 | 0 / 60 / 40 | 97 / 3 / 0 |
| fame, plus prestigious names, minus fast food and dollar stores | 98 / 2 / 0 | 64 / 36 / 0 | 18 / 81 / 1 | 0 / 39 / 61 | 0 / 29 / 71 | 0 / 62 / 38 | 98 / 2 / 0 |
| searches only, dear brands searched more | 0 / 25 / 75 | 0 / 8 / 92 | 14 / 81 / 6 | 0 / 40 / 60 | 1 / 30 / 68 | 100 / 0 / 0 | 7 / 93 / 0 |
| fame, plus old, a little | 100 / 0 / 0 | 71 / 29 / 0 | 0 / 61 / 39 | 0 / 53 / 46 | 96 / 4 / 0 | 0 / 57 / 43 | 99 / 1 / 0 |
| fame, plus old | 100 / 0 / 0 | 79 / 21 / 0 | 0 / 79 / 21 | 0 / 66 / 34 | 100 / 0 / 0 | 0 / 54 / 46 | 100 / 0 / 0 |
| true fame, older than the panel's, a little (0.2) | 100 / 0 / 0 | 86 / 14 / 0 | 0 / 65 / 35 | 0 / 48 / 52 | 65 / 34 / 0 | 0 / 62 / 38 | 100 / 0 / 0 |
| true fame, older than the panel's (0.45) | 100 / 0 / 0 | 88 / 12 / 0 | 0 / 88 / 12 | 0 / 67 / 33 | 100 / 0 / 0 | 0 / 62 / 38 | 100 / 0 / 0 |
| random, 10% of topics wrong | 1 / 8 / 91 | 2 / 96 / 2 | 0 / 32 / 68 | 2 / 36 / 62 | 2 / 28 / 70 | 2 / 50 / 48 | 0 / 4 / 96 |
| searches only (tied 0.6), 5% of topics wrong | 1 / 39 / 60 | 0 / 17 / 83 | 0 / 38 / 62 | 0 / 37 / 63 | 2 / 28 / 70 | 100 / 0 / 0 | 38 / 62 / 0 |
| searches only (tied 0.6), 10% of topics wrong | 1 / 44 / 55 | 0 / 20 / 80 | 0 / 39 / 61 | 1 / 35 / 64 | 1 / 31 / 68 | 100 / 0 / 0 | 40 / 60 / 0 |
| searches only (tied 0.6), 20% of topics wrong | 1 / 46 / 53 | 0 / 23 / 77 | 0 / 42 / 58 | 0 / 35 / 65 | 1 / 30 / 68 | 100 / 0 / 0 | 38 / 62 / 0 |
| searches only (tied 0.8), 10% of topics wrong | 0 / 67 / 33 | 0 / 77 / 23 | 0 / 48 / 52 | 0 / 35 / 65 | 0 / 33 / 66 | 70 / 30 / 0 | 97 / 3 / 0 |
| equal parts (tied 0.6), 10% of topics wrong | 89 / 11 / 0 | 1 / 99 / 0 | 0 / 54 / 46 | 0 / 39 / 61 | 0 / 34 / 66 | 69 / 31 / 0 | 100 / 0 / 0 |
| follows fame (tied 0.6), 10% of topics wrong | 100 / 0 / 0 | 78 / 22 / 0 | 0 / 47 / 53 | 0 / 37 / 63 | 1 / 29 / 70 | 0 / 64 / 36 | 100 / 0 / 0 |
| searches only (tied 0.6), poor search counts (0.70 and 0.60) | 2 / 65 / 33 | 0 / 43 / 57 | 0 / 44 / 55 | 0 / 37 / 63 | 1 / 32 / 67 | 99 / 1 / 0 | 39 / 61 / 0 |

**False passes.** Where the thing tested plays no part and nothing else favors it, a test passes in 3% of worlds at most, with one exception: `H_Searched` passes in 5% (follows fame, survey poorer than thought (0.70)). That includes an AI that never names little-known brands and one that passes over regional names. With 10% of the topics wrong, an AI that follows searches alone passes `H_Adds` in 1%, and with 20% in 1%. Without the check by words, the reviewer found 25% and 70%.

**Passes for another reason.** `H_Adds` passes for an AI that follows sales (88%) or web chatter (85%) and never looks at fame. `H_Cheap` passes for one that follows only a press that favors dear brands (96%), in 5% for one that passes over fast food and dollar stores, in 18% if it also favors a few prestigious names, and in 14% for one that follows only searches when dear brands are searched more. `H_Old` passes in 36% for one that follows chatter, and in 65% and 100% for one that follows only the public's fame, if that leans to old brands a little or clearly more than the panel's. The wording of §7 follows from that.

**What it can and can't refute.** When searches are all that matters, `H_Adds` is FALSIFIED in 69% (tie 0.6) or 43% (tie 0.8), and `H_Closer` says searches in 90% or 30%. When fame is all that matters, `H_Closer` says known in 81% (tie 0.6) or 27% (tie 0.8). When both count equally, it can't tell, as it should. When price plays no part, `H_Cheap` is FALSIFIED in 12% to 68%. A small tilt against cheap brands is found in 38%, and a stronger one in 92%.

**More answers wouldn't help.** In the reviewer's own worlds, going from 3 to 50 runs a question left the share of "can't tell" where it was. The number of brands is the limit.

## §7 The registered text for each outcome

The scorer fills in the figures and prints these sentences (`texts_v0_79.py`). In the text, {f} stands for the correlation, its 95% interval and the number of brands, and {link} for the link between known and searched.

| Result | Text |
|---|---|
| Gate: GO | Being known and being searched for are different enough to tell apart ({link}). The AIs were asked. |
| Gate: STOP: SEARCH NUMBERS INCOMPLETE | The study stopped before any AI was asked. The search numbers couldn't be completed within the 260 requests and the last day that had been fixed. Nothing can be said about the questions. |
| Gate: STOP: TOO FEW BRANDS | The study stopped before any AI was asked. {both} brands had search numbers from both ways of asking (150 were needed). The two agreed well enough for {brands} brands in {questions} questions (130 in 12 were needed). |
| Gate: STOP: SEARCH NUMBERS NOT STEADY | The study stopped before any AI was asked. Two pulls of the same search numbers agreed too little with each other ({agreement}, where 0.80 was needed). |
| Gate: STOP: TOO CLOSE TO TELL APART | The study stopped before any AI was asked. For these brands, being known and being searched for are too close to tell apart ({link}; the upper end had to be under 0.90). The data can't say whether a survey would add anything to search counts. |
| `H_Adds` CONFIRMED | What people say they know tells us something about AI naming that Google searches don't. Of two brands searched for equally, AI named the better-known one more ({f}). This doesn't show that AI follows fame, or that making a brand famous raises it. An AI that follows sales or talk on the web would give the same result. |
| `H_Adds` FALSIFIED | Once Google searches are counted, a survey of how well people know a brand adds less than 0.30 ({f}). A smaller link may exist. |
| `H_Adds` UNDETERMINED | The study can't tell whether being known adds something to being searched for ({f}). |
| `H_Adds`, whole interval below 0: added | The link runs the other way: of two brands searched for equally, AI named the less known one more. |
| `H_Closer` KNOWN | Naming goes closer with what people say they know than with what they search for ({f}). |
| `H_Closer` SEARCHES | Naming goes closer with what people search for than with what they say they know ({f}). |
| `H_Closer` UNDETERMINED | The study can't tell which of the two goes closer with naming ({f}). |
| `H_Cheap` CONFIRMED | At the same familiarity, AI named the dearer brands more, in the eight kinds of business where price levels could be set ({f}). The study can't say why. It could be the kind of place (fast food, dollar stores), a few prestigious names that everybody cites, or more searches for dear brands. |
| `H_Cheap` FALSIFIED | At the same familiarity, a link of 0.30 or more with price is ruled out ({f}). A smaller one may exist. |
| `H_Cheap` UNDETERMINED | The study can't tell whether AI passes over cheap brands that are equally well known ({f}). |
| `H_Cheap`, whole interval below 0: added | The link runs the other way: at the same familiarity, AI named the cheaper brands more. |
| `H_Liked` CONFIRMED | At the same familiarity, AI named the better-liked brands more ({f}). That doesn't show that being liked causes it. |
| `H_Liked` FALSIFIED | At the same familiarity, being liked adds less than 0.20 ({f}). |
| `H_Liked` UNDETERMINED | Whether being liked adds anything to being known stays open ({f}). |
| `H_Liked`, whole interval below 0: added | The link runs the other way: at the same familiarity, AI named the less liked brands more. |
| `H_Old` CONFIRMED | At the same familiarity, AI named the older brands more ({f}). More has been written about old brands. The survey's raters were 32 and 41 years old on average, and older brands may be better known to the public than to them. Either could explain it alone. |
| `H_Old` FALSIFIED | At the same familiarity, age adds less than 0.20 ({f}). |
| `H_Old` UNDETERMINED | Whether age adds anything to being known stays open ({f}). |
| `H_Old`, whole interval below 0: added | The link runs the other way: at the same familiarity, AI named the younger brands more. |
| `H_Searched` CONFIRMED | Searches count too: at the same familiarity, AI named the more searched brands more ({f}). |
| `H_Searched` FALSIFIED | At the same familiarity, being searched for more adds less than 0.20 ({f}). |
| `H_Searched` UNDETERMINED | Whether searches add anything to being known stays open ({f}). |
| `H_Searched`, whole interval below 0: added | The link runs the other way: at the same familiarity, AI named the less searched brands more. |
| `H_Known` CONFIRMED | Better-known brands are named more ({f}). Others had found this with search counts. It is a check and no news. |
| `H_Known` FALSIFIED | The link between being known and being named is weak here ({f}). Others had found a link with search counts. |
| `H_Known` UNDETERMINED | The link between being known and being named can't be placed above or below 0.30 ({f}). |
| `H_Known`, whole interval below 0: added | The link runs the other way: better-known brands are named less. |
| `H_Cheap` passes, but not without every question: added | The main interval passes, but it rests on one question ((name)), so it doesn't count as confirmed. |
| `H_Adds` FALSIFIED and `H_Closer` SEARCHES: added | For these brands, search counts were the better guide, and a survey added less than 0.30 to them. |
| `H_Adds` UNDETERMINED and `H_Closer` SEARCHES: added | For these brands, search counts were the better guide. Whether a survey adds a little stays open. |
| `H_Adds` CONFIRMED and `H_Closer` SEARCHES: added | For these brands, search counts were the better guide, and a survey still added something. |
| `H_Adds` CONFIRMED and `H_Closer` UNDETERMINED: added | Both tell something. Neither can be called the better guide. |
| `H_Adds` CONFIRMED and `H_Closer` KNOWN: added | For these brands, the survey was the better guide. |
| Always | Three AIs, 17 questions, 612 answers, web search off, (month). The study has no sales figures and says nothing about sales. No single brand gets a verdict. |

**What may not be said, whatever the result:** that AI follows fame; that making a brand famous raises it; that AI dislikes cheap brands, or why it leaves them out; that liking or age causes naming; that search counts are enough or were the better guide, unless `H_Closer` says so; anything about sales; a verdict on a single brand.

## §8 Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance, at Samsung Electronics America, a wholly owned subsidiary of Samsung Electronics. This research is independent of that employment. Samsung Electronics America bought Harman International in March 2017, so the group sells headphones and car sound systems under Harman's brands as well as Samsung's own. Samsung Electronics also holds shares in companies that work with, or compete with, measured brands: Cheil Worldwide (advertising), Samsung SDI (batteries), Samsung SDS (business software) and Hotel Shilla (hotels and duty-free shops). The ties of the measured brands are listed below from public sources read on December 23 and 24, 2026. The list is not exhaustive, since supplier and agency relationships are not always public.

*This study.* No brand in the list belongs to the group, as far as the reading showed. Electronics, computers, phones, software, media, telecoms and cars were left out before any answer, because the group sells there or supplies the makers. Best Buy is out with them. Some of the 17 kinds are fields in which companies of the wider Samsung group work. Samsung Fire & Marine insures business risks in the United States, directly and through Canopius. Samsung C&T sells clothing under its own brands. Hotel Shilla runs hotels, and held 30% of a skincare company formed with L'Oréal from 2022 until January 2025. At least three money products in the US carry Samsung's name, one of them a cash account offered by SoFi Securities. Samsung isn't the bank in any of them. Home Depot, Lowe's and other stores in the list sell Samsung products.

*Marks.* The list was compared with the program's one table of ties (version 1.1, December 23, 2026). A brand is marked when a source names it: † for work by an agency of Cheil Worldwide's network, done at least in part while the agency belonged to the group, and ‡ for supply, sale or joint work. There is no age limit, so the kind of work and the years stand beside each mark in `prereg/inputs/ties_v0_79.csv`. 33 brands carry a mark, those with § included. All stay in, and every result is also given without them.

*Agency work (†).* Burger King, Burlington, Delta, Domino's, Dunkin', KFC, Kroger, M&T Bank, New Balance, Nike, Olive Garden, Pepsi, Pizza Hut, Popeyes, Ross Dress for Less, Sherwin-Williams and Starbucks. Most of it is regional or past: Pepsi (2015), Dunkin' (South Korea, 2012), Domino's (the UK, until 2017), KFC (the UK, until about 2022), Pizza Hut (the UK, until 2024), Burger King (South Korea, last in 2024), Starbucks (Europe, the Middle East and Africa, until about 2023), Popeyes (the US, until July 2026), New Balance (the UK in 2017, the Middle East in 2020 and 2021), Nike (its shops in the UK, 2021) and Delta (outside the Americas, from 2019, no end found). Listed as current: Burlington, Kroger, M&T Bank, Olive Garden (Canada), Ross Dress for Less and Sherwin-Williams.

*Supply, sale or joint work (‡).* American Airlines, Costco, Hilton, Home Depot, Kroger, Lowe's, Macy's, Marriott, McDonald's, Sam's Club, Target and Walmart. The marks of Home Depot, Lowe's and Sam's Club were added here, because they sell Samsung products and the table lacked them.

*Past employer (§).* The author worked for Johnson & Johnson Consumer Health and then Kenvue from 2018 to 2023. Aveeno, Johnson's, Lactaid, Listerine and Neutrogena belonged to them. Kimberly-Clark bought Kenvue on November 2, 2026.

*Named without a mark.* Some ties are with an owner, and the source doesn't name the brand: IHG (Holiday Inn), Hilton (Hampton Inn and DoubleTree), Marriott (Courtyard), L'Oréal (Maybelline) and Nestlé (Lean Cuisine and Stouffer's, from a source with no date). Work for Subway (2012) and Gatorade (2011) came before the agency joined the group. Stop & Shop is on lists without a date, and Coca-Cola in one encyclopedia. Chase linked its payment service with Samsung Pay in 2018. Some brands have an owner whose own name carries a mark: Food 4 Less (Kroger), Converse (Nike), and seven more of PepsiCo's beside Pepsi: Mountain Dew, Lay's, Cheetos, Doritos, Tostitos, Ruffles and Quaker. Gatorade is PepsiCo's too. Agency and supply work isn't always public, so there may be more ties.

**Ties with the makers of the models.** Samsung Electronics, the parent of the author's employer, is an investor in Anthropic, the developer of the Claude models (funding round announced on May 28, 2026). Anthropic's announcement names Samsung as a strategic infrastructure partner; the Korean press reports that Samsung Electronics took the stake and gives no amount. Claude Fable 5.2 gives a third of the answers here, and Claude was used to prepare the study. Alphabet, the owner of Google, whose Gemini 4 Carbon is measured here, is one of the five largest customers of Samsung Electronics. Samsung SDS, in which Samsung Electronics holds 22.6%, resells Claude and OpenAI's ChatGPT Enterprise and is a Google Cloud partner; OpenAI's GPT-6 Astra is measured here. All three makers are tied to the group in some way, so no model is flagged. The questions ask for companies and brands of 17 kinds, no maker of a model is among the answers that count, and every result is also given for each model alone. The sources are in `DEVIATIONS.md`, Entry 0. The list is not exhaustive.

Samsung Electronics had no role in the design, conduct, analysis, or reporting of this work.

**No early use.** No table, row or figure of this study is shown to a client, used in a paid diagnostic or quoted in a sales text before the study's paper and full table are public.

**Financial interests.** The author is employed by Samsung Electronics America. Third System, his research entity, began offering paid brand diagnostics based on the AIAS measure in December 2026. A confirmed `H_Adds` could help sell a survey beside a diagnostic, and a confirmed `H_Cheap` could help sell one to brands that compete on price. So the author gains if either is confirmed. If searches prove the better guide, a client needs no survey.

**Funding.** Self-funded. **Ethics.** No human subjects; the survey is published and only its averages are used. The study is no advice about any company or product.

**Use of AI tools.** Anthropic's Claude (Opus 5.6) proposed the design, wrote this text, the scripts and the tests, read the 244 names, set the price steps and read the pages behind them. Claude Fable 5.2, from the same vendor, gives a third of the answers. A separate session of Claude (Opus 5.6) that had written none of the kit reviewed it before the lock, and the session that wrote it made the changes (`DEVIATIONS.md`, Entry 1). The reviewer is the same model as the writer. No person has checked the code, the names or the sources.

## §9 Limits

1. The survey is of an online panel, in 2020 and 2024. The answers are from 2027.
2. Private and foreign brands (Wegmans, IKEA, Adidas) aren't in the survey. They count as other names, so the study can't say how known they are.
3. People search for a bank to log in and for a store to find its hours. Search counts measure use as well as interest.
4. No topic was looked at in Google before the lock. The check by words catches part of the wrong ones. Words have faults of their own: those with a second word find too few searches.
5. Price steps are coarse. 16 of the 82 aren't fully confirmed by a page, most of them in clothing. 13 of the 18 restaurants share step 1, and 9 of the 17 clothing brands step 2.
6. With 82 brands in eight questions, `H_Cheap` sees only a clear tilt, and it can't separate price from the kind of place.
7. Four wordings in US English, through an API, with search off.
8. For soft drinks, restaurants and personal care, the survey hardly separates the brands (§2.1).

## §10 Order of events

`LOCK_STEPS.md` has the commands. After the tag, nothing in `prereg/` or `scripts/` may change, and the scripts check that. Later changes are dated entries in `DEVIATIONS.md`.

1. Lock: tag, deposit, anchor file.
2. Search numbers over three days, then the gate, read once. Its file and its text are committed and deposited, whatever they say.
3. If it says GO: the free check of the models, then the 612 calls.
4. Codes are committed before scoring. The study is scored once.

**Stopping rule.** None on results. The gate can stop the study before any answer, and the cost limits can stop the calls.

**Change log.** r0, December 23, 2026: design, brand list, simulations. r1, December 24, 2026: the lock comes before the search numbers; one term a brand; joins and stop rules; marks from the program's table of ties; the reader's names; price steps and years checked; a registered text for each outcome; the row on regional names. r2, December 24, 2026, after a separate review and before any search number or answer: `H_Closer` is the second main test and `H_Cheap` is secondary; `H_Adds` and `H_Cheap` are FALSIFIED below 0.30 in place of 0.20; the third pull uses plain words, with a check; two more endings; a fault in the joins repaired; the texts on "enough", on old and on cheap brands changed. r3, the same day, after a second look: the gate counts only requests that came back whole; ten plain words changed; two rows in the gate's table; small changes of wording. No search number and no answer existed at any of these dates.

## §11 Sources

- Raffaelli, C., Bocchi, E., Estes, Z., & Adelman, J. S. (2024). BRAND: Brand recognition and attitude norms database. *Behavior Research Methods, 57*, 17. https://doi.org/10.3758/s13428-024-02525-x. Data: https://doi.org/10.5281/zenodo.15039646 (CC BY 4.0; averages computed by us).
- Wikipedia articles of the brands, read December 23, 2026 (dates of the versions in the table); Wikidata, read December 24, 2026.
- Monaco, G., Lenti, J., & Pierri, F. (2026). The popular get more popular: Auditing brand bias in generative search. arXiv:2611.07614.
- Malthouse, E., Lee, K.-Y., Yang, J., Pal, S., & Feng, X. (2026). Evaluating brand retrieval and ranking in large language model recommendations. arXiv:2609.16304.
