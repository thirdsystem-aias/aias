# AIAS 3.0 (Coverage) release: ship-chain runbook

Rehearsed Sun 2026-11-29, 22:43 to 23:13 CT, by lane C of the AIAS runner, on SYNTHETIC AIAS 6.0 Preview inputs. Nothing was scored on real post-lock data. Nothing was published or uploaded to OSF, no paid call was made, and nothing was pushed to main.

- **Research repo:** `rehearsal-aias-3.0`, pushed. The builder fixes are also on `aias-3.0-draft` as separate local commits: fa2f107, 4fc4662, 5c6fe4b and 4cc543d.
- **Website repo:** `rehearsal-site-aias-3.0`, rebased on origin/main bcc78dc, kept local. A branch push builds a Vercel preview, and this branch carries SYNTHETIC PDFs. The one site fix, 3238dc3, is also on `site-aias-3.0-draft` as local commit 94e0ea4.

Times are wall clock on the Mac, from `rehearsal/times.tsv`. Logs and PDFs are in `~/aias/_worktrees/_runner_tmp/r1129_laneC/`.

## 0. Inputs: what is done, and the one thing still to come

The only data input still missing is **I3, the AIAS 6.0 Preview's results file**: `osf/aias_6_0_preview/outputs/results_aias_6_0_preview.json`. It's written once by `score_aias_6_0_preview.py --run` (locked scorer 598990b) at the Preview's data lock, about Fri 12/4 to Sat 12/5. G3, the class and every sentence that depends on them come from it.

| Input | State | Where | Fills |
|---|---|---|---|
| I0 release pre-registration | done | tag `aias-3-0-prereg-r1`, commit 2545427; anchor json at f19d7a1 | PREREG_TAG, PREREG_COMMIT, PREREG_DATE |
| I1 calibration | done, run once | `osf/aias_3_0/outputs/aias_3_0_calibration.json` at 776099b (`score_aias_3_0.py --calibration --sq-ref 779da4c`) | CAL_* |
| I2 dissociation | done, run once (G3 "not issued" inside it) | `aias_3_0_dissociation.json`, `aias_3_0_profile.csv` at 776099b | DIS_*, SENS_*, G2 = CONFIRMED |
| I3 Preview results | **pending: the only wait** | the Preview's scoring branch; read by `datalock_aias3.py --preview-ref` | CLASS, CLASS_G3, HEADLINE, REPORT_HEADLINE, DIS_PREVIEW_SENTENCE, REPORT_PREVIEW_SENTENCE, DIS_PREVIEW_POINTER, CLASS_PROVISO, REPORT_PROVISO, CLASS_STATUS_INTRO, CLASS_STATUS_45, CLASS_LIMIT |
| I4 Coverage retest | never in 3.0 (rule W3, D2) | - | RETEST_RHO/N/DAYS stay empty by rule (no template uses them); RETEST_SENTENCE is W3's fixed text |
| I5 S-Q | done | `osf/methodology/v1_12/sensitivity/sq_record_v1_12.json` at 779da4c | APOS_SENTENCE, SQ_* |
| I6 predictive leg | amendment done (2026-11-27); the result comes no earlier than 2027-03-12 and is never part of 3.0 | `osf/v43/prereg/AMENDMENT_v0_43_coverage.md` | PRED_SENTENCE (W4), PRED_AMENDMENT_DATE |
| I7 t5 | not read by the release (pre-registration section 9) | - | - |
| I8 build facts | made by the chain itself | the built PDFs, `site_aias3.py` | DATA_LOCK_TAG, PAPER_STATUS_LEAD, PAPER_PAGES, REPORT_PAGES, REPORT_CODE, REPORT_FILE, COVER_IMAGE, ABSTRACT_VERBATIM, PLAIN_FOUND, PLAIN_SHORT |

## 1. Before the day (once)

1. **Done Mon 2026-11-30 (1:06 am run): print file restored, test_library_v2_ids_resolve passes, hash 10429592...254a.** Kept for the record: **Restore the cover's print file.** Put `~/aias/Try system book/photo_library_ai/selected/print/AIAS-3.0-curved-slats.png` back. Its SHA-256 should be 10429592...56254a, the brand file's `sha256_print`. A copy with that hash is at `~/aias/_worktrees/_runner_tmp/r1129_print_restore_test/AIAS-3.0-curved-slats.png`.
   - Why it's missing: every pre-lock report build before fa2f107 deleted it. The rehearsal's own baseline build did so again at 22:47.
   - The rehearsal used a copy through `TS_LIBRARY_DIR`. Until the file is back, `reports/tests/test_ts_layout.py` fails and a final report can't build.
