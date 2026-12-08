# v1.33: completion record of the code written after the lock

Pre-registration: `osf/methodology/v1_33/prereg/PRE_REGISTRATION_v1_33.md` (tag `v1.33-prereg-r1` on `14fa492`; OSF anchor record at `a06a7a4`), section 7, "Code written after the lock", and section 14.1 item 5. This commit is the completion commit that section 7 asks for. Tag to follow after the coordinator's check: `v1.33-kit-complete`.

Written Tue 2026-12-08, about 15:20 CST, by a coding lane (Claude Opus 5.5) of the AIAS runner. Starting point: an earlier lane's parked work in progress (`crossq_v1_33.py`, `io_v1_33.py`, `pipeline_v1_33.py`, `tests/`), re-read, corrected where it differed from the locked text (S-SPLIT's half A is the rounded-up half; the guard checks both tags and the scorer's SHA-256) and folded into `run_v1_33.py`; `pipeline_v1_33.py` was not added.

## 1. Rules of section 7, and how each is met

| Rule (section 7) | Met by |
|---|---|
| Frozen scorer: `scripts/score_v1_33.py` doesn't change | SHA-256 `017cc8248691b03a85f91953c0bd67458465745a41ab597588a36f54b9b81e69` before and after this work, equal to `prereg/LOCK_MANIFEST_v1_33.sha256`; all 30 lines of the manifest check OK (`shasum -a 256 -c`). No locked file is edited; every file of this commit is new. |
| New files that import the scorer: `scripts/run_v1_33.py` and its tests | `run_v1_33.py` (entry point) with two helper modules, `io_v1_33.py` and `crossq_v1_33.py`, all importing `score_v1_33` unchanged; tests under `scripts/tests/`. |
| `--run` refuses unless both tags are on origin, the scorer matches the manifest, v1.21's gate record reads PASS (or Pablo's decision is recorded), and neither SCORED_ONCE nor the verdict file exists; SCORED_ONCE is written before any statistic | `run_v1_33.run_study` and `io_v1_33.begin_scoring` (tags `v1.33-prereg-r1` and `v1.33-kit-complete` through `git ls-remote --tags origin`; `scorer_matches_manifest`; `run_condition`; NOT RUN record otherwise). Tests: `test_run_v1_33.Guard` (each missing tag, scorer mismatch, NOT RUN, second run, existing verdict file) and `test_io_v1_33.ExactlyOnce`. |
| Oracle: `run_v1_33.py --fixture <name>` reads v1.21's six synthetic fixtures through the real loading path and reproduces every number of `dryrun/expected_v1_33.json` to 1e-9 | Reproduced: 1,261 numbers and 442 other values (words, flags, nulls, lists) compared, maximum absolute difference **0.0**, no mismatch (`postlock/fixture_reproduction_v1_33.json`; also the unit test `Oracle.test_expected_record_reproduced`). Fixtures read with v1.21's `read_fixture` / `parse_unit_rows`; channel from the question token of the answer id. |
| Property tests: S-SPLIT's halves; R_X on copies; the exactly-once guard | `test_run_v1_33.Split.test_halves` (disjoint, cover every answer, at most one apart per stratum, half A rounded up, odd strata present); `test_crossq_v1_33.HandWorked.test_same_orders_everywhere_give_rho_one` (in and out parts carrying the same orders give rho_f = 1 in every entering fold); `Guard` and `ExactlyOnce` as above. |
| Completion record: new files, test log, fixture reproduction, the statement on v1.21's outputs | This file, `postlock/test_log_v1_33.txt`, `postlock/fixture_reproduction_v1_33.json`, section 4 below. |

## 2. Section 14.1 item 5, "still to write", and where each is

