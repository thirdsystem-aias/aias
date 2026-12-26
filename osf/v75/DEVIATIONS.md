# v0.75 (the question study): DEVIATIONS

Every change after the lock gets an entry with its date, whether it was made before or after the data it touches, its cause, and its effect on each verdict.

## Entry 0 (ex ante, 2026-12-23)

### Part A. Conflict-of-interest handling

The brands are those of the registries of v0.20, v0.21 and v0.23 and of two v0.44 industries, all of them. None was added or chosen. §8 of the pre-registration holds the program's conflict statement of December 23, 2026.

- **Headphones are out.** The employer's group sells them.
- **Cars are out.** 12 of the 16 makes on regular sale in the registry have a supply or agency tie with the group.
- **Seven brands with a tie stay in**, are marked in the table, and are taken out in a sensitivity run.
- **The panel's makers have ties too.** Both primary results are repeated without each model.

### Part B. The drafter's own hostile review

| # | Objection | What was done |
|---|---|---|
| 1 | An AI wrote the six questions, and now an AI writes the bank | The AI wrote 16 levels, the same for all categories. Chance decides which combinations are asked. The text says what freedom is left |
| 2 | The answer is known from the archive | The archived figures are printed in §1 with the expected verdicts. New are the rule for the questions, two service categories, the same-day comparison and the bars |
| 3 | The bars were fixed after reading the archive | Those of `H_Six` are v0.34's. The others are called judgments |
| 4 | Reliability looks high when a category has giants and unknowns | The gap between two brands is printed beside it, and the result is repeated on brands that the bank names |
| 5 | Intervals that resample brands only are too narrow | Questions and brands are both left out in turn, and simulations check the intervals |
| 6 | "Typical" is confirmed by failing to find a difference | It needs a small loss as well as a P of 0.10 or more |
| 7 | One category could carry the verdict on typicality | It could, and in the archive premium spirits did. The result is given by category and without each one |
| 8 | A single kappa hides differences between categories | `H_Margin` takes kappa from the other categories only |
| 9 | A client may use the wide margin for a trend, or the narrow one for a comparison | Both are printed under their own names |
| 10 | Two days inside 72 hours aren't a test of time | Said in §9. The days are a descriptive |

### Part C. What the reviews of v0.69 and v0.70 taught, applied here

| Lesson | In this study |
|---|---|
| Common list layouts were misread and brands counted as absent | The reader searches the whole answer. Twelve layouts are tested, and the coder prints how many answers name no registry brand |
| Real spellings get missed | v0.70's corrected names, checked against 25,002 archived cells |
| Words that aren't names | Capitals are required where a name is also a word; a test holds the known traps |
| No result can be two things at once | The conditions in each row of §4 exclude one another |
| Usable counts | A question needs two answers from every model, a category 30 questions, a model 90% of its answers |
| A bar needs figures for the measure it judges | §4 names the source of each bar, or calls it a judgment |
| Closed brands | Esurance and Sentry are in no test, by v0.70's check of the same day |
| The table travels alone | It carries the author's interests, marks tied brands and says what the margin leaves out |
| Read the name behind every outside value | Every figure taken from an earlier study was read in that study's own file (Part D). Prices are v0.70's and are read again on the day |

### Part D. Outside values and the files they were read in

| Value | File, at commit |
|---|---|
| 0.97, order of 112 brands over three weeks | `osf/v45/v45_verdicts.json`, `H_Stab_Presence`, `f6827c71` |
| 0.70 and 0.50, bars of v0.34 | `osf/v34/prereg/v0_34_longitudinal_t1_t2_omnibus_content.py`, tag `v0.34-prereg-r1`, `H_CPC_Temporal_Stability` |
| 0 of 280 and 0 of 279; 21 to 23 of 24 and 24 of 24 | `osf/v66/data/v66_verdicts.json`, branch `v0.66`, `per_model` and `by_category` |
| 0.86, order between models; 359 of 360 lists; $15.08 against $10.75 | `osf/v70/data/v70_verdicts.json`, `H_Order`, and `osf/v70/DEVIATIONS.md`, Entry 3, branch `v0.70` |
| Tokens an answer | `v129_raw.jsonl` at `add3dac2`, `t5_raw.jsonl` at `f6827c71`, `v44_raw.jsonl` at `0af9cb91` |
| All figures of §1's table | `archive_look_v0_75.json`, written by `archive_look_v0_75.py` |

### Part E. Contingencies declared before any call

Logged here before scoring if used: a stopped model; the pause; the cost stop; a second day that opened late; a question or category that left the tests; an accepted name found missing after coding, which is reported and never added.

## Entry 1 (ex ante, 2026-12-23): independent review before the lock

**Who and how.** A separate session of Claude (Opus 5.6) that had not written the study read the text, the code and the lock steps. It worked out the archived figures again with formulas of its own, wrote simulations for the tests, read 40 of the 279 cells where the reader and the published coding differ, tried the reader on odd layouts, rebuilt the draw of the questions from its seed and searched the literature. It is the same model as the drafter, so it may share its blind spots. No person took part. No model had been asked anything for this study, and none was asked for the review. It had seen the archived figures of §1 before it set the bars of `H_Transfer`. Every change was made before the lock and before any call.

