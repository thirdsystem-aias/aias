# AIAS™ Presence Measurement Protocol: Pre-Registration v0.80 (the most named brands): which brands do three AI models name most, and does the number one stay when somebody else asks?

**Revision r1, locked on 2026-12-24 (UTC).** It is locked once the tag `v0.80-prereg-r1` is on origin. Two models wrote questions for it (§2.3). None has answered one.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue; independent of the School of Visual Arts)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

| Field | Value |
|---|---|
| Question | In 16 consumer categories, which brands do three AI models name most often, and does the number one stay the same when another writer's questions are asked? |
| Design | 16 categories, 48 questions each in four sets by three makers, 3 models, one answer each, search off, plus today's six questions in four categories: 2,448 calls |
| Models | Claude Fable 5.2, GPT-6 Astra, Gemini 4 Carbon |
| Brands | Open. Every name an answer gives is counted |
| Cost | $20.35 low, $27.37 expected, $45.46 high. The script pauses at $38 and never passes $47. Writing two of the four question sets costs about $1 more, before the lock, with a limit of $3. So everything together stays under $50 |
| Dates | All calls between December 26 and December 31, 2026, within 72 hours |
| Lock | Tag `v0.80-prereg-r1` on origin, then an anchor file and a deposit at OSF `ec6wh`, folder `v80`, before the first call |

---

## §0 Plain summary

Many lists now say which brand "wins" in AI answers. Most print a first, a second and a third place, and don't say whether the order would survive another set of questions.

This study makes such a list with the doubt printed on it. Three AI models get 48 shopping questions in each of 16 categories and name five brands each time. We count how often each brand is named. The brands that our questions can't separate from the most named one are shown together, at the top, in alphabetical order. A brand is called "named most" only if it passes four rules fixed here.

Then we test the number one itself. The questions come in four sets by different writers. If the first name changes from set to set, it belongs to the questions more than to the category.

## §1 Context

**What the archive says.** The program's answers of December 6 and 19, 2026 (v1.28 and v1.29) cover 11 of its categories with 14 or 28 situations. Lists were drawn from them again and again (`design/simulate_places.py`). The drafter read these figures before fixing the rules:

| Questions | Runs | Authors | First place right | Two lists agree on first | Top three kept | Top five kept | Brands level at the top | Named most |
|---|---|---|---|---|---|---|---|---|
| 6 | 3 | 1 | 49% | 36% | 73% | 79% | 5.5 | 3% |
| 12 | 3 | 1 | 56% | 40% | 76% | 81% | 4.7 | 4% |
| 24 | 3 | 1 | 56% | 44% | 77% | 83% | 4.3 | 5% |
| 36 | 3 | 1 | 61% | 45% | 79% | 84% | 4.1 | 6% |
| 36 | 1 | 1 | 58% | 44% | 78% | 83% | 4.1 | 6% |
| 12 | 1 | 4 | 63% | 47% | 80% | 84% | 4.1 | 3% |
| 24 | 1 | 4 | 68% | 55% | 84% | 87% | 3.4 | 5% |
| 36 | 1 | 4 | 70% | 56% | 86% | 88% | 3.1 | 7% |
| 48 | 1 | 4 | 71% | 58% | 87% | 88% | 3.0 | 8% |
| 72 | 1 | 4 | 74% | 60% | 88% | 89% | 2.8 | 9% |

The figures are averages over 11 categories. The author of the questions counts as one more source of difference, at the size the archive shows (0.056 of p(1 − p)). They are a ceiling, because the pool itself is only 14 or 28 questions. They also come from free answers and from fixed lists of brands. This study asks for five names and counts every name, so its figures may differ.

Three things follow. An exact first place is right in about seven lists of ten, however many questions are asked. In these made-up lists, where writers are assumed to differ by 0.056, 36 questions from four writers do better than 36 from one. That shows what the assumption does. It doesn't show that the writer matters more than the questions (§4 and §6). A second and a third run of each question add almost nothing. On this evidence the drafter expected few clear firsts and an unstable number one before writing the rules and the main test, and the reader should weigh both with that in mind.

**Published lists** (pages read on December 23, 2026, through a reading tool that summarizes; some are stored copies).