| Item | Code |
|---|---|
| Loading v1.21's unit-outcome tables and joining frames through the unit tables | `io_v1_33.load_v121_outputs`, `join_frames`, `read_unit_structure` |
| R_X's folds | `crossq_v1_33.r_x` (draw order of section 4.1, seed 133002) |
| S-SPLIT | `run_v1_33.split_halves`, `s_split` (seed 133030, floor 2, Spearman-Brown) |
| H24_Lean_Presence and H24_Lean_J2 wiring on real files | `run_v1_33.lean_presence`, `verdict_set(role="J2")` in `run_study` |
| Sensitivities | `run_v1_33.sensitivities`: S-APOS, S-TIE, S-COI, SD, S-NO19, S-PLAINLEAN, S-RAWLEAN, S-PERM, S_floor 2 and 6, S_w, S_prior 0.1 and 10, TONE_NV, SU, S-CAP5, S-T4STRUCT, S-RAWSTRUCT, S-V119NULL, S-PCPERM, S-LOCO |
| Descriptives | `run_v1_33.per_channel_counts`, `per_category_rt`, `cross_channel`, `tone_presence_map`, `lean_by_tier`, `naming_counts` / `naming_balance`, `structure(curves=True)` (gap curves, types, type profiles, tiers), per-fold rho |
| PG1, PG1b, PG2 at t5, PG4, PG5 | `io_v1_33.pg1`, `run_v1_33.pg1b`, `io_v1_33.pg2`, `pg4`, `pg5` |
| The exactly-once guard | `io_v1_33.begin_scoring`, `write_not_run`, `run_v1_33.run_study` |
| The bootstrap | `run_v1_33.bootstrap_rt` (seed 133020, section 2's exact rule) |
| S-CAP5 with its oracle | `run_v1_33.cap5_keep`, `cap_oracle`; oracle run on v1.15's t4 unit table at `e50a8d1` (columns block, set, wave, brand, unit_id, model, judged only; file SHA-256 `2fb080fb…e1ce` as pinned): 1,644 F-block windows, 1,547 kept, 0 kept and not judged, 0 judged and not kept, **passes** (`postlock/cap5_oracle_v1_33.json`) |
| The added windows' join | `io_v1_33.read_canonical_added`, `merge_added` (pinned SHA-256 from DEVIATIONS, choice 7) |
| Checks of section 4.5 | MC_Channel (`join_frames`), MC_Added (`mc_added`), MC_JudgeFail per channel (`mc_judgefail_per_channel`, v1.21's rule), MC_Cap (`mc_cap`), MQ7_lean, MQ9 per wave and channel (`mq9_per_channel`) |

## 3. Readings (choices the locked text leaves to the code; each is also in `run_v1_33.py`'s header)

- **R1** S-RAWLEAN and S_prior refit both nulls in a local loop with the scorer's draw order; with prior 1 on ranks the scorer's own `label_null_p` / `shuffle_null_p` run, and a unit test shows the local loop gives the same p and null mean.
- **R2** S-TIE: the 9-decimal step is replaced by the identity for the variant, so v1.10's 12-decimal rounding is the only one (the scorer's helpers are swapped in a context and restored; a test checks the restore).
- **R3** S-RAWSTRUCT: the within-category z-scores are replaced by the 9-decimal-rounded TONE coordinates.
- **R4** S-CAP5: `cap_windows` on the F-block rows of t5's unit table; a t5 row enters only if its unit_id is kept, so added windows (not in t5's unit table) leave S-CAP5 at t5.
- **R5** Tone and Presence map: "above" = strictly above the category median of the units mapped (rated in whole-wave TONE at t5, floor 6, with P_t5_S0).
- **R6** MC_Cap over the F-block windows of t4's unit table (judged = kept by v1.15's cap), per channel, for all units and for U; the flag uses U.
- **R7** v1.32's 60-window judge-run check is not computed here; it is reported from v1.32's own pinned record if that batch runs.

## 4. Statement on v1.21's outputs (blinding)

