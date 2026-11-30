# Continuity runbooks · index and calendar (Dec 10, 2026 → Mar 31, 2027)

Built Mon Nov 30, 2026 for lean mode (after Dec 9: one lane, short runs). Every dated step has a one-page runbook and one wrapper in `runbooks/bin/`. Each wrapper takes `--dry-run` (checks and a rehearsal; no paid call, no upload, no public step; all API keys removed from its environment) or `--go` (the real step; asks you to type GO before anything paid or public). Logs: `~/aias/logs/continuity/`. Recorded dry runs of Nov 30: `runbooks/dry_runs/`.

Work from this worktree: `cd ~/aias/_worktrees/continuity-runbooks` (branch `continuity-runbooks`). Never run anything inside `~/aias` itself.

## Runbooks

| # | Step | Wrapper | Cost | Cost source |
|---|---|---|---|---|
| RB-01 | Arm A pulls 2 and 3 (DataForSEO) | `arm_a_pull.sh --pull 2\|3` | $9.39 + $11.76 (study total $32.65; stop $48) | arm A pre-reg §5.2, §5.4 (tag `arm-a-prereg-r1`) |
| RB-02 | v0.43 monthly snapshots + Stage 2 pulls | `v043_snapshot.sh snapshot \| stage2 --n N` | $0 (SerpAPI free plan) | v0.43 pre-reg §4.7 |
| RB-03 | January move: OSF Registries + Zenodo | `january_move.sh plan\|register\|submit\|zenodo\|publish\|link` | $0 | `january-move` receipts 2026-11-30 (no charge) |
| RB-04 | Everything into ec6wh before Feb 19 | `ec6wh_final.sh` (+ `ec6wh_final_list.tsv`) | $0 | CLAUDE.md, OSF upload |
| RB-05 | t6 wave: lock, collection, seal | `t6.sh check\|collect\|seal` | est. $77.62 central / $161.45 high, capped: pause $80, stop $100 | t6 pre-reg **draft** r1 §4.5 (`t6-prep-r2`); guard `budget_v0_45.py` (tag `v0.45-prereg-r1`) |
| RB-06 | Keepa month (needs Pablo's go) | `keepa_month.sh` | not fixed; ≤ $100 per paper | no source prices it; CLAUDE.md Collection budget |
| RB-07 | SSRN after the Jan 31 pause | `ssrn_submit.sh` | $0 | no paid step |

## Calendar

| Date (CT) | Step | Runbook | Human or Claude needed |
|---|---|---|---|
| Dec 10 – Jan 31 | t6 r2 text (fill from t5, re-estimate cost, DEVIATIONS Entry 0, LOCK_STEPS, branch `v0.47`) | RB-05 | **Claude run** |
| Dec (any) | deposit t5/v0.45, Preview, AIAS 3.0 outputs as they ship | RB-04 | Pablo runs `ec6wh_final.sh` |
| Fri Jan 1 | v0.43 snapshot (then deposit to ec6wh) | RB-02 | Pablo |
| from Fri Jan 1 | new pre-registrations → OSF Registries; outputs → Zenodo | RB-03 | Pablo's go per study |
| **Mon Jan 4** (to Fri Jan 29) | arm A pull 2 → ec6wh `arm_a/data/raw/pull2` | RB-01 | Pablo |
| Thu Jan 14 | GPT-4o / 4o mini snapshots retire (no action; legacy panel closed) | — | — |
| Sun Jan 31 | SSRN pause ends | RB-07 | — |
| **Mon Feb 1** | v0.43 snapshot (then ec6wh); first SSRN slot | RB-02, RB-07 | Pablo |
| Mon/Wed/Fri from Feb 1 | SSRN revisions, then new papers (max 3/week) | RB-07 | Pablo signs in |
| ~Fri Feb 5 | t6 vendor re-check; `MODELS_REVERIFIED` | RB-05 | **Claude run** |
| by Mon Feb 8 | Keepa go / no-go (so the amendment can be deposited by Feb 18) | RB-06 | **Pablo** |
| Mon Feb 8 – Wed Feb 10 | ec6wh sweep: every row of the list | RB-04 | Pablo |
| by Wed Feb 10 | t6 lock: tag, Registries submit, anchor (24 h after the text reaches Pablo) | RB-05, RB-03 | Pablo's go |
| Thu Feb 11 | t6 availability record | RB-05 | **Claude run** |
| **Fri Feb 12 00:00 CT → Sun Feb 14 23:59 CT** | t6 collection (window 06:00 UTC Feb 12 – 05:59 UTC Feb 15) | RB-05 | Pablo (resume / approve pauses) |
| Mon Feb 15 | t6 seal (`v0.47-acquisition-locked`) | RB-05 | Pablo |
| **Thu Feb 18** | last ec6wh day: final verify; v0.43 §2.6 amendments (+ Keepa amendment) deposited | RB-04 | Pablo; amendments need a **Claude run** before |
| Fri Feb 19 | ec6wh read-only; everything after → Zenodo | RB-03 | — |
| late Feb | t6 coding (judge) and scoring once | RB-05 | **Claude run** |
| **Mon Mar 1** | v0.43 snapshot, then arm A pull 3 (only if t6 is collected; to Apr 5) | RB-02, RB-01 | Pablo |
| **Wed Mar 10, Thu Mar 11, Fri Mar 12** | v0.43 Stage 2 pulls 1, 2, 3 (≥ 24 h apart) | RB-02 | Pablo |
| ~Mon Mar 15 (if go) | Keepa month | RB-06 | Pablo's spend + **Claude run** to build the script |
| Mar | arm A pull 3 + v0.43 data → Zenodo | RB-03 | Pablo |
| Thu Apr 1, Sat May 1 | v0.43 snapshots (after this calendar) | RB-02 | Pablo |

One paid collection at a time on the Mac: arm A pulls, t6 and Keepa never overlap in this calendar. SerpAPI pulls are free and may run on the same day (run them first).

## Keys and accounts (names only; values live outside the repo)
`DATAFORSEO_LOGIN`, `DATAFORSEO_PASSWORD`, `SERPAPI_KEY`, `OSF_TOKEN`, `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `GOOGLE_API_KEY`/`GEMINI_API_KEY` (exported in `~/.zshrc`); `ZENODO_TOKEN` (keychain item `ZENODO_TOKEN`, loaded by `~/.zshrc`); `KEEPA_API_KEY` (does not exist yet). SSRN: Pablo's own login.
