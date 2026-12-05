# v1.30: changes from DRAFT r3 to DRAFT r4

Lane C6b, Sat 2026-12-05, 09:10 to 09:16 CST. Source: review R44's recheck of r3 (`_worktrees/_runner_tmp/r1205_ctl_R44/review-v1-30-prereg-r2-dec05.md`, SHA-256 `f722a096edd201e5780dbc7aef3ae13a54bed1059b7e2af6fc14d9bcf7d09b80`, section "Recheck of DRAFT r3") and the coordinator's message. r0 to r3 (r3 at `d64be24`) are unchanged. No model call, no data pull, no tag, no push. The gate-only mode hasn't run on the real files. No value column was opened; the only real-file run was the structure gates (G0, G4's structural part, G5, G6, G7).

| Item | What r4 does | Where |
|---|---|---|
| **R2** (gate-only mode can print a value on failure) | `gates_values` runs stage by stage and turns any exception into its stage and class name only; `main` catches everything, `BaseException` included, around it; `run_helper` never echoes the helper's stderr (exit code only) and puts its HOME shim inside the work folder; `--gates-values` needs `--work DIR`, which must not exist, holds every file the build writes, is removed and its removal is checked and recorded (`work_folder_removed`). `--gates-structure` and `--run` also confirm the removal of their work folders. Tests: `gate_only_passes_blind_on_synthetic_files`, `gate_only_blind_when_the_loader_fails` (a count vector in the helper's stderr), `gate_only_blind_on_a_malformed_count` (`mentioned`), `gate_only_blind_on_a_malformed_recognition_count` (`C_P`), `gate_only_reports_a_work_folder_left_behind`; each checks that the planted value reaches neither stdout, stderr, the JSON nor the work folder | §7, choice 12, scorer, tests |
| **R1** (guard refuses every real run) | The guard compares only `prereg/` and `scripts/` with the tag (tracked changes and untracked files); `anchor/` and `outputs*/`, written after the tag, are left out. The lock manifest lists files only, none under `anchor/` or `outputs*/`. Test `guard_on_a_real_git_repo`: a real temporary repository with a bare origin and a pushed tag; passes with the anchor record untracked, then committed, and with an attempt folder; refuses a tracked change and an untracked file under `scripts/`, a changed locked file and a non-empty `outputs/`. The r3 test with a faked `git status` is replaced | §9 step 5, §18, scorer, tests |
| Nit 1 | §18's lock procedure points to the revision choice 20 names; choice 20 moves to r4, since r4 replaces r3 before any lock (R44's rule: a lock by silence covers only a text that needs no further edit) | §18, choice 20, Status |
| Nit 2 | §11 gives the r4 dry run only (23.1 s wall, 274 MB) | §11 |
| Nit 3 | The scorer's docstring and argparse label read DRAFT r4 | scorer |

## Runs at r4

- Unit tests: 37 of 37 pass (`prereg/tests_r4_v1_30.txt`).
- Structure gates on the real files, with an explicit work folder in this lane's scratch area, confirmed removed: G0 (117), G4's structural part, G5 (462), G6 (112), G7 pass (`prereg/gates_structure_r4_v1_30.json`).
- Dry run: every gate passes; the gate-only mode passes G0 to G8 on the synthetic files with its work folder removed; 19.7 s plus 3.2 s; 274 MB peak (`prereg/dry_run_r4_v1_30.json`).

## Files (SHA-256)

| File | SHA-256 |
|---|---|
| `prereg/PRE_REGISTRATION_v1_30_DRAFT_r4.md` | `57d045c72e9d6578879b8431d85b4af837b58d6ea152cc6ad8c0647e42e999de` |
| `scripts/score_v1_30.py` | `bb93fe5274d56437fac5b874c77838a07d94fc638cde8d6b51b20a96cbaa09b4` |
| `scripts/tests/test_score_v1_30.py` | `0d2db66480354ee4cffd854eae7fcf44d28a991b11b2a42c8a9e28dc7591e0b9` |
| `scripts/tests/make_synthetic_v1_30.py` | `fefc197eaea6b15fa5c3cea7418629e97e5d3a1e870ae6c159ee0612dbde57e9` |
| `prereg/gates_structure_r4_v1_30.json` | `439c480398cb92869bc08de1ede7632bd4dff7686e59eab60b7eeb6d359b2076` |
| `prereg/dry_run_r4_v1_30.json` | `2c78e9b34514494e81bbad61d4968d865c865e58a071dc3e579867a45bd1a67c` |
| `prereg/tests_r4_v1_30.txt` | `68770f4a0972edcb1b8462f8b197f1e909b68d814384fd2004666a06159dbcd7` |

## Open before a lock

Pablo's answers to choices 1 to 20; the blind gate-only pass on the real files (choice 12); the control chat's §19 checks; DEVIATIONS Entry 0; the lock manifest.

## Housekeeping note

Two test runs before `TMPDIR` was pointed at this lane's scratch folder left synthetic-only temporary folders (`v130_syn_*`, no archived data) in the Mac's system temp area; this lane deletes nothing outside its scratch folder, so they're left for the OS to clear.
