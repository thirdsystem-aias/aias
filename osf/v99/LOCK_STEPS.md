# LOCK_STEPS: v0.99, from the lock to the score

**Not to be run yet.** Open: v0.80's score on origin, and the author's yes to the lock. The separate review is in `DEVIATIONS.md`, Entry 1. The paid study itself was approved on December 25, 2026, with $40 as the limit. Run the blocks in order, each in a shell that has `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `GOOGLE_API_KEY` (or `GEMINI_API_KEY`) and `OSF_TOKEN` loaded. Never print them. Every block starts by loading a file of local paths (`WT` the worktree, `BRANCH` its branch, `S` its `osf/v99/scripts`, `PY`, `OSFD` the deposit script, `LOGS`), which isn't deposited:

```bash
export LOCK_ENV=/full/path/to/lock_env_99.sh
```

**Hard stop: $40, repeats included**, pause at $34, both locked in `config_v0_99.py`. **Only one paid collection at a time**: the collector refuses to start beside another. Look at Google's spending limit first: this study needs about $18 there, $28 if answers run long.

| When (US Central) | What | How long |
|---|---|---|
| Once v0.80 is scored and public | Block 0 | 5 minutes |
| A day from December 27, 2026 to February 25, 2027, with no other paid collection | Blocks 1 to 5 | 20 minutes |
| The same day or later | Blocks 6 and 7 | two to four hours of calls, by a guess |
| Within 72 hours of the first call | Block 7 again if something failed, then blocks 8 to 10 | 15 minutes |

## 0. What waits for v0.80 (free, no choice left)

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
git fetch origin v0.80
$PY -B $S/inputs_v0_99.py --from FETCH_HEAD
$PY -B $S/build_v0_99.py --write
$PY -B $S/cost_estimate_v0_99.py --write
$PY -B osf/v99/design/fill_registration_v0_99.py --write
git diff --stat
)
```

**Expect:** `8 categories` (or `6`), `192 brands` (or `144`); `comes out the same`; the cost; the changed files. **STOP** if it says that v0.80 has to be scored first, or that fewer than six categories are usable. Read the cost: if the main sets and the bare searches together are expected to cost more than $34, the pause will come before they're done, so ask the author first whether to go on to $40. Don't look at which brands v0.80 names most while reading the lists: they're in the order of the alphabet for that reason.

## 1. Last checks, one commit

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
test "$(git branch --show-current)" = "$BRANCH"
test -f osf/v99/prereg/size_v0_99.json || { echo "STOP: block 0 first"; exit 1; }
grep -q 'Not done yet' osf/v99/DEVIATIONS.md && { echo "STOP: no separate review on file"; exit 1; }
grep -q 'Open until v0.80' osf/v99/prereg/PRE_REGISTRATION_v0_99.md && { echo "STOP: the registration isn't filled in"; exit 1; }
find osf/v99 -name __pycache__ -prune -exec rm -r {} +
sed -i '' "s/^\*\*Revision r\([0-9]\), draft of .*$/**Revision r\1, locked on $(date -u +%Y-%m-%d) (UTC).** No model has been asked anything for this study./" osf/v99/prereg/PRE_REGISTRATION_v0_99.md
grep -c 'locked on' osf/v99/prereg/PRE_REGISTRATION_v0_99.md
$PY -B $S/build_v0_99.py
$PY -B $S/tests/test_v0_99.py 2>&1 | tail -1
$PY -B $S/lock_v0_99.py --manifest
$PY -B $S/lock_v0_99.py --check
git add osf/v99
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.99 pre-registration: do our questions match what people type"
git status --short
)
```

**Expect:** `1`; `8 categories, 956 questions, 2868 calls; comes out the same` (with six: `756` and `2268`); `OK`; the manifest count; `manifest up to date`; a clean tree. Read the vendors' price pages on the day. If a price went up, stop and write an entry first.

## 2. Tag

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
git -c user.name=Claude -c user.email=noreply@anthropic.com tag -a v0.99-prereg-r1 -m "v0.99 pre-registration"
git show -s --format='%h %D' 'v0.99-prereg-r1^{commit}'
git log --oneline origin/v0.85..v0.99-prereg-r1
)
```

**Expect:** one line with the tag, then only commits of this study. **STOP** if another study's draft is among them: a push would publish it.

## 3. Push that branch and that tag only

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
git push origin refs/heads/${BRANCH}:refs/heads/v0.99 refs/tags/v0.99-prereg-r1
git ls-remote origin refs/heads/v0.99 refs/tags/v0.99-prereg-r1
)
```

**Expect:** two lines. Never use `--all`, `--mirror` or `--tags`.

## 4. OSF: the tagged files of `osf/v99` to `v99` on ec6wh

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
mkdir $LOGS/stage99
git archive v0.99-prereg-r1 osf/v99 | tar -x -C $LOGS/stage99
$PY $OSFD $LOGS/stage99/osf/v99 v99 --dry-run
)
```

