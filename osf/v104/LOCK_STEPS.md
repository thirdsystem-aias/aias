# LOCK_STEPS: v1.04, from the lock to the result

**Reviewed** by a separate session (`DEVIATIONS.md`, Entry 1; block 1 stops without it). Open: the author's yes. In the same evening, after block 5, v0.80's log and the register get their entries on this study, before the first call. **Blocks 1 to 5 have to end before the first call of v0.80 (planned for December 26, 2026, 00:05 US Central).** If v0.80 has started, stop. Run the blocks in order. Only `OSF_TOKEN` is needed, for the deposits; never print it. No model is called and nothing is spent. Every block loads a file of local paths (`WT` the worktree, `S` its `osf/v104/scripts`, `PY`, `OSFD` the deposit script, `LOGS`), which isn't deposited:

```bash
export LOCK_ENV=/full/path/to/lock_env_104.sh
```

## 1. Last checks, one commit

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
test "$(git branch --show-current)" = w609-v1-04
test -z "$(git status --porcelain)"
grep -q '^## Entry 1 ' osf/v104/DEVIATIONS.md
find osf/v104 -name __pycache__ -prune -exec rm -r {} +
sed -i '' "s/^\*\*Draft r\([0-9]\) of .*, before the lock\.\*\*/**Revision r\1, locked on $(date -u +%Y-%m-%d) (UTC).**/" osf/v104/prereg/PRE_REGISTRATION_v1_04.md
grep -c 'locked on' osf/v104/prereg/PRE_REGISTRATION_v1_04.md
$PY -B $S/tests/test_v1_04.py 2>&1 | tail -1
$PY -B $S/lock_v1_04.py --manifest
$PY -B $S/lock_v1_04.py --check
git add osf/v104
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v1.04 pre-registration: who is named instead of you, and does it tell more than the list of leaders"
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
git -c user.name=Claude -c user.email=noreply@anthropic.com tag -a v1.04-prereg-r1 -m "v1.04 pre-registration"
git fetch -q origin
git log --oneline origin/v1.37..v1.04-prereg-r1
if git log --format= --name-only origin/v1.37..v1.04-prereg-r1 | grep -v '^osf/v104/' | grep .; then echo "STOP: another study is in this push"; exit 1; fi
echo "only osf/v104"
)
```

**Expect:** commits of this study, then `only osf/v104`.

## 3. Push that branch and that tag only

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
git push origin refs/heads/w609-v1-04:refs/heads/v1.04 refs/tags/v1.04-prereg-r1
git ls-remote origin refs/heads/v1.04 refs/tags/v1.04-prereg-r1
)
```

**Expect:** two lines. Never use `--all`, `--mirror` or `--tags`.

## 4. OSF: the tagged files to `v104` on ec6wh

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
mkdir $LOGS/stage104
git archive v1.04-prereg-r1 osf/v104 | tar -x -C $LOGS/stage104
$PY $OSFD $LOGS/stage104/osf/v104 v104 --dry-run
)
```

**Expect:** only uploads. **STOP** if something is already in `v104`.

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY $OSFD $LOGS/stage104/osf/v104 v104 --sums $LOGS/v104.SHA256SUMS --receipt $LOGS/v104.osf_receipt.json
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
test -s $LOGS/v104.osf_receipt.json
$PY -B $S/lock_v1_04.py --anchor
$PY $OSFD $WT/osf/v104/anchor v104/anchor --sums $LOGS/v104a.SHA256SUMS --receipt $LOGS/v104a.osf_receipt.json
git add osf/v104/anchor
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v1.04: anchor"
git push origin refs/heads/w609-v1-04:refs/heads/v1.04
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
$PY -B $S/score_v1_04.py $(git rev-parse origin/v0.80)
$PY -B $S/score2_v1_04.py
git add osf/v104/data
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v1.04: result"
git push origin refs/heads/w609-v1-04:refs/heads/v1.04
$PY $OSFD $WT/osf/v104/data v104/data --sums $LOGS/v104d.SHA256SUMS --receipt $LOGS/v104d.osf_receipt.json
echo "exit 0"
)
```

**Expect:** the word with its figures and, where it applies, `by little` or `only which AI`; `SAME` with the word, `exit 0`. If it says `REFUSED: the anchor isn't older`, the study can't use these answers: write an entry and stop. If the second says `DIFFERENT`, the block ends before the commit: find the reason and write an entry before anything goes out. Whatever came out is published.
