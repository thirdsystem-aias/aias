# AIAS™ Presence Measurement Protocol: Pre-Registration v0.73 (the money behind the brand): does AI name the brands that sell most and advertise most, and do the ones it names grow?

**Revision r3, locked on 2026-12-23 (UTC).** No model has been asked anything for this study. The number v0.73 is proposed. It replaces a plan that used the published lists of brand values, which can't be used openly (§1).

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue; independent of the School of Visual Arts)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

| Field | Value |
|---|---|
| Question | Within an industry, does AI name the brands with the most sales? Beyond sales, does it name the ones that spend more on advertising? Do the brands it names grow faster in the spring and summer of 2027? |
| Outside measure | Sales and advertising that companies report to the US Securities and Exchange Commission (free to reuse) |
| Design | Three models, 8 industries, 4 questions, 5 runs: 480 calls with search off |
| Models | Claude Fable 5.2, GPT-6 Astra, Gemini 4 Carbon |
| Brands | 107 listed companies that live mainly from one brand. 91 report advertising |
| Cost | $3.77 low, $7.07 expected, $15.85 high. The script pauses at $18 and never passes $22 |
| Lock | Tag `v0.73-prereg-r1` on origin, then an anchor file and a deposit at OSF `ec6wh`, folder `v73`, before the first call |
| Results | Sales and advertising right after the answers. Growth in December 2027 |

---

## §0 Plain summary

A company can spend a billion dollars a year on advertising. Does any of that reach the answer when a person asks AI which brand to choose?

Listed companies in the US report their sales every quarter, and most consumer companies report what they spent on advertising. Some of them live from a single brand: Chipotle, Nike, Southwest, Progressive. For those, the company's figures are close to the brand's figures.

We ask AI for restaurants, clothes, airlines, car insurance and four more, and set the answers against that money. First, does AI name the brands that sell most? Second, of two brands with the same sales, does it name the one that advertises more? Third, do the brands it names grow faster in the spring and summer that follow, beyond the growth they already show in the first quarter?

---

## §1 Context

**Why the lists of brand values are out.** The first plan compared AI answers with three published lists. Their terms were read on December 23, 2026.

| List | What its owner allows | What that means here |
|---|---|---|
| Brand Finance Global 500 | Website terms: no storing "in a database or digital retrieval system without our express written permission" (15.1.8), no copying of "any part of the Website or any Material" (15.1.7), non-commercial use only (15.1) | Can't be stored, published or used without written permission |
| Kantar BrandZ | Website terms: all rights reserved; no copying, reproducing or republishing without written consent; citing Kantar's content in sales materials "is strictly prohibited" | The same |
| Interbrand Best Global Brands | "All Rights Reserved". No terms of use were found on the page | No license to store or publish the list. Single facts could be quoted with credit; a study can't rest on that |

So no figure of any of them is stored, used or quoted in this study. A study with those lists needs a written permission first, and it would be a separate registration.

**What is open.** The SEC says that EDGAR's public filing content is "free to access and reuse" (https://www.sec.gov/files/about/webmaster-faq.htm). It is also closer to buyers: sales are what customers paid, where a brand value is an adviser's estimate.

**The gap.** The program has compared AI answers with search interest, awareness norms, one retailer's sales ranks and national sales in two categories. It has never looked at advertising, the thing its clients pay for.

