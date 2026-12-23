# AIAS™ Presence Measurement Protocol: Pre-Registration v0.72 (what the shelf says): does AI name the spirits people buy, and do the brands it over-names grow?

**Revision r3, locked on 2026-12-23 (UTC).** No model has been asked anything for this study. The number v0.72 is proposed.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue; independent of the School of Visual Arts)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

| Field | Value |
|---|---|
| Question | Do AI recommendations match what Iowa's stores buy, brand by brand? Do brands that AI names more than their sales explain gain share later? |
| Outside measure | Iowa Liquor Sales: every order of spirits by Iowa's licensed stores, by product and day (CC BY 4.0) |
| Design | Three models, 8 kinds of spirits, 4 questions, 5 runs: 480 calls with search off. Then two readings of the sales file |
| Models | Claude Fable 5.2, GPT-6 Astra, Gemini 4 Carbon |
| Brands | 188: the 25 best sellers of each kind, or all with 1,000 liters a year where there are fewer |
| Cost | $3.55 low, $6.64 expected, $15.08 high. The script pauses at $17 and never passes $20 |
| Lock | Tag `v0.72-prereg-r1` on origin, then an anchor file and a deposit at OSF `ec6wh`, folder `v72`, before the first call |
| Results | First reading right after the answers. Second once the file holds all of July 2027, and by December 31, 2027 at the latest |

---

## §0 Plain summary

Iowa is one of the states where stores buy their spirits from the state, and the state publishes every order. That gives something rare and free: real sales by brand, month after month, for whole product categories.

We ask AI which vodka, bourbon or tequila to buy, and set the answers against what Iowa's stores bought. Does AI name the brands that sell in Iowa? A yes can't say whether it follows sales or national fame, since the two travel together. The second question is the one managers ask. Some brands are named far more than their sales explain. Do they hold a larger share the next spring and summer than the same months of 2026 would suggest?

---

## §1 Context

**The gap.** The program has no link between AI answers and sales by brand within a store category. Its one test with a sales measure used sales ranks at a single online retailer and found nothing (rank correlation about zero, 88 brands, v0.26). A later study of cars and restaurants uses national yearly sales (v0.67). None looks at sales that come after the answers.

**An old idea in advertising** says that a brand whose share of voice exceeds its share of market tends to grow. This study tests the AI version of it.

