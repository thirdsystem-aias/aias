# v0.73 (the money behind the brand): DEVIATIONS

Every change after the lock gets an entry with its date, whether it was made before or after the data it touches, its cause, and its effect on each verdict.

## Entry 0 (ex ante, 2026-12-23)

### Part A. Conflict-of-interest screen (December 23, 2026)

**Status: the statement in §8 follows the program's draft master statement of December 23, 2026. What the author has decided about it is in Entry 2.** Nobody was contacted. Only public pages were read, most of them as summaries. "No tie found" means only that none appeared in the sources checked.

| Name | What was found | Source | Handling |
|---|---|---|---|
| Ross | McKinney, an agency of Cheil Worldwide, lists Ross Dress for Less as a client from 2025 to now | https://www.agencycompile.com/agencies/mckinney | **Flagged** (agency) |
| Burlington, Starbucks, Domino's | Work by agencies of Cheil Worldwide's network (master statement). Iris lists Domino's as past work | https://www.agencycompile.com/agencies/iris | **Flagged** (agency) |
| Walmart, Target, Costco, BJ's Wholesale Club, Macy's | They sell Samsung products. For Walmart, the master statement; for Macy's, the review behind it; for the others, common knowledge, with no page opened | | **Flagged** (supply) |
| McDonald's | Linked with Samsung products or services (master statement) | | **Flagged** (supply) |
| American Airlines | Samsung Wallet has a boarding pass for its passengers | https://news.samsung.com/us/samsung-wallet-adds-enhanced-boarding-pass-experience-for-american-airlines (seen as a listing) | **Flagged** (supply) |
| Car insurance | Samsung Fire & Marine insures business risks in the US, directly and through Canopius (master statement) | | Disclosed. It isn't a rival for private cars |
| Home builders | Samsung sells appliances to builders. Meritage Homes signed an exclusive supply contract in December 2026 | https://www.sammobile.com/news/meritage-homes-exclusively-use-samsung-home-appliances-usa/ (seen as a listing) | **Left out as an industry**, after 13 companies had been listed and before any answer |
| Anthropic | Samsung Electronics is an investor. Anthropic's announcement names Samsung as a strategic infrastructure partner | https://www.anthropic.com/news/series-h ; https://www.koreajoongangdaily.com/business/samsung-sk-hynix-back-anthropic-in-65b-round-paving-way-for-chip-deal/12528903 | Disclosed. One of the three measured models, and the tool that wrote the study, are Anthropic's |
| Google | Alphabet is one of the five largest customers of Samsung Electronics. Samsung SDS is a Google Cloud partner | Q3 2026 report of Samsung Electronics; https://www.koreatimes.co.kr/amp/business/20260423/samsung-sds-deepens-google-cloud-alliance | Disclosed. One of the three measured models is Google's |
| OpenAI | Samsung SDS resells ChatGPT Enterprise. It also resells Claude | https://www.samsungsds.com/en/news/openai-251224.html ; https://www.samsungsds.com/eu/newsroom/1295381_6031.html | Disclosed. One of the three measured models is OpenAI's |

Flagged brands stay in, and every result is also given without them. The client lists of McKinney, Barbarian, Cheil and Iris were read for every brand. The other companies weren't searched one by one, so more supply ties are likely.

### Part B. The drafter's own hostile review

| # | Objection | What was done |
|---|---|---|
| 1 | Big companies advertise more, so a link with advertising is size | Sales are held constant |
| 2 | A franchised chain looks small in company sales and large in advertising | The test must also pass without the seven chains |
| 3 | Online firms advertise more and are written about more | They leave in the same second condition |
| 4 | The company isn't the brand | Only companies with about three quarters of sales from one brand; every name read by eye |
| 5 | Advertising tags mean different things | Stated in §7. Ranks within an industry soften it |
| 6 | About 100 brands are few | §6 says what can be seen. The floor is 0.30, so FALSIFIED rules out medium links only |
| 7 | The first plan promised the lists of brand values | Their terms forbid it. The reasons are in §1 |

### Part C. Seen before the lock
Sales, advertising and past growth of every company. No AI answer to these questions.

## Entry 1 (ex ante, 2026-12-23): independent review before the lock

