# AIAS™ Presence Measurement Protocol: Pre-Registration v0.80 (the most named brands): which brands do three AI models name most, category by category, and is there a clear first?

**Revision r1, ready for review, not locked. Written on 2026-12-23 (US Central).** It is locked once the tag `v0.80-prereg-r1` is on origin. No model has been asked anything for this study.

Pablo Ulpiano González Castro
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)
Third System™ (research entity; data archive and methodology venue; independent of the School of Visual Arts)
Correspondence: pablou@pablou.com · pablou.com
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

| Field | Value |
|---|---|
| Question | In 16 consumer categories, which brands do three AI models name most often, and does one of them clearly lead? |
| Design | 16 categories, 48 questions each from four sources, 3 models, one answer each, search off, plus today's six questions in four categories: 2,448 calls |
| Models | Claude Fable 5.2, GPT-6 Astra, Gemini 4 Carbon |
| Brands | Open. Every name an answer gives is counted |
| Cost | $20.35 low, $27.37 expected, $45.46 high. The script pauses at $38 and never passes $50. Writing two of the four question sets costs about $1 more, before the lock |
| Dates | All calls between December 26 and December 31, 2026, within 72 hours |
| Lock | Tag `v0.80-prereg-r1` on origin, then an anchor file and a deposit at OSF `ec6wh`, folder `v80`, before the first call |

---

## §0 Plain summary

Many lists now say which brand "wins" in AI answers. Most print a first, a second and a third place, and don't say whether the order would survive another set of questions.

This study makes such a list with the doubt printed on it. Three AI models get 48 shopping questions in each of 16 categories and name five brands each time. We count how often each brand is named. Brands that can't be told apart share a group, in alphabetical order. A brand is called "named most" only if it passes four rules fixed here.

Then we test the list itself. In how many categories is there a clear first? Does the top hold when somebody else writes the questions? Do the three models have the same favorite?

## §1 Context

**What the archive says.** The program's answers of December 6 and 19, 2026 (v1.28 and v1.29) cover 11 of its categories with 14 or 28 situations. Lists were drawn from them again and again (`design/simulate_places.py`). The drafter read these figures before fixing the rules:

| Questions | Runs | Authors | First place right | Two lists agree on first | Top three kept | Top five kept | Brands in the first group | A clear first |
|---|---|---|---|---|---|---|---|---|
| 6 | 3 | 1 | 52% | 35% | 72% | 78% | 5.3 | 3% |
| 12 | 3 | 1 | 55% | 39% | 75% | 81% | 4.7 | 5% |
| 24 | 3 | 1 | 57% | 44% | 77% | 83% | 4.2 | 5% |
| 36 | 3 | 1 | 60% | 45% | 79% | 84% | 4.0 | 6% |
| 36 | 1 | 1 | 59% | 45% | 78% | 84% | 4.1 | 5% |
| 12 | 1 | 4 | 60% | 49% | 80% | 84% | 4.1 | 5% |
| 24 | 1 | 4 | 68% | 52% | 84% | 87% | 3.4 | 8% |
| 36 | 1 | 4 | 69% | 57% | 86% | 88% | 3.1 | 12% |
| 48 | 1 | 4 | 72% | 59% | 86% | 89% | 3.0 | 12% |
| 72 | 1 | 4 | 74% | 61% | 88% | 89% | 2.8 | 13% |

The figures are averages over 11 categories. The author of the questions counts as one more source of difference, at the size the archive shows (0.056 of p(1 − p)). They are a ceiling, because the pool itself is only 14 or 28 questions.

Three things follow. An exact first place is right in about seven lists of ten, however many questions are asked. Who writes the questions matters more than how many there are: 36 questions from four authors do better than 36 from one. A second and a third run of each question add almost nothing.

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

What this study adds: questions from four sources, an open list of brands, groups in place of false places, a public rule for "named most" fixed before the first call, and a test of whether the list deserves to be printed. Naming brands by AI answers isn't new, and the text of the report says so.

## §2 Design

### §2.1 What is ranked

The share of a category's answers that name the brand. It is a count. The words "best", "better", "winner", "award" and "recommended by AI" aren't used for it.

**No order across categories.** A category with four well-known names gives every one of them a high share, and a category with forty gives none. So 80% in airlines and 40% in chocolate can't be compared, and there is no "brand of the year". One table crosses categories: for each category, how many brands share the first group, the share of the first one and its distance to the second. It describes categories.

