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

## Entry 3 (after the lock and before the count, December 25, 2026): the texts

**What.** The paper, the report for managers and the site entry were written on December 25, 2026, before any coverage was counted. There is no verdict, so there are no endings to choose from. The sentences change with seven conditions: whether all, some, one or none of the categories has a figure; whether the lowest and the highest figure are printed alike; whether a missing brand stands in an open top five; whether the places lost differ between categories; whether hotels have a figure; whether a list is above 90%; and whether a name in an open top five is no missing brand of its own. A program takes the figures from `v93_counts.json`, `v93_brands.csv` and `v93_anywhere.json`. This entry was made at 11:34 US Central on December 25, 2026, and no count existed. A second session of the same AI model, which had written none of the texts, then read them as a critic. Its changes are listed below. They were committed at 11:22 US Central on December 25, 2026, in commit ffdda45e, and no count existed then either.

**Read from the registration by program, word for word:** what no figure can say (section 7), the group of twelve studies (section 10) and the statement of interests (section 11).

**What the texts add to the registration.** None of it changes a rule or a figure.
1. *A headline.* The texts open with the lowest and the highest category. The registration fixes no headline.
2. *Order.* Tables and chart run from the highest coverage to the lowest. The caption says that the order says nothing on the quality of a list.
3. *Ends of a range* above 100% or under 0% are printed as 100% and 0%. The files keep them as they were worked out.
4. *Names.* The report prints the three missing brands named most in each category, and the paper up to 12. The public file has all.
5. *Seen before.* A star marks skincare, makeup and spirits everywhere, because their coverage had been seen on other answers.
6. *Advice.* Read a place as one among the brands we follow, beside the coverage of its category, and read Presence as it stands. Both are in section 7.

**Two faults of the locked files, found by the second session before the count.** Neither file is changed, and the count follows them as they are.
- *Owners.* Section 3 says that the file of other brands names the owner where a company on our list owns the brand. It does so for hotels only. Vons (Albertsons) and Old Navy (Gap), for example, have no owner in it. So "coverage with owners" is a figure for hotels, and the texts print it for hotels only and say why.
- *Names.* 22 names in that file are no missing brand of their own. Ten are other names of listed brands: Anastasia, Bobbi, Charlotte and Haus in makeup, Panda in fast food, Good Neighbor and Optum in pharmacies, "Murphy USA" (for "Murphy" alone), Pilot and Quick Trip in convenience. Five are short names of other missing brands: IT, Milk and Zao in makeup, Poli in spirits, Mansur in luxury fashion. Seven name no brand of the category: Cachaça and Sambuca in spirits, "Lodge at" in hotels, Adaptive and Tall Size in clothing, Farmacia and Family Pharmacy in pharmacies. The first and the last kind lower coverage a little. The texts leave all 22 out of the lists of missing brands, mark them in the tables of places, say if a category's top five has a missing brand only through one of them, and print the most that a right reading would add to a category. This list was made from the file alone. How often the names stand in the answers wasn't looked at.

**What else the second session changed.** The site's first line spoke of the share of brands; it's the share of recommendations. "What we found" is now "What we counted". The advice to look up rivals is out. The site entry had no caption for its table and has one.

**No category and no list is called good or bad, and no text uses confirmed, falsified or undetermined.** A test holds this.

**What was looked at.** The made-up results have invented brand names. No answer, no code of an answer was opened. The first session opened no file of names. The second read the files of names, which are public, for the check above.

**Tests.** Eight kinds of made-up results and 12 drawn ones, counted by the study's own scorer.

**SHA-256 of the files**

```
d9a2a8802700b2bed5d17ff29b9b6deca2c0576eaa921bf93a4e6acca6558f7b  papers/v0_93/texts_v0_93.py
9d370aee64b48e4b7dfca346256294fa15661d5516efd4c191ff616b86b9bd5e  papers/v0_93/v0_93_paper_template.md
10da155ad76637ea491c83dc2ede05506f19ee4ffbe689c1a776dfefacc9d3a9  papers/v0_93/texts_kit.py
e2df0382ddc2bb554abd1d5573deb4f4949178afb9d95f3ada5db41aded8471f  papers/v0_93/tables_as_tabular.lua
f123dc08b64a9fd1fcfa3af41d121e181e41e82fc6fb86d3e4906f743faff405  papers/v0_93/made_up_v0_93.py
50626bc45a90b13f50800232a081a4d34f45ac2eb8c5d44c939abe6ad7518b4c  papers/v0_93/test_texts_v0_93.py
```

**If a text changes after this.** The change gets its own entry, with the reason. Corrections of figures, layout and grammar are allowed. No sentence on what a figure means is made stronger.

**Effect on the question, the files of names, the reader, the rules and the scorers:** none.

## Entry 4 (after the count, December 25, 2026): fixes to the texts, and what was checked

**When.** The count was public before this entry was made (12:53 US Central on December 25, 2026). Whoever made these changes had seen the result. No figure of the count, no rule and no file of names is changed.

