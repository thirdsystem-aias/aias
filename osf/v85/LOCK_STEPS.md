# LOCK_STEPS: v0.85, from the lock to the score

**Not to be run yet.** The separate review is on file (`DEVIATIONS.md`, Entry 1). Open: the author's yes. Run the blocks in order, each in a shell that has `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `GOOGLE_API_KEY` (or `GEMINI_API_KEY`) and `OSF_TOKEN` loaded. Never print them. Every block starts by loading a file of local paths (`WT` the worktree, `S` its `osf/v85/scripts`, `PY`, `OSFD` the deposit script, `LOGS`), which isn't deposited:

```bash
export LOCK_ENV=/full/path/to/lock_env_85.sh
```

**Hard stop: $40, repeats included**, pause at $30, both locked in `config_v0_85.py`. **Only one paid collection at a time**: the collector refuses to start beside another. Look at Google's spending limit first: this study needs about $10 there, $14 if answers run long.

| When (US Central) | What | How long |
|---|---|---|
| A day from December 25, 2026 to January 28, 2027, with no other paid collection | Blocks 1 to 5 | 20 minutes |
| The same day or later | Blocks 6 and 7 | one to three hours of calls, by a guess |
| Within 72 hours of the first call | Block 7 again if something failed, then blocks 8 to 10 | 15 minutes |

**Never publish `osf/v85/private/`.** It holds another firm's table. Git ignores it, and block 4 sends an export of the tag, which can't hold it.

## 1. Last checks, one commit

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
test "$(git branch --show-current)" = w481-v0-85
grep -q 'Not done yet' osf/v85/DEVIATIONS.md && { echo "STOP: no separate review on file"; exit 1; }
find osf/v85 -name __pycache__ -prune -exec rm -r {} +
sed -i '' "s/^\*\*Revision r\([0-9]\), draft of .*$/**Revision r\1, locked on $(date -u +%Y-%m-%d) (UTC).** No model has been asked anything for this study./" osf/v85/prereg/PRE_REGISTRATION_v0_85.md
grep -c 'locked on' osf/v85/prereg/PRE_REGISTRATION_v0_85.md
$PY -B $S/build_v0_85.py
$PY -B $S/tests/test_v0_85.py 2>&1 | tail -1
$PY -B $S/lock_v0_85.py --manifest
$PY -B $S/lock_v0_85.py --check
git add osf/v85
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.85 pre-registration: does your line work on AI"
git ls-files osf/v85/private | wc -l
git status --short
)
```

**Expect:** `1`; `77 lines, 568 questions, 1704 calls; comes out the same`; `OK`; the manifest count; `manifest up to date`; `0`; a clean tree. Read the vendors' price pages on the day. If a price went up, stop and write an entry first.

## 2. Tag

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
git -c user.name=Claude -c user.email=noreply@anthropic.com tag -a v0.85-prereg-r1 -m "v0.85 pre-registration"
git show -s --format='%h %D' 'v0.85-prereg-r1^{commit}'
git log --oneline origin/v0.80..v0.85-prereg-r1
)
```

**Expect:** one line with the tag, then only commits of this study. **STOP** if another study's draft is among them: a push would publish it.

## 3. Push that branch and that tag only

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
git push origin refs/heads/w481-v0-85:refs/heads/v0.85 refs/tags/v0.85-prereg-r1
git ls-remote origin refs/heads/v0.85 refs/tags/v0.85-prereg-r1
)
```

**Expect:** two lines. Never use `--all`, `--mirror` or `--tags`.

## 4. OSF: the tagged files of `osf/v85` to `v85` on ec6wh

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
mkdir $LOGS/stage85
git archive v0.85-prereg-r1 osf/v85 | tar -x -C $LOGS/stage85
test ! -e $LOGS/stage85/osf/v85/private
$PY $OSFD $LOGS/stage85/osf/v85 v85 --dry-run
)
```

