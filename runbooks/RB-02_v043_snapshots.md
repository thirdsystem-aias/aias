# RB-02 · v0.43 monthly snapshots and Stage 2 pulls (Google Trends via SerpAPI)

**What.** v0.43 (predictive validity, locked, tag `v0.43-prereg-r1`) stores one Google Trends pull of its 28 bundles on the first day of each month, and from March 10 takes the three Stage 2 outcome pulls. No AI model is called. Locked script: `osf/v43/scripts/acquire_trends_v0_43.py` on branch `v0.43`.

**When** (pre-registration §4.5)
- Snapshots: **Fri 2027-01-01, Mon 2027-02-01, Mon 2027-03-01** (and Thu 04-01, Sat 05-01). Run them in the morning; on Mar 1 run the snapshot before arm A pull 3.
- Stage 2 pulls: **Wed 2027-03-10, Thu 03-11, Fri 03-12** (each at least 24 h after the previous one; the script refuses earlier).

**Prerequisites.** Worktree `~/aias/_worktrees/v0.43` (exists). Env var `SERPAPI_KEY` (in `~/.zshrc`). `OSF_TOKEN` for the Jan and Feb deposits. Before Mar 10: the §2.6 component amendments deposited (see RB-04, deadline Feb 18).

**The one command**
```
cd ~/aias/_worktrees/continuity-runbooks
runbooks/bin/v043_snapshot.sh snapshot --dry-run   # then
runbooks/bin/v043_snapshot.sh snapshot --go
runbooks/bin/v043_snapshot.sh stage2 --n 1 --go    # Mar 10; --n 2 on Mar 11; --n 3 on Mar 12
```
`--go` checks again, asks for GO, runs the locked script, commits and pushes `osf/v43/data/trends_raw/`, and before Feb 19 deposits the new folder to ec6wh `v43/data/trends_raw/<folder>` (after a second GO).

**Expected cost: $0.** Source: `osf/v43/prereg/PRE_REGISTRATION_v0_43.md` §4.7 (no model calls; 28 requests per snapshot, 84 for Stage 2; each month within SerpAPI's free plan of 250 searches). March uses 28 + 84 = 112.

**Checks.** Tag and anchor present; locked scripts unchanged; offline tests on mock data; date rule (the 1st; Stage 2 not before Mar 10; previous Stage 2 pull present); no paid collection running; key set. The dry run also rehearses the whole pull on simulated data in a temp copy (28 files expected).

**When a check fails**
- **F1 · REFUSED (exit 2).** Tag or anchor missing: `git -C ~/aias/_worktrees/v0.43 fetch --tags`; key missing: open a new Terminal (loads `~/.zshrc`). Stage 2 too early or < 24 h: wait.
- **F2 · FAILED mid-way (exit 3).** A request failed three times. The stored files stay. Re-run the same command later that day; if it still fails, note the date and missing bundles for a DEVIATIONS entry (next Claude run).
- **F3 · Missed the 1st.** The pre-registration names the first day and gives no fallback. Default: run on the next day with the warning, and record the date for a DEVIATIONS entry. A snapshot is stored, not analysed, so no test changes.
- **F4 · SerpAPI quota or account problem.** Check the SerpAPI dashboard (free plan, 250/month). Do not buy a plan without Pablo's go.
- **F5 · OSF deposit fails.** Data are in git. Re-run `runbooks/bin/ec6wh_final.sh --go --only v43-snap-jan` (or `v43-snap-feb`) before Thu Feb 18.

**Outputs.** `~/aias/_worktrees/v0.43/osf/v43/data/trends_raw/snapshot_<UTC date>/` and `stage2_<n>/` (28 JSON each), pushed on `v0.43`. Jan and Feb → ec6wh. From Mar 1 → git now, Zenodo with the Stage 2 record (RB-03).

**Still needs a Claude run:** the §2.6 amendments (Ranking, Sentiment, Coverage, Grounding hypotheses) before Mar 10, and Stage 2 scoring and paper (spring 2027).

**Deposit log**
- 2026-12-01 (December snapshot): pulled on v0.43 (dd78374); uploaded to OSF ec6wh v43/data/trends_raw/snapshot_2026-12-01/ by the control chat, 10:43:39 to 10:45:46 UTC, on Pablo ok of 4:41 am CT. 28 JSON files, 1,851,317 B; script verify 28 match, 0 mismatch, 0 missing; independent OSF API check 28 of 28 SHA-256 and sizes match. Receipt ~/aias/_worktrees/_runner_tmp/r1201_ctl_v43/upload_receipt.json (SHA-256 6ac9458d...384f), SHA256SUMS beside it (5ca4a052...7f44). Recorded by the AIAS runner, 5:05 am CT run.
