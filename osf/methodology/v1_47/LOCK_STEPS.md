# LOCK_STEPS: v1.47, from the lock to the result

**Not to be run yet.** Open: a separate review, if wanted (then an Entry 1 in `DEVIATIONS.md`), and the author's yes. **Blocks 1 to 5 have to be done before v0.80's first call (planned for December 26, 2026, 00:05 US Central).** Block 6 waits for v0.80's own result on origin. Only `OSF_TOKEN` is needed, for the deposits; never print it. No model is called and nothing is spent. Every block loads a file of local paths (`WT` the worktree, `S` its `osf/methodology/v1_47/scripts`, `PY`, `OSFD` the deposit script, `LOGS`, `RAW80` where v0.80's collector will write), which isn't deposited:

```bash
export LOCK_ENV=/full/path/to/lock_env_147.sh
```

## 1. Last checks, one commit

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
test "$(git branch --show-current)" = w527-v1-47
test -z "$(git status --porcelain)"
if test -e "$RAW80"; then echo "STOP: v0.80 has begun to collect"; exit 1; fi
find osf/methodology/v1_47 -name __pycache__ -prune -exec rm -r {} +
sed -i '' "s/^\*\*Draft r\([0-9]\) of .*, before the lock\.\*\*/**Revision r\1, locked on $(date -u +%Y-%m-%d) (UTC).**/" osf/methodology/v1_47/prereg/PRE_REGISTRATION_v1_47.md
grep -c 'locked on' osf/methodology/v1_47/prereg/PRE_REGISTRATION_v1_47.md
$PY -B $S/code_traits_v1_47.py --check
$PY -B $S/tests/test_v1_47.py 2>&1 | tail -1
$PY -B $S/lock_v1_47.py --manifest
$PY -B $S/lock_v1_47.py --check
git add osf/methodology/v1_47
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v1.47 pre-registration: a score for a stated mix of questions"
git status --short
)
```

**Expect:** `1`; `traits up to date`; `OK` (the tests take about a minute); the manifest count; `manifest up to date`; a clean tree. If v0.80 has begun, write an entry with both times before going on.

## 2. Tag, and proof that a push carries this study alone

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
git -c user.name=Claude -c user.email=noreply@anthropic.com tag -a v1.47-prereg-r1 -m "v1.47 pre-registration"
git fetch -q origin
git log --oneline origin/v1.37..v1.47-prereg-r1
if git log --format= --name-only origin/v1.37..v1.47-prereg-r1 | grep -v '^osf/methodology/v1_47/' | grep .; then echo "STOP: another study is in this push"; exit 1; fi
echo "only osf/methodology/v1_47"
)
```

**Expect:** commits of this study, then `only osf/methodology/v1_47`.

## 3. Push that branch and that tag only

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
git push origin refs/heads/w527-v1-47:refs/heads/v1.47 refs/tags/v1.47-prereg-r1
git ls-remote origin refs/heads/v1.47 refs/tags/v1.47-prereg-r1
)
```

**Expect:** two lines. Never use `--all`, `--mirror` or `--tags`.

## 4. OSF: the tagged files to `methodology/v1_47` on ec6wh

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
mkdir $LOGS/stage147
git archive v1.47-prereg-r1 osf/methodology/v1_47 | tar -x -C $LOGS/stage147
$PY $OSFD $LOGS/stage147/osf/methodology/v1_47 methodology/v1_47 --dry-run
)
```

**Expect:** only uploads. **STOP** if something is already in `methodology/v1_47`.

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY $OSFD $LOGS/stage147/osf/methodology/v1_47 methodology/v1_47 --sums $LOGS/v147.SHA256SUMS --receipt $LOGS/v147.osf_receipt.json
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
test -s $LOGS/v147.osf_receipt.json
$PY -B $S/lock_v1_47.py --anchor
$PY $OSFD $WT/osf/methodology/v1_47/anchor methodology/v1_47/anchor --sums $LOGS/v147a.SHA256SUMS --receipt $LOGS/v147a.osf_receipt.json
git add osf/methodology/v1_47/anchor
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v1.47: anchor"
git push origin refs/heads/w527-v1-47:refs/heads/v1.47
echo "exit 0"
)
```

**Expect:** `anchor written for` and the commit, then `exit 0`. Only after block 4 ended with `exit 0`. **The study is locked here.**

## 6. Score, once, and the second scorer (only after v0.80's own result is on origin)

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
git fetch -q origin
$PY -B $S/score_v1_47.py
$PY -B $S/score2_v1_47.py
git add osf/methodology/v1_47/data
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v1.47: result"
git push origin refs/heads/w527-v1-47:refs/heads/v1.47
$PY $OSFD $WT/osf/methodology/v1_47/data methodology/v1_47/data --sums $LOGS/v147d.SHA256SUMS --receipt $LOGS/v147d.osf_receipt.json
echo "exit 0"
)
```

**Expect:** the main label and its sentence, the two other labels, `SAME`, `exit 0`. `REFUSED: v0.80 has no result of its own yet` means wait. If it says `DIFFERENT`, the block ends before the commit: find the reason and write an entry before anything goes out. Whatever came out is published.