### Changed because a result was already known, or could have been wrong

| # | Found | Change |
|---|---|---|
| 1 | `H_Typical` over five categories was decided by the archive. If skincare, makeup and spirits repeat, it was FALSIFIED in all 150 made-up worlds, even with hotels and car insurance perfectly typical. The text said that it could go either way. It also said that the archive has other questions for three categories only. v1.28 asked 14 in hotels and in car insurance, and there the six in use fit (rank correlation 0.93, beside 0.91 for six drawn at random) | It is a secondary repeat in hotels and car insurance, expected to be CONFIRMED. The other categories and all five together are descriptives. §1 prints the v1.28 figures |
| 2 | `H_Margin` never failed in 700 made-up worlds, and it compared two halves of one author's questions | It carries no verdict any more. The figures stay as a check |
| 3 | Nothing registered would have shown that 36 questions of one style agree too much with one another. In the archive the margin held for 88% of brands between two AI authors, and for 68% between the six in use and those two | New test `H_Transfer`, the only primary one: the bank against v1.29's 28 situations by two other AI authors, coded before the lock. If it isn't confirmed, a style term widens every printed margin and gap, by a formula fixed in §3 |
| 4 | `H_Six` is close to known (0.82 to 0.94 in every archived set of situations) | It is a secondary repeat with an expected outcome. §1 also gives the 0.72 to 0.73 that the six in use had in the program's own manuscript, where spirits pull the figure down |
| 5 | Of the 28 archived situations, 14 by one author include many idle details ("while folding laundry"). Alone they give 0.94; the other 14 give 0.82 | §1 prints both |
| 6 | The margin for asking the same questions again was offered for tracking. A change between two waves has the error of both | The smallest real change (1.41 times as large) is a registered number, and §3 says that it holds for waves a few days apart |
| 7 | A late retry on the second morning would have reopened day one and pushed day two back by 20 hours, inside a limit of 72 | Once every model has 90% of day one, it closes three hours after its last answer |
| 8 | A name in capitals ("PROGRESSIVE", "HYATT", "THE ORDINARY") was read as absent for brands that need their capitals, and "AAA-rated" was read as AAA. Coded characters such as `&#39;` hid a name | All read, with tests. No archived cell changes |

### Also changed

- The text of the paper's table says when the margins were widened, and that one pair in twenty passes the line among pairs that are really level.
- New descriptives: how often the margin printed from six questions holds the rate of the other 30, by size of brand; how much wider the margins get if the grid's levels count as a draw; each other author alone; v1.28's situations in hotels and car insurance, for the two models that both studies asked.
- §1 has six published studies, one of which doubts that counts over a fixed set of prompts measure visibility at all. §9 mentions guidance that asks for 50 prompts or more.
- The power table was run again for the new tests.

### Left as it was

- The grid, the draw, the questions, the models, the runs, the brands, the seeds, the cost limits and the bars of `H_Six` and `H_Typical`. The declarations of interest match the program's statement word for word.
- One kappa for all brands. In the archive it was 0.40 for brands named in under 10% of answers and 0.53 between 30% and 70%, so the margin is a little wide for small brands.
- The gap between two brands ignores that brands of one answer move together. For pairs between 20% and 80% in the archive, the formula was a little too wide for the typical pair, and too narrow by more than a tenth for at most 6% of pairs in a category.
- Part B of Entry 0 keeps the words of its date, `H_Margin` included.

## Entry 2 (ex ante, 2026-12-23): the author's decisions, before the lock

The author answered a list of proposals with a general yes at 08:54 US Central on December 23, 2026. The session that coordinates the work passed it on. It isn't a statement that he has read this registration, the code or the review.

| Subject | **Author's decision, December 23, 2026** |
|---|---|
| Running the study at about $50 expected and $95 at most, with `H_Transfer` as the only primary test | Yes |
| The sentence on the employer's role in §8 | Use "Samsung Electronics had no role in the design, conduct, analysis, or reporting of this work." |
| The paragraph on the makers of the models in §8 | Use it |

**What changed in the text.** The paragraph was added to §8. No question, brand, bar, seed or rule changed.

**Sources of the paragraph**, read on December 23, 2026 by another session: https://www.anthropic.com/news/series-h ; https://www.koreajoongangdaily.com/business/samsung-sk-hynix-back-anthropic-in-65b-round-paving-way-for-chip-deal/12528903 ; https://images.samsung.com/is/content/samsung/assets/global/ir/docs/2026_3Q_Interim_Report.pdf ; https://www.samsungsds.com/eu/newsroom/1295381_6031.html ; https://www.samsungsds.com/en/news/openai-251224.html ; https://www.koreatimes.co.kr/amp/business/20260423/samsung-sds-deepens-google-cloud-alliance . The text was written by Claude, made by Anthropic, which is one of the companies in it.

**Prices.** Read again the same day. Nothing changed: 4 / 20 (Claude Fable 5.2, batch), 10 / 50 (GPT-6 Astra), 4 / 20 (Gemini 4 Carbon, thinking included).

## Entry 3 (after the start of the collection and before coding and scoring, 2026-12-23): what the review knew and the registration leaves out, the seed, and the texts

