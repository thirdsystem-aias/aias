# LOCK_STEPS: v1.02, from the lock to the score

**Not to be run yet.** The separate review is done (`DEVIATIONS.md`, Entry 1). One thing is open: the author's yes to the text. He said yes to the study and to its stop at $36 on December 25, 2026. Run the blocks in order, each in a shell that has `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `GOOGLE_API_KEY` (or `GEMINI_API_KEY`) and `OSF_TOKEN` loaded. Never print them. Every block starts by loading a file of local paths (`WT` the worktree, `BRANCH` its branch, `S` its `osf/v102/scripts`, `PY` a Python with numpy, scipy, anthropic, openai and google-genai, `OSFD` the deposit script, `LOGS`), which isn't deposited:

```bash
export LOCK_ENV=/full/path/to/lock_env_102.sh
```

**Hard stop: $36**, pause at $30, both locked in `config_v1_02.py`. **Only one paid collection at a time:** the collector refuses to start beside another. The window opens on December 28, 2026.

## 0. Before the lock: are the three models served, and at what price? (free)

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY -B $S/check_models_v1_02.py --write
$PY -B $S/google_batch.py --served gemini-4-carbon
)
```

**Expect:** `OK: the study can start`, then `OK, listed for batch`. **STOP** if Google doesn't list Gemini 4 Carbon for batch. Then read the price pages of the day: `platform.claude.com/docs/en/about-claude/pricing`, `aistudio.google.com/docs/pricing`, and for GPT-6 Astra its own page, `developers.openai.com/api/docs/models/gpt-6-astra`. **Go on** if every price (for Claude and Gemini, the batch price) is at or under the one in `budget_v1_02.py`. **STOP, and don't lock,** if a model is missing, has no public price, or costs more.

## 1. Last checks, one commit

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
test "$(git branch --show-current)" = "$BRANCH"
if grep -q 'Not done yet' osf/v102/DEVIATIONS.md; then echo "STOP: no separate review on file"; exit 1; fi
test -z "$(git ls-remote origin 'refs/heads/v1.02' 'refs/tags/v1.02*')" || { echo "STOP: v1.02 is on origin already"; exit 1; }
find osf/v102 -name __pycache__ -prune -exec rm -r {} +
sed -i '' "s/^\*\*Revision r\([0-9]\), draft of .*$/**Revision r\1, locked on $(date -u +%Y-%m-%d) (UTC).** No model has been asked anything for this study./" osf/v102/prereg/PRE_REGISTRATION_v1_02.md
grep -c 'locked on' osf/v102/prereg/PRE_REGISTRATION_v1_02.md
$PY -B $S/build_v1_02.py | tail -1
$PY -B $S/tests/test_v1_02.py 2>&1 | tail -1
$PY -B $S/tests/test_google_batch.py 2>&1 | tail -1
$PY -B $S/acquire_v1_02.py --dry-run | tail -3
$PY -B $S/lock_v1_02.py --manifest
$PY -B $S/lock_v1_02.py --check
git add osf/v102
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v1.02 pre-registration: asked by name"
git status --short
)
```

**Expect:** `1`; `49 brands, 294 questions, 882 calls; comes out the same`; `OK`, twice; the cost line and `nothing sent.`; the manifest count and `manifest up to date`; a clean tree.

## 2. Tag

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
git -c user.name=Claude -c user.email=noreply@anthropic.com tag -a v1.02-prereg-r1 -m "v1.02 pre-registration"
git show -s --format='%h %D' 'v1.02-prereg-r1^{commit}'
git log --oneline origin/v0.79..v1.02-prereg-r1
)
```

**Expect:** the last commit with the tag, then commits of v1.02 only (the branch starts at the public v0.79). **STOP** if the list names another study.

## 3. Push that branch and that tag only

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
git push origin refs/heads/$BRANCH:refs/heads/v1.02 refs/tags/v1.02-prereg-r1
git ls-remote origin refs/heads/v1.02 refs/tags/v1.02-prereg-r1
)
```

