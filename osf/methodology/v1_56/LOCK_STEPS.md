# LOCK_STEPS: Accuracy (v1.56), from the lock to the score

**Not to be run yet.** Open: the full list of facts with its second reading, and the author's yes. The second look is on file (`DEVIATIONS.md`, Entry 3), and so is the second scoring program. Only the control chat runs these blocks, in this order, each once unless the text says otherwise.

Each block runs in a shell that has `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `GOOGLE_API_KEY` (or `GEMINI_API_KEY`) and `OSF_TOKEN` loaded. Never print them. Every block loads a file of local paths that isn't deposited: `WT` the worktree, `DRAFT` the local branch with the reviewed draft, `K` the study's folder in it (`$WT/osf/methodology/v1_56`), `S` its `scripts`, `PY`, `OSFD` the deposit script, `LOGS`, `LISTS`, the builders' lists of facts, separated by spaces, and `READING`, the second reading of them.

```
export LOCK_ENV=/full/path/to/lock_env_156.sh
```

**Money.** Pause at $27, hard stop at $30, answers and readers together, both locked in `config_v1_56.py`. The cost table is in §10 of the registration. One paid collection at a time: the collectors refuse to start beside another. So on a day with two studies, a round of this one starts when the other study's calls are done, and the other way round.

| When (US Central) | What |
|---|---|
| Monday, December 28, 2026 | Blocks 0a to 0c, once the list and its second reading are there. Then the author's yes |
| Tuesday, December 29, or later | Blocks 1 to 5a: the lock, then round 1 |
| 20 hours or more after round 1's last answer, and all of it within 72 hours of round 1's first call | Block 5a again: round 2, best on the next day. If round 1 starts on January 2 or later, the last moment for answers comes before the 72 hours are over |
| The same day | Blocks 6a to 7a: answers public, then the readers |
| When the readers are done | Blocks 8a to 8f: readings public, then the score |
| 72 hours after a step's first call | The collector sends nothing more for that step. And in any case after January 4, 2027, 23:59 for an answer, after January 8, 23:59 for a reading |

**The rule on pushes (from v0.80's log, Entry 14).** Every block starts with `set -eo pipefail`. A push goes only through `push_checked.sh`, which asks the server afterwards and ends with an error unless the server shows the very commit. Each push stands in a block of its own, so it can be run again after a failure. The next block starts by asking the server again (`--seen`) and ends there if the push isn't on it. The rehearsal `design/rehearse_lock.py` runs these very blocks on a copy with made-up servers.

## 0. The facts, the tests, the second program

A session that built none of the lists has opened every address again and marked each fact in `READING`. A builder's own second opening doesn't count. The loader takes only facts marked AGREE whose value and address haven't changed since, drops a brand left with one fact and every brand or fact named in `prereg/selection/left_out_v1_56.csv`, and prints each omission. The second scoring program is in the draft as its writer handed it over, in three files:

- `checks/second_scorer_v1_56.py`, the program
- `checks/SECOND_SCORER_NOTES.md`, how its writer read the text
- `checks/test_second_scorer_v1_56.py`, its own tests

The block stops unless the program's SHA-256 is the one that its writer committed before the comparison. Don't change the file: if the text changes, its writer changes the program and commits a new sum.

```bash
# block 0a
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV first}"
cd $WT
test "$(git branch --show-current)" = "$DRAFT"
echo "607d939df94316cdacf63290db36339d5e1c2946e7c98a2f74198b0fed22b7b1  $K/checks/second_scorer_v1_56.py" | shasum -a 256 -c -
cp "$READING" $K/prereg/selection/second_reading_v1_56.csv
$PY -B $S/facts_v1_56.py --merge $K/prereg/facts_v1_56.csv $K/prereg/selection/owner_groups_v1_56.csv $K/prereg/selection/second_reading_v1_56.csv $LISTS
$PY -B $S/facts_v1_56.py --check
$PY -B $S/build_v1_56.py
$PY -B $S/cost_estimate_v1_56.py
echo "block 0a done"
)
```

```bash
# block 0b
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV first}"
cd $WT
nohup nice -n 15 $PY -B $S/made_up_v1_56.py list ${RUNS:-100} > $LOGS/worlds156.log 2>&1 &
echo "block 0b done"
)
```

This runs the made-up worlds on the list as it is, for some minutes, in the background. Go on when the last line of `$LOGS/worlds156.log` begins with `written:`.

```bash
# block 0c
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV first}"
cd $WT
tail -1 $LOGS/worlds156.log | grep '^written:'
$PY -B $S/prereg_tables_v1_56.py
$PY -B $S/tests/test_v1_56.py | tail -1
$PY -B $K/checks/test_second_scorer_v1_56.py | tail -1
$PY -B $K/checks/compare_scorers_v1_56.py --cases | tail -1
git add osf/methodology/v1_56
if git diff --cached --quiet; then echo "nothing new to commit: the list in the draft is this one"; else git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v1.56: the list of facts"; fi
echo "block 0c done"
)
```

**Expect:** the second program's name with `OK`; a line for each omission; `OK: the list can be locked`; the counts with `comes out the same`; the cost lines; `four tables written`; `OK` and the count of checks; the last line of the second program's own tests; `LABELS AND FIGURES: THE SAME`; the three lines `done`. **STOP** at any other word. Then read by eye: the planted answers in `prereg/planted_v1_56.jsonl`, all of them, for one that is true or makes no sense. The brands in `owner_groups_v1_56.csv` against the owners in the list. In §6 of the registration, whether "What these rows teach" still fits the table above it.

## 1. The lock branch: one commit on the public base

```bash
# block 1
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV first}"
cd $WT
test -z "$(git status --porcelain)"
for f in second_scorer_v1_56.py SECOND_SCORER_NOTES.md test_second_scorer_v1_56.py; do test -s $K/checks/$f || { echo "STOP: checks/$f is missing"; exit 1; }; done
if grep -q 'Not done yet' $K/DEVIATIONS.md; then echo "STOP: the second look isn't on file"; exit 1; fi
if grep -rn 'REF TO VERIFY' $K --include='*.md' | grep -v LOCK_STEPS; then echo "STOP: an open reference"; exit 1; fi
git fetch -q origin refs/heads/v0.81:refs/remotes/origin/v0.81
git switch -q --no-track -c v1.56 origin/v0.81
git restore -s "$DRAFT" -SW osf/methodology/v1_56
sed -i.bak 's/still unlocked/locked with the tag v1.56-prereg-r1/' $K/prereg/PRE_REGISTRATION_v1_56.md && rm $K/prereg/PRE_REGISTRATION_v1_56.md.bak
grep -q 'locked with the tag v1.56-prereg-r1' $K/prereg/PRE_REGISTRATION_v1_56.md
find osf/methodology/v1_56 -name __pycache__ -prune -exec rm -r {} +
$PY -B $S/lock_v1_56.py --manifest
$PY -B $S/lock_v1_56.py --check
for f in facts_v1_56.csv probes_v1_56.jsonl planted_v1_56.jsonl selection/second_reading_v1_56.csv selection/owner_groups_v1_56.csv selection/left_out_v1_56.csv; do grep -q "  osf/methodology/v1_56/prereg/$f\$" $K/prereg/LOCK_MANIFEST_v1_56.sha256; done
for f in second_scorer_v1_56.py SECOND_SCORER_NOTES.md test_second_scorer_v1_56.py compare_scorers_v1_56.py; do grep -q "  osf/methodology/v1_56/checks/$f\$" $K/prereg/LOCK_MANIFEST_v1_56.sha256; done
git add osf/methodology/v1_56
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v1.56 pre-registration: can two AI readers find the wrong facts in AI answers about brands"
git -c user.name=Claude -c user.email=noreply@anthropic.com tag -a v1.56-prereg-r1 -m "v1.56 pre-registration"
test "$(git rev-list --count origin/v0.81..v1.56-prereg-r1)" = 1
if git diff --name-only origin/v0.81 v1.56-prereg-r1 | grep -v '^osf/methodology/v1_56/'; then echo "STOP: a file outside the study"; exit 1; fi
test -z "$(git status --porcelain)"
echo "block 1 done"
)
```

**Expect:** the count of files in the manifest, `manifest up to date`, `block 1 done`. The manifest is made after the last edit. Any edit after it means: remove the tag and the branch `v1.56`, go back to the draft branch and run this block again. Read the vendors' price pages on the day. If a price went up, stop and write an entry first.

## 2. Push that branch and that tag, and nothing else

```bash
# block 2
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV first}"
cd $WT
CONTROL=yes bash $S/push_checked.sh refs/heads/v1.56 refs/heads/v1.56 refs/tags/v1.56-prereg-r1 refs/tags/v1.56-prereg-r1
echo "block 2 done"
)
```

**Expect:** two lines `PUSHED AND SEEN ON THE SERVER`. If the push fails, run this block again. Nothing below runs without it.

## 3. OSF: the tagged files, then the anchor

```bash
# block 3a
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV first}"
cd $WT
bash $S/push_checked.sh --seen refs/heads/v1.56 refs/heads/v1.56 refs/tags/v1.56-prereg-r1 refs/tags/v1.56-prereg-r1
mkdir $LOGS/stage156
git archive v1.56-prereg-r1 osf/methodology/v1_56 | tar -x -C $LOGS/stage156
$PY $OSFD $LOGS/stage156/osf/methodology/v1_56 methodology/v1_56 --dry-run
$PY $OSFD $LOGS/stage156/osf/methodology/v1_56 methodology/v1_56 --sums $LOGS/v156.SHA256SUMS --receipt $LOGS/v156.osf_receipt.json
$PY -B $S/lock_v1_56.py --anchor
git add osf/methodology/v1_56/anchor
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v1.56: anchor"
echo "block 3a done"
)
```

If the deposit fails, remove `$LOGS/stage156` and run the block again: the deposit script skips what is there.

```bash
# block 3b
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV first}"
cd $WT
test -s $K/anchor/osf_anchor_v1_56.json
CONTROL=yes bash $S/push_checked.sh refs/heads/v1.56 refs/heads/v1.56
$PY $OSFD $K/anchor methodology/v1_56/anchor --sums $LOGS/v156a.SHA256SUMS --receipt $LOGS/v156a.osf_receipt.json
echo "block 3b done"
)
```

**Expect:** only uploads, `anchor written for` and the commit, one line `PUSHED AND SEEN ON THE SERVER`. **The study is locked here.**

## 4. Are the five models served? (free)

```bash
# block 4
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV first}"
cd $WT
bash $S/push_checked.sh --seen refs/heads/v1.56 refs/heads/v1.56 refs/tags/v1.56-prereg-r1 refs/tags/v1.56-prereg-r1
$PY -B $S/check_models_v1_56.py --write
$PY -B $S/check_models_v1_56_2.py --write
$PY -B $S/acquire_v1_56.py --dry-run | tail -8
echo "block 4 done"
)
```

**Expect:** twice `OK: the study can start`, then the pause at $27, the stop at $30 and `nothing sent`. **STOP** if a model or a reader isn't served, and never swap in another.

## 5. The answers: round 1, and round 2 at least 20 hours later

```bash
# block 5a
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV first}"
cd $WT
test -s $K/anchor/osf_anchor_v1_56.json
nohup caffeinate -i $PY -B $S/acquire_v1_56.py --collect >> $LOGS/collect156.log 2>&1 &
)
```

**Expect** at the end of the log: `result: done`. Run the block once more after each round: it sends only what failed. The program itself keeps the rounds apart: round 1 closes three hours after its last answer once 90% of it is in, and round 2 opens 20 hours after that answer. Nobody reads an answer. `result: pause` means $27 was reached, with the $11 that are kept for the readers counted in: go on only with the author's word. `result: stop` means $30, the time limit or five wrong models in a row. **Nothing may raise the $30.**

## 6. Commit and push the answers, then write the readers' requests

```bash
# block 6a
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV first}"
cd $WT
$PY -B $S/score_v1_56.py --served
if grep -qiE '(^|[^a-z])sk-[a-z0-9*_-]{6}|AIza[a-z0-9_-]{6}|api[ _-]?key' $K/data/v156_raw.jsonl; then echo "STOP: the file may hold a key"; exit 1; fi
git add osf/methodology/v1_56/data
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v1.56: answers"
git -c user.name=Claude -c user.email=noreply@anthropic.com tag -a v1.56-acquisition-locked -m "v1.56 answers"
echo "block 6a done"
)
```

```bash
# block 6b
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV first}"
cd $WT
CONTROL=yes bash $S/push_checked.sh refs/heads/v1.56 refs/heads/v1.56 refs/tags/v1.56-acquisition-locked refs/tags/v1.56-acquisition-locked
echo "block 6b done"
)
```

```bash
# block 6c
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV first}"
cd $WT
bash $S/push_checked.sh --seen refs/heads/v1.56 refs/heads/v1.56 refs/tags/v1.56-acquisition-locked refs/tags/v1.56-acquisition-locked
$PY -B $S/readers_v1_56.py --requests
$PY -B $S/acquire_v1_56_2.py --dry-run | tail -8
echo "block 6c done"
)
```

**Expect:** in 6a the counts of asked and served models. In 6b two lines `PUSHED AND SEEN ON THE SERVER`. In 6c the count of requests and `nothing sent`.

## 7. The readers

```bash
# block 7a
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV first}"
cd $WT
bash $S/push_checked.sh --seen refs/tags/v1.56-acquisition-locked refs/tags/v1.56-acquisition-locked
nohup caffeinate -i $PY -B $S/acquire_v1_56_2.py --collect >> $LOGS/readers156.log 2>&1 &
)
```

Its ledger starts from what the answers cost, so the same $27 and $30 hold. Run it again until `result: done` and nothing failed.

## 8. Commit and push the readings, then score once

```bash
# block 8a
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV first}"
cd $WT
$PY -B $S/readers_v1_56.py --table
if grep -qiE '(^|[^a-z])sk-[a-z0-9*_-]{6}|AIza[a-z0-9_-]{6}|api[ _-]?key' $K/data/readers/v156_raw.jsonl; then echo "STOP: the file may hold a key"; exit 1; fi
git add osf/methodology/v1_56/data
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v1.56: readings"
echo "block 8a done"
)
```

```bash
# block 8b
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV first}"
cd $WT
CONTROL=yes bash $S/push_checked.sh refs/heads/v1.56 refs/heads/v1.56
echo "block 8b done"
)
```

```bash
# block 8c
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV first}"
cd $WT
test -z "$(git status --porcelain osf/methodology/v1_56)" || { echo "STOP: a file of the study isn't committed (after a score this is the result: go on with 8d)"; exit 1; }
bash $S/push_checked.sh --seen refs/heads/v1.56 refs/heads/v1.56
$PY -B $S/score_v1_56.py --run
echo "block 8c done"
)
```

The scorer refuses without the lock tag on the server, without the anchor file, and a second time.

```bash
# block 8d
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV first}"
cd $WT
$PY -B $K/checks/compare_scorers_v1_56.py --result | tee $LOGS/second156.log
git add osf/methodology/v1_56/data
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v1.56: result"
echo "block 8d done"
)
```

**Expect:** `LABELS AND FIGURES: THE SAME`. If it says `DIFFERENT`, the block ends before the commit. Find the reason and write an entry before anything goes out. The first result file stays as it is.

```bash
# block 8e
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV first}"
cd $WT
CONTROL=yes bash $S/push_checked.sh refs/heads/v1.56 refs/heads/v1.56
echo "block 8e done"
)
```

```bash
# block 8f
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV first}"
cd $WT
bash $S/push_checked.sh --seen refs/heads/v1.56 refs/heads/v1.56
$PY $OSFD $K/data methodology/v1_56/data --sums $LOGS/v156d.SHA256SUMS --receipt $LOGS/v156d.osf_receipt.json
echo "block 8f done"
)
```

**After the score.** Whatever the word is, nobody acts on a flag without opening the brand's page. No figure of this study is shown to a client or quoted in a sales text before the paper and the full table are public.