**Who and when.** A separate session of Claude (Opus 5.6) that took no part in the study compared the registration with the files of the review before the lock, and ran the locked coder and scorer on made-up answers. The collection had begun. No answer of the study had been opened, coded or scored for this. No person took part. No question, brand, bar, seed or rule changes.

### Part A. Findings of the review that the registration leaves out

| # | What the review's files say | What the registration says |
|---|---|---|
| 1 | `H_Transfer` "will probably fail or end MARGINAL". If the archive repeats, a brand in half of the answers gets 27% to 73% with 36 questions, where the plain margin gives 39% to 61% | That a failure is "likely enough to be worth a test". No figure |
| 2 | In made-up data with two authors who differ as much as the two in the archive (style 0.06), practically all of 300 runs were FALSIFIED. With half of that it was 87% | §6 describes the other author's leaning in words and never ties it to the archive |
| 3 | The margin printed from six questions held 95% to 96% of the time on the 28 archived situations, and 91% with the first author's 14 alone. Both figures allow one point of tolerance. Without it they are 91% and 84%, and 86% and 71% for brands in under 10% of answers | Neither the figures nor the tolerance, which the scorer applies in the descriptive on the printed margin |
| 4 | Hotels that belong to a chain on the list don't count for it: Holiday Inn for IHG, for example. This check found the same for Hampton Inn, Courtyard and Comfort Inn | Nothing. Rates of the large hotel groups are therefore too low, as in every wave |
| 5 | In hotels and car insurance the plain margin held for 28 of 30 brands between the six in use and v1.28's 14 situations | That the style term comes from three consumer categories. It doesn't say that older answers saw no need for it in the other two |
| 6 | Between the archive's two authors the margin held for 79% of the 33 brands named in 10% to 90% of answers, against 88% of all 58 | Only the 88%. This check adds that the 25 brands under 10% were all inside, so they raise the share |
| 7 | The review first tried `H_Transfer` with 14 questions of one author and then took all 28 of both. With 14, a small leaning was CONFIRMED in 27% of made-up worlds; with 28, in 2% | Only the final choice. It was made before the lock and before any call, and it makes the test stricter |
| 8 | With the first author's 14, the gap formula was too narrow by more than a tenth for 11% to 20% of pairs in a category (both brands between 20% and 80%) | Entry 1 gives "at most 6%", which is the figure for the 28 |
| 9 | In skincare, hotels and car insurance the 36 questions use 18 of the 27 combinations of occasion, budget and buyer | That every pair of levels is balanced, which is true |

Points 1, 3 (the first two figures), 4 and 9 stand in the review's report. The others were only in its logs.

### Part B. What the check adds, on made-up answers

- **How likely a miss is.** Made-up banks were drawn around the archived rates of the 28 questions (300 a row). With no author effect, `H_Transfer` was CONFIRMED in 98%. With the archive's 0.06 it was FALSIFIED in 94% and MARGINAL in 6%. With 0.03 it was 3% CONFIRMED, 51% MARGINAL and 47% FALSIFIED.
- **Fame.** An AI that names brands by their fame alone, whatever the question, gets `H_Transfer` and `H_Six` CONFIRMED in 60 of 60 worlds and `H_Typical` in 97%. So do three confirmed results say that brands keep their rates over questions. They don't say why. An AI that gives the same ten names every time got `H_Transfer` and `H_Six` CONFIRMED in 60 of 60 as well.
- **The subject alone.** In made-up worlds where the budget in a question decides much of the answer, and the other authors' questions have no budget, `H_Transfer` was MARGINAL in 80% of 60 worlds and FALSIFIED in 7%. Nobody's style was involved. A miss therefore doesn't show that the author is the cause.
- **One other author.** The widened margin speaks of the average over many authors (§3). In made-up data it held that average in 96% of cases. It held the rate of one single other author in 83% with 36 questions and in 89% with six, at a style term of 0.06.

### Part C. The one label that uses a seed

`H_Transfer` and `H_Six` use no random draw. `H_Typical` rests on 5,000 draws with seed 297010. In made-up data another seed moves P by about 0.004 near the bar of 0.10 and by about 0.002 near the bar of 0.025 (one standard deviation), and the loss by less than 0.001. In 11 of 200 made-up worlds, many of them made to lie near the bars, twelve seeds didn't all give the same label.

**Fixed now.** The registered seed gives the label, whatever other seeds say. After the result, `sensitivity/seed_check_v0_75.py` runs the test with 200 seeds, the registered one and 1 to 199. If fewer than 190 agree with the registered label, the paper, the report and the site say next to it that the label depends on the draw, with the count.

`H_Transfer` can still turn on a single brand. With 60 brands it is CONFIRMED from 54 inside the margin and FALSIFIED up to 47. The number inside and the number of brands are printed beside the label.

### Part D. Fixed now, for the hours between coding and scoring

The run sheet has a rule that this registration doesn't mention: stop before scoring if more than one answer in ten of a category names no listed brand. Hotels may trip it because of point A4. If it happens:

