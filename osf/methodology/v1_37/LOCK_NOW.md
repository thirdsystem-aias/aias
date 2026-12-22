# v1.37 (rival sets): lock and run

Run from the repository root of a checkout of branch `v1.37`, with the program's Python (`P`). `S` stands for `osf/methodology/v1_37/scripts`. No step calls a model or costs anything. Nothing here runs without the author's go.

| # | Step | Command | Pass |
|---|---|---|---|
| 0 | Check that the number is still free | `git ls-remote --tags --heads origin '*v1.37*'` | Prints nothing |
| 1 | Tests, manifest, counts | `P -B S/tests/test_v1_37.py`; `P -B S/lock_v1_37.py --check`; `P -B S/score_v1_37.py --gates` | 19 pass; "manifest up to date"; published 152, 125, 571; corrected 152, 126, 576 |
| 2 | If v1.36 has run by now, add an entry to `DEVIATIONS.md` saying when and what had been seen, and commit it | git | Done, or v1.36 has no result |
| 3 | Annotated tag on the current commit; push the branch and the tag | `git tag -a v1.37-prereg-r1 -m "v1.37 pre-registration lock"`; `git push origin v1.37 v1.37-prereg-r1` | `git ls-remote --tags origin 'v1.37*'` shows two lines |
| 4 | Anchor file; commit and push it | `P -B S/lock_v1_37.py --anchor`; git | "anchor written for" and the commit |
| 5 | Deposit `prereg/`, `scripts/`, `DEVIATIONS.md` and this file, then `anchor/`, at OSF `ec6wh`, folder `methodology/v1_37` | the program's uploader | SHA-256 read back and equal |
| 6 | Run once (about 10 minutes; use nohup and a log) | `P -B S/score_v1_37.py --run` | "written once: v137_results.json" |
| 7 | Commit `outputs/`, push, deposit it | git, uploader | |

**After step 3 nothing in `prereg/` or `scripts/` may change or be added.** The scorer compares both folders with the tag and with the manifest, input file and pins included, and refuses if anything differs. Always pass `-B`, so that Python writes no cache files.

**If the run stops midway,** no result file exists. Write a `DEVIATIONS.md` entry with the cause before running again.

**For the author, before step 3.** One sentence was left out because it isn't on record: whether Third System has clients on the day of the lock. If he wants it, it goes in as a dated entry in `DEVIATIONS.md`.
