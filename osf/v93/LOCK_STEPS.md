# LOCK_STEPS: v0.93, from the lock to the result

**Not to be run yet.** Open: the second sort (block 0), a separate review, and the author's yes. Run the blocks in order. Only `OSF_TOKEN` is needed, for the deposits; never print it. No model is called and nothing is spent. Every block loads a file of local paths (`WT` the worktree, `S` its `osf/v93/scripts`, `PY`, `OSFD` the deposit script, `LOGS`), which isn't deposited:

```bash
export LOCK_ENV=/full/path/to/lock_env_93.sh
```

## 0. The second sort (a separate session, before the lock)

It reads section 3 of the registration and fills the column `brand` of `prereg/second_sort_v0_93.csv` with the brand that a string names, or `no`. It doesn't open `others_v0_93.csv` or `not_brands_v0_93.csv` before it has committed its file. Then:

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY -B $S/second_sort_v0_93.py --compare
)
```

The agreement and every correction go into `DEVIATIONS.md` as Entry 1. After a correction, `score_v0_93.py --unsorted` has to print `0 strings unsorted`.

## 1. Last checks, one commit

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
test "$(git branch --show-current)" = w531-v0-93
test -z "$(git status --porcelain)"
grep -q '^## Entry 1 ' osf/v93/DEVIATIONS.md
find osf/v93 -name __pycache__ -prune -exec rm -r {} +
sed -i '' "s/^\*\*Draft r\([0-9]\) of .*, before the lock\.\*\*/**Revision r\1, locked on $(date -u +%Y-%m-%d) (UTC).**/" osf/v93/prereg/PRE_REGISTRATION_v0_93.md
grep -c 'locked on' osf/v93/prereg/PRE_REGISTRATION_v0_93.md
$PY -B $S/tests/test_read_v0_93.py 2>&1 | tail -1
$PY -B $S/tests/test_score_v0_93.py 2>&1 | tail -1
$PY -B $S/score_v0_93.py --unsorted
$PY -B $S/lock_v0_93.py --manifest
$PY -B $S/lock_v0_93.py --check
git add osf/v93
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.93 pre-registration: how much of what AI recommends is missing from our lists"
git status --short
)
```

**Expect:** `1`; `OK` twice; `0 strings unsorted`; the manifest count; `manifest up to date`; a clean tree. This step prints no count of any brand.

## 2. Tag, and proof that a push carries this study alone

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
git -c user.name=Claude -c user.email=noreply@anthropic.com tag -a v0.93-prereg-r1 -m "v0.93 pre-registration"
git fetch -q origin
git log --oneline origin/v1.37..v0.93-prereg-r1
if git log --format= --name-only origin/v1.37..v0.93-prereg-r1 | grep -v '^osf/v93/' | grep .; then echo "STOP: another study is in this push"; exit 1; fi
echo "only osf/v93"
)
```

**Expect:** commits of this study, then `only osf/v93`.

## 3. Push that branch and that tag only

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
git push origin refs/heads/w531-v0-93:refs/heads/v0.93 refs/tags/v0.93-prereg-r1
git ls-remote origin refs/heads/v0.93 refs/tags/v0.93-prereg-r1
)
```

**Expect:** two lines. Never use `--all`, `--mirror` or `--tags`.

## 4. OSF: the tagged files to `v93` on ec6wh

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
mkdir $LOGS/stage93
git archive v0.93-prereg-r1 osf/v93 | tar -x -C $LOGS/stage93
$PY $OSFD $LOGS/stage93/osf/v93 v93 --dry-run
)
```

**Expect:** only uploads. **STOP** if something is already in `v93`.

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY $OSFD $LOGS/stage93/osf/v93 v93 --sums $LOGS/v93.SHA256SUMS --receipt $LOGS/v93.osf_receipt.json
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
test -s $LOGS/v93.osf_receipt.json
$PY -B $S/lock_v0_93.py --anchor
$PY $OSFD $WT/osf/v93/anchor v93/anchor --sums $LOGS/v93a.SHA256SUMS --receipt $LOGS/v93a.osf_receipt.json
git add osf/v93/anchor
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.93: anchor"
git push origin refs/heads/w531-v0-93:refs/heads/v0.93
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
$PY -B $S/score_v0_93.py
$PY -B $S/score2_v0_93.py
git add osf/v93/data
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.93: result"
git push origin refs/heads/w531-v0-93:refs/heads/v0.93
$PY $OSFD $WT/osf/v93/data v93/data --sums $LOGS/v93d.SHA256SUMS --receipt $LOGS/v93d.osf_receipt.json
echo "exit 0"
)
```

**Expect:** the word and its sentence, `SAME` with the same word, the line `anywhere in the text`, `exit 0`. If it says `DIFFERENT`, the block ends before the commit: find the reason and write an entry before anything goes out. Whatever came out is published.
