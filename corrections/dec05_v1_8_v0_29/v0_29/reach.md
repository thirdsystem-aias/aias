# v0.29: other documents that quote the affected claims (Dec 5, 2026 draft)

Method as for v1.8: `git grep` on branch tips for v0.29, 6870778, 0.7409 and the panel and C_P wording; pdftotext greps of the posted PDFs; website repo at `origin/main` 81ccc31, read only.

The claims at issue are descriptive (which form of Presence each leg used, which models, the 0.50 line, the discriminant set). No document quotes a v0.29 number that changes, because none changes.

| # | Document (ref) | Place | Says now | Change |
|---|---|---|---|---|
| 1 | v0.29 paper, posted PDF (8ad745bc…, SSRN 6870778, OSF `v29/papers/`, site `files/papers/v0_29_ssrn_paper.pdf`) | pp. 2 to 4 (C_P, model panel), p. 4 and p. 8 (pooled set), p. 7 (Figure 2 line) | as first posted | The new OSF note; the Dec 14 PDF (`paper_replacements.md`, r2 plus C1 to C3) |
| 2 | v0.29 report (site `files/reports/v29_cv_baseline_report.pdf`, 11 pp, 5958e962…; OSF `v29/reports/`) | p. 2 "Presence is indifferent to retail sales rank: across 88 brands"; p. 3 "across a pooled 88-brand set"; p. 4 chart line "convergent floor (0.50)" | the recognition part called "Presence"; the floor line | Locked report, not re-rendered; the new note names its p. 4 line. If a report r2 is ever built: p. 2 "Presence's recognition part is indifferent to retail sales rank: across 88 brands" and the chart line relabelled "visual reference (0.50)" |
| 3 | Website `content/corrections.json` (no "v0.29" key yet) | under the abstract on /studies/v0-29/ | none | Add the study-page note in `corrections_log_row.md` |
| 4 | Website `content/plain.json` "v0.29" (offset ~25221) and the same `found`/`short` in `boards/Studies.dc.html` DATA and `boards/Methodology.dc.html` | "Presence matched Google search interest (0.74), and its recognition part had no relation to Amazon best-seller rank (0.00)" | already right on both legs | None |
| 5 | Website `content/abstracts.json` "v0.29" | "the Presence component (C_P) tracked an external salience criterion … C_P was found orthogonal" | the paper's abstract | Stays as published (site rule); the note under it carries the correction |
| 6 | Website Methodology ledger (`content/methodology.json`, "CV Baseline", CONFIRMED, "held") | verdict and rule | unchanged | None |
| 7 | v0.26 paper (SSRN 6847678) and its revision `ssrn-rev-v0.26-dec03-r2` (2bea875, built, not posted) | §1.2 and §4.2 | the posted v0.26 calls v0.25's coefficient a C_P correlation; r2 already says "the AIAS Presence composite" | None beyond W2's r2; v0.29's Dec 14 re-post goes with v0.26's Dec 11 one (both on hold) |
| 8 | v0.25 paper (OSF `v25/reports/v0_25_b2b_saas_construct_validity.pdf`; not on SSRN) | §3.3 interval [0.47, 0.89] | differs from the [0.398, 0.912] v0.29 cites | v0.25's own correction (queue Q21; branch `ssrn-rev-v0.25-dec03` 950a56d exists); v0.29 needs no change |
| 9 | AIAS 2.0 outline (`papers/aias_2_0/aias_2_0_synthesis_outline.md` line 54 on aias-2.0-r4, aias-3.0-final, journal-m2-draft; OSF prereg copy) | "convergent ρ = 0.7411 (Presence × Google Trends …), discriminant ρ = −0.0002 (Presence × Amazon BSR …)" | "Presence" for the recognition part | Locked outline; nothing to change now. Any later synthesis that quotes v0.29 should say "the recognition score C_P × Amazon BSR" |
| 10 | Corrections log, private row E5 (`claude/corrections-log-addendum-dec03.md`) | SSRN declaration field and PDF (ssrn-rev-v0.29-dec03) | "PDF Mon 12/14" from 6e67614 | The Dec 14 PDF is now r2 (e94af1d) plus C1 to C3; E5's PDF hash changes at the build |
| 11 | Citations of v0.29 as a reference only (v0.35, v0.37, v0.41 `_upstream_phases.md` and paper reference lists) | title and SSRN ID | unaffected | None |