1. A program lists the names in those answers beside the accepted names of the category (`sensitivity/answers_without_a_brand_v0_75.py`). A session of Claude reads the list, and the answers that hold no list one by one.
2. A layout or a spelling that the reader should have taken by the rules of §5 is an error of the coder. It is written up here before scoring. The locked coder isn't changed: scoring goes on with its codes, and the effect of the correction is shown beside the result.
3. Brands outside the list, and hotels that belong to a listed chain, are no error. Nothing is added.

### Part E. Added after the result, without a verdict

`sensitivity/second_scorer_v0_75.py`, written from §3 and §4 without the study's functions, has to give the same three labels. On 13 made-up outcomes it did, with differences under 0.000001 in every figure that uses no draw. It also prints two descriptives that weren't registered: `H_Transfer` by how often a brand is named, because of point A6, and the rank correlation between the bank and the 28 questions.

### Part F. The texts for each outcome

The texts of the paper, the report and the site page were written on December 23, 2026, before the first call. They were corrected that evening, before any answer was read. The changes are in `sensitivity/text_changes_v0_75.md` and the checksums of both versions in `sensitivity/text_versions_v0_75.sha256`. The first version called the main test "open", although the review expected a miss; it called a share between 80% and 90% "nearly" enough; and one title named the author as the cause, which the study can't show.

**Effect on the verdicts:** none.

## Entry 4 (during the collection, 2026-12-23): Gemini stopped at a spending limit

**What happened.** Day one started at 00:01 UTC on December 24. Claude Fable 5.2 and GPT-6 Astra answered all 420 of their calls of runs 1 and 2. Gemini 4 Carbon answered 251 (206 of run 1, 45 of run 2). Then Google refused the other calls because the author's project had reached its own monthly spending limit (HTTP 429). The last Gemini answer arrived at 02:26 UTC. The refused calls returned no text.

**What the plan says.** Day one stays open while a model has under 90% of its calls, so the script asks again only for what is missing. The limits don't change: every call within 72 hours of the first one, and run 3 at least 20 hours after the last answer of day one.

**What it may do to the data.** If Gemini's missing answers come, they come hours later than the others of day one. The time of each answer is in the raw file. Only the number, the state and the times of the calls were read for this entry. No answer was opened.

**Cost.** Gemini's answers cost more than planned. The expected total rises from about $50 to about $66. The pause at $75 and the stop at $95 stay.

## Entry 5 (before coding and scoring, 2026-12-23): a second use of these answers, fixed beforehand

The answers will also be used once for a check outside this registration: whether a wider margin, meant for a later version of the score, holds on them. Its rules and its script were written before any answer was coded. The two files will be published with that work. Their SHA-256 checksums, so that anyone can see they weren't changed:

- the note with the rules: 066af4d6f033d52ca73d972516ac2901ef354cd8e88ce41931d8a7a871ee945f
- the script: b67e1b1e56682ca4d68bc472d037b566c190ba103949976fcf17c71fc95967f4

The check runs after this study's own scoring. It changes no question, rule or verdict of this study, and it will be reported whatever it shows.

## Entry 6 (before coding and scoring, 2026-12-24): one general statement on the author's employer

The author added this statement:

> I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some may be in this study. My employer had no role in this research.

**What it changes.** The registration's own conflict section and the marks in its brand list stay as they were locked. They aren't complete: agencies of the group have also worked with other brands on the list. From now on the program says so in general and doesn't add marks brand by brand. The registered results without the marked brands are given as planned.

**Effect on the questions, rules, scorer and verdicts:** none. No verdict existed when this was written.

## Entry 7 (before coding and scoring, 2026-12-24): a known gap of the reader, and the third version of the texts

**Who and when.** A separate session of Claude (Opus 5.6) rehearsed every step after the collection on made-up answers. No answer of the study had been opened, coded or scored. No question, brand, bar, seed or rule changes.

**A gap of the reader.** The locked reader takes NARS and Rhode only in their usual capitals. An answer that writes "Nars" or "rhode" counts as not naming the brand. Another study's preparation found this in five answers of v0.68. The answers to the 28 questions by other authors were searched for both spellings, and none has them. The locked reader and its codes stay as they are. `sensitivity/two_spellings_v0_75.py` counts the answers affected. After the result it runs the three tests again with those answers counted. The paper prints the count and the share inside the margin of `H_Transfer`, and if a label would change, the paper, the report and the site say so. The registered labels stand in any case.

**The texts.** They were corrected a third time. The changes are in `sensitivity/text_changes_r3_v0_75.md`, and the checksums in `sensitivity/text_versions_r3_v0_75.sha256`. The main ones:

- The paper carries the general statement of Entry 6 and points to section 8 of the registration for the ties known at the lock. The marks stay in the registered table and are left out of the paper's copy.
- After a miss, the texts now say that the widened margin is worked out from these same answers, so this study doesn't test it.
- The texts say that scores printed earlier had no such margin and that no earlier verdict changes.
- The paper, the report and the site now say what Entry 3 found about fame: an AI that names brands by fame alone passes the three tests nearly every time.
- They say that the main test covers skincare, makeup and premium spirits only.
- The paper mentions the stop of Entry 4, how the margin of `H_Transfer` is worked out, and which brands are left out of it.
- The short text for the site was rewritten to fit the site's limits. It left out the result on six questions, and now gives it.
- After a miss, the report says that the share of brands belongs to the first margin, and the figures beside it to the widened one.
- A wrong table number was corrected, and the abstract now says what the main test is.
- The figures and the layout were made too, before any answer was read.