**Presence isn't used.** The program's Presence score also counts whether the models recognize a brand by name. That needs a fixed list of brands. This study has an open one.

### §2.2 Categories

Skincare; Makeup; Shampoo; Toothpaste; Mattresses; Cookware; Luggage; Running shoes; Jeans; Outdoor jackets; Packaged coffee; Dog food; Hotel chains; Airlines; Car insurance; Chocolate.

Sixteen things that many US households choose between by brand. The drafter picked them, before any answer, from categories where the author's employer sells nothing (§8). Skincare, makeup, hotel chains and car insurance have earlier tables of 2026 and serve as a bridge.

### §2.3 Questions: four sources, 12 each

| Set | Who wrote it | Example (jeans) |
|---|---|---|
| Grid | A rule and a draw (seed 800010) on v0.75's grid of needs, occasions, budgets, buyers and wordings. An AI model, Claude, wrote its levels | I live in the US and I'm in my sixties. I need to choose this week. I want to keep the cost low, and what matters most to me is quality. Which jeans brands would you recommend? Name five, one per line, names only. |
| Claude | A Claude model wrote 12 situations, the same for all categories | My sister asked me which jeans brands are good and I had no idea what to say. I'm in the US. Which ones would you suggest? Name five, one per line, names only. |
| OpenAI | GPT-6 Astra writes them for each category, before the lock | From the reserve list: best jeans brands. I'm in the US. Name five, one per line, names only. |
| Google | Gemini 4 Carbon writes them for each category, before the lock | From the reserve list: Which jeans brands give good value for the money? I'm in the US. Name five, one per line, names only. |

All end alike: "Name five, one per line, names only." Five short lines can be read by rule without missing a name, and they cost less than a third of a long answer.

The two outside sets are written with one fixed request (`write_questions_v0_80.py`). A program throws out questions that name a brand, a price or a number of answers, and takes the first 12 that are left. Nobody picks. If a model doesn't give 12, a reserve list written by Claude takes its place, and `questions_v0_80.md` says where. The full texts of those answers are kept. They are questions of the study, and no part of its data.

### §2.4 The bridge

In skincare, makeup, hotel chains and car insurance the six questions behind the year's earlier tables are asked once as they are, and once with this study's ending. So a reader can see how far a difference from the earlier tables comes from the questions and how far from the short form. It is a description, with no test. Airlines had a table too, made with other questions, and have no bridge.

### §2.5 Models and settings

`claude-fable-5-2`, `gpt-6-astra` and `gemini-4-carbon`, the panel of v0.75. All three are needed. If one isn't served, the study waits, and nothing is swapped in. Vendor defaults, at most 16,384 output tokens, no system prompt, independent calls, one random order (seed 800011), web search off. An answer counts only if the served model is the one requested or a dated snapshot of it.

**Search is off** for two reasons. Google's terms don't allow the analysis of answers grounded in its search. And with search on, one answer of Claude or GPT cost $0.15 to $0.48 in the fifth wave. So the list says what the models carry in memory. The assistants that people use often search, and may name other brands.

## §3 How the order is printed

**Share.** Answers that name the brand, divided by the answers of the category: 144 if none is missing. A question counts if all three models answered it.

**Level.** Two brands are level unless their distance is larger than

> 2 × √( variance of the paired difference over questions ÷ questions + 0.056 × (p₁(1 − p₁) + p₂(1 − p₂)) ÷ 4 )

The first part is chance in the choice of questions. The second is the author of the questions; four is the number of sets. The 0.056 comes from two AI authors in the archive (v1.29) and isn't changed by this study's answers, nor by v0.75's.

**Groups.** The brand with the largest share opens the first group. Every brand level with it joins. The largest one left opens the second group, and so on. Inside a group the order is alphabetical. Brands in under 10% of the answers are listed in the data file and get no place.

**Named most.** Said of a brand only if all four hold:
1. it is alone in the first group;
2. it is 10 points or more ahead of the second;
3. it is first, or level first, with at least two of the three models;
4. it is first, or level first, in at least three of the four question sets.

Otherwise the page says "No clear first" and prints the names that are level. No tiebreak is used.