**Expect:** two lines. Never use `--all`, `--mirror` or `--tags`.

## 4. OSF: the tagged files of `osf/v102` to `v102` on ec6wh

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
mkdir $LOGS/stage102
git archive v1.02-prereg-r1 osf/v102 | tar -x -C $LOGS/stage102
$PY $OSFD $LOGS/stage102/osf/v102 v102 --dry-run
)
```

**Expect:** only uploads, none different. **STOP** if something is already in `v102`.

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
$PY $OSFD $LOGS/stage102/osf/v102 v102 --sums $LOGS/v102.SHA256SUMS --receipt $LOGS/v102.osf_receipt.json
echo "exit 0"
)
```

## 5. Anchor file, then its deposit

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY -B $S/lock_v1_02.py --anchor
$PY -B $S/lock_v1_02.py --verify-anchor
$PY $OSFD $WT/osf/v102/anchor v102/anchor --sums $LOGS/v102a.SHA256SUMS --receipt $LOGS/v102a.osf_receipt.json
git add osf/v102/anchor
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v1.02: anchor"
git push origin refs/heads/$BRANCH:refs/heads/v1.02
echo "exit 0"
)
```

Only after block 4 ended with `exit 0`. **Expect:** `anchor written for` the tag's commit, `anchor verified`, `exit 0`. **The study is locked here.**

## 6. Are the three models still served? (free)

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY -B $S/check_models_v1_02.py --write
)
```

**Expect:** `OK: the study can start`. **STOP** if not, and never swap in another model.

## 7. The first step (147 calls, about $2)

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY -B $S/lock_v1_02.py --verify-anchor
caffeinate -i $PY -B $S/acquire_v1_02.py --collect --stage 1 | tail -2
)
```

**Expect:** `result: done; 0 calls without an answer`. Run it once more if some are left. Don't read answers.

## 8. The gate, once

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY -B $S/score_v1_02.py --served
$PY -B $S/score_v1_02.py --gate | tee $LOGS/gate102.log
git add osf/v102/data
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v1.02: first step and the gate"
)
```

**Expect** lines that end in `as asked`, then `"result": "GO"` and what the whole study costs at this rate. If one says `ANOTHER MODEL`, stop and write an entry. If the gate says `STOP`, skip blocks 9 and 11. The text of the result says why the study ended.

## 9. The rest (735 calls, about $8)

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
nohup caffeinate -i $PY -B $S/acquire_v1_02.py --collect --stage 2 >> $LOGS/collect102.log 2>&1 &
)
```

**Expect** at the end of the log: `result: done; 0 calls without an answer`. Run the same block once more if some are left. Google decides how long it takes: hours, by its word, and under two days at most for each job. Everything has to be sent within 72 hours of the first question. `result: pause` means that $30 was reached; go on only with the author's word, adding `--approve-past-pause "WHO, WHEN"`. `result: stop` means the money, the 72 hours or five wrong models in a row. **Nothing may raise the $36.**

## 10. Commit the answers

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY -B $S/score_v1_02.py --served
if grep -rqiE '(^|[^a-z])sk-[a-z0-9*_-]{6}|AIza[a-z0-9_-]{6}|api[ _-]?key' osf/v102/data; then echo "STOP: a file may hold a key"; exit 1; fi
cp osf/v102/data/v102_raw.jsonl $LOGS/v102_raw_backup.jsonl
git add osf/v102/data
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v1.02: answers"
git -c user.name=Claude -c user.email=noreply@anthropic.com tag -a v1.02-acquisition-locked -m "v1.02 answers"
git push origin refs/heads/$BRANCH:refs/heads/v1.02 refs/tags/v1.02-acquisition-locked
)
```

**Expect** lines that end in `as asked`. If one says `ANOTHER MODEL`, stop and write an entry.