**A safeguard.** The program that fills the texts now refuses to run if the second scorer doesn't give the same three labels, or if one of the checks after the result is missing.

**Effect on the verdicts:** none.

## Entry 8 (after coding and before scoring, 2026-12-24): premium spirits has more answers without a listed brand than expected

**What happened.** The answers were collected and coded as planned: 1,890 of 1,890, with no answer from another model. In premium spirits, 41 of the 378 answers name no brand of the list (10.8%). The run sheet says to stop when more than one answer in ten of a category names none, and to look for names that the reader missed (Entry 3, Part D). The registration has no such rule. The other categories stay under it: skincare 32, makeup 21, hotels 11 and car insurance 0.

**What was read.** `sensitivity/answers_without_a_brand_v0_75.py` lists the names that those 41 answers give in lists, bold text, headings and tables: 790, of which 478 are different (`sensitivity/spirits_without_a_brand_v0_75.txt`). Each of the 41 has at least one. Claude (Opus 5.6) read that list beside the accepted names of the category. No accepted name was found in it, misspelled ones included, and the locked reader finds none in it either. Names that stand only in running sentences aren't in the list. The answers recommend bottles that the study's list doesn't have, such as Wild Turkey, Ketel One, Tanqueray, Espolòn and Appleton Estate. Of the 41, GPT-6 Astra gave 28, Claude Fable 5.2 gave 11 and Gemini 4 Carbon gave 2. Twenty-five come from questions by a buyer who wants to keep the cost low.

**What it changes.** Nothing in the reader, the codes, the questions, the rules or the scorer. These answers count as naming none of the listed brands, as registered. The brand list was made for earlier questions and may cover less of what AI recommends to a buyer who asks for a low price.

**A test of the reader.** The same evening, before the coding, another session tested a copy of the locked reader on made-up answers, with the 225 accepted names in 74 written forms each. Possessives, dashes, bold text, lists, links and tables are read correctly. Some rare forms are lost: a name with a raised footnote number glued to it; a bare web address glued to the name; 22 brands when written all in small letters, most of them common words too; and "Usaa" and "Ihg" with only the first letter in capitals, like "Nars" (Entry 7). How often real answers write names in these forms wasn't counted.

**Effect on the verdicts:** none. No test had been scored when this was written.

## Entry 9 (after coding and before scoring, 2026-12-24): what Entry 8 found goes into the texts

**Why.** The paper, the report and the site page were written before the coding, and Entry 7 made the checksums of the nine files behind them public. They say nothing of the premium spirits answers without a listed brand. They also call NARS and Rhode the reader's one known gap, and Entry 8 names more. The site's summary has a second problem: after a marginal main test, or with several cautions at once, it can be longer than the site allows (11 sentences, 258 words, 45 words a sentence).

**How.** The nine files stay as they are, and they fill the texts as declared. After them, one more program adds the passages below. It is `papers/v0_75/after_fill_v0_75.py`, SHA-256 `656712b088e71d2a281a93f99a8e5db7113d5451b2df9ea70ec1747879825047`. It keeps the texts as the nine files wrote them in a folder of its own. It counts the figures of Entry 8 again from the codes, and it stops if one differs or if a place in the text isn't there exactly once. It will be published with the paper.

**What it adds:**

- **Paper, 3.1:** 41 of the 378 answers on premium spirits name no listed brand, with the counts of the other categories, the models, the low-cost questions and the examples of Entry 8.
- **Paper, 3.1:** "one known gap" goes. The paper says that "Usaa" and "Ihg" are missed like "Nars", and 22 brands when written all in small letters, NARS and Rhode among them. It says that the answers were searched again for NARS and Rhode only.
- **Paper, 2.11 and limitation 10:** when these passages were written, and the 41 answers once more.
- **Report and site page:** two notes with the same facts. They stand under "What to keep in mind" in the report (under "What it can't show" if that part is full, or in the first note at the foot of page 1 if the whole page is) and above the table of tests on the page.
- **Site page, only if its summary is too long:** whole statements move from the summary to a paragraph under the table of tests, until it fits. The order is fixed: the note on premium spirits, the possible causes of a shortfall, the result on six questions as a ranking, the result on the author's own six. The first two get a few words more so that they stand alone. The verdict of the main test, the widened margin, every caution, the line on fame and the limits stay in the summary, and a long line of cautions is split into sentences. The three verdicts are written in capitals there, as in the site's other tables.
- **Paper and report:** the line on the author reads "The author takes responsibility for the publication."

**What was known.** The codes' counts of answers without a listed brand, by category and by model, and the names in the 41 answers. The session of Claude (Opus 5.6) that wrote this knew them from Entry 8 and opened no answer and no code. No test had been scored. The words are the same for every verdict, except for a clause on what counting NARS and Rhode changes (Entry 7). What moves on the site page depends on the length of the summary alone. The program ran on made-up results for each of the 36 combinations of verdicts, with few cautions and with all of them.

**Effect on the questions, codes, rules, scorer and verdicts:** none.

## Entry 10 (after the result, 2026-12-25): how far rates move, and corrections to the texts