**What the rules do in made-up lists.** The true first brand was in the printed first group in 99% of them (96% in the worst category). "Named most" was given in 12% of cases, so in about 2 of 16 categories, and it was wrong in 1% of all lists, which is about one in 14 of the times it was given. If authors differ twice as much as the archive says, the first figure is 96% and in the worst category 90%. The rules see a lead of 35 points nearly always, one of 25 points about half of the time, and one of 15 points seldom.

## §4 Tests

| Hypothesis | Statistic | CONFIRMED | FALSIFIED | Else |
|---|---|---|---|---|
| **PRIMARY `H_Favorite`**: in most categories AI has a clear favorite | Number of categories with a brand "named most" (§3) | 12 of 16 or more | 4 of 16 or fewer | UNDETERMINED |
| SECONDARY `H_Holds`: the first group holds when somebody else asks | For each category, the first group from three question sets, and whether it contains the brand named most in the fourth; each set left out in turn. Mean over categories, with a 95% Student interval | interval above 0.70, and above what a group of that size would catch by luck | interval below 0.70, or no better than luck, or groups that hold half of the placed brands on average | UNDETERMINED |
| SECONDARY `H_One`: the three models have the same favorite | Share of pairs of models with the same first brand. Mean over categories, 95% Student interval | interval above 0.50 | interval below 0.50 | UNDETERMINED |

**What is expected.** `H_Favorite` is expected to fail. It is the idea behind every list with a number one, and the archive points the other way (about 2 of 16). With 4 of 16, even the upper end of a one-sided 95% interval for the share of categories is under one half. `H_Holds` is expected to be confirmed. It is a condition for printing more than it is a discovery. For `H_One` the archive gives 0.46, too close to the bar for 16 categories, so UNDETERMINED is the likeliest label.

**The rule for printing.** If `H_Holds` isn't CONFIRMED, no group and no "named most" is printed anywhere. The counts are, in alphabetical order, with the reason.

A category needs 90% of each model's answers. With fewer than 14 categories all three are UNDETERMINED; the bars of `H_Favorite` are three quarters and one quarter of the usable categories. No correction for several tests. No label uses a random draw.

**Reported beside them, without a verdict.** The three results without each model, without each question set and without the brands with a tie (§8). The first groups if authors differ twice as much. The table across categories of §2.1. The bridge. Answers that name nobody.

## §5 Reading the answers

Rules only: no model and no person codes an answer (`names_v0_80.py`).

1. A brand is the name the answer gives. Hampton Inn is Hampton and doesn't count for Hilton. "Hilton" counts for Hilton. Purina Pro Plan and Purina ONE are brands of their own. The owner is never added up, because the question is which name comes up.
2. A line that opens with a known brand and goes on with a product counts for the brand ("Levi's 501").
3. A name that isn't in our file counts under its own plain form. The file (`names_v0_80.csv`, 1,223 spellings of 785 brands) only joins spellings. It decides nothing about who may appear.
4. A brand counts once an answer, and only the first five names count.
5. An answer that names nobody stays in the count of answers.

**Names met for the first time.** After the calls, a program prints every new name in alphabetical order, without counts. Two spellings of one brand are joined from that list, in a file that is committed before anything is counted. Nothing else may change.

**Checked on older published answers.** In 120 lists of v0.70 (5,896 names in skincare, makeup, hotels and car insurance) no name was lost. In v0.73's 120 lists for airlines and car insurance the names and their order were the same in all. The free text of the bridge is read with v0.75's list of names.

## §6 What the tests can detect

Made-up AIs with simple rules, 16 categories, through the functions of the scorer (`design/made_up_ais.py`, 60 worlds a row). The first three rows draw answers from the archive.

