# t5 arm kit (v0.45, wave t5): start the collection at Thu 2026-12-03 06:00 UTC with no runner

Branch `t5-arm-kit` (from `origin/v0.45` @ `47f1748`), worktree `~/aias/_worktrees/t5-arm-kit`, folder `ops/t5_arm/`.
Nothing here is a locked file and nothing here edits one. The kit only **calls** the locked collection command of
`osf/v45/LOCK_STEPS.md` step 10 (line 130 at tag `v0.45-prereg-r1`, unchanged at HEAD), byte for byte, in the
locked worktree `~/aias/_worktrees/v0.45`. It checks before every launch that the line is still in LOCK_STEPS.md
verbatim (at the tag and at HEAD) and refuses otherwise.

| File | What |
|---|---|
| `arm_t5.sh` | checks, then a background waiter (new session + `nohup` + `caffeinate -is`) sleeps to 06:00:10 UTC Thu 12/3, re-checks, runs the locked command, watches the collection to its end, writes the status, runs the post-check |
| `status_t5.sh` | read-only: state, pids alive, seconds to launch, log tail; once launched also `osf/v45/lock/status_v0_45.py` |
| `disarm_t5.sh` | before the launch: stops the waiter. Never kills the paid collection |
| `post_t5_check.py` | read-only, no Claude: answered vs 876, per model/block errors, spend vs $80 pause / $100 cap, open batches, MC_Served, result lines; verdict + next locked step |
| `rehearse_t5_arm.sh` | DRY rehearsal of every refusal path and launch outcome (stub, no call) |

## Wednesday 12/2: the one command (after LOCK_STEPS 9)

1. The Wed runner writes `osf/v45/data/t5_availability_v0_45.json` (LOCK_STEPS 9: the three vendors' model and
   deprecation pages read on Wed 12/2) and commits it on `v0.45` (push it too: the kit warns if HEAD is not pushed).
2. Then, from any shell on the Mac:

```
~/aias/_worktrees/t5-arm-kit/ops/t5_arm/arm_t5.sh
```

Expect `RESULT: 0 refusal(s)` and `ARMED: waiter pid N, launch at 2026-12-03T06:00:10Z`. To only check:
`arm_t5.sh --check`. Exit 2 = refused; nothing armed, nothing sent; the reason is the `[REFUSE]` line.

**What it refuses on** (each tested in the rehearsal):
- (a) record missing / not valid JSON / a panel model (`claude-fable-5-2`, `gpt-6-astra`, `gemini-4-argon`) absent
  or not `"available": true` / `read_utc` not on Wed 12/2 (US Central) before the window / `page`, `status_quoted`
  or `read_by` empty / the locked `availability_guard` refuses / the record not committed. **A model not available
  means the replacement rule (prereg §4.3): a vendor-named replacement or newest GA flagship, a DEVIATIONS entry ex
  ante, manifest refresh and re-deposit, a script change, Pablo told before the first call. That is judgement: the
  kit refuses and the case goes to Pablo.**
- (b) worktree not on `v0.45`; tracked changes; local tag not `f827d9d7…`; tag not on origin with that commit; HEAD
  not descended from it; anchor not naming it; any manifested locked file changed (DEVIATIONS.md may only have been
  appended to since the tag); the step-10 line not verbatim in LOCK_STEPS.md; the locked dry run not
  `TOTAL calls: 876 (expected 876) -> OK`.
- (c) another paid collection running (`acquire_v*.py … --collect`, the locked script's own pattern, plus
  `pull_arm_a.py … --collect` and the other jobs of `continuity-runbooks/runbooks/bin/_lib.sh`).
- (d) now not before 2026-12-03 06:00 UTC (inside the window use `--resume`).
- Also: already armed; `t5_raw.jsonl` already exists; a key name missing in the login shell (values never shown).
- Warns (does not refuse): not on AC power; HEAD not pushed.

At 06:00:10 UTC the waiter re-checks offline (no other paid collection, branch/clean/manifest, the availability record
byte-identical to the one checked at arming and still valid) and halts instead of launching if anything changed.

## Status, logs

```
~/aias/_worktrees/t5-arm-kit/ops/t5_arm/status_t5.sh
```
- Status JSON: `~/aias/_worktrees/_runner_tmp/t5_arm/status.json`; `state` = `armed` → `started` → `finished` or
  `halted` (also `disarmed`, `refused`), with `history`, `reason`, `result_line`, `collection_pid`, `raw_lines`.
- PID files: `_runner_tmp/t5_arm/arm.pid` (waiter), `caffeinate.pid`; the collection's own pid file is the one the
  locked command writes, `/tmp/v45_collect.pid`.
- Kit log: `~/aias/_worktrees/_runner_tmp/t5_collection_<UTC stamp>.log` (checks, wait, launch output, end, post-check).
  The collection's own log stays where the locked command writes it: `~/aias/_worktrees/v0.45/osf/v45/data/collect_v0_45.log`.