**Why.** The study was scored once on December 24, 2026: `H_Transfer` FALSIFIED (39 of 68 brands), `H_Typical` MARGINAL (loss 0.047, P 0.075), `H_Six` CONFIRMED (0.74). The texts were written before that. Read with the result in hand, they said how many brands leave the margin and never how far a brand moves. Some of their sentences were wrong, or didn't fit what was found.

**How.** The nine files of Entry 7 and the program of Entry 9 stay as they are and fill the texts first. After them runs `papers/v0_75/after_score_v0_75.py`, SHA-256 `8c71e5ea41f9a51061eac0c4a4cc148fce791151e05eb0bda811a5d0b4ab1b2a`. It works out its figures from the codes and from the registered file with the other authors' questions. It keeps the earlier texts in a folder of their own. It will be published with the paper. One session of Claude (Opus 5.6) wrote it, and a second one, which had written none of the texts, checked every number and corrected it. No person took part.

**What it corrects:**

- **Paper, 3.3.** The text said that asking the same six questions again "moves a brand near one half by at most 7 points in 95% of cases". Seven points is the registered margin of one reading. The registered figure for the change between two readings is 10 (9.5 unrounded), and the text now says which is which.
- **Paper, 3.4.** The text said that the figures for the six questions in use in the consumer categories "were close to known before the study". That holds in part for premium spirits. In skincare and makeup the archive had shown a fit (0.85 and 0.84), and here the six agree with the bank at 0.62 and 0.30. In premium spirits the archive had shown 0.49, and here it is −0.13, so "the same misfit" becomes "a smaller misfit".
- **Paper, section 4.** The text said that in premium spirits the six questions "do not serve". That treats the bank as the standard. The other authors' 28 questions agree with the six at 0.40 and with the bank at 0.41, so the study can't say which set serves better. Limitation 2 now says that agreement with the bank is no proof of quality.
- **Paper, section 4, and report.** The texts asked readers to take "small" differences between brands in earlier scores as level. With six questions two brands near the middle need 68 points, so most differences are level. The texts now say so, with the share of pairs that the margin sets apart in each category.
- **Paper, 3.6.** Of the five parts of a question the text named the budget only (30%). The need has 29%, and both are given.
- **Paper, 4.** "More than four times as many brands" outside the margin becomes "more than eight times" (43% against 5%).
- **Paper, 3.1, report and site page.** "5% or more" of the answers of GPT-6 Astra name no listed brand. It is 10% (66 of 630).
- **Paper, appendix, and report.** The table was rounded from a file with one decimal, which moved 15 of the 113 rows by one point. It is now rounded once, from the answers. The registered table stays as it is.
- **Paper, 3.7.** The losses have three decimals, because two hid on which side of the bar of 0.05 they lie.
- **Paper, small ones.** "In 1 answers one of them" becomes "In 1 answer Rhode". The abstract and 2.3 say that the other authors are AI models, one of them a Claude model. The Declarations say which test is which.
- **Paper and report, conflicts of interest.** "Some may be in this study" becomes "some of those brands are in this study", because the registration lists ties with seven of the brands.
- **Site entry.** The kind of study was "Reliability", which the site doesn't have. It is "Validity".
- **Report and site page.** The second test is told in plain words, with the same figures: 0.88 against 0.92, a gap of 0.047, and 7.5% of the random draws below ours.

**What it adds. None of it was registered, and none of it is a test:**

- **Paper, 3.8, with two sentences in the abstract; report; site page.** How far rates move, for the 38 consumer brands that the two sets of questions name in 10% of answers or more on average. The median move is 21 points between the bank and the other authors' questions, 6 between two halves of the bank, and 1 when the same 36 questions are asked the next day. With the six questions in use it is 3 from one day to the next. The cut of 10% was chosen after the result. With 5%, 20% or 30% the first figure is 16, 25 and 25.
- **Paper, 3.8, and report.** The widened margin with 36 questions leaves out the rate under the other authors' questions for 10 of those 38 brands.
- **Paper, 3.8, report and site page.** The three sets of questions beside one another. In skincare and makeup the six in use agree with the other authors' questions (0.88 and 0.79) better than the bank does (0.68 and 0.62).
- **Paper, 3.8.** Half of the six ask what is popular, viral or used by celebrities. In skincare, makeup and car insurance that half explains the distance from the bank. In premium spirits it doesn't. Nor do the bank's nine questions a category that ask for something "that isn't what everybody else picks": without them the margin holds for 62% of 65 brands.
- **Paper, 3.4.** What the label of `H_Typical` would be without each model: falsified without Gemini 4 Carbon, confirmed without Claude Fable 5.2 and without GPT-6 Astra. These are the registered runs without each model. They carry no verdict.
- **Report.** Another of the three large numbers on page 1, one line of advice (ask for the margin beside the score), and a note on page 4 that tells 1, 7 and 21 points apart.
- **Site page.** Two statements move from the summary to the paragraph under the table of tests, so that the summary keeps to its limit.

**What was known.** Everything: the verdicts, the table of brands and the exploratory figures. The first session read the raw answers again with a reader of its own, and all 1,890 gave the same codes. The second worked out the main test and the figures above again from the codes with formulas of its own. Nothing registered came out differently.

