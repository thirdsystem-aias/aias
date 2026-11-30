# Calls ledger: changes

## Pass 3 · Mon 30 Nov 2026 · reconciliation with the site's "Every test" list

Compared `calls-ledger-v1.0.csv` with the site's Methodology ledger (`tests/fixtures/methodology/ledger.json`, branch `methodology-every-test` at e7e76de: 34 studies, 171 tests). Every change was checked against the paper PDF (website `public/files/papers/`) and the verdict file at the commit in the row. Where they differ, the paper wins for the reported verdict. Each changed or added row says what was read in its `source` column, starting "pass 3:". Schema unchanged.

**Verdicts corrected (2)**
- v0.28 H_Disc_Familiarity: PARTIAL → UNDETERMINED (point estimate PARTIAL). The file has `status` UNDETERMINED and `point_verdict` PARTIAL; the ledger had read `point_verdict`. The paper (both the v0.28 paper and the joint v0.27/v0.28 paper) reports UNDETERMINED.
- v1.13 H6_Sep_Coverage: UNDETERMINED → MARGINAL. The file's Stage C1 `verdicts` block says UNDETERMINED (written before v1.12's Coverage output existed); its `stage_C2.coverage` says MARGINAL, and the paper reports MARGINAL.

**Rows removed or merged (2)**
- v1.20 H5_secondary_early: removed. The paper reports it "as a secondary row of H5", not as a test. H5_Sep_Ranking (MARGINAL) is unchanged; its `source` notes the secondary row.
- v0.41 H_Horizon_Decay/phi and /pi_hat: merged into one row, H_Horizon_Decay, MARGINAL (phi MARGINAL; pi_hat MARGINAL). The paper reports one test with two scores.

**Rows added (23)**
- v0.25, 6 rows (pending row replaced), from `osf/v25/v25_verdicts.json` at cc36d7a. This file sits only on local branches (v0.36, ssrn-rev-v0.24), not on origin, which is why the origin-only scan missed it. SHA-256 matches the site's file.
- v0.46, 5 rows (new study), from `osf/v46/data/v46_results.json` at 33e3fbb. H5 is a two-sided label, order-sensitive. v0.46 has no `*-prereg-r*` tag; its lock tag is `v0.46-stage1-ipa`.
- v0.62, 9 rows (pending row replaced), from `osf/v62/v62_verdicts.json` at 262464d. H_Lang_Rank is NOT TESTED in all three languages.
- v0.33 H_Provider_Phantom: Descriptive only. The node has no verdict field, only the note "descriptive only; no confirmatory threshold (exploratory)".
- v0.42 H_Search_Presence: search-robust, a two-sided label.
- v1.19 H36_Typology: "NO TYPOLOGY (profiles do not replicate); structure reported descriptively", read from `verdict_summary.H36_Typology_cell`.

**Paper and verdict file**: no verdict disagrees between a paper and its file. Two naming differences: the v1.19 paper calls H36_Typology "H36_Structure", and the v0.46 paper names H1 to H5 (H_Presence_Choice_List and so on) where the file uses H1 to H5. The ledger keeps the file's keys.

**Unchanged**: v0.38 and v0.39 stay `held (not public)`. v1.14's six Stage 1 rows were already in the ledger; the site shows them under "v1.14 + v1.16".

**Result**: 197 rows (186 hypothesis rows, 8 pending, 2 exploratory), 50 studies. Public rows by the site's groups: held 76, no verdict 42, failed 32, partly held 27, plus 2 v0.17 sentences the groups don't hold. Checked with `~/aias/_worktrees/_runner_tmp/ledger_fix/check_recon.py`: all 171 site tests match a ledger row by verdict word, and no ledger row of a public site study is missing from the site. Applied by `apply_recon.py` in the same folder.
