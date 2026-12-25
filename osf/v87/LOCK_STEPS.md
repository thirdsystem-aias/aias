# v0.87: from draft to result. Every step needs Pablo's go for the lock.

1. Separate review. The reviewer labels first (`prereg/TYPE_RULES_v0_87.md`), then attacks the text and the code.
2. In the text: the draft line at the top becomes "Locked on <date>". Then, in `osf/v87/scripts`:
   `python3 -B tests/test_v0_87.py` · `python3 -B inputs_v0_87.py --check` (2,268 answers) · `python3 -B lock_v0_87.py --manifest`
3. Commit. Tag `v0.87-prereg-r1`. Push branch and tag.
4. Deposit `osf/v87` at OSF `ec6wh`, folder `v87`.
5. `python3 -B lock_v0_87.py --anchor`, commit.
6. `python3 -B score_v0_87.py`, once. Then `python3 -B score2_v0_87.py`: it must print SAME.
7. Commit `data/`, deposit, publish whatever came out.

If the reviewer files labels, a test that pins only the first set still passes; `score_v0_87.py` picks the second file up by its name.