**Who and how.** A separate session of Claude (Opus 5.6) that had not written the study read the text, the code and the lock steps. It compared the 1,165 figures of the kit with the SEC's frames and found no difference. It opened 40 annual reports on sec.gov: the ten largest companies, 25 drawn at random (seed 309) and five more. It ran 183 made-up answers of its own through the reader and wrote its own made-up worlds for the tests. It is the same model as the drafter, so it may share its blind spots. No person took part. No measured model had been asked anything, and none was asked for the review. It repaired what it found, and nobody separate has checked the repairs. Every change was made before the lock and before any answer.

### Changed because a result could have been wrong

| # | Found | Change |
|---|---|---|
| 1 | The quarters of `H_Growth` are compared with those of 2026, and the answers come in between. A model that had only noticed the growth up to the first quarter of 2027 passed in 88% of made-up worlds | Growth in the first quarter of 2027 is a control. The false pass falls to 4% |
| 2 | The reader lost names in 65 of 183 awkward answers and added a wrong one in 2. "State Farm, GEICO, Progressive, USAA, Amica" on one line was read as one unknown name, and a column headed "Similar to" was read as advice | The reader is rewritten. It reads all 183, which are now in the tests |
| 3 | Four car insurers earn most of their money elsewhere, or don't say: cars are 17% of the premiums of Travelers and 23% of Donegal's, all personal insurance is 13% of The Hartford's revenues, and Lemonade gives no share | Every result is also given without them, and the table says so |
| 4 | "Advertising" isn't one thing: Nike's figure includes endorsement contracts, Domino's is its franchisees' money, Torrid's includes pay, and some firms subtract what suppliers give | The differences are in §2.1, and `H_AdMoney` is also given with the plain advertising tag alone (55 brands, no label) |
| 5 | A company bought or renamed before December 2027 would have been counted, and its name printed only after the result | The scorer stops until changed names have been read by eye |
| 6 | Macy's sells Samsung products and wasn't marked | It is flagged, which makes eleven |

The reader was wrong on 36 of the first 122 answers before any repair. On 41 answers written after the first repairs, the old reader was wrong on 23 and the new one on 4; on 20 more, 8 and 1. In lists put together by a program in 20 layouts (seed 77), the old reader lost 2,462 of about 12,100 brands and the new one none; most of those layouts are ones the questions ask the models not to use. In a plain list, one name a line, both read everything.

### What the filings showed

In 32 of the 40 reports the amount of sales or of advertising was found in the text, and it was the one used. In the other eight (Progressive, Allstate, Travelers, Raymond James, Robinhood, Papa Johns, Donegal and Lemonade) the part of the report that was read didn't hold it. The Crocs brand is 82% of its company and Levi's 98%. Robinhood, Wealthfront, Lovesac and Domino's report advertising in more than one way.

### Also changed

- The author's correspondence line is the program's standard one.
- Sentences for managers: "went together" in place of "go together", and `H_Growth` is described as growth beyond the first quarter.
- "The company's figures are the brand's figures" is now "are close to".

### Left as it was

- Brands, questions, models, runs, seeds, cost limits, bars and floors, and every figure for 2024 to 2026.
- **Fame stays as an explanation of a pass in `H_AdMoney`.** In a made-up world where the model passes over regional and little-known names, the test passed falsely in 8% to 11%. A control for reach was tried and dropped: with a strict list of regional chains it changed nothing.

## Entry 2 (ex ante, 2026-12-23): the author's decisions

### Decisions
The author answered a list of proposals with one general "Go ahead" on December 23, 2026. The session that coordinates the work passed it on; the session that wrote this entry didn't see the list. As passed on, the answer covers two points:

- **The paragraph in §8 on the makers of the models** is used here and in all new studies. Its wording is the one of v0.71, with the subject of the questions changed.
- **The sentence** "Samsung Electronics had no role in the design, conduct, analysis, or reporting of this work" is used.

The coordinating session took the reviewer's default on one more point: the four insurers of many lines stay in, marked, and every result is also given without them. The rest of the conflict-of-interest text in §8 was sent to the author as a file, and he approved it on December 23, 2026 (11:44 US Central), again as passed on by the coordinating session.

## Entry 3 (ex ante, 2026-12-23): separate test of the reader of answers, before the lock

The third session of Claude (Opus 5.6) had written none of the kit. It tested the reader on 124 made-up answers that it had written and coded itself, 82 of them before it opened the reader's code. It found 18 errors, 7 of them in the 59 shaped like the answers the questions ask for; two counted a brand wrongly. Most came from names such as "H-E-B" and "AARP/The Hartford". It then made one small repair. On the 42 answers written after the repair, 3 errors were left, one of which lost a brand of the list and none of which counted one wrongly (95% interval for any error 1% to 19%, if they were a random sample). Nobody separate has checked that last repair. The session did not check the other repairs. No person took part, and no model had been asked anything.

