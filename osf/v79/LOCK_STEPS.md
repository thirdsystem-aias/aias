# LOCK_STEPS: v0.79, from the lock to the score

**Not to be run yet.** The separate review and a second look are done (`DEVIATIONS.md`, Entries 1 and 2). On December 24 the tie lists went and the window moved (Entry 3). Open before block 1: the author's yes to the study, to §8 of the registration and to the $24. If he still holds shares or a pension from Johnson & Johnson, Kenvue or Kimberly-Clark, §8 says so before the lock. Run the blocks in order, each in a shell that has `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `GOOGLE_API_KEY` (or `GEMINI_API_KEY`), `SERPAPI_KEY` and `OSF_TOKEN` loaded. Never print them. Every block starts by loading a file of local paths, which isn't deposited. Set it once in each terminal:

```bash
export LOCK_ENV=/full/path/to/lock_env_79.sh
```

Without it a block stops at once. Keep that file and the folder of logs somewhere that isn't cleaned between days: block 6 takes three. Each block runs in its own shell and stops at the first step that fails, inside a pipe too.

**Hard stop: $24.** The calls pause at $20 of recorded spend. Before each request the script sets aside that request's worst case, and it sends nothing that could take the total past $24. Both limits are locked in `config_v0_79.py`. Expected: $9.02; $5.04 at what v0.73 really used.

**Search numbers cost no money, but they use an allowance that v0.67 needs too.** v0.67's third pull runs on Thursday, December 24, from 14:12 Central. Block 6 sends nothing before 15:00 Central that day, and nothing at all until the operator has recorded that the pull is whole. Never run block 6 "just to test". The tests use made-up numbers.

**Order among studies.** Search numbers may be pulled while a paid run of another study is on. The calls of block 8 may not. Calls from December 26, 2026, 06:00 UTC, and none after February 27, 2027, 05:59:59 UTC.

| When (US Central) | What |
|---|---|
| Thursday, December 24, evening | Blocks 1 to 5. Then day 1 of block 6: sizing and pull 1, after 15:00 and once v0.67's third pull is whole |
| Friday, December 25 | Pull 2, at least 20 hours after pull 1 |
| Saturday, December 26 | Pull 3, at least 20 hours after pull 2, and the gate |
| Sunday, December 27, or the first free day | Blocks 7 to 10, after v0.80 and v0.81 have said "result: done" |

If the lock moves by a day, everything moves by a day. **Lock before anybody reads an answer of v0.80 or v0.81:** they ask the same models about some of the same kinds of business. If that is no longer so, `DEVIATIONS.md` says who had read what, before block 1. **Google's spending limit:** look at it before block 8. This study needs about $4 there, $8 at most.

**What was rehearsed** on made-up numbers and answers, in a throwaway repository: blocks 1, 2, 3 and 5 without the deposits, 6 with an invented search service and clock, 9 and 10. Block 8 was replaced by a file of 612 made-up answers. **What was never run:** the deposits, the check of served models, SerpApi, and the calls of block 8. The dry run of its script ran on December 24 with the network blocked: 612 calls, OK.

## 1. Last checks, one commit

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
test "$(git branch --show-current)" = v0.79
grep -q '^## Entry 1 ' osf/v79/DEVIATIONS.md || { echo "STOP: no separate review on file"; exit 1; }
find osf/v79 -name __pycache__ -prune -exec rm -r {} +
sed -i '' "s/^\*\*Revision r\([0-9]\), draft of .*$/**Revision r\1, locked on $(date -u +%Y-%m-%d) (UTC).** No model has been asked anything for this study, and no search number has been requested./" osf/v79/prereg/PRE_REGISTRATION_v0_79.md
grep -c 'locked on' osf/v79/prereg/PRE_REGISTRATION_v0_79.md
$PY -B $S/build_registry_v0_79.py
$PY -B $S/tests/test_v0_79.py 2>&1 | tail -1
$PY -B $S/lock_v0_79.py --manifest
$PY -B $S/lock_v0_79.py --check
git add osf/v79
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.79 pre-registration: known by people, named by AI"
git log --oneline v0.66-prereg-r3..HEAD
git status --short
)
```

**Expect:** `1`; `registry comes out the same`; `OK`; the manifest count and `manifest up to date`; the drafting commits and this one; a clean tree. **STOP** if a test fails. Read the three price pages named in `budget_v0_79.py` on the day; if a price went up, stop and write an entry first.

## 2. Tag

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
git -c user.name=Claude -c user.email=noreply@anthropic.com tag -a v0.79-prereg-r1 -m "v0.79 pre-registration"
git show -s --format='%h %D' 'v0.79-prereg-r1^{commit}'
)
```

