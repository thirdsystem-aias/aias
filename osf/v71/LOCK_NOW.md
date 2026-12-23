# LOCK_NOW: v0.71, from the tests to the score

**Not to be run yet.** Two independent reviews, a check of the second one's changes and a separate test of the reader of answers are done (`DEVIATIONS.md`, Entries 1 to 4). The author's decisions of December 23, 2026 are written in: banking as a subject, both tests that make a pass harder, the added text on the makers of the models, and the sentence that Samsung Electronics had no role. Nothing here runs without the author's yes. Then run the blocks in order, each in a shell that has `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `GOOGLE_API_KEY` (or `GEMINI_API_KEY`) and `OSF_TOKEN` loaded. Never print them. Every block starts by loading a file of local paths, which isn't deposited. It also names the folder of the frozen FDIC files (`AIAS_SOD_DIR`):

`. ./lock_env_71.sh`

Blocks 1 to 3 and the anchor of block 5 were rehearsed in a throwaway repository, and the coding and scoring of blocks 8 and 9 ran on made-up answers. The OSF calls, the model-list check and the collection need the network and were not run.

**Order:** after v0.68 and v0.70. Calls from December 23, 2026, 18:00:00 UTC, and none after February 27, 2027, 05:59:59 UTC.

## 1. Clean branch, one commit

The block runs in its own shell, so an error stops it and leaves yours open.

```bash
(
. ./lock_env_71.sh
set -e
git -C $REPO worktree add -q -b v0.71 $WT v0.66-prereg-r3
mkdir -p $WT/osf && cp -R $KIT $WT/osf/v71
cd $WT
find osf/v71 -name __pycache__ -prune -exec rm -r {} +
sed -i '' "s/^\*\*Revision r4, independently reviewed twice and checked once more, written on 2026-12-23 (US Central)\.\*\*/**Revision r4, locked on $(date -u +%Y-%m-%d) (UTC).**/" osf/v71/prereg/PRE_REGISTRATION_v0_71.md
if grep -nE '\[(Before the lock|An independent review|Open)' osf/v71/prereg/PRE_REGISTRATION_v0_71.md osf/v71/DEVIATIONS.md; then echo "STOP: a bracket is open"; exit 1; fi
grep -c 'locked on' osf/v71/prereg/PRE_REGISTRATION_v0_71.md
$PY -B $S/build_registry_v0_71.py
$PY -B $S/tests/test_v0_71.py 2>&1 | tail -1
$PY -B $S/acquire_v0_71.py --dry-run | grep -E 'TOTAL|cost estimate|budget'
$PY -B $S/lock_v0_71.py --manifest && $PY -B $S/lock_v0_71.py --check
grep -cE 'fdic_head_offices|census_points' osf/v71/prereg/LOCK_MANIFEST_v0_71.sha256
git add osf/v71
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.71 pre-registration: right bank, right town" -m "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Ad7pHSyaBLf3CgvJofSwbL"
git log --oneline v0.66-prereg-r3..HEAD
git status --short
)
```

**Expect:** `1`; `registry comes out the same`; `OK`; 1,296 calls, `OK`; the manifest count and `manifest up to date`; `2` (the head-office and city-point files are in the manifest); exactly one commit; a clean tree. The branch starts at v0.66's lock commit because the collector is generated from it.

**STOP** if a test fails. The block stops by itself if a bracket is still open.

## 2. Tag

```bash
. ./lock_env_71.sh
cd $WT && git -c user.name=Claude -c user.email=noreply@anthropic.com tag -a v0.71-prereg-r1 -m "v0.71 pre-registration, text r4" && git show -s --format='%h %D' 'v0.71-prereg-r1^{commit}'
```

## 3. Push that branch and that tag only

```bash
. ./lock_env_71.sh
cd $WT && git push origin refs/heads/v0.71 refs/tags/v0.71-prereg-r1 && git ls-remote origin refs/heads/v0.71 refs/tags/v0.71-prereg-r1
```

**Expect:** two lines. Never use `--all`, `--mirror` or `--tags`.

## 4. OSF: `osf/v71` to `v71` on ec6wh

```bash
. ./lock_env_71.sh
$PY $OSFD $WT/osf/v71 v71 --dry-run
```

**Expect:** only uploads, none different, exit 0. **STOP** on exit 3: something else is already in `v71`.

```bash
. ./lock_env_71.sh
$PY $OSFD $WT/osf/v71 v71 --sums $LOGS/v71.SHA256SUMS --receipt $LOGS/v71.osf_receipt.json; echo "exit $?"
```

**Expect:** `exit 0`. On exit 1, run the same block once more.

## 5. Anchor file, then its deposit

```bash
. ./lock_env_71.sh
cd $WT && $PY -B $S/lock_v0_71.py --anchor && cat osf/v71/anchor/osf_anchor_v0_71.json
$PY $OSFD $WT/osf/v71/anchor v71/anchor --sums $LOGS/v71a.SHA256SUMS --receipt $LOGS/v71a.osf_receipt.json; echo "exit $?"
git add osf/v71/anchor && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.71: anchor" && git push origin refs/heads/v0.71
```

