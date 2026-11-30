# RB-04 · Everything into ec6wh before it turns read-only (Fri 2027-02-19)

**What.** OSF project ec6wh (DOI 10.17605/OSF.IO/EC6WH) becomes read-only on Fri 2027-02-19; links keep working. Studies already there finish there (CLAUDE.md, Deposit convention rules 1–2). This step puts every remaining file into ec6wh and verifies it. The list is `runbooks/ec6wh_final_list.tsv` (one row per folder: id, branch, local folder, remote path, due date). Add a row when a new ec6wh output appears.

**When.** Each row on its due day (the wrappers in RB-01 and RB-02 already deposit arm A pull 2 and the Jan/Feb snapshots). **Sweep: Mon 2027-02-08 to Wed 02-10** (before t6 starts Feb 12). **Final verify: Thu 2027-02-18**. Nothing can be added on or after Feb 19.

**Items** (from the list): t5 / v0.45 (`v45`), v1.21, v1.22, arm A pull 1 + pull 2 + DEVIATIONS, v0.43 snapshots Dec/Jan/Feb, **v0.43 §2.6 amendments (and the Keepa amendment, if Pablo says go) — they must exist before the first Stage 2 pull on Mar 10, so Feb 18 is their real deadline**, AIAS 3.0, AIAS 4.0 (only if it ships by then; the Feb 19 slot goes to Registries + Zenodo), AIAS 6.0 Preview, #76 v0.46 re-check.

**Prerequisites.** `OSF_TOKEN` (env, `osf.full_write`). A worktree for each branch in the list (the dry run tells you the command for a missing one). Every file to deposit committed in git: only **tracked** files are deposited (drafts, caches and `_osf_stage_draft/` never are).

**The one command**
```
cd ~/aias/_worktrees/continuity-runbooks
runbooks/bin/ec6wh_final.sh --dry-run                    # offline: what exists, what is NOT YET, what is late
runbooks/bin/ec6wh_final.sh --go --verify                # read-only OSF check: per row, files that match / are missing
runbooks/bin/ec6wh_final.sh --go --only t5-v045,v121     # deposit those rows (GO per row)
```
It stages each folder's tracked files in `/tmp`, then calls `osf_deposit.py` (plan → upload missing → re-list until every file matches by SHA-256; never deletes; never overwrites without `--allow-new-versions`, which this wrapper never passes). If `_runner_tmp/osf_deposit/` is lost, the copy in `runbooks/vendor/` is used.

**Expected cost: $0** (OSF storage is free; CLAUDE.md "OSF upload" describes the tool, no fees anywhere in the records).

**Checks.** Row status ok / NOT YET / FAIL (missing after its due date, or anything missing from Feb 8); untracked files warned; OSF plan before every upload; SHA-256 verify after.

**When a check fails**
- **F1 · A folder is NOT YET / FAIL.** The study has not produced it. If it cannot be ready by Feb 18, it goes to Zenodo instead (RB-03, linked to the ec6wh DOI and the study's ec6wh pre-registration URL). Note it in the list as `zenodo`.
- **F2 · "files differ on OSF" (exit 3).** A file with the same name and other content is already there. Do not force. A changed file is a correction: a dated note beside it (needs a Claude run or Pablo's call), then deposit with a new name.
- **F3 · Upload or verify failed (exit 1, OSF 403/504).** Re-run the same command: matching files are skipped, the rest retried. If OSF is down on Feb 18, send what fails to Zenodo instead.
- **F4 · "another osf_deposit is running" (exit 4).** Wait for it; one OSF upload at a time.
- **F5 · Token refused.** See RB-03 F3.

**Outputs.** Receipts and SHA256SUMS per row in `~/aias/logs/continuity/` (`<id>_receipt.json`, `<id>.SHA256SUMS`). Keep the Feb 18 verify log: it is the record of what ec6wh holds.