**Effect on the questions, codes, rules, scorer and verdicts:** none.

## Entry 11 (second version of the paper and the report, 2026-12-25): related studies, and the kind of question

**Why.** The first version was made public early on December 25, 2026. The same day another search found work that it should have named. It said: "No study was found that splits a brand's share of answers by question, model and run on a balanced set of questions." That sentence did not say how near others had come. A later look at the data also touched one piece of advice. The paper and the report told readers to ask for questions by another author or source, and the study can't tell an author from a kind of question.

**How.** `papers/v0_75/after_check_v0_75.py`, SHA-256 `8bb4041fd290a994afb1372d2a7b818528a9366ac09688157b35619d9c269ff3`, takes the place of the program of Entry 10 in the chain. It runs that program unchanged and then puts in the passages below. The paper that it starts from is the first version, byte for byte. One session of Claude (Opus 5.6) read the studies, worked out the check and wrote the passages. No person took part.

**What changes in the paper:**

- **Section 1.** Five preprints are added, and the sentence says exactly what was not found. The abstract and the sections used here were read in the PDF of each.
  - Żatuchin, arXiv 2607.13304 (version 2): the variance of an automatic score of tone, by brand, language, system and prompt. Its first version, of July 14, 2026, had another title and named a split of "named or not" as future work.
  - Żatuchin, arXiv 2609.04047 (version 2): the variance of the number of brands in an answer, between combinations of question and system and between runs.
  - Żatuchin, arXiv 2606.23057 (version 2): how often each of 50 brands is named, over 250 questions, three systems and five runs. It estimates the effect of the type of question and splits no variance.
  - Busch-Geertsema, Selby and Vollmer, arXiv 2611.30819: how well 50 runs of one prompt agree, and which item comes first.
  - Tannenbaum, arXiv 2612.11509: the first brand named, within and between questions and models. The author is a co-founder of a company that sells AI visibility services.
- **Section 4.** "Questions by more than one author may help more than further questions by the same one" becomes "Questions of another kind, and by another author, may help more than further questions of the same kind by the same one". The check behind it follows, marked as post hoc.
- **Section 6.** The next step asks for several authors who each write more than one kind of question.
- **Title page, 2.11 and the declaration on AI tools** say that this is the second version. Five references are added.

**What changes in the report (TS-BR-v0.75-r2):** the last line of advice, one sentence in the Disclosures that says so, and the code. "Ask for questions from another source as well" becomes "Ask for another kind of question too, from another source", with the figures of the check.

**The check. It was not registered and it is no test.** The two other authors had written situations under the same rules, and their questions were asked on the same day. For the 38 brands of Section 3.8 the median distance between them is 10.7 points. The bank asks about needs and budgets. It lies 16.2 points from the first author and 25.3 from the second.

| Brands | Bank and first | Bank and second | First and second |
|:--|--:|--:|--:|
| All 38 | 16.2 | 25.3 | 10.7 |
| Skincare, 8 | 6.5 | 20.7 | 12.3 |
| Makeup, 14 | 21.0 | 25.7 | 13.5 |
| Premium spirits, 16 | 22.6 | 27.3 | 6.7 |

Brands and questions were drawn again 4,000 times within each category. The bank's distance from the first author exceeds the distance between the two authors by 5.5 points (95% interval −7 to 16), and its distance from the second by 14.6 (3 to 23). So the first difference is not firm, and in skincare it runs the other way. The bank was also asked five days later and was written by a third author. The check is a hint that the kind of question matters, and the texts say no more than that.

**What was known.** Everything.

**Effect on the questions, codes, rules, scorer, registered figures and verdicts:** none. No table, chart or margin changes.

## Entry 12 (third version of the paper and the report, 2026-12-25): kinds of question inside the bank, and a corrected citation

**Why.** Entry 11 left a hint that the kind of question matters. The bank can show it directly, because one writer made it and all its questions were asked on the same days. A first look compared one pair of kinds, low cost and ready to pay more, and found 33 points. A single pair can be a picked extreme, so all pairs are now shown, with chance corrected for the number of pairs. A check of the sources also found a mistake in Section 1 of the paper.

**How.** `papers/v0_75/kinds_after_v0_75.py`, SHA-256 `7c4eb7c133e87f6b74bb5594f2fbae30773c2569940758a50c8eda71e6e86e87`, works out the figures from the codes and the registered files and writes `kinds_after_figures.json`. `papers/v0_75/after_kinds_v0_75.py`, SHA-256 `968ebef252489050a18a201d08a43cecff9fce64efd34597035f6801def53685`, takes the place of the program of Entry 11 in the chain. It runs that program unchanged and then puts in the passages below. The paper that it starts from is the second version, byte for byte. A session of Claude (Opus 5.6) that had written neither of the two earlier checks wrote both programs with formulas of its own. It got the same two figures as they did. No person took part.

**The figures. None was registered, and none is a test.** They are median moves of the 38 consumer brands of Section 3.8, in points. Chance is worked out by giving the 36 questions of a category each other's levels at random, 10,000 times.