## 11. The words that are on no list

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY -B $S/score_v1_02.py --unlisted
wc -l osf/v102/data/extra_names_v1_02.csv
)
```

Start a new Claude session for this alone, outside this repository's folder, with copies of two files, `extra_names_v1_02.csv` and `rivals_v1_02.csv`, and this message:

> Fill in the column `family` of extra_names_v1_02.csv. Each line has words from answers about a kind of business. If the words are a company or brand of a family on the list of that kind in rivals_v1_02.csv, now or before a merger, write that family as the list spells it. If they are a company or brand that sells the same thing to the same buyer in the US and isn't on the list, write "new: " and a short name, the same one for all its spellings. Write "no" for anything else: a product, a card, a place, a law, a person, a store that only sells the thing. In doubt between a company and "no", count it. Leave no line empty, change nothing else, and open no other file.

Copy the file back. The score refuses it if a line is empty, if a word was changed, or if a family is neither on the list of its kind nor marked as new. Then:

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
git add osf/v102/data/extra_names_v1_02.csv
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v1.02: words that were on no list, sorted before the score"
git push origin refs/heads/$BRANCH:refs/heads/v1.02
)
```

## 12. Score once, second scorer, commit, deposit

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY -B $S/score_v1_02.py --run
if [ -f osf/v102/data/extra_names_v1_02.csv ]; then X="--extra osf/v102/data/extra_names_v1_02.csv"; else X=""; fi
if grep -q '"result": "GO"' osf/v102/data/v102_gate.json; then $PY -B $S/score2_v1_02.py osf/v102/data/v102_raw.jsonl $X --compare osf/v102/data/v102_verdicts.json | tail -1; fi
git add osf/v102/data
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v1.02: result"
git push origin refs/heads/$BRANCH:refs/heads/v1.02
$PY $OSFD $WT/osf/v102/data v102/data --dry-run
$PY $OSFD $WT/osf/v102/data v102/data --sums $LOGS/v102d.SHA256SUMS --receipt $LOGS/v102d.osf_receipt.json
echo "exit 0"
)
```

**Expect:** the text of the result, `the two scorers agree`, `exit 0`. If they differ, the block ends before the commit: find the reason and write an entry before anything goes out. The score is refused without the anchor, before block 11 is done, and a second time. If a few calls fail again and again, write an entry and add `--as-is` to `--unlisted` and `--run`: the rule on missing answers then decides. **No early use:** no figure of this study is shown to a client or quoted in a sales text before the paper and the full table are public.

## If Google's batch stops the study

The journal of the jobs is `osf/v102/data/v102_google_jobs.jsonl`. It holds no question and no answer. Never edit it, and never send a question again by hand. If the computer sleeps or the program dies, start the same block once more: it looks for its jobs and takes them over.

| The log says | Do |
|---|---|
| `REFUSED: nobody knows if job NAME reached Google` | Look for NAME on Google's page of batch jobs. If it is there, start the same block again. If it isn't, settle it at 0 |
| `job NAME ended as JOB_STATE_CANCELLED`, `_EXPIRED` or `_FAILED` | Read on Google's page what the job cost. It can show a day late. Write a dated entry in `DEVIATIONS.md`, with the number of questions left open. Then settle the job, and start the same block again if the 72 hours allow it |
| `is late and didn't close when cancelled` | Start the same block an hour later |
| `REFUSED: Google's list can't be read now` | Try again later. Don't settle the job in another way |
| `a second job of the name NAME; booked at` | Nothing to do for the study: the program cancelled it. Read on Google's page the next day what it cost, and say it in `DEVIATIONS.md` |
| `its answers don't carry our keys` | Stop. Keep the job's name, write an entry, and have the program looked at. Google keeps the answers for six weeks |
| `five served IDs in a row are not the requested model` | Stop and write an entry |
| `Google refused a job (HTTP 429)` | The limit for batch is reached. Nothing was asked. Start the same block later |

To settle a job, with the bill of the whole job in USD:

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY -B $S/acquire_v1_02.py --google-settle NAME 0.00 "WHO, WHEN"
)
```

If the 72 hours are over, nothing more is sent. The score then needs `--as-is` and an entry, and the rule on missing answers decides.
