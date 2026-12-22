# v0.66: lock and run

Commands run from the repository root, with the program's Python. `S` stands for `osf/v66/scripts`.

| # | Step | Command | Pass |
|---|---|---|---|
| 1 | Done on 2026-12-22 by an independent AI reviewer: 60 names searched one at a time, none in use | `prereg/check60_v0_66.csv` | 0 "yes" |
| 2 | Vendor pages: read again if the availability record is more than two days old | edit `data/v66_availability.json` | The three models available, prices unchanged |
| 3 | Tests, manifest, dry run | `S/tests/test_v0_66.py`; `S/lock_manifest_v0_66.py --check`; `S/acquire_v0_66.py --dry-run` | 22 pass; "manifest up to date"; 1,404 calls |
| 4 | Annotated tag `v0.66-prereg-r3` on the lock commit; push the branch `v0.66` and the tag | git | `git ls-remote` shows the tag and its commit |
| 5 | Anchor file; commit and push it | `S/lock_manifest_v0_66.py --anchor` | It names the commit and the tag object |
| 6 | Deposit `prereg/`, `scripts/`, `DEVIATIONS.md` and this file at OSF `ec6wh`, folder `v66`; then `anchor/`, last | the program's uploader | `S/osf_verify_v0_66.py` prints PASS for each folder |
| 7 | OSF's time for the anchor file | `S/osf_verify_v0_66.py --time v66/anchor` | "created", in UTC |
| 8 | Ten minutes after it, the public random value; commit it | `S/lock_v0_66.py --draw-seed YYYY-MM-DDTHH:MM:SSZ` | `anchor/seed_v0_66.json` |
| 9 | Collect, with no other paid collection running | `S/acquire_v0_66.py --collect` | "result: done", 1,404 answered, spend near $1.50 |
| 10 | Commit the raw file and tag it; code; draw the recheck list | `S/code_v0_66.py --code`, then `--draw-recheck` | 0 or few excluded answers |
| 11 | A session that hasn't seen the answers searches each name in `data/recheck_todo_v0_66.csv` alone and saves the list as `data/recheck_v0_66.csv` with `found` = yes or no | web search | Every row filled |
| 12 | Score once | `S/score_v0_66.py --run` | `data/v66_verdicts.json` |

**After step 4 nothing in `prereg/` or `scripts/` may change.** Every later script compares them with the tag and refuses if they differ.

**If the script pauses.** At $40 of recorded spend it stops sending (exit 5). The expected total is under $3, so a pause means something is wrong: look before approving. `--approve-past-40 "<who, when>"` lets it go on to the hard stop at $60, which can't be approved away.

**If a served ID is wrong** five times in a row, that model stops. Don't change the ID. Write a DEVIATIONS entry first.
