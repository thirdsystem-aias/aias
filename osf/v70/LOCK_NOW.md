# LOCK_NOW: v0.70, from the tests to the score

The independent review is done and its changes are in (Entry 1 of `$KIT/DEVIATIONS.md`). Run the blocks in order, each in a shell that has `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `GOOGLE_API_KEY` (or `GEMINI_API_KEY`) and `OSF_TOKEN` loaded. Never print them. Every block starts by loading a file of local paths, which isn't deposited:

`. ./lock_env_70.sh`

Blocks 1 to 3 and the anchor of block 5 were rehearsed in a throwaway repository, and the coding and scoring of blocks 8 and 9 ran on made-up answers. The OSF calls, the model-list check and the collection need the network and were not run.

**Order:** after v0.68, whose models retire in January, and v0.69. Every call before January 25, 2027, 05:59:59 UTC.

## 1. Clean branch, one commit

The block runs in its own shell, so an error stops it and leaves yours open.

```bash
(
. ./lock_env_70.sh
set -e
git -C $REPO worktree add -q -b v0.70 $WT v0.66-prereg-r3
mkdir -p $WT/osf && cp -R $KIT $WT/osf/v70
cd $WT
find osf/v70 -name __pycache__ -prune -exec rm -r {} +
sed -i '' "s/^\*\*Revision r1, ready to lock, written on 2026-12-23 (US Central)\.\*\*/**Revision r1, locked on $(date -u +%Y-%m-%d) (UTC).**/" osf/v70/prereg/PRE_REGISTRATION_v0_70.md
$PY -B $S/tests/test_v0_70.py 2>&1 | tail -1
$PY -B $S/acquire_v0_70.py --dry-run | grep -E 'TOTAL|cost estimate|budget'
$PY -B $S/lock_v0_70.py --manifest && $PY -B $S/lock_v0_70.py --check
git add osf/v70
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.70 pre-registration r1: the bench" -m "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Ad7pHSyaBLf3CgvJofSwbL"
git log --oneline v0.66-prereg-r3..HEAD
git status --short
)
```

**Expect:** `OK`; 405 calls, `OK`; the manifest count and `manifest up to date`; exactly one commit; a clean tree. The branch starts at v0.66's lock commit because the collector is generated from it.

**STOP** if a test fails. Stop too if the manifest differs.

## 2. Tag

```bash
. ./lock_env_70.sh
cd $WT && git -c user.name=Claude -c user.email=noreply@anthropic.com tag -a v0.70-prereg-r1 -m "v0.70 pre-registration r1" && git show -s --format='%h %D' 'v0.70-prereg-r1^{commit}'
```

## 3. Push that branch and that tag only

```bash
. ./lock_env_70.sh
cd $WT && git push origin refs/heads/v0.70 refs/tags/v0.70-prereg-r1 && git ls-remote origin refs/heads/v0.70 refs/tags/v0.70-prereg-r1
```

**Expect:** two lines. Never use `--all`, `--mirror` or `--tags`.

## 4. OSF: `osf/v70` to `v70` on ec6wh

```bash
. ./lock_env_70.sh
$PY $OSFD $WT/osf/v70 v70 --dry-run
```

**Expect:** only uploads, none different, exit 0. **STOP** on exit 3: something else is already in `v70`.

```bash
. ./lock_env_70.sh
$PY $OSFD $WT/osf/v70 v70 --sums $LOGS/v70.SHA256SUMS --receipt $LOGS/v70.osf_receipt.json; echo "exit $?"
```

**Expect:** `exit 0`. On exit 1, run the same block once more.

## 5. Anchor file, then its deposit

```bash
. ./lock_env_70.sh
cd $WT && $PY -B $S/lock_v0_70.py --anchor && cat osf/v70/anchor/osf_anchor_v0_70.json
$PY $OSFD $WT/osf/v70/anchor v70/anchor --sums $LOGS/v70a.SHA256SUMS --receipt $LOGS/v70a.osf_receipt.json; echo "exit $?"
git add osf/v70/anchor && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.70: anchor" && git push origin refs/heads/v0.70
```

Only after block 4 ended with exit 0. **The study is locked here.**

## 6. Are the models still served? (free; run it on the day of block 7)

```bash
. ./lock_env_70.sh
cd $WT && $PY -B $S/check_models_v0_70.py --write
```

**Expect:** three times `True` and `OK: the study can start`. **STOP** if it says so, and never swap in another model.

## 7. Collect (about 1 to 3 hours; expected $11, pause at $28, stop at $30)

```bash
. ./lock_env_70.sh
cd $WT && nohup caffeinate -i $PY -B $S/acquire_v0_70.py --collect >> $LOGS/collect70.log 2>&1 &
```

**Expect** at the end of the log: `result: done`. Then run the same block once more: it sends only what failed and ends at once if nothing did. `result: pause` means $28 was reached; go on only with the author's word, adding `--approve-past-pause "<who, when>"`. `result: stop` means the $30 limit, the time limit or five wrong served IDs; read the last lines of the log. Only $2 lies between the pause and the stop, so an approval buys very little. Don't read answers.

**Served models.** Five wrong served IDs in a row stop GPT-6 Astra and Gemini 4 Carbon. Claude's batches have no such check, and a wrong answer isn't sent again. After the first Claude batch is in the log, and at the end, run:

```bash
. ./lock_env_70.sh
cd $WT && $PY -B $S/score_v0_70.py --served
```

**Expect** three lines, each model served by itself or a dated snapshot, `ok`. If Claude is served by another model, stop the collection and write a DEVIATIONS entry.

## 8. Check and commit the raw file, then code and commit the codes

```bash
. ./lock_env_70.sh
cd $WT && grep -ciE '(^|[^a-z])sk-[a-z0-9*_-]{6}|AIza[a-z0-9_-]{6}|api[ _-]?key' osf/v70/data/v70_raw.jsonl
```

**Expect:** `0`. The raw file keeps the vendors' error texts and will be public. **STOP** if it isn't 0.

```bash
. ./lock_env_70.sh
cd $WT && git add osf/v70/data && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.70: acquisition" && git -c user.name=Claude -c user.email=noreply@anthropic.com tag -a v0.70-acquisition-locked -m "v0.70 answers" && git push origin refs/heads/v0.70 refs/tags/v0.70-acquisition-locked
$PY -B $S/score_v0_70.py --code
git add osf/v70/data/v70_coded.csv osf/v70/data/v70_answers.csv && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.70: codes, before scoring" && git push origin refs/heads/v0.70
```

**Expect:** close to 405 answers coded, 0 left out, and 0 lists without any brand of the registry. **STOP** if that last number isn't 0: the coder met a layout it can't read. Fix it only through a written entry in `DEVIATIONS.md`, before scoring.

## 9. Score (once)

```bash
. ./lock_env_70.sh
cd $WT && $PY -B $S/score_v0_70.py --run
```

**Expect:** three lines, one per hypothesis, each with a warning if a check on filler failed. Any result says "among the first fifty", never "next in line". The table for managers is `data/bench_v0_70.md`; the rest is in `data/v70_verdicts.json` and `data/bench_v0_70.csv`.

```bash
. ./lock_env_70.sh
cd $WT && git add osf/v70/data && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.70: result" && git push origin refs/heads/v0.70
$PY $OSFD $WT/osf/v70/data v70/data --dry-run
```

**Expect:** new files only, except `v70_availability.json` if it was deposited before. Then:

```bash
. ./lock_env_70.sh
$PY $OSFD $WT/osf/v70/data v70/data --allow-new-versions --sums $LOGS/v70d.SHA256SUMS --receipt $LOGS/v70d.osf_receipt.json; echo "exit $?"
```

**Expect:** `exit 0`.

**No early use.** No table, row or figure of this study is shown to a client, used in a paid diagnostic or quoted in a sales text before the study's paper and full table are public.

## Stop conditions

| What you see | Do |
|---|---|
| `REFUSED: tag ... is not on origin` or `a locked file differs` | Stop. A step was skipped or a locked file changed. Never edit the manifest |
| `REFUSED: another paid collection is running` | Wait for it to end |
| `REFUSED: the window closed` | The study is NOT RUN. Record it |
| An error in the coder or the scorer after the lock | Stop. Fix it only through a written entry in `DEVIATIONS.md` |
