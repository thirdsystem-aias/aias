# LOCK_STEPS: v0.87, from the lock to the result

**Not to be run yet.** The separate review is on file (`DEVIATIONS.md`, Entry 1). Open: the author's yes. Run the blocks in order. Only `OSF_TOKEN` is needed, for the deposits; never print it. No model is called and nothing is spent. Every block loads a file of local paths (`WT` the worktree, `S` its `osf/v87/scripts`, `PY`, `OSFD` the deposit script, `LOGS`), which isn't deposited:

```bash
export LOCK_ENV=/full/path/to/lock_env_87.sh
```

## 1. Last checks, one commit

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
test "$(git branch --show-current)" = w485-v0-87
test -z "$(git status --porcelain)"
grep -q '^## Entry 1 ' osf/v87/DEVIATIONS.md
find osf/v87 -name __pycache__ -prune -exec rm -r {} +
sed -i '' "s/^\*\*Draft r\([0-9]\) of .*, before the lock\.\*\*/**Revision r\1, locked on $(date -u +%Y-%m-%d) (UTC).**/" osf/v87/prereg/PRE_REGISTRATION_v0_87.md
grep -c 'locked on' osf/v87/prereg/PRE_REGISTRATION_v0_87.md
$PY -B $S/tests/test_v0_87.py 2>&1 | tail -1
$PY -B $S/inputs_v0_87.py --check | tail -1
$PY -B $S/lock_v0_87.py --manifest
$PY -B $S/lock_v0_87.py --check
git add osf/v87
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.87 pre-registration: does a buying situation lift one brand alone"
git status --short
)
```

**Expect:** `1`; `OK`; `answers 2268`; the manifest count; `manifest up to date`; a clean tree. The check of the inputs prints no brand.

## 2. Tag, and proof that a push carries this study alone

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
git -c user.name=Claude -c user.email=noreply@anthropic.com tag -a v0.87-prereg-r1 -m "v0.87 pre-registration"
git fetch -q origin
git log --oneline origin/v1.37..v0.87-prereg-r1
if git log --format= --name-only origin/v1.37..v0.87-prereg-r1 | grep -v '^osf/v87/' | grep .; then echo "STOP: another study is in this push"; exit 1; fi
echo "only osf/v87"
)
```

**Expect:** commits of this study, then `only osf/v87`.

## 3. Push that branch and that tag only

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
git push origin refs/heads/w485-v0-87:refs/heads/v0.87 refs/tags/v0.87-prereg-r1
git ls-remote origin refs/heads/v0.87 refs/tags/v0.87-prereg-r1
)
```

**Expect:** two lines. Never use `--all`, `--mirror` or `--tags`, and never push `w482-free-studies`.

## 4. OSF: the tagged files to `v87` on ec6wh

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
mkdir $LOGS/stage87
git archive v0.87-prereg-r1 osf/v87 | tar -x -C $LOGS/stage87
$PY $OSFD $LOGS/stage87/osf/v87 v87 --dry-run
)
```

**Expect:** only uploads. **STOP** if something is already in `v87`.

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY $OSFD $LOGS/stage87/osf/v87 v87 --sums $LOGS/v87.SHA256SUMS --receipt $LOGS/v87.osf_receipt.json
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
test -s $LOGS/v87.osf_receipt.json
$PY -B $S/lock_v0_87.py --anchor
$PY $OSFD $WT/osf/v87/anchor v87/anchor --sums $LOGS/v87a.SHA256SUMS --receipt $LOGS/v87a.osf_receipt.json
git add osf/v87/anchor
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.87: anchor"
git push origin refs/heads/w485-v0-87:refs/heads/v0.87
echo "exit 0"
)
```

**Expect:** `anchor written for` and the commit, then `exit 0`. Only after block 4 ended with `exit 0`. **The study is locked here.**

## 6. Score, once, and the two other scorers

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY -B $S/score_v0_87.py
$PY -B $S/score2_v0_87.py
$PY -B $S/check_reviewer_v0_87.py
git add osf/v87/data
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.87: result"
git push origin refs/heads/w485-v0-87:refs/heads/v0.87
$PY $OSFD $WT/osf/v87/data v87/data --sums $LOGS/v87d.SHA256SUMS --receipt $LOGS/v87d.osf_receipt.json
echo "exit 0"
)
```

**Expect:** the word and its sentence, `SAME` twice, `exit 0`. If one says `DIFFERENT`, the block ends before the commit: find the reason and write an entry before anything goes out. Whatever came out is published.