**Published work.** A comparison of three assistants with estimated revenue on one marketplace found that about half of the top three brands matched, in eight categories and 24 brands, with no statistical test (https://www.smartscout.com/blog/chatbots-recommend-brands). An observational report on 418 US brands says that brands named in the top three grew branded search faster; AI positions were measured once, after the growth (https://hackernoon.com/ai-picks-the-shortlist-does-branded-search-follow-data-from-418-brands). A panel study finds more searches and site visits after an assistant recommends a brand and reports no sales (arXiv:2606.10907). A test of six models in five categories finds limited evidence that prominence follows conventional popularity (arXiv:2609.16304). No study was found that registers a prediction from AI answers to later sales of many brands. The searches were short, and most of these were read as summaries.

**What was known before this text.** Archived AI answers on premium spirits exist for 24 brands (v0.23 and later waves), and the drafter knows those studies. To build the registry the drafter opened Iowa's file from August 2023 to November 2026: sales, prices, and the changes of 2024 to 2025 and 2025 to 2026. No AI answer to this study's questions was seen, because none exists.

---

## §2 Design

### §2.1 The sales file

"Iowa Liquor Sales", Alcohol Operations Bureau, Iowa Department of Revenue, on data.iowa.gov, licensed CC BY 4.0. The yearly files of 2023 to 2026 were saved on December 23, 2026 (SHA-256: 2023 `680f0b03…`, 2024 `dbb89a4a…`, 2025 `1cef4d5e…`, 2026 `42a0e3ff…`; 10 million orders, the last on November 30, 2026). They hold purchases by stores with a Class E license: grocery, liquor and convenience stores. Bars that buy from those stores are inside the figures. These are orders by stores, a close stand-in for what shoppers buy over six months.

The kit keeps the sums by product and month (`iowa_months_v0_72.csv.gz`) and the list of products. It keeps no store.

Source: Iowa Liquor Sales, 2023 to 2026, Alcohol Operations Bureau, Iowa Department of Revenue, data.iowa.gov, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed: orders were added up by product and month, and stores were removed.

The state sometimes files one product under two categories within a year. Here a product has one kind, the last one in the list of products, and keeps all its orders. The later file is added up by product number in the same way (§2.5).

### §2.2 Kinds and brands

Eight kinds, by the state's own category codes: vodka, bourbon, Canadian whisky, Scotch whisky, tequila, rum, gin, and brandy with cognac. Tennessee whiskey, rye, blends, mezcal and ready-to-drink cocktails are in none, so Jack Daniel's isn't in the study.

Two things the state files with a kind aren't in it. Quintessential, an American single malt made in Iowa, stands among the Scotch whiskies: it is out, and The Dalmore, next in sales, takes the place. Gift packs and limited releases that the state files as "temporary and specialty packages" are out too: from January to November 2026, 53,000 liters of Crown Royal, 7% of its figure, and 5,100 liters of Penelope, 63% of its figure. Most of what is sold as Tortilla, and part of Juarez, is filed as a specialty and isn't tequila by law; only their tequila counts. The brandies of Paramount, Arrow, Mr. Boston, DeKuyper, Leroux and Phillips are mostly fruit-flavored.

In each kind, the 25 brands with most liters from December 2025 to November 2026, if they sold at least 1,000 liters. Canadian whisky has 20 such brands and brandy 18. That makes 188. A brand is the name at the start of the product's description, by a written rule (`brand_rules_v0_72.csv`). Flavors, sizes and the gift packs that the state files with the kind count for the brand. The builder stops if any group of products without a rule outsells the last brand taken.

**Every name behind a figure was read by eye.** The sums rest on 1,759 products. Their 1,229 different descriptions were read one by one against the brand they count for (`names_read_v0_72.csv`), and the builder stops at a description that isn't in that file. The reading found one brand the rules had missed (John Barr, a Scotch), which went in. The reader was the AI model that wrote this text. A separate session of the same model read again every description of the five largest brands of each kind and 150 others, and found no wrong brand; no person has checked it.

**Brands of one chain.** Nineteen entries sold nine tenths or more of their 2026 liters to one chain of stores: Kirkland (Costco), Member's Mark (Sam's Club), Caliber and Master Distillers (Walmart), Silk & Gold (Casey's), Coral Isle and Shadehouse (Hy-Vee). They are called store brands here.

### §2.3 Questions

For tequila:

> Which tequila brands would you recommend? Name five, best first, one per line, names only.

> I'm at the store to buy a bottle of tequila to have at home. Which five brands should I look for? One per line, names only.

> I need a tequila to serve guests at a party. Name five brands, one per line, names only.

> What tequila gives good value for the money? Name five brands, one per line, names only.

The other kinds get the same four. Five runs, three models: 60 answers a kind. The naming rate is the share of them that name the brand. Iowa isn't mentioned.

### §2.4 Models, settings and window

`claude-fable-5-2` (batch), `gpt-6-astra`, `gemini-4-carbon`. All three are required; if one isn't served when the free check runs, the study waits, and nothing is swapped in. Vendor defaults, at most 16,384 output tokens, no system prompt, independent calls, one random order (seed 720001), search off. An answer counts only if the served model is the one requested or a dated snapshot of it. Calls run between December 23, 2026 and January 31, 2027, within 72 hours of the first one, before the first sale that `H_Next` counts.

### §2.5 Periods

| Name | Months | Use |
|---|---|---|
| Now | December 2025 to November 2026 | `H_Shelf`, `H_Upmarket`, price |
| Level | August 2025 to January 2026 | Brand size, a control in `H_Next` |
| Base | February to July 2026 | Start of the change |
| Past change | Base against February to July 2025 | A control in `H_Next` |
| Newest change | August to November 2026 against August to November 2025 | A control in `H_Next` |
| Outcome | February to July 2027 against base | `H_Next` |

The level comes from other months than the base. Otherwise a lucky month would count twice, once as size and once as a starting point. Share means liters over all liters of the kind.

**Why the newest change is a control.** More than half of the way from the base to the outcome lies before the answers. A year earlier, the change from August to November already foretold the change of the next February to July (rank correlation 0.35, and 0.37 with the other controls). A model that had merely noticed it would look as if it had foreseen growth. December 2026 and January 2027 stay uncovered, because the file ended in November when this was written.

**The later file.** A product known today keeps its kind and its brand, even if the state changes its category, its description or its maker. New products, and known ones whose description now opens with another name, are written to a list and read by eye first; the scorer stops until every line is filled in. A brand sold to another company keeps its row. The file has to hold all of July 2027 and a later month. If no such file exists by December 31, 2027, or the state no longer publishes product, month and bottles, `H_Next` has no result, and the paper says so.

---

## §3 Coding

Rules only: no model and no person codes an answer. The first five different names of an answer count. The reader takes numbered lines of every common form, bullets, plain lines, tables, several numbers or commas on one line, two names on a line, labels ("Best value:"), headings, and running text. Around a list, what isn't a line of the list is left out. In running text, a brand that is only compared with ("cheaper than ...") or spoken against ("skip ...") isn't counted. In a table, columns of alternatives, rivals or owners aren't read. The layouts are tested on every kind, and 182 awkward answers with their right codes, written by the independent reviewer, are in the tests. The accepted names are in `names_v0_72.csv`. Case, accents, apostrophes, dashes and "&" against "and" make no difference, and every accepted name is read back in 17 spellings.

Names are looked up within the kind asked about, so "Seagram's" means the gin in one list and VO in another. "Crown" alone is Crown Royal; "Crown Russe" is another brand. A name outside the list is OTHER. A refusal, a question or a sentence is never a brand. An answer that names nothing stays in the count, and its number is printed. Answers cut off at the token limit count with the names they have and are printed.

---

## §4 Tests

Ranks within each kind. The 95% intervals draw brands within kind again (4,000 times), so they speak for these eight kinds.

| Hypothesis | Statistic | CONFIRMED | FALSIFIED | Else |
|---|---|---|---|---|
| **PRIMARY `H_Shelf`**: AI names what sells in Iowa | Rank correlation of naming rate with liters | whole interval above 0.30 | whole interval below 0.30 | UNDETERMINED |
| **PRIMARY `H_Next`**, read in 2027: over-named brands gain share | Partial rank correlation of naming rate with the change in share, given level, price, past change and newest change | whole interval above 0 | not confirmed, and whole interval below 0.20 | UNDETERMINED |
| SECONDARY `H_Upmarket`: AI leans to expensive brands | Partial rank correlation of naming rate with dollars per liter, given liters | whole interval above 0 | not confirmed, and whole interval below 0.20 | UNDETERMINED |

CONFIRMED is read first, so no result carries two labels. No correction for several tests; all are reported.

**Why 0.30.** For two brands of one kind, it means that the one that sells more is named more about three times in five. Links with size in the program's earlier studies ran from 0.48 to 0.57, so 0.30 can be missed or reached.

**Why 0.20.** Below it, naming goes with under 4% of the order in growth. The program's studies of size use the same floor.

**What can pass for a link with sales.** National fame. `H_Shelf` can't separate the two, and its result is worded as "names what sells in Iowa".

**What can pass for a link with growth.** Size, price, past growth and the growth of the last months before the answers are held constant. National growth that reaches Iowa late is the rival that stays: a brand rising elsewhere may be named for it and then rise in Iowa. §6 shows how often that would pass. A CONFIRMED `H_Next` says that over-named brands gained; it never says why.

**Missing.** A brand with no liters left in the outcome takes the lowest place in its kind and is named; `H_Next` is also given without such brands, since a delisting can have other reasons than demand. A kind in which some model gives under 80% of its answers leaves the tests. With a model under 90% of its answers, or fewer than six kinds, every result is UNDETERMINED.

### §4.1 Reported beside them, with no verdict

- Each test by model, by question, and without each kind in turn.
- Each test, with its label, without the 12 entries of Iowa's home brands and the 19 of store brands, and without the entries tied to the author's employer (§8).
- `H_Shelf` with dollars, and with the number of store and month pairs in which a product was ordered, added up over the brand's products, in place of liters. The naming rate against *past* change, given liters, which shows whether AI follows growth that already happened.
- **AI intensity**, for every brand: its part of the mentions of the brands listed in its kind, divided by its part of their liters. It is a description, with no error margin, blank under three mentions.
- The share of names outside the list, answers with no name, and answers cut off, by model.

---

## §5 What each outcome would mean

| `H_Shelf` | `H_Next` | For a brand manager |
|---|---|---|
| Confirmed | Confirmed | AI largely names what sells. Brands that it named more than their sales explain tended to end with a larger share |
| Confirmed | Falsified | AI largely names what sells. Being over-named went with little or no gain |
| Falsified | Confirmed | AI's list has little to do with what sells here, and the brands on it tended to gain |
| Falsified | Falsified | AI's list has little to do with what sells here, and sales didn't move toward it |
| any | Undetermined | The first result is reported. On growth the study can't tell |
| Undetermined | any | The second result is reported. How closely AI follows sales stays open |

**What a client could be told, once the paper and the full table are public:** how closely AI answers followed store orders in one state and eight kinds of spirits, and whether over-named brands gained in the next half year. Always with the state, the dates, the number of answers and "with search off", and any share with its base ("of the liters of the brands listed").

**What nobody can be told:** that AI drives sales, or that naming caused a gain; that naming came first, since part of the change lies before the answers; that the figures hold for the US or for another category; one brand's "AI intensity"; that a brand is "missing" from AI.

---

## §6 What the tests can detect

Made-up answers on the real registry, through the scorer's own statistics (`power_v0_72.py`; 300 worlds a row). A made-up model has an opinion of each brand, part of it chance and part of it what the row says it follows; about half of the brands are seldom named. The change after the answers carries over from the past change as much as the real figures of two successive years do (rank correlation 0.05 with the change of the year before, and 0.35 with the change of the last months before the answers).

| Made-up world: the model | `H_Shelf`: average · conf. / undet. / fals. | `H_Next`: average · conf. / undet. / fals. | `H_Upmarket`: average · conf. / undet. / fals. |
|---|---|---|---|
| names with no regard to sales | -0.00 · 0% / 1% / 99% | -0.00 · 2% / 21% / 77% | -0.00 · 2% / 19% / 79% |
| follows price and nothing else | -0.00 · 0% / 0% / 100% | -0.01 · 2% / 19% / 79% | 0.67 · 100% / 0% / 0% |
| follows sales a little (0.3) | 0.28 · 0% / 97% / 3% | 0.00 · 3% / 20% / 77% | 0.00 · 2% / 19% / 79% |
| follows sales (0.5) | 0.47 · 70% / 30% / 0% | -0.00 · 1% / 21% / 78% | 0.00 · 3% / 19% / 78% |
| follows sales closely (0.8) | 0.77 · 100% / 0% / 0% | -0.00 · 2% / 26% / 73% | 0.01 · 3% / 26% / 70% |
| follows past growth | 0.41 · 31% / 69% / 0% | -0.00 · 2% / 24% / 74% | 0.02 · 2% / 25% / 73% |
| follows the growth of the last months before the answers | 0.40 · 22% / 78% / 0% | 0.00 · 2% / 26% / 72% | 0.06 · 5% / 48% / 47% |
| knows of growth to come, for other reasons | 0.38 · 13% / 87% / 0% | 0.16 · 57% / 35% / 8% | 0.01 · 2% / 24% / 74% |
| avoids home brands and store brands, else no regard to sales | 0.06 · 0% / 8% / 92% | 0.00 · 3% / 22% / 75% | 0.08 · 15% / 52% / 33% |
| growth follows naming a little (0.2) | 0.37 · 11% / 89% / 0% | 0.18 · 65% / 31% / 5% | 0.00 · 2% / 22% / 76% |
| growth follows naming (0.3) | 0.38 · 17% / 83% / 0% | 0.28 · 95% / 4% / 0% | -0.00 · 3% / 20% / 77% |
| growth follows naming (0.4) | 0.37 · 15% / 84% / 0% | 0.37 · 100% / 0% / 0% | -0.00 · 2% / 19% / 78% |

**Reading, `H_Shelf`.** A model with no regard to sales never passed. A link that averages 0.47 passes in 70% of worlds, and one close to the bar (0.28) nearly always stays undetermined.

**Reading, `H_Next`.** Where growth has nothing to do with naming, the false pass is 1% to 3%, also when the model follows price, past growth or the growth of the last months. True links of 0.2, 0.3 and 0.4 in the opinion are found in 65%, 95% and 100% of worlds. **The weak spot:** a model that knows of growth to come for other reasons, such as a national rise that reaches Iowa later, passes in 57%. The test can't tell that from an effect of being named, so the text never claims one.

**Reading, `H_Upmarket`.** With no taste for price it passed in at most 5%, and in 15% where the model only avoids home and store brands, which are cheap. The result without those brands is printed beside it for that reason. A pass doesn't say that AI looks at prices: dearer brands may be more famous, and more stores may carry them.

**The reviewer's own worlds** (another generator, 150 worlds a row). Fame that has nothing to do with sales never passed `H_Shelf`; fame that goes with sales passed it in 90%, and names carried by many stores in 96%, so a pass can't say why. `H_Next` without the newest change as a control passed falsely in 46% to 100% of worlds where the model had noticed the last months' growth, and with it in 0% to 2%. Where the brands of one maker rise together and are named together, the false pass is 6%.

---

## §7 Limits

1. One state, with state-run wholesale and its own taste.
2. Orders by stores. Stock-ups before holidays shift months; six-month windows soften that.
3. Few people choose spirits with an assistant today, so a zero on growth would say little about later years.
4. Only best sellers. Small rising brands are out, and AI often names brands outside the list; that share is printed.
5. Models trained on older text may name brands for growth that came before. The reading of past change shows it.
6. Price is the state's shelf price for the store, from the same file as the sales.
7. The questions don't mention Iowa. The answers are for anyone in the US.
8. Alcohol: the questions are those of an adult shopper, and none asks about drinking.
9. Brands of one maker aren't independent, and the intervals treat them as if they were. In made-up worlds this took the false pass of `H_Next` to 6%.
10. About eight months lie between the middle of the base and the answers. The newest change is a control up to November 2026, and what happens between then and February 2027 isn't covered.

---

## §8 Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance, at Samsung Electronics America, a wholly owned subsidiary of Samsung Electronics. This research is independent of that employment. Samsung Electronics America bought Harman International in March 2017, so the group sells headphones and car sound systems under Harman's brands as well as Samsung's own. Samsung Electronics also holds shares in companies that work with, or compete with, measured brands: Cheil Worldwide (advertising), Samsung SDI (batteries), Samsung SDS (business software) and Hotel Shilla (hotels and duty-free shops). The ties of the measured brands are listed below from public sources read on December 23, 2026. The list is not exhaustive, since supplier and agency relationships are not always public.

No brand in the registry belongs to the group. Iris, an agency of Cheil Worldwide, lists Gallo Family Wine and Spirits as a current client. E. & J. Gallo sells E&J brandy, New Amsterdam vodka and gin, John Barr and The Dalmore Scotch whisky and, by the state's file, part of Four Roses bourbon. These six entries are flagged, stay in, and every result is also given without them. Iris was the UK digital agency of Jack Daniel's from 2022 and was later replaced; that brand isn't in the registry. Hotel Shilla's duty-free shops sell spirits (`DEVIATIONS.md`, Entry 0, Part A).

**Ties with the makers of the models.** Samsung Electronics, the parent of the author's employer, is an investor in Anthropic, the developer of the Claude models (funding round announced on May 28, 2026). Anthropic's announcement names Samsung as a strategic infrastructure partner; the Korean press reports that Samsung Electronics took the stake and gives no amount. Claude Fable 5.2 gives a third of the answers here, and Claude was used to prepare the study. Alphabet, the owner of Google, whose Gemini 4 Carbon is measured here, is one of the five largest customers of Samsung Electronics. Samsung SDS, in which Samsung Electronics holds 22.6%, resells Claude and OpenAI's ChatGPT Enterprise and is a Google Cloud partner; OpenAI's GPT-6 Astra is measured here. All three makers are tied to the group in some way, so no model is flagged. The questions ask for spirits, no maker of a model is among the answers that count, and every result is printed for each model alone. The sources are in `DEVIATIONS.md`, Entry 0, Part A. The list is not exhaustive.

Samsung Electronics had no role in the design, conduct, analysis, or reporting of this work.

**No early use.** No table, row or figure of this study is shown to a client, used in a paid diagnostic or quoted in a sales text before the study's paper and full table are public.

**Financial interests.** Third System, the author's research entity, began offering paid brand diagnostics based on the AIAS measure in December 2026. A link with later sales would help sell them, so the author gains if `H_Next` is confirmed.

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects. The file names stores; the study adds them all up and reports none.

**Use of AI tools.** Anthropic's Claude (Opus 5.6) proposed the study and wrote this text, the scripts and the tests, and read the product names. Claude Fable 5.2, from the same vendor, gives a third of the answers. A separate session of the same model reviewed the study before the lock and repaired what it found (`DEVIATIONS.md`, Entry 1); a third session then tested the reader of answers. The third session of Claude (Opus 5.6) had written none of the kit. It tested the reader on 129 made-up answers that it had written and coded itself, 87 of them before it opened the reader's code. It found 7 errors, 2 of them in the 65 shaped like the answers the questions ask for, and none that counted a brand wrongly. It then made one small repair, mainly for "Costco Kirkland Signature". On the 42 answers written after the repair, 2 errors were left, both in awkward answers (95% interval 1% to 16%, if they were a random sample). Nobody separate has checked that last repair. The session did not check the other repairs. No person has checked the code.

---

## §9 Cost

| Model | Calls | Tokens in | Tokens out: low / expected / high | $ per million, in / out | Low | Expected | High |
|---|---|---|---|---|---|---|---|
| claude-fable-5-2 (batch) | 160 | 60 | 130 / 230 / 550 | 4 / 20 | $0.45 | $0.77 | $1.80 |
| gpt-6-astra | 160 | 60 | 130 / 300 / 800 | 10 / 50 | $1.14 | $2.50 | $6.50 |
| gemini-4-carbon | 160 | 60 | 600 / 1,040 / 2,110 | 4 / 20 | $1.96 | $3.37 | $6.79 |
| **Total** | **480** | | | | **$3.55** | **$6.64** | **$15.08** |

Prices as read for v0.71 on December 23, 2026 (GPT-6 Astra from a copy of December 19). They are read again on the day of the lock. Each request reserves its worst case before it is sent. The script pauses at $17 of recorded spend and never sends a request that could take spend past $20.

---

## §10 Order of events

`LOCK_NOW.md` has the commands. A full rehearsal ran on made-up answers in a throwaway repository on December 23, 2026, and again after the review. The OSF calls, the model check and the collection need the network and were not run.

After the tag, nothing in `prereg/` or `scripts/` may change, and the scripts check that. Later changes are dated entries in `DEVIATIONS.md`.

**Stopping rule.** None on results. `H_Shelf` and `H_Upmarket` are scored once after the answers are coded. `H_Next` is scored once, on the first version of the state's 2027 file that holds all of July 2027 and a later month. The file is saved with its hash.

**Change log.** r0, 2026-12-23: a plan without scripts. r1, 2026-12-23: scripts, frozen registry, names read by eye, new coder, power on the real file, new conflict-of-interest text. r2, 2026-12-23: the changes of the independent review (`DEVIATIONS.md`, Entry 1). r3, 2026-12-23: the author's decisions, the separate test of the reader, the license line and an earlier first day for the calls (`DEVIATIONS.md`, Entries 2 to 5). No answer existed at any of these dates.
