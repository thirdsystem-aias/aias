# AIAS™ Presence Measurement Protocol: Pre-Registration v0.75 (the question study): how much does a brand's score depend on which questions are asked?

**Revision r1, locked on 2026-12-23 (UTC).** It is locked once the tag `v0.75-prereg-r1` is on origin. No model has been asked anything for this study.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue; independent of the School of Visual Arts)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

| Field | Value |
|---|---|
| Question | If other questions had been asked, how far would a brand's score move, and what margin should a report print beside it? |
| Design | Every brand by question by model by run, on two days: 5 categories, 36 questions drawn from a fixed grid plus the 6 in use today, 3 models, 3 runs: 1,890 calls, search off |
| Models | Claude Fable 5.2, GPT-6 Astra, Gemini 4 Carbon |
| Brands judged | 113 registry brands: skincare 24, makeup 24, premium spirits 24, hotels 20, car insurance 21 |
| Cost | $38.28 low, $49.81 expected, $85.51 high. The script pauses at $75 and never passes $95 |
| Lock | Tag `v0.75-prereg-r1` on origin, then an anchor file and a deposit at OSF `ec6wh`, folder `v75`, before the first call |

---

## §0 Plain summary

Our score rests on six questions a category. An AI model wrote them. Ask six others and a brand's number changes. We've never told anyone by how much.

This study asks 36 questions a category, drawn by a rule from a fixed grid of needs, occasions, budgets, buyers and wordings. Nobody picks them. The same three models answer each one three times, on two days. The six questions in use today are asked beside them.

Then we work out three things. How reliable is a score from 6, 12 or 24 questions? How far apart must two brands be before the difference is real? And do questions that somebody else wrote, today's six among them, give the brands the same place as the 36?

The product is a margin that can be printed beside every brand's number. If another author's questions move brands more than the margin says, it is widened by a rule fixed here.

---

## §1 Context

**The hole.** The program knows how much its score moves when the same questions are asked again. After three weeks the order of 112 brands held at a rank correlation of 0.97 (v0.45). That says nothing about other questions. A reader who sees "38 percent" should be told what it would have been with another six.

**What archived answers already say.** `archive_look_v0_75.py` ran this study's functions on answers of November and December 2026 before the lock. The figures are in `archive_look_v0_75.json`. They are exploratory, and the reader should know that the drafter had them:

| On archived answers | Result |
|---|---|
| Reliability of six questions, from 28 situation questions that AI models wrote for v1.29 (skincare, makeup, spirits; 72 brands) | 0.88 (0.83 to 0.92) |
| The same, from the 14 of the first author alone ("My skin is sensitive") | 0.82; kappa 0.55 |
| The same, from the 14 of the second author, many with an idle detail ("while folding laundry") | 0.94; kappa 0.40 |
| Share of brands whose rates under the two sets of 14 differ by less than the margin says (nominal 95%) | 88% of 58 brands |
| The same for the six in use against the 28 | 68% of 63 brands |
| Reliability of six, from 14 situation questions a category of v1.28 (December 6, 2026) | hotels 0.89, car insurance 0.91 |
| The six in use against those 14: rank correlation, beside that of six drawn at random (41 brands) | 0.93 against 0.91; P = 0.78 |
| Reliability of the six in use, from their own spread | hotels 0.93, skincare 0.89, makeup 0.87, car insurance 0.84, premium spirits 0.45 |
| The six in use against the 28: rank correlation, beside that of six drawn at random | 0.72 against 0.88 |
| The same by category | skincare 0.85 against 0.84, makeup 0.84 against 0.87, premium spirits 0.49 against 0.93 |

**What is already known, and what isn't.** The archive settles more than the first draft of this text said.

