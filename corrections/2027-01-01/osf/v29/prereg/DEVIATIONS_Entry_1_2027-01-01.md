# v0.29 DEVIATIONS LOG

Entry 0 (scope reduced to two legs at r1, before any scoring) is part of the locked pre-registration module, prereg/v0_29_cv_baseline_content.py, under `DEVIATIONS["entry_0"]`, at tag v0.29-prereg-r1 (commit a66c8d8). That module doesn't change. Later entries are recorded in this file.

## Entry 1 (post hoc, posted January 1, 2027): the discriminant referent, and the sales ranks it inherits from v0.26

**Written:** drafted December 5, 2026, completed December 23, 2026, posted January 1, 2027, after scoring (June 2, 2026) and publication (SSRN 6870778). Post hoc: this entry records a departure of the scorer from the pre-registration and a fault in an inherited input, both found by audits of December 3, 2026. It changes no locked file and no published verdict.

### What the pre-registration says (tag v0.29-prereg-r1, prereg/v0_29_cv_baseline_content.py)

- Line 48, the discriminant leg's registry: `"registry": "Amazon BSR set (incl. v0.16 retrofit; v0.26 locked list only)",`
- Lines 51 and 52, its inherited verdict: `"inherited_verdict": ("H_PV_Primary FALSIFIED (0/3)` and `"the falsification IS the discriminant evidence"),`
- Line 53, its coefficient: `"rho": None,   # near-zero / non-significant; read from verdicts at scoring`
- Lines 58 and 59: `# Substrates explicitly OUT of the baseline claim (extension candidates only):` and `DISCRIMINANT_EXCLUSIONS = ["v0.17", "v0.19", "v0.20", "v0.21"]`
- Line 84, the status of H_CV_Baseline: `"status": "PRIMARY pooled claim",`
- C2: "rho(C_P, AmazonBSR) non-significant / near-zero"; prediction `"C2": "abs(rho) < ~0.20, non-significant",`
- PARTIAL is reserved for "gap>0 but discriminant drifts to marginal significance, OR convergent magnitude restates below the v0.25 locked value".

No line names H_PV_Pooled or its 88 brands. The word pooled appears once, at line 84 (searched in the module and the mega prompt at the tag).

### What the scorer did

scripts/score_v29.py was first committed at 191a793 (June 2, 2026, 08:51:00 EDT), 32 minutes after the tagged commit (a66c8d8, 08:19:18 EDT; v0.29-prereg-r1 is a lightweight tag); d4d4538 changes only its output path. Its header reads `C3 = |rho_conv| - |rho_disc|, pooled discriminant as the C2 referent.`, it reads `H_PV_Pooled` from v0.26's verdict file, and it sets `C2_RHO_CEILING = 0.20`. No code uses `DISCRIMINANT_EXCLUSIONS`. The pooled coefficient covers 88 brands: 25 kitchen knives (v0.16 registry), 16 headphones (v0.19), 23 skincare (v0.20) and 24 cosmetics (v0.21), so 63 of the 88 come from substrates the list excludes. The paper describes "a pooled set ($n = 88$; including the v0.16 retrofit substrate)" and doesn't mention the list. No deviation was recorded at the time.

### The readings, and the decision

1. Pre-registered (literal): with v0.17 and v0.19 to v0.21 excluded, the discriminant leg is v0.16 alone, kitchen knives, ρ = +0.0482 (p = 0.819, n = 25) in v0.26's locked verdict file (per_substrate.kitchen_knives).
2. Pooled, as scored and published: C2 is H_PV_Pooled over 88 brands.
3. Scope only: the list limits what the claim covers and leaves the data alone. No line of the lock says so, the list is named for the discriminant leg, and this reading would change no number.

The registry line ("incl. v0.16 retrofit; v0.26 locked list only") fits the first two readings. Line 84's "PRIMARY pooled claim" can describe the joint C1, C2 and C3 claim, which is how the audit read it, or it can point to the pooled coefficient. The inherited verdict of lines 51 and 52, H_PV_Primary (0 of 3), rests on three per-substrate coefficients (kitchen knives, headphones from v0.19 and skincare from v0.20), and two of those three sets are on the exclusion list; it names no pooled coefficient either. So the lock's lines don't agree with each other. The audit judged the literal reading of the exclusion list to be the one the lock supports, with the pooled analysis an unrecorded departure from it, and added that only the author can say what was meant.

Decision (the author, December 5, 2026): report the pre-registered reading first and the pooled reading, as scored and published, second. The published verdict file and its CONFIRMED stay as they are. The decision says how the record reads now; it doesn't assert what the exclusion list was meant to do when it was written in June.

