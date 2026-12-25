# LOCK_STEPS: v1.46, from the lock to the result

**Not to be run yet.** Open: the author's yes, and the register of the group online at the address in section 10 of the registration. Run the blocks in order. Only `OSF_TOKEN` is needed, for the deposits; never print it. No model is called and nothing is spent. Every block loads a file of local paths (`WT` the worktree, `BRANCH`, `S` its scripts, `PY`, `OSFD` the deposit script, `LOGS`), which isn't deposited:

```bash
export LOCK_ENV=/full/path/to/lock_env_146.sh
```

## 1. Last checks, one commit

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
test "$(git branch --show-current)" = $BRANCH
test -z "$(git status --porcelain)"
find osf/methodology/v1_46 -name __pycache__ -prune -exec rm -r {} +
sed -i '' "s/^\*\*Draft r1 of .*, before the lock\.\*\*/**Revision r1, locked on $(date -u +%Y-%m-%d) (UTC).**/" osf/methodology/v1_46/prereg/PRE_REGISTRATION_v1_46.md
grep -c 'locked on' osf/methodology/v1_46/prereg/PRE_REGISTRATION_v1_46.md
$PY -B $S/tests/test_v1_46.py 2>&1 | tail -1
$PY -B $S/inputs_v1_46.py --check | sed -n '1p;$p'
$PY -B $S/lock_v1_46.py --manifest
$PY -B $S/lock_v1_46.py --check
git add osf/methodology/v1_46
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v1.46 pre-registration: how to count a brand"
git status --short
)
```

**Expect:** `1`; `OK`; `answers 1584`; `6264 cells, 0 differ`; the manifest count; `manifest up to date`; a clean tree.

## 2. Tag, and proof that a push carries this study alone

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
git -c user.name=Claude -c user.email=noreply@anthropic.com tag -a v1.46-prereg-r1 -m "v1.46 pre-registration"
git fetch -q origin
git log --oneline origin/v1.37..v1.46-prereg-r1
if git log --format= --name-only origin/v1.37..v1.46-prereg-r1 | grep -v '^osf/methodology/v1_46/' | grep .; then echo "STOP: another study is in this push"; exit 1; fi
echo "only osf/methodology/v1_46"
)
```

**Expect:** commits of this study, then `only osf/methodology/v1_46`.

## 3. Push that branch and that tag only

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
git push origin refs/heads/$BRANCH:refs/heads/v1.46 refs/tags/v1.46-prereg-r1
git ls-remote origin refs/heads/v1.46 refs/tags/v1.46-prereg-r1
)
```

**Expect:** two lines. Never use `--all`, `--mirror` or `--tags`.

## 4. OSF: the tagged files to `methodology/v1_46` on ec6wh

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
mkdir $LOGS/stage146
git archive v1.46-prereg-r1 osf/methodology/v1_46 | tar -x -C $LOGS/stage146
$PY $OSFD $LOGS/stage146/osf/methodology/v1_46 methodology/v1_46 --dry-run
)
```

**Expect:** only uploads. **STOP** if something is already in `methodology/v1_46`.

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY $OSFD $LOGS/stage146/osf/methodology/v1_46 methodology/v1_46 --sums $LOGS/v146.SHA256SUMS --receipt $LOGS/v146.osf_receipt.json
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
test -s $LOGS/v146.osf_receipt.json
$PY -B $S/lock_v1_46.py --anchor
$PY $OSFD $WT/osf/methodology/v1_46/anchor methodology/v1_46/anchor --sums $LOGS/v146a.SHA256SUMS --receipt $LOGS/v146a.osf_receipt.json
git add osf/methodology/v1_46/anchor
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v1.46: anchor"
git push origin refs/heads/$BRANCH:refs/heads/v1.46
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
$PY -B $S/score_v1_46.py
$PY -B $S/score2_v1_46.py
$PY -B $S/score3_v1_46.py
git add osf/methodology/v1_46/data
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v1.46: result"
git push origin refs/heads/$BRANCH:refs/heads/v1.46
$PY $OSFD $WT/osf/methodology/v1_46/data methodology/v1_46/data --sums $LOGS/v146d.SHA256SUMS --receipt $LOGS/v146d.osf_receipt.json
echo "exit 0"
)
```

**Expect:** the figure with its word, `SAME` twice, `exit 0`. If it says `DIFFERENT`, the block ends before the commit: find the reason and write an entry before anything goes out. Whatever came out is published.
