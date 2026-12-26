# v0.68 (same day, same settings): DEVIATIONS

Every change after the lock gets an entry with its date, whether it was made before or after the data it touches, its cause, and its effect on each verdict.

## Entry 0 (ex ante, 2026-12-22)

### Part A. Conflict-of-interest handling

**Carried forward.** The study asks again the 30 category questions of v0.19 to v0.23 and adds no brand. The full declaration is §8 of the pre-registration.

| Item | Text of record | Source |
|---|---|---|
| Headphones, AKG and Denon | AKG removed from the short list and Denon substituted before the v0.19 lock, because AKG belongs to a Samsung subsidiary | `osf/v19/PRE_REGISTRATION_v0_19.md` §2.3 and Declaration of interest |
| Headphones, correction of 2026-11-10 | "Denon [...] has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025 [...] the v0.19 headphones registry therefore includes one Samsung-group brand." | v0.45 pre-registration §8, tag `v0.45-prereg-r1` |
| Cars, tier-2/3 supply | Harman International (audio systems), Samsung SDI (battery cells), Samsung Display (infotainment); non-competitive; no operational restriction on registry composition | v0.22 Declarations; v0.22 DEVIATIONS Entry 0, Part B |
| Supply ties found since (Tesla, Hyundai) and agency ties (Chevrolet, BMW, Bentley, Jack Daniel's, Eucerin) | Disclosed; non-competitive or agency only | v0.64 pre-registration §9, tag `v0.64-prereg-r3` |

**In this study.** The six brands with an ownership or agency tie stay in every test, and the primary result is also reported without them. The employer's group sells headphones, so the result without that category is reported too. No outcome ranks a brand or a vendor. The author gains from a FALSIFIED result, because scores comparable across models are easier to sell. A CONFIRMED result has uses for him too (pre-registration §8). The rule and the code are public before the first call.

### Part B. The drafter's own hostile review of the first draft

This table describes the first draft. Entry 1 changed the points it lists under 1, 3, 4, 5, 8 and 10.

| # | Objection | What was done |
|---|---|---|
| 1 | "Across" and "again" could rest on different numbers of runs, and noise alone would then make a drop | Every correlation compares a round of three runs with a round of three runs, on one set of brands |
| 2 | The bar of 0.50 can't be reached if the same models agree with themselves at 0.57 | The primary test reads the drop, and the bar of 0.50 became secondary, always printed beside "again" |
| 3 | A weak "again" would hide any drop and read as "models don't matter" | FALSIFIED needs the whole interval under 0.20, and §7 puts a low "again" first in the report |
| 4 | The archive's best older set happens to be the one tested, so the test favors carrying over | Said in §1. The set follows from one rule (the larger served model per vendor), and four sets are reported |
| 5 | GPT-4o or Opus may vanish before or during collection | Stand-ins asked from the start, a free model-list check, a seat rule, and a last date before the shutdown |
| 6 | Longer answers now allowed to older models change them from what was published | That is the point of matching. The December 3 comparison (§3.3, item 1) shows how much it matters |
| 7 | The intervals ignore the choice of questions | Leave-one-question-out is reported, and §9 says it |
| 8 | Cost could pass the limit through Carbon's thinking, as in v0.66 | Carbon's thinking is in the estimate from 435 recorded answers, and the stop holds whatever happens |
| 9 | A single missing answer would remove a brand | It removes that question from that run for the three models, and nothing else |
| 10 | The author wants one answer | Declared in §8; no step after the lock needs his judgment, except going on past the $40 pause, and that decision is taken without sight of any code or score |

### Part C. Contingencies declared before any call

Using one of these is logged here before scoring: a stand-in taking a seat; an empty seat; a stopped model; the pause at $65; the stop at $90; a round that doesn't count; answers cut at the limit in more than 5% of a model's calls.

## Entry 1 (ex ante, 2026-12-23): independent review before the lock

**Who and how.** Two sessions of Claude Opus 5.6 that had not written the study reviewed it, the second taking over from the first. Each read the text, the code and the lock steps and used statistics of its own. They recomputed the archive's drops, reran the power simulation, made worlds of their own, tested the collector with stubs and read the prices on the vendors' pages. They made no call to any measured model. They are the same model as the drafter, so they may share its blind spots. No person took part. Three outside readings of the paper this study serves, and a request from the session that wrote that paper, were also taken into account.

**Timing.** Before the tag and before any answer. No locked rule changed.

| # | Finding | Change |
|---|---|---|
| 1 | `gemini-2.5-flash` is answered by another model: 142 of 142 answers on December 3 came from `gemini-3.5-flash-lite` (v0.48). The first draft missed it. The collection would have halted in its first round, for every model | Gemini 2.5 Flash-Lite holds Google's older seat. A one-prompt check of the served model, no older than 24 hours, is needed before the collection. A wrong model no longer halts the others if its seat can be filled |
| 2 | The first draft justified its bar of 0.20 with an archive drop of 0.33 to 0.46. Those figures belong to the ratio, and the primary measure is the score. **The archive was seen before the primary measure was settled.** On the score, eight older sets give 0.18 (−0.17 to 0.51) with a floor of a third of the answers and 0.26 (0.00 to 0.49) with this study's floor of a ninth, met on every side | §1 prints the archive's drop by measure and by set of brands. The bar is 0.10 and rests on simulation |
| 3 | With "again" as a plain mean, a generation that is only noisier than the other gave a false CONFIRMED in 72% and 88% of the reviewers' worlds | "Again" is the geometric mean, and FALSIFIED also needs it at 0.40 or more |
| 4 | An interval above 0 that ends below the bar met CONFIRMED and FALSIFIED at once | It has its own word, SMALL CHANGE |
| 5 | Two rounds left the primary test undetermined in most worlds with a moderate change | Four rounds: 2,520 calls. Pause at $65 and stop at $90, instead of $40 and $50 |
| 6 | No test of agreement question by question, although two models can name a brand equally often in answer to different questions and score 100 | `H_Model_Change_Item` on Fleiss' kappa, secondary, bar 0.15 |
| 7 | Measures were compared on different sets of brands; nothing showed how each follows the inclusion rate, how many points a score moves, how many brands are lost, or what the choice of questions adds to the uncertainty | §3.3, items 4 to 10, with no verdict. Gwet's AC1 and the mean absolute change of a score are among them |
| 8 | The text said that the archived answers behind the simulation had been coded again with this study's matcher. The file in the kit still held the old coding (265 of 4,032 values differed, one by 0.92) | The file was replaced and the simulation rerun |
| 9 | The simulation drew noisier answers than the archive holds (single runs agree at 0.35 against 0.47) | Calibrated, with a row for unequal noise |
| 10 | The text promised a count of answers cut at the limit and the scorer had none. Nothing said how a refusal counts | Cut answers are counted by model, and so are answers that name no listed brand, refusals among them. A refusal counts as naming no brand |
| 11 | The verdict file was written before the table of brands, so a crash in between would have blocked a second run | It is written last |
| 12 | A CONFIRMED result also has commercial uses, and nothing barred early use with clients | Declared in §8, with a rule against use before publication. The table marks the six brands with a declared tie |

**Kept, with the reason.** The score as the one primary measure, because it is the number whose comparability is in question and because a brand without a score has nothing to carry over. It wasn't chosen for the size of its drop: the ratio shows a larger one. Kappa covers more brands and would detect a modest change more often, and it answers another question, so it is secondary.

**Limits that stay.** No person reads the answers. In simulation an interval that draws the questions again as well is about one and a half times as wide, so the verdict holds for these 30 questions. A newest model that only lists more brands can move the score's order with no change in which brands it prefers: in the reviewers' world of that kind the primary test said CONFIRMED in 14%.

**Effect on verdicts.** None exists yet.

## Entry 2 (ex ante, 2026-12-23): a second reading of the reviewed text and code

**Who and how.** A third session of Claude Opus 5.6 read every change of Entry 1 against the code and rehearsed the whole study with made-up answers. It made no call to any measured model. It is the same model as the drafter and the reviewers. No person took part.

**Timing.** Before the tag and before any answer. No hypothesis, measure, bar, verdict rule, model or number of rounds changed.

| # | Finding | Change |
|---|---|---|
| 1 | The served-model check asked every model, also one that the vendor no longer lists. With GPT-4o gone it would have ended in an error, and GPT-4o mini couldn't have taken the seat as §2.2 says | A model that isn't listed isn't asked, and "not found" at the call counts as not served. Tested for GPT-4o gone, answered by another model, and failing for another reason |
| 2 | A new reading of the model list kept the date of an older served-model check | The date is removed, so the check has to be made again |
| 3 | §3.1 said that the ratio follows the number of mentions below six (−0.40 and +0.29) and not above. Those figures came from the published coding. Coded with this study's matcher they are −0.31 and −0.19 in the newest models' two waves and +0.17 in the older set, on 9 to 17 brands, and the older set has +0.27 from six mentions up | The sentence is gone. The reason for the score stays the one given first: it is the published number |
| 4 | §6 gave 0.35 and 0.47 for the agreement of single runs, also from the published coding | Recomputed: 0.28 as drawn, 0.43 once sharpened, against 0.47 and 0.42 in the record. The factor of 1.3 holds, so the simulation doesn't change |
| 5 | A name with a trademark sign attached ("CeraVe™") was missed | The sign is taken out before this study's matcher reads the text. The check on the fifth wave and the December file give the same codes as before |
| 6 | "All calls fall within 72 hours" wasn't exact, since a batch can end later than it was sent. The last date left little room before the first shutdown | The text says when requests are sent. The last one goes out by January 6, 2027, 23:59 US Central |
| 7 | "Leaving out each question" meant one question of every category at a time; "refusals counted by model" meant answers that name no listed brand | The text says what the code does |

**Effect on verdicts.** None exists yet.

## Entry 3 (ex ante, 2026-12-23): ties that §8 leaves out or describes wrongly

**Who and how.** A check of every conflict-of-interest statement in the program, finished on December 23, 2026, read public pages of the companies concerned, their stock-exchange reports and the press. It was made by a session of Claude, made by Anthropic, which is itself one of the companies in the table. The list isn't exhaustive, since supplier and agency work isn't always public.

**Timing.** Before the tag and before any answer. The conflict-of-interest declaration in §8 stays word for word, and this entry adds to it and corrects it. The paragraph of §8 on the model vendors was rewritten, because it said less than what is known.

| Subject | Tie | Public source and date |
|---|---|---|
| Anthropic, maker of Claude Opus 4.5 and Claude Fable 5.2 (both measured here) and of the Claude model that wrote this study | Samsung is an investor. Anthropic names it as a strategic infrastructure partner in its funding round. The Korean press says that Samsung Electronics took the stake and gives no amount. Samsung SDS, an associate company, resells Claude | Anthropic, May 28, 2026; Korea JoongAng Daily; Samsung SDS, September 15, 2026 |
| Alphabet, owner of Google (Gemini 2.5 Flash-Lite and Gemini 4 Carbon are measured here) | One of the five largest customers of Samsung Electronics. Samsung SDS is a Google Cloud partner | Samsung Electronics, third-quarter 2026 report; Korea Times, April 23, 2026 |
| OpenAI (GPT-4o, GPT-4o mini and GPT-6 Astra are measured here) | Samsung SDS resells ChatGPT Enterprise | Samsung SDS, December 23, 2025 |
| Cars: BMW, Cadillac, Ford, Polestar, Toyota, Volkswagen | Sound systems from Harman International. Mercedes-Benz has had them too (2013) | Samsung Newsroom, page without a date; Harman |
| Cars: BMW, Hyundai, Mercedes-Benz, Rivian, Lucid, Bentley | Batteries from Samsung SDI: contracts with BMW (2021 to 2031), Hyundai (2023), Mercedes-Benz (April 20, 2026) and Rivian (2021), an agreement of 2016 with Lucid whose present state wasn't found, and the battery of one Bentley model | BMW Group; Samsung SDI; TechCrunch; Lucid; US recall report, November 2025 |
| Cars: Chevrolet, Cadillac | A battery plant that Samsung SDI shared with General Motors, their owner, until August 11, 2026. The two still develop a battery cell together | Samsung SDI |
| Cars: Tesla, Hyundai | Tesla: chip contract of $16.5 billion with Samsung Electronics, July 2025 to December 2033. Hyundai: Samsung car processors, besides the batteries | Samsung Electronics, half-year 2026 report; Samsung Newsroom, June 7, 2023 |
| Skincare and makeup: Lancôme, SkinCeuticals, La Roche-Posay, CeraVe, Maybelline, L'Oréal Paris, NYX, Giorgio Armani Beauty | A past tie. Hotel Shilla, a Samsung affiliate, held 30% of a company formed with L'Oréal, which owns these brands or makes them under license, from 2022 until January 2025 | L'Oréal Korea, November 2022; SBS Biz, January 2025 |
| Premium spirits | Hotel Shilla's duty-free shops sell spirits. No brand is singled out | Hotel Shilla's business |
| Studies of this kind | Cheil Worldwide, a Samsung affiliate, sells AI-visibility services | Mobile Marketing, August 4, 2025 |

**Two corrections to §8 and to Entry 0, Part A.** Samsung SDI is called a subsidiary. Samsung Electronics held 19.4% of its ordinary shares on September 30, 2026, so it is an associate. Harman International and Samsung Display are subsidiaries. And the car ties are said to be with "several registry brands" and two more found since. The table shows that at least 13 of the 24 car brands have or had one. The source phase also names Porsche. No car brand in the registry belongs to the group, and the group sells headphones, as Entry 0 says.

**What changes in the study.** No question, brand, model, setting, bar or rule changes. The locked table of brands marks six brands (`declared_tie`). Before any table is published, the other brands named here are marked too.

**Declared now, before any answer, with no verdict.** Two more readings of the primary drop:

1. **Without every brand named in §8, in Entry 0 or in this entry:** Denon, Eucerin, Jack Daniel's, the eight brands of the skincare and makeup row, and BMW, Bentley, Cadillac, Chevrolet, Ford, Hyundai, Lucid, Mercedes-Benz, Polestar, Porsche, Rivian, Tesla, Toyota and Volkswagen. That leaves 87 of 112 brands. Same statistic, interval and seed as the primary test.
2. **Without each vendor in turn:** its older and its newest model leave together, so each round has two models. The ratio is taken over two models, and the floor is four mentions of 36, which is one in nine as before.

Their code is committed before the scorer runs. Neither replaces a registered result. If one of them points another way than the primary test, the paper says so next to the verdict.

**Effect on verdicts.** None exists yet.

## Entry 4 (ex ante, 2026-12-23): what was written before the first request

**The texts for every outcome.** The paper, the report and the site page have wording for each registered outcome, written while no answer existed. They are on the local branch `v0.68-paper`: first commit `e8f5ef23069179ecb7edd06ba15f0d363e455092` (2026-12-23 13:47 UTC), then `94eb51c972f36523b0a9ef27623a978e2960f399` (13:51 UTC). The branch is published with the paper. The hashes are recorded here so that anyone can check that the wording came first.

**Two registered re-analyses read this study's answers.** Both cost nothing, and both were tagged and anchored on GitHub before the first request here:

| Study | Question | Tag and commit | Anchor (UTC) |
|---|---|---|---|
| v1.38 | Do brands that stood on a model's longer list, but were seldom named, get named more often in this study? | `v1.38-prereg-r1`, `41e153fa` | 2026-12-23 14:15:02 |
| v1.39 | Do the jumps between older and newer models seen in the archive come back when both are asked on the same day with the same settings? | `v1.39-prereg-r1`, `f2f076fa` | 2026-12-23 14:25:19 |

They use this study's own codes and change nothing in it: no question, brand, model, setting, bar or rule.

**Effect on verdicts.** None exists yet.

## Entry 5 (after the result, 2026-12-23): four brands with agency ties that §8 and Entry 3 leave out or describe in part

**Found.** Agencies of the network have worked for Cetaphil, Sennheiser, Volkswagen and L'Oréal Paris. Entry 3 names the last two for other ties.

**The rule.** The program marks agency work "past or present". Work counts if any of it was done after the agency joined the group, with no age limit, and an undated source isn't enough for a mark. The agencies below belong to Cheil Worldwide's network. Cheil Worldwide is a company in which Samsung Electronics holds shares.

| Brand | Tie | Public source, read on December 23, 2026 |
|---|---|---|
| Cetaphil | Barbarian was named its global digital agency of record in November 2020. Cheil has held a majority of Barbarian since December 2009. A directory lists Galderma, the brand's owner, as a client of McKinney, 2025 to current, with no product named | https://lbbonline.com/news/barbarian-wins-global-cetaphil-digital-business ; https://www.mediapost.com/publications/article/358023/cetaphil-taps-barbarian-as-global-digital-agency.html ; https://www.newswire.ca/news-releases/cheil-worldwide-acquires-the-barbarian-group-539050821.html ; https://www.agencycompile.com/agencies/mckinney/clients |
| Sennheiser | McKinney, in the group since August 2012, led a campaign for its headphones in September 2014 | https://prnewswire.com/news-releases/let-your-ears-be-loved-sennheiser-launches-a-multi-channel-consumer-campaign-starring-the-new-urbanite-headphones-274917361.html ; https://www.aaaa.org/cheilworldwideappointsmckinneyceobradbrinegartoadditionalroleofceoofcheilinnorthamerica/ |
| Volkswagen | Cheil has worked for the brand in China since 2018 and in the Middle East since about the start of 2020 | https://campaignasia.com/article/cheil-greater-china-gears-up-for-volkswagen/448591 ; https://campaignme.com/cheil-mena-wins-volkswagen-middle-east-and-new-balance-accounts/ |
| L'Oréal Paris | Cheil's office in India won shopper marketing for one hair color line in April 2013 | https://www.afaqs.com/news/advertising/37334_cheil-india-wins-disney-and-loreal-paris-shopper-marketing-mandate ; https://www.campaignindia.in/article/cheil-to-handle-shopper-marketing-and-digital-campaigns-for-disney-loreal/418532 |

**Computed after the result, post hoc, without a verdict.** The difference on Consistency (`H_Model_Change`), with the scorer's own functions, interval and seed. The registered value came out exactly first.

| Run | Brands | Difference | 95% interval |
|---|---|---|---|
| Registered | 51 | 0.4274 | 0.1938 to 0.6831 |
| Without the four | 47 | 0.4469 | 0.2029 to 0.7219 |
| Without the six, as registered | 47 | 0.4097 | 0.1801 to 0.6626 |
| Without the six and the four | 43 | 0.4231 | 0.1820 to 0.6833 |
| Without every tie of Entry 3 | 32 | 0.4249 | 0.1934 to 0.6224 |
| Without every tie of Entry 3, Cetaphil and Sennheiser | 30 | 0.4522 | 0.2034 to 0.6514 |

The five tests keep their labels in every run: CONFIRMED, MARGINAL, CONFIRMED, CONFIRMED, CONFIRMED, in the order `H_Model_Change`, `H_Carry`, `H_Model_Change_Item`, `H_Model_Change_Ratio`, `H_Inclusion_Carry`. Code and output: `papers/v0_68/posthoc_ties_v0_68.py` and `.json`.

**Added to the paper's Declarations:** "Barbarian, an agency of Cheil Worldwide, was named global digital agency of Cetaphil in November 2020. An agency directory lists Galderma, Cetaphil's owner, as a client of McKinney, also part of Cheil, since 2025. McKinney made a campaign for Sennheiser in September 2014. Cheil has worked for Volkswagen in China since 2018 and in the Middle East since about January 2020. Cheil's office in India won shopper marketing for one L'Oréal Paris product line in April 2013. The list is not exhaustive, since agency work is not always public." The paper's table marks the four.

**Why it was missed.** The screens before the lock read lists of current clients, some of them short. Work that had ended, work in other countries and work reported only in the trade press wasn't on them.

**What changes.** No question, brand, model, bar, seed or rule. The locked files stay as they are. Report r2 carries a dated note.

**Limits.** Agency work isn't always public, so there may be more ties. The pages were read through a web reading tool, many as stored copies.

**Who.** Sessions of Claude (Opus 5.6), from public pages, on December 23, 2026. A second session read the sources again and computed the figures with its own code. No person has checked them.

**Effect on the registered verdicts:** none.

## Entry 6 (after the result, 2026-12-25)

**The short statement.** Entry 5 quotes sentences "Added to the paper's Declarations". The author decided on December 24, 2026 that the paper prints his own statement in their place, word for word. Since December 25, 2026 it ends its second sentence as in the paper of v0.75, because the registration marks brands with a tie: "I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some of those brands are in this study. My employer had no role in this research." The paper points to Entry 5 for the brands, the sources and the figures without them. The marks in the table of brands stay.

**Effect on the registered verdicts:** none.

## Entry 7 (after publication, 25 December 2026): what one source says about its settings

**What was wrong.** The paper said that a company page on a newer model "gives no settings" (Robinson, 2026, https://www.evertune.ai/resources/insights-on-ai/chatgpt-gets-pickier-gpt-5-4-mini-recommends-37-percent-fewer-brands). It does give some. The page says that about 220,000 prompts in nine categories were put to GPT-5 mini and GPT-5.4 mini, with the models answering from what they know and without search results. It gives no test dates and no interval.

**What changes.** The sentence in section 1, and a line on the title page that points here. `after_v0_68.py` and `CHANGES_AFTER_RESULT.md` keep the earlier wording as a record.

**How it was found.** Another session of the same AI model that helps to write our papers checked every reference against public records, and a second one opened the sources again before this note. No person has checked it.

**Effect on the registered verdicts:** none.

## Entry 8 (after the result, December 25, 2026): one company at a time

`H_Carry` for Presence, 0.82 (0.72 to 0.88), is for the average of three models. Each older model against its successor, 112 brands, brands drawn again inside each category: Claude 0.90 (0.81 to 0.94), Gemini 0.66 (0.50 to 0.78), GPT 0.60 (0.43 to 0.74). Without Claude the average is 0.69. The interval printed in the paper draws brands again and keeps the models fixed.

**Effect on the verdicts:** none.

## Entry 9 (after the result, December 25, 2026): a report in plainer words

TS-BR-v0.68-r4 is a report in plainer words. It is now the report on the study's page. Another session of the same AI model wrote it after the result, and a second one worked out its figures again from the public files. One or more sentences on the later checks were added after that. No person checked the figures. The earlier versions stay available.

SHA-256 of the PDF: `aa7d9ddef248a59ddf6a92848640daa244364c696e9f1466f6029872e92e501d`

**Effect on the questions, the rules, the registered figures and the verdicts:** none.