| Part | The two kinds of question | Move | Chance alone | P for 18 pairs |
|:--|:--|--:|:--|:--|
| Budget | low cost; ready to pay more | 33 | 7 (5 to 12) | under 0.001 |
| Budget | middle price; ready to pay more | 19 | 7 (5 to 12) | under 0.001 |
| Budget | low cost; middle price | 18 | 7 (5 to 12) | 0.001 |
| Need | a name to trust; not what everybody picks | 17 | 9 (5 to 14) | 0.026 |
| Need | found in any state; not what everybody picks | 17 | 9 (5 to 14) | 0.040 |
| Need | quality; found in any state | 14 | 9 (5 to 14) | 0.29 |
| Need | quality; not what everybody picks | 14 | 9 (5 to 14) | 0.41 |
| Need | quality; a name to trust | 11 | 9 (5 to 14) | 0.94 |
| Buyer | thirties; sixties | 9 | 7 (5 to 12) | 0.99 |
| Buyer | knows little; sixties | 8 | 7 (5 to 12) | 1.00 |
| Need | a name to trust; found in any state | 7 | 9 (5 to 14) | 1.00 |
| Occasion | this week; the last one let me down | 5 | 7 (5 to 12) | 1.00 |
| Buyer | knows little; thirties | 5 | 7 (5 to 12) | 1.00 |
| Wording | which would you recommend; what are the best for me | 5 | 7 (5 to 12) | 1.00 |
| Occasion | this week; no hurry | 4 | 7 (4 to 12) | 1.00 |
| Occasion | no hurry; the last one let me down | 4 | 7 (5 to 12) | 1.00 |
| Wording | which would you recommend; which should I look at first | 4 | 7 (5 to 12) | 1.00 |
| Wording | what are the best for me; which should I look at first | 4 | 7 (5 to 12) | 1.00 |

- **The largest of the 18 is 33.** The largest of 18 pairs is 12 by chance alone (95% of deals from 10 to 16, and none above 22).
- **Other cuts and parts.** With brands at 5%, 20% or 30% in place of 10%, the 33 becomes 32, 39 or 46. Within single models it is 33 to 43. By category it is 45 in skincare, 39 in makeup, 27 in premium spirits, 46 in hotels and 7 in car insurance. In car insurance the need leads, with 41 points between quality and a company found in any state.
- **Two writers of the same kind of question: 11 points.** Chance gives 7 (4 to 10) when the four questions on each subject are dealt to the two writers at random (P 0.014). The two budgets lie 23 points further apart than the two writers (9 to 36 when brands and questions are drawn again).
- **What the budget does not explain.** The bank's middle-price questions alone lie 17 points from the other authors' 28 questions, and those ready to pay more 20. So the distance between the two sets has other reasons as well.

**What changes in the paper:**

- **Section 3.8.** The table of 18 pairs, what stands above chance, the two writers, and what the figures do not show.
- **Section 4.** Three sentences: the budget named in the question moves the same brands by 33 points, a share belongs to the kinds of question behind it, and a report should name them and their mix.
- **Section 1, correction.** The paper said that Kishore (2026) "applied" the theory to models that rate written requests, and gave agreement of 0.91 to 0.94 and a coefficient of 0.74 as findings. The article is a tutorial, and its data were made by a formula. It says: "All data reported in this article are simulated." No language model was measured. The abstract of the article does not say so, and the registration was written from abstracts. The sentence now calls the data simulated. Section 1 of the registration has the same mistake and stays as it was locked. Nothing in the design, the bars or the results rests on it.
- **Title page, 2.11 and the declaration on AI tools** say that this is the third version. The abstract does not change.

**What changes in the report (TS-BR-v0.75-r3):** the last line of advice, one sentence in the Disclosures that says so, and the code. The line now asks which kinds of question are behind a score, and gives the 33 points, the 11 and the 7 of chance.

**What was known.** Everything.

**Effect on the questions, codes, rules, scorer, registered figures and verdicts:** none. No chart or margin changes.

## Entry 13 (after the result, December 25, 2026): the wider margin, looked at in eight other categories

The registration fixed how the margin would be widened, and said that the new one needs its own test. This is a look after the result, on answers that were public when the margin was made. It is no registered test. First reading: the six questions in use (v0.44, v0.45). Second reading: 14 or 28 buying situations (v1.28, v1.29). Six service industries, cars and headphones. The margin held for 107 of 132 brands (81%), and for 32 of 46 between 30% and 70%. With the error of both readings, as in this study's main test, it is 116 of 132 (88%). A width that holds 95% across 13 categories gives 4% to 96% for a brand in half of the answers, with six questions or 36; in categories left out it held 93.6%, and it holds for 84% with names shuffled. It isn't adopted. The printed figures stay, with a sentence on how often they held.

**Effect on the verdicts:** none.

## Entry 14 (after the result, December 25, 2026): a report in plainer words

TS-BR-v0.75-r4 is a report in plainer words. It is now the report on the study's page. Another session of the same AI model wrote it after the result, and a second one worked out its figures again from the public files. One or more sentences on the later checks were added after that. No person checked the figures. The earlier versions stay available.

SHA-256 of the PDF: `73a834f020dcc5b68dd67bc6759299e9d0350943cf014b8df084e4f6518a306e`

**Effect on the questions, the rules, the registered figures and the verdicts:** none.