2. **Pablo's calls:**
   - The report code. The default is `TS-SY-AIAS3.0-r1`.
   - Done: the Entry 3 draft was filed as DEVIATIONS Entry 4 (7c3cbfd) and the class-B HEADLINE note as Entry 5 (8d4cccf), both on aias-3.0-scorer and merged into aias-3.0-draft (d46d714, aefafdf, Mon 2026-11-30). Entries 1 to 5 are now on the draft branch, so DEVIATIONS_COUNT and DEVIATIONS_LIST read them. Earlier text: Go or no-go on DEVIATIONS Entry 3. The draft is at `_runner_tmp/r1128_laneA/DEVIATIONS_entry3_DRAFT.md`. If he approves it, commit it first so that DEVIATIONS_COUNT and DEVIATIONS_LIST read it.
3. **Website, the MONTHS fix:** merge 3238dc3 (`'Dec'` in `MONTHS`, `scripts/methodology_data.py`). Without it, any December study stops the build, and the Preview hits this too. A 2027 study needs a year there as well.

## 2. Research repo (a worktree on the release branch, never the main tree)

```
cd ~/aias/_worktrees/aias-3.0-draft            # or the release branch cut from it
PY=~/aias/venv/bin/python
PYTHONDONTWRITEBYTECODE=1 $PY papers/aias_3_0/tests/test_tokens_aias3.py   # 3.3 s, 26 tests
$PY papers/aias_3_0/values_aias3.py                                         # 0.2 s, pre-lock values (inputs unchanged)
$PY papers/aias_3_0/datalock_aias3.py --preview-ref <REF>                   # 0.8 s -> osf/aias_3_0/outputs/aias_3_0_values.json
#   commit the values file, then tag aias-3-0-data-locked (pushing the tag is Pablo's gate)
$PY papers/aias_3_0/build_aias3.py --mode final --out <DIR>/paper --pdf     # 2.2 s, 19 pp in the rehearsal
AIAS_ROOT=$PWD $PY reports/build_report_aias3.py --mode final --out-dir <DIR>/report --code TS-SY-AIAS3.0-r1   # 0.8 s, 14 pp
$PY papers/aias_3_0/site_aias3.py --values osf/aias_3_0/outputs/aias_3_0_values.json --paper-dir <DIR>/paper --report-dir <DIR>/report --out-dir <DIR>/site   # 0.1 s
```

**What `<REF>` is, and what `datalock_aias3.py` checks**
- `<REF>` is the commit on the Preview's scoring branch that adds its results file.
- The script refuses a ref without that file, and a file marked SYNTHETIC or DRY_RUN.
- It checks that `score_aias_3_0.py` is the same blob that ran at 776099b.
- It refuses to overwrite the values file.

**Outcomes that need a person**
- **Exit code 3 means class C.** Drafting pauses, both builders refuse, and Pablo gets the one-page options memo (pre-registration section 6.2). Rehearsed: G3 NOT DISTINCT gave class C, and both builds refused.
- **Class B needs Pablo's reading before drafting goes on.** The locked B row prints "partly separable from the two together (R_adj = …)". With G2 CONFIRMED and G3 PARTLY DISTINCT, the script puts in the release's own R_adj (0.000). The headline then says "partly separable ... (R_adj = 0.000)". Whether the Preview's I-test R_adj belongs there instead is a wording call, and the script doesn't make it.
- **If the Preview's file doesn't exist at the data lock,** run the script without `--preview-ref`. G3 stays "not issued", the class stays A as at the runs, and the dated addendum of section 11.4 follows before the paper lock.

**Other notes**
- Charts don't depend on the data lock. `scripts/build_charts_aias3.py` takes 0.8 s and gives the same content; only each PDF's CreationDate changes.
- Look at every page of both PDFs (`pdftoppm -r 70 -png`, or `rehearsal/scripts/sheets.py`). CLAUDE.md requires this before commit, tag or deposit.

## 3. Website repo (a worktree on a branch rebased on the latest origin/main)