## 3. Push that branch and that tag only

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
git push origin refs/heads/v0.79 refs/tags/v0.79-prereg-r1
git ls-remote origin refs/heads/v0.79 refs/tags/v0.79-prereg-r1
)
```

**Expect:** two lines. Never use `--all`, `--mirror` or `--tags`.

## 4. OSF: `osf/v79` to `v79` on ec6wh

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
$PY $OSFD $WT/osf/v79 v79 --dry-run
)
```

**Expect:** only uploads, none different, exit 0. **STOP** on exit 3: something else is already in `v79`.

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
$PY $OSFD $WT/osf/v79 v79 --sums $LOGS/v79.SHA256SUMS --receipt $LOGS/v79.osf_receipt.json
echo "exit 0"
)
```

**Expect:** `exit 0`. On exit 1, run the same block once more.

## 5. Anchor file, then its deposit

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY -B $S/lock_v0_79.py --anchor
$PY -B $S/lock_v0_79.py --verify-anchor
$PY $OSFD $WT/osf/v79/anchor v79/anchor --sums $LOGS/v79a.SHA256SUMS --receipt $LOGS/v79a.osf_receipt.json
git add osf/v79/anchor
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.79: anchor"
git push origin refs/heads/v0.79
echo "exit 0"
)
```

Only after block 4 ended with `exit 0`. **Expect:** `anchor verified`, then `exit 0`. **The study is locked here.**

## 6. Search numbers and the gate (free; three days)

**First: is v0.67's third pull whole?** Its own run sheet says how to see it (check 4: 0 missing, 23 files, 23 good). Ask the person who ran it. Don't open v0.67's data from here. The line below records "the operator" and the time, and never a name, because the file becomes public. If the author looked himself, write `author`.

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY -B $S/searches_v0_79.py plan
$PY -B $S/searches_v0_79.py account
)
```

**Expect:** 47 batches a pull, 188 expected, cap 260; an allowance of at least 288. **STOP** if it is lower, and wait for the renewal. If the hourly limit shown is under 60, add `--sleep 75` to every command below.

**Day 1,** about 20 minutes each:

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY -B $S/searches_v0_79.py size --pull3-done operator 2>&1 | tee -a $LOGS/search79.log
$PY -B $S/searches_v0_79.py pull --n 1 2>&1 | tee -a $LOGS/search79.log
)
```

**Expect:** the count of terms (topic, text, words, none), then `pull 1: ... 0 missing`. If a request failed, run the block again: it asks only for what is missing. Once the first line is done, take `size` out.

**Days 2 and 3,** at least 20 hours apart: `pull --n 2`, then `pull --n 3`, which asks in plain words:

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY -B $S/searches_v0_79.py pull --n 2 2>&1 | tee -a $LOGS/search79.log
)
```

**Then the gate, once.** Go on only if pull 3 said `0 missing`; if not, run it once more. The gate itself refuses while a request is missing. If a pull can't be finished, the gate can still be read when the 260 requests are used or after February 5, 2027; it then says STOP: SEARCH NUMBERS INCOMPLETE.

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY -B $S/searches_v0_79.py gate | tee $LOGS/gate79.log || true
test -s osf/v79/data/v79_gate.json
if grep -rqiE 'api_key=|SERPAPI_KEY' osf/v79/data; then echo "STOP: a file may hold a key"; exit 1; fi
git add osf/v79/data
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.79: search numbers and the gate"
git push origin refs/heads/v0.79
)
```

