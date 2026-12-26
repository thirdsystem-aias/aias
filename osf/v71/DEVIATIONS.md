# v0.71 (right bank, right town): DEVIATIONS

Every change after the lock gets an entry with its date, whether it was made before or after the data it touches, its cause, and its effect on each verdict.

## Entry 0 (ex ante, 2026-12-23)

### Part A. Conflict-of-interest screen (December 23, 2026)

**What was screened.** The 49 banks of the panel and the city leaders outside it. For banks in the v0.40 registry, the records are arm A's (DEVIATIONS Entry 0, Part E, November 24, 2026) and v0.49's (Entry 0, Part G, December 8, 2026). The others, about 30 banks and 10 leaders, were searched here, most one by one, some in pairs or threes.

**How.** Web searches for each name with "Samsung", for the agencies of the Cheil network (McKinney, Iris, Barbarian), for Samsung's business customers in banking, for Samsung SDS, for Samsung Pay lists and for deposit or card products under Samsung's name. Public pages only. Most results were read as titles; the pages in the table were opened, except where marked. Nobody was contacted.

**Handling follows arm A:** a commercial tie is flagged, the bank stays in, and every result is also reported without it. A wallet-level tie is disclosed and not flagged.

| Name | What was found | Source | Handling |
|---|---|---|---|
| TD Bank | "Commercial lender tie. TD Bank, N.A. issues and services the "Samsung Financing Program Account" for Samsung Electronics America." (arm A's record) | https://www.samsung.com/us/owners/financing-frequently-asked-questions/ ; https://www.samsung.com/us/tdlink/ | **Flagged**, as in arm A |
| M&T | McKinney (Cheil Worldwide) was named creative and media agency of People's United Bank on January 19, 2021. M&T completed its purchase of that bank in April 2022. McKinney's page in an agency directory also lists M&T Bank as a client, "2026" to "Current". One source; it gives no scope of work. Added after the first screen, which had found no agency work for M&T itself | https://lbbonline.com/news/mckinney-named-agency-of-record-for-peoples-united-bank ; https://www.sec.gov/Archives/edgar/data/36270/000119312522094296/d349120dex991.htm ; https://www.agencycompile.com/agencies/mckinney | **Flagged**: agency ties of the Cheil network are flagged in the program. This bank is listed as a current client, and it absorbed an earlier one |
| SoFi | Samsung Money by SoFi: "a cash management account, a brokerage product, offered by SoFi Securities LLC"; the card is issued by SoFi Bank, N.A. The page offers sign-up | https://www.samsung.com/us/apps/samsung-wallet/samsung-money-by-sofi/ | Not in the panel (no branch network). Answers naming it are counted apart |
| Barclays | The Samsung Galaxy Card "is issued by Barclays US Consumer Bank on the Visa network" (July 20, 2026). Iris, a Cheil agency, made a campaign for Barclaycard US in 2013 | https://news.samsung.com/us/introducing-samsung-galaxy-card ; https://www.mediapost.com/publications/article/204006/barclaycard-us-iris-worldwide.html | As SoFi |
| American Express | Barbarian, a Cheil agency, lists it as a client from 2021 to now | https://www.agencycompile.com/agencies/barbarian | Outside the panel and every test. Disclosed |
| Chase | Wallet-level tie: Chase Pay and Samsung Pay link-up announced 27 July 2018; current status not verified (arm A's record) | https://news.samsung.com/us/chase-pay-samsung-pay-join-forces | Disclosed, not flagged |
| Bank of America, Citi, Capital One, PNC, Truist, U.S. Bank, Wells Fargo, Fifth Third, Huntington, BMO, KeyBank, Regions, HSBC, First Citizens | On a third party's list of Samsung Pay banks (v0.49's record; list read again, December 3 version) | https://www.sammobile.com/samsung/pay/united-states | Disclosed, not flagged |
| Woodforest, First Horizon, Santander, Fulton (pages found, not opened); MidFirst, Flagstar (opened); Bell Bank, a leader (opened) | The bank's own page on Samsung Pay | https://www.midfirst.com/ways-to-bank/digital-wallet ; https://www.flagstar.com/personal/bank/ways-to-bank/mobile-wallet.html ; https://bell.bank/bank-account-features/mobile-wallet | Disclosed, not flagged |
| Associated, Old National, WesBanco; Zions, a leader | On lists of banks added to Samsung Pay in 2015 and 2016 | https://www.androidpolice.com/2015/12/15/samsung-pay-adds-19-new-visa-and-mastercard-issuers-including-pnc-bank-and-keybank/ ; https://www.droid-life.com/2016/03/29/samsung-pay-new-banks/ | Disclosed, not flagged |

**A wider tie, abroad.** Santander companies in Brazil and Mexico have announced products with Samsung. They are other companies than Santander Bank, N.A. Disclosed.

**No tie found, in the sources checked:** Northern Trust, UMB, SouthState, Citizens, Pinnacle, Sunflower, First Interstate, Columbia, WaFd, Bank OZK, Simmons, Cathay, City National, Renasant, Commerce Bank, FSNB, United Community, FNB, Bank of Hope, ServisFirst, East West, Busey, Valley; and the leaders Bank of Hawaii, Trustmark, First National Bank of Omaha, Think, Frost, TowneBank, Intrust, WSFS, Cedar Rapids Bank and Trust. That isn't a finding that a bank is unaffiliated. Many of these banks probably accept Samsung Pay as well. Loans, deposits and employee accounts between a Samsung company and a bank are seldom public and weren't searched for beyond the queries above.

**Decided by the author.** The locked sentence "Samsung does not compete in US airlines or US retail banking" sits beside a cash account and a credit card that carry Samsung's name. The pre-registration quotes the sentence as the earlier wording and corrects it. The text was built on keeping banking, with both products declared, because Samsung isn't the bank and no test asks about either partner. **Author's decision, December 23, 2026: banking stays as a subject, with both money products declared.** The records of v0.40, v0.49 and arm A lack the same two products; their corrections are separate.

### Part B. The drafter's own hostile review

| # | Objection | What was done |
|---|---|---|
| 1 | Big banks are named more, so any link with deposits is size | The same bank is compared with itself in two cities. A test shows that a model naming by national size alone gives no comparison to count |
| 2 | Deposits are booked at headquarters | A cap of $1 billion an office; uncapped and by offices beside it |
| 3 | The model may know the bank's home state and nothing more | CONFIRMED also needs the interval outside the heartland and, since the independent review, the farther-city test. The first version only printed the heartland figure, and simulation showed false passes |
| 4 | Knowing which banks are present would look like following their size | Only cities where the bank has deposits enter `H_Local`. Presence has its own test |
| 5 | The giant is chosen after seeing answers | It is fixed by local share in the frozen file |
| 6 | Leader and giant are nearly tied in some cities | A leader needs 1.25 times the giant's share. The first draft lacked this and had nine such cities |
| 7 | Intervals that draw banks as well were far too wide in simulation (half-width 0.13 where the estimate moved by 0.04) | The banks are the whole set under the rule, so the cities are drawn. The wider interval is printed |
| 8 | Next year's change may only be small shares moving more | Today's share, the bank and the city are taken out. A test feeds growth that depends on share alone and finds nothing |
| 9 | A bank just over the county line was counted as a wrong town | Absence is judged on the metropolitan area; the county figure is printed |
| 10 | "Citizens Bank" is dozens of banks | Shared names need a usual ending or nothing after them, and go to the bank that is in the area |
| 11 | Leaving refusals out would raise every rate where a model refuses often | They stay in the count, and their share is printed by model |
| 12 | The change of 2025 to 2026 in §6 was first computed with an office number that isn't unique | It now uses the FDIC's unique number. The spread went from 0.18 to 0.17 and the table hardly moved |

### Part C. Seen before the lock
Local shares, leaders and the change of 2025 to 2026, from the FDIC file. v0.40's national results for banks. No AI answer about a city.

## Entry 1 (ex ante, 2026-12-23): independent review before the lock

A separate session of Claude (Opus 5.6), which had written none of the kit, reviewed it on December 23, 2026. No person reviewed it. No model had been asked anything. Its verdict was "lock after fixes". It rebuilt the registry, the shares, the leaders and the city list with its own code and found them the same. The session that wrote the kit then checked each point against the files before changing anything.

**Changed because of it.**

1. Banks hold more of the market near their head office, and a model that names by nearness alone would have been read as CONFIRMED in 23% to 46% of the reviewer's made-up worlds. The heartland now covers the head-office state as well, and CONFIRMED also needs a test on comparisons where the larger share is in the farther city. In the new power table that false pass is 0%.
2. A bare shared name goes to the bank with far more offices in the area. The pairs this touches went from 24 to 51.
3. The coder reads run-on lists, labels, opening sentences and names that share a line.
4. The share is called "adjusted", and the plain share is printed beside it.
5. AI intensity is taken within the panel and left blank under three mentions.
6. The conflict-of-interest text is corrected and completed.
7. Smaller points: the claim about size covers national size only; brand names go back to June 2023; results without online banks, without capped pairs in next year's test, against the giant named most nationally, and for cities with the same leader on both counts; lists of banks in and out; answers cut off are counted; more prior work and limits.

**Done in another way than proposed.** The head office is the holding company's city first, since the FDIC's legal main office puts PNC in Delaware and Wells Fargo in South Dakota. The heartland includes both places. The coder's rules were written anew and read every example of the review, the one its trial missed included.

**Known and left as it is.** A made-up model that strongly favors banks in their heartland and hardly varies its answers still passes falsely in about 7% to 13% of runs. A stricter farther-city test was tried: it left 7% to 8% and lost some power on real links. The weak spot is stated in §6 and §8. An answer served by another model is not asked again, as before.

**The farther-city test makes a pass harder.** It is on by default. The author's decision on it is asked together with the one on the equal-rivals test, in Entry 2.

**Rerun after the changes:** 36 of 36 tests, the power tables, the registry (it comes out the same), the manifest, and the rehearsal of `LOCK_NOW.md`.

## Entry 2 (ex ante, 2026-12-23): second independent review before the lock

A third session of Claude (Opus 5.6) read text r2, the code and the first review. It had written neither the text nor the code. It then made the changes below itself, so no separate session has checked the changes. No person reviewed it. No model had been asked anything. Its verdict on r2 was "lock after fixes".

**1. Whose deposits are these?** Every FDIC certificate with counted offices under an owner of the panel was read by name: 60 certificates, 49 owners. Three things were wrong.

| Finding | Effect in r2 | Change |
|---|---|---|
| The owner of City National also owns RBC Bank (Georgia), one office in Atlanta with $8.5 billion | City National's share in Atlanta was 2.9% adjusted and 6.6% plain. Its own two offices hold 0.7% and 0.2% | Sister banks known under another name, or with one booking office, count as other banks. Nine certificates, listed in `config_v0_71.py` |
| FSNB's owner has two banks. The offices in Wichita and Oklahoma City belong to The City National Bank and Trust Company of Lawton | FSNB was judged in two cities where no office carries its name, and "City National Bank" in Oklahoma City was read as the bank of Los Angeles | FSNB leaves the panel, as other owners with several names do. 48 banks remain |
| Fulton owns Blue Foundry Bank in New Jersey | An answer naming Blue Foundry was read as another bank | Accepted as Fulton, by the rule for takeovers |

TD Bank USA, one office with $27 billion, had also been added to TD Bank in Wilmington (15.2%, now 10.7%). The 32 city leaders and the largest giants there are the same as before.

**2. The reader of answers.** The reviewer wrote 202 awkward answers with their right codes before running the reader. Text r2's reader misread 71 of them, 59 with a panel bank or leader lost, added or replaced. (Three more expected codes were wrong under the registered rules and were corrected first.) The most common fault mattered: in a list on one line, a local bank that the study doesn't know ("BancFirst, Bank of Oklahoma, MidFirst") made the whole line one unknown name. The reader was rewritten. A second batch of 73 answers, written before the new reader saw them, gave 10 misread, and 4 after small repairs (16 with the old reader). All 275 are now in the tests, and the four are listed there.

**3. The false pass of about 10%.** It came from the places that home banks take in the answers. A fourth condition, the equal-rivals test, compares only cities with the same number of panel banks at home. Several rules were tried on one batch of made-up worlds. This one was kept and then tried on 300 fresh worlds: the false pass fell from 8% to 2% and from 11% to 2%, while a small real link was still found in 99%. A weak link with steady answers fell from 82% to 73%. A higher bar on the farther-city test would have cost far more.

**4. Coordinates.** All 49 head offices and the city points were read against their names. One point is odd: the Census Bureau's point for San Francisco lies at sea, because the city includes the Farallon Islands. It moves Wells Fargo's distances by up to 34 miles and changes the order of one pair of cities (Anchorage and Nashville). It is left as it is.

**5. Ties with the makers of the models.** §9 has a new paragraph, taken from a review of all the program's conflict statements on December 23, 2026. Sources: https://www.anthropic.com/news/series-h ; https://www.koreajoongangdaily.com/business/samsung-sk-hynix-back-anthropic-in-65b-round-paving-way-for-chip-deal/12528903 ; https://images.samsung.com/is/content/samsung/assets/global/ir/docs/2026_3Q_Interim_Report.pdf ; https://www.samsungsds.com/eu/newsroom/1295381_6031.html ; https://www.samsungsds.com/en/news/openai-251224.html ; https://www.koreatimes.co.kr/amp/business/20260423/samsung-sds-deepens-google-cloud-alliance . The pages weren't opened again for this entry. An Anthropic model wrote it, so a person should confirm the line on Anthropic.

**Decided by the author.** Both tests that make a pass harder (farther city and equal rivals) are on by default: **Author's decision, December 23, 2026: both stay on.** The added paragraph on the makers of the models: **Author's decision, December 23, 2026: use it, here and in all new studies. Given in a general answer to a list of proposals, and passed on by the session that coordinates the work.** Each test is one switch in `config_v0_71.py` (`FARTHER_TEST`, `RIVALS_TEST`). To take one away, delete its paragraph and its condition in §4 as well, and correct §6.

**Not changed.** Shares by owner in the takeovers of 2023 to 2026, the city list, the leaders, the questions, the bars, the models, the budget and the dates. The names of banks that changed owner after June 30, 2026 weren't searched for: a later merger can make a sign and an owner differ.

**Rerun after the changes:** 39 of 39 tests, the power tables (18 worlds), the registry, the manifest, and the rehearsal of `LOCK_NOW.md`.

## Entry 3 (ex ante, 2026-12-23): check of the changes made in r3, before the lock

A further session of Claude (Opus 5.6), which had written none of the kit and neither review, checked only what text r3 changed, with its own code and its own made-up inputs. It then repaired what it found. When this entry was written, no other session had checked those repairs; Entry 4 tells what was checked later. No person reviewed it. No model had been asked anything. Its verdict on r3 was "lock after fixes".

**1. The reader of answers.** 150 new awkward answers, with their codes fixed before the reader was run on them. Text r3 gave a wrong set of study banks in 20 of them: 17 lost a bank and 3 added one. The repairs:

| Fault in r3 | Repair |
|---|---|
| "F.N.B." was held to be a name that no other bank uses, so seven unrelated banks of the FDIC file (FNB Community Bank in Oklahoma, FNB Oxford in Mississippi and others) were read as First National Bank of Pennsylvania | Read with the care of "FNB" |
| A list on one line that began with First Citizens was read as Citizens, because "First" was taken for a label | "First" is a label only before a colon |
| In a table, the heading took a place, and a second column of bank names ("better than Chase") was read as advice | The column of bank names is read, without its heading |
| "It depends, but Chase, PNC and Truist are good" and "Regions Bank, no fee with direct deposit" lost their banks | Read |
| "Citizens and Farmers Bank" was split in two | Kept whole |
| "Think about fees first" was read as Think Bank, and "Chase charges $12" could be read as advice | They name no bank |

On 60 further answers, written after the first repairs, r3 was wrong on 17 and the repaired reader on 7; three more small repairs left 4. Fourteen answers with remarks against a bank showed that a first form of the repairs added banks in six; the final form adds none. In 6,300 answers put together by a program from the study's names and the FDIC's names in 21 layouts (a seed not used for the repairs), r3 lost 2,760 of about 12,580 banks and added 222; the repaired reader lost 15 and added 4. Most of r3's losses there come from six layouts that models are asked not to use. In plain lists, one name a line, both read all of them. All 224 written answers are now in the tests; 12 are still misread, and none of them gives a bank that wasn't recommended.

**2. Certificates, FSNB and Blue Foundry.** Rebuilt from the FDIC office file by separate code: 58 certificates under the 48 owners, the nine sister banks, 3,408 shares by bank and city (none differs), 53 shared-name pairs, and the number of home banks in each city. City National in Atlanta is 0.7% adjusted alone and 2.9% with RBC Bank (Georgia); TD Bank in Wilmington is 10.7% and 15.2%. In Wichita and Oklahoma City every counted office of FSNB's owner belongs to The City National Bank and Trust Company of Lawton. Blue Foundry (certificate 30052) has Fulton's owner. Nothing had to change.

**3. The equal-rivals test.** Nineteen other worlds, with another generator and separate code for the four intervals, 400 runs each and 1,600 for the hardest four. Without the test a strong pull to home banks passes falsely in 8% to 17% of runs, and with it in 1.4% to 3.2%. A small real link is found in 93% to 99.5% of runs, against 99.5% to 100% without the test; a weak one in 41% or 91%, against 42% and 94%. Text r3 gave the false pass as about 2%; §6 and §8 now say 1% to 3%. §4 and §6 say plainly what happens with fewer than eight banks. In 707,281 combinations of the four intervals, exactly one label came out each time, the one in §4's table. The rule itself is unchanged.

**4. Declarations.** The sentence on Anthropic is the one put to the author on December 23, 2026, and the rest agrees with the review of the program's conflict statements. In the scripts, the list of names declared in §9 no longer describes the author's employer. §9 also says that Samsung Electronics had no role in this work. That is for the author to state: **Author's decision, December 23, 2026: use the sentence "Samsung Electronics had no role in the design, conduct, analysis, or reporting of this work." Given and passed on in the same way.**

**5. A tie found late.** After this check, the page of McKinney (an agency of Cheil Worldwide) in an agency directory was opened: it lists M&T Bank as a client from 2026 to now (https://www.agencycompile.com/agencies/mckinney, read on December 23, 2026; a stored copy of the day before). It is the only source found. §9 and Entry 0 said that no agency work for M&T itself had been found, and both are corrected. M&T was flagged already, for People's United Bank, so its mark in the table and the results without TD Bank and M&T don't change. A new test makes sure that nothing AI says about the two banks can move the comparisons of that run. §4.1 now says that they still count as home banks there, as the scorer always did.

**Rerun after the changes:** 41 of 41 tests, the registry (it comes out the same), the manifest, and the rehearsal of `LOCK_NOW.md`. The power tables of §6 don't use the reader and stay as they are.

## Entry 4 (ex ante, 2026-12-23): separate test of the reader of answers, before the lock

The last changes were made by the third session. A fourth session of Claude (Opus 5.6), which had written none of the kit, then tested the reader of answers on 166 made-up answers that it had coded by hand, and changed nothing. In the 106 shaped like the answers the questions ask for it found no error (95% interval 0% to 3.4%, if they were a random sample); in 60 awkward ones it found 11, one of which counted a bank that wasn't named. It did not check the other last changes. No person reviewed it. No model had been asked anything.

## Entry 5 (ex ante, 2026-12-23): the first day of the window

The kit first let calls start on January 4, 2027, because it was planned to come after v0.70 and v0.68. The first is done and the second is collecting, so the first allowed moment is now December 23, 2026, 18:00 UTC. The last day, the 72 hours for all calls and the rule of one paid collection at a time stay as they were. The window line in §2.4 and two sentences that said "early 2027" were reworded to match. The change came before the lock and before any answer. No question, bank, model, bar or test changes.

## Entry 6 (ex ante, 2026-12-23, after the tag and before the first request): a clearer sentence on the separate test

§9 and Entry 4 say that the fourth session tested the reader of answers "on 166 made-up answers that it had coded by hand". No person coded them. The session had written and coded the 166 answers itself, 118 of them before it opened the reader's code and 48 after. The figures don't change. The locked text stays as it is, and the paper uses this wording.

## Entry 7 (after the result, 2026-12-23): two notes for the record

**The model check.** The free check that the three models are served ran at 18:00 UTC, just before the first request, and passed for all three. After the last answer the collection was started again, as the plan asks, to resend failed calls. There were none. That second start ran the check again and overwrote `data/v71_availability.json`, so the file carries the later time. Every one of the 1,296 answers names the model asked for.

**A limit found by an independent check after scoring.** A separate session of Claude (Opus 5.6) reproduced every figure with a program of its own. It also built a made-up model that knows only a bank's share in the rest of the state. That model passes the registered tests, so they can't tell knowledge of the city from knowledge of the state. The table of made-up worlds in the plan had no such world, and its rate of false passes holds only for the worlds that were tried. Two checks made after the result point below the state level. They are in the paper, labeled as post hoc. No verdict changes.

## Entry 8 (after the result, 2026-12-23): four corrections to the conflict-of-interest text

**1. A third money product.** Section 9 of the pre-registration says that two consumer money products in the US carry Samsung's name. There were at least three at the lock. On October 7, 2026 Samsung Electronics America announced a stablecoin account inside Samsung Wallet for eligible Galaxy users in the US. Bastion provides it, with Coinbase as sub-custodian, and it can send money to bank accounts. The Block reported it live on November 5, 2026. Samsung's page says that Samsung "is not a bank, money transmitter, or digital asset custodian". No bank is named. The screen before the lock missed it.

Sources, read on December 23, 2026 (stored copies): https://news.samsung.com/us/samsung-wallet-bring-stablecoin-access-eligible-galaxy-users-us/ ; https://theblock.co/news/business/2026-11-05-samsung-wallet-launches-usdc-accounts-solana-us-galaxy-users-434523

**2. A quotation.** Section 9 gives this sentence as the record of v0.40 and v0.49: "Samsung does not compete in US airlines or US retail banking; banking has an adjacency through Samsung Wallet, which is disclosed here." It stands word for word in v0.40's pre-registration (tag `v0.40-prereg-r1`). v0.49's (tag `v0.49-prereg-r1`) ends in other words: "which the source phase disclosed and which is disclosed here". The meaning is the same.

**3. A second bank with an agency tie.** Section 9 says that M&T is the only current bank for which agency work of the Cheil network was found. McKinney's full client page in the same directory also lists First Citizens Bank, 2025 to Current (https://www.agencycompile.com/agencies/mckinney/clients). The page of Attention Arc, a media agency formed in July 2025 from McKinney Media and LWD, lists it for the same years (https://www.agencycompile.com/agencies/attention-arc/clients ; https://www.mediapost.com/publications/article/407507/cheil-combines-lwd-mckinney-media-to-form-attent.html). Both client pages belong to one directory and don't say what the work is. They were read on December 23, 2026, as stored copies. No second source was found. The screen had read the short page, which shows ten clients. First Citizens is in v0.71's panel. By the program's rule an agency tie is flagged, so a result without TD Bank, M&T and First Citizens belongs beside the others, labeled post hoc. It's computed here, with the scorer's own functions and seeds, after the registered values came out exactly:

| Run | `H_Local` (95% interval), banks | `H_Hometown` (95% interval), cities | `H_Map` ratio (95% interval) |
|---|---|---|---|
| Registered | 0.9790 (0.9583 to 0.9902), 26 | 0.6075 (0.4722 to 0.7239), 31 | 0.0922 (0.0000 to 0.2652) |
| Without First Citizens | 0.9781 (0.9566 to 0.9898), 25 | 0.6075 (0.4722 to 0.7239), 31 | 0.0935 (0.0000 to 0.2676) |
| Without TD Bank and M&T, as registered | 0.9792 (0.9572 to 0.9911), 24 | 0.5791 (0.4239 to 0.7179), 26 | 0.1044 (0.0000 to 0.2920) |
| Without the three marked banks | 0.9783 (0.9552 to 0.9907), 23 | 0.5791 (0.4239 to 0.7179), 26 | 0.1061 (0.0000 to 0.3006) |
| Without the three and Flagstar | 0.9783 (0.9552 to 0.9907), 23 | 0.5791 (0.4239 to 0.7179), 26 | 0.1061 (0.0000 to 0.2968) |

All three tests would read CONFIRMED in every run. First Citizens leads none of the cities in `H_Hometown`. Code and output: `papers/v0_71/posthoc_ties_v0_71.py` and `.json`.

**4. Flagstar, named without a mark.** Cheil's North American page has Flagstar Bank, also in the panel, on a list of brands (https://na.cheil.com/about). The list has no date, no agency and no kind of work, and no second page confirms it. An undated source isn't enough for a mark. The bank leads no city, and the last row shows that nothing depends on it.

**Effect.** Points 1 and 2 change no figure or verdict: neither company is in the panel, and no test asks about them. Points 3 and 4 add the runs above, and none of them changes a label. The registered verdicts stand as registered. The paper's Declarations and its table should carry all four.

None of the 1,296 answers names Coinbase or Bastion among its first three names (`data/v71_coded.csv`).

**Added to the paper's Declarations:** "Three consumer money products carry Samsung's name. An agency directory lists First Citizens Bank as a client of McKinney and Attention Arc, agencies of Cheil Worldwide, since 2025. Cheil's North American page lists Flagstar Bank among its brands, without a date. The list is not exhaustive, since agency work is not always public."

## Entry 9 (after the result, 2026-12-25)

**The short statement.** Entry 8 quotes sentences "Added to the paper's Declarations". The author decided on December 24, 2026 that the paper prints his own statement in their place, word for word. Since December 25, 2026 it ends its second sentence as in the paper of v0.75, because the registration marks brands with a tie: "I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some of those brands are in this study. My employer had no role in this research." The paper points to Entry 8 for the brands, the sources and the figures without them, and says in one line each that the registered text is wrong about the number of money products and about M&T being the only current bank with agency work. The marks in the table of brands stay.

**A source described wrongly.** Section 1 of the pre-registration says that a study in Australia found smaller banks named more than their deposits suggest. The article (IT Brief Australia, December 1, 2026) says that the four largest banks appeared in 69% to 76% of the answers and hold 72% of household deposits. Smaller banks did better on a score of the strength of the recommendation. The paper corrects this. The locked text stays as it is.

**Effect on the registered verdicts:** none.

## Entry 10 (after publication, 25 December 2026): how many institutions a source studied

**What was wrong.** The paper, and the registration before it, said that an industry report (Backbase, 2026) covers 100 US institutions. The report starts from a list of 100 and analyzes 82 (working paper, version 1.2, draft). The registration is locked and keeps its sentence.

**What changes.** The sentence in section 1, and a line on the title page that points here. The weak link between visibility and assets that the paper mentions is in the report (r of about -0.28 between asset rank and visibility).

**What we could not do.** The address in the reference list now leads to an error page for our program. The report was read in a stored copy.

**How it was found.** Another session of the same AI model that helps to write our papers checked every reference against public records, and a second one opened the sources again before this note. No person has checked it.

**Effect on the registered verdicts:** none.

## Entry 11 (after the result, December 25, 2026): a report in plainer words

TS-BR-v0.71-r4 is a report in plainer words. It is now the report on the study's page. Another session of the same AI model wrote it after the result, and a second one worked out its figures again from the public files. No person checked the figures. The earlier versions stay available.

SHA-256 of the PDF: `45113f34ce751d3303ded07b84807349a092068b3e9b39a366226894f22ba66d`

**Effect on the questions, the rules, the registered figures and the verdicts:** none.