What it repaired: a picture before a name, "&" written as code, names such as "H-E-B" and "H&M", which were thrown away as if they were no name, and "AARP/The Hartford", which took two places. What it left: "Bassett Mattress", another business, counts as Bassett. "Nike and Adidas" on one line of a list keeps the first name only. "AA (American Airlines)" is read as a name outside the registry. The tests of the kit were run again after the repair.

## Entry 4 (ex ante, 2026-12-23): the first day of the window

The kit first let calls start on January 11, 2027, only because it was planned to come after the studies before it in the queue. Nothing in the design needs January. The answers only have to come before the second quarter of 2027, and the last day stays. One thing changes in how `H_Growth` reads: the first quarter of 2027, its control, now lies wholly after answers given in 2026. It still carries what had happened to a company's sales by the end of 2026, which is what it is there for, and it also takes out any gain of those first three months. That makes a pass harder. The first allowed moment is now December 23, 2026, 18:00 UTC, as in v0.71. The 72 hours for all calls and the rule of one paid collection at a time stay as they were. The sentences that named January were reworded. The change came before the lock and before any answer. No question, brand, model, bar or test changes.

## Entry 5 (after coding and before scoring, 2026-12-23): 41 answers without a listed brand

The run sheet says to stop before scoring if more than five answers hold no brand of the registry. There are 41 of 480: 27 about supermarkets, 6 about car insurance, 6 about furniture and 2 about clothing. The coordinating session (Claude, Opus 5.6) read the column `lines` of all 41 and compared every name with the registry's list for that industry.

No layout was misread. The names are real companies that aren't in the list for that industry, because they are private, belong to a larger group, are foreign, or sell under several names or in another industry of the study. Examples are Aldi, Trader Joe's, Kroger, WinCo Foods, State Farm, USAA, Amica, IKEA, Crate & Barrel, Patagonia and Uniqlo. In supermarkets the list has only six chains, and AI often names none of them. Nothing was changed in the coder or in the codes.

## Entry 6 (after the result, 2026-12-23): how Entry 5 was done, and a review finding the registration left out

**Entry 5.** The codes were committed at 14:37:09, Entry 5 at 14:37:25 and the result at 14:37:30 US Central. In those 16 seconds a language model (Claude, Opus 5.6) was given all 41 answers, 245 names in full, next to the registry's list for the four industries, and judged them in one reading. No person did. After the result, a program compared the 59 different names with the lists again and found none that is on them. A separate session's own reader gives the same codes for 479 of the 480 answers; the one difference is a name outside the list.

**What the registration left out.** The separate review before the lock ran a made-up world in which AI names famous companies, with fame going along with sales. `H_Sales` passed in 75% of its runs. The review file says so. The registration names fame as a rival for the advertising test only, and doesn't give this figure. It belonged there. The paper gives it: a pass of `H_Sales` can be fame.

**How firm the label is.** With the registered seed the lower end of the interval for `H_Sales` is 0.304, against a bar of 0.30. With other seeds and the same 4,000 draws, about one in five falls at or under the bar; with far more draws it settles at about 0.303. All five registered repeats that carry a label are UNDETERMINED. The label stands as registered, and the paper says that it has no margin.

## Entry 7 (after the result, 2026-12-23): two more review figures the registration left out or understated

An independent check of the result compared the registration with the file of the review before the lock and found two more gaps. First, in made-up worlds where AI passes over little-known names, `H_Sales` passed in 94% to 100% of the review's runs; the registration doesn't say so. Second, the registration says that the main interval of `H_AdMoney` alone passes falsely in "up to 15%"; the review's worlds went up to 35%. The registered rule for `H_AdMoney` asks for two intervals, so this doesn't touch its label. Entry 5 should also have said that the 41 answers have no effect on either verdict beyond counting as answers that name no listed brand, and that the 27 about supermarkets come from two of the four questions. No verdict changes.

## Entry 8 (after the result, 2026-12-23): four more brands with a tie, and how fragile the sales result is

