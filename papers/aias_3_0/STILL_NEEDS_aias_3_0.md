# AIAS 3.0 (Coverage) release: what it still needs, dated

**Updated Sat 2026-11-28, about 9 pm CT (lane A of the runner, release write-up), on branch `aias-3.0-draft`. Nothing public.** The first version (Thu 2026-11-26, pre-data) is in git history at `abfdcb2`; its items 1-6 and 9's inputs are now done (below).

Release order (control panel): the AIAS 6.0 Preview goes public first (~Thu 12/10); AIAS 3.0's data lock comes right after the Preview's (~Sat 12/5 - Sun 12/6); AIAS 3.0 ships ~Tue 12/15.

## Done since Nov 26 (each with its record)

- D1-D4 decided by Pablo, Thu 11/26, 6:52 am ("Ok to all"); recorded in the pre-registration §0.
- Release pre-registration locked: tag `aias-3-0-prereg-r1`, commit `2545427`, Fri 2026-11-27 10:40 am CT; anchor `osf/aias_3_0/anchor/git_anchor_aias_3_0.json` (`f19d7a1`); OSF ec6wh `aias_3_0/` (prereg, anchor) and `v43/prereg/AMENDMENT_v0_43_coverage.md` (the predictive leg, dated 2026-11-27).
- S-Q (typographic apostrophe) run once at `779da4c`: reproduction passed under the tolerance of AIAS 3.0 DEVIATIONS Entry 1 / v1.12 and v1.19 Entry 3; 41 cells 0->1; every v1.12 and v1.19 label unchanged; GATE PASS under both codings.
- Release runs once at `776099b` (branch `aias-3.0-scorer`): calibration CANDIDATE COMPOSITE (ADD3 | Cov* | SHRINK; not adopted, §4.6 default), dissociation H3_Cov_Joint CONFIRMED (n 47), class A with G3 "not issued"; S-Q labels all the same.
- Release write-up, pre-lock (this branch, merge `41054ef` of `aias-3.0-scorer` and the commit after it): `values_aias3.py` builds `values/aias_3_0_values_prelock.json` from the outputs (every number with commit, path, JSON path and full precision); paper template rewritten with the results (Tables 2-5, two new figures, limitations as instructed); report builder forked (`reports/build_report_aias3.py`, 14 pages pre-lock); report charts (`scripts/build_charts_aias3.py`); site page ledger rows. No 2-page brief: the release has a full Tier 1 report (CLAUDE.md step 7: "a study with a full report needs no brief").

## Review round, Sat 2026-11-28 ~10:30 pm (Fable full-draft review applied)

