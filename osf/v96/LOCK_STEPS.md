# LOCK_STEPS: v0.96, from the lock to the counts

**Not to be run yet.** Open: the author's yes. **The anchor (block 5) has to be written before the first answer of v0.80, December 26, 2026, 06:05 UTC (00:05 in Texas).** Better before December 26, 00:00 UTC (18:00 in Texas on December 25), when v0.80's window opens. If it comes after v0.80's first answer, write an entry first: the forecasts on v0.80 are void. Run the blocks in order. Only `OSF_TOKEN` is needed, for the deposits; never print it. No model is called and nothing is spent. Every block loads a file of local paths (`WT` the worktree, `BRANCH` its branch, `S` its `osf/v96/scripts`, `PY` a Python with numpy and scipy, `OSFD` the deposit script, `LOGS`), which isn't deposited:

```bash
export LOCK_ENV=/full/path/to/lock_env_96.sh
```

## 1. Last checks, one commit

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
test "$(git branch --show-current)" = "$BRANCH"
test -z "$(git status --porcelain)"
grep -q '^## Entry 0 ' osf/v96/DEVIATIONS.md
grep -q '^## Entry 1 ' osf/v96/DEVIATIONS.md
grep -q '^## Entry 2 ' osf/v96/DEVIATIONS.md
# none of the seven studies may have a published score yet
if git ls-remote --tags origin | grep -E 'v0\.(79|80|81|85|86|89|90)-(results|scor)'; then echo "STOP: a forecast study is scored already"; exit 1; fi
# the three drafts must still be the texts that the forecasts were written from
for x in 86 89 90; do for b in $(git for-each-ref --format='%(refname)' refs/tags/v0.$x-prereg-r1); do h=$(git show $b:osf/v$x/prereg/PRE_REGISTRATION_v0_$x.md | shasum -a 256 | cut -c1-64); grep -q "$h" osf/v96/prereg/PRE_REGISTRATION_v0_96.md || echo "NOTE: v0.$x was locked with another text; compare its tests and write an entry"; done; done
find osf/v96 -name __pycache__ -prune -exec rm -r {} +
$PY -B osf/v96/prereg/make_registration_v0_96.py
git diff --exit-code --stat
sed -i '' "s/^\*\*Draft r1 of December 25, 2026, before the lock\.\*\*/**Revision r1, locked on $(date -u +%Y-%m-%d) (UTC).**/" osf/v96/prereg/PRE_REGISTRATION_v0_96.md
grep -c 'locked on' osf/v96/prereg/PRE_REGISTRATION_v0_96.md
$PY -B $S/tests/test_v0_96.py 2>&1 | tail -1
$PY -B $S/lock_v0_96.py --manifest
$PY -B $S/lock_v0_96.py --check
git add osf/v96
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.96 pre-registration: how good are our own predictions"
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
git -c user.name=Claude -c user.email=noreply@anthropic.com tag -a v0.96-prereg-r1 -m "v0.96 pre-registration"
git fetch -q origin
git log --oneline origin/v1.37..v0.96-prereg-r1
if git log --format= --name-only origin/v1.37..v0.96-prereg-r1 | grep -v '^osf/v96/' | grep .; then echo "STOP: another study is in this push"; exit 1; fi
echo "only osf/v96"
)
```

**Expect:** commits of this study, then `only osf/v96`.

## 3. Push that branch and that tag only

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
git push origin "refs/heads/$BRANCH:refs/heads/v0.96" refs/tags/v0.96-prereg-r1
git ls-remote origin refs/heads/v0.96 refs/tags/v0.96-prereg-r1
)
```

**Expect:** two lines. Never use `--all`, `--mirror` or `--tags`.

## 4. OSF: the tagged files to `v96` on ec6wh

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
mkdir $LOGS/stage96
git archive v0.96-prereg-r1 osf/v96 | tar -x -C $LOGS/stage96
$PY $OSFD $LOGS/stage96/osf/v96 v96 --dry-run
)
```

**Expect:** only uploads. **STOP** if something is already in `v96`.

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY $OSFD $LOGS/stage96/osf/v96 v96 --sums $LOGS/v96.SHA256SUMS --receipt $LOGS/v96.osf_receipt.json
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
test -s $LOGS/v96.osf_receipt.json
$PY -B $S/lock_v0_96.py --anchor
$PY $OSFD $WT/osf/v96/anchor v96/anchor --sums $LOGS/v96a.SHA256SUMS --receipt $LOGS/v96a.osf_receipt.json
git add osf/v96/anchor
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.96: anchor"
git push origin "refs/heads/$BRANCH:refs/heads/v0.96"
echo "exit 0"
)
```

**Expect:** `anchor written for` and the commit, then `exit 0`. Only after block 4 ended with `exit 0`. **The study is locked here.**

## 6. Count the past, once, with four scorers

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY -B $S/score_v0_96.py --past
$PY -B $S/score2_v0_96.py --past
$PY -B $S/score3_v0_96.py --past
$PY -B $S/score4_v0_96.py --past
git add osf/v96/data
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.96: the past, counted"
git push origin "refs/heads/$BRANCH:refs/heads/v0.96"
$PY $OSFD $WT/osf/v96/data v96/data --sums $LOGS/v96d.SHA256SUMS --receipt $LOGS/v96d.osf_receipt.json
echo "exit 0"
)
```

**Expect:** the figures, `SAME` three times, `exit 0`. If it says `DIFFERENT`, the block ends before the commit: find the reason and write an entry before anything goes out. The first scorer writes its file once and refuses a second time; if the block stopped after it, run the other three scorers and the lines below them alone. Whatever came out is published.

## 7. Later

- **January 2027, when the corrections log is out:** write `data/corrections_january_v0_96.csv` (columns `id,outcome`, one line for each test whose label a public correction changed), run `score_v0_96.py --again`, commit and deposit. The label of block 6 stays.
- **When the seven studies are scored, or on May 31, 2027:** write `data/outcomes_next_v0_96.csv` (columns `study,test,label`, the names and labels of `forecasts_v0_96.csv`, tests that never ran, or ended with too few answers, left out), run `score_v0_96.py --next`, `score2_v0_96.py --next`, `score3_v0_96.py --next` and `score4_v0_96.py --next`, commit and deposit.