**Found.** Agencies of the network have worked for Crocs, Delta and Nike. Frontier has used Samsung tablets. The registration marks eleven brands: four for agency work (Ross Dress for Less, Burlington, Starbucks, Domino's) and seven for products and services. With these, fifteen are marked.

**The rule.** The program marks agency work "past or present". Work counts if any of it was done after the agency joined the group, with no age limit, and an undated source isn't enough for a mark. The agencies below belong to Cheil Worldwide's network. Cheil Worldwide is a company in which Samsung Electronics holds shares.

| Brand | Tie | Public source, read on December 23, 2026 |
|---|---|---|
| Crocs | McKinney was named its global advertising agency of record in November 2014 | https://prnewswire.com/news-releases/crocs-names-mckinney-global-advertising-agency-of-record-282196261.html ; https://www.campaignasia.com/article/crocs-retains-mckinney-to-grow-global-footprint/392047 |
| Delta | Iris was named lead agency for Europe, the Middle East, Africa and India in October 2019 | https://lbbonline.com/news/delta-air-lines-appoints-iris-as-lead-strategic-and-creative-agency-emeai |
| Nike | BMB won a brief for its shops in the United Kingdom in August 2021, and Nike is still on BMB's client list | https://lbbonline.com/news/nike-appoints-bmb-to-promote-retail-stores ; https://ipa.co.uk/membership/our-members/ipa-member-agencies/bmb/ |
| Frontier | Its cabin crews sell on board with Samsung tablets (June 2016) | https://insights.samsung.com/2016/06/16/making-in-flight-sales-easier-more-efficient-with-samsung-galaxy-tablets |

**Computed after the result, post hoc.** The scorer's own functions, seeds and number of draws. The registered values came out exactly first.

| Run | `H_Sales` (95% interval), brands | It would read | `H_AdMoney` (95% interval), brands | It would read |
|---|---|---|---|---|
| Registered | 0.4893 (0.3042 to 0.6229), 107 | CONFIRMED | 0.2354 (−0.0103 to 0.4507), 87 | UNDETERMINED |
| Without Crocs | 0.4951 (0.3135 to 0.6337), 106 | CONFIRMED | 0.2442 (0.0045 to 0.4658), 86 | CONFIRMED |
| Without Delta | 0.4807 (0.2904 to 0.6205), 106 | UNDETERMINED | 0.2352 (−0.0099 to 0.4534), 86 | UNDETERMINED |
| Without Nike | 0.4718 (0.2872 to 0.6063), 106 | UNDETERMINED | 0.2311 (−0.0082 to 0.4406), 86 | UNDETERMINED |
| Without Frontier | 0.4802 (0.2865 to 0.6191), 106 | UNDETERMINED | 0.2381 (−0.0092 to 0.4577), 86 | UNDETERMINED |
| Without the eleven, as registered | 0.4288 (0.2232 to 0.5902), 96 | UNDETERMINED | 0.2119 (−0.0347 to 0.4272), 78 | UNDETERMINED |
| Without all fifteen | 0.3981 (0.1861 to 0.5601), 92 | UNDETERMINED | 0.2140 (−0.0427 to 0.4293), 74 | UNDETERMINED |
| Without the four agency brands, as registered | 0.4809 (0.2899 to 0.6194), 103 | UNDETERMINED | 0.2242 (−0.0060 to 0.4424), 83 | UNDETERMINED |
| Without the four and Crocs | 0.4869 (0.3029 to 0.6268), 102 | CONFIRMED | 0.2333 (−0.0066 to 0.4549), 82 | UNDETERMINED |
| Without all seven agency brands | 0.4598 (0.2591 to 0.6034), 100 | UNDETERMINED | 0.2287 (−0.0193 to 0.4405), 80 | UNDETERMINED |

**Single brands move both labels.** `H_Sales` is confirmed on all 107 brands, and leaving out any one of 39 of them makes it undetermined. Delta, Nike and Frontier are among the 39. That count uses the registered 4,000 draws. With 100,000 draws for each brand it was between 38 and 48 in six runs (`papers/v0_73/one_out_counts.json`; 47 is the run in section 3.6 of the paper), because many lower ends sit almost on the bar of 0.30. `H_AdMoney` is undetermined on its 87 brands, and leaving out any one of 23, Crocs among them, makes it confirmed (about 20 with more draws, `papers/v0_73/posthoc_one_out_v0_73.py` and `.json`). With all fifteen out, no single further brand does. The run without the four agency brands and Crocs passes the sales test by a hair, and with other random draws it usually doesn't.

So the sales result is fragile, and advertising is open. The registered verdicts stand. Code and output: `papers/v0_73/posthoc_ties_v0_73.py` and `.json`.

**Marks.** The published table now has † for agency work and ‡ for products and services. The insurers of many lines, which had ‡ in report r1, have §.

**Added to the paper's Declarations:** "McKinney, an agency of Cheil Worldwide, was named global advertising agency of record of Crocs in November 2014. Iris, also part of Cheil, was named lead agency of Delta Air Lines for Europe, the Middle East, Africa and India in October 2019. BMB, part of Cheil's network, won a brief for Nike's shops in the United Kingdom in August 2021 and still lists Nike as a client. Frontier Airlines has used Samsung tablets for sales on board. The list is not exhaustive, since supply and agency relationships are not always public."

**Why it was missed.** The screens before the lock read lists of current clients, some of them short. Work that had ended, work in other countries and work reported only in the trade press wasn't on them.

**What changes.** No question, brand, model, bar, seed or rule. The locked files stay as they are. Report r2 carries a dated note.

**Limits.** Agency work isn't always public, so there may be more ties. The pages were read through a web reading tool, many as stored copies.

**Who.** Sessions of Claude (Opus 5.6), from public pages, on December 23, 2026. A second session read the sources again and computed the figures with its own code. No person has checked them.

**Effect on the registered verdicts:** none.

## Entry 9 (after the result, 2026-12-25)

**Two papers became one.** The registration speaks of "the study's paper". v0.73 and v0.72 were registered separately, four seconds apart (11:45:54 and 11:45:50 US Central on December 23, 2026), and each had a draft of its own. They are now reported in one paper, "Sales or Fame?", as Study 2 and Study 1.

**When and why.** The idea came after both results were known, from a separate session of Claude (Opus 5.6) that read the two drafts as a critic. The author decided it on December 25, 2026. The studies share the models, the form of the questions, the statistic, the bar of 0.30 and the lack of a measure of fame. Read alone, this one gives a confirmed result with almost no margin that fame could produce. A reader should know that the choice was made with the results in view.

**What it changes.** The form of the report. Each registered test keeps its statistic, its bar and its label, and no verdict or figure combines the studies. `H_Sales` stays CONFIRMED and `H_AdMoney` UNDETERMINED. `H_Growth` is read in December 2027 by the locked rules and goes into a follow-up paper, whatever it says. The promise in §8 on early use holds until that one paper and the full table of this study are public. The full table is in its Appendix D.

**Prior work described too narrowly.** §1 says that no study was found that sets AI answers against reported advertising. It cites Malthouse et al. (2026, arXiv:2609.16304) for another result. That paper sets the prominence of brands beside twelve months of advertising spending as recorded by Kantar, and finds no clear link when four other measures of visibility are held constant (coefficient −0.143, standard error 0.104, p = 0.17, 82 observations). The paper corrects this. The locked text stays as it is.

**New figures made after the result.** With a 97.5% interval, a common correction for two primary tests, the lower end of `H_Sales` would be about 0.275, under the bar. Sales and advertising have a rank correlation of 0.78 (0.61 to 0.86) over the 87 companies of `H_AdMoney`. The program is `papers/sales_or_fame/recompute.py`.

**The short statement.** Entry 8 quotes sentences "Added to the paper's Declarations". The author decided on December 24, 2026 that the joint paper prints his own statement in their place, word for word. Since December 25, 2026 it ends its second sentence as in the paper of v0.75, because the registration marks brands with a tie: "I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some of those brands are in this study. My employer had no role in this research." The paper points to Entry 8 for the brands, the sources and the figures without them. The marks in the table of brands stay.

**Effect on verdicts.** None.

## Entry 10 (after the result, December 25, 2026): what the interval of `H_Sales` covers

The registration says that the interval speaks for these eight industries. 0.49 (0.304 to 0.62) becomes 0.26 to 0.66 when the industries are drawn again, and 0.21 to 0.75 as a Student interval over one figure per industry. Investing runs the other way (-0.18). Nothing is shown for industries in general.

**Effect on the verdicts:** none.

## Entry 11 (after the result, December 25, 2026): a report in plainer words

TS-BR-v0.73-r4 is a report in plainer words. It is now the report on the study's page. Another session of the same AI model wrote it after the result, and a second one worked out its figures again from the public files. One or more sentences on the later checks were added after that. A third session read it again and changed some sentences. No person checked the figures. The earlier versions stay available.

SHA-256 of the PDF: `f9694860272fa8a16570855caa734aa957fa560fca2d914301e3e803f5a3f7fd`

**Effect on the questions, the rules, the registered figures and the verdicts:** none.
