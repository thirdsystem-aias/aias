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
