# AIAS 4.0 (Grounding) release: ship-chain runbook

Rehearsed Sun 2026-11-29, 23:20 CT, to Mon 11/30, 00:30 CT, by lane G of the AIAS runner, on SYNTHETIC inputs in the real schemas. No release statistic was computed on real data. Nothing was published, uploaded to OSF, paid for, or pushed to main. The locked pre-registration (tag `aias-4-0-prereg-r1`, lock commit fffb9f8, anchor 2334c05) was not edited.

The release runs only if v1.22's completion rule GB returns PASS (about Sun 12/6). With FAIL, MARGINAL or UNDETERMINED, the scorer refuses every mode at MQ_Gate (rehearsed: three refusals, nothing written but the MQ_Concurrent records). Then the not-run note of pre-registration section 1.4 goes into `anchor/DEVIATIONS.md` within a day.

**Branches**
- `aias-4.0-scorer-fix`: from 513e4f7, five commits (N27 to N30 and PREREG_COMMIT), pushed.
- `rehearsal-aias-4.0`: the lock (2334c05), the scorer fix merged in, and the builder commits; pushed. This folder lives there.
- `aias-4.0-draft`: carries the same builder and write-up commits, cherry-picked; pushed.
- `rehearsal-site-aias-4.0`: website, local only. It has no upstream and SYNTHETIC PDFs; never push it.
- `site-aias-4.0-draft`: local, plus the MONTHS fix (4064308, a cherry-pick of 1e0cdfd).

Times are wall clock on the Mac, from `rehearsal/times.tsv`. Logs, values files and PDFs are in `~/aias/_worktrees/_runner_tmp/r1129_laneG/`.

## 0. Inputs and where they come from on the day

| Input | Real-day source (ref read by the scorer) | State | Rehearsal stand-in |
|---|---|---|---|
| Lock | tag `aias-4-0-prereg-r1` (fffb9f8), anchor and manifest at 2334c05 | done | the real lock passes MQ_Lock read-only (`rehearsal/scripts/check_real_lock.py`) |
| GB, HB1 to HB4, G\*_t5 | `v1.22-stage1-scored`: `outputs/stage1/v122_stage1.json`, `g_star_t5_v1_22.csv` | about Sun 12/6 | the v1.22 rehearsal's out/PASS and out/FAIL files, unchanged |
| t5 P, phi, partition, pi, coded t5 Phase B, raw | `v0.45-scored`: `osf/v45/v45_unit_table.csv`, `osf/v45/data/coded/v19..v23_phase_b.csv`, `osf/v45/data/t5_raw.jsonl`, `osf/v45/v45_verdicts.json` | t5 from Thu 12/3 06:00 UTC, scored about 12/5 to 12/6 | the `score_v0_45` columns; coded tables; raw calls with served-ID mismatches |
| AIAS 3.0 score set, class, W1 | `aias-3-0-data-locked`: `osf/aias_3_0/outputs/` (SHA-256 pinned to 776099b) and `aias_3_0_values.json` (W11) | right after the Preview's data lock | synthetic profile, calibration and dissociation; values file in 3.0's schema (class A) |
| Preview rows for G | `aias-6-0-preview-data-locked`: `results_aias_6_0_preview.json` | about Fri 12/4 to Sat 12/5 | the Preview's own locked `structure()` on synthetic scores (G MARGINAL, descriptive rows) |
| G\*_t4, D_b, classes, t4 raw and coded, v1.12 table, S-Q tables, locked code | 07d0e6c, v0.42 tags, 949be61, 47f1748, 779da4c | all exist; headers, hashes and blobs check (`rehearsal/scripts/check_real_inputs.py`, no values read) | the scorer tests' generators, with the real 112 unit keys |

**What no record creates yet:**
- **Tag `v0.45-scored`.** The CONFIG reads it, but neither `LOCK_STEPS.md` nor any runbook makes it. Tag v0.45's scored commit with that name, or point CONFIG at the commit.
- **The scored commit's contents.** It must contain `osf/v45/data/coded/` and `t5_raw.jsonl`. N27 reads both; LOCK_STEPS 13.1 commits the coded tables.

## 1. Before the day