| Who | What | What it leaves open |
|---|---|---|
| Semrush, AI Visibility Index and Awards | 126 million US prompts, four AI search products, 22 industries (June 2026); awards by share of voice since December 2025 | No margin or tie is stated on the pages read |
| eMarketer, AI Visibility Index | Quarterly top tens by category, ChatGPT only. It calls close brands "essentially tied" in words | No rule for a tie on the page read |
| Similarweb, Generative AI Visibility Index | Scores by sector, 2026 | Method not on the page read |
| Profound Index | Over 50 industries, from user conversations (summer 2026) | Method behind a form |
| Trakkr | 500 brands, daily, score 0 to 100, with a badge | Two brands at 100.0 hold ranks 1 and 2 |
| Jarred Smith, AI Recommendation Index | 25 categories, four engines, 1,600 calls with search on (September 2026), open data | No margin |
| 5W, AI Visibility Index | Top 25 by category. The page calls its figures modeled estimates | Not a count of answers |
| "Who Owns the AI Recommendation?" (arXiv:2606.23057) | 250 questions, 5 industries, three systems. They name the same top brand on 57% of questions | Fixed lists of ten brands, chosen by the authors |
| SparkToro and Gumshoe (January 2026) | Nearly 3,000 runs of 12 prompts. The same list came back less than once in 100 | Says positions mean little and shares hold better |

What this study adds: four sets of questions by different writers, an open list of brands, no false places, a public rule for "named most" fixed before the first call, and a test of whether the number one survives another writer. Naming brands by AI answers isn't new, and the text of the report says so.

## §2 Design

### §2.1 What is ranked

The share of a category's answers that name the brand. It is a count. The words "best", "better", "winner", "award" and "recommended by AI" aren't used for it.

**No order across categories.** A category with four well-known names gives every one of them a high share, and a category with forty gives none. So 80% in airlines and 40% in chocolate can't be compared, and there is no "brand of the year". One table crosses categories: for each category, the names level at the top, the share of the first one and its distance to the second. It describes categories.

**Presence isn't used.** The program's Presence score also counts whether the models recognize a brand by name. That needs a fixed list of brands. This study has an open one.

### §2.2 Categories

Skincare; Makeup; Shampoo; Toothpaste; Mattresses; Cookware; Luggage; Running shoes; Jeans; Outdoor jackets; Packaged coffee; Dog food; Hotel chains; Airlines; Car insurance; Chocolate.

Sixteen things that many US households choose between by brand. The drafter picked them, before any answer, from categories where the author's employer sells nothing to US consumers (§8). Skincare, makeup, hotel chains and car insurance have earlier tables of 2026 and serve as a bridge.

### §2.3 Questions: four sets of 12, three makers

| Set | Who wrote it | Example (jeans) |
|---|---|---|
| Grid | A rule and a draw (seed 800010) on v0.75's grid of needs, occasions, budgets, buyers and wordings. An AI model, Claude, wrote its levels | I live in the US and I'm in my sixties. I need to choose this week. I want to keep the cost low, and what matters most to me is quality. Which jeans brands would you recommend? Name five, one per line, names only. |
| Claude | A Claude model wrote 12 situations, the same for all categories | My sister asked me which jeans brands are good and I had no idea what to say. I'm in the US. Which ones would you suggest? Name five, one per line, names only. |
| OpenAI | GPT-6 Astra writes them for each category, before the lock | im a broke college student buying my own clothes now, which jeans brands should i choose? I'm in the US. Name five, one per line, names only. |
| Google | Gemini 4 Carbon writes them for each category, before the lock | Which jeans brands are best for short guys? I'm in the US. Name five, one per line, names only. |

All end alike: "Name five, one per line, names only." Five short lines can be read by rule without missing a name, and they cost less than a third of a long answer.

The grid and the Claude set share one maker, so these are four sets by three makers.

The two outside sets are written with one fixed request for 20 questions (`write_questions_v0_80.py`). A program throws out questions that name a brand, ask for a number of names, mention a price or don't ask about the category, and keeps the rest in the model's own order. The first 12 are used.

**A reader.** After the program, a separate session of Claude that wrote no part of the kit reads the questions before any answer exists. It may refuse a question for four reasons only: it names a brand, a company or a store; it asks for something other than a choice among the category's brands; it asks for a number of names or gives a price; it is about another country. The next question in the model's own order takes its place. Each refusal is printed with its reason in `DEVIATIONS.md`.

**If a model can't write.** A category in which a model doesn't give 12 usable questions after two requests uses the reserve list, written by Claude, for that set, and `questions_v0_80.md` says where. With more than two such categories in either set, the study isn't locked. The full texts of the two models' answers are kept. They are questions of the study, and no part of its data.