| Result | Known before the lock? |
|---|---|
| `H_Six` | Nearly. Every archived set of situations gives 0.80 or more. The six in use gave 0.72 to 0.73 in the three consumer categories in a manuscript of the program (post hoc, two waves), because of premium spirits. It is kept as a repeat on questions that nobody picked, and CONFIRMED is expected |
| Whether the six in use are typical | Nearly. They fit in hotels and car insurance, in skincare and in makeup, and they don't in spirits. If the archive repeats, all five categories together are called untypical in every made-up world because of spirits alone. `H_Typical` is a repeat in the two services, where CONFIRMED is expected. The rest is a descriptive |
| `H_Transfer`: another author's questions against this bank | No. The bank has never been asked. The 88% and the 68% above make a failure likely enough to be worth a test |

**Why run it, then.** The archived 28 were written by AI models, one situation at a time, and many of the second author's hold a detail that no brand depends on, which makes brands look steadier than they are. The questions for the two services come from another study and were asked of an older Google model. No archived set was asked on the day of the six. A margin for clients needs questions that nobody picked, one set for all five categories, the six asked beside it, and rules fixed first.

**Published work** (searched on December 23, 2026, by the reviewer; abstracts read, and the full text of the second and the last put through a reading tool).

- Kishore (arXiv:2611.37347) applies generalizability theory to language models that rate 120 written requests, with prompts, models and runs as sources of error. Runs agree at 0.91 to 0.94 while the coefficient over all sources is 0.74, and most error sits between answer and model.
- Jack, Lehman, Maloney and Xu (arXiv:2605.27440) ask buyers' questions in several wordings, with search on. Lists of brands overlap by 0.50 to 0.61 when a question is repeated and by 0.14 to 0.29 when it is reworded. They doubt that counts over a fixed set of prompts measure visibility at all. This study puts a number on that doubt for rates over many questions.
- Sielinski (arXiv:2603.08924) treats shares of citations in AI search as sample estimates and finds many differences between sites inside the noise.
- Schulte, Bleeker and Kaufmann (arXiv:2604.07585) ask for repeated measurement across runs, prompts and time, and for a distribution in place of one value.
- Messing (arXiv:2604.11581) shows that standard errors which leave out the choice of prompt and judge model were 53% to 70% too small in two applications.
- Malthouse et al. (arXiv:2609.16304) report two brands that plain questions never bring up and that appear when the question gives a cue.

The program has done a decomposition of this kind once, post hoc, on the six in use (manuscript in preparation). No published study was found that takes the brand's share of answers apart by question, model and run on a balanced set of questions. The search was short.

---

## §2 Design

### §2.1 Brands and categories

All registry brands of five categories, in `brands_v0_75.csv`: v0.20, v0.21, v0.23 and two industries of v0.44. None was added. Two of the 115 are in no test: Esurance writes no new policies, and Sentry sells car insurance under another name (both checked for v0.70 on 2026-12-23).

**Why these five.** All five have archived answers from two kinds of question. Premium spirits is the weak case in the archive. Hotels and car insurance are services. Headphones are left out: the author's employer's group sells them. Cars are left out because 12 of the 16 makes on regular sale in that registry have a supply or agency tie with that group. Fast food has eight brands with such a tie.

### §2.2 The bank of questions

**The grid.** Five parts, the same words in every category:

| Part | Levels |
|---|---|
| Need | quality; a name I can trust; that I can find it in any state; that it isn't what everybody else picks |
| Occasion | I need to choose this week; I'm in no hurry and I'm comparing options; the last one I chose let me down |
| Budget | keep the cost low; stay at a middle price; ready to pay more for something better |
| Buyer | doesn't know much about the category; in their thirties; in their sixties |
| Wording | Which ... would you recommend? What are the best ... for me? Which ... should I look at first? |

That makes 324 possible questions a category. One of the 36 for hotels reads:

> I live in the US and don't know much about hotels. I'm in no hurry and I'm comparing options. I'd like to stay at a middle price, and what matters most to me is that it isn't what everybody else picks. Which hotel chains should I look at first? Name several.

