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