| Made-up AI | Held | By luck | Group size | Clear firsts (90% of worlds) | Models agree | `H_Favorite` conf. / undet. / fals., % | `H_Holds` | `H_One` |
|---|---|---|---|---|---|---|---|---|
| Like the archive, authors differ as measured (0.056) | 0.96 | 0.28 | 3.2 | 1.8 (0-4) | 0.45 | 0 / 0 / 100 | 100 / 0 / 0 | 2 / 88 / 10 |
| Like the archive, authors differ twice as much (0.125) | 0.94 | 0.29 | 3.3 | 2.0 (0-4) | 0.47 | 0 / 2 / 98 | 100 / 0 / 0 | 2 / 93 / 5 |
| Like the archive, authors don't differ | 0.98 | 0.3 | 3.2 | 1.5 (0-4) | 0.4 | 0 / 2 / 98 | 100 / 0 / 0 | 0 / 77 / 23 |
| Fame alone, steady | 1.0 | 0.28 | 2.2 | 2.4 (0-5) | 0.81 | 0 / 7 / 93 | 100 / 0 / 0 | 100 / 0 / 0 |
| Fame alone, noisy | 0.99 | 0.2 | 2.9 | 4.5 (2-8) | 0.71 | 0 / 45 / 55 | 100 / 0 / 0 | 62 / 38 / 0 |
| Always the same list | 1.0 | 0.25 | 2.1 | 5.2 (3-9) | 0.38 | 0 / 63 / 37 | 100 / 0 / 0 | 0 / 13 / 87 |
| One model has a favorite, two answer at random | 1.0 | 0.23 | 5.0 | 0.0 (0-0) | 0.05 | 0 / 0 / 100 | 100 / 0 / 0 | 0 / 0 / 100 |
| The author of the questions decides all | 0.23 | 0.37 | 5.9 | 0.2 (0-1) | 0.72 | 0 / 0 / 100 | 0 / 0 / 100 | 70 / 30 / 0 |
| One real favorite, 15 points ahead | 0.84 | 0.25 | 3.8 | 2.0 (0-5) | 0.82 | 0 / 7 / 93 | 80 / 20 / 0 | 100 / 0 / 0 |
| One real favorite, 25 points ahead | 0.85 | 0.13 | 2.0 | 7.5 (4-10) | 0.96 | 2 / 92 / 7 | 92 / 8 / 0 | 100 / 0 / 0 |
| One real favorite, 35 points ahead | 0.94 | 0.07 | 1.1 | 14.0 (11-16) | 1.0 | 93 / 7 / 0 | 100 / 0 / 0 | 100 / 0 / 0 |
| Each question has its own answer | 0.95 | 0.97 | 22.8 | 0.0 (0-0) | 0.29 | 0 / 0 / 100 | 0 / 0 / 100 | 0 / 32 / 68 |
| Names at random | 0.99 | 0.99 | 23.9 | 0.0 (0-0) | 0.04 | 0 / 0 / 100 | 0 / 0 / 100 | 0 / 0 / 100 |

**What these rows teach.** `H_Holds` tells a real order from one made by the author of the questions, and from chance. It can't tell why a brand leads: fame alone passes it. It also passes if a single model carries the favorite, and for that there are the third rule of §3 and `H_One`. If every category had a real favorite 25 points ahead, `H_Favorite` would mostly stay UNDETERMINED. With favorites 15 points ahead it would be FALSIFIED. So a FALSIFIED result means that big leads are rare. It doesn't mean that all brands at the top are equal.

## §7 What each outcome would mean

| Result | In plain words |
|---|---|
| `H_Favorite` falsified | In most categories no brand is named far more than the next. A list that prints a number one there says more than its answers do |
| `H_Favorite` confirmed | AI has one favorite in most categories, and the list names it |
| `H_Holds` confirmed | The names at the top didn't depend on who asked, among these four sources |
| `H_Holds` falsified | The order belongs to the questions. No places are printed |
| `H_One` confirmed | The models mostly share a favorite. Fame would do that too |
| `H_One` falsified | Which AI you ask changes the first name in most cases |

**Other explanations.** Fame is the first: a brand that everybody knows is also written about most. This study has no measure of fame and can't take it out. Then come the short form of the answer (five names), which favors well-known brands, the wording of the questions, and the date.

## §8 Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance, at Samsung Electronics America, a wholly owned subsidiary of Samsung Electronics. This research is independent of that employment. Samsung Electronics America bought Harman International in March 2017, so the group sells headphones and car sound systems under Harman's brands as well as Samsung's own. Samsung Electronics also holds shares in companies that work with, or compete with, measured brands: Cheil Worldwide (advertising), Samsung SDI (batteries), Samsung SDS (business software) and Hotel Shilla (hotels and duty-free shops). The ties of the measured brands are listed below from public sources read on December 23, 2026. The list is not exhaustive, since supplier and agency relationships are not always public.

