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
