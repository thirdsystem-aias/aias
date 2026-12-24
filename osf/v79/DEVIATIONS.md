# v0.79 (known by people, named by AI): DEVIATIONS

Every change after the lock gets an entry with its date, whether it was made before or after the data it touches, its cause, and its effect on each verdict.

## Entry 0 (ex ante, 2026-12-24)

### Part A. Conflict-of-interest handling

**The list against the table of ties.** The 177 brands were compared with the program's one table of ties (version 1.1, December 23, 2026), supply ties included. It gave 25 brands a mark; 15 of them had none in the first draft: Kroger, Sherwin-Williams, M&T Bank, KFC, Burger King, Dunkin', Pizza Hut, Olive Garden, Popeyes, Pepsi, Nike, New Balance, Delta, Marriott and Hilton. Five brands were compared again under the table's spelling (Hampton, DoubleTree, JetBlue, Citibank, MetLife). Every row, with its kind of work, years and address, is in `prereg/inputs/ties_v0_79.csv`.

**Added here.** Home Depot, Lowe's and Sam's Club sell Samsung products and aren't in the table. For the first two a page was found (addresses in the file). For Sam's Club it is common knowledge, with no page opened. Wayfair "may sell Samsung products" in the first draft; no page was found and it has no mark.

**One source only:** Kroger, Ross Dress for Less, Olive Garden and Delta for agency work, and every supply tie.

**Past employer.** Johnson & Johnson Consumer Health and Kenvue, 2018 to 2023. Lactaid's own page is "published by Kenvue Brands LLC" (https://www.lactaid.com/about-us, read December 24, 2026).

**The makers of the models, and the group's companies.** The paragraphs are those of v0.80 and v0.73, with one sentence on what is asked. Their sources: v0.73's `DEVIATIONS.md`, Entry 0, Part A, and v0.75's, Entry 2. Samsung's three money products: v0.78's registration, §7.

### Part B. The drafter's own hostile review

| # | Objection | What was done |
|---|---|---|
| 1 | "AI names famous brands" is known | It is `H_Known`, a check. The main question is what a survey adds to searches |
| 2 | A primary test that can hardly be refuted | True, and printed in §0 and §6. A floor of 0.30 would refute it in about 62% (tie 0.6) or 36% (tie 0.8) of worlds where searches are all that matters, against 20% or 4% with 0.20 (200 worlds). It would also say less. The floor stays at 0.20; the reviewer is asked about it |
| 3 | `H_Adds` passes for an AI that follows sales or chatter | §7 allows no sentence about fame as a cause |
| 4 | The gate could be tuned after seeing the search numbers | The lock comes before the first request. The gate is read once |
| 5 | Terms could be picked to help | One term a brand, fixed now; a second only if the first reads zero |
| 6 | A topic that is alive but wrong passes unseen | It would, and it is limit 4. Looking the topics up beforehand would cost 177 requests |
| 7 | The price steps are the drafter's opinion | Each has a source or says that it has none, and the test is given with the confirmed ones alone |
| 8 | The drafter has seen these models answer half of the questions | Said in §1. Every result is also given for the nine kinds that those two studies didn't ask about |
| 9 | A brand's regional reach isn't held constant | An AI that passes over regional names passes no test falsely (§6) |

### Part C. Seen before the lock

Survey ratings, page views, price steps and years. The published answers of v0.71 and v0.73 on eight of the kinds, read by the program that codes names, with the counts for each brand. The checks of the 60 price steps and 15 years. No search number and no answer to this study's calls.

### Part D. The reader

It is `score_v0_73.py` at tag `v0.73-prereg-r1` up to its statistics, with this study's names. Three changes: a dot in the middle of a line between two letters reads as a point ("M·A·C"); "The principal choice" in running text names nobody; "5/3" is Fifth Third. After them the reader gives v0.73's published code on all 420 answers of the kinds that both studies ask about, for the brands that both list. On v0.71's 1,296 bank answers every accepted name found by a plain search of the text was also coded, except "Citizens" inside "First Citizens", which is another bank. Of 61 awkward answers that the drafter wrote, the reader missed 2 before the changes and none after; one more was added with the third change.

### Part E. Price steps and years

Of 60 steps that rested on knowledge or trade terms, a page confirms 44, partly 5, none 9, and 2 meet a page that says otherwise. All 15 years hold. `prereg/inputs/sources_v0_79.csv` has the page and the words for each. Pages were read through a tool that summarizes them, some in stored copies.