**Figures, layout and grammar.**
1. Two cells in the tables by AI and by study had a decimal that the others lacked (89.8% and 90.2%), left over from the bar that was taken out before the lock. They are whole percents now.
2. An empty cell read "none", which could be taken for zero. It reads "not asked", and the paper says what that means.
3. "Moves no category by more than 13 points" hid which category moves and sounded reassuring. The texts now give it: reading names anywhere in the text takes pharmacies from 66% to 53%.
4. "Our reports print coverage" was in the present tense and isn't true yet. It reads "will print".
5. Three names are written out for readers: TravelCenters of America (TA), Cincinnati Insurance, Drury Hotels. Names of brands keep their own small first letter (e.l.f., bareMinerals).
6. The paper now says that in grocery and pharmacies more than ten listed brands share the first ten places, and that all of them count in the median. With exactly ten brands the medians would be 2 in place of 4 for grocery and 0.5 in place of 1 for pharmacies.

**One paragraph added, and marked in the paper as worked out after the count.** It answers whether low coverage comes from a few big names or from many small ones. It wasn't registered. It takes the shares from `v93_brands.csv` and leaves out the 22 names of Entry 3. It says that the five names were picked by the same answers, so on new answers they would probably add less. It stands in the paper only.

**What was checked.** A program written apart from the scorers counted coverage, intervals, places, the missing names in the first five and ten places and the answers without a listed brand again from `v93_coded.csv`. All agree in the 11 categories, and so does every row of `v93_brands.csv`. The two medians of point 6 were the only difference.

**No sentence on what a figure means is stronger than before.** The tests of the texts pass.

**SHA-256 of the file that changed**

```
33222c4f9861ec1b9f9022e6088e49d0d20a3afb49ddba76f6899f3c33faf61d  papers/v0_93/texts_v0_93.py
```

## Entry 5 (after publication, December 25, 2026): one rule moves hotels a lot

**When and why.** This entry was made at 20:27 US Central on December 25, 2026, after the count and its texts were public. Another session of the same AI model checked the study as an outsider and found it. A second one counted it again with the study's own reader. Both knew the result. No figure of the count, no rule and no file of names is changed.

**What was wrong.** Section 3 of the registration and the paper said that one rule lifts coverage "a little". A short entry that holds a listed name counts for the listed brand alone, so "Hampton by Hilton" counts for Hilton, which is on our list. "Hampton Inn" counts for Hampton, which is missing. In hotels the rule decides 692 of 4,274 entries in the main answers, and it isn't little.

**The second count, worked out after the result and outside the registration.**

| Hotels | As counted | "Hampton by Hilton" as Hampton |
|---|---|---|
| Coverage | 41% (36 to 46) | 29% (25 to 34) |
| Claude Fable 5.2 | 33% | 28% |
| Gemini 4 Argon | 34% | 24% |
| Gemini 4 Carbon | 41% | 31% |
| GPT-6 Astra | 52% | 33% |
| Hampton, share of answers | 21% | 51% |
| Hilton | 65% | 41% |
| Marriott | 57% | 30% |
| Missing among the first five | 2 | 3 |
| Places lost, median | 4 | 7 |

If an owner added in any other form is read the same way ("Holiday Inn Express (IHG)", "JW Marriott"), coverage is 28% (23 to 32). If chains whose own name holds the owner's count apart as well, such as Hyatt Place and Hilton Garden Inn, it is 18% (14 to 23). Counted by owner it stays at 80% or more in the first three readings.

**The other ten categories.** We looked at every entry that the rule gave to a listed brand. None opens with a brand outside our list. Two entries in car insurance name a state's "Farm Bureau" and were read as State Farm, which moves no printed figure. In clothing, Nordstrom Rack and Saks OFF 5TH count for Nordstrom and Saks, as registered. Counted as stores of their own they would take clothing from 40% (35 to 46) to 38% (33 to 43). The range over the 11 categories stays at 24% to 92%.

**What changes in the texts.** The count stays as it was locked, and the second count stands beside it. The paper has it in the abstract, in section 3 with a table, in limit 9 and under the table of hotels. The report has a paragraph and a pointer in its table, and is now TS-BR-v0.93-r2. The site text says it too. The AIs shouldn't be compared in hotels by our table.

`posthoc_owner_v0_93.py` does the second count from the pinned answers. It stops if the registered rule doesn't give the published figure first.

**SHA-256 of the files that changed**

```
2bf056126e517d793a89728c9536313a99a1b5474a110bf7574e46ab098ffbb1  papers/v0_93/texts_v0_93.py
50ddd1566306657aca487d43cd158b0bdf60ae6a7eb0281b99420169eb2e74b5  papers/v0_93/v0_93_paper_template.md
ff1b89b40333f1977a2e39ef263739c828af0af73c52d1ab51e67149da01ab2b  papers/v0_93/posthoc_owner_v0_93.py
c061edb111c26b209a70f9b2493d511f4fdb08498e5240d4866d3481d36872fe  papers/v0_93/posthoc_owner_v0_93.json
```

## Entry 6 (after the result, December 25, 2026): a report in plainer words

TS-BR-v0.93-r3 is a report in plainer words. It is now the report on the study's page. Another session of the same AI model wrote it after the result, and a second one worked out its figures again from the public files. No person checked the figures. The earlier versions stay available.

SHA-256 of the PDF: `22ad8112f69f606fa30f24818b555902ecb7b4b95df3ac309e67f3d46f887ee5`

**Effect on the questions, the rules, the registered figures and the verdicts:** none.