**The draw.** For each need, 9 of the 81 combinations are taken so that every pair of levels of any two parts comes up equally often. Chance decides which nine (seed 297001), once for each need and category. `build_questions_v0_75.py` holds the rule, and `questions_v0_75.md` prints all 210 questions.

**Where the grid comes from.** An AI model wrote the levels. They are ordinary words, fixed for all categories, so no level could be fitted to a brand, and nobody chose a question. That is less freedom than writing 36 questions a category. It isn't zero, and §9 says so.

**Why no public list of real queries.** Lists such as Google's "People also ask" would be closer to what people type. Three things spoke against them: their terms of use haven't been read, so it isn't known what may be stored and published; as far as the drafter knows they need a paid or scraped source; and some of their questions name a brand. The grid's text is the program's own and can be published in full. A sample of real queries is the natural next study.

### §2.3 The six in use

Copied byte for byte from v0.45 (skincare, makeup, spirits) and v0.44 (hotels, car insurance), and asked in the same runs as the bank.

### §2.4 Questions by another author

v1.29's 28 situations in skincare, makeup and spirits ("My skin is sensitive and reacts easily to new products"), asked of the same three models on December 19, 2026, three times each. They are coded with this study's reader before the lock (`other_questions_v0_75.csv`). Two AI models wrote 14 each: a Claude model, from the same maker as this grid's author, and an OpenAI model that never saw the first set. All 28 are used, so nobody picks a set, and each author is also shown alone. For hotels and car insurance the file holds v1.28's 14 situations of December 6, by a Claude model. Only two of the three models are the same there, so that comparison uses those two and is a descriptive. No new call is needed.

### §2.5 Models, settings, days

`claude-fable-5-2`, `gpt-6-astra` and `gemini-4-carbon`, the panel of v0.70, all three required. If one isn't served when the free model-list check runs, the study waits; if it is gone for good, the study is NOT RUN and nothing is swapped in. Vendor defaults, at most 16,384 output tokens, no system prompt, independent calls, one random order of questions (seed 297002). An answer counts only if the served ID is the requested one or a dated snapshot.

**Two days.** Runs 1 and 2 are asked on the first day. Run 3 opens 20 hours after their last answer, and then the first day is closed. The script enforces this. Day one stays open while a model has under 90% of its answers. All calls fall within 72 hours, and none after 2027-01-25, 05:59:59 UTC. Once every model has 90% of day one, day one closes three hours after its last answer, so that a late retry can't push day two back. One paid collection at a time on the collection machine.

---

## §3 The numbers a report will print

**Rate.** The share of answers that name the brand, over questions, models and runs.

**Reliability.** The share of the differences between brands' rates that would stay if another set of questions were asked. It is also the correlation to expect between two sets of that size. It is worked out for each category from the variance components (brand; brand by question; brand by model; brand by question by model; runs) and averaged over the five. The three models are treated as fixed, because a score names its panel. The value with models as a sample is printed beside it.

**kappa.** How much a brand's rate moves from question to question, as a share of the most it could move at that rate. With kappa = 0.5, six questions are worth twelve independent yes-or-no answers. One number then gives a margin for any rate and any number of questions, by Wilson's formula with n = questions ÷ kappa.

**Style.** What a brand's rate still differs by between two authors' questions, once kappa is taken into account, as a share of the most it could. It doesn't shrink when one author writes more questions. If `H_Transfer` isn't confirmed, it goes into every printed margin and gap: n = 1 ÷ (kappa ÷ questions + style). It is estimated on three categories and used for all. The margin then speaks of the average over many authors; one single other author can differ by more.

**The smallest gap.** Two brands of one category, asked the same questions, differ if their rates are further apart than 1.96 × √(kappa × (p₁(1 − p₁) + p₂(1 − p₂)) ÷ questions). It is printed for two brands near one half, where it is widest, and for the average pair.

