# LOCK_STEPS: v1.45, from the lock to the result

**Blocks 1 to 5 have to end before v0.80's first call (planned for December 26, 00:05 US Central); the scorer refuses otherwise. Block 6 waits for v0.80's public result.** The separate review is on file (`DEVIATIONS.md`, Entries 1 to 3). Open: the author's yes, and the register of the group on OSF (`registers/free_studies_2026-12-25`), which section 6 of the registration points to. Run the blocks in order, each once. Only `OSF_TOKEN` is needed, for the deposits; never print it. No model is called and nothing is spent. Every block loads a file of local paths (`WT` the worktree, `S` its `osf/methodology/v1_45/scripts`, `PY`, `OSFD` the deposit script, `LOGS`), which isn't deposited:

```bash
export LOCK_ENV=/full/path/to/lock_env_145.sh
```

## 1. Last checks, one commit

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
test "$(git branch --show-current)" = w542-v1-45
test -z "$(git status --porcelain)"
test -z "$(git ls-files osf/methodology/v1_45 | grep pycache)"
sed -i '' "s/^\*\*Draft r\([0-9]\) of .*, before the lock\.\*\*/**Revision r\1, locked on $(date -u +%Y-%m-%d) (UTC).**/" osf/methodology/v1_45/prereg/PRE_REGISTRATION_v1_45.md
grep -c 'locked on' osf/methodology/v1_45/prereg/PRE_REGISTRATION_v1_45.md
$PY -B $S/tests/test_v1_45.py 2>&1 | tail -1
$PY -B $S/lock_v1_45.py --manifest
$PY -B $S/lock_v1_45.py --check
git add osf/methodology/v1_45
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v1.45 pre-registration: do questions by several writers miss less"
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
git -c user.name=Claude -c user.email=noreply@anthropic.com tag -a v1.45-prereg-r1 -m "v1.45 pre-registration"
git fetch -q origin
git log --oneline origin/v1.37..v1.45-prereg-r1
if git log --format= --name-only origin/v1.37..v1.45-prereg-r1 | grep -v '^osf/methodology/v1_45/' | grep .; then echo "STOP: another study is in this push"; exit 1; fi
echo "only osf/methodology/v1_45"
)
```

**Expect:** commits of this study, then `only osf/methodology/v1_45`.

## 3. Push that branch and that tag only

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
git push origin refs/heads/w542-v1-45:refs/heads/v1.45 refs/tags/v1.45-prereg-r1
git ls-remote origin refs/heads/v1.45 refs/tags/v1.45-prereg-r1
)
```

**Expect:** two lines. Never use `--all`, `--mirror` or `--tags`, and push no other branch.

## 4. OSF: the tagged files to `methodology/v1_45` on ec6wh

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
mkdir $LOGS/stage145
git archive v1.45-prereg-r1 osf/methodology/v1_45 | tar -x -C $LOGS/stage145
$PY $OSFD $LOGS/stage145/osf/methodology/v1_45 methodology/v1_45 --dry-run
)
```

**Expect:** only uploads. **STOP** if something is already in `methodology/v1_45`.

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY $OSFD $LOGS/stage145/osf/methodology/v1_45 methodology/v1_45 --sums $LOGS/v145.SHA256SUMS --receipt $LOGS/v145.osf_receipt.json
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
test -s $LOGS/v145.osf_receipt.json
$PY -B $S/lock_v1_45.py --anchor
$PY $OSFD $WT/osf/methodology/v1_45/anchor methodology/v1_45/anchor --sums $LOGS/v145a.SHA256SUMS --receipt $LOGS/v145a.osf_receipt.json
git add osf/methodology/v1_45/anchor
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v1.45: anchor"
git push origin refs/heads/w542-v1-45:refs/heads/v1.45
echo "exit 0"
)
```

**Expect:** `anchor written for` and the commit, then `exit 0`. Only after block 4 ended with `exit 0`. **The study is locked here.**

## 6. Score, once, and the two other scorers

Only when all of this is true: `v0.80-acquisition-locked` is on origin; v0.80's codes, joins and result are public; its second program reports no difference; its side reading and the check of its Entry 7 have run.

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
git fetch -q --no-tags origin +refs/heads/v0.80:refs/remotes/origin/v0.80 refs/tags/v0.80-acquisition-locked:refs/tags/v0.80-acquisition-locked
$PY -B $S/score_v1_45.py
$PY -B $S/score2_v1_45.py
$PY -B $S/score3_v1_45.py --compare
git add osf/methodology/v1_45/data
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v1.45: result"
git push origin refs/heads/w542-v1-45:refs/heads/v1.45
$PY $OSFD $WT/osf/methodology/v1_45/data methodology/v1_45/data --sums $LOGS/v145d.SHA256SUMS --receipt $LOGS/v145d.osf_receipt.json
echo "exit 0"
)
```

**Expect:** the label and the numbers, `SAME`, `THIRD SCORER: SAME`, `exit 0`. If one says `DIFFERENT`, the block ends before the commit: find the reason and write an entry before anything goes out. Whatever came out is published.