**Expect:** only uploads, none different. **STOP** if something is already in `v85`.

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
$PY $OSFD $LOGS/stage85/osf/v85 v85 --sums $LOGS/v85.SHA256SUMS --receipt $LOGS/v85.osf_receipt.json
echo "exit 0"
)
```

**Expect:** `exit 0`.

## 5. Anchor file, then its deposit

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY -B $S/lock_v0_85.py --anchor
$PY -B $S/lock_v0_85.py --verify-anchor
$PY $OSFD $WT/osf/v85/anchor v85/anchor --sums $LOGS/v85a.SHA256SUMS --receipt $LOGS/v85a.osf_receipt.json
git add osf/v85/anchor
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.85: anchor"
git push origin refs/heads/w481-v0-85:refs/heads/v0.85
echo "exit 0"
)
```

**Expect:** `anchor written for` and the commit, `anchor verified`, `exit 0`. Only after block 4 ended with `exit 0`. **The study is locked here.**

## 6. Are the models still served? (free)

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY -B $S/check_models_v0_85.py --write
$PY -B $S/acquire_v0_85.py --dry-run | tail -8
)
```

**Expect:** `OK: the study can start`, then the pause at $30, the hard stop at $40 and `nothing sent`. **STOP** if a model isn't served, and never swap in another.

## 7. The questions (1,704 calls, about $19)

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY -B $S/lock_v0_85.py --verify-anchor
nohup caffeinate -i $PY -B $S/acquire_v0_85.py --collect >> $LOGS/collect85.log 2>&1 &
)
```

**Expect** at the end of the log: `result: done`. Then run the same block once more: it sends only what failed. Don't read answers. `result: pause` means $30 was reached; go on only with the author's word, adding `--approve-past-pause "WHO, WHEN"` after `--collect`. `result: stop` means the $40, the time limit or five wrong models in a row. **Nothing may raise the $40.**

## 8. Commit the answers

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY -B $S/score_v0_85.py --served
if grep -qiE '(^|[^a-z])sk-[a-z0-9*_-]{6}|AIza[a-z0-9_-]{6}|api[ _-]?key' osf/v85/data/v85_raw.jsonl; then echo "STOP: the file may hold a key"; exit 1; fi
cp osf/v85/data/v85_raw.jsonl $LOGS/v85_raw_backup.jsonl
git add osf/v85/data
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.85: answers"
git -c user.name=Claude -c user.email=noreply@anthropic.com tag -a v0.85-acquisition-locked -m "v0.85 answers"
git push origin refs/heads/w481-v0-85:refs/heads/v0.85 refs/tags/v0.85-acquisition-locked
)
```

**Expect** lines that end in `as asked` with status `ok`. If one says `ANOTHER MODEL`, stop and write an entry.

## 9. Names outside the list, before the score

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY -B $S/score_v0_85.py --others
)
```

**Expect** a list of names with counts and nothing else. If one is another spelling of a listed brand, write it in `osf/v85/data/joins_v0_85.csv` (columns `kind,spelling,brand`, the spelling in small letters with a space for every sign), say so in `DEVIATIONS.md`, and commit both. A rival stays a rival. If nothing needs joining, write no file.

## 10. Score (once), commit, deposit

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY -B $S/score_v0_85.py --run
$PY -B osf/v85/checks/second_scorer_v0_85.py osf/v85 --compare | tee $LOGS/second85.log
$PY -B osf/v85/checks/blind_scorer_v0_85.py osf/v85 | tee $LOGS/blind85.log
git add osf/v85/data
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.85: result"
git push origin refs/heads/w481-v0-85:refs/heads/v0.85
$PY $OSFD $WT/osf/v85/data v85/data --dry-run
$PY $OSFD $WT/osf/v85/data v85/data --sums $LOGS/v85d.SHA256SUMS --receipt $LOGS/v85d.osf_receipt.json
echo "exit 0"
)
```

**Expect** `LABELS AND FIGURES: THE SAME`, `BLIND SCORER: ... THE SAME` and `exit 0`. If it says `DIFFERENT`, the block ends before the commit: find the reason and write an entry before anything goes out. **No early use:** no figure of this study is shown to a client or quoted in a sales text before the paper and the full table are public.

**The texts** for each ending can be written after the lock. The sentences of the registration's §6 don't change.
