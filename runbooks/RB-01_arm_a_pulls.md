# RB-01 · Arm A pulls 2 and 3 (DataForSEO)

**What.** Pull Google organic history for the 76 locked domains from DataForSEO, as the arm A pre-registration fixes it (tag `arm-a-prereg-r1`, branch `arma-seo-prereg`). No AI model is called.

**When.** Pull 2: **Mon 2027-01-04** (allowed to Fri 2027-01-29). Pull 3: **Mon 2027-03-01**, only after t6 is collected (allowed to Mon 2027-04-05). Morning, on the Mac, with nothing else paid running.

**Prerequisites**
- Worktree `~/aias/_worktrees/arma-seo-prereg` (exists). Pull 1 (Tue 2026-12-01) done: `osf/arm_a/data/raw/pull1/manifest_pull1.csv` exists.
- Env vars `DATAFORSEO_LOGIN`, `DATAFORSEO_PASSWORD` (set in `~/.zshrc`); `OSF_TOKEN` for the pull 2 deposit.
- The $50 balance funded once on 2026-11-24; there is no second top-up.

**The one command**
```
cd ~/aias/_worktrees/continuity-runbooks
runbooks/bin/arm_a_pull.sh --pull 2 --dry-run     # then, if RESULT shows 0 failed:
runbooks/bin/arm_a_pull.sh --pull 2 --go
```
`--go` re-runs every check, asks you to type GO, runs `pull_arm_a.py --pull 2 --collect` under `caffeinate`, commits and pushes the raw files and manifest, and (pull 2 only) deposits them to ec6wh `arm_a/data/raw/pull2` with `osf_deposit.py`, again after a GO.

**Expected cost** (source: `osf/arm_a/prereg/PRE_REGISTRATION_arm_a.md` §5.2 table and §5.4, tag `arm-a-prereg-r1`; same numbers in `osf/arm_a/scripts/params_arm_a.py`)
- Pull 2 (incremental, 3 months): **$9.39**. Pull 3 (full history, 29 months): **$11.76** (fallback to Apr 5: $11.86).
- Running total, mode C: $11.49 → $20.88 → **$32.65**. Per-pull limit $13.00; hard stop $48.00 cumulative. Left-over money stays on the balance.

**Checks the script makes** (you only read the RESULT line)
1. Lock anchor and tag present, locked scripts unchanged. 2. 84 offline tests pass. 3. Cost plan printed; spend so far from the manifests. 4. Previous pull's manifest exists; this pull has none. 5. Today inside the window. 6. No other paid collection running. 7. Keys set (values never shown).
Inside the pull (locked code): the published price must still be $0.12 + $0.0012/month; first request's cost and months must match; any request over $0.20 stops it; each failed domain is retried once after 60 s.

**When a check fails**
- **F1 · REFUSED (exit 2), nothing spent.** Price changed: do not pull; the case is Pablo's (a DEVIATIONS entry is needed, Claude run). Another paid job running: wait for it, run again the same day. Manifest exists: the pull already ran; stop.
- **F2 · STOPPED (exit 3), some spent.** Data so far is kept and committed by the wrapper. Do not re-run (a pull runs whole or not at all). Note the reason printed; it goes to Pablo / next Claude run for a DEVIATIONS entry.
- **F3 · Outside the window.** Before: wait. After the last day (Jan 29 / Apr 5): do not pull; pull 2 is then missing for the t5 exploratory analyses (record it).
- **F4 · Other exit / crash / no network.** Re-run `--dry-run`. If the manifest exists with some rows, treat as F2.
- **F5 · OSF deposit fails.** The data are safe in git. Re-run `runbooks/bin/ec6wh_final.sh --go --only arma-pull2` any day before Thu 2027-02-18.
- **Pull 3 and t6.** If t6 has not been collected by Mar 1, wait (first Monday of the month after t6 ends, no later than Apr 5).

**Outputs.** `~/aias/_worktrees/arma-seo-prereg/osf/arm_a/data/raw/pullN/` (one JSON per request + `manifest_pullN.csv`), pushed on `arma-seo-prereg`. Pull 2 → OSF ec6wh `arm_a/data/raw/pull2/`. Pull 3 → Zenodo with the arm A data record (RB-03; ec6wh is read-only by then). Log: `~/aias/logs/continuity/`.

**Still needs a Claude (or analyst) run:** the arm A analysis and paper after pull 3 (`analyze_arm_a.py` exists; writing does not).