1. **Run branch.** Score from a tree that holds the lock's anchor and manifest (N28). For example: a branch from 2334c05 with `aias-4.0-scorer-fix` merged in (rehearsal-aias-4.0 minus `rehearsal/`). The scorer reads every input with `git show` from the repository, so the branch only needs the lock files and the scorer.
2. **DEVIATIONS entry, before any statistic (Pablo's call).** N27 to N30 changed the scorer after the lock. N27 to N29 are interface fixes, but every real run would otherwise halt, refuse or misread. N30 changes which candidates can be selected. Append one dated entry naming them; DEVIATIONS may only grow, and MQ_Lock allows that.
3. **Q4, decide before the runs.** v1.22's Stage 1 writes G\*_t5 but no per-unit g and o at t5.
   - Without them, N30 makes the four G\* SHRINK candidates "not computable". Section 4.5 then selects among the FLOOR candidates only.
   - With them, all eight count: the v1.22 lane would write a g/o file, and you would set `CONFIG["v1.22"]["g_stats_t5"]`.
4. **U4 guard.** `--dissociation` refuses a U4 count other than 32 until DEVIATIONS carries a line "U4 = n" (N24).
5. **Concurrency.** MQ_Concurrent refuses beside `acquire_v*.py`, a judge run, v1.22's re-audit or another `score_aias_*`. v1.21's paid judge run starts Mon 12/7 06:00 UTC, so run before then or in a gap.
6. **Cover print file.** Keep `AIAS-4.0-concrete-terraces.png` in `photo_library_ai/selected/print/`. Its SHA-256 was unchanged across every rehearsal build, starting 2c757711b3adf5e6.
   - `AIAS-3.0-curved-slats.png` is still missing there (the 3.0 lane's item). Until it's back, `reports/tests/test_ts_layout.py` fails `test_library_v2_ids_resolve`.
   - `test_small_print` fails to import `sample_small_print`, and does so on aias-3.0-draft too.

## 2. Research repo

```
cd <run branch worktree>; PY=~/aias/venv/bin/python; export PYTHONDONTWRITEBYTECODE=1
$PY osf/aias_4_0/scripts/tests/test_score_aias_4_0.py          # 21 s, 53 tests (the real-lock test runs where 2334c05 is present)
$PY osf/aias_4_0/scripts/score_aias_4_0.py --calibration       # 38 s at 10,000 draws
$PY osf/aias_4_0/scripts/score_aias_4_0.py --dissociation      # 10-15 s
$PY osf/aias_4_0/scripts/score_aias_4_0.py --class             # 0.3 s; exit 3 = refused, 2 = halt
#   commit osf/aias_4_0/outputs/, tag aias-4-0-data-locked (pushing the tag is Pablo's gate)
$PY papers/aias_4_0/datalock_aias4.py                          # 0.1 s -> outputs/aias_4_0_values.json; exit 3 = class C
$PY papers/aias_4_0/datalock_aias4.py --facts FACTS1.json --update osf/aias_4_0/outputs/aias_4_0_values.json
#   FACTS1: MONTH, DEPOSIT, PART_REFS, REPORT_CODE, COVER_IMAGE (see section 4)
$PY scripts/build_charts_aias4.py                              # 1 s: reports/figs/aias4/ (paper 2, report 4)
$PY papers/aias_4_0/build_aias4.py --mode final --part grounding --out <DIR>/paper --pdf     # 2 s, 12 pp
AIAS_ROOT=$PWD $PY reports/build_report_aias4.py --mode final --out-dir <DIR>/report         # 0.8 s, 13 pp, pre-flight PASS
$PY papers/aias_4_0/site_aias4.py --values osf/aias_4_0/outputs/aias_4_0_values.json --paper-dir <DIR>/paper --report-dir <DIR>/report --out-dir <DIR>/site   # 0.1 s
```

The rehearsal ran the same commands on a scratch repository (`rehearsal/scripts/rehearse_scorer_aias4.py CASE OUT --seed N`, then `rehearsal/scripts/chain_aias4.sh`) with `--synthetic`, `--root` and `--fig-dir`. Every output stayed outside the repository.

Cases run:
- **A** (seed 6): class A, 32 brands on all four.
- **U** (seed 3): class U, the `[cause]` slot filled, "21 brands in 3 categories ...".
- **C** (seed 24): a Preview row at |ρ| ≥ 0.50. The data lock exits 3 and writes no headline; the report refuses; the paper stops on the missing HEADLINE.
- **FAIL**: GB = FAIL; every mode refused.

Look at every page of both PDFs (`rehearsal/scripts/sheets.py PDF OUT TAG 90`; CLAUDE.md requires this before commit, tag or deposit).

## 3. Website repo (a worktree on a branch from the latest origin/main)

```
export PATH=~/aias/_worktrees/_node/node-v24.11.0-darwin-arm64/bin:$PATH
npm ci --include=dev; npm run boards                                   # 3 s + 1 s (generated studies first)
git cherry-pick 1e0cdfd                                                # MONTHS gains Dec + timeline grids (until it is on main)
python3 rehearsal/scripts/wire_site_aias4.py <worktree> <DIR>/site/aias-4-0.filled.json <paper.pdf> <report.pdf>
python3 scripts/methodology_data.py; npm run boards                    # boards stops until the abstract exists:
python3 scripts/abstracts.py; python3 rehearsal/scripts/keep_abstract_aias4.py <worktree>   # keep only AIAS 4.0's
python3 scripts/methodology_data.py; npm run boards                    # about 7 s for this block
git rm content/pending/aias-4-0.json
python3 rehearsal/scripts/site_fixtures_aias4.py <worktree>            # counts (see below)
zsh rehearsal/scripts/site_checks_private.sh <worktree> <log> 47431    # vitest 1 s, build 5 s, check:launch 0 s, Playwright 168 s
```

- **Private port.** Copy `playwright.rehearsal.config.ts` (in the site worktree, untracked) next to `playwright.config.ts`. The standard `site_checks.sh` reuses any server on 4321, so it can test another lane's `out/`.
- **Counts.** On the day AIAS 3.0 has shipped first, so AIAS 4.0 is **study 59**: every count in `site_fixtures_aias4.py` is one higher. Its targets:
  - 57 → 58 studies;
  - 105 → 107 PDF links;
  - Spirits 12 → 13 rows (both the row count and the "Showing" line);
  - Methodology's Grounding row becomes Published (AIAS 4.0), with AIAS 4.0 first under Grounding.
- **Playwright results.** 876 tests: 667 passed, 203 skipped, 6 failed.
  - Three failures were the Spirits row count. Fixed in `site_fixtures_aias4.py`; then 3/3 passed.
  - Three were `shift-levels.spec.ts`. These also fail on a clean origin/main bcc78dc (9 of 9 run alone): the Shift pages have no icon link, so the browser asks for `/favicon.ico`, which gets a 404. That's pre-existing and not part of this release; it's for the site owner.
- **Phone and desktop.** At 1280 and 390 px, no page scrolls sideways (`rehearsal_shots.mjs`, 15 s). Each page logs one local 404 console error.
- **Voice.** `rehearsal/scripts/public_lines_aias4.py` with `voice_check.py --strings` gave 0 HARD over 73 report and site lines. The site's voice test passes once the pending file is removed.

**No study explorer, no brief.** AIAS 4.0 is a Synthesis paper (claude/study-explorers.md), and a study with a full report needs no two-page brief (CLAUDE.md step 7).

## 4. Placeholders and copy still unfilled on the day

**Build facts.**
- `REPORT_CODE` is Pablo's call (default `TS-SY-AIAS4.0-r1`, accepted by the catalogue).
- `COVER_IMAGE` is Pablo's call (default `AIAS-4.0-concrete-terraces`).
- `DEPOSIT` comes after the OSF deposit (a 2026 deposit goes to ec6wh).
- `MONTH` is the release month.
- `PART_REFS` is the reference of **v1.22 Paper B as published**. That paper does not exist yet (pre-registration choice 8 decides whether 4.0 waits for it).

**Written by hand, in Pablo's voice, from the published abstract.**
- `PLAIN_SHORT`: the drafted one has 6 sentences; the site allows 2 to 4.
- `PLAIN_FOUND`: check it against the abstract.

**Copy the rehearsal found that no token covers (wording calls; not changed here).**
1. **The report's managerial register.** `X:PAPER_A` and `X:PAPER_B`, the shared sentences (PART_B_SENTENCE, PART_RETEST_SENTENCE, DIS_RHO_COV_X, CAL_COMPOSITE_SENTENCE with its candidate code names) and the scored table print verdict words (CONFIRMED, MARGINAL, UNDETERMINED) and candidate codes. The report content's own rule says "no hypothesis labels, no verdict words". 3.0 had separate REPORT_* sentences; 4.0 needs them too.
2. **Class-dependent claim wording.** Section 6.2 says that under U "Claim 3 rests on GB alone, stated so" and under B "Claim 3 carries 'partly'". The template's Claim 3 is fixed text.
3. **Class U, at a glance.** The first number prints R_adj 0.000 for a test below the floor (UNDETERMINED), with no label.
4. **The paper builder has no explicit class C refusal.** It stops on the missing HEADLINE; the report refuses class C by name.
5. **Keeps-up copy** (CLAUDE.md step 7):
   - Methodology lines on Grounding, including the v1.13 test's "came out marginal" and "keeps Grounding out of the score";
   - "Two scores so far" and its siblings;
   - Home, The idea, About, the tools, the sample diagnostic;
   - the status line in `claude/messaging-standard.md`.
6. **Records.** Claims Register rows (one per new line), and LEDGER rows for the release's verdict files (`methodology_data.py --src`).

## 5. What forces a wait

**Inputs that don't exist yet:**
- **GB** (v1.22 Stage 1, about Sun 12/6). It decides whether anything runs.
- **v0.45 scored**, plus the `v0.45-scored` tag that nobody has planned yet.
- **AIAS 3.0's data-lock tag.**
- **The Preview's data lock.** Without it, the release goes ahead and the Preview rows join by dated addendum before the paper lock.

**Pablo's calls:**
- the DEVIATIONS entry for N27 to N30;
- Q4 (t5 g and o), or the narrower FLOOR-only selection;
- the report code and cover;
- choice 8, on v1.22 Paper B's publication.

**Pablo's gates:** pushing the data-lock tag, the OSF deposit, the push to main, and the Fable review.

**Concurrency:** no run beside v1.21's judge run (from Mon 12/7 06:00 UTC).

**Machine time from GB to a website branch that passes every check is about 6 minutes:**
- scorer: about 55 s;
- data lock, charts, paper, report and site content: about 4 s;
- site steps: about 20 s;
- Playwright: 168 s on the private port;
- one re-run and screenshots.

The page check and the hand-written copy come on top.

## 6. aias-4.0-ready (Thu 2026-12-03): the run tree

Branch `aias-4.0-ready` = the scorer tag `aias-4-0-scoring-locked` (aaa7878) + the lock line `aias-4.0-prereg` (1173da0: tag, anchor, OSF receipt, DEVIATIONS Entry 1) + `aias-4.0-draft` (73a1eac: builders) + this folder. No conflict; `osf/aias_4_0/scripts` equals aaa7878 and `osf/aias_4_0/prereg`, `osf/aias_4_0/anchor` equal 1173da0. The scorer already implements the locked r1 text (PREREG_IMPLEMENTED blob 218e0135 = the blob at the tag); no locked file or script changed, so no DEVIATIONS entry is needed for this branch.

The day GB = PASS (and `aias-3-0-data-locked` exists), from this worktree:

```
zsh rehearsal/scripts/run_release_aias4.sh ~/aias/_worktrees/_runner_tmp/<run dir>
```

It checks the scorer blob against the tag and the lock files against aias-4.0-prereg, requires the refs `v1.22-stage1-scored`, `aias-3-0-data-locked`, `v0.45-scored` (the Preview's ref is optional, section 5.4), runs the read-only MQ_Lock and interface checks, reads GB (`gate_note_aias4.py`, which also drafts the v0.43 amendment note and, if GB is not PASS, the "not run" DEVIATIONS entry), then `--calibration`, `--dissociation`, `--class`, each once, stopping at the first non-zero exit. Commit, data-lock tag, push and OSF stay with the coordinator. Then section 2's data lock, charts, paper and report commands.

Synthetic dry run on this branch (`rehearse_scorer_aias4.py PASS|FAIL OUT --seed 6` with `AIAS4_V122_REH` pointing at a copy of the v1.22 rehearsal's Stage 1 files; `chain_aias4.sh` now uses its own tree and writes its times beside its outputs).