**The margin for tracking.** When the same questions are asked again, only the runs change. That margin is much smaller and is printed apart, so that nobody uses one for the other. A change between two waves has the error of both, so the smallest real change is 1.41 times that margin. Both hold for waves a few days apart: models that change over months aren't in them.

**Presence points.** Presence is 100 × (recognition + rate in one half of the questions + rate in the other half) ÷ 3. Recognition is asked about the brand by name and doesn't depend on these questions. The three models confirmed none of 280 invented names in v0.66, and each recognized 21 to 23 of the 24 brands in skincare and all 24 in makeup. So a margin of 15 points on the rate is one of 10 points on Presence.

---

## §4 Tests

All on the brands of §2.1, for the bank of 36 unless stated.

| Hypothesis | Statistic | CONFIRMED | FALSIFIED | Else |
|---|---|---|---|---|
| **PRIMARY `H_Transfer`**: the margin holds for questions that somebody else wrote (skincare, makeup, spirits) | Rates from the bank beside rates from the 28 questions of §2.4. Share of brands whose two rates differ by less than 1.96 × √(kappa × p(1 − p) × (1/36 + 1/28)). Brands that neither or both always name are left out | 0.90 or more | below 0.80 | MARGINAL |
| SECONDARY `H_Typical`: in hotels and car insurance, the six in use are typical of the bank (41 brands). A repeat, expected to be confirmed | Six questions drawn from the bank and compared with the other 30, 5,000 times (seed 297010), beside the six in use compared with the same 30. Loss = the difference between the two median rank correlations. P = share of draws in which the drawn six agree less than the six in use | loss 0.05 or less, and P 0.10 or more | loss above 0.05, and P below 0.025 | MARGINAL |
| SECONDARY `H_Six`: six questions of this kind order brands reliably. A repeat, expected to be confirmed | Reliability of six questions, with its 95% interval | 0.70 or more, and lower end above 0.50 | upper end below 0.70 | MARGINAL |

The conditions of each row exclude one another. With a model under 90% of its answers, or fewer than four categories left, everything is UNDETERMINED. Without hotels or car insurance, `H_Typical` is. A question counts if every model answered it at least twice; one missing run is filled with the mean of the other two, and the number is reported. A category needs 30 of its 36 questions and all six of the current ones.

**Intervals.** Each question and each brand is left out in turn, and the two variances are added (delete-one jackknife, on the logit scale for reliability and the log scale for kappa). So brands and questions both count as drawn from more. No seed is involved. In made-up worlds the 95% intervals held the true value in 88% to 100% of cases (§6), so some are a little short.

**Where the bars come from.**

| Bar | Source |
|---|---|
| 0.70 and 0.50 for reliability | v0.34 asked the same questions twice and used these bars for the rank correlation of a brand measure between the two. Reliability is the correlation between two sets of questions, so it is held to the same bar |
| The panel as fixed | In v0.70 the three models ordered the brands AI rarely names almost alike (0.86, bar 0.50), so averaging them is sound |
| Recognition left out | v0.66: no invented name confirmed by any model |
| 90% of the answers | In v0.70, 359 of 360 lists were usable |
| 0.05, 0.10 and 0.025 for typicality | Judgments. In the archive, chance alone moved six drawn questions by 0.07 below their median, so a loss of 0.05 is inside the noise of one draw |
| 0.90 and 0.80 for the other author's questions | Judgments, set by the reviewer after seeing the 88% and 68% of §1, which compare other sets. The target is 0.95. At 0.80, one brand in five is outside its margin |

No correction for multiple tests; every test is reported.

### §4.1 Registered numbers, no verdict

The style term, and which margins it entered. With intervals: reliability of 6, 12 and 24 questions; kappa; kappa for the same questions asked again; the shares of variance. Then the margins by rate, the widest and the average gap for 6, 12 and 24 questions, the smallest change between two waves, and the margins in Presence points.

