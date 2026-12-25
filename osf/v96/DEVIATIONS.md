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