- DEVIATIONS Entry 2 (`7db1ec4`, §11.3, descriptive: the release runs did not overlap v0.46) merged and cited; `DEVIATIONS_NEXT` and `DEVIATIONS_COUNT` now filled from the file.
- A draft **Entry 3** (the Nov 26 count of 40 answers vs the run's 41 cells; descriptive) waits for Pablo's go at `~/aias/_worktrees/_runner_tmp/r1128_laneA/DEVIATIONS_entry3_DRAFT.md`; not committed. If he approves, append it and rebuild (the count of entries is read from the file).
- Filled from files or the pre-lock build: `DEPOSIT` (ec6wh, AIAS 3.0 folder), `MONTH` (planned December 2026), page counts, the draft abstract and plain lines (`values/build_facts_prelock.json`; re-derived at the paper lock).
- Left pending: `DIS_PREVIEW_SENTENCE`, `DATA_LOCK_TAG` (Preview / data lock); `REPORT_CODE`, `REPORT_FILE`, `COVER_IMAGE` (Pablo's calls); `RETEST_*` (never, W3). The class proviso keys (`CLASS_PROVISO`, `REPORT_PROVISO`) are rewritten when G3 is read.

## Still pending, and what fills each (the pre-lock builds show these as yellow `P:KEY` boxes or `[[P:KEY]]`)

| Key / section | Depends on | Earliest | Who |
|---|---|---|---|
| `DIS_PREVIEW_SENTENCE` (paper §3.4 and §4.5, report finding 05) and **G3** in the class rule (pre-registration §6.2): the Preview's Coverage tests (S-tests P x Cov*, C* x Cov*, R* x Cov*, S x Cov*, Cov* x G*; the I-test of Cov* on its earlier set; Cov*'s component status; H_PC_N3) read from `osf/aias_6_0_preview/outputs/results_aias_6_0_preview.json` | **the AIAS 6.0 Preview's data lock** | ~Fri 12/4 - Sat 12/5 | runner, at the 3.0 data lock (or the dated addendum of §11.4 before the paper lock) |
| `CLASS`, `HEADLINE`, `REPORT_HEADLINE` (filled now: class A, G3 "not issued") | **recomputed with G3**: DISTINCT keeps A; PARTLY DISTINCT gives B; NOT DISTINCT gives C (drafting pauses, options memo to Pablo); if G2 and G3 differ by more than a step, both are stated (§6.2) | at the data lock | runner (mechanical) |
| `DATA_LOCK_TAG` (`aias-3-0-data-locked`) | the data lock | ~Sat 12/5 - Sun 12/6 | runner |
| `DEVIATIONS_COUNT` | done (Entry 2, 7db1ec4); recount if Entry 3 is approved | - | runner |
| `DEPOSIT` | the release's OSF deposit (outputs, data lock, paper, report) to ec6wh `aias_3_0/` (a 2026 deposit) | at the ship | runner |
| `MONTH`, `PAPER_PAGES`, `REPORT_PAGES`, `REPORT_FILE` | the locked builds | after the data lock | runner |
| `REPORT_CODE` | Pablo's call; the catalogue convention gives `TS-SY-AIAS3.0-r1`, used provisionally by the pre-lock report | before the report lock | **Pablo** |
| `COVER_IMAGE` | Pablo's call: the full-size "Curved slats" file (not in the brand file's pool; the pre-lock report has a plain placeholder cover) | before the report lock | **Pablo** |
| `ABSTRACT_VERBATIM`, `PLAIN_FOUND`, `PLAIN_SHORT` (site page) | the paper's abstract as locked | after the paper lock | runner |
| `RETEST_RHO`, `RETEST_N`, `RETEST_DAYS` | never filled in 3.0 (rule W3; D2: no Coverage retest); the items that use them require RETEST_RUN and drop out | - | - |
| Fable review of the full draft (milestone rule) | the locked paper and report | ~12/12 - 12/14 | runner |
| Ship (OSF, website: Studies entry, ledger rows, Methodology/Home keep-up lines, Claims Register; GitHub) | Fable review | ~Tue 12/15 | runner (automatic) |
| Predictive result (`H_Pred_Coverage_Confirm`) | v0.43 Stage 2 pulls from 2027-03-10 | not before Fri 2027-03-12; reported in AIAS 4.0/5.0, never added to 3.0 | - |

## Reported as written (limitations in the paper §4.4, §4.5, §7; nothing here changes a verdict)

- The bootstrap interval of the stepped-up reliability of rho(A, P) is null for every candidate: by construction (the scorer sets that value to NaN, because the Spearman-Brown step-up applies only to the half-split correlation), so all 10,000 draws are listed as non-finite; nothing failed and it feeds no verdict.
- The calibration JSON's `composite.best` names ADD3 | Cov*_mid | FLOOR (rho_A_P 0.778), the least Presence-like candidate, not the selected one; the selection uses `composite.selected` only.
- Under sensitivity SF at the upper floor, U3 falls to 25 brands in 3 categories and the joint test is UNDETERMINED (3 label changes, all there); sensitivities never change a verdict.
- The S-Q run changed 41 cells (the pre-build's read-only count of Nov 26 said 40 answers: 30 + 10); the paper prints the run record's 41 (Paula's Choice 30, L'Oreal Paris 11).

## How to rebuild (Mac)

```
cd ~/aias/_worktrees/aias-3.0-draft
~/aias/venv/bin/python papers/aias_3_0/values_aias3.py
~/aias/venv/bin/python scripts/build_charts_aias3.py
~/aias/venv/bin/python papers/aias_3_0/build_aias3.py --mode prelock --out ~/aias/_worktrees/_runner_tmp/<dir>/paper --pdf
AIAS_ROOT=$PWD ~/aias/venv/bin/python reports/build_report_aias3.py --mode prelock --out-dir ~/aias/_worktrees/_runner_tmp/<dir>/report
PYTHONDONTWRITEBYTECODE=1 ~/aias/venv/bin/python papers/aias_3_0/tests/test_tokens_aias3.py
```

At the data lock: write the values file `osf/aias_3_0/outputs/aias_3_0_values.json` (the pre-lock values plus G3, the class, the Preview sentence and the build facts), then `--mode final`, which refuses any key left empty.
