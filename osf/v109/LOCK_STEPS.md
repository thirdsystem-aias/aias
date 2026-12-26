# LOCK_STEPS: v1.09, from the lock to the result

**Not to be run without the author's yes to the one-page design.** Only the control session runs these blocks. Before block 1: the separate review is Entry 1 of `DEVIATIONS.md` with its second scorer in `review/score2_v1_09.py` (block 1 stops without both), and the public register of December 25, 2026 has a new version with a line for this study. Run the blocks in order. Only `OSF_TOKEN` is needed, for the deposits; never print it. No model is called and nothing is spent. Every block loads a file of local paths (`WT` the worktree, `BRANCH` its branch, `S` its `osf/v109/scripts`, `PY`, `OSFD` the deposit script, `LOGS`), which isn't deposited:

```bash
export LOCK_ENV=/full/path/to/lock_env_109.sh
```

**Rehearsed.** On December 26, 2026 every block below ran as written on a copy: a remote that is a folder, made-up answers at the paths of the real files, and a deposit program that deposits nothing. The scorer refused before the tag, without the anchor, after a change to a locked file, and a second time. The real deposits and the real remote need the network, so the rehearsal left them out. No block changed when this paragraph was added afterwards.

## 1. Last checks, one commit

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
test "$(git branch --show-current)" = $BRANCH
test -z "$(git status --porcelain)"
grep -q '^## Entry 1 ' osf/v109/DEVIATIONS.md
test -s osf/v109/review/score2_v1_09.py
find osf/v109 -name __pycache__ -prune -exec rm -r {} +
sed -i '' "s/^\*\*Draft r\([0-9]\) of .*, before the lock\.\*\*/**Revision r\1, locked on $(date -u +%Y-%m-%d) (UTC).**/" osf/v109/prereg/PRE_REGISTRATION_v1_09.template.md
grep -c 'locked on' osf/v109/prereg/PRE_REGISTRATION_v1_09.template.md
$PY -B $S/build_text_v1_09.py osf/v109/prereg/madeup/sentences_madeup_v1_09.md
grep -c 'locked on' osf/v109/prereg/PRE_REGISTRATION_v1_09.md
$PY -B $S/inputs_v1_09.py --check
mkdir -p $LOGS/test109
$PY -B $S/tests/test_v1_09.py $LOGS/test109 2>&1 | tail -1
$PY -B $S/lock_v1_09.py --manifest
$PY -B $S/lock_v1_09.py --check
git add osf/v109
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v1.09 pre-registration: the largest brands' part of AI's recommendations, a description"
git status --short
)
```

**Expect:** `1`; `written: PRE_REGISTRATION_v1_09.md` with its number of words; `1`; `inputs OK: 23 files`; `ALL 71 CHECKS PASSED`; the manifest count; `manifest up to date`; a clean tree. The tests take about two minutes.

## 2. Tag, and proof that a push carries this study alone

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
git -c user.name=Claude -c user.email=noreply@anthropic.com tag -a v1.09-prereg-r1 -m "v1.09 pre-registration"
git fetch -q origin
git log --oneline origin/v1.37..v1.09-prereg-r1
if git log --format= --name-only origin/v1.37..v1.09-prereg-r1 | grep -v '^osf/v109/' | grep .; then echo "STOP: another study is in this push"; exit 1; fi
echo "only osf/v109"
)
```

**Expect:** commits of this study, then `only osf/v109`.

## 3. Push that branch and that tag only

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
git push origin refs/heads/${BRANCH}:refs/heads/v1.09 refs/tags/v1.09-prereg-r1
git ls-remote origin refs/heads/v1.09 refs/tags/v1.09-prereg-r1
)
```

**Expect:** two lines. Never use `--all`, `--mirror` or `--tags`.

## 4. OSF: the tagged files to `v109` on ec6wh

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
mkdir $LOGS/stage109
git archive v1.09-prereg-r1 osf/v109 | tar -x -C $LOGS/stage109
$PY $OSFD $LOGS/stage109/osf/v109 v109 --dry-run
)
```

**Expect:** only uploads. **STOP** if something is already in `v109`.

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY $OSFD $LOGS/stage109/osf/v109 v109 --sums $LOGS/v109.SHA256SUMS --receipt $LOGS/v109.osf_receipt.json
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
test -s $LOGS/v109.osf_receipt.json
$PY -B $S/lock_v1_09.py --anchor
$PY $OSFD $WT/osf/v109/anchor v109/anchor --sums $LOGS/v109a.SHA256SUMS --receipt $LOGS/v109a.osf_receipt.json
git add osf/v109/anchor
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v1.09: anchor"
git push origin refs/heads/${BRANCH}:refs/heads/v1.09
echo "exit 0"
)
```

**Expect:** `anchor written for` and the commit, then `exit 0`. Only after block 4 ended with `exit 0`. **The study is locked here.**

## 6. Count, once, and the second scorer

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY -B $S/score_v1_09.py
$PY -B osf/v109/review/score2_v1_09.py
git add osf/v109/data
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v1.09: result"
git push origin refs/heads/${BRANCH}:refs/heads/v1.09
$PY $OSFD $WT/osf/v109/data v109/data --sums $LOGS/v109d.SHA256SUMS --receipt $LOGS/v109d.osf_receipt.json
echo "exit 0"
)
```

**Expect:** the sentences of section 6 with their figures, the second scorer's `SAME`, `exit 0`. A second `score_v1_09.py` answers `REFUSED: a result is on file`. If the second scorer says `DIFFERENT`, the block ends before the commit: find the reason and write an entry before anything goes out. Whatever came out is published. The first scorer takes about a minute and the second about one more, or a few on a busy machine.

## 7. The texts wait

The report, the paper and the page are written after the corrections package of about January 4, 2027 is public (registration, section 9). They cite the corrected versions of the earlier studies. If the repeat of v0.95 with recognition changes that study's sentence, the texts of this study carry the new sentence with a dated note.
