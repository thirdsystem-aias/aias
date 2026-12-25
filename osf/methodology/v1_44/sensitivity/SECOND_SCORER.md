# The second scorer of v1.44

`second_scorer_v1_44.py` works out the three registered tests again from the coded answers. It shares no code with the locked scorer. It was written on December 24, 2026, before any call, by a session of Claude Opus 5.6 that had read the registration, the log of deviations and the format of the files, and had not yet read the maths of the locked scorer. It is the same AI model that wrote the study, so it may share its blind spots. No person checked it.

**What its first version found.** On December's six questions it gave the registration's reliability for each category to the last digit. On made-up answers it then differed from the locked scorer in four details that the registration's text doesn't settle:

| # | Detail | First version | Locked scorer, and now the second one |
|---|---|---|---|
| 1 | "t and e are added up over the three categories" | plain sum | weighted by the brands of the category, less one |
| 2 | The bridge's interval | on the scale of the reliability | on Fisher's scale |
| 3 | December's six with the six on the day, if one of the six is missing on the day | the same questions on both sides; a figure even with fewer than five | all six of December; no figure with fewer than five |
| 4 | "Each brand is left out in turn" | one jackknife for all brands | one for each category |

The locked script is part of the registration, so its choices are the registered ones. The second scorer follows them now. `BLIND=1` runs the first version's choices.

**How much they matter** (`agree_worlds_v1_44.py 25`: 29 made-up worlds, 725 draws). The second scorer gives the same figures as the locked one in all 725, to six decimals. The first version gives another label on the primary test in 1 draw, on the bridge of 24 questions in 57 and on the third test in 5. So the second test is the one where the wording leaves room. Block 6 of the run sheet prints the first version's labels on the real answers, and the paper reports them.

`check_raw_v1_44.py` looks for keys and account details in the raw file before it becomes public. `text_versions_v1_44.sha256` lists the checksums of the texts and programs that make the paper, the report and the site page.
