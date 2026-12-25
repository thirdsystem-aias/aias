# v0.93 log. Entries are added in order; after the lock none is edited.

## Entry 0 (before the lock, December 25, 2026): what was done with the real answers
- The reader was written and tested on made-up text, then tuned on 783 answers of v1.29. The registration's rules, the bar, the scorer and the power runs were committed (83128ffa) before an answer of v0.75, v1.44 or v1.28 was opened.
- `score_v0_93.py --strings` then read those answers and saved the strings that open an entry, in alphabetical order. No count, share or place was printed or saved. A second listing showed which strings were read as which brand, also without counts.
- **A slip.** The check of the reader on the tuning answers was repeated after the brands had been sorted, and it printed totals: 955 listed and 1,277 unlisted names in skincare, 1,496 and 862 in makeup, 1,430 and 2,343 in spirits. So coverage in the tuning answers was known for these three. They were taken out of the study's word for that reason. The rule went from "at least 9 of 11 cover, at least 3 miss" to "at least 6 of 8 cover, at least 3 miss". Nothing about the other eight had been counted.
- The reader changed after the strings were seen. Registration, section 3, says how.
- Conflict of interest: the general statement of December 24, 2026, with "some of those brands are in this study", since the registrations of v0.75 and v1.28 list ties.

## Entry 1 (before the lock, December 25, 2026): the second sort and a separate review
A separate session of the same AI model did both. It wrote no part of the kit.

- **The second sort.** The session read section 3 with its figures masked, sorted the 330 strings and committed them (95b48fcd) before it opened the first sort. Both agree on 327 of 330 (99%; kappa 0.97). The two sorts come from the same model, so this shows that the rule can be followed. It doesn't show that the rule is right.
- **What agreement hides.** 67 of the 330 strings are in none of the three files and counted as "no brand" in the comparison. In the full list there are 2,902 of 10,545. The strings were printed before the brands were known. Once they are, these strings stand under a brand or inside a description, and the reader passes over them: `--unsorted` prints 0.
- **The three that differ.** "Ayla Beauty" is a shop, and shops are left out of skincare: taken out of the brands. "Sam's" is Sam's Club, and was in no file: added. "Pet Meds" was read as the online pharmacy PetMeds by the first sort and as a kind of product by the second: the first reading stays.
- **What the three say about the rule.** It is clear on slogans and products. It is thin where a shop carries its own label, where a name is cut short and where a brand's name is a plain description.
- **One brand under two names.** 21 entries had split a brand in two ("PetMeds" and "1-800-PetMeds", "Tower 28" and "Tower 28 Beauty"). They are joined. Split names would have made missing brands look rarer.
- **The reader.** "Owned by Walmart" counted for Walmart; it names an owner and no longer counts. Two strings were read differently when the rows of the files were shuffled; the longest name now goes first and the order plays no part.
- **The scorers.** A third scorer and a small reader were written from sections 3 and 4 alone and committed (9bd4ebae) before the other scripts were opened. On 3,000 made-up categories the first scorer and the third give the same words and figures. The second scorer differed in 519 of them: it dropped a question whose answers name no brand. It now keeps it. On 660 made-up lists the two readers find the same brands. The scorer crashed when a category had no answers; it doesn't now.
- **What the first session had seen, more exactly.** Its tuning script, as saved three minutes before the bar was committed, prints the totals of listed names and of unsorted strings in skincare, makeup and spirits. No unlisted brand had been sorted, so this was no coverage. It was a rough first sight of the same three lists. The registration said that the bar was "set before any count"; it now says "before an answer of v0.75, v1.28 or v1.44 was opened". The bar stayed at 90% from the first commit on.
- The reviewer computed no coverage of any real category.

## Entry 2 (before the lock, December 25, 2026): the verdict is taken out
The review found that a "confirmed" was almost out of reach before the count (registration, section 2). The bar, the words by category and the word for the study are gone. The reader, the three files, the coverage formula and everything in section 5 are the same. The version with the verdict is in the history (61961817). `blind_v0_93.py`, the reviewer's scorer, still has the old words; it was frozen before and isn't used for the count.