**GO:** go on to block 7. **Any STOP:** the study ends here and nothing is spent. Don't change a term, a rule or a week to get past it. Run this block, and send its text to the author:

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY -B $S/texts_v0_79.py --gate | tee osf/v79/data/outcome_v0_79.md
if head -1 osf/v79/data/outcome_v0_79.md | grep -q '^GO'; then rm osf/v79/data/outcome_v0_79.md; echo "The gate said GO: nothing to close"; exit 1; fi
git add osf/v79/data
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.79: stopped at the gate"
git push origin refs/heads/v0.79
$PY $OSFD $WT/osf/v79/data v79/data --sums $LOGS/v79s.SHA256SUMS --receipt $LOGS/v79s.osf_receipt.json
echo "exit 0"
)
```

**Expect:** the result, its registered text, and `exit 0`.

## 7. Are the models still served? (free; on the day of block 8)

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY -B $S/check_models_v0_79.py --write
)
```

**Expect:** three times `True` and `OK: the study can start`. **STOP** if it says so, and never swap in another model.

## 8. The calls (about 1 to 2 hours; expected $9, pause at $20, hard stop at $24)

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY -B $S/lock_v0_79.py --verify-anchor
nohup caffeinate -i $PY -B $S/acquire_v0_79.py --collect >> $LOGS/collect79.log 2>&1 &
)
```

It refuses to start unless the gate said GO. At the end of the log: `result: done`. Then run the same block once more: it sends only what failed. `result: pause` means $20 was reached; go on only with the author's word, adding `--approve-past-pause "WHO, WHEN"`. `result: stop` means the $24 limit, the time limit or five wrong served IDs; read the last lines of the log. **Nothing may raise the $24.** Don't read answers.

**Served models.** After the first Claude batch, and at the end:

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY -B $S/score_v0_79.py --served
)
```

**Expect** lines that end in `as asked` with status `ok`. If one says `ANOTHER MODEL`, stop and write an entry.

## 9. Check and commit the raw file, then code and commit the codes

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
test -s osf/v79/data/v79_raw.jsonl
if grep -qiE '(^|[^a-z])sk-[a-z0-9*_-]{6}|AIza[a-z0-9_-]{6}|api[ _-]?key' osf/v79/data/v79_raw.jsonl; then echo "STOP: the raw file may hold a key"; exit 1; fi
git add osf/v79/data
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.79: answers"
git -c user.name=Claude -c user.email=noreply@anthropic.com tag -a v0.79-acquisition-locked -m "v0.79 answers"
git push origin refs/heads/v0.79 refs/tags/v0.79-acquisition-locked
$PY -B $S/score_v0_79.py --code
git add osf/v79/data/v79_coded.csv
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.79: codes, before scoring"
git push origin refs/heads/v0.79
)
```

**Expect:** close to 612 answers coded, 0 left out.

## 10. Score (once), commit, deposit

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY -B $S/score_v0_79.py --run
git add osf/v79/data
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.79: result"
git push origin refs/heads/v0.79
$PY $OSFD $WT/osf/v79/data v79/data --dry-run
)
```

**Expect:** seven lines, one a test. The text for readers, in the registered words, is `data/outcome_v0_79.md`; the table is `data/table_v0_79.md`. The dry run shows new files only. Then:

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
$PY $OSFD $WT/osf/v79/data v79/data --allow-new-versions --sums $LOGS/v79d.SHA256SUMS --receipt $LOGS/v79d.osf_receipt.json
echo "exit 0"
)
```

**No early use.** No table, row or figure of this study is shown to a client, used in a paid diagnostic or quoted in a sales text before the study's paper and full table are public.

## Stop conditions

| What you see | Do |
|---|---|
| `REFUSED: not before ...` or `v0.67 pull 3 comes first` | Wait. Never edit the time |
| `REFUSED: ... searches left` | Wait for the renewal. Another study may need what is left |
| `STOP:` from the gate | The study ends. Block 6 says what to publish |
| `REFUSED: tag ... is not on origin` or `a locked file differs` | A step was skipped or a locked file changed. Never edit the manifest |
| `REFUSED: the gate: ...` | The answers can't be asked for. Go back to block 6 |
| `REFUSED: another paid collection is running` | Wait for it to end |
| `REFUSED: the window closed` | The study is NOT RUN. Record it |
| `result: stop` at $24 | The money is spent. Score what is there; under 90% of a model's answers means UNDETERMINED |
| An error in a script after the lock | Stop. Fix it only through a written entry in `DEVIATIONS.md` |