### The inherited sales ranks

v0.26's collection kept the best rank among the first three search results for each brand without a brand check, and 22 or 23 of the 88 ranks belong to another brand's product or to a title that names no maker (v0.26 DEVIATIONS Entry 1 and v26/CORRECTION_NOTE_2027-01-01.pdf). In the kitchen-knife set 8 of 25 rows are affected, seven other brands' products and one "Laguiole Style" set, the same under both codings.

### Values (the locked scoring function, run unchanged, post hoc where marked)

The locked v0.26 scorer wrote verdict files with and without the affected rows, and the locked v0.29 scorer ran on each. For the literal reading the locked `score()` was imported unchanged and given the kitchen-knife coefficient as the discriminant input. C1 is unchanged throughout (0.7411, p = 3.4e-05, n = 24).

| Discriminant referent | Data | C2: ρ (p, n) | C3 | H_CV_Baseline |
|---|---|---|---|---|
| Pre-registered (v0.16) | Published | +0.0482 (0.819, 25) | 0.6929 | CONFIRMED |
| Pre-registered (v0.16) | Without (b) and (c), both codings (post hoc) | −0.3476 (0.172, 17) | 0.3935 | PARTIAL |
| Pre-registered (v0.16) | Without (b) only, both codings (post hoc) | −0.3385 (0.169, 18) | 0.4026 | PARTIAL |
| Pooled, as scored | Published | −0.0002 (0.998, 88) | 0.7409 | CONFIRMED |
| Pooled, as scored | Without coding 1's (b) and (c), 22 rows (post hoc) | −0.1206 (0.335, 66) | 0.6205 | CONFIRMED |
| Pooled, as scored | Without coding 2's (b) and (c), 23 rows (post hoc) | −0.0865 (0.493, 65) | 0.6546 | CONFIRMED |
| Pooled, as scored | Without coding 1's (b), 19 rows (post hoc) | −0.1211 (0.321, 69) | 0.6200 | CONFIRMED |
| Pooled, as scored | Without coding 2's (b), 20 rows (post hoc) | −0.0868 (0.482, 68) | 0.6543 | CONFIRMED |

(b) is a row whose title names another brand as maker; (c) one whose title names no maker or uses the brand's name only as a style word. In every post hoc run the v0.29 scorer prints its warn-only anchor message (the discriminant coefficient differs from the locked −0.0002).

Without the 21 rows that every coding rejects: the knives reading gives −0.3385 (0.169, 18), C3 0.4026, PARTIAL; the pooled one −0.1231 (0.321, 67), C3 0.6180, CONFIRMED.

### The PARTIAL label

PARTIAL is what the locked `score()` returns, with the reason "C3 > 0 but: C2 |rho| at/above 0.20 ceiling". In the lock, 0.20 appears as a prediction ("abs(rho) < ~0.20"), and PARTIAL is reserved for a discriminant leg that drifts to marginal significance or a weaker convergent restatement; p = 0.17 is neither. The lock also makes CONFIRMED depend on a discriminant coefficient that is "near-zero", which −0.35 isn't, and none of its three falsification criteria applies (C3 > 0, the convergent leg is significant, the discriminant leg isn't). Among the lock's three levels only PARTIAL is left, the same label as the scorer's. It's a point-estimate verdict at n = 17 or 18: the kitchen-knife coefficient's post hoc 95% interval without the (b) and (c) rows runs from −0.717 to 0.175, which holds both zero and −0.20. Leaving out any one of the 17 remaining knife rows gives values from −0.424 to −0.217, so no single row's coding brings the coefficient back inside 0.20.

### What this entry changes

Nothing in the locked record. The published verdict stays CONFIRMED as scored, and it can't be relied on, because about a quarter of the ranks under it aren't from the brand's own product. The statement that Presence is construct-valid is withdrawn. The paper's revision of December 23, 2026 gives the pre-registered reading first and the pooled one second, with the post hoc values. A corrected discriminant half needs new data from a licensed source, with each brand's own products fixed in advance.

### Records

The note v29/CORRECTION_NOTE_2027-01-01.pdf; v0.26 DEVIATIONS Entry 1 and v26/CORRECTION_NOTE_2027-01-01.pdf, with the two codings and their runs at v26/audit_2026-12-03/ (scenarios_summary.json, SHA-256 354342c27b859be95fec9f2be9458cf5254a0d2fca6a2afffb5662e467e7302f, holds every value in the table above; sens_summary.json, 11603fc6499db2e83c0a221f86d839f89ac08832b1045fe104bd6d65fd2a7075, the coding 1 runs).
