# v0.45 (t5) short-term stability paper: day-of runbook, data lock to ship

Rehearsed Mon 2026-11-30, from 08:24 to about 09:00 CT, by one lane of the AIAS runner, on SYNTHETIC data in the locked schemas
(BOOST 2 item (a), Pablo's go of 8:14 am). Every number in the rehearsal outputs comes from invented answers; no model
was called, nothing was paid for, nothing went to OSF, SSRN or the website's main branch, no tag was created. The locked
pre-registration (tag `v0.45-prereg-r1`) and every locked file are unchanged.

Times are wall clock on the Mac (`rehearsal/times.tsv`). Outputs, logs and page images:
`~/aias/_worktrees/_runner_tmp/t5r/` (cases A to H, `logs/`).

**Branches**
- `rehearsal-t5` (research repo; from `47f1748`, the tip of `v0.45` with DEVIATIONS Entries 1 and 2): the paper pipeline
  (`papers/v0_45/`), the brief (`reports/build_brief_v0_45.py`, `reports/brief_v0_45_content.py`), the charts
  (`scripts/build_charts_v45.py`), the paper build (`scripts/build_paper_v0_45.py`), and this folder. Report design
  system v2 files copied from `brief-v0-46-r2` (ts_layout, small_print, report_code, sample_small_print, brand/,
  chart_style) and `watermark_v42.py` + `papers/v0_42/tables_as_tabular.lua` from `t4-paper`. Pushed.
- `rehearsal-site-t5` (website; from origin/main `1677e79` plus a cherry-pick of `1e0cdfd`, the Dec month for the
  Methodology timeline): the hand-off on synthetic case A. **Local only, never push** (a pushed site branch builds a
  public preview). `playwright.rehearsal.config.ts` there is untracked.

## 0. What has to exist before the day

| Item | State on 11/30 | Needed for |
|---|---|---|
| Lock: tag `v0.45-prereg-r1`, anchor, OSF `v45/prereg` | done (Nov 12) | every step |
| J1: Claude Sonnet 5.5 PASS, `osf/v45/data/judge_parity_J1_v0_45.json` with 72 t4 codes | done (Nov 21, DEVIATIONS Entry 1) | coding, scoring `--j1` |
| S-Q t4 inputs `osf/v45/sensitivity/t4_SQ/` | done (Nov 25, DEVIATIONS Entry 2) | S-Q `--t4-sq-dir` |
| t4 inputs: `t4_raw.jsonl` at `v0.42-acquisition-locked`; coded tables, `v42_brand_table.csv` at `v0.42-scoring-locked` (31c64c6) | exist | `--t4-dir`, `--t4-brand-table` (gate G3) |
| Availability record `osf/v45/data/t5_availability_v0_45.json` | **Wed 12/2** (LOCK_STEPS 9) | `--collect` refuses without it |
| v1.14 Stage 2 output (Ranking `H3_Retest_Reliability`) | about Mon 12/7 | `--ranking-stage2` (else Ranking = pending) |
| Grounding at both waves (v1.13 score at t4; v1.22's G\*_t5) and v1.13's gate state | G\*_t5 about Sun 12/6 | `--component Grounding=T4,T5,GATE` (else NOT MEASURED) |
| This pipeline merged into the scoring tree (step 7) | rehearsal branch | fill, charts, brief |

**Live risk for Dec 2:** the Nov 27 runner noted `gpt-6-astra` gone from OpenAI's models page (STATUS, Nov 27, #76
pre-collection). A model missing from a list page is not, by the prereg's rule 1 (§4.3), unavailable; it is if its
calls fail, it is retired, or MC_Served shows a redirect. If the replacement rule fires, the stability tests run on a
reduced panel and `H_Stab_Consistency` is UNDETERMINED (rehearsal case C).

## 1. The day, in order (t5 window opens Thu 12/3 06:00 UTC = 00:00 CT)

Steps 1 to 4 are LOCK_STEPS 10 to 13, unchanged; the rest is new.

| # | Step | Who / gate | Machine time (rehearsal) |
|---|---|---|---|
| 1 | Collection `acquire_v0_45.py --collect` under caffeinate (LOCK_STEPS 10); re-run pass (11) | runner; $80 / projection pauses need Pablo's OK | t4 took 02:57 to 09:50 UTC (about 7 h); not rehearsed |
| 2 | **Data lock:** tag `v0.45-acquisition-locked`, push (LOCK_STEPS 12) | **push = Pablo's gate** | seconds |
| 3 | Coding with the J1 winner: `code_t5_v0_45.py --code osf/v45/data/t5_raw.jsonl osf/v45/data/coded --judge claude-sonnet-5-5` (72 small paid judge calls inside the $2.50 reserve); commit tables + log | runner | rehearsal coded 876 synthetic calls with a stubbed judge in < 1 s; the real judge calls add minutes |
| 4 | Primary scoring once: `score_v0_45.py --run --t4-dir T4 --t4-brand-table v42_brand_table.csv --j1 osf/v45/data/judge_parity_J1_v0_45.json [--ranking-stage2 F] [--component Grounding=T4CSV,T5CSV,GATE]`; commit `osf/v45/v45_verdicts.json`, `v45_unit_table.csv`; tag `v0.45-scoring-locked` | runner; tag push = Pablo's gate | 25 to 50 s per case at 10,000 draws (A 50 s incl. S-Q; G 104 s) |
| 5 | **S-Q sensitivity** (DEVIATIONS Entry 2, after the primary run, same inputs): `python3 osf/v45/sensitivity/quotes_v0_45.py --t5 --t4-dir T4 --t4-sq-dir osf/v45/sensitivity/t4_SQ --j1 osf/v45/data/judge_parity_J1_v0_45.json [same --ranking-stage2 / --component]`; commit `osf/v45/sensitivity/out/` | runner | included in step 4's time (rehearsal ran it right after) |
| 6 | **NEW: tag `v0.45-scored`** on the commit of step 5 (holds `osf/v45/data/coded/`, `t5_raw.jsonl`, `v45_verdicts.json`, `v45_unit_table.csv` and `sensitivity/out/`). No runbook made it before; AIAS 4.0's CONFIG and this explorer reader (`T5_REF`) read it. Push. | **coordinator creates; push = Pablo's gate**. Not created in this rehearsal. | seconds |
| 7 | Merge the pipeline: `git -C ~/aias/_worktrees/v0.45 merge --no-ff rehearsal-t5` after removing `rehearsal/` from the merge (or cherry-pick the pipeline commit only); it adds files only, touches no locked file (check `git diff --stat v0.45-scored HEAD -- osf/`) | runner | seconds |
| 8 | Facts file `papers/v0_45/facts.json`: `MONTH` ("December 2026"), `DEPOSIT` ("ec6wh/v45"), `G2` (one sentence from the locked test re-run: `python3 osf/v45/scripts/tests/run_all_v0_45.py`, expect 67 of 68 with the one known post-lock failure `test_judge_and_parity_refuse_before_lock`, DEVIATIONS Entry 1), `DEVIATIONS` (titles of any entry after Entry 2), `BUDGET_EVENTS` (every budget pause and stop from the collection log, in words, `[]` if none; required: `budget_v0_45.Ledger` writes only approvals to `t5_budget_state.json`, which the fill also reads) | runner | 8 s (the test run) |
| 9 | Charts: `python3 scripts/build_charts_v45.py` (fig 1 Presence t4 vs t5, fig 2 within vs cross-wave runs, brief fig) | runner | 1 to 6 s |
| 10 | Fill: `python3 papers/v0_45/fill_paper_v0_45.py --facts papers/v0_45/facts.json` (refuses: synthetic verdicts, wrong prereg tag, tag missing, anchor not naming the tag's commit, G1 or G3 not passed, no S-Q comparison). Prints the cases; writes the draft and its provenance (about 210 numbers traced) | runner | < 1 s |
| 11 | Paper PDF: `python3 scripts/build_paper_v0_45.py` (pandoc + xelatex + Carlito; 11 to 13 pp in the rehearsal) | runner | 1 to 12 s |
| 12 | Brief PDF: `AIAS_ROOT=$PWD python3 reports/build_brief_v0_45.py` (TS-BR-v0.45-r1, Tier 3, 2 pp; digit audit; Disclosures; no employer name) | runner | about 1 s |
| 13 | **Page-by-page look** at both PDFs (`python3 rehearsal/scripts/sheets.py PDF OUT TAG 70 2`), CLAUDE.md pre-flight | runner | 2 to 7 s to render; reading is the cost |
| 14 | Hand-written copy (section 4 below) and the voice check: `python3 rehearsal/scripts/public_lines_t5.py OUT.txt && python3 ~/aias/_worktrees/_runner_tmp/voice/voice_check.py --strings OUT.txt` (0 HARD on the rehearsal templates) | runner drafts, **Pablo's voice pass** | |
| 15 | Fable template review (section 5; review of 11/30 applied in r1: drift PARTIAL split on p, HOLD_MOVED_OPEN brief variant, budget/gap/Ranking-SHA/reduced-panel slots, S-Q in the abstract; fill tests 14 of 14) | **Pablo's gate** | |
| 16 | Commit PDFs, figures, draft + provenance; register TS-BR-v0.45-r1 in the report catalogue | runner | |
| 17 | OSF deposit `ec6wh/v45/` (paper, brief, data, coded, verdicts, unit table, S-Q, figures, provenance) and SHA-256 verify | **Pablo's gate** (control chat upload rule) | |
| 18 | Website (section 3) | push to main = **Pablo's gate** | about 6.5 min of machine time |
| 19 | SSRN: paused (CLAUDE.md, Nov 11); skip | | |

**Machine time from the data-lock tag to a website branch that passes every check: about 10 minutes** (scoring and
S-Q under 2 min; charts, fill, paper, brief under 30 s; site hand-off, two builds and the fixtures about 15 s; vitest
4 s; build 8 s; check:launch 1 s; Playwright 334 s on the private port, 4.3 min on the second run). The site fixture
counts took two Playwright rounds in the rehearsal; with both fixture scripts as they now stand, one round should do. Coding with the real judge, the page check,
the hand-written copy, the review and Pablo's gates come on top.

**Decision before step 4 (Pablo):** `score_v0_45.py --run` scores **once** and refuses to run again. Ranking
(v1.14 Stage 2, about Dec 7) and Grounding (v1.22 G\*_t5, about Dec 6) can only enter the verdicts file through that one
run. Options: (a) score on data-lock day with Ranking "pending" and Grounding "not measured", ship within hours, and
carry both later by a dated addendum (the fill handles PENDING); (b) wait for Stage 2 and G\*_t5, about four days.
"Within hours of data lock" needs (a).

## 2. Rehearsal record (synthetic)

Cases, each scored at the pre-registered 10,000 draws with the locked scorer and S-Q, then charts, paper, brief:

| Case | Built to show | H_Stab_Presence | H_Stab_Consistency | H_Stab_Drift | H_Stab_Search_Presence | Headline class | Paper pp |
|---|---|---|---|---|---|---|---|
| A | stable; Grounding leg active (gate MARGINAL); curly quotes in t5 | CONFIRMED | CONFIRMED | CONFIRMED | CONFIRMED | HOLD | 13 |
| B | drift (45% kept); Grounding gate FAIL | PARTIAL | FALSIFIED | FALSIFIED | PARTIAL | PARTIAL | 13 |
| C | gpt-6-astra lost at t5 | CONFIRMED (reduced panel) | UNDETERMINED | CONFIRMED (400 splits) | CONFIRMED | HOLD | 12 |
| D | search-on runs 2-3 not sent (budget stop) | CONFIRMED | CONFIRMED | CONFIRMED | UNDETERMINED | HOLD | 13 |
| E | noisy runs (sd 2.6) | PARTIAL | FALSIFIED | UNDETERMINED (noise floor) | PARTIAL | PARTIAL | 13 |
| F | strong drift (10% kept) | FALSIFIED | FALSIFIED | FALSIFIED | FALSIFIED | BROKE | 13 |
| G | mild drift (80% kept); curly quotes everywhere | CONFIRMED | PARTIAL | PARTIAL | CONFIRMED | HOLD_MOVED | 13 |
| H | two models lost | UNDETERMINED | UNDETERMINED | UNDETERMINED | UNDETERMINED | UNDET | 12 |

S-Q left every label the same in all eight cases (A: 55 cells changed, G: 76); the coding-sensitive wording is covered
by the fill tests only. Tests: locked v0.45 suite 67 of 68 (the known post-lock failure); fill tests 5 of 5 (every
alternative of every template switch reached; Results numbers traced; real mode refuses synthetic verdicts; employer only
in Declarations; brief text has every class and no verdict words). Voice: 0 HARD over 138 template lines (paper
prose, brief text, plain-summary drafts are checked on the day). A sixth class, HOLD_NODRIFT (Presence CONFIRMED, drift
UNDETERMINED), was added during the rehearsal and built once from case A with the drift label overwritten
(`rehearsal/scripts/mutate_case.py`; labels only, so its numbers contradict the label by construction).

## 3. Website (rehearsed on `rehearsal-site-t5`, case A)

```
cd <site worktree on a branch from latest origin/main>; export PATH=~/aias/_worktrees/_node/node-v24.11.0-darwin-arm64/bin:$PATH
npm ci --include=dev && npm run build                    # once before the hand-off (methodology_data reads src/generated)
git cherry-pick 1e0cdfd                                  # only if the Dec month is not on main yet (MONTHS ValueError otherwise)
zsh <research>/rehearsal/scripts/site_chain_t5.sh <site> <scored dir> <log> 4411
```
`site_chain_t5.sh` runs `wire_site_t5.py` (PDFs to `public/files/papers/v0_45_paper.pdf` and
`public/files/briefs/TS-BR-v0.45-r1.pdf`; DATA entry, type Consistency and Interactive as v0.42; abstract; plain
summary; LEDGER row with the four H_Stab tests; explorer reader `v45()` in `scripts/explorer_fixtures.py`,
`PLAIN['v0.45']` and ORDER in `scripts/explorers.py`, the fixture and `content/explorers.json`), then
`methodology_data.py --src` / build / again, `site_fixtures_t5.py` (unit counts) and `site_e2e_fixtures_t5.py` (Playwright
counts), vitest, build, check:launch, Playwright on a private port. On the real day drop `--synthetic` and the `--t5-dir`
it implies: the reader then reads `osf/v45/sensitivity/out/coded_t5` and `osf/v45/data/t5_raw.jsonl` at tag
`v0.45-scored` with `git show` (the S-Q coding, as the v0.42 explorer shows the corrected counts: **Pablo's call**,
default kept from v0.42).

Results on case A:
- First pass: vitest 343 of 344 (the only failure: the explorer fixture's source line starts with the SYNTHETIC prefix,
  so the source-line regex fails; on real data it starts "AIAS v0.45 (osf/v45" and matches); build OK (84 pages, 2,232
  links and assets, held-study check clean); check:launch OK; Playwright 654 passed, 203 skipped, 28 failed: every
  failure was a count the new study moves (58 → 59 studies, 107 → 109 PDFs, Interactive 11 → 12, Spirits 12 → 13,
  ledger 165 → 169) plus `shift-levels.spec.ts` (fails on clean main too: the favicon 404 the AIAS 4.0 rehearsal
  recorded). `site_e2e_fixtures_t5.py` was written from these.
- Second Playwright run (after the e2e counts): 672 passed, 203 skipped, 10 failed: 9 were three more counts (briefs
  9 → 10, Methodology ledger rows 34 → 35, Interactive cards 11 → 12; now in `site_e2e_fixtures_t5.py`) on three
  viewports, 1 was `shift-levels.spec.ts` again (a different Shift test than in run 1: the known favicon 404, flaky).
  Targeted re-run of the three specs: 9 of 9 passed. Final vitest: 343 of 344 (only the SYNTHETIC source-line test).
- Screenshots at 1280 and 390 px (`rehearsal_shots_t5.mjs`, untracked in the site worktree): study page with its
  explorer, Studies and Methodology; no page scrolls sideways; each page logs one local 404 console error (as in the AIAS
  4.0 rehearsal). On the desktop explorer the group label runs under the "3 of 3 models" squares for long group names;
  v0.42's page uses the same labels and template (not changed here).
- Found during the hand-off: the plain "found" line has a 160-character limit (`plain.test.ts`); the drafts are now under
  125 so the SYNTHETIC prefix fits. The Methodology timeline needs Dec (`1e0cdfd`, not on main on 11/30).
- Counts are computed from the verdict file (`CLASS` of `methodology_data.py`), never typed. Base numbers are main's on
  11/30; pass `--base-*` if another study ships first (v0.40 launch, AIAS 3.0 and the Preview may).

Not done in the rehearsal (hand edits, CLAUDE.md step 7): keeps-up copy (Home findings and common questions, Methodology
score status and "What comes next", The idea, About), Claims Register rows (one per new line and one for the explorer
labels), the report catalogue entry and the OSF links (`osf`, `paperOsf`, `briefOsf`) in the DATA entry after the deposit.

## 4. Copy still written by hand on the day

- `found` and `short` (plain summary): drafts by class in `wire_site_t5.py`; rewrite from the published abstract in
  Pablo's voice (2 to 4 sentences for `short`, at most 160 characters for `found`).
- Brief: title, standfirst, findings and "what it means" are drafts per class in `reports/brief_v0_45_content.py`.
  The UNDET class has no usable front page (two "n/a" numbers and an empty chart, case H): use a text-only note or no
  brief (Pablo's call).
- Paper Discussion: one paragraph per class plus one per Consistency outcome; read it against the numbers.
- Explorer `collected` date and note in `PLAIN['v0.45']` (the rehearsal wrote "December 2026").
- Keeps-up lines and their Claims Register rows (section 3).

## 5. What the Fable template review should look at (not run here)

1. The paper template's alternative sentences, class by class (`papers/v0_45/v0_45_paper_template.md`), against the
   prereg §2 verdict rules: especially HOLD_MOVED (Presence CONFIRMED with Drift PARTIAL or FALSIFIED) and the PARTIAL
   wording "fell between the pre-registered bars ... so the confirmation rule ... was missed" (it also covers rho ≥ 0.70
   without significance).
2. Whether the abstract should name the Ranking and Grounding outcome when they are pending (option (a) above).
3. The six-parts table wording for "descriptive only" (gate FAIL) and "pending".
4. The brief (all five classes): no hypothesis labels, managerial register, the three numbers and their source lines,
   the Disclosures COI wording (Denon named; Cheil/Iris brands listed; employer not named).
5. The disattenuated rho\* column: it can exceed 1 when rel3 is low (case E: 1.062); a footnote may be needed.
6. Jaccard of cited domains when a model has no search-on answer at one wave (prints 0.00 with a note).
7. COI paragraph: copied from the t4 paper (t4-paper, 023f1be wording) with its "---" dashes replaced by parentheses
   and t4 → t5; check it against the current standard text.
8. The reference to v0.42 (2026e) uses the t4 template's title; check the published title of paper r2.
9. Synthetic-only artefacts that must not survive: banners, `CASE_ID`, the watermark (all switched by the synthetic flag).

## 6. Known gaps and calls for Pablo

- Tag `v0.45-scored` (step 6) and its relation to `v0.45-scoring-locked` (LOCK_STEPS 13.2): two names, two commits in
  this runbook. One name on one commit also works if S-Q is committed with the primary outputs.
- Option (a) or (b) for Ranking and Grounding (section 1).
- Tier: CLAUDE.md lists "t4 wave" under Tier 1 Flagship and does not name t5. This rehearsal built the 2-page brief
  (step 7: a public study without a full report ships with its brief). A Tier 1 report like t4's would need its own
  builder (t4-paper's `build_report_v42_tier1.py` pattern) and a cover image.
- Explorer for a Consistency-type paper: the explorer rule excludes Consistency papers, but v0.42 (type Consistency) has
  one; v0.45 follows v0.42. If a model is lost at t5 (case C), `v45()` stops ("needs its own explorer rule").
- S-Q or primary coding for the explorer counts (section 3).