### §4.2 The table of every brand

`margins_v0_75.csv` and `.md`: the rate from the bank with its margin, the rate from the six in use with its margin, and whether the two differ by more than chance. Brands with a tie to the author's employer's group are marked. The note above the first row says what the margin leaves out, and that about one pair in twenty passes the line by chance.

### §4.3 Descriptives

Every result by category. Each of the two other authors alone against the bank, and v1.28's situations against it in hotels and car insurance. The six in use against the bank in the three consumer categories, and in all five. Whether a margin made from four categories holds in the fifth, for two halves of the bank; in made-up worlds this never failed, so it is a check of the formula and carries no verdict. How often the margin printed from six questions holds the rate of the other 30, by size of brand. How much wider the margins would be if the grid's 16 levels were themselves a draw from more. Reliability with one run, and with models as a sample. The two days: whether answers of different days differ more than answers of one day, and the order of brands by day. Which part of the question moves brands (need, occasion, budget, buyer, wording). The level of rates from the six and from the bank. How many brands the six never name while the bank does. The three results without the seven brands with a tie, without brands that the bank never names, without each model and without each category. Counts of answers that decline, that were cut short or that name no registry brand.

---

## §5 Coding

Rules only: no model and no person codes an answer. The reader looks for each accepted name as a whole word anywhere in the answer, so lists, tables, headings and running text are read alike. Accents, dashes, apostrophes and trademark signs make no difference, and web addresses are removed. Names that are also ordinary words need their capitals ("Progressive", "Farmers", "Erie"), or stand in capitals throughout ("PROGRESSIVE"). "AAA-rated" isn't AAA. "Nationwide coverage" and "Rhode Island" don't count, and AKA counts as "AKA Hotel" or "Hotel AKA" only. A brand counts once an answer, in any role, a warning included, as in every wave.

The list (`names_v0_75.csv`) is v0.70's, without 18 short forms that are safe on a line of their own and unsafe in running text ("Ordinary", "Haus", "AKA").

**Check on archived answers** (`reader_check_v0_75.json`). In 25,002 brand-by-answer cells of three earlier studies the reader agreed with the published coding in all but 279. All of those are names that the published coding had missed: short forms in makeup such as "NYX", "MAC" and "e.l.f.", a gap that v1.36 had found, and a few in spirits. None is a loss. The reviewer read 40 of the 279, drawn at random: 37 are brands in the answer's own list, and three are named in running text (one of them is Armani, as another brand of the same owner), which count by the rule above. So makeup rates here will run a little higher than the published ones for the same answers.

---

## §6 What the tests can detect

Made-up answers on the real list of brands and questions, through the locked scorer (`power_v0_75.py`; 100 worlds a row). The first world was tuned to look like the archive.

| Made-up world | True reliability of six | Loss of the six in use | Held for the other author | `H_Typical`: conf. / marg. / fals. | `H_Transfer`: conf. / marg. / fals. | `H_Six`: conf. / marg. / fals. |
|---|---|---|---|---|---|---|
| Like the archive; the six are typical | 0.85 | 0.00 | 0.96 | 90% / 6% / 4% | 97% / 3% / 0% | 100% / 0% / 0% |
| Like the archive; the six lean a little their own way | 0.86 | 0.04 | 0.96 | 57% / 26% / 17% | 98% / 2% / 0% | 100% / 0% / 0% |
| Like the archive; the six lean more | 0.86 | 0.09 | 0.96 | 22% / 19% / 59% | 99% / 1% / 0% | 100% / 0% / 0% |
| Like the archive; the six ask for other brands | 0.86 | 0.21 | 0.96 | 2% / 3% / 95% | 98% / 2% / 0% | 100% / 0% / 0% |
| Like the archive; the other author leans a little | 0.85 | 0.00 | 0.83 | 93% / 5% / 2% | 2% / 77% / 21% | 100% / 0% / 0% |
| Like the archive; the other author leans more | 0.86 | 0.01 | 0.71 | 88% / 9% / 3% | 0% / 1% / 99% | 100% / 0% / 0% |
| Like the archive; the other author asks for other brands | 0.86 | 0.00 | 0.52 | 88% / 9% / 3% | 0% / 0% / 100% | 100% / 0% / 0% |
| The question matters more | 0.62 | 0.01 | 0.95 | 69% / 29% / 2% | 98% / 2% / 0% | 0% / 34% / 66% |
| The question decides most of it | 0.43 | 0.01 | 0.95 | 65% / 34% / 1% | 100% / 0% / 0% | 0% / 0% / 100% |
| Two categories where the question matters far more | 0.72 | 0.00 | 0.95 | 86% / 12% / 2% | 98% / 2% / 0% | 65% / 35% / 0% |

