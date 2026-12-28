# v0.96 log. Entries are added in order; after the lock none is edited.

## Entry 0 (before the lock, December 25, 2026): what was done, in order
- The public list of tests, with every result, and the expectations in the registrations were read first. So the first part isn't blind (registration, section 2).
- The coding rule was committed (6d59faea). Then the program's coding was committed without being read. Then the hand coding. Only then were they compared.
- The first run of the program showed two faults: a number shared by several tests was read as each of them, and parts headed "Predictions" were read only where a sentence repeats the word. Both were mended once. The first run and its agreement are kept (`coding_b_first_run_v0_96.csv`, `agreement_first_run_v0_96.json`). The hand coding wasn't changed after the comparison.
- The hand coding uses the passages of v1.11 for v1.20, because v1.20 says that v1.11's predictions stand.
- For v1.7 the second revision of the registration was read, because the third was written after its result.
- No hit rate, lead or gain was worked out on real results. The scorers were tried on made-up results only, and they refuse to run before the lock.
- The forecasts were written from the registrations and drafts named in section 5. No answer, search number or status of v0.79, v0.80, v0.81, v0.85, v0.86, v0.89 or v0.90 was opened.
- Two corrections of published labels are used: v0.36 `H_RegimeAutonomy` (entry 37 of the public log) and v1.8 `H_PositionalDissociation` (entry 26).
- One session of Claude did all of this. No separate review has been done.

## Entry 1 (before the lock, December 25, 2026): the separate review
A second session of the same AI model, which had written no part of this study, did the following in this order.
- It read the coding rule, the list of tests with the results hidden, and the registrations, and coded the expectation of all 258 tests. The file was committed (7c524cc5) before the first coding, the program's coding or the text of this registration was opened. It searched the registrations with a wide list of words and read the parts that came up and the parts headed as predictions. It didn't read every page. Notes of the program that it had loaded tell some published results.
- It wrote a second set of 24 forecasts from the seven texts and committed it (80532dc3) before it opened the first set.
- It compared. The two readings agree on 245 of 258 tests (95%, kappa 0.92).
- New rule for the main test: only tests on which the two readings agree. That takes the main set from 80 to 78. The rule was written after the differences were known and before any hit was counted. Before that, the first coding alone was to count.
- `H_Next` needs eight tests in place of ten. If v0.79's gate stops, seven tests are gone and nine are left, so the old number made a label impossible for a reason that has nothing to do with our chances.
- The first set gives no chance to NO ROOM, a registered ending of v0.89's check with a complaint. The scorer stopped at it. Now it prints a chance of zero. The first set wasn't changed.
- Added: the gain over equal chances; the score of the second set and the difference between the sets, without a label; a scorer in exact fractions; a refusal to write a count twice; no crash with an empty or one-study file; the paragraph on the group of twelve studies.
- The seven texts that the forecasts rest on were checked again by SHA-256 on December 25. The drafts of v0.86, v0.89 and v0.90 were the newest ones on their branches.
- No hit rate, lead or gain was worked out on real results.

## Entry 2 (before the lock, December 25, 2026): a fourth scorer, written blind
A third session of the same AI model, which had seen no script of this study, did the following in this order.
- It read sections 3 to 5 of the registration and the header lines of the csv files, wrote `score4_v0_96.py` and committed it (dc2c0a28, SHA-256 47332c97f8f0c2bd6fb2d992e6f8fd46c894fba0294d4968a2a2e9cb677a93ac). Only then did it open the other scripts.
- On made-up results the fourth scorer agreed at once with the others on `H_Next`. On `H_Beats_Yes` it gave other labels and figures. The reason was the text: sections 3 to 5 speak of "confirmed" and "falsified", and the files say YES and NO. Section 3 now names the words. The fourth scorer was changed to use them, so on this point it isn't blind any more.
- Three more things could be read in two ways, though all scorers had read them alike: an interval between 0 and 10 points meets two rules (the first line wins), which ending of `H_Closer` and of v0.90's `H_Known` gets which share, and how the interval is centered. The text now says so.
- Holes: an empty or misspelled result was counted as a wrong expectation by the first three scorers, and the third scorer gave a figure for an ending that doesn't exist. A test missing from one reading ended in a crash. All four scorers now stop with a message. A correction in January for a test that isn't in the list stops the count too.
- No rule, bar, coding or forecast was changed, and the made-up tables are the same as before.
- No hit rate, lead or gain was worked out on real results.

## Entry 3 (after the lock and before the count, December 25, 2026): the texts for every ending

**What.** The paper, the report for managers and the site entry were written for every ending of section 6 of the registration: `H_Beats_Yes` confirmed (with a lead under ten points as a case of its own), falsified and undetermined; each reading alone with the same label or another one; January's second count, there or not; and `H_Next` open, confirmed, falsified and undetermined. A program takes the figures from `past_v0_96.json`, and later from `past_january_v0_96.json` and `next_v0_96.json`, and chooses the sentences by fixed conditions. The texts were committed on December 25, 2026, at 10:57 US Central, in commit c044e7cd. The study's folder held no `data` then. A second session of the same AI model, which had written none of the texts, then read them as a critic. Its changes are listed below. They were committed at 11:22 US Central on December 25, 2026, in commit e4315f05, and no count existed then either. This entry was made at 11:36 US Central on December 25, 2026, and no count existed.