```
export PATH=~/aias/_worktrees/_node/node-v24.11.0-darwin-arm64/bin:$PATH
npm ci --include=dev                                        # 3 s (warm cache)
cp <DIR>/paper/aias_3_0_release_paper.pdf public/files/papers/
cp <DIR>/report/TS-SY-AIAS3.0-r1_named-in-which-situations.pdf public/files/reports/
# Under 1 s with rehearsal/scripts/wire_site.py and site_fixtures.py:
#   - DATA entry (studies_entry of <DIR>/site/aias-3-0.filled.json, with found/short/ind) at the front of DATA in boards/Studies.dc.html
#   - 'AIAS 3.0': 'aias-3-0' in SLUGS in BOTH boards/Studies.dc.html and scripts/convert-boards.mjs
#   - {found, short, ind} in content/plain.json
#   scripts/studies_plain.py is a stale Nov 9 one-off and fails on today's board: don't use it
python3 scripts/abstracts.py            # 3 s; system python3 (has pymupdf; ~/aias/venv does not)
#   keep only its AIAS 3.0 entry and restore the rest from HEAD (see below)
# Fresh worktree only: src/generated/studies.json must exist before methodology_data.py:
git stash; npm run boards; git stash pop      # 1 s
#   then in scripts/methodology_data.py: PART_BY_ID 'AIAS 3.0': 'coverage', and the PARTS row
#   ('coverage', 'Coverage', 'AIAS 3.0', 'Published', ...)
python3 scripts/methodology_data.py     # under 1 s
npm run boards                          # 1 s
git rm content/pending/aias-3-0.json content/pending/aias-3-0.prelock-filled.json
#   the voice test flags the em dashes of the locked class-A headline in the pending copy;
#   it already fails on site-aias-3.0-draft
PW_CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" zsh ~/aias/_worktrees/_runner_tmp/r1129b/site_checks.sh <worktree> <log>
```

`scripts/abstracts.py` rewrites all 57 abstracts and damages eight of them: v0.46, v1.19, v1.12, v0.42, v1.10, AIAS 2.0, v1.9 and v0.41. The damage is curly apostrophes and a page number ("25") at the start of v0.46's abstract. That's why only the AIAS 3.0 entry is kept.

**Fixtures to update** (all mechanical, all done in the rehearsal):
- `tests/unit/pages-nov9.test.ts`, `plain.test.ts` and `tools.test.ts`: 57 studies become 58, and the Spirits list gains AIAS 3.0.
- `tests/unit/methodology.test.ts`: Coverage goes from Planned to Published, its version becomes AIAS 3.0, and Coverage's papers gain AIAS 3.0.
- `tests/e2e/site.spec.ts`:
  - PDF links go from 105 to 107.
  - Each "Showing N of 57" becomes "of 58".
  - The Spirits filter goes from 12 to 13 rows, and the feed and card counts become 58.

**Still to do by hand on the day** (each needs words in Pablo's voice, or a call):
- **The plain `short` line.** The draft has six sentences, and the site's test allows two to four. Rewrite it from the published abstract; the rehearsal kept only the draft's first paragraph. Run `voice_check.py --strings` on every new line (0 HARD).
- **Keeps-up copy.**
  - Methodology: "Coverage is not yet part of the score", "Two scores so far", the glossary and the versions list.
  - Home (status line and findings), The idea, About, the tools and the sample diagnostic.
  - The status line in `claude/messaging-standard.md`, and the tests that quote that copy.
- **LEDGER rows** for the release's verdict files: `methodology_data.py --src` with the verdicts folder. CANDIDATE COMPOSITE is a new word for CLASS.
- **Claims Register rows.**
- **Explore pages** (AIAS standings, brand lookup), if Coverage should show there. That needs `explore_data.py` support for a third score.
- **No study explorer and no brief.** AIAS 3.0 is a Synthesis study, so it gets no study explorer (claude/study-explorers.md). It has a full report, so it gets no two-page brief (CLAUDE.md step 7).
- **Pablo's gates:** the OSF deposit, the push to main, and the Fable review (about 12/12 to 12/14).

## 4. Measured times (rehearsal, scenario A, class A)

| Step | Time |
|---|---|
| token tests | 3.3 s |
| pre-lock values | 0.2 s |
| data lock (G3, class, values file) | 0.8 s |
| paper, final (pandoc + xelatex), 19 pp | 2.2 s |
| report, final (ReportLab two-pass), 14 pp | 0.8 s |
| build facts + site content | 0.1 s |
| site wiring + abstracts + boards + methodology data | about 6 s |
| site checks: vitest (323 tests) | 1.3 s |
| site checks: build (84 pages) + check:launch | about 5 s |
| site checks: Playwright, 876 tests in 3 viewports | 7.5 min (459 s for the whole check run) |
| re-run of the failed Playwright groups after the fixture updates | 54 s |
| study page screenshots (1280 and 390 px) | 15 s |
| looking at 33 PDF pages and the screenshots | by eye, a few minutes |

**Machine time** from the Preview's results file to a website branch that passes every check: about 9 minutes, almost all of it Playwright. The hand-written items above come on top. Nothing in the chain forces a wait beyond the Preview's results file and Pablo's gates.