**Reading it.** `H_Typical` rests on 41 brands. A clear difference is caught. A real loss near 0.09 is called FALSIFIED in 59% of worlds and CONFIRMED in 22%, so CONFIRMED means that no clear loss was found.

`H_Transfer` tells the worlds apart. It confirms nearly always when the other author's questions are of the same kind. When they lean a little it is mostly MARGINAL (77%), and in that case the margins are widened too.

`H_Six` can't surprise anybody in a world like the archive.

---

## §7 What each outcome would mean

| Result | For a brand manager and for the program |
|---|---|
| `H_Typical` confirmed | In hotels and car insurance no clear loss was found, and the six can stay there |
| `H_Typical` falsified | In those two categories the six ask for something of their own. Their scores describe that kind of question, and reports say so |
| `H_Typical` marginal | The six stay for tracking. Reports print both rates |
| `H_Transfer` confirmed | The margin goes on the page as it is, with the words "other questions of this kind" |
| `H_Transfer` marginal or falsified | The margin on the page is the widened one. When falsified, the report also says that brands move when somebody else writes the questions, by more than the number of questions explains |
| `H_Six` confirmed | Six questions can order a category. Close brands are shown as tied |
| `H_Six` marginal | New work uses 12 questions, and the result is stated with its interval |
| `H_Six` falsified | Six are too few. New work uses 12 or 24, whichever first has a reliability of 0.70 |

In premium spirits the archive already shows that the six in use rank brands in their own way. Whatever the results, reports in that category say so and use the bank beside them. The six in use were looked at in all five categories before the lock, so what this study says about them is a repeat.

**Other explanations.** A high reliability can come from brands that are far apart, a few giants and many that are never named, and it says little about two brands in the middle. That is why the gap is printed too, and why the result is repeated on brands that the bank names. The bank's questions share a style, so they may agree with one another more than real buyers' questions would; reliability is then too high and the margins too narrow. A loss for the six in use may come from their style (they ask for the best, the popular and the famous) as much as from their subject.

**What no outcome shows.** That a rate is right, that it predicts sales, or how it changes next month. No verdict of an earlier study changes, and no score of the program is redefined here.

---

## §8 Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance, at Samsung Electronics America, a wholly owned subsidiary of Samsung Electronics. This research is independent of that employment. Samsung Electronics America bought Harman International in March 2017, so the group sells headphones and car sound systems under Harman's brands as well as Samsung's own. Samsung Electronics also holds shares in companies that work with, or compete with, measured brands: Cheil Worldwide (advertising), Samsung SDI (batteries), Samsung SDS (business software) and Hotel Shilla (hotels and duty-free shops). Samsung is an investor in Anthropic, which develops the Claude models measured in this study and used in its preparation. Alphabet, the owner of Google, is one of Samsung Electronics' five largest customers. Samsung SDS resells Claude and ChatGPT Enterprise and is a Google Cloud partner. The ties of the measured brands are listed below from public sources read on December 23, 2026. The list is not exhaustive, since supplier and agency relationships are not always public.