**The sentences of section 6** are read from the registration by program and appear word for word in the paper. So do section 8 (the group of twelve studies) and section 9 (the statement of interests). The report and the site entry leave out the half sentence on a small lead under "confirmed", and say that the lead is small only when it is. One change is made in sections 8 and 9: "(section 2)" is printed as "(registration, section 2)".

**What the texts add to the registration.** None of it changes a rule, a figure or a label.
1. *Worse than yes.* If the whole interval is below zero, the texts say so beside "falsified". The registration has no words of its own for it.
2. *Where the readings differ.* The registration wants this beside the label in every text. It stands in the abstract, in the result, in the report's first paragraph on the result, in the site entry and in its one-line summary.
3. *Advice.* In every case: wait for a study's result before you act on it. Beside it, confirmed: an expectation tells something about the test and nothing about a brand or its sales. Falsified: give it little weight. Undetermined: we can't tell whether it's worth reading.
4. *Plain names* for the 16 tests with forecasts, in the report.
5. All texts say that every result was known when the rule was written, so this part is no blind test.

**What the second session changed.**
- A small lead, and a lead below zero, are now said in the abstract, in the report and in the site entry. Before, some of them left it out. A lead below zero has a title of its own.
- The site's rule for the label now says that the first line counts if both fit.
- Advice to managers on their own teams' forecasts is out, since the registration has none. One thing to do stands first.
- If fewer than seven studies could be scored, the texts say so beside the fixed sentence on seven studies.
- The site entry had no caption for its table. It has one.

**What was looked at.** The program for made-up results uses the real expectations and draws every result at random. The published results of the 258 tests weren't counted, and no hit rate, lead or gain was worked out on them.

**Tests.** More than 1,000 made-up result files, and 40 sets of drawn results counted by the study's own scorer. In each one the registered sentences that belong are there and the others aren't.

**SHA-256 of the files**

```
b9c4547b75f9c32cc59191b9d67d214c85c4cf0497388cbc2a87ffeb45070576  papers/v0_96/texts_v0_96.py
3eacede86304cf03f52b6eec1a2a40872c750388af4ee2d48047e04defa80e1e  papers/v0_96/v0_96_paper_template.md
10da155ad76637ea491c83dc2ede05506f19ee4ffbe689c1a776dfefacc9d3a9  papers/v0_96/texts_kit.py
e2df0382ddc2bb554abd1d5573deb4f4949178afb9d95f3ada5db41aded8471f  papers/v0_96/tables_as_tabular.lua
fa29f45293a13f3c7587f9a027ae2056cd9e9d3a14d42c6f45b27fb4703870e2  papers/v0_96/made_up_v0_96.py
282776214a3380dae176d4cef2e6949fa49a514778b14ae5ea8c3a64cdc6aba5  papers/v0_96/test_texts_v0_96.py
```

**If a text changes after this.** The change gets its own entry, with the reason. Corrections of figures, layout and grammar are allowed. No sentence on what the result means is made stronger.

**Effect on the question, the codings, the forecasts, the rules and the scorers:** none.

## Entry 4 (after the count, December 25, 2026): corrections to the texts

**Why.** The past was counted on December 25, 2026 (commit 7fe89870), and the texts of Entry 3 were filled from `past_v0_96.json`. Another session of the same AI model then counted everything again with a program of its own, from the csv files. It got the same labels and figures. In two rows beside the main figure the ends of the interval differ in the fifth decimal, because the scorer works out Student's t by a series. It read the texts as a critic, and these things were changed. No sentence on what the result means is stronger than before.

**An error of the registration.** Its section 3 and Entry 1 give the agreement of the two readings as kappa 0.92. The file `agreement_readings_v0_96.json` says 0.915, and unrounded it is 0.9148. So it is 0.91. The paper now says so. The registration stays as it was locked. Nothing rests on this figure.

**Corrections**
1. *Only the first part.* The title page, the abstract, the report's first line and the site entry now say that this is the first of two parts and that it looks back.
2. *Where the results are.* The paper said that they are under the tag. They came after it and are on the branch.
3. *The number of tests in the table by group.* It holds 224 tests. The four with an answer known beforehand aren't in it, and the caption didn't say so.
4. *Layout.* In the table of what was said and what came, "A or B" and "B or A" are now one row. Two empty cells for the number of tests are filled.
5. *Half a point.* The site's caption now says how an expectation with two labels is counted.
6. The texts point to this entry.

**An addition to the paper, made with the result in view.** Without the ten tests that came out as "can't tell", the lead is -5 points (-18 to 8). On the main set the rule would call that falsified. The scorer's file has this word, and the registration gives the row no label. The paper now tells the reader. It makes the result look weaker, if anything. The label stays undetermined.

