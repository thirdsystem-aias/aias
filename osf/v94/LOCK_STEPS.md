# LOCK_STEPS: v0.94, from the lock to the result

**Not to be run yet.** The review is on file (`DEVIATIONS.md`, Entry 1). Open: the author's yes. **Blocks 1 to 5 have to end before the first call of v0.80 (planned for December 26, 2026, 00:05 US Central).** If v0.80 has started, stop. Run the blocks in order. Only `OSF_TOKEN` is needed, for the deposits; never print it. No model is called and nothing is spent. Every block loads a file of local paths (`WT` the worktree, `S` its `osf/v94/scripts`, `PY`, `OSFD` the deposit script, `LOGS`), which isn't deposited:

```bash
export LOCK_ENV=/full/path/to/lock_env_94.sh
```

## 1. Last checks, one commit

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
test "$(git branch --show-current)" = w552-v0-94
test -z "$(git status --porcelain)"
grep -q '^## Entry 1 ' osf/v94/DEVIATIONS.md
find osf/v94 -name __pycache__ -prune -exec rm -r {} +
sed -i '' "s/^\*\*Draft r\([0-9]\) of .*, before the lock\.\*\*/**Revision r\1, locked on $(date -u +%Y-%m-%d) (UTC).**/" osf/v94/prereg/PRE_REGISTRATION_v0_94.md
grep -c 'locked on' osf/v94/prereg/PRE_REGISTRATION_v0_94.md
$PY -B $S/tests/test_v0_94.py 2>&1 | tail -1
$PY -B $S/lock_v0_94.py --manifest
$PY -B $S/lock_v0_94.py --check
git add osf/v94
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.94 pre-registration: does each AI have house favorites, and do they repeat"
git status --short
)
```

**Expect:** `1`; `OK`; the manifest count; `manifest up to date`; a clean tree.

## 2. Tag, and proof that a push carries this study alone

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
git -c user.name=Claude -c user.email=noreply@anthropic.com tag -a v0.94-prereg-r1 -m "v0.94 pre-registration"
git fetch -q origin
git log --oneline origin/v1.37..v0.94-prereg-r1
if git log --format= --name-only origin/v1.37..v0.94-prereg-r1 | grep -v '^osf/v94/' | grep .; then echo "STOP: another study is in this push"; exit 1; fi
echo "only osf/v94"
)
```

**Expect:** commits of this study, then `only osf/v94`.

## 3. Push that branch and that tag only

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
git push origin refs/heads/w552-v0-94:refs/heads/v0.94 refs/tags/v0.94-prereg-r1
git ls-remote origin refs/heads/v0.94 refs/tags/v0.94-prereg-r1
)
```

**Expect:** two lines. Never use `--all`, `--mirror` or `--tags`.

## 4. OSF: the tagged files to `v94` on ec6wh

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
mkdir $LOGS/stage94
git archive v0.94-prereg-r1 osf/v94 | tar -x -C $LOGS/stage94
$PY $OSFD $LOGS/stage94/osf/v94 v94 --dry-run
)
```

**Expect:** only uploads. **STOP** if something is already in `v94`.

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY $OSFD $LOGS/stage94/osf/v94 v94 --sums $LOGS/v94.SHA256SUMS --receipt $LOGS/v94.osf_receipt.json
echo "exit 0"
)
```

**Expect:** `exit 0`.

## 5. Anchor

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
test -s $LOGS/v94.osf_receipt.json
$PY -B $S/lock_v0_94.py --anchor
$PY $OSFD $WT/osf/v94/anchor v94/anchor --sums $LOGS/v94a.SHA256SUMS --receipt $LOGS/v94a.osf_receipt.json
git add osf/v94/anchor
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.94: anchor"
git push origin refs/heads/w552-v0-94:refs/heads/v0.94
echo "exit 0"
)
```

**Expect:** `anchor written for` and the commit, then `exit 0`. Only after block 4 ended with `exit 0`. **The study is locked here.**

## 6. After v0.80 has its result on origin: score, once, and the second scorer

Only when v0.80's second scoring program agrees with its result, and the side reading and the check of its Entry 7 have run.

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
git fetch -q origin
$PY -B $S/score_v0_94.py $(git rev-parse origin/v0.80)
$PY -B $S/score2_v0_94.py
git add osf/v94/data
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.94: result"
git push origin refs/heads/w552-v0-94:refs/heads/v0.94
$PY $OSFD $WT/osf/v94/data v94/data --sums $LOGS/v94d.SHA256SUMS --receipt $LOGS/v94d.osf_receipt.json
echo "exit 0"
)
```

**Expect:** the word with its figures, the other side with its own, `SAME` with both words, `exit 0`. If it says `REFUSED: the anchor isn't older`, the study can't use these answers: write an entry and stop. If the second says `DIFFERENT`, the block ends before the commit: find the reason and write an entry before anything goes out. Whatever came out is published.