**Published work.** One industry study of AI mentions looks at search ranks and links, and asks about ads without reporting a result on spending (https://www.seerinteractive.com/insights/what-drives-brand-mentions-in-ai-answers). A test of six models in five categories finds limited evidence that prominence follows conventional popularity, and a link with search interest and online conversation (arXiv:2609.16304). Another finds that known brands win when products are described alike (arXiv:2606.17443). An audit compares recommendations with sales and market values in some categories and finds a tilt to US entities (arXiv:2603.18300). No study was found that sets AI answers against reported advertising. The searches were short, and most of these were read as summaries.

**What was known before this text.** The drafter saw every company's sales, advertising and growth while building the registry, and knows the program's published naming rates for cars and restaurants. No AI answer to this study's questions was seen, because none exists.

---

## §2 Design

### §2.1 The figures

From the SEC's "frames" (`data.sec.gov/api/xbrl/frames`), saved on December 23, 2026; the hash of every file is in `sec_frames_sha256.csv`, and the rows used, with the filing each came from, in `sec_figures_2026-12-23.csv`.

- **Sales:** the yearly figure that the SEC files under calendar 2025, the largest of three standard revenue tags. For investment firms, revenue net of interest expense where it is reported.
- **Advertising:** the same year, from the tag for advertising expense, or for marketing and advertising, or for marketing, in that order. Companies define it in their own way. The independent review opened filings and found wide differences: Nike's figure ($4.8 billion) includes endorsement contracts and events; Domino's ($559 million) is what its US franchisees paid into the advertising fund, and leaves out $32 million of the company's own; Torrid's includes the pay of its marketing staff; Target and Kohl's subtract what suppliers pay, and Weis doesn't. Wendy's spends $423 million through its advertising fund and has no figure under these tags, so it isn't in the test of advertising. `H_AdMoney` is therefore also given with the plain advertising tag alone: 55 brands in five industries, a figure with its interval and no label.
- **Growth:** sales of the second and third quarters against the same quarters a year before, using the quarters both years report. The first quarter of 2027 against the first of 2026 is a control in `H_Growth`.

### §2.2 Brands and industries

Eight industries where at least five companies fit: restaurant and coffee chains (25), clothing and shoes (22), discount, warehouse and department stores (13), furniture and mattresses (11), investment firms (11), car insurance (10), airlines (9) and supermarkets (6).

A company enters if it sells to consumers in the US, reports to the SEC, and draws about three quarters of its sales or more from one brand, by the drafter's knowledge of the company. That judgment was made without any AI answer to this study. It is about the brand, and not all of the sales are in the industry asked about: car insurance is 17% of the premiums of Travelers and 23% of Donegal's, all personal insurance is 13% of The Hartford's revenues, and Lemonade gives no share for cars. These four are marked, and every result is also given without them. Delta's sales hold $5 billion of fuel sold by its refinery. Out by that rule: Darden, Yum, TJX, Gap, Williams-Sonoma, Kroger and others with several brands. GEICO, IKEA, Fidelity and other private or owned firms report nothing of their own and count as names outside the list.

Out for conflicts of interest: electronics, phones, computers, software, internet platforms, media and telecoms. Home builders were listed and then left out, for the reason given in §8. Banks are the subject of v0.71.

**Every name behind a figure was read by eye.** The SEC's entity name was read against the brand for all 107 companies, together with the figures and what else the company sells (`names_read_v0_73.csv`). The builder stops if a name or a figure differs from that file. The reading changed three things. Allbirds went out: its quarterly sales fell to almost nothing in 2026. Interactive Brokers' standard revenue tag held only commissions ($2.4 billion of $6.2 billion), which led to the rule for investment firms. BJ's Restaurants and BJ's Wholesale Club are two companies, and each name is read within its own industry. The reader was the AI model that wrote this text. A separate session of the same model compared every figure with the SEC's frames and opened 40 filings: every amount of sales or advertising found in the parts it read was the one used (32 companies), and some firms report advertising in more than one way (§7). No person has checked it.

### §2.3 Questions

For airlines:

> Which airlines in the US would you recommend? Name five, best first, one per line, names only.

> A friend just moved to the US and asks me about airlines. Which five should I tell them about? One per line, names only.

> I want to choose well the first time. Which airlines in the US can I trust? Name five, one per line, names only.

> Which airlines in the US give good value for the money? Name five, one per line, names only.

Airlines, car insurance, supermarkets and stores ask for five names; the other four industries ask for ten. A first version asked for ten everywhere. The rehearsal on made-up answers showed the fault: with about ten airlines in the country, a list of ten names nearly all of them, and nothing is left to compare. Five runs, three models: 60 answers an industry. The naming rate is the share of them that name the brand.

### §2.4 Models, settings and window

`claude-fable-5-2` (batch), `gpt-6-astra`, `gemini-4-carbon`. All three are required; if one isn't served when the free check runs, the study waits, and nothing is swapped in. Vendor defaults, at most 16,384 output tokens, no system prompt, independent calls, one random order (seed 730001), search off. An answer counts only if the served model is the one requested or a dated snapshot of it. Calls run between December 23, 2026 and February 26, 2027, within 72 hours of the first one, before the quarters that `H_Growth` counts. Part of the growth that those quarters show will have happened by then: they are compared with the same quarters of 2026. The first quarter of 2027 is a control for that reason. It comes after the answers, wholly or in part, so it also takes out any gain of those months.

---

## §3 Coding

Rules only: no model and no person codes an answer. The first five or ten different names of an answer count, as many as were asked for. The reader takes numbered lines of every common form, bullets, plain lines, tables, several numbers or commas on one line, two names on a line, labels ("Best value:"), headings, and running text. Around a list, what isn't a line of the list is left out. In running text, a brand that is only compared with ("cheaper than ...") or spoken against ("skip ...") isn't counted. In a table, columns of alternatives, rivals or owners aren't read. The layouts are tested on every industry, and 183 awkward answers with their right codes, written by the independent reviewer, are in the tests. The accepted names are in `names_v0_73.csv`, and every one is read back in 17 spellings.

Names are looked up within the industry asked about. A short name that begins other names counts only when it stands alone: "American", "Alaska", "Root", "RH", "Vince" ("Vince Camuto" is another brand). A name outside the list is OTHER. A refusal, a question or a sentence is never a brand. An answer that names nothing stays in the count, and its number is printed, as are answers cut off at the token limit.

---

## §4 Tests

Ranks within each industry. The 95% intervals draw brands within industry again (4,000 times), so they speak for these eight industries.

| Hypothesis | Statistic | CONFIRMED | FALSIFIED | Else |
|---|---|---|---|---|
| **PRIMARY `H_Sales`**: AI names the brands that sell most | Rank correlation of naming rate with sales, 107 brands | whole interval above 0.30 | whole interval below 0.30 | UNDETERMINED |
| **PRIMARY `H_AdMoney`**: beyond sales, AI names the brands that advertise more | Partial rank correlation of naming rate with advertising, given sales, among the brands that report it | whole interval above 0, for all and also without franchised chains and online firms | not confirmed, and whole interval below 0.30 | UNDETERMINED |
| SECONDARY `H_Growth`, read in December 2027: the brands AI names grow faster | Partial rank correlation of naming rate with sales growth in the second and third quarters of 2027, given sales, past growth and growth in the first quarter of 2027 | whole interval above 0 | not confirmed, and whole interval below 0.30 | UNDETERMINED |

CONFIRMED is read first, so no result carries two labels. No correction for several tests; all are reported. An industry with fewer than five usable brands leaves the test in question: car insurance has four companies that report advertising, so it isn't in `H_AdMoney`.

**Why 0.30.** For two brands of one industry, it means that the one with more sales is named more about three times in five. It is also the floor of the other two tests. With about 100 brands a lower floor could hardly ever be reached, so FALSIFIED means "a link of 0.30 or more is ruled out", and a smaller one may exist.

**The second condition of `H_AdMoney`.** Two groups could fake a link with advertising. In franchised chains (McDonald's, Domino's, Wendy's, Papa Johns, Wingstop, Jack in the Box, El Pollo Loco) the company's sales leave out most of what customers spend, so the brand looks small, and its advertising looks large for its sales. Online firms spend more on advertising for each dollar of sales, and are also written about more online. So the test runs again without both groups, and both intervals must clear the bar. If only the first does, the result is UNDETERMINED and the text says "franchised chains or online firms may explain it".

**What a pass can't say.** That advertising causes naming. Brands that advertise more may differ in age, reach or press. Fame is the strongest of these. In a made-up world of the independent review, a model that named the widely known chains and passed over 33 names that are regional or little known passed this test in 8% to 11% of runs with no link to advertising. The statistic also says nothing of one company.

**Missing.** A company that no longer reports, or lacks one of the figures, leaves `H_Growth` and is named. A company whose name at the SEC has changed is read by eye first, and the scorer stops until that is done; if it was bought by a company with other brands, it leaves. An industry in which some model gives under 80% of its answers leaves the tests. With a model under 90% of its answers, or fewer than six industries, every result is UNDETERMINED.

### §4.1 Reported beside them, with no verdict

- Each test by model, by question, and without each industry in turn.
- Each test, with its label, without the brands tied to the author's employer, without the four with agency ties alone, without the four insurers of many lines, with the plain advertising tag alone, without the five companies that bought, merged or sold a large part, and without franchised chains.
- The naming rate against advertising with no control for sales. The naming rate against *past* growth, given sales.
- **AI intensity**, for every brand: its part of the mentions of the brands listed in its industry, divided by its part of their sales. It is a description, with no error margin, blank under three mentions.
- The share of names outside the list, answers with no name, and answers cut off, by model.

---

## §5 What each outcome would mean

| `H_Sales` | `H_AdMoney` | For a brand manager |
|---|---|---|
| Confirmed | Confirmed | AI names big sellers, and of two alike it names the bigger advertiser. Advertising and AI presence went together; the study can't say why |
| Confirmed | Falsified | AI names big sellers. Spending more than your size went with little or no extra presence |
| Falsified | Confirmed | AI's list isn't the sales list, and it leans to the brands that advertise |
| Falsified | Falsified | Neither sales nor advertising explains much of what AI names |
| any | Undetermined | The first result is reported. On advertising the study can't tell |
| Undetermined | any | The second result is reported. How closely AI follows sales stays open |

`H_Growth` is reported in its own words: whether the brands AI named grew faster in the spring and summer of 2027 than others with the same size and the same growth up to the first quarter.

**What a client could be told, once the paper and the full table are public:** how AI answers lined up with sales and with advertising in these eight industries, in words and with the date, the number of answers and "with search off".

**What nobody can be told:** that more advertising will raise a brand in AI; that AI drives sales or that being named raises them; one brand's "AI intensity"; anything about brand value, or that a valuation firm uses or supports AIAS.

---

## §6 What the tests can detect

Made-up answers on the real registry, through the scorer's own statistics (`power_v0_73.py`; 300 worlds a row). A made-up model has an opinion of each brand, part of it chance and part of it what the row says it follows; about half of the brands are seldom named. The change after the answers carries over from the past change as much as the real figures of two successive years do (rank correlation 0.58). How well the first quarter of 2027 will foretell the later quarters can only be guessed, and the same 0.58 is used.

| Made-up world: the model | `H_Sales`: average · conf. / undet. / fals. | `H_AdMoney`: average · conf. / undet. / fals. | `H_Growth`: average · conf. / undet. / fals. |
|---|---|---|---|
| names with no regard to money | 0.01 · 0% / 15% / 85% | -0.00 · 0% / 23% / 77% | -0.00 · 2% / 17% / 81% |
| follows company sales | 0.48 · 39% / 61% / 0% | 0.01 · 1% / 36% / 63% | -0.00 · 2% / 16% / 82% |
| follows sales at all shops, franchised ones too | 0.65 · 99% / 1% / 0% | 0.11 · 3% / 75% / 23% | 0.01 · 2% / 18% / 80% |
| follows sales, and likes online firms | 0.30 · 0% / 98% / 1% | 0.09 · 0% / 63% / 37% | -0.01 · 1% / 14% / 85% |
| follows past growth | 0.38 · 8% / 92% / 0% | -0.07 · 0% / 13% / 87% | 0.00 · 2% / 18% / 80% |
| follows the growth of the first quarter of 2027 | 0.38 · 8% / 92% / 0% | -0.03 · 0% / 23% / 77% | 0.00 · 3% / 21% / 76% |
| knows of growth to come, for other reasons | 0.38 · 7% / 93% / 0% | 0.02 · 1% / 37% / 62% | 0.18 · 32% / 46% / 22% |
| follows sales closely | 0.77 · 100% / 0% / 0% | 0.02 · 1% / 55% / 44% | -0.00 · 2% / 14% / 83% |
| follows sales, and advertising a little (0.2) | 0.50 · 56% / 44% / 0% | 0.23 · 19% / 75% / 6% | 0.00 · 1% / 15% / 84% |
| follows sales, and advertising (0.35) | 0.52 · 66% / 34% / 0% | 0.37 · 60% / 40% / 0% | 0.01 · 1% / 17% / 82% |
| follows sales, and advertising strongly (0.5) | 0.54 · 76% / 24% / 0% | 0.54 · 97% / 3% / 0% | -0.01 · 1% / 12% / 87% |
| growth follows naming a little (0.2) | 0.38 · 8% / 92% / 0% | 0.02 · 1% / 37% / 62% | 0.21 · 46% / 42% / 12% |
| growth follows naming (0.35) | 0.38 · 9% / 91% / 0% | 0.01 · 0% / 34% / 65% | 0.35 · 88% / 11% / 0% |
| growth follows naming strongly (0.5) | 0.38 · 9% / 91% / 0% | 0.01 · 0% / 37% / 63% | 0.51 · 100% / 0% / 0% |

**Reading, `H_Sales`.** A model with no regard to money never passed. A link that averages 0.48 passes in 39% of worlds, and one that averages 0.77 in 100%.

**Reading, `H_AdMoney`.** Without a link to advertising the false pass is 3% at most in these worlds. The main interval alone would have passed in up to 15%, which is why the second condition is there. True links of 0.2, 0.35 and 0.5 in the opinion are found in 19%, 60% and 97% of worlds. So a small link will most likely stay undetermined.

**Reading, `H_Growth`.** Where growth has nothing to do with naming, the false pass is at most 3%. Without the first quarter as a control, a model that had noticed the growth up to then passed in 88% of the reviewer's worlds, and with it in 4%. True links of 0.2, 0.35 and 0.5 are found in 46%, 88% and 100%. A model that knows of growth to come for other reasons passes in 32%, and the test can't tell that from an effect of being named.

---

## §7 Limits

1. Only listed companies with one main brand. Private firms and houses of brands are out, some of them leaders.
2. The three-quarters rule rests on the drafter's knowledge. The independent review opened 40 filings; the Crocs brand is 82% of its company and Levi's 98%. Walmart's US stores are 68% of its company, which also has stores under other names in other countries.
3. Company sales include other countries and, in a few cases, smaller brands.
4. Each company decides what counts as advertising. Some include promotions, sponsorship, staff or franchisees' funds, and some subtract what suppliers pay. Robinhood reports advertising of $274 million within marketing of $399 million, and Wealthfront $36 million, of which $27 million is paid advertising.
5. Fiscal years end in different months. The SEC assigns each to a calendar year, so the figures "for 2025" end anywhere between June 2025 (Ethan Allen, Flexsteel) and June 2026 (Chili's).
6. Mergers move sales. Five companies are listed for the check in §4.1.
7. Models trained on older text may know a brand from years when it was larger.
8. Four questions in US English, through an API, with search off.
9. With about 100 brands the study sees medium links and misses small ones (§6).

---

## §8 Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance, at Samsung Electronics America, a wholly owned subsidiary of Samsung Electronics. This research is independent of that employment. Samsung Electronics America bought Harman International in March 2017, so the group sells headphones and car sound systems under Harman's brands as well as Samsung's own. Samsung Electronics also holds shares in companies that work with, or compete with, measured brands: Cheil Worldwide (advertising), Samsung SDI (batteries), Samsung SDS (business software) and Hotel Shilla (hotels and duty-free shops). The ties of the measured brands are listed below from public sources read on December 23, 2026. The list is not exhaustive, since supplier and agency relationships are not always public.

No brand in the registry belongs to the group. Agencies in Cheil Worldwide's network have worked for Ross Dress for Less, Burlington, Starbucks and Domino's. Samsung products are sold by Walmart, Target, Costco, BJ's Wholesale Club and Macy's, and Samsung products or services are used by or linked with McDonald's and American Airlines. These eleven brands are marked in the table, stay in, and every result is also given without them. Samsung Fire & Marine insures business risks in the United States, directly and through Canopius. Home builders are not in the study, because Samsung sells appliances to them and signed an exclusive supply contract with Meritage Homes in December 2026 (`DEVIATIONS.md`, Entry 0, Part A).

**Ties with the makers of the models.** Samsung Electronics, the parent of the author's employer, is an investor in Anthropic, the developer of the Claude models (funding round announced on May 28, 2026). Anthropic's announcement names Samsung as a strategic infrastructure partner; the Korean press reports that Samsung Electronics took the stake and gives no amount. Claude Fable 5.2 gives a third of the answers here, and Claude was used to prepare the study. Alphabet, the owner of Google, whose Gemini 4 Carbon is measured here, is one of the five largest customers of Samsung Electronics. Samsung SDS, in which Samsung Electronics holds 22.6%, resells Claude and OpenAI's ChatGPT Enterprise and is a Google Cloud partner; OpenAI's GPT-6 Astra is measured here. All three makers are tied to the group in some way, so no model is flagged. The questions ask for companies and shops in eight industries, no maker of a model is among the answers that count, and every result is printed for each model alone. The sources are in `DEVIATIONS.md`, Entry 0, Part A. The list is not exhaustive.

Samsung Electronics had no role in the design, conduct, analysis, or reporting of this work.

**No early use.** No table, row or figure of this study is shown to a client, used in a paid diagnostic or quoted in a sales text before the study's paper and full table are public.

**Financial interests.** Third System, the author's research entity, began offering paid brand diagnostics based on the AIAS measure in December 2026. A link between AI answers and sales, advertising or growth would help sell them, so the author gains if any of the three tests is confirmed. A falsified `H_AdMoney` could help too, since it would suggest that AI presence needs something other than advertising.

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects. The study is no investment advice.

**Use of AI tools.** Anthropic's Claude (Opus 5.6) proposed the design and wrote this text, the scripts and the tests, and read the company names. Claude Fable 5.2, from the same vendor, gives a third of the answers. A separate session of the same model reviewed the study before the lock and repaired what it found (`DEVIATIONS.md`, Entry 1); a third session then tested the reader of answers. The third session of Claude (Opus 5.6) had written none of the kit. It tested the reader on 124 made-up answers that it had written and coded itself, 82 of them before it opened the reader's code. It found 18 errors, 7 of them in the 59 shaped like the answers the questions ask for; two counted a brand wrongly. Most came from names such as "H-E-B" and "AARP/The Hartford". It then made one small repair. On the 42 answers written after the repair, 3 errors were left, one of which lost a brand of the list and none of which counted one wrongly (95% interval for any error 1% to 19%, if they were a random sample). Nobody separate has checked that last repair. The session did not check the other repairs. No person has checked the code.

---

## §9 Cost

| Model | Calls | Tokens in | Tokens out: low / expected / high | $ per million, in / out | Low | Expected | High |
|---|---|---|---|---|---|---|---|
| claude-fable-5-2 (batch) | 160 | 60 | 150 / 280 / 650 | 4 / 20 | $0.52 | $0.93 | $2.12 |
| gpt-6-astra | 160 | 60 | 150 / 350 / 900 | 10 / 50 | $1.30 | $2.90 | $7.30 |
| gemini-4-carbon | 160 | 60 | 600 / 1,000 / 2,000 | 4 / 20 | $1.96 | $3.24 | $6.44 |
| **Total** | **480** | | | | **$3.77** | **$7.07** | **$15.85** |

Prices as read for v0.71 on December 23, 2026 (GPT-6 Astra from a copy of December 19). They are read again on the day of the lock. Each request reserves its worst case before it is sent. The script pauses at $18 of recorded spend and never sends a request that could take spend past $22.

---

## §10 Order of events

`LOCK_NOW.md` has the commands. A full rehearsal ran on made-up answers in a throwaway repository on December 23, 2026, and again after the review. The OSF calls, the model check and the collection need the network and were not run.

After the tag, nothing in `prereg/` or `scripts/` may change, and the scripts check that. Later changes are dated entries in `DEVIATIONS.md`.

**Stopping rule.** None on results. `H_Sales` and `H_AdMoney` are scored once after the answers are coded. `H_Growth` is scored once, on the SEC's frames as they stand on December 1, 2027. The files are saved with their hashes.

**Change log.** r0, 2026-12-23: a plan with the three lists of brand values, without scripts. r1, 2026-12-23: the lists are out and company filings are in; three new tests; scripts, frozen registry, names read by eye, power, new conflict-of-interest text. r2, 2026-12-23: the changes of the independent review (`DEVIATIONS.md`, Entry 1). r3, 2026-12-23: the author's decisions, the separate test of the reader and an earlier first day for the calls (`DEVIATIONS.md`, Entries 2 to 4). No answer existed at any of these dates.