**SHA-256 of the files that changed**

```
cf34d23232d69b5e89b917d6eafcfd1346202be9f2a170f3d6af20dc2bb0c0b7  papers/v0_96/texts_v0_96.py
c9716c2aec71220402a91e845ab25e7c2fb7b118095930a810900081334b72e8  papers/v0_96/v0_96_paper_template.md
```

The other files of Entry 3 are as they were.

**Effect on the question, the codings, the forecasts, the rules, the scorers and the label:** none.

## Entry 5 (after publication, December 25, 2026): v0.85 has its result, and one share

**When and why.** This entry was made at 20:27 US Central on December 25, 2026, after the first count and its texts were public. Another session of the same AI model read the study as an outsider. A second one checked each point against the files. No forecast, coding, rule or figure of the first count is changed.

1. **v0.85 was shown as open.** The paper, the report and the site text said that none of the seven studies had a public result when they were written. That was true of the first version. v0.85 was scored at 11:32 US Central on December 25, 2026, and its result went public the same minute. These texts went public at 16:56 and still said open. The tables now show what came.

| Line of v0.85 | Our chance for what came | What came |
|---|---|---|
| `H_Idea_Leads_To_Brand` | 64% | Confirmed. The lift is 23.8 points, and we had expected 14 (6 to 24) |
| owner or leader | 15%, the smallest of three | Owner ahead |
| can be checked or not | 49% | Can't tell |
| known to people | 45% | Can't tell |

2. **The order of events.** The first call of v0.85 was made at 10:04 US Central. The forecasts were committed at 10:21 and locked at 10:55, and the anchor followed at 10:58. So the answers were coming in while the forecasts were locked. By the logs of both studies nobody had opened an answer by then. Section 5 of the registration rules out a forecast if the first answer of its study was opened before the anchor, and that didn't happen. The paper now gives these times.
3. **`H_Next` stays unscored.** It is scored once, when all seven studies have a result, or on May 31, 2027.
4. **One share.** The plain rule uses 118 confirmed, 41 falsified and 27 undetermined results. The study's own file has 26 undetermined, which gives 64%, 22% and 14% in place of 63%, 22% and 15%. The rule is locked and stays. When `H_Next` is scored, the gain will be printed with both.

The report is now TS-BR-v0.96-r2.

**SHA-256 of the files that changed**

```
5a2fd28d7dbb34befa75f15bcb99f1980e20302bf44a996ef4e83aa7c482bb42  papers/v0_96/texts_v0_96.py
7d2a2620b4f3e0e4b94b439c4801ddfd1d0215d5a33c319b366b279bc2f93de6  papers/v0_96/v0_96_paper_template.md
```

## Entry 6 (after the result, December 25, 2026): a report in plainer words

TS-BR-v0.96-r3 is a report in plainer words. It is now the report on the study's page. Another session of the same AI model wrote it after the result, and a second one worked out its figures again from the public files. No person checked the figures. The earlier versions stay available.

SHA-256 of the PDF: `487d891e59e834039986e02e38a300896e481852cf04720460a496a0f2fc0a38`

**Effect on the questions, the rules, the registered figures and the verdicts:** none.

## Entry 7 (after the result, December 27, 2026): a note on three studies that have ended

**What and why.** The report and the paper show the forecasts on v0.79, v0.80 and v0.81 as open. All three studies have ended since. The study's page is to get a dated note that says so. It is planned for the site's release in January 2027 and carries the date January 4, 2027. When this entry was made it wasn't on the site yet. Its text:

> Note, 4 January 2027: three more of the seven studies with forecasts have ended, and the report still shows them as open. In v0.80, another writer’s questions often changed AI’s number one (falsified, and we’d given that 89%), and we can’t say whether the models share a number one (undetermined, and we’d given that 72%). In v0.81, DeepSeek wasn’t further away by our bar (falsified, and we’d given that 22%). v0.79 stopped before any AI was asked (we’d given a stop 24%, in the paper), so its seven tests won’t be scored. No figure of the count changes, and the other forecasts aren’t scored yet. They’re in the report.

**What stays.** The PDFs of the report (TS-BR-v0.96-r3) and of the paper are unchanged and still say open. `H_Next` stays unscored. It is scored once, when all seven studies have a result, or on May 31, 2027 with those that have one. The seven tests of v0.79 aren't counted, by the rule of section 5 of the registration: "A test that never ran, because its gate stopped it or because answers were missing, isn't counted." No test of v0.79 has an answer.

**SHA-256 of the two PDFs**

```
487d891e59e834039986e02e38a300896e481852cf04720460a496a0f2fc0a38  papers/v0_96/TS-BR-v0.96-r3_how-often-do-we-guess-our-own-results-right.pdf
9e9f4c7f1ad54eb6cf90f596c1d3c18f9a7626768ec7be45b31e89c9f63482ae  papers/v0_96/v0_96_paper.pdf
```

**Effect on the forecasts, the rules, the registered figures and the verdicts:** none.
