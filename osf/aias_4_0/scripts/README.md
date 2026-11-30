# AIAS 4.0 release scorer

`score_aias_4_0.py` implements the analyses of the AIAS 4.0 release pre-registration
(`../prereg/PRE_REGISTRATION_aias_4_0.md`), **r1 at `f6c022a` on `aias-4.0-draft`** (git blob `218e0135`; the text
sent to the pre-registrant; first written to r0 at `1f4f107`). **It was written before the lock and tested on
synthetic data only.** No statistic of the release (calibration, ρ_w, R_adj, the I-test, the class) has been
computed on real data. `PREREG_IMPLEMENTED` (version, text commit, git blob, SHA-256) is written into every output,
and MQ_Lock refuses unless the pre-registration at tag `aias-4-0-prereg-r1` is that exact text. Refs marked
`[pre-run]` in `CONFIG` name files that do not exist yet; each reader halts if one is missing.

## Modes (each runs once and refuses to overwrite its output, section 11.3)

| Mode | Reads (all through `git show REF:PATH`) | Writes |
|---|---|---|
| `--calibration` | v1.22 Stage 1 (GB; G\*_t5 and its g, o); v1.13 verdicts, D_b list and source classes (07d0e6c); t4 raw answers and coded tables (v0.42); v1.12 unit table (949be61: mentions, Cov\*_N3); AIAS 3.0's released outputs (profile, calibration, dissociation; SHA-256 pinned to `776099b`); Cov\*_shr with AIAS 3.0's own code at `776099b`; v0.45 unit table (P_t5, phi_t5, pi_t5) with its coded t5 Phase B tables and raw calls (the t5 mention count for C\*_t5, N27); S-Q inputs (v1.12 S-Q table at `779da4c`, v0.45 t4 S-Q tables at `47f1748`) | `outputs/aias_4_0_calibration.json` (8 candidates, K1_4–K3_4, partial retest, NO COMPOSITE / CANDIDATE COMPOSITE, never adopted; `composite.selected`, `composite.min_abs_rho_A_P`, `CAL_RHO_AP`, W1 and AIAS 3.0's W1; S-Q rows) |
| `--dissociation` | as above without t5; plus G\*_pool (SG, if supplied), Cov\*_mid (SJ), the Preview's results (G4, if they exist) | `outputs/aias_4_0_dissociation.json` (U4, H4_G_Joint with the precision note, H4_G_Cov_U4, H4_G_P_U4, H4_G_C_U4, G4, class, sensitivities SA–SK, S-Q, D1–D4) |
| `--class` | v1.22 Stage 1 (gate), AIAS 3.0's class, and the two outputs above | `outputs/aias_4_0_class.json` (class, HEADLINE, REPORT_HEADLINE, W1, CAL_RHO_AP) |

Each mode also writes `outputs/inputs_read_aias_4_0_<mode>.json` (MQ_Inputs) and, once the lock is verified,
`outputs/mq_concurrent/` (MQ_Concurrent). A halted run writes `outputs/halts/halt_<mode>_<utc>.json` and nothing else.

## Checks, in order (section 11.2 and section 2.1 of r1)

1. **Overwrite**: the mode's output (on disk or at HEAD) must not exist.
2. **MQ_Lock**: tag, anchor, manifest unchanged (DEVIATIONS may only grow), and the locked pre-registration is r1.
3. **MQ_Concurrent** (R4): refuses while `acquire_v*.py`, a judge run, v1.22's re-audit or another release scorer
   runs; the record (patterns, matches, UTC) goes to `outputs/mq_concurrent/`.
4. **MQ_Gate**: v1.22's Stage 1 output ran under `v1.22-prereg-r1` and GB = PASS; otherwise refuses, now and later.
5. **MQ_PreT5**: tag time vs t5's first call, v0.45's and v1.22's scored commits; a late tag refuses until a
   DEVIATIONS entry naming MQ_PreT5 exists, then labels t5 inputs (after a scored commit: `--calibration` refuses).
6. **G5**: AIAS 3.0's data lock exists, its outputs equal their SHA-256 pins, its class (CLASS.class) is not C.
7. **MQ_Join**, **MQ_Parity** under REPRO_RULE_4 (R1: exact keys/flags/n; scores ≤ 1e-9; statistics < 0.01; values
   between listed), including 3.0's rebuilt Cov\* against the released one; **MQ_SQ4** (refuses S-Q only).
8. **U4 count** (section 5.1): a count other than 32 refuses until DEVIATIONS carries `U4 = <n>`.
9. **MQ_Blind** (labels, never halts). Before writing: no field named `best` or `stepped_up` (R2, R3).

## Locked code (imported, not vendored)

`load_locked` reads each module with `git show` at its ref, checks the git blob and executes it:
`score_v1_12.py` (v1.12-prereg-r1, `11cded95`), `score_v1_13.py` (07d0e6c, `7ac062d9`),
`score_aias_6_0_preview.py` (aias-6-0-preview-prereg-r1, `2fdc2205`) with `score_v1_10.py` and `score_v1_14.py`,
and, only to build Cov\*_shr, `score_aias_3_0.py` (776099b, `ed3e0739`). v1.9's constraint rules and composite forms
are transcribed (SCORER_NOTES N3).

## Tests

    python3 -m unittest discover -s osf/aias_4_0/scripts/tests

Synthetic fixtures only (112 units in five categories; scratch git repositories for the run-level tests). The real
Cov\*_shr path (`cov_shr_from_3_0`) is exercised only as far as loading 3.0's code at its pinned blob; it reads program
data and is first run in the release run itself.