### §2.4 The bridge

In skincare, makeup, hotel chains and car insurance the six questions behind the year's earlier tables are asked once as they are, and once with this study's ending. Both are read with v0.75's list of names, which counts Hilton Garden Inn for Hilton. So a reader can see what the short form alone does. It is a description, with no test.

**The shares here can't be set beside the earlier tables.** Those counted free answers. Five names add brands where a free answer names three, and cut them where it names eight. In car insurance, USAA was in 90% of free answers on December 6 and in 55% of five-name answers in v0.73, with other questions. Hotel chains also count apart here. Airlines had a table too, made with other questions, and have no bridge.

### §2.5 Models and settings

`claude-fable-5-2`, `gpt-6-astra` and `gemini-4-carbon`, the panel of v0.75. All three are needed. If one isn't served, the study waits, and nothing is swapped in. Vendor defaults, at most 16,384 output tokens, no system prompt, independent calls, one random order (seed 800011), web search off. An answer counts only if the served model is the one requested or a dated snapshot of it.

**Search is off** for two reasons. Google's terms don't allow the analysis of answers grounded in its search. And with search on, one answer of Claude or GPT cost $0.15 to $0.48 in the fifth wave. So the list says what the models carry in memory. The assistants that people use often search, and may name other brands.

## §3 How the order is printed

**Share.** Answers that name the brand, divided by the answers of the category: 144 if none is missing. A question counts if all three models answered it.

**Level.** Two brands are level unless their distance is larger than

> 2 × √( variance of the paired difference over questions ÷ questions + 0.056 × (p₁(1 − p₁) + p₂(1 − p₂)) ÷ 4 )

The first part is chance in the choice of questions. The second is the writer of the questions; four is the number of sets. The 0.056 comes from two AI authors in the archive (v1.29) and isn't changed by this study's answers, nor by v0.75's. It is an average over all brands of three categories. For the five leading brands the review found 0.04 in skincare, 0.05 in spirits and 0.20 in makeup, 0.10 on average. So the figures below are also given for 0.125.

**The page of a category.** The most named brand and every brand level with it stand first, under "Level at the top", in alphabetical order. The others with 10% or more follow by share, under "The others". No places are given to them: two neighbors there often can't be told apart. In lists drawn from the archive, the last brand at the top and the first of the others were level with each other in 56% of lists, by the review's count. The rest are in the data file.

**Named most.** Said of a brand only if all four hold:
1. no other brand is level with it;
2. it is 10 points or more ahead of the second;
3. it is first, or level first, with at least two of the three models;
4. it is first, or level first, in all four question sets.

It is written with its count: "Named most in our 144 answers: X, 118. The next one, 80." Otherwise the page says "No clear number one". No tiebreak is used.

**What the rules do in made-up lists.** The true first brand was among those at the top in 99% of them (97% in the worst category), and with 0.125 in 96% (90%). "Named most" was given in 8% of cases, so in about 1 of 16 categories, and to the wrong brand in 0.2% of all cases (0.4% with 0.125). When two brands are really level, one of them is still called "named most" in 1% to 6% of cases for writers who differ by 0.056 or 0.125, and in up to 8% if they differ by 0.25 (`design/level_pair.py`).

## §4 Tests

| Hypothesis | Statistic | CONFIRMED | FALSIFIED | Else |
|---|---|---|---|---|
| **PRIMARY `H_NumberOne`**: the first name stays the same when somebody else asks | For each category, the six pairs of question sets; a pair scores 1 if both have the same most named brand (level firsts count in part). Mean over categories, with a 95% Student interval | interval above 0.80 | interval below 0.80 | UNDETERMINED |
| SECONDARY `H_One`: the three models have the same number one | Share of pairs of models with the same first brand, over all 48 questions. Mean over categories, 95% Student interval | interval above 0.50 | interval below 0.50 | UNDETERMINED |

**Why 0.80.** A number one that another writer's questions replace more than one time in five isn't a fact about the category. It is a judgment, proposed by the review.

**What is expected.** `H_NumberOne` will probably be FALSIFIED: the archive points to about one half. It is still the right main test, because an AI that always gives the same list passes it, and the result is a sentence that people can use. For `H_One` the archive gives about 0.46, too close to its bar for 16 categories, so UNDETERMINED is the likeliest label.