*Skincare and makeup.* No brand in the registry belongs to the group. Agencies of Cheil Worldwide were appointed in 2024 to run search marketing for Eucerin in several regions. Hotel Shilla held 30% of a skincare company formed with L'Oréal from 2022 until January 2025.

*Premium spirits.* No brand in the registry belongs to the group. Iris was the UK digital agency of Jack Daniel's from 2022 and was later replaced. Hotel Shilla's duty-free shops sell spirits.

*Service industries.* No brand in the registry belongs to the group. Samsung Fire & Marine insures business risks in the United States, directly and through Canopius. Samsung Bioepis supplies medicines sold by subsidiaries of CVS and Express Scripts. Agencies in Cheil Worldwide's network have worked for Nationwide, Choice Hotels, IHG, Kroger, Starbucks, Dunkin', Burger King, Subway, Domino's, Popeyes, Pizza Hut, Ross Dress for Less and Burlington. Samsung products or services are used by or linked with Walmart, Kroger, Walgreens, IHG, Hilton, Marriott and McDonald's. Several retailers in the registry sell Samsung products.

(These are the core paragraph and three category paragraphs of the program's conflict statement of December 23, 2026, unchanged. The paragraph on the makers of the models, below, is the one that the author approved that day for all new studies, with the part on what the questions ask fitted to this study; it says more about ties that the core paragraph names in short. Of the service brands, this study measures hotels and car insurance only. Hotel Shilla runs hotels outside the registry. In the table, † marks Eucerin, Jack Daniel's, Choice Hotels, IHG and Nationwide, and ‡ marks IHG, Hilton and Marriott. L'Oréal owns several of the skincare and makeup brands; the past joint company is stated here and isn't marked by brand. The three results are also given without the seven marked brands and without each model.)

**Ties with the makers of the models.** Samsung Electronics, the parent of the author's employer, is an investor in Anthropic, the developer of the Claude models (funding round announced on May 28, 2026). Anthropic's announcement names Samsung as a strategic infrastructure partner; the Korean press reports that Samsung Electronics took the stake and gives no amount. Claude Fable 5.2 gives a third of the answers here, and Claude was used to prepare the study. Alphabet, the owner of Google, whose Gemini 4 Carbon is measured here, is one of the five largest customers of Samsung Electronics. Samsung SDS, in which Samsung Electronics holds 22.6%, resells Claude and OpenAI's ChatGPT Enterprise and is a Google Cloud partner; OpenAI's GPT-6 Astra is measured here. All three makers are tied to the group in some way, so no model is flagged. The questions ask for brands in five categories, no maker of a model is among the answers that count, and the three results are also given without each model. The sources are in `DEVIATIONS.md`, Entry 2. The list is not exhaustive.

Samsung Electronics had no role in the design, conduct, analysis, or reporting of this work.

**No early use.** No table, row or figure of this study is shown to a client, used in a paid diagnostic or quoted in a sales text before the study's paper and full table are public.

**Financial interests.** The author is employed by Samsung Electronics America. Third System, his research entity, began offering paid brand diagnostics based on the AIAS measure in December 2026. A score with a known margin is easier to sell than one without, so the author gains if `H_Six` and `H_Transfer` are confirmed. The rules were fixed first for that reason.

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects. Brand names identify the brands. The table describes AI answers of two dates and is no statement about any company or its products.

**Use of AI tools.** Anthropic's Claude (Opus 5.6) proposed the design and wrote this text, the grid's levels, the scripts and the tests. Claude Fable 5.2, from the same vendor, gives a third of the answers. A separate session of the same model reviewed the study before the lock, changed two of its tests and made the literature search (`DEVIATIONS.md`, Entry 1). No person checked the code.

---

## §9 Limits

