# v1.46 DEVIATIONS

## Entry 0 (ex ante, 2026-12-25): what was known before the lock

- **Tuning.** All seven counts were run on v0.75, v1.29 and v1.44 in five categories before the text was written. The first run of the rule picked another way of counting by 0.008; the line on level ways came after it (registration, section 3).
- **The test answers.** They were opened by program to check that they load. Printed: 1,584 answers, the numbers of brands and questions by category, and 0 differences in 6,264 cells against v0.44's published codes. The first two lines of v1.29's table of codes were also printed: one answer on headphones, two brands. No rate and no figure of the test was printed.
- **Conflict of interest.** The lists of brands are those of v0.44, v0.19 and v0.22, unchanged, and their records of ties stand. Denon and the supply ties of car brands are named in section 11 of the registration.
- **Review.** See Entry 1.

## Entry 1 (before the lock, 2026-12-25): what a separate review changed

A second AI session, which wrote none of the study, reviewed it. It computed no figure of the test.

- **A scorer from the text alone.** It was committed before the other scripts were opened (`review/score_blind_v1_46.py`, kept as it was). It agreed on the figure, the interval and the pairs of the plain share. It read "the set" in step 6 as both sets together, where the first two scorers take the question's own set. In 80 made-up studies that changed 21 words. The step now says which set. The meaning is that of the first scorer, which is also how the pairs were counted in the choice. `scripts/score3_v1_46.py` is the same scorer with that reading corrected, and it runs after the other two.
- **The question.** The title asked whether the share of mentions depends less on who wrote the questions. The test can't tell writers from chance differences between questions, so the title now asks what the test answers (section 6).
- **The choice.** Section 3 now says what the line on level ways did. The share within each answer is printed beside the winner in all eight categories.
- **What the share of mentions hides** has its own table (section 7).
- **What had been seen.** v1.29 published the average number of listed brands an answer for each of its two sets, over five categories together. The first text didn't say so. Nor did it say that two lines of codes had been on the screen.
- **Made-up AIs.** Four lines were added to `power_v1_46.json`, with the coverage of the interval. The eight earlier lines are unchanged to the last digit.
- **Declarations.** The ties with the makers of the models were missing.
- **Not changed:** the way of counting that is tested, the data, the figure, the bar and the rule for the word.