**Who asks, or just other questions?** Each list in the main test rests on 12 questions, and 12 other questions by the same writer would also change some number ones. So the same figure is worked out for four mixed lists of 12, each with three questions from every set (question k of set a goes to list a + k, modulo 4). The difference is printed beside the result, with its interval and without a verdict. If the mixed lists change as often, the report says that the questions matter, whoever writes them. It never says that the writer is the cause on the strength of the main test alone.

**Clear firsts** are counted and listed. The count has no verdict: with 48 questions, few would be seen even if every category had a favorite 15 points ahead.

**The check before printing.** For each category, the top is worked out from three question sets, and it has to contain the brand named most in the fourth; each set is left out in turn. With a set left out, the margin of §3 divides by three. Level firsts in the fourth set count in part. The check passes if the 95% interval of the mean over categories is above 0.70, above what a top of that size would catch by luck, and if tops hold less than half of the placed brands on average. If it doesn't pass, no category shows a top and nothing is called "named most". If it passes, a category still shows none when its own value is under 0.75. Its brands are then printed in alphabetical order with their counts, and the reason. Luck is the size of the top divided by the number of brands with 10% or more. This checks the instrument. Almost any steady order passes it, so it is no finding.

A category needs 90% of each model's answers. With fewer than 14 categories everything is UNDETERMINED. No correction for several tests. No label uses a random draw.

**Reported beside them, without a verdict.** The results without each model, without each question set, without the brands with a tie (§8), and without the answers that a model gave to questions from its own maker (for Claude, the grid too). The brands at the top if writers differ twice as much. In each category, the brand that one model names far more than the two others. The table across categories of §2.1. The bridge. Answers that name nobody.

## §5 Reading the answers

Rules only: no model and no person codes an answer (`names_v0_80.py`).

1. A brand is the name the answer gives. Hampton Inn is Hampton and doesn't count for Hilton. "Hilton" counts for Hilton. Purina Pro Plan and Purina ONE are brands of their own. Pronamel is Sensodyne. The owner is never added up, because the question is which name comes up.
2. A line that opens with a known brand and goes on with a product counts for the brand ("Levi's 501").
3. A name that isn't in our file counts under its own plain form. The file (`names_v0_80.csv`, 1,305 spellings of 838 brands) only joins spellings. It decides nothing about who may appear.
4. A brand counts once an answer, and only the first five names count.
5. A kind of shop is no brand ("store brands", "a local roaster"). An answer that names nobody stays in the count of answers.

**Names met for the first time.** After the calls, a program prints every new name in alphabetical order, without counts. Two spellings of one brand are joined from that list, and a line that is no brand is taken out, in a file that is committed before anything is counted. Nothing else may change. A name outside our file is printed in the spelling that the answers use most.

**Checked on older published answers.** In 120 lists of v0.70 (5,896 names in skincare, makeup, hotels and car insurance) no name was lost. In v0.73's 120 lists for airlines and car insurance the names and their order were the same in all. The reviewer wrote 58 answers with 292 names across the 16 categories; nine were read otherwise than meant, and the rules above were changed for the four kinds that mattered. All 720 published five-name answers of v0.72 and v0.73 gave five names.

## §6 What the tests can detect

Made-up AIs with simple rules, 16 categories, through the functions of the scorer (`design/made_up_ais.py`, 100 worlds a row). The first four rows draw answers from the archive.