1. The margins cover other questions *of this grid*: one buyer in the US who describes a need and asks for several names. They don't cover other languages, long conversations, questions with search on, or questions that name a brand.
2. An AI model wrote the grid's levels. Real buyers may ask about things that aren't in it, and then the true margins are wider. `H_Transfer` looks for this with two other authors' sets, but both authors are AI models too, and the sets were asked days or weeks earlier, so a difference may be partly one of time. All these sets could share habits that no buyer has.
3. The 36 questions end alike ("Name several."), and all are built from 16 levels, four of them needs. 36 questions aren't 36 independent needs. A descriptive says how much wider the margins get if the levels count as a draw.
4. Two days within 72 hours say little about months. The program's waves cover that for the six in use.
5. Three models. The margins are for this panel.
6. The five categories weren't drawn at random, and the style term comes from three of them, all consumer goods.
7. Brands come from registries with well-known names. A category full of small brands would have lower rates and narrower margins in points.
8. kappa is an average over brands. A brand that is tied to one kind of need has a wider true margin than the one printed.
9. The margin printed beside the six in use takes the bank's kappa. On archived answers the six had a higher one of their own (0.64 against 0.50 for the situation questions), so their true margins may be wider. Their own kappa is reported.
10. An answer names several brands at once, so brands of one category rise and fall together. The gap formula leaves that out. On average it makes real gaps a little easier to see than printed.
11. The archive was read before the bars were fixed. The bars for `H_Six` come from an older registration. Those of `H_Typical` are the drafter's and those of `H_Transfer` the reviewer's. That is why the one primary test compares the archive with a bank that no model has answered yet.
12. A trade article (CMSWire, December 4, 2026), citing industry guidance, holds fewer than 50 prompts too few to describe a category. This study has 36, and its margins say what that costs.

## §10 Cost

| Model | Calls | Tokens out for a bank question: low / expected / high | $ per million, in / out | Low | Expected | High |
|---|---|---|---|---|---|---|
| claude-fable-5-2 (batch) | 630 | 550 / 700 / 1,300 | 4 / 20 | $8.16 | $10.21 | $18.32 |
| gpt-6-astra | 630 | 330 / 450 / 850 | 10 / 50 | $12.44 | $16.62 | $30.44 |
| gemini-4-carbon | 630 | 1,400 / 1,800 / 2,900 | 4 / 20 | $17.67 | $22.97 | $36.75 |
| **Total** | **1,890** | | | **$38.28** | **$49.81** | **$85.51** |

**Where the tokens come from.** Recorded answers of the same three models to questions like these (v1.29, December 19, 2026) and to the six in use (v0.45 and v0.44). The six for spirits cost three to five times as much as the others. `cost_estimate_v0_75.py` has every figure. In v0.70 two of the models wrote about twice the expected length for lists of 50, and the bill was 40% above the expected one. The high figures allow for 1.7 times the expected cost.

**Prices** were read again on December 23, 2026, on the vendors' own pages: Claude Fable 5.2 in batch and Gemini 4 Carbon on their price pages, GPT-6 Astra on OpenAI's announcement (a stored copy of December 22). OpenAI's general price page lists only a later model. They are read once more on the day of the first call.

**Limits in the script.** Each request reserves its worst case before it is sent. The script pauses at $75 of recorded spend and never sends a request that could take spend past $95, approved or not. The runs come in order, so a stop would leave complete early runs.

## §11 Order of events

A separate file has the commands. After the tag, nothing in `prereg/` or `scripts/` may change, and the scripts check that. Later changes are dated entries in `DEVIATIONS.md`. Anything computed beyond this text is labelled post hoc.

**Stopping rule.** None on results. The collection ends when all calls are answered, or at the time or cost limit. Nobody reads or codes an answer before it ends.

**Change log.** r1, 2026-12-23: first full text, with the drafter's own hostile review (`DEVIATIONS.md`, Entry 0). Changed the same day, before the lock, after a separate review (Entry 1) and the author's decisions (Entry 2).