I, the coding lane that wrote these files, did not open, list, read, hash or load any file or folder under `osf/methodology/v1_21/outputs/` or `osf/methodology/v1_21/data/` in any checkout or worktree, nor any real judge record of v1.21, nor any real TONE, lean, clustering or tier value. The only v1.21 files read were its locked scorer (imported), its lock manifest and its six synthetic fixtures under `osf/methodology/v1_21/tests/fixtures/` (in this branch, as pinned in v1.21's lock manifest; one directory listing of `osf/methodology/v1_21/` in this worktree showed only `anchor`, `dryrun`, `prereg`, `scripts` and `tests`). Every test builds its v1.21-shaped outputs synthetically in a temporary folder with v1.21's own writers. Real files read besides the fixtures: v1.15's t4 unit table at `e50a8d1` (S-CAP5's oracle, the seven structural columns named above, counts only) and, in the tests, v1.19's and Paper A's scorers at their tag (tier function). No model was called.

## 5. Files added (SHA-256)

| File | SHA-256 |
|---|---|
| `osf/methodology/v1_33/scripts/run_v1_33.py` | `2ae20f78707f7ab072752c1205726b25dd496de17ab8ec6dc4e5fda7559f2f9e` |
| `osf/methodology/v1_33/scripts/io_v1_33.py` | `aeef3d691040bcd56e442d8fcab782f9d94c31b6992bc5f45f83f10f7b3565e5` |
| `osf/methodology/v1_33/scripts/crossq_v1_33.py` | `6d100aff4805a831f71be1b63fde5c8715b5b5f974521ca4e33bde7136a4babf` |
| `osf/methodology/v1_33/scripts/tests/test_run_v1_33.py` | `0b7d9ba0c751110db72f01283f91d7f8776817476b72943ddd12fafbd289c619` |
| `osf/methodology/v1_33/scripts/tests/test_io_v1_33.py` | `322522d289553aefd51df9b63ddeac11d3cb7401aac62dab6d5f68669c774b02` |
| `osf/methodology/v1_33/scripts/tests/test_crossq_v1_33.py` | `4a5f62317b63c70ffdf49ec3abffa6584baa51f728d292f8388a238bd623defd` |
| `osf/methodology/v1_33/scripts/tests/fixtures_v1_33.py` | `d55510fb7f64ef0e8e825be8b5c54751fe71243382341f623a4f9fdbb166cee2` |
| `osf/methodology/v1_33/postlock/test_log_v1_33.txt` | `0cfeb3c356e5ef44d3f88de606c9e443f4a15c72e0c7e0aef84e7162d6530f3e` |
| `osf/methodology/v1_33/postlock/fixture_reproduction_v1_33.json` | `7f8cc6ddccb9d90b313cd868ca95d841bf30d2b3d7711d2a2e3caf42a6320212` |
| `osf/methodology/v1_33/postlock/cap5_oracle_v1_33.json` | `26d001627102cb6b799a572b86bafd3c8349c2bb04eb64dc377162115e382b82` |
| `osf/methodology/v1_33/postlock/KIT_COMPLETE_v1_33.md` | this file |

Tests: 58 run, 0 failed (21 of r1's `test_v1_33.py`, unchanged, plus 37 new), Python 3.14.4, numpy 2.4.4, scipy 1.17.1, about 9 s.

## 6. To re-check (repository root)

```
shasum -a 256 -c osf/methodology/v1_33/prereg/LOCK_MANIFEST_v1_33.sha256
python3 -m unittest discover -v -s osf/methodology/v1_33/scripts/tests -p 'test_*.py'
python3 osf/methodology/v1_33/scripts/run_v1_33.py --fixture all --check --workers 4
```

## 7. Open points (none blocks the tag; each is for the coordinator)

- The real run's time at 10,000 draws with every sensitivity is not measured (the synthetic end-to-end run uses 5 draws); the label and shuffle nulls refit 20 Bradley–Terry fits per draw and run once per sensitivity, so expect a long background job.
- MC_Added per channel, brand and model exists only for windows in a pinned v1.32 record; without one, the 62 UNJUDGED windows are counted per wave and cell (brand × model) from v0.45's flips files, because their frames live only in v1.32's added-window unit table.