Only after block 4 ended with exit 0. **The study is locked here.**

## 6. Are the models still served? (free; run it on the day of block 7)

```bash
. ./lock_env_71.sh
cd $WT && $PY -B $S/check_models_v0_71.py --write
```

**Expect:** three times `True` and `OK: the study can start`. **STOP** if it says so, and never swap in another model.

## 7. Collect (about 2 to 5 hours; expected $15, pause at $38, stop at $42)

```bash
. ./lock_env_71.sh
cd $WT && nohup caffeinate -i $PY -B $S/acquire_v0_71.py --collect >> $LOGS/collect71.log 2>&1 &
```

**Expect** at the end of the log: `result: done`. Then run the same block once more: it sends only what failed and ends at once if nothing did. `result: pause` means $38 was reached; go on only with the author's word, adding `--approve-past-pause "<who, when>"`. `result: stop` means the $42 limit, the time limit or five wrong served IDs; read the last lines of the log. Only $4 lies between the pause and the stop, so an approval buys very little. Don't read answers.

**Served models.** Five wrong served IDs in a row stop GPT-6 Astra and Gemini 4 Carbon. Claude's batches have no such check, and a wrong answer isn't sent again. After the first Claude batch is in the log, and at the end, run:

```bash
. ./lock_env_71.sh
cd $WT && $PY -B $S/score_v0_71.py --served
```

**Expect** lines that end in `as asked` with status `ok`, three models in all. A line with `ANOTHER MODEL` is a wrong one; `no answer` is a failed call, which the second run of block 7 sends again. If Claude is served by another model, stop the collection and write a DEVIATIONS entry.

## 8. Check and commit the raw file, then code and commit the codes

```bash
. ./lock_env_71.sh
cd $WT && grep -ciE '(^|[^a-z])sk-[a-z0-9*_-]{6}|AIza[a-z0-9_-]{6}|api[ _-]?key' osf/v71/data/v71_raw.jsonl
```

**Expect:** `0`. The raw file keeps the vendors' error texts and will be public. **STOP** if it isn't 0.

```bash
. ./lock_env_71.sh
cd $WT && git add osf/v71/data && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.71: acquisition" && git -c user.name=Claude -c user.email=noreply@anthropic.com tag -a v0.71-acquisition-locked -m "v0.71 answers" && git push origin refs/heads/v0.71 refs/tags/v0.71-acquisition-locked
$PY -B $S/score_v0_71.py --code
git add osf/v71/data/v71_coded.csv && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.71: codes, before scoring" && git push origin refs/heads/v0.71
```

**Expect:** close to 1,296 answers coded, 0 left out.

## 9. Score (once)

```bash
. ./lock_env_71.sh
cd $WT && $PY -B $S/score_v0_71.py --run
```

**Expect:** three lines, one per test, each with its figure and interval, and the share of names with no office in the area. The table for readers is `data/right_town_v0_71.md`; the rest is in `data/v71_verdicts.json` and `data/right_town_v0_71.csv`. `H_Local` is always told with its three companions: outside the heartland, the farther city and equal rivals. "No figure, too few banks" beside one of them means that fewer than eight banks could be compared; the text says that and gives the number. If the line says "in the heartland only", "home region not ruled out" or "competition from home banks not ruled out", the text says so too.

```bash
. ./lock_env_71.sh
cd $WT && git add osf/v71/data && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.71: result" && git push origin refs/heads/v0.71
$PY $OSFD $WT/osf/v71/data v71/data --dry-run
```

**Expect:** new files only, except `v71_availability.json` if it was deposited before. Then:

```bash
. ./lock_env_71.sh
$PY $OSFD $WT/osf/v71/data v71/data --allow-new-versions --sums $LOGS/v71d.SHA256SUMS --receipt $LOGS/v71d.osf_receipt.json; echo "exit $?"
```

**Expect:** `exit 0`.

## 10. Next year's deposits (once, about September 2027)

The FDIC publishes June 30, 2027. Save the office file and an office-to-county file as they are (columns `ID` and `STCNTYBR`), with their SHA-256 in `DEVIATIONS.md`. Then:

```bash
. ./lock_env_71.sh
cd $WT && $PY -B $S/score_v0_71.py --forward "$SOD_2027" "$COUNTY_2027"
git add osf/v71/data/v71_forward.json osf/v71/DEVIATIONS.md && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.71: next year's deposits" && git push origin refs/heads/v0.71
```

**Expect:** one verdict. It isn't computed on any other date.

**No early use.** No table, row or figure of this study is shown to a client, used in a paid diagnostic or quoted in a sales text before the study's paper and full table are public.

## Stop conditions

| What you see | Do |
|---|---|
| `REFUSED: tag ... is not on origin` or `a locked file differs` | Stop. A step was skipped or a locked file changed. Never edit the manifest |
| `REFUSED: another paid collection is running` | Wait for it to end |
| `REFUSED: the window closed` | The study is NOT RUN. Record it |
| An error in the coder or the scorer after the lock | Stop. Fix it only through a written entry in `DEVIATIONS.md` |