| Made-up AI | Same first, two writers | Mixed lists | Two models | Clear firsts (90% of worlds) | Top held | Categories under 0.75 | `H_NumberOne` conf. / undet. / fals., % | `H_One` | Check |
|---|---|---|---|---|---|---|---|---|---|
| Like the archive, authors differ as measured (0.056) | 0.5 | 0.55 | 0.45 | 1.7 (0-4) | 0.96 | 0.1 | 0 / 1 / 99 | 2 / 87 / 11 | 100 / 0 / 0 |
| Like the archive, authors differ twice as much (0.125) | 0.44 | 0.54 | 0.46 | 1.4 (0-3) | 0.94 | 0.3 | 0 / 1 / 99 | 0 / 88 / 12 | 100 / 0 / 0 |
| Like the archive, authors differ far more (0.25) | 0.41 | 0.57 | 0.48 | 1.5 (0-3) | 0.89 | 1.3 | 0 / 0 / 100 | 2 / 93 / 5 | 98 / 2 / 0 |
| Like the archive, authors don't differ | 0.55 | 0.55 | 0.42 | 1.5 (0-4) | 0.98 | 0.0 | 0 / 12 / 88 | 0 / 82 / 18 | 100 / 0 / 0 |
| Fame alone, steady | 0.81 | 0.81 | 0.83 | 2.9 (1-5) | 1.0 | 0.0 | 2 / 98 / 0 | 99 / 1 / 0 | 100 / 0 / 0 |
| Fame alone, noisy | 0.68 | 0.69 | 0.72 | 5.3 (2-8) | 0.98 | 0.0 | 0 / 81 / 19 | 68 / 32 / 0 | 100 / 0 / 0 |
| Always the same list | 1.0 | 1.0 | 0.39 | 4.6 (2-7) | 1.0 | 0.0 | 100 / 0 / 0 | 0 / 19 / 81 | 100 / 0 / 0 |
| One model has a favorite, two answer at random | 0.21 | 0.2 | 0.05 | 0.0 (0-0) | 1.0 | 0.0 | 0 / 0 / 100 | 0 / 0 / 100 | 100 / 0 / 0 |
| The author of the questions decides all | 0.05 | 0.69 | 0.72 | 0.0 (0-0) | 0.23 | 15.9 | 0 / 0 / 100 | 64 / 36 / 0 | 0 / 0 / 100 |
| One real favorite, 5 points ahead | 0.23 | 0.33 | 0.63 | 0.1 (0-1) | 0.84 | 1.9 | 0 / 0 / 100 | 21 / 79 / 0 | 88 / 12 / 0 |
| One real favorite, 15 points ahead | 0.39 | 0.54 | 0.83 | 1.1 (0-2) | 0.82 | 2.1 | 0 / 0 / 100 | 95 / 5 / 0 | 82 / 18 / 0 |
| One real favorite, 25 points ahead | 0.65 | 0.79 | 0.96 | 5.5 (3-8) | 0.86 | 1.3 | 0 / 54 / 46 | 100 / 0 / 0 | 95 / 5 / 0 |
| One real favorite, 35 points ahead | 0.88 | 0.95 | 1.0 | 12.2 (9-14) | 0.94 | 0.4 | 28 / 71 / 1 | 100 / 0 / 0 | 100 / 0 / 0 |
| Each question has its own answer | 0.04 | 0.04 | 0.27 | 0.0 (0-0) | 0.95 | 0.3 | 0 / 0 / 100 | 0 / 19 / 81 | 0 / 0 / 100 |
| Names at random | 0.04 | 0.04 | 0.04 | 0.0 (0-0) | 0.99 | 0.0 | 0 / 0 / 100 | 0 / 0 / 100 | 0 / 0 / 100 |

**What these rows teach.** `H_NumberOne` is confirmed for an AI that always gives the same list, and falsified for answers like the archive's. Real favorites 25 points ahead would mostly fail to confirm it, because lists of 12 questions are short. In the archive rows two writers share the number one in 50% of comparisons, and two mixed lists in 55%. If writers didn't differ at all, the test would still be FALSIFIED in 88 of 100 worlds. So most of the expected misses come from asking 12 other questions, and the text of any report has to say so. Fame alone can't be told from a true favorite in any test here. `H_One` shows when a single model carries a name.

## §7 What each outcome would mean

| Result | In plain words |
|---|---|
| `H_NumberOne` falsified | Ask with another writer's 12 questions, and the number one often changes. A list that prints a number one says more than its answers do |
| `H_NumberOne` confirmed | The number one in these categories mostly doesn't depend on whose questions are asked |
| `H_NumberOne` undetermined | The share is printed with its interval, and no claim is made |
| The check fails | No tops are printed |
| `H_One` confirmed | The models mostly share a number one. Fame would do that too |
| `H_One` falsified | Which AI you ask changes the first name in most cases |

**Other explanations.** Fame is the first: a brand that everybody knows is also written about most. This study has no measure of fame and can't take it out. A miss in `H_NumberOne` can come from the small number of questions, from what they ask about, or from who wrote them. Then come the short form of the answer (five names), which favors well-known brands, the wording of the questions, and the date.

## §8 Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance, at Samsung Electronics America, a wholly owned subsidiary of Samsung Electronics. This research is independent of that employment. Samsung Electronics America bought Harman International in March 2017, so the group sells headphones and car sound systems under Harman's brands as well as Samsung's own. Samsung Electronics also holds shares in companies that work with, or compete with, measured brands: Cheil Worldwide (advertising), Samsung SDI (batteries), Samsung SDS (business software) and Hotel Shilla (hotels and duty-free shops). The ties of the measured brands are listed below from public sources read on December 23, 2026. The list is not exhaustive, since supplier and agency relationships are not always public.

