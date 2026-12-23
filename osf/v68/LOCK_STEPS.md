# v0.68: lock and run

Commands run from the repository root, with the program's Python. `S` stands for `osf/v68/scripts`.

| # | Step | Command | Pass |
|---|---|---|---|
| 1 | Tests, dry run, manifest | `S/tests/test_v0_68.py`; `S/acquire_v0_68.py --dry-run`; `S/lock_v0_68.py --manifest`, then `--check` | All tests pass; 2,520 calls; "manifest up to date" |
| 2 | Annotated tag `v0.68-prereg-r1` on the lock commit; push that branch and that tag only | git | `git ls-remote` shows both |
| 3 | Deposit `osf/v68` at OSF `ec6wh`, folder `v68` | the program's uploader | Every file verified by SHA-256 |
| 4 | Anchor file; deposit it; commit and push it | `S/lock_v0_68.py --anchor` | It names the tag's commit. The study is locked here |
| 5 | Free model list, then one neutral prompt a model | `S/check_models_v0_68.py --write`; `S/acquire_v0_68.py --feasibility` | Every seat filled by the model asked for |
| 6 | Collect, with no other paid collection running; run it again until it sends nothing | `S/acquire_v0_68.py --collect` | "result: done" |
| 7 | Commit and tag the raw answers; code them | `S/code_v0_68.py --code` | Few or no answers left out; no key or account number in the raw file |
| 8 | Score once | `S/score_v0_68.py --run` | `data/v68_verdicts.json` |

After step 2 nothing in `prereg/` or `scripts/` may change. Every later script compares them with the tag and refuses if they differ.