**Expect:** only uploads, none different. **STOP** if something is already in `v99`.

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
$PY $OSFD $LOGS/stage99/osf/v99 v99 --sums $LOGS/v99.SHA256SUMS --receipt $LOGS/v99.osf_receipt.json
echo "exit 0"
)
```

**Expect:** `exit 0`.

## 5. Anchor file, then its deposit

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY -B $S/lock_v0_99.py --anchor
$PY -B $S/lock_v0_99.py --verify-anchor
$PY $OSFD $WT/osf/v99/anchor v99/anchor --sums $LOGS/v99a.SHA256SUMS --receipt $LOGS/v99a.osf_receipt.json
git add osf/v99/anchor
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.99: anchor"
git push origin refs/heads/${BRANCH}:refs/heads/v0.99
echo "exit 0"
)
```

**Expect:** `anchor written for` and the commit, `anchor verified`, `exit 0`. Only after block 4 ended with `exit 0`. **The study is locked here.**

## 6. Are the models still served? (free)

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY -B $S/check_models_v0_99.py --write
$PY -B $S/acquire_v0_99.py --dry-run | tail -8
)
```

**Expect:** `OK: the study can start`, then the pause at $34, the hard stop at $40 and `nothing sent`. **STOP** if a model isn't served, and never swap in another.

## 7. The questions (2,868 calls, about $32)

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY -B $S/lock_v0_99.py --verify-anchor
nohup caffeinate -i $PY -B $S/acquire_v0_99.py --collect >> $LOGS/collect99.log 2>&1 &
)
```

**Expect** at the end of the log: `result: done`. If the log says that the further searches aren't asked, that is the rule on money (registration, §2.5). Then run the same block once more: it sends only what failed. Don't read answers. `result: pause` means $34 was reached. The main sets of the first six categories come first, so by then the main test can normally be scored. Go on only with the author's word, adding `--approve-past-pause "WHO, WHEN"` after `--collect`. `result: stop` means the $40, the time limit or five wrong models in a row. **Nothing may raise the $40.**

## 8. Commit the answers

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY -B $S/score_v0_99.py --served
if grep -qiE '(^|[^a-z])sk-[a-z0-9*_-]{6}|AIza[a-z0-9_-]{6}|api[ _-]?key' osf/v99/data/v99_raw.jsonl; then echo "STOP: the file may hold a key"; exit 1; fi
cp osf/v99/data/v99_raw.jsonl $LOGS/v99_raw_backup.jsonl
git add osf/v99/data
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.99: answers"
git -c user.name=Claude -c user.email=noreply@anthropic.com tag -a v0.99-acquisition-locked -m "v0.99 answers"
git push origin refs/heads/${BRANCH}:refs/heads/v0.99 refs/tags/v0.99-acquisition-locked
)
```

**Expect** lines that end in `as asked` with status `ok`. If one says `ANOTHER MODEL`, stop and write an entry.

## 9. Lines without a known spelling, before the score

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY -B $S/score_v0_99.py --others
)
```

**Expect** a list of names by category, in the order of the alphabet, without counts. Give this list and `prereg/spellings_v0_99.csv` to a NEW session of an AI that has written no part of this study and sees no answers. It writes `osf/v99/data/joins_v0_99.csv` (columns `category,spelling,brand`):

- another spelling of a known brand: the brand exactly as in `spellings_v0_99.csv`;
- two or more spellings or product lines of one new brand: one row each, all with the same short name in `brand`, and one row for the short name itself;
- a line that is no brand at all: `brand` empty.

Another brand stays another brand, and names that stand alone need no row. Say in `DEVIATIONS.md` how many rows there are, and commit both files before block 10. Run `--others` again: the joined names are gone from the list.

## 10. Score (once), commit, deposit

```bash
(
set -eo pipefail
. "${LOCK_ENV:?set LOCK_ENV to the full path of the paths file first}"
cd $WT
$PY -B $S/score_v0_99.py --run
$PY -B osf/v99/checks/second_scorer_v0_99.py osf/v99 --compare | tee $LOGS/second99.log
$PY -B osf/v99/checks/blind_scorer_v0_99.py osf/v99 | tee $LOGS/blind99.log
git add osf/v99/data
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.99: result"
git push origin refs/heads/${BRANCH}:refs/heads/v0.99
$PY $OSFD $WT/osf/v99/data v99/data --dry-run
$PY $OSFD $WT/osf/v99/data v99/data --sums $LOGS/v99d.SHA256SUMS --receipt $LOGS/v99d.osf_receipt.json
echo "exit 0"
)
```

**Expect** `LABELS AND FIGURES: THE SAME` twice, the second time after `BLIND SCORER:`, and `exit 0`. If it says `DIFFERENT`, the block ends before the commit: find the reason and write an entry before anything goes out. **No early use:** no figure of this study is shown to a client or quoted in a sales text before the paper and the full table are public.

**The texts** for each ending can be written after the lock. The sentences of the registration's §6 don't change.
