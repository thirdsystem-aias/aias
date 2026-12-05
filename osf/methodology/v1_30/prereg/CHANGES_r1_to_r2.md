# v1.30: changes from DRAFT r1 to DRAFT r2

Lane C6b, begun Thu 2026-12-03 at 16:39 CST, paused at 17:02, resumed and finished Sat 2026-12-05 from 08:37 CST. r2 closes the three items r1 lists as OPEN in its first section and changes nothing else in the design. r0 and r1 (`111e3ec`) are unchanged beside r2, as are r1's `inputs_v1_30.py`, `inputs_v1_30.json` and `identities_check_v1_30.py`; r2's additions are new files. No model call, no data pull, no tag, no push, no deposit.

**Blindness kept.** This lane read hashes, identifier columns, row and line counts, JSON keys, list lengths, whether each answer is empty, and the manipulation-check counts of the v0.42 and v0.45 verdict files. It opened no value column and computed no statistic of either note on real data. Every computation of the notes ran on synthetic data. r2 §12.2 item 5 lists what was read, including one fact that hashes alone showed (v0.22's Phase A coded table is identical at t4 and t5).

## The three OPEN items

| r1 item | What r2 does | Where |
|---|---|---|
| 1. Pin the t1 to t3 raw files, the helper modules of the locked v0.41 path, the v0.22 matcher of G8 and the t4/t5 Phase A coded tables | `inputs_t1_t3_v1_30.py` pins 63 files (36 t1 to t3 raw files, 11 code and registry files of the path, 10 Phase A coded tables, 3 v0.32 records, 2 verdict files for `MC_Search` only, the J1 record) and writes `inputs_t1_t3_v1_30.json`. 32 checks, all pass: each t1 to t3 file has the same blob at `342171d` (v0.34), `v0.41-acquisition-locked` and `aias-2-0-data-locked`, so the pins serve v0.34 and the three AIAS 2.0 rounds; identifier sets match v0.42's probe IDs; the S-Q Phase A copies equal the published ones; v0.32's names equal the v0.22 registry's; r1's manifest re-verifies. Three v0.32 records on untagged commits are imported | §3.2 (rows 40 to 102), Status 1, §19 item 1 |
| 2. Build the scorer with unit tests on synthetic counts | `scripts/score_v1_30.py` (build, G0 to G8, Note A, Note B, swap and replicate baselines, sensitivities, outputs, run guard); `scripts/extract_v41_waves_v1_30.py` runs the locked `score_v41.load_wave` unchanged in a HOME shim on a tree materialized from pinned git objects; `scripts/tests/test_score_v1_30.py`, 26 tests, all pass (`prereg/tests_r2_v1_30.txt`); `scripts/tests/make_synthetic_v1_30.py` writes a synthetic world in every pinned data format | Status 2, §20 |
| 3. Run G0 to G8 and the dry run | Real files, structure only: G0 (117 hashes), G4's structural part, G5 (462 counts), G6 (112 units) and G7 pass (`prereg/gates_structure_r2_v1_30.json`). G1, G2, G3, G4's cells and G8 need value columns, so they passed on the synthetic world only and run on the real files at step 2 of the run (choice 12). Dry run: the whole path, 10,000 draws per pair, every context, 23.5 s wall, 278 MB peak (`prereg/dry_run_r2_v1_30.json`) | Status 3, §7, §11, §19 item 2 |

## Every edit to the text (r1 to r2)

| # | Section | Change |
|---|---|---|
| E1 | front matter | subtitle names r2 |
| E2 | opening paragraph | r2's lane, date and source; r0 and r1 kept |
| E3 | Status | "Status of r2" replaces "Status of r1": the three items closed, the part held back by blinding, what's left before the lock |
| E4 | Choices | choices 12 to 20 added (below) |
| E5 | §0 | status row |
| E6 | §3.2 | rows 40 to 102 (grouped) and the second manifest; the verdict-file paragraph (re-pinned for `MC_Search` only); OPEN line closed |
| E7 | §3.3 | G5 results on the real files and the published manipulation-check counts (876 of 876, none excluded) |
| E8 | §3.5(b) | integer numerators in the draw loops; float64 only in the exact 0/1 product; tested against `Fraction` |
| E9 | §4.5 | caveat (2) with the block-label example (choice 15) |
| E10 | §7 | results at r2 |
| E11 | §8 | S-REL band rule (choice 13); S-P pointers (choices 14, 19) |
| E12 | §9 step 1 | the build is the first step of `--run` (no `--build` mode) |
| E13 | §11 | measured runtime |
| E14 | §12.1, §12.2 | one row (S-P automotive recognition part on S45 is zero, from hashes); what lane C6b read |
| E15 | §18 | r2 entry; lock manifest covers both input manifests |
| E16 | §19 | items 1 and 2 closed; item 6 counts choices 1 to 20 |
| E17 | §20 | file list |

## Choices r1 didn't settle (new choices 12 to 20, defaults pending Pablo's ok)

12. Value-reading gates run at step 2 of the run after the lock. 13. S-REL and S-P quartile bands: top, bottom, middle; both top and bottom goes to middle. 14. S-P: recognition held as observed in the draws; boundary rule on P; recognition per source study; units without P listed; no sticky tables or replicate baseline. 15. Block labels when one unit carries its category's move: keep the rule, caveat stated (alternative: "no change" line for every unit with ΔP = 0). 16. Line details (two providers, ΔD = 0, span lines, rounding to zero). 17. Sticky rule: B1 never falls to B0, kept as written. 18. Verdict files re-pinned for `MC_Search` only. 19. v0.23 judge at t4 under S-P: keep r1's single t4 coding. 20. The 24-hour clock starts when r2 reaches Pablo.

## Findings from building and testing (no change to the rules)

- **S-LOO labels equal the primary's by algebra.** With the category level taken without unit b, the unit's own part is n_c/(n_c − 1) times the primary one in every draw, so p-values, BH labels and the provider rule are unchanged; S-LOO changes only the printed split values. The scorer checks the identity on every row.
- **Block labels** (choice 15), seen in the unit tests.
- **Sticky floor** (choice 17), seen in the unit tests.

## New files (SHA-256)

All under `osf/methodology/v1_30/`. This file's own hash is in the r2 commit message.

| File | SHA-256 |
|---|---|
| `prereg/PRE_REGISTRATION_v1_30_DRAFT_r2.md` | `9e01883ec386ecf3c6a4dfa6e2c6906559ca27426433a2bdfe319b0a7caed449` |
| `prereg/inputs_t1_t3_v1_30.py` | `b1a5e8df048d5b83eac890bf38b57b4662b72daebb3eaed49946bc15b6ee421d` |
| `prereg/inputs_t1_t3_v1_30.json` | `ff447fc9e350f6aab4c0a8330ccab63ecdb941e8edbe7eaa029bd88ce29d79f5` |
| `prereg/gates_structure_r2_v1_30.json` | `b2c6ea01da46e26b90687da34aa3d399e2612b5ce61c01541c47bc80dba3000a` |
| `prereg/dry_run_r2_v1_30.json` | `7b4576d9a4a53a9824e34621780fe224edde60fa7aed1a20c98c193f50ff8293` |
| `prereg/tests_r2_v1_30.txt` | `a8dbc6759f5e75fa57e737a036638687722a7ab47d4a77a31100a1d4737e9aec` |
| `prereg/imported/v32_score_v32.py` | `026e089e4d2462d4a7e27156f53c6baeb556360833b8a6db84688d33ae1de50f` |
| `prereg/imported/v32_registry_v0_32.json` | `7d7803e62566c23b7cef5de1b4160d7b8eab43f594ba1a3b6cf6191fdd3b0d36` |
| `prereg/imported/v32_run_acquisition_v32.py` | `559ec482057e05b1b77b45142a3dc74d0979bdf35cf6962d4fb984f8659f3e6b` |
| `scripts/score_v1_30.py` | `38a6e7fc8e8c174506898d5bd57c55c2b243a593e9a320688bc44d9f1cb459b9` |
| `scripts/extract_v41_waves_v1_30.py` | `248b56941213cc7841037cc8ac1f4de900dea3088c07970811b9b6da8f9c9206` |
| `scripts/tests/test_score_v1_30.py` | `917ee5c06a2ca0c64e267e2f65bb7db89658721ba4fad1e9d6fe5caef2a5383e` |
| `scripts/tests/make_synthetic_v1_30.py` | `a8807895ffa627c2fae98eb01262d31a1fe6d5b152f68bd62e5e8d5c5c82c67b` |
