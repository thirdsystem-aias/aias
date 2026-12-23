# v0.69 (sold out): DEVIATIONS

Every change after the lock gets an entry with its date, whether it was made before or after the data it touches, its cause, and its effect on each verdict.

## Entry 0 (ex ante, 2026-12-22)

### Part A. Conflict-of-interest handling

The 115 brands come from the registries of v0.20 to v0.23 and v0.44, through v1.37's naming floor. None was added or chosen for this study. The full declaration is §7 of the pre-registration, copied from v1.37 §11 with the changes listed there.

- **Headphones are out.** The employer's group sells them and Denon belongs to it (v0.45 pre-registration §8, correction of 2026-11-10). v0.46 and v0.64 left the category out of their choice tests for the same reason, and this study follows them.
- **Agency ties stay in, and are taken out in a sensitivity run:** Eucerin, BMW, Jack Daniel's, Chevrolet, Bentley and the service units GRO01, HOT03, HOT05, INS13, PHA06, QSR02, QSR06, QSR08, QSR09, QSR10, QSR13 and QSR14 (v0.62 DEVIATIONS Entry 0, Part F; v1.28 DEVIATIONS Entry 0), as far as they are among the 115. The run drops them as missing brands, as predicted rivals and as the most-named brand.
- **Supply ties** (Tesla, Hyundai, tier-2/3 suppliers in cars, Walmart, Kroger, IHG) are disclosed and treated as in the source phases.
- **The per-brand table** puts brand names side by side, tied ones included. One rule makes every row.

### Part B. The drafter's own hostile review of the first draft

| # | Objection | What was done |
|---|---|---|
| 1 | A popular brand would look like a good prediction for everyone | The first test subtracts how often the same brand is named when other brands are missing. A test sends everybody to one brand and checks that nothing is confirmed |
| 2 | Beating chance is too easy; a popular name is the simpler guess | The second primary test sets the rival against the listed brand AI named most in v1.37, and the two are always reported together |
| 3 | The prediction could be adjusted after seeing answers | It is v1.37's published table, copied by script and compared with v1.37's commit in a test |
| 4 | With twelve answers a brand, a row in the table can mislead | The table prints counts, "clear heir" has its own bar (raised in Entry 1), and no row is called significant |
| 5 | The same models made the predictions and give the answers | Said in §6: a pass shows consistency within these models. Predictions rest on other questions, asked days or weeks earlier, and Google's model differs for services |
| 6 | Answers outside our lists would vanish | They are kept by name in the table and counted as misses for both guesses |
| 7 | "Sold out" makes no sense for insurance or a closed store | Each category has its own first situation, and the second is neutral; both are reported apart |
| 8 | A share of 12% could be sold as a success | §5 says that a pass can go with a small share, and the share is printed in the same sentence |
| 9 | 16 brands have no predicted rival | They stay in the table and in the "elsewhere" average, and leave the two tests, by rule |

### Part C. Contingencies declared before any call

Logged here before scoring if used: a stopped model; the pause; the cost stop; a name that the list doesn't accept, seen after coding. Such a name is reported and never added to the tests.

## Entry 1 (ex ante, 2026-12-22): independent review before the lock

A separate session of Claude (Opus 5.6) that had not written the kit reviewed it before the lock. No person reviewed the code. No model had been asked anything. The reviewer regenerated the 116 predictions from v1.37 (commit `b76531ab`) and got the same file, reran the power table, tested the scorer on nine made-up truths and checked the prices on the vendors' pages. Verdict: lock after fixes.

**Changed before the lock**

1. An answer that names no brand has its own code and can't appear as a brand or an heir.
2. Spellings the coder missed were added ("M·A·C", "Pilot", "Optum", "Loreal", "Mc Donald's"), and a test reads back every accepted name.
3. "The biggest brand" is now "the listed brand AI named most in v1.37". A harder popularity guess, the usual substitute, is reported without a verdict.
4. An interval above zero that ends below 3 points is UNDETERMINED, because the first text let it be confirmed and falsified at once.
5. A clear heir needs two thirds of the answers and at least 8, two models and both situations. The table prints counts, shows ties, says how often the predicted rival was named and lists received buyers from 3 answers on.
6. The table carries the author's interests and marks tied brands. No client sees any of it before publication.
7. Rite Aid is out as a missing brand and as a rival (S1). The reviewer proposed keeping it with a sensitivity run. The study's coordinator chose to remove it, because a chain that closed in October 2025 can't lose or receive a buyer. The predicted rival of Albertsons Pharmacy is now Publix Pharmacy, the next on v1.37's list. The study has 115 brands, 99 predictions and 1,380 calls.
8. Wording of two situations (S2). Insurance: "they don't offer it where I live". Hotels: "I was going to book a hotel room with [brand]".
9. Three more power rows with many answers outside the lists, and that share beside each verdict (S3). The rival explanation of a pass (S4). The commit of v1.37 and its warning on two brands (S5). The undercount of hotels (S6). Joined spellings of outside brands (S7). A clean run without tied brands (S8). `LOCK_NOW.md` repaired (S9). M1 to M7 as proposed. For M5, the verdict file is written last.

10. After the fixes, the reviewer checked the corrected kit and asked for two last edits, made before the lock: "None", "N/A", "Unknown" and an answer with a question mark also count as naming no brand, and the search for keys in the raw file covers more key formats. Neither changes a prediction, a question or a primary statistic.

**Applied in another way, with the reason**

- S2, hotels. The reviewer's "one of [brand]'s hotels" gives "one of Choice Hotels's hotels" and "Four Seasons's hotels". "Book a hotel room with [brand]" reads well for all eight.
- S9, Claude's batches. The collector is generated from v0.66's and its functions aren't changed. `score_v0_69.py --served` counts served models without showing an answer, and `LOCK_NOW.md` asks for it after the first batch. Answers from a wrong model are left out by the coder in any case.
- Names such as `H_Rival_Beats_Biggest` and the column `biggest` stay in the code. The text says what they mean.

**Not changed:** the models, the primary statistics, their bars of 1.5 and 3 points, and every other prediction. Effect on verdicts: none exists yet.
