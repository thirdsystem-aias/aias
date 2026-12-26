# LOCK_STEPS: v1.05, from the lock to the result

**Open:** the review by a separate session with its second setting of the kinds (`DEVIATIONS.md`, Entry 1; block 1 stops without it), and the author's yes. In the same evening, after block 5, v0.80's log and the register get their entries on this study, before the first call. **Blocks 1 to 5 have to end before the first call of v0.80 (planned for December 26, 2026, 00:05 US Central).** If v0.80 has started, stop. Run the blocks in order. Only `OSF_TOKEN` is needed, for the deposits; never print it. No model is called and nothing is spent. Every block loads a file of local paths (`WT` the worktree, `S` its `osf/v105/scripts`, `PY`, `OSFD` the deposit script, `LOGS`), which isn't deposited:

```bash
export LOCK_ENV=/full/path/to/lock_env_105.sh
```

## 1. Last checks, one commit

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
test "$(git branch --show-current)" = w623-v1-05
test -z "$(git status --porcelain)"
grep -q '^## Entry 1 ' osf/v105/DEVIATIONS.md
find osf/v105 -name __pycache__ -prune -exec rm -r {} +
sed -i '' "s/^\*\*Draft r\([0-9]\) of .*, before the lock\.\*\*/**Revision r\1, locked on $(date -u +%Y-%m-%d) (UTC).**/" osf/v105/prereg/PRE_REGISTRATION_v1_05.md
grep -c 'locked on' osf/v105/prereg/PRE_REGISTRATION_v1_05.md
$PY -B $S/tests/test_v1_05.py 2>&1 | tail -1
$PY -B $S/lock_v1_05.py --manifest
$PY -B $S/lock_v1_05.py --check
git add osf/v105
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v1.05 pre-registration: does a special need open the door to other brands"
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
git -c user.name=Claude -c user.email=noreply@anthropic.com tag -a v1.05-prereg-r1 -m "v1.05 pre-registration"
git fetch -q origin
git log --oneline origin/v1.37..v1.05-prereg-r1
if git log --format= --name-only origin/v1.37..v1.05-prereg-r1 | grep -v '^osf/v105/' | grep .; then echo "STOP: another study is in this push"; exit 1; fi
echo "only osf/v105"
)
```

**Expect:** commits of this study, then `only osf/v105`.

## 3. Push that branch and that tag only

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
git push origin refs/heads/w623-v1-05:refs/heads/v1.05 refs/tags/v1.05-prereg-r1
git ls-remote origin refs/heads/v1.05 refs/tags/v1.05-prereg-r1
)
```

**Expect:** two lines. Never use `--all`, `--mirror` or `--tags`.

## 4. OSF: the tagged files to `v105` on ec6wh

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
mkdir $LOGS/stage105
git archive v1.05-prereg-r1 osf/v105 | tar -x -C $LOGS/stage105
$PY $OSFD $LOGS/stage105/osf/v105 v105 --dry-run
)
```

**Expect:** only uploads. **STOP** if something is already in `v105`.

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY $OSFD $LOGS/stage105/osf/v105 v105 --sums $LOGS/v105.SHA256SUMS --receipt $LOGS/v105.osf_receipt.json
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
test -s $LOGS/v105.osf_receipt.json
$PY -B $S/lock_v1_05.py --anchor
$PY $OSFD $WT/osf/v105/anchor v105/anchor --sums $LOGS/v105a.SHA256SUMS --receipt $LOGS/v105a.osf_receipt.json
git add osf/v105/anchor
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v1.05: anchor"
git push origin refs/heads/w623-v1-05:refs/heads/v1.05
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
$PY -B $S/score_v1_05.py $(git rev-parse origin/v0.80)
$PY -B $S/score2_v1_05.py
git add osf/v105/data
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v1.05: result"
git push origin refs/heads/w623-v1-05:refs/heads/v1.05
$PY $OSFD $WT/osf/v105/data v105/data --sums $LOGS/v105d.SHA256SUMS --receipt $LOGS/v105d.osf_receipt.json
echo "exit 0"
)
```

**Expect:** the word with its figures and, where it applies, `may be the writer or the money`; `SAME` with the word, `exit 0`. If it says `REFUSED: the anchor isn't older`, the study can't use these answers: write an entry and stop. If the second says `DIFFERENT`, the block ends before the commit: find the reason and write an entry before anything goes out. Whatever came out is published.
