# LOCK_NOW: v0.73, from the tests to the score

**Not to be run yet.** The independent review, the author's decisions and the separate test of the reader of answers are in `DEVIATIONS.md`, Entries 1 to 4. Nothing here runs without the author's yes. Then run the blocks in order, each in a shell that has `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `GOOGLE_API_KEY` (or `GEMINI_API_KEY`) and `OSF_TOKEN` loaded. Never print them. Every block starts by loading a file of local paths, which isn't deposited:

`. ./lock_env_73.sh`

Blocks 1 to 3 and the anchor of block 5 were rehearsed in a throwaway repository, and the coding and scoring of blocks 8 and 9 ran on made-up answers. The OSF calls, the model-list check and the collection need the network and were not run.

**Order:** after v0.68, v0.70, v0.71 and v0.72. Calls from December 23, 2026, 18:00:00 UTC, and none after February 27, 2027, 05:59:59 UTC.

## 1. Clean branch, one commit

The block runs in its own shell, so an error stops it and leaves yours open.

```bash
(
. ./lock_env_73.sh
set -e
git -C $REPO worktree add -q -b v0.73 $WT v0.66-prereg-r3
mkdir -p $WT/osf && cp -R $KIT $WT/osf/v73
cd $WT
find osf/v73 -name __pycache__ -prune -exec rm -r {} +
sed -i '' "s/^\*\*Revision r3, independently reviewed, written on 2026-12-23 (US Central)\.\*\*/**Revision r3, locked on $(date -u +%Y-%m-%d) (UTC).**/" osf/v73/prereg/PRE_REGISTRATION_v0_73.md
if grep -nE '\[(Before the lock|An independent review|Open)' osf/v73/prereg/PRE_REGISTRATION_v0_73.md osf/v73/DEVIATIONS.md; then echo "STOP: a bracket is open"; exit 1; fi
grep -c 'locked on' osf/v73/prereg/PRE_REGISTRATION_v0_73.md
$PY -B $S/build_registry_v0_73.py
$PY -B $S/tests/test_v0_73.py 2>&1 | tail -1
$PY -B $S/acquire_v0_73.py --dry-run | grep -E 'TOTAL|cost estimate|budget'
$PY -B $S/lock_v0_73.py --manifest && $PY -B $S/lock_v0_73.py --check
grep -cE 'names_read|sec_figures' osf/v73/prereg/LOCK_MANIFEST_v0_73.sha256
git add osf/v73
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.73 pre-registration: the money behind the brand" -m "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Ad7pHSyaBLf3CgvJofSwbL"
git log --oneline v0.66-prereg-r3..HEAD
git status --short
)
```

**Expect:** `1`; `registry comes out the same`; `OK`; 480 calls, `OK`; the manifest count and `manifest up to date`; `2` (the files of names read by eye and of figures are in the manifest); exactly one commit; a clean tree. The branch starts at v0.66's lock commit because the collector is generated from it.

**STOP** if a test fails. The block stops by itself if a bracket is still open.

## 2. Tag

```bash
. ./lock_env_73.sh
cd $WT && git -c user.name=Claude -c user.email=noreply@anthropic.com tag -a v0.73-prereg-r1 -m "v0.73 pre-registration, text r3" && git show -s --format='%h %D' 'v0.73-prereg-r1^{commit}'
```

## 3. Push that branch and that tag only

```bash
. ./lock_env_73.sh
cd $WT && git push origin refs/heads/v0.73 refs/tags/v0.73-prereg-r1 && git ls-remote origin refs/heads/v0.73 refs/tags/v0.73-prereg-r1
```

**Expect:** two lines. Never use `--all`, `--mirror` or `--tags`.

## 4. OSF: `osf/v73` to `v73` on ec6wh

```bash
. ./lock_env_73.sh
$PY $OSFD $WT/osf/v73 v73 --dry-run
```

**Expect:** only uploads, none different, exit 0. **STOP** on exit 3: something else is already in `v73`.

```bash
. ./lock_env_73.sh
$PY $OSFD $WT/osf/v73 v73 --sums $LOGS/v73.SHA256SUMS --receipt $LOGS/v73.osf_receipt.json; echo "exit $?"
```

**Expect:** `exit 0`. On exit 1, run the same block once more.

## 5. Anchor file, then its deposit

```bash
. ./lock_env_73.sh
cd $WT && $PY -B $S/lock_v0_73.py --anchor && cat osf/v73/anchor/osf_anchor_v0_73.json
$PY $OSFD $WT/osf/v73/anchor v73/anchor --sums $LOGS/v73a.SHA256SUMS --receipt $LOGS/v73a.osf_receipt.json; echo "exit $?"
git add osf/v73/anchor && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.73: anchor" && git push origin refs/heads/v0.73
```

Only after block 4 ended with exit 0. **The study is locked here.**

## 6. Are the models still served? (free; run it on the day of block 7)

```bash
. ./lock_env_73.sh
cd $WT && $PY -B $S/check_models_v0_73.py --write
```

**Expect:** three times `True` and `OK: the study can start`. **STOP** if it says so, and never swap in another model.

## 7. Collect (about 1 to 2 hours; expected $7, pause at $18, stop at $22)

```bash
. ./lock_env_73.sh
cd $WT && nohup caffeinate -i $PY -B $S/acquire_v0_73.py --collect >> $LOGS/collect73.log 2>&1 &
```

**Expect** at the end of the log: `result: done`. Then run the same block once more: it sends only what failed and ends at once if nothing did. `result: pause` means $18 was reached; go on only with the author's word, adding `--approve-past-pause "<who, when>"`. `result: stop` means the $22 limit, the time limit or five wrong served IDs; read the last lines of the log. Only $4 lies between the pause and the stop, so an approval buys very little. Don't read answers.

**Served models.** Five wrong served IDs in a row stop GPT-6 Astra and Gemini 4 Carbon. Claude's batches have no such check, and a wrong answer isn't sent again. After the first Claude batch is in the log, and at the end, run:

```bash
. ./lock_env_73.sh
cd $WT && $PY -B $S/score_v0_73.py --served
```

**Expect** lines that end in `as asked` with status `ok`, three models in all. A line with `ANOTHER MODEL` is a wrong one; `no answer` is a failed call, which the second run of block 7 sends again. If Claude is served by another model, stop the collection and write a DEVIATIONS entry.

## 8. Check and commit the raw file, then code and commit the codes

```bash
. ./lock_env_73.sh
cd $WT && grep -ciE '(^|[^a-z])sk-[a-z0-9*_-]{6}|AIza[a-z0-9_-]{6}|api[ _-]?key' osf/v73/data/v73_raw.jsonl
```

**Expect:** `0`. The raw file keeps the vendors' error texts and will be public. **STOP** if it isn't 0.

```bash
. ./lock_env_73.sh
cd $WT && git add osf/v73/data && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.73: acquisition" && git -c user.name=Claude -c user.email=noreply@anthropic.com tag -a v0.73-acquisition-locked -m "v0.73 answers" && git push origin refs/heads/v0.73 refs/tags/v0.73-acquisition-locked
$PY -B $S/score_v0_73.py --code
git add osf/v73/data/v73_coded.csv && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.73: codes, before scoring" && git push origin refs/heads/v0.73
```

**Expect:** close to 480 answers coded, 0 left out. **STOP** if more than 5 hold no brand of the registry: a layout may be misread. Look at the column `lines` of those rows only, and write a DEVIATIONS entry before any fix.

## 9. Score (once)

```bash
. ./lock_env_73.sh
cd $WT && $PY -B $S/score_v0_73.py --run
```

**Expect:** two lines, one per test, each with its figure and interval. The table for readers is `data/table_v0_73.md`; the rest is in `data/v73_verdicts.json` and `data/table_v0_73.csv`. The CSV holds AI intensity, which never goes to a client.

```bash
. ./lock_env_73.sh
cd $WT && git add osf/v73/data && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.73: result" && git push origin refs/heads/v0.73
$PY $OSFD $WT/osf/v73/data v73/data --dry-run
```

**Expect:** new files only, except `v73_availability.json` if it was deposited before. Then:

```bash
. ./lock_env_73.sh
$PY $OSFD $WT/osf/v73/data v73/data --allow-new-versions --sums $LOGS/v73d.SHA256SUMS --receipt $LOGS/v73d.osf_receipt.json; echo "exit $?"
```

**Expect:** `exit 0`.

## 10. The next year's sales (once, December 1, 2027)

Save the SEC's frames into one folder, with their hashes in `DEVIATIONS.md`. The address is `https://data.sec.gov/api/xbrl/frames/us-gaap/<tag>/USD/<period>.json`, for the tags `Revenues`, `RevenueFromContractWithCustomerIncludingAssessedTax`, `RevenueFromContractWithCustomerExcludingAssessedTax` and `RevenuesNetOfInterestExpense`, and the periods CY2026Q1, CY2026Q2, CY2026Q3, CY2027Q1, CY2027Q2 and CY2027Q3. Name each file `<tag>_<period>.json`. Stay under ten requests a second. Then run the block. If a company's name at the SEC has changed, the first run writes `data/later_names_v0_73.csv` and stops: fill the column `keep` with `yes` (the same company, renamed) or `no` (bought or merged into one with other brands), and run the block again.

```bash
. ./lock_env_73.sh
cd $WT && $PY -B $S/score_v0_73.py --forward "$SEC_2027"
git add osf/v73/data/v73_forward.json $(ls osf/v73/data/later_names_v0_73.csv 2>/dev/null) osf/v73/DEVIATIONS.md && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "v0.73: the next year's sales" && git push origin refs/heads/v0.73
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
