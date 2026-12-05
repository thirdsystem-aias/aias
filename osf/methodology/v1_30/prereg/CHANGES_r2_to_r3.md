# v1.30: changes from DRAFT r2 to DRAFT r3

Lane C6b, Sat 2026-12-05, 08:58 to 09:07 CST. Source: review R44 (`_worktrees/_runner_tmp/r1205_ctl_R44/review-v1-30-prereg-r2-dec05.md`, SHA-256 `128818770016ab1daa90d32d2dfff80d381b9d49f0e6684c81162c577bf85420`; 2 blocking, 7 should-fix, 7 nits) and the coordinator's message about it. r0, r1 and r2 (`aef8c25`) are unchanged, as are the r1 and r2 input manifests and their scripts. No model call, no data pull, no tag, no push, no deposit. The blind gate-only mode was tested on synthetic data only and has not run on the real files.

**Blindness kept.** Beyond r2's reads, this lane read the key format of J1's `t4_codes` and v0.42's `r_level_to_binary` code. It opened no value column and computed no statistic on real data.

## Every review item

| Item | R44's point (short) | What r3 does | Where |
|---|---|---|---|
| **NB1** | A unit with identical answers in every paired cell gets p_D = p_C, so flat units get block labels | Item 4 of §4.3: on S12, S23, L13 and S45 a unit with ΔP_b = 0 gets "no change (same Presence at both waves)" and no label, leaves the BH family, the beyond-noise count and the widths, keeps its p_D in the units file unlabelled; the split stays on S34, X35, X15 and V32. Caveat (2) of §4.5 states the exact mechanism. Scorer: `pair_result`, `null_block`; tests `rule4_identical_answers_get_no_change` (R44's 15-of-15 case now gives 0 labels), `rule4_churned_unchanged_units_too`, `rule4_not_on_panel_pairs`; G7 checks the rule | Status 1, choice 15, §4.3, §4.5, §4.7, §5.8 |
| **NB2** | Run the value gates before the lock, blind | `--gates-values OUT`: builds the world (the locked v0.41 loader and S-Q on t1 to t3), runs G0 to G8, writes only pass or fail and counts (`only_counts`), no statistic, nothing under `outputs/`, work folder removed. Passed on the synthetic world inside the dry run; not run on real files. `--run` now builds and gates first and writes SCORED_ONCE only after G0 to G7 pass (test `run_writes_nothing_when_a_gate_fails`) | Status 2, choice 12, §7, §9 step 5 |
| **NS1** | Guard doesn't tie the run to the locked files; no way back after a halt | The guard verifies `LOCK_MANIFEST_v1_30.sha256` and that the study folder in the scorer's own worktree equals the tag (no diff, no untracked file); SCORED_ONCE records the scorer's worktree commit and the tag commit; §17 says how a start after a crash is authorised (numbered entry, old record moved to `outputs_attempt<N>/`, Pablo's go). Test `guard_checks_lock_manifest_and_tag` | §9 step 5, §17 |
| **NS2** | S-LOO sentence promises a list that is always empty | §4.3 and §8 say S-LOO changes printed values only | §4.3, §8 |
| **NS3** | S-P labels test recall only; no recognition gate | §8 and choice 14 say so; S-P rows carry `recognition_noise_label = "no noise test"`; G1 checks C_P at t1 to t3 against the table | §7 G1, §8, choice 14 |
| **NS4** | Sticky tie wording | §5.8 writes the two-sided rule as coded (lo − w ≤ π̂_end < hi + w, with the reason) and w_k = 0 when no unit starts in band k | §5.8 |
| **NS5** | Closed-or-renamed sources | §5.2 says what the scorer reads (v0.22 Cell D from v0.32's `cell`; "none recorded" during spans, Fisker included); §19 item 7 updated | §5.2, §19 |
| **NS6** | v0.23 judge under S-P | S-P-J1: S45, 24 spirits units, J1's `t4_codes` at t4 (v0.45's reading of r_level), reusing S45's draws; ran in the dry run | choice 19, §8, §3.2 row 102 |
| **NS7** | Tenth "seen before the lock" label missing | Added to `SEEN_BEFORE_LOCK` | scorer |
| Nits 1 to 6 | date; G0's manifests; network clause; minus sign; P formula; caveat wording | All done | front matter, §7, §0, §11, §4.4, §3.4, §4.5 |
| Nit 7 | Voice | Three contrast constructions rewritten (§3.6, §16 item 1, §9 and §17); the COI sentence stays canonical. Not done: evening out contractions in the older body | §3.6, §16, §17 |
| Q13, Q17 | Band sizes; count of units held in B1 at zero | Printed per pair and scope (`band_sizes`, `sticky_held_in_B1_at_zero`) | choices 13, 17 |
| Q12 to Q20 | Defaults | R44's answers set as defaults, pending Pablo; the 24-hour clock starts at r3 | Choices |

## Runs at r3

- Unit tests: 32 of 32 pass (`prereg/tests_r3_v1_30.txt`).
- Structure gates on the real files: G0 (117), G4's structural part, G5 (462), G6 (112), G7 pass (`prereg/gates_structure_r3_v1_30.json`).
- Dry run: every gate passes; the gate-only mode passes G0 to G8 on the synthetic files; 27.3 s plus 5.9 s for the gate-only mode; 317 MB peak (`prereg/dry_run_r3_v1_30.json`).

## Files (SHA-256)

| File | SHA-256 |
|---|---|
| `prereg/PRE_REGISTRATION_v1_30_DRAFT_r3.md` | `2d035aef2ecd8833ae7f47d226d673bca0b00ba6d96c1cfb8de4f1eaee49aac6` |
| `scripts/score_v1_30.py` | `6ace77753711af362cffa9b042d44c2ed5f824a2c4ee088d447ee6a7cb9eb74d` |
| `scripts/tests/test_score_v1_30.py` | `defd2181d787d050c3acc5909cb4f3b1ffc304031f8dc33c3f4030532993e17b` |
| `scripts/tests/make_synthetic_v1_30.py` | `5080c1f7cbeffe46f25024484408b9cef0f46177065513ed22b655617594bd5f` |
| `prereg/gates_structure_r3_v1_30.json` | `ca9b8febbdc98c2354ff81c7d58f70e9e9ec9e844643ba04be11fed9af77f559` |
| `prereg/dry_run_r3_v1_30.json` | `ed3d828dbd7b2b651299f1af3e3fe4f8a2ddae1c40cd1f5af46e7146de26e7a7` |
| `prereg/tests_r3_v1_30.txt` | `500d555b1d7ccd2152eee9d738f6494a5bc94dca41588bfc10b423f089fd25a5` |

## Open before a lock

Pablo's answers to choices 1 to 20; the blind gate-only pass on the real files (choice 12); the control chat's §19 checks; DEVIATIONS Entry 0; the lock manifest.
