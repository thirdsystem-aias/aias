# v1.11 Paper B: deviations after amendment r2

Entries after amendment r2 (locked 2026-12-02), recorded 2026-12-23 to 2026-12-29 by the runner; pending the author's review.

1. **Labellers as run.** Students R01 to R08 (r2 said R01 to R07): an eighth student (on-time sign-up, found after the lock) took packet R08. Prolific raters R09 to R18 (10, r2 said 11, R08 to R18). R09 was run on 12-03 as a duplicate of the R18 study with "block original participants".
2. **Prolific pay $11.62 per rater** (r2: $10.00). One shared completion code (CRD32J6D) across the ten studies.
3. **Forms built and run by the chat** (Apps Script `Access.gs`: openForms_, openTestForms, openLabelForms, trashTestForms, buildRunner, startAutoBuild, listSignups, setProlificCodes, setR09Code, and read-only checks checkProlific, checkStraightLine, submitTimes).
4. **R04 excluded under r1 §10 (a) / r2 C:** submitted 2026-12-15 13:44:24 New York, after the cut-off (end of 12-14). Its 58 units keep their other label. A non-registered sensitivity with R04 included gives the same verdicts (results_nonreg_with_R04.json).
5. **Analysis started 2026-12-23, before the 12-28 withdrawal date**, on the author's decision. No OSF deposit or public output before 12-29. Any withdrawal received by 12-28 is removed, the scripts are re-run, and the paper reports that run; the label file's SHA-256 is recorded then.
6. **Item code 649E4** was turned into the number 6490000 by Google Sheets in the labels tab (2 rows, R02:42 and R04:57). The analysis takes every item code from the packets by (labeller, position) and checks all other rows match exactly.
7. **Δ computation detail.** r1 says α_JH and α_HH for Δ are both on "the units that enter α_HH". Units J1 failed or judged not about the brand have no J1 valence, so Δ uses the 428 units that enter α_HH and carry a J1 valence; α_HH on all 442 units is reported for V0.
8. **Part 2 IL source and coverage.** r2 F says "AI Identity Load from the locked v1.6 pathway" without naming the file. IL-Direct is read as v0.37 reads it (R_cult_total − R_cat_total, `osf/methodology/v1_7/data/v1_7_cpc.csv`), which covers skincare, cosmetics and automotive only, so 24 of the 57 qualifying brands carry an IL value. Rare Beauty appears in both skincare and cosmetics; its IL is the mean of the two values (9.5). Part 2 follows Part 1's exclusion of R04.