- After the end: `post_t5_check.py` runs by itself (summary `_runner_tmp/t5_postcheck_<stamp>.json`); run it again any
  time: `python3 ~/aias/_worktrees/t5-arm-kit/ops/t5_arm/post_t5_check.py`.

How the end is read (`result:` line of the locked script in the collect log): `done` → `finished` (exit 0; LOCK_STEPS 11
re-run pass if fewer than 876 answered, else 12); `pause` → `halted` (exit 5, $80 or projection: **only Pablo's OK**
relaunches, with `--approve-past-80` / `--approve-projection`, LOCK_STEPS 10); `stop` → `halted` (exit 6, $100 or window:
over); no result line → `halted` (interrupted or refused; the refusal line is in `reason`).

## Disarm

```
~/aias/_worktrees/t5-arm-kit/ops/t5_arm/disarm_t5.sh
```
Before the launch it stops the waiter (state `disarmed`). After the launch it refuses: `--monitor-only` stops only the
kit's monitor; stopping the paid collection itself is a deliberate `kill <collection_pid>` (an interrupted run resumes
with the locked command and never re-sends an answered call, LOCK_STEPS 10).

## Mac restart, sleep, edits

- **A restart kills the waiter** (and a running collection). `status_t5.sh` then shows `STALE`. Re-arm:
  - before 2026-12-03 06:00 UTC: `~/aias/_worktrees/t5-arm-kit/ops/t5_arm/arm_t5.sh` (same command);
  - inside the window (to 2026-12-07 05:59:59 UTC): `~/aias/_worktrees/t5-arm-kit/ops/t5_arm/arm_t5.sh --resume`
    (same checks except the time; launches the locked command at once; it records batches left in flight and never
    re-sends an answered call). `--resume` refuses after a `pause` (needs Pablo), `stop` or `done` result.
- Sleep: `caffeinate -is` holds idle sleep and, on AC power, system sleep while the waiter waits; the locked command
  adds its own `caffeinate -dimsu -w PID` for the collection. **Keep the Mac plugged in and the lid open** (a closed lid
  on battery can still sleep it).
- The waiter runs from a frozen copy (`_runner_tmp/t5_arm/arm_t5.armed.sh`), so editing or pulling this branch does
  not touch an armed job.

## Rehearsal (DRY, no paid call)

`T5_ARM_DRY=1` replaces the locked command by a stub that echoes it and sleeps; the overrides
`T5_ARM_TARGET_UTC`, `T5_ARM_AVAIL`, `T5_ARM_STATE_DIR`, … are refused without `T5_ARM_DRY=1`.
```
nohup ~/aias/_worktrees/t5-arm-kit/ops/t5_arm/rehearse_t5_arm.sh > ~/aias/_worktrees/_runner_tmp/t5_arm_rehearsal/rehearse.log 2>&1 &
T5_ARM_DRY=1 T5_ARM_STATE_DIR=$HOME/aias/_worktrees/_runner_tmp/t5_arm_rehearsal/state_main \
  T5_ARM_TARGET_UTC=$(date -u -v+2M +%Y-%m-%dT%H:%M:%SZ) T5_ARM_AVAIL=<fake record> T5_ARM_SKIP_COMMIT_CHECK=1 \
  ~/aias/_worktrees/t5-arm-kit/ops/t5_arm/arm_t5.sh
```

## Locked numbers the kit relies on (quoted, not computed here)

- 876 calls: prereg `osf/v45/prereg/PRE_REGISTRATION_v0_45.md` §4.2 table, line 151 (`| **Total** | | | | **292** | **876** |`);
  `acquire_v0_45.EXPECTED_TOTAL = 876` (line 72); `prereg/dry_run_v0_45.txt` line 11.
- Window: `acquire_v0_45.py` lines 298–299 (`WINDOW_START` 2026-12-03 06:00 UTC, `WINDOW_HARD_END` 2026-12-07 05:59:59 UTC),
  72 hours from the first call (line 297); prereg §4.6.
- Budget: prereg §4.5 line 192 (cap $100 incl. re-sends and judge), line 250 (hard stop $100, pause at $80, projection
  pause after block 5); `budget_v0_45.py` lines 104–106 (`BUDGET_CAP_USD = 100.0`, `PAUSE_AT_USD = 80.0`,
  `JUDGE_RESERVE_USD = 2.50`); estimate line 213 ($70.40 central / $149.55 high for the 876 calls) and line 227
  ($72.90 / $152.05 cumulative with the $2.50 reserve).
- t4 took 02:57 to 09:50 UTC (about 7 h): `rehearsal/RUNBOOK_t5.md` (branch `rehearsal-t5`) line 45.
