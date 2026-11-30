# RB-05 · t6 three-month wave (provisional v0.47): lock, collection, seal

**What.** t5's locked design repeated three months after t4 on the series panel N3 (Claude Fable 5.2 batch, GPT-6 Astra, Gemini 4 Argon) plus two extra arms (GPT-6.2 Astra, Claude Opus 5.5) on the S0 category questions: 1,056 paid API calls. Prep: branch `t6-prep-r2` (1fc2a4b; DRAFT, not locked). After the lock: branch `v0.47`, scripts in `osf/v47/scripts/`. First study on the new route: pre-registration to OSF Registries (RB-03), outputs to Zenodo.

**When**
| Date (2027) | Step | Who |
|---|---|---|
| Dec–Jan | r2 text: fill the T5-PENDING items from t5's outputs, re-estimate cost from t5 usage, DEVIATIONS Entry 0, LOCK_STEPS, scaffold branch `v0.47` | **Claude run** |
| ~Fri Feb 5 | vendor re-check of model IDs and prices; set `MODELS_REVERIFIED = True` with date and pages | **Claude run** (no manual checks by Pablo) |
| ≥24 h after the text reaches Pablo, by Wed Feb 10 | lock: tag `v0.47-prereg-r1` pushed; Registries `submit` (RB-03); anchor file `osf/v47/anchor/osf_anchor_v0_47.json` | Pablo's go, then `january_move.sh` |
| Thu Feb 11 | availability record `osf/v47/data/t6_availability_v0_47.json` (vendor model/deprecation pages) | **Claude run** |
| Fri Feb 12 06:00 UTC → Mon Feb 15 05:59 UTC | collection (72 h max from the first call) | this runbook |
| after collection | seal (tag `v0.47-acquisition-locked`), then coding and scoring once | seal: this runbook; coding/scoring: Claude run |

**Prerequisites.** Env vars `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `GOOGLE_API_KEY` (or `GEMINI_API_KEY`) — these are **API keys billed per call, separate from the Claude app plan**, so the lower tier after Dec 9 does not affect them. Worktree for `v0.47` once it exists. No other paid collection that weekend (arm A and Keepa are not then).

**The one command**
```
cd ~/aias/_worktrees/continuity-runbooks
runbooks/bin/t6.sh check --dry-run      # any day: tests + call matrix + cost estimate, nothing sent
runbooks/bin/t6.sh collect --go         # Fri Feb 12 from 00:00 CT; re-run the same command to resume
runbooks/bin/t6.sh seal --go            # when collect ends with exit 0
```

**Expected cost** (source: `osf/t6_draft/prereg/PRE_REGISTRATION_t6_r1.md` §4.5 and `osf/t6_draft/prereg/dry_run_t6_draft.txt`, branch `t6-prep-r2` — a **DRAFT estimate, not locked**; r2 re-estimates it from t5's usage): **central $77.62, high $161.45** (with the $2.50 judge reserve). The guard is t5's locked one (`budget_v0_45.py`, tag `v0.45-prereg-r1`; CLAUDE.md "Collection budget"): **pause at $80, hard stop at $100**, projection pause after search-on run 1. So the most that can be spent is $100; at the high estimate the last search-on runs are cut.

**Checks.** Dry run: 43 offline tests, the 1,056-call matrix, cost, window, `MODELS_REVERIFIED`, availability record. Collect (locked code): tag on origin + anchor naming its commit, inside the window, availability record, no other paid collection, budget guard before every request.

**When a check fails**
- **F1 · Not locked / `MODELS_REVERIFIED` false / no availability record.** Collection refuses; nothing is sent. These need the Claude steps above. If they cannot happen by Feb 12, t6 slips (arm A's H_A7 then becomes UNDETERMINED if t6 is not collected by 2027-03-31; arm A pre-registration, H_A7 conditions).
- **F2 · Crash, network or refusal mid-way.** Re-run `t6.sh collect --go`: the raw file is append-only and resumable, inside the 72-hour window.
- **F3 · PAUSED (exit 5): $80 reached or the projection rule.** Pablo decides. To continue: `t6.sh collect --go --approve-80 "Pablo, <date time>: continue"` (or `--approve-projection "…"`). To stop: run `seal`.
- **F4 · STOPPED (exit 6): $100 or window closed.** Final. Run `seal`; the shortfall is reported, not made up.
- **F5 · A model is retired before Feb 12.** Replacement rule v0.45 §4.3 (in the locked text); needs the Claude re-check.

**Outputs.** `osf/v47/data/t6_raw.jsonl`, `t6_budget_state.json`, `t6_batches.jsonl` on branch `v0.47`, tag `v0.47-acquisition-locked`; then Zenodo (RB-03) linked to the t6 registration. Logs: `~/aias/logs/continuity/`.
