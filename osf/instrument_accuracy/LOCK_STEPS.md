# Lock and run: false-recognition study

Commands run from the repository root of this worktree, with the program's Python. Steps marked **Pablo** need his word that day.

| # | Step | Command | Pass |
|---|---|---|---|
| 1 | **Pablo** fills `prereg/check20_ia.csv` (one web search a name; yes only if a company, product or brand in that category uses it) | by hand | At most one "yes". With two or more, stop and repeat the screen |
| 2 | Number: if the study takes a version number, rename the folder, scripts and tag; `PREREG_TAG` is in `config_ia.py` | | Tests still pass |
| 3 | Vendor pages: re-read if the availability record is more than two days old, above all Google's deprecations page, which gave no table on Dec 22 | edit `data/ia_availability.json` | The three models available, prices unchanged |
| 4 | Tests, parity, dry run | `python osf/instrument_accuracy/scripts/tests/test_ia.py`; `code_ia.py --parity`; `acquire_ia.py --dry-run` | 21 pass; 264 answers, 0 differences; 1,284 calls |
| 5 | Mark the text locked, then the manifest | `lock_manifest_ia.py`, then `--check` | "manifest up to date" |
| 6 | **Pablo's go.** Commit, annotated tag, push the branch and tag | `git tag -a instrument-accuracy-prereg-r2` | `git ls-remote` shows the tag |
| 7 | Anchor file | `lock_manifest_ia.py --anchor` | Names the tag's commit; commit and push it |
| 8 | **Pablo's go.** Deposit `prereg/`, `scripts/`, `DEVIATIONS.md` and `anchor/` at OSF `ec6wh`; the anchor file goes last; read back the SHA-256 | the program's uploader | All equal; note OSF's time for the anchor file, in UTC |
| 9 | Ten minutes later, the public random value | `lock_ia.py --draw-seed YYYY-MM-DDTHH:MM:SSZ` | `anchor/seed_ia.json` written; commit it |
| 10 | Collect, from a script file, with no other paid collection running | `acquire_ia.py --collect` | "result: done", 1,284 answered, spend near $1.40 |
| 11 | Commit the raw file and tag it; code | `code_ia.py --code`, then `--draw-recheck` | 0 or few excluded answers |
| 12 | A session that hasn't seen the answers searches each name in `data/recheck_todo_ia.csv` alone and saves it as `data/recheck_ia.csv` with `found` = yes or no | by hand | Every row filled |
| 13 | Score once | `score_ia.py --run` | `data/ia_verdicts.json` |

**If the script pauses.** At $40 of recorded spend it stops sending (exit 5). The expected total is under $3, so a pause means something is wrong: look before approving. `--approve-past-40 "<who, when>"` lets it go on to the hard stop at $60, which can't be approved away.

**If a served ID is wrong** five times in a row, that model stops. Don't change the ID. Write a DEVIATIONS entry first.
