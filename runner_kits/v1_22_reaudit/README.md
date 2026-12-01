# v1.22 C11 re-audit kit (Part II pass 3) — prep only, NOT ARMED

Branch `v1.22-reaudit-kit` (from `origin/v1.22` = `98a2dbc`), written Tue 2026-12-01 by a lane of the AIAS runner. Changes no locked file; adds nothing to `osf/`. The collector it starts is the post-lock wrapper on `v1.22-pipeline` (`postlock/scripts/reaudit_pass3_v1_22.py`, SHA-256 `b4ef2ab8…`, DEVIATIONS Entry 2), which imports v1.13's `audit_v1_13.py` unchanged (SHA-256 `37ed8830…`, in v1.13's lock manifest).

| File | What |
|---|---|
| `reaudit_preflight.py` | read-only refusal checks → JSON (`eligible`, `refusals`, every check) |
| `start_reaudit.sh` | guarded start (once, or `--wait` to poll), logs + `status.json` in `~/aias/_worktrees/_runner_tmp/v122_reaudit/`, caffeinate `-w PID`, post-check at the end |
| `post_check_reaudit.py` | checks after the run (112 units, window record, pins, raw ignored) + reported comparisons with pass 1 |
| `RESTART_RESUME.md` | the locked resume rule (re-run from its start) and the steps |
| `rehearse_kit.sh`, `REHEARSAL_r2.txt` | stub rehearsal (no web request, sandbox only) and its result |

Refusals: before t₅'s window opens (2026-12-03 06:00 UTC); after the kit limit `REAUDIT_NOT_AFTER` (default 2026-12-06 05:59:59 UTC, a kit default from "est. Dec 3–5", not locked); t₅ not finished (last `result:` in `collect_v0_45.log` must be `done` with 876/876 answered, or `done` after the one re-run pass, or `stop`; `pause` refuses unless `REAUDIT_C5_RESOLVED` is set; or the acquisition tag exists; or t₅'s 72-h deadline has passed); any paid job in `ps` (acquire_*, `--collect`, `code_t5_v0_45.py --judge/--parity/--code`, c5_*.py); pinned SHA-256s; both lock manifests; tag/anchor = `d62c711`; pipeline worktree clean; records file absent; ≥ 2 GiB free; a second instance (lock dir).

Locked sources: v1.22 prereg l.36 (C11), l.155 (§5 Mac rule), l.165 (§6 stage table), l.329 (§19); v1.13 protocol l.35 (Mac load plan, resume rule); runbook `v1.22-pipeline` `rehearsal/RUNBOOK_v1.22.md` l.41–49.

Start by hand when eligible: `nohup zsh start_reaudit.sh > ~/aias/_worktrees/_runner_tmp/v122_reaudit/start.out 2>&1 &`
