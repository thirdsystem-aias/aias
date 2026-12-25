# v0.96 log. Entries are added in order; after the lock none is edited.

## Entry 0 (before the lock, December 25, 2026): what was done, in order
- The public list of tests, with every result, and the expectations in the registrations were read first. So the first part isn't blind (registration, section 2).
- The coding rule was committed (6d59faea). Then the program's coding was committed without being read. Then the hand coding. Only then were they compared.
- The first run of the program showed two faults: a number shared by several tests was read as each of them, and parts headed "Predictions" were read only where a sentence repeats the word. Both were mended once. The first run and its agreement are kept (`coding_b_first_run_v0_96.csv`, `agreement_first_run_v0_96.json`). The hand coding wasn't changed after the comparison.
- The hand coding uses the passages of v1.11 for v1.20, because v1.20 says that v1.11's predictions stand.
- For v1.7 the second revision of the registration was read, because the third was written after its result.
- No hit rate, lead or gain was worked out on real results. The scorers were tried on made-up results only, and they refuse to run before the lock.
- The forecasts were written from the registrations and drafts named in section 5. No answer, search number or status of v0.79, v0.80, v0.81, v0.85, v0.86, v0.89 or v0.90 was opened.
- Two corrections of published labels are used: v0.36 `H_RegimeAutonomy` (entry 37 of the public log) and v1.8 `H_PositionalDissociation` (entry 26).
- One session of Claude did all of this. No separate review has been done.

## Entry 1 (before the lock, December 25, 2026): the separate review
A second session of the same AI model, which had written no part of this study, did the following in this order.
- It read the coding rule, the list of tests with the results hidden, and the registrations, and coded the expectation of all 258 tests. The file was committed (7c524cc5) before the first coding, the program's coding or the text of this registration was opened. It searched the registrations with a wide list of words and read the parts that came up and the parts headed as predictions. It didn't read every page. Notes of the program that it had loaded tell some published results.
- It wrote a second set of 24 forecasts from the seven texts and committed it (80532dc3) before it opened the first set.
- It compared. The two readings agree on 245 of 258 tests (95%, kappa 0.92).
- New rule for the main test: only tests on which the two readings agree. That takes the main set from 80 to 78. The rule was written after the differences were known and before any hit was counted. Before that, the first coding alone was to count.
- `H_Next` needs eight tests in place of ten. If v0.79's gate stops, seven tests are gone and nine are left, so the old number made a label impossible for a reason that has nothing to do with our chances.
- The first set gives no chance to NO ROOM, a registered ending of v0.89's check with a complaint. The scorer stopped at it. Now it prints a chance of zero. The first set wasn't changed.
- Added: the gain over equal chances; the score of the second set and the difference between the sets, without a label; a scorer in exact fractions; a refusal to write a count twice; no crash with an empty or one-study file; the paragraph on the group of twelve studies.
- The seven texts that the forecasts rest on were checked again by SHA-256 on December 25. The drafts of v0.86, v0.89 and v0.90 were the newest ones on their branches.
- No hit rate, lead or gain was worked out on real results.

## Entry 2 (before the lock, December 25, 2026): a fourth scorer, written blind
A third session of the same AI model, which had seen no script of this study, did the following in this order.
- It read sections 3 to 5 of the registration and the header lines of the csv files, wrote `score4_v0_96.py` and committed it (dc2c0a28, SHA-256 47332c97f8f0c2bd6fb2d992e6f8fd46c894fba0294d4968a2a2e9cb677a93ac). Only then did it open the other scripts.
- On made-up results the fourth scorer agreed at once with the others on `H_Next`. On `H_Beats_Yes` it gave other labels and figures. The reason was the text: sections 3 to 5 speak of "confirmed" and "falsified", and the files say YES and NO. Section 3 now names the words. The fourth scorer was changed to use them, so on this point it isn't blind any more.
- Three more things could be read in two ways, though all scorers had read them alike: an interval between 0 and 10 points meets two rules (the first line wins), which ending of `H_Closer` and of v0.90's `H_Known` gets which share, and how the interval is centered. The text now says so.
- Holes: an empty or misspelled result was counted as a wrong expectation by the first three scorers, and the third scorer gave a figure for an ending that doesn't exist. A test missing from one reading ended in a crash. All four scorers now stop with a message. A correction in January for a test that isn't in the list stops the count too.
- No rule, bar, coding or forecast was changed, and the made-up tables are the same as before.
- No hit rate, lead or gain was worked out on real results.