*This study.* Categories in which the group sells products, or lends its name to one, were left out before any brand was looked at: phones, tablets, computers, televisions, monitors, home appliances, headphones, watches and trackers, and banks, because a cash account in the US carries Samsung's name. Cars are out for the supply ties recorded in earlier studies, and fast food for its many agency ties. No brand of the group is expected in an answer. If one is named, it is counted and marked. Agencies in Cheil Worldwide's network work or have worked for Adidas, Beiersdorf (Eucerin and NIVEA), Choice Hotels, Dunkin', Galderma (Cetaphil and Differin), IHG, IKEA, Nationwide, Plymouth Rock, Puma, Samsonite (which also owns American Tourister, TUMI and Béis) and Starbucks. By the agency directories read, Galderma, IHG, IKEA, Plymouth Rock and Samsonite are current clients. Samsung products or services are used by or linked with American Airlines, Hilton, IHG and Marriott, and Target sells Samsung products. These brands stay in. They are marked † (agency) and ‡ (supply or sale) in the table, and the three results are also given without them. Hotel Shilla runs hotels. Samsung Fire & Marine insures business risks in the United States. The sources are in `DEVIATIONS.md`, Entry 0.

**Ties with the makers of the models.** Samsung Electronics, the parent of the author's employer, is an investor in Anthropic, the developer of the Claude models (funding round announced on May 28, 2026). Anthropic's announcement names Samsung as a strategic infrastructure partner; the Korean press reports that Samsung Electronics took the stake and gives no amount. Claude Fable 5.2 gives a third of the answers here, and Claude was used to prepare the study. Alphabet, the owner of Google, whose Gemini 4 Carbon is measured here, is one of the five largest customers of Samsung Electronics. Samsung SDS, in which Samsung Electronics holds 22.6%, resells Claude and OpenAI's ChatGPT Enterprise and is a Google Cloud partner; OpenAI's GPT-6 Astra is measured here. All three makers are tied to the group in some way, so no model is flagged. The questions ask for brands in 16 categories in which no maker of a model sells anything, and the three results are also given without each model. The sources are in `DEVIATIONS.md`, Entry 0. The list is not exhaustive.

Samsung Electronics had no role in the design, conduct, analysis, or reporting of this work.

**No early use.** No table, row or figure of this study is shown to a client, used in a paid diagnostic or quoted in a sales text before the full table, the answers and the three results are public. No brand pays to be in it, and none is told beforehand. It carries no seal, badge or award, and none is sold on it.

**Financial interests.** The author is employed by Samsung Electronics America. Third System, his research entity, began offering paid brand diagnostics based on the AIAS measure in December 2026. A list with well-known names brings attention to that offer, whatever its result.

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects. Brand names identify the brands. The table describes AI answers of a few days and is no statement about any company or its products.

**Use of AI tools.** Anthropic's Claude (Opus 5.6) proposed the design and wrote this text, the grid's levels, one question set, the reserve lists, the scripts and the tests. Claude Fable 5.2, from the same vendor, gives a third of the answers. GPT-6 Astra and Gemini 4 Carbon write a question set each, and also answer.

## §9 Limits

1. The list is of three models, one week in December 2026, US English, through the developer services, search off. "Of the year" would claim more: the answers have the year's last date, and don't cover the year.
2. Each maker's model wrote questions that it also answers. A sensitivity result leaves each set out.
3. All four sets come from AI models or from a rule built on an AI model's words. No real shopper's question is in them.
4. The 0.056 rests on two AI authors and three categories. Entry 5 of v0.75 and a later check may show that it is larger. The first groups are also printed with 0.125.
5. Asking for five names cuts off the sixth. A brand that is always sixth has a share of zero.
6. A share says that a name came up. Praise and warning look the same, though a list of names leaves little room for a warning.
7. Leads under about 20 points mostly aren't seen. "Level" means "not told apart by 48 questions".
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

Each request reserves its worst case before it is sent. The script pauses at $38 and never sends a request that could take spend past $50.

## §11 Order of events

After the tag, nothing in `prereg/` or `scripts/` may change, and the scripts check that. Later changes are dated entries in `DEVIATIONS.md`. Anything computed beyond this text is labelled post hoc.

**Stopping rule.** None on results. The collection ends when all calls are answered, or at the time or cost limit. Nobody reads or codes an answer before it ends.

**If it can't be locked in time.** The window closes at the end of December 31, US Central. A study that hasn't started by then isn't run under this text. A new revision with January dates takes its place, and the list is then called January 2027.

**Change log.** r1, 2026-12-23: first full text. Banks were taken out and chocolate put in, because of the account named in §8. A search-on arm was dropped for cost and terms.
