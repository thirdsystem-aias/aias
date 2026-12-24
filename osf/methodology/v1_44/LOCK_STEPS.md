# v1.44: lock and run

Commands run from the root of the worktree, with the program's Python and `PYTHONDONTWRITEBYTECODE=1`. `S` stands for `osf/methodology/v1_44/scripts`.

**Before step 1:** a separate review is done and written up as Entry 1 of `DEVIATIONS.md`; the author has said yes to the study and to its cost, dated in Entry 2; the word DRAFT is out of the registration's header, with the date of the lock in its place. The three pages of section 2.5 and the prices are read again that day.

| # | Step | Command | Pass |
|---|---|---|---|
| 1 | Tests, dry run, manifest | `S/tests/test_v1_44.py`; `S/acquire_v1_44.py --dry-run`; `S/lock_v1_44.py --manifest`, then `--check` | All tests pass; 1,872 calls; "manifest up to date" |
| 2 | Annotated tag `v1.44-prereg-r1` on the lock commit; push that branch and that tag only | git | `git ls-remote` shows both |
| 3 | Deposit the folder at OSF `ec6wh`, `methodology/v1_44` | the program's uploader | Every file verified by SHA-256 |
| 4 | Anchor file; deposit it; commit and push it | `S/lock_v1_44.py --anchor` | It names the tag's commit. The study is locked here |
| 5 | Free model list, then one neutral prompt a model | `S/check_models_v1_44.py --write`; `S/acquire_v1_44.py --feasibility` | Every seat filled by the model asked for |
| 6 | Collect, with no other paid collection running. Start it in the morning; run it again until it sends nothing | `S/acquire_v1_44.py --collect` | "result: done" |
| 7 | Commit and tag the raw answers (`v1.44-acquisition-locked`); read them | `S/score_v1_44.py --served`, then `--code` | Few or no answers left out; no key or account number in the raw file |
| 8 | Score once; commit | `S/score_v1_44.py --run` | `data/v144_verdicts.json` |
| 9 | Once v0.75 has its verdicts on a branch or tag REF | `S/score_v1_44.py --later REF` | `data/v144_later.json`, descriptives only |

**If it pauses** ("result: pause", spend of $20 or more): ask the author. With his yes: `S/acquire_v1_44.py --collect --approve-past-pause "NAME, DATE"`. It still never passes $24.

**If it breaks off:** run step 6 again within 24 hours of the first request. An answered call is never sent twice, and a Claude batch left in flight is picked up.

**Dates.** The script sends nothing before December 28, 2026, 00:00 US Central, or after January 10, 2027, 23:59 US Central. Aim for Tuesday, January 5, or Wednesday, January 6, which leaves days for a second try. A second try after the 24 hours needs a dated entry and a new file; the first one is kept.

**Time.** v0.68 sent 2,520 calls to the same seven models in about three hours. This study has 1,872.

After step 2 nothing in `prereg/` or `scripts/` may change. Every later script compares them with the tag and refuses if they differ.
