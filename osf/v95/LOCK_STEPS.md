# LOCK_STEPS: v0.95, from the lock to the result

**Not to be run without the author's yes.** The separate review is Entry 1 of `DEVIATIONS.md` (block 1 stops without it). Run the blocks in order. Only `OSF_TOKEN` is needed, for the deposits; never print it. No model is called and nothing is spent. Every block loads a file of local paths (`WT` the worktree, `BRANCH` its branch, `S` its `osf/v95/scripts`, `PY`, `OSFD` the deposit script, `LOGS`), which isn't deposited:

```bash
export LOCK_ENV=/full/path/to/lock_env_95.sh
```

## 1. Last checks, one commit

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
test "$(git branch --show-current)" = $BRANCH
test -z "$(git status --porcelain)"
grep -q '^## Entry 1 ' osf/v95/DEVIATIONS.md
find osf/v95 -name __pycache__ -prune -exec rm -r {} +
sed -i '' "s/^\*\*Draft r\([0-9]\) of .*, before the lock\.\*\*/**Revision r\1, locked on $(date -u +%Y-%m-%d) (UTC).**/" osf/v95/prereg/PRE_REGISTRATION_v0_95.md
grep -c 'locked on' osf/v95/prereg/PRE_REGISTRATION_v0_95.md
$PY -B $S/tests/test_v0_95.py 2>&1 | tail -1
$PY -B $S/freeze_v0_95.py --check | tail -1
$PY -B $S/lock_v0_95.py --manifest
$PY -B $S/lock_v0_95.py --check
git add osf/v95
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.95 pre-registration: how closely AI naming follows a brand's size, our studies pooled"
git status --short
)
```

**Expect:** `1`; `OK`; `inputs as the public commits give them: 513 rows`; the manifest count; `manifest up to date`; a clean tree. The tests take about a minute.

## 2. Tag, and proof that a push carries this study alone

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
git -c user.name=Claude -c user.email=noreply@anthropic.com tag -a v0.95-prereg-r1 -m "v0.95 pre-registration"
git fetch -q origin
git log --oneline origin/v0.73..v0.95-prereg-r1
if git log --format= --name-only origin/v0.73..v0.95-prereg-r1 | grep -v '^osf/v95/' | grep .; then echo "STOP: another study is in this push"; exit 1; fi
echo "only osf/v95"
)
```

**Expect:** commits of this study, then `only osf/v95`.

## 3. Push that branch and that tag only

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
git push origin refs/heads/${BRANCH}:refs/heads/v0.95 refs/tags/v0.95-prereg-r1
git ls-remote origin refs/heads/v0.95 refs/tags/v0.95-prereg-r1
)
```

**Expect:** two lines. Never use `--all`, `--mirror` or `--tags`.

## 4. OSF: the tagged files to `v95` on ec6wh

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
mkdir $LOGS/stage95
git archive v0.95-prereg-r1 osf/v95 | tar -x -C $LOGS/stage95
$PY $OSFD $LOGS/stage95/osf/v95 v95 --dry-run
)
```

**Expect:** only uploads. **STOP** if something is already in `v95`.

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY $OSFD $LOGS/stage95/osf/v95 v95 --sums $LOGS/v95.SHA256SUMS --receipt $LOGS/v95.osf_receipt.json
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
test -s $LOGS/v95.osf_receipt.json
$PY -B $S/lock_v0_95.py --anchor
$PY $OSFD $WT/osf/v95/anchor v95/anchor --sums $LOGS/v95a.SHA256SUMS --receipt $LOGS/v95a.osf_receipt.json
git add osf/v95/anchor
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.95: anchor"
git push origin refs/heads/${BRANCH}:refs/heads/v0.95
echo "exit 0"
)
```

**Expect:** `anchor written for` and the commit, then `exit 0`. Only after block 4 ended with `exit 0`. **The study is locked here.**

## 6. Score, once, and the second scorer

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY -B $S/score_v0_95.py
$PY -B $S/score2_v0_95.py
git add osf/v95/data
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.95: result"
git push origin refs/heads/${BRANCH}:refs/heads/v0.95
$PY $OSFD $WT/osf/v95/data v95/data --sums $LOGS/v95d.SHA256SUMS --receipt $LOGS/v95d.osf_receipt.json
echo "exit 0"
)
```

**Expect:** `no verdict` with where zero lies for the average and for the next category, the figures, `SAME`, `exit 0`. If one says `DIFFERENT`, the block ends before the commit: find the reason and write an entry before anything goes out. Whatever came out is published.

## 7. Later: the repeat with recognition

Only once the correction of v0.26 is public (planned for January 2027). Copy its three figures without the 21 ranks into `osf/v95/data/recognition_v0_26.csv` (`set,rho,brands,source`). The correction prints them against the rank itself, where 1 is the best seller, so **turn the sign round**. Then:

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY -B $S/recognition_v0_95.py
)
```

**Expect:** the figures and `same_sentence`. Then a dated entry in `DEVIATIONS.md`, a commit, and the push and deposit as in block 6, the deposit to `v95/data_recognition`. If `same_sentence` is false, a note goes beside the headline everywhere.
