# AIAS 4.0 release scorer

`score_aias_4_0.py` implements the analyses of the AIAS 4.0 release pre-registration
(`../prereg/PRE_REGISTRATION_aias_4_0.md`, r0 at `1f4f107`, DRAFT). **It was written before the lock and tested
on synthetic data only.** No statistic of the release (calibration, ρ_w, R_adj, the I-test, the class) has been
computed on real data. Refs and paths marked `[r1]` in `CONFIG` are fixed at r1.

## Modes (each runs once and refuses to overwrite its output, section 11.3)

| Mode | Reads (all through `git show REF:PATH`) | Writes |
|---|---|---|
| `--calibration` | v1.22 Stage 1 (GB; G\*_t5 and its g, o); v1.13 verdicts, D_b list and source classes (07d0e6c); t4 raw answers and coded tables (v0.42); v1.12 unit table (949be61); AIAS 3.0 data lock (profile, calibration, class); v0.45 unit table (P_t5, C\*_t5) | `outputs/aias_4_0_calibration.json` (8 candidates, K1_4–K3_4, partial retest, NO COMPOSITE / CANDIDATE COMPOSITE, never adopted) |
| `--dissociation` | as above without t5; plus G\*_pool (SG, if supplied), the Preview's results (G4, if they exist), AIAS 3.0's S-Q profile and v0.45's t4 S-Q coded tables (S-Q) | `outputs/aias_4_0_dissociation.json` (U4, H4_G_Joint, H4_G_Cov_U4, H4_G_P_U4, H4_G_C_U4, G4 rows, class, sensitivities SA–SK, S-Q, D1–D4) |
| `--class` | v1.22 Stage 1 (gate), AIAS 3.0's class, and the two outputs above | `outputs/aias_4_0_class.json` (class, HEADLINE, REPORT_HEADLINE, W1) |

Each mode also writes `outputs/inputs_read_aias_4_0_<mode>.json` (MQ_Inputs: ref, commit, git blob and SHA-256
of every input). A halted run writes `outputs/halts/halt_<mode>_<utc>.json` and nothing else.

## Checks run first, in order (section 11.2)

1. **Overwrite**: the mode's output (on disk or at HEAD) must not exist.
2. **MQ_Lock**: tag `aias-4-0-prereg-r1`, the anchor naming its commit and the manifest, every manifest file
   unchanged (`anchor/DEVIATIONS.md` may only grow).
3. **MQ_Gate**: v1.22's Stage 1 output exists, ran (`status` RUN under `v1.22-prereg-r1`) and `verdicts.GB`
   equals PASS; FAIL, MARGINAL, UNDETERMINED or no output refuses.
4. **G5**: AIAS 3.0's data lock exists and its class is not C.
5. **MQ_Join**: 112 keys 1:1 across AIAS 3.0's profile, v1.12's unit table, v1.13's units (and the t5 tables).
6. **MQ_Parity**: G\*_t4 recomputed with v1.13's functions equals `units[]`; v1.13's H6 ρ_w reproduced within
   10⁻⁹; AIAS 3.0's P, C\*, Cov\* equal v1.12's unit table. Any difference halts.
7. **MQ_Blind** (labels, never halts): outputs first committed after the tag's date.

## Locked code (imported, not vendored)

`load_locked` reads each module with `git show` at its locked ref, checks the git blob and executes it:
`score_v1_12.py` (v1.12-prereg-r1, blob `11cded95`: ρ_w, permutation, bootstrap, bands, n floor),
`score_v1_13.py` (07d0e6c, blob `7ac062d9`: G\*), `score_aias_6_0_preview.py` (aias-6-0-preview-prereg-r1,
blob `2fdc2205`: the I-test, readers, manifest check) with its own imports `score_v1_10.py` and `score_v1_14.py`.
v1.9's constraint rules and composite forms are transcribed (SCORER_NOTES N3).

## Tests

    python3 osf/aias_4_0/scripts/tests/test_score_aias_4_0.py

Synthetic fixtures only (112 units in five categories; scratch git repositories for the run-level tests).
