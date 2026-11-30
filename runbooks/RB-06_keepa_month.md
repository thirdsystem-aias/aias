# RB-06 · Keepa month (licensed Amazon sales rank, March 2027) — Pablo's spend, needs his go

**What.** The plan of record: one licensed Keepa month in March 2027 to add Amazon sales rank as an outcome to v0.43, by a separate dated amendment (hypotheses, outcome, brand-to-product mapping, categories with Amazon listings, cost under the $100 rule) deposited **before** the Keepa pull. Sources: AIAS 4.0 pre-registration §8 "Sales rank" (branch `aias-4.0-draft`, `osf/aias_4_0/prereg/PRE_REGISTRATION_aias_4_0.md`); v0.43 pre-registration §4.6; CLAUDE.md "Amazon data" (never scripted browsing of Amazon). Nothing for Keepa exists yet: no amendment, no script, no account, no price in any record.

**When.** Decision: **by Mon 2027-02-08**, so the amendment can be written and deposited by **Thu 2027-02-18** (ec6wh, where v0.43's pre-registration lives, turns read-only Feb 19; later it must go to OSF Registries, RB-03). Purchase and pull: **March 2027**, not on Mar 1 (arm A pull 3) or Mar 10–12 (v0.43 Stage 2) — default **Mon 2027-03-15**.

**Prerequisites**
1. Pablo's go (spend and account), written down with date and budget.
2. The v0.43 Keepa amendment in `osf/v43/prereg/amendments/` (branch `v0.43`), deposited.
3. A collection script `osf/v43/scripts/acquire_keepa_v0_43.py` with `--dry-run` and `--collect`, tested offline, with a spend guard (pause at $80, stop at $100).
4. Keepa account bought by Pablo; key in env var `KEEPA_API_KEY` (set it the way the other keys are set; never in a repo file).

**The one command**
```
cd ~/aias/_worktrees/continuity-runbooks
runbooks/bin/keepa_month.sh --dry-run
runbooks/bin/keepa_month.sh --go --go-note "Pablo, 2027-02-xx hh:mm: go, budget \$NN"
```
Today the wrapper only checks the four prerequisites and refuses to collect while any is missing (it does).

**Expected cost: not fixed.** No locked pre-registration or run log prices a Keepa month; do not use a figure until the amendment states it. Ceiling: at most $100 per paper (CLAUDE.md "Collection budget"), counted toward v0.43.

**Checks.** go note given; amendment file present; key set; script present; no paid collection running; then the script's own dry run before any purchase-backed request.

**When a check fails**
- **F1 · Any prerequisite missing (today: amendment, key, script).** No Keepa step. Items 2–3 need a Claude (or developer) run in lean mode; item 1 and 4 are Pablo's.
- **F2 · Decision after Feb 18.** The amendment goes to OSF Registries linked to the v0.43 pre-registration (RB-03); still before the pull.
- **F3 · No go by the end of March.** Sales rank stays out of v0.43 (as now: "not collected"). Nothing else changes.

**Outputs.** `osf/v43/data/keepa_*` on branch `v0.43`; Zenodo with the v0.43 Stage 2 record (RB-03).