*This study.* Categories in which the group sells under Samsung's name to US consumers were left out before any brand was looked at: phones, tablets, computers, televisions, monitors, home appliances, headphones, watches and trackers, and banks, because a cash account in the US carries Samsung's name. Cars are out for the supply ties recorded in earlier studies, and fast food for its many agency ties. Some of the categories kept are fields in which companies of the wider Samsung group work. Samsung Fire & Marine sells car insurance in South Korea, insures business risks in the United States, directly and through Canopius, and agreed in November 2026 to raise its share of Canopius from 40% to 80.6%. Samsung C&T sells clothing, outerwear included, under its own brands. Hotel Shilla runs hotels, and held 30% of a skincare company formed with L'Oréal from 2022 until January 2025. No brand of the group is expected in an answer. If one is named, it is counted and marked.

*Marks.* A brand is marked when a source names it: † for work by an agency of Cheil Worldwide's network, done at least in part while the agency belonged to the group, and ‡ for supply, sale or joint work. There is no age limit, so the table gives the kind of work and the years beside each mark. A source without a date gives no mark, unless it calls the brand a current client. The results are also given without the marked brands.

*Agency work (†).* Current, by the pages read: Aquaphor, Coppertone, Cuisinart, Eucerin, Function of Beauty, IHG, IKEA, Moira Beauty, NIVEA, Plymouth Rock and Samsonite. Nike, for its shops in the UK in 2021, is still on one agency's client list. With a known start and no known end: essie (2018), Delta (outside the Americas, 2019), Cetaphil (2020), New Balance (the UK in 2017, the Middle East in 2020), Nespresso (Singapore, 2020) and Puma (running, 2023). Past: Adidas (until 2025), Choice Hotels (until 2024), Starbucks (until about 2023), Reebok (2019), Uniqlo (South Korea, 2016 to 2017), Nationwide (until 2016), Mizuno (until 2015), Etihad (2015), L'Oréal Paris (one product line in India, 2013) and Dunkin' (South Korea, 2012).

*Supply, sale or joint work (‡).* American Airlines, Frontier, Hilton, IHG and Marriott have used Samsung products or services. Target, Walmart and Costco sell Samsung products. Patagonia worked with Samsung Electronics on microfibers (2022 and 2023).

*Owners.* Some ties are with a company, and the source doesn't name its other brands. Those brands carry no mark. The other chains of IHG, Choice Hotels, Hilton and Marriott belong to companies with a mark. Samsonite also owns American Tourister and TUMI, and 85% of Béis. L'Oréal, named as a client in Cheil's brochure of 2020, also owns CeraVe, La Roche-Posay, Lancôme and Maybelline. Beiersdorf, the owner of Eucerin and NIVEA, also has La Prairie. Galderma, the owner of Cetaphil, Differin and Alastin, is a client of McKinney, an agency of the network, since 2025, by one directory. Henkel, the owner of Olaplex and Not Your Mother's, stands on a list of brands on Cheil's own site, without a date. Nestlé, the owner of Purina and Nescafé, is named as a client in an encyclopedia and an agency profile, also without a date. Amorepacific, the owner of Laneige, has its skin analysis in a Samsung mirror (2026). CoverGirl had a try-on feature in one Samsung phone in 2018, and carries no mark.

Agency work isn't always public, so there may be more ties. The sources are in `DEVIATIONS.md`, Entry 0, and in `prereg/ties_v0_80.csv`.

**Ties with the makers of the models.** Samsung Electronics, the parent of the author's employer, is an investor in Anthropic, the developer of the Claude models (funding round announced on May 28, 2026). Anthropic's announcement names Samsung as a strategic infrastructure partner; the Korean press reports that Samsung Electronics took the stake and gives no amount. Claude Fable 5.2 gives a third of the answers here, and Claude was used to prepare the study. Alphabet, the owner of Google, whose Gemini 4 Carbon is measured here, is one of the five largest customers of Samsung Electronics. Samsung SDS, in which Samsung Electronics holds 22.6%, resells Claude and OpenAI's ChatGPT Enterprise and is a Google Cloud partner; OpenAI's GPT-6 Astra is measured here. All three makers are tied to the group in some way, so no model is flagged. The questions ask for brands in 16 categories in which no maker of a model sells anything, and the results are also given without each model. The sources are in `DEVIATIONS.md`, Entry 0. The list is not exhaustive.

