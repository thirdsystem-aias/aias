# v1.47 log. Entries are added in order; after the lock none is edited.

## Entry 0 (before the lock, December 25, 2026): what was done with real answers, and what was tried

- **Used for tuning:** the coded answers of v0.75 (grid and archive) and v1.44 (older models), by `scripts/tune_v1_47.py`. All were public and had been scored for their own studies. The drafter looked at brand by trait effects in v0.75 and at the misses on the archive's situations and on today's six questions before writing the rules.
- **Read before the rules:** v0.80's registration, its log and its questions. No answer of v0.80 existed.
- **Tried and dropped.** Traits for being in a hurry, having been let down and being in one's thirties (little or no effect in v0.75). Predicting today's six questions (best, popular, critics, celebrities, hidden gems) from the grid: the model missed a little less than the brand's average on most of them and more on some, and both missed by 20 to 47 points on most. So nothing is claimed about such questions. A rule that would offer a figure for one brand if a margin of 20 points held is now a printed figure without a label, because no made-up world in which price moves brands reached it.
- **A finding of the tuning that weakens the idea.** On the archive's low price questions the plain average of our own low price questions missed by less than the model (19.1 against 21.7 points). It became the second test.
- **Second scorer.** Written from the registration's text in plain Python, by the same session that wrote the first. On 40 made-up sets of answers both gave the same labels and figures. No other session has reviewed this kit yet.
- **Conflict of interest.** The general statement of December 24, 2026, with "some of those brands are in this study", because v0.80's registration marks ties. The makers of the models: v0.80's registration, section 8.

## Entry 1 (before the lock, December 25, 2026): a separate review, and what it changed

A session of Claude (Opus 5.6) that had written no part of the kit reviewed it. No answer of v0.80 existed. Entry 0 describes the first draft; this entry wins where they differ.

- **The main test.** The first draft tested the model against the brand's average and called the study a prediction "from what the questions ask for". Its test only covers price, and on older answers the plain average of our own questions of the same price did better than the model. So the title and the texts now say price, the figure for the same price is the main test, and the model is the second. Both choices rest on answers seen before (section 3).
- **The traits, coded blind.** The reviewer coded the 384 questions of the other makers by hand before opening the program's codes. SHA-256 of that file: `308f21647bff7eb9da23bb22dbc4922e879fdd6b1660e8499bd4e5eac589636b`. It had read the totals for each price in the draft (117 and 48). Two codes of 1,152 differed. The rule is now written in words in section 4. One question changed: `coffee-google-09` asks for mid-priced coffee, so it is no low price question. The low price questions are 116.
- **The second scorer.** The reviewer wrote one from the text before opening the scripts (SHA-256 `a35dcae9621ed9dbcaced3db9c1050f00e8d50f62998061aeade33e9b990a5e4`) and ran it against the first on 60 made-up sets of answers with holes and ties. 58 agreed. In the two others one model had no answers on one price in two categories, and the first scorer divided by zero. A price now counts only with three of our own questions as well. The reviewer's program, changed for the new main test, replaces the earlier second scorer. After that change the two were no longer written blind.
- **Five names.** v0.80 asks for five names, and the older answers are free text. The tuning now also counts only the first five names of each older answer. The order of the methods is the same, the misses move by about two points or less, and the margin comes from that count.
- **The margin** now stands around the figure for the same price, and its size was worked out again (0.96 × √( p(1 − p) )).
- **If v0.80 fails.** Categories that v0.80 can't use are out. Without a result of v0.80, or with fewer than 14 usable categories, the study prints NO RESULT.
- **The anchor's time.** The scorer refuses if v0.80's first call came before this study's anchor.
- **Side figures** no longer carry labels.
- **One statement was wrong.** The draft said that none of v0.80's 48 questions asks for the best. The word is in many of them, always with a need or a price. Section 4 says so now.
