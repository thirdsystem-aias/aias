## Entry 4 (post data, 2026-12-24): which measure chose the predicted rival

**When.** Written after the result and after Entry 3. No locked file, code, score or verdict is changed.

**1. What the prediction is.** The rival is the first brand of v1.37's list of brands "closer than size". The registration, the script, the report and the study page all say so: a brand named beside another more often than its popularity explains. That list ranks a plain log ratio of answers that name both brands to answers expected from their naming rates. §1 of the registration mentions the list right after v1.37's result that departures from size repeat (reliability 0.58). That result used a stricter measure, which also takes out each brand's general tendency to appear in company. The list doesn't take it out. The plain ratio repeats somewhat less (0.53, post hoc).

**2. The same tests with the stricter measure (post hoc, no verdict).** The rule of the list was applied to the stricter measure, Rite Aid left out as before. It gives every one of the 115 brands a rival. For the 99 brands of the tests, 55 keep the same one.

| Rival chosen by | Brands | Rival | Elsewhere | Most named | Rival minus elsewhere | Rival minus most named |
|---|---|---|---|---|---|---|
| Plain ratio, as registered | 99 | 16.2% | 3.8% | 20.6% | 12.5 (6.4 to 19.1) | −4.4 (−12.2 to 3.6) |
| Stricter measure, the same brands | 99 | 13.3% | 3.1% | 20.6% | 10.2 (5.2 to 15.5) | −7.3 (−14.7 to 0.0) |
| Stricter measure, all brands | 115 | 12.6% | 3.0% | 20.9% | 9.6 (4.9 to 14.6) | −8.3 (−15.7 to −1.1) |

With whole categories resampled, the last interval runs from −25.4 to 6.7. No answer named this rival for 89 of the 115 brands.

**3. What it changes.** No verdict. The gain over other missing brands is there under both measures. Neither measure makes the predicted rival a better guess than the brand AI names most, and the stricter one does worse. The report's advice stands: ask AI directly, and don't plan around a list of rivals taken from older answers.

**Files.** `corrections/ranking_steps_2027-01-01/code/w464_v137_v069.py` and `results/v137_v069.json`. Written and run by a Claude session; no person checked them. All post hoc.
