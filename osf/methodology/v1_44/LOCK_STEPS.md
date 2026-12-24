# v1.44: lock and run

Commands run from the root of the worktree, with the program's Python and `PYTHONDONTWRITEBYTECODE=1`. `S` stands for `osf/methodology/v1_44/scripts`.

**Before step 1:** the author's yes is dated in Entry 2 of `DEVIATIONS.md`, §8 included; the word DRAFT is out of the registration's header, with the date of the lock in its place; and the manifest is written again. The pages of section 2.5 and the prices are read live again that day.

**Never start the script of step 6 with its run flag before its turn, not even to see it refuse.** Its dry run belongs to step 1.

| # | Step | Command | Pass |
|---|---|---|---|
| 1 | Tests, dry run, manifest | `S/tests/test_v1_44.py`; `S/acquire_v1_44.py --dry-run`; `S/lock_v1_44.py --manifest`, then `--check` | All tests pass; 1,596 calls; "manifest up to date" |
| 2 | Annotated tag `v1.44-prereg-r1` on the lock commit; push that branch and that tag only | git | `git ls-remote` shows both |
| 3 | Deposit the folder at OSF `ec6wh`, `methodology/v1_44` | the program's uploader | Every file verified by SHA-256 |
| 4 | Anchor file; deposit it; commit and push it | `S/lock_v1_44.py --anchor` | It names the tag's commit. The study is locked here |
| 5 | Free model list, then one neutral prompt a model | `S/check_models_v1_44.py --write`; `S/acquire_v1_44.py --feasibility` | Every seat filled by the model asked for |
| 6 | Send the questions, with no other paid collection running; run it again until it sends nothing | `caffeinate -i` before `S/acquire_v1_44.py --collect`, in the background with a log | "result: done" |
| 7 | Check counts with `--served`, then code. Nobody reads an answer. Run the check for keys below, then commit and tag the raw answers (`v1.44-acquisition-locked`), before all of it | `S/score_v1_44.py --served`, then `--code` | Few or no answers left out; no key or account number in the raw file |
| 8 | Score once; commit | `S/score_v1_44.py --run` | `data/v144_verdicts.json` |
| 9 | Once v0.75 has its verdicts on a branch or tag REF | `S/score_v1_44.py --later REF` | `data/v144_later.json`, descriptives only |

**Keys.** Steps 5 and 6 need a shell in which `ANTHROPIC_API_KEY`, `OPENAI_API_KEY` and `GOOGLE_API_KEY` (or `GEMINI_API_KEY`) are already loaded, as in v0.70 to v0.75. Never print them.

**The Mac** stays awake, plugged in and online for the whole of step 6. `caffeinate -i` stops it from sleeping by itself, and closing the lid still puts it to sleep.

**"result: pause"** means $20 was reached. With the author's word, given in advance (Entry 2) or on the day: the same command with `--approve-past-pause "NAME, DATE"`. It still never passes $24.

**"result: stop"** means one of three things, and the log says which: the $24 limit, the end of the 24 hours, or a model that answers under another name and has no stand-in. Don't start it again to get around it. Go to step 7: the scorer decides if every seat has enough answers. If it doesn't, the study is UNDETERMINED, and that is reported.

**If it breaks off** (network, restart): run step 6 again within 24 hours of the first recorded request. The clock starts with that request, even a failed one. An answered call is never sent twice, and a Claude batch left in flight is picked up. **There is no second try after the 24 hours.** Never move or rename the raw file: the count of the money lives in it.

**Check for keys, before the raw answers are committed.** The raw file keeps the vendors' error texts and will be public. No output means clean; anything else stops the run:

```bash
( set -e
  R=osf/methodology/v1_44/data/v144_raw.jsonl
  test -s "$R" || { echo "STOP: no raw file"; exit 1; }
  if grep -qiE '(^|[^a-z])sk-[a-z0-9*_-]{6}|AIza[a-z0-9_-]{6}|api[ _-]?key' "$R"; then echo "STOP: the raw file may hold a key"; exit 1; fi )
```

**Dates.** The script sends nothing before December 25, 2026, 00:00 US Central, or after January 10, 2027, 23:59 US Central. Aim for this:

| When (US Central) | What |
|---|---|
| Thursday, December 24 | Steps 1 to 4, before v0.75 is scored. If it has been scored by then, `DEVIATIONS.md` says first who had seen its results |
| Friday, December 25, morning | Steps 5 and 6, once v0.75 has said "result: done" and a second start of it has sent nothing more |
| The same day | Steps 7 and 8 |

**v0.75 goes first.** Its calls end by rule at 18:01 on December 26. If it isn't whole on Friday morning, wait for it.

**v0.80 is planned from 00:05 on December 26, and v0.81 comes after it.** v0.80's calls must end on December 31. If this study can't start by 18:00 on December 25, let those two go first, and take the first free day after them. January 10 is the last one.

**Google's spending limit.** Look at it before step 6. This study needs about $5 there, $7 at most. A limit reached in the middle of the 24 hours can cost the study.

**Time.** v0.68 sent 2,520 calls to the same seven models in about three hours. This study has 1,596.

After step 2 nothing in `prereg/` or `scripts/` may change. Every later script compares them with the tag and refuses if they differ.