Samsung Electronics had no role in the design, conduct, analysis, or reporting of this work.

**No early use.** No table, row or figure of this study is shown to a client, used in a paid diagnostic or quoted in a sales text before the full table, the answers and the results are public. No brand pays to be in it, and none is told beforehand. It carries no seal, badge or award, and none is sold on it. Errors can be reported to pablo@thirdsystem.ai.

**Financial interests.** The author is employed by Samsung Electronics America. Third System, his research entity, began offering paid brand diagnostics based on the AIAS measure in December 2026. A list with well-known names brings attention to that offer, whatever its result.

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects. Brand names identify the brands. The table describes AI answers of a few days and is no statement about any company or its products.

**Use of AI tools.** Anthropic's Claude (Opus 5.6) proposed the design and wrote this text, the grid's levels, one question set, the reserve lists, the scripts and the tests. A separate session of the same model reviewed the kit before the lock and changed the main test, the page and one rule (`DEVIATIONS.md`, Entry 1). A third session reads the outside questions (§2.3), and another writes the second scoring program from §3 and §4 without the study's functions. If the two programs differ, nothing is published until the cause is found and written in `DEVIATIONS.md`. Claude Fable 5.2, from the same vendor, gives a third of the answers. GPT-6 Astra and Gemini 4 Carbon write a question set each, and also answer. No person checked the code.

## §9 Limits

1. The list is of three models, one week in December 2026, US English, through the developer services, search off. "Of the year" would claim more: the answers have the year's last date, and don't cover the year.
2. Each maker's model wrote questions that it also answers. A sensitivity result leaves each set out.
3. All four sets come from AI models or from a rule built on an AI model's words. No real shopper's question is in them.
4. The 0.056 rests on two AI authors and three categories. Entry 5 of v0.75 and a later check may show that it is larger. For leading brands it is nearer 0.10. The brands at the top are also given with 0.125.
5. Asking for five names cuts off the sixth. A brand that is always sixth has a share of zero. The shares can't be compared with the program's earlier tables (§2.4).
6. A share says that a name came up. Praise and warning look the same, though a list of names leaves little room for a warning.
7. Leads under about 20 points mostly aren't seen. "Level" means "not separated by our 48 questions".
8. The categories were picked and not drawn, so the count of clear firsts is a count of these 16.
9. Ties with the author's employer's group were looked for in agencies' own client lists and in earlier records of the program. The eleven categories that are new to the program had one evening of search.

## §10 Cost

| Model | Short answers | Running text | Low | Expected | High |
|---|---|---|---|---|---|
| claude-fable-5-2 | 792 | 24 | $2.87 | $6.36 | $10.70 |
| gpt-6-astra | 792 | 24 | $4.49 | $5.39 | $9.64 |
| gemini-4-carbon | 792 | 24 | $12.99 | $15.62 | $25.12 |
| **Total** | 2376 | 72 | **$20.35** | **$27.37** | **$45.46** |

Recorded averages of the same models for short lists: v0.71 and v0.73, December 23, 2026. For the running text of the bridge: v0.44, v0.45 and v0.75's status note. Prices were read on December 23, 2026 and are read again on the day of the first call.

Each request reserves its worst case before it is sent. The script pauses at $38 and never sends a request that could take spend past $47. Writing the questions stops at $3.

## §11 Order of events

After the tag, nothing in `prereg/` or `scripts/` may change, and the scripts check that. Later changes are dated entries in `DEVIATIONS.md`. Anything computed beyond this text is labelled post hoc.

**Stopping rule.** None on results. The collection ends when all calls are answered, or at the time or cost limit. Nobody reads or codes an answer before it ends.

**If it can't be locked in time.** The window closes at the end of December 31, US Central. A study that hasn't started by then isn't run under this text. A new revision with January dates takes its place, and the list is then called January 2027.

**Change log.** r1, 2026-12-23: first full text. Banks were taken out and chocolate put in, because of the account named in §8. A search-on arm was dropped for cost and terms. Changed the same day, before the lock, after a separate review (`DEVIATIONS.md`, Entry 1): new main test, "named most" only with all four sets, one border in place of groups, a stricter filter and a reader for the questions, a fuller conflict statement.
