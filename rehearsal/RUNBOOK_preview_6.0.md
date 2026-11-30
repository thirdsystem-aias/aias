# AIAS 6.0 Preview: ship runbook (from the Sun 11/29 end-to-end rehearsal)

Rehearsal by lane B of the AIAS runner, Sun 2026-11-29, about 10:30 pm to midnight CT, on synthetic data only.
Nothing was published, deposited, pushed to `main` or scored on real data. Every synthetic file was stamped
"SYNTHETIC TEST — NOT RESULTS" (PDFs, charts) or "SYNTHETIC REHEARSAL, NOT RESULTS" (website lines) and lived
outside the repositories, except on the branches named `rehearsal-*`.

Locked plan followed: `osf/aias_6_0_preview/prereg/PRE_REGISTRATION_aias_6_0_preview.md` at tag
`aias-6-0-preview-prereg-r1` (commit 598990b, locked Wed 11/11, OSF verified), §4 gate rules, §6 structure tests,
§11.2 inputs and checks, §11.4 data lock: "after v1.14 Stage 2 if its output exists by Fri 2026-12-11".

Times are wall clock on Pablo's Mac with another lane's Playwright run going at the same time. Machine time is small;
the real day is paced by the gates (t5, v1.14 Stage 2, OSF, Pablo's reads) and by the hand-written site edits.

## 0. What feeds the Preview, and where it comes from on the real day

| Input (pinned in `anchor/git_anchor_aias_6_0_preview.json`) | Real-day ref | State on Sun 11/29 |
|---|---|---|
| v0.42 brand table, coded tables, verdicts (t4 Presence, Consistency) | tag `v0.42-scoring-locked` (31c64c6) | present; scorer blob = pin |
| v0.42 raw answers | tag `v0.42-acquisition-locked` (a790bb1) | present |
| v1.14 Stage 1 (`stage1_v1_14.json`, `rank_table_t4_v1_14.csv`) | origin/v1.14 commit after Stage 2 | present (3129674), STAGE1_VERDICT MARGINAL |
| v1.14 Stage 2 (`outputs/stage2/stage2_v1_14.json`, GATE) | same commit | **does not exist**: needs t5 (`v0.45-acquisition-locked`) |
| v1.12 verdicts + unit table (`cov_star_N3`) | origin/v1.12 head SHA at the lock (fa84a34 today; files last changed 949be61) | present; scorer blob = pin |
| v1.13 verdicts (gate, Stage C2 appendix) | origin/v1.13 head SHA at the lock (77b29a2 today) | present; scorer blob = pin |
| v1.11 Stage J / verdicts | none: v1.11 issued no verdict file | give no `--ref v1.11` (Preview call 2, Nov 25: SG prints "pending") |
| S_t4 (Sentiment on t4) | none pre-registered | no `--s-t4`: Sentiment NOT RUN |
| AIAS 2.0 profiles | tag `aias-2-0-data-locked` | present |
| t5 raw answers (for v1.14 Stage 2 only) | tag `v0.45-acquisition-locked`, `osf/v45/data/t5_raw.jsonl`, probes `osf/v45/prereg/probes_v0_45.jsonl` | **not collected yet** (Thu 12/3) |

Facts that bound the outcome (read from the components' own published verdict files, not from any Preview score):
v1.14 Stage 1 has H1_Sep_Presence and H4_Sep_Presence_S1 MARGINAL, and `score_v1_14.final_gate` cannot return PASS
when a Stage 1 leg is MARGINAL, so Ranking will be MARGINAL, FAIL or UNDETERMINED (never in K). v1.13's gate is
MARGINAL (Grounding under review unless C2 changes it; C2 can only downgrade). v1.12's Paper A verdict is PASS. So the
expected included set is K = Presence, Consistency, Coverage (k = 3), the Nov 25 scenario plus a Stage 2 file.

Schema check (keys and columns only): `python3 rehearsal/tools/schema_check.py`
compared every real component file at its real-day ref with the synthetic fixture the scorer is tested on: 0 drift.

## 1. Before the data lock (Thu 12/3 to Fri 12/4; other lanes own these)

1. t5 collection and tag `v0.45-acquisition-locked`: `osf/v45/LOCK_STEPS.md` §12 in `~/aias/_worktrees/v0.45`.
2. v1.14 Stage 2, once (v1.14's own steps, `osf/methodology/v1_14/LOCK_STEPS_r2.md`), then commit and push on v1.14:
   ```
   cd ~/aias/_worktrees/v1.14 && git pull --ff-only && PYTHONDONTWRITEBYTECODE=1 python3 -I scripts/score_v1_14.py --stage 2 \
     --t5-ref v0.45-acquisition-locked --t5-raw osf/v45/data/t5_raw.jsonl --t5-probes osf/v45/prereg/probes_v0_45.jsonl
   ```
   It refuses without the t5 tag, if t5's 30 category questions are not t4's verbatim, or if Stage 2 exists.
3. Pre-check every ref the Preview will name (read only, about 3 s):
   ```
   cd ~/aias/_worktrees/preview-6.0-draft   # or any worktree holding rehearsal/
   zsh rehearsal/precheck_refs.sh $(git -C ~/aias rev-parse origin/v1.14) $(git -C ~/aias rev-parse origin/v1.12) $(git -C ~/aias rev-parse origin/v1.13)
   ```
   Expect four `ok ... scorer` lines (blobs equal the pins), every file `ok present` including stage2, and
   `ok t5 tag`. Measured Sun: all four blobs equal their pins; stage2 MISS and t5 WAIT, as expected.
4. Decide before scoring (Pablo): the v0.42 erratum of Nov 25 (`osf/v42/ERRATUM_2026-11-25.md`, 14 cells, Paula's
   Choice and L'Oreal Paris) sits beside the pinned `v42_brand_table.csv`, which the Preview reads unchanged as locked;
   whether the paper mentions it is a wording decision, not a scorer change.

5. File the post-lock DEVIATIONS entries (coordinator, after a check): the drafts are in
   `papers/aias_6_0_preview/proposed_deviations_preview.md` (preview-6.0-draft; lane F, Sun 11/29). Append them to
   `osf/aias_6_0_preview/anchor/DEVIATIONS.md` on the locked branch (append only, C2) before the fill: the paper
   counts the `## Entry N` headings in section 2.8, and a real fill refuses while Sentiment's fallback is pending and no
   entry heading names Sentiment's legacy-panel reading. A synthetic rehearsal points the fill at a copy with
   `AIAS6_DEVIATIONS=<file>` (refused in real mode).

## 2. Data lock and scoring, once (about 10 s of machine time)

Use SHAs, not branch names, so the refs cannot move. In the locked branch's worktree:
```
cd ~/aias/_worktrees/aias-6.0-preview && git status --short && git fetch origin
V114=<v1.14 commit with stage2>; V112=<origin/v1.12 SHA>; V113=<origin/v1.13 SHA>
PYTHONDONTWRITEBYTECODE=1 python3 -I osf/aias_6_0_preview/scripts/score_aias_6_0_preview.py --verify-lock
export GIT_AUTHOR_NAME=Claude GIT_AUTHOR_EMAIL=noreply@anthropic.com GIT_COMMITTER_NAME=Claude GIT_COMMITTER_EMAIL=noreply@anthropic.com
git tag -a aias-6-0-preview-data-locked -m "AIAS 6.0 Preview data lock: v1.14 $V114, v1.12 $V112, v1.13 $V113" HEAD
PYTHONDONTWRITEBYTECODE=1 python3 -I osf/aias_6_0_preview/scripts/score_aias_6_0_preview.py --run \
  --ref v0.42=v0.42-scoring-locked --ref v1.14=$V114 --ref v1.12=$V112 --ref v1.13=$V113
```
(no `--ref v1.11`, no `--s-t4`). Then the component files the paper reads (PIPELINE step 0, now with Stage 2):
```
O=osf/aias_6_0_preview/outputs; mkdir -p $O/components
git show $V114:osf/methodology/v1_14/outputs/stage1/stage1_v1_14.json > $O/components/stage1_v1_14.json
git show $V114:osf/methodology/v1_14/outputs/stage2/stage2_v1_14.json > $O/components/stage2_v1_14.json
git show $V112:osf/methodology/v1_12/v112_verdicts.json > $O/components/v112_verdicts.json
git show $V113:osf/methodology/v1_13/v1_13_verdicts.json > $O/components/v1_13_verdicts.json
git add $O && git commit -m "AIAS 6.0 Preview: scorer outputs (data lock)" && git push origin aias-6.0-preview refs/tags/aias-6-0-preview-data-locked
```
Measured on the synthetic scenario with the real draw counts (10,000 permutations, 2,000 bootstrap, 1,000 parallel
analysis): **6 s** for the scorer's run. The `outputs/` deposit to OSF is a gate (control chat, 📤 line).

## 3. Pipeline branch: merge and test (about 30 s)

```
cd ~/aias/_worktrees/preview-6.0-draft && git status --short
git merge --no-ff --no-edit aias-6.0-preview-paper && git merge --no-ff --no-edit aias-6.0-preview
export PYTHONDONTWRITEBYTECODE=1 AIAS_ROOT=$PWD
python3 -I osf/aias_6_0_preview/scripts/score_aias_6_0_preview.py --verify-lock            # 1 s
python3 -I osf/aias_6_0_preview/scripts/tests/test_score_aias_6_0_preview.py               # 59 tests, 15 s
python3 papers/aias_6_0_preview/tests/test_fill_paper_aias6.py                             # 22 tests, 1 s
python3 papers/aias_6_0_preview/tests/test_tokens_aias6.py                                 # 13 tests, 1 s
~/aias/venv/bin/python -m unittest reports.tests.test_build_report_aias6_preview reports.tests.test_ts_layout reports.tests.test_report_code   # 91 tests, 11 s
```
Both merges were clean in the rehearsal (paper branch 6adada5 + the locked head a400aa8 into 7bb6c7d; and again
paper branch cb87380 into draft 8498528 in a throwaway worktree). Sun 11/29, lane F: merging the review fixes
(paper branch 3c33282) into the draft conflicted in the template, the fill and make_scenarios_aias6.py, because the
merge base was still d00e716 and the draft had its own Nov 25 edits of those files; the paper branch's copies were
taken (they are the draft's text, synced in 377bd88, plus the fixes). Since that merge (37d6b12) the merge base is
3c33282, and a later paper-branch commit merges cleanly. `test_library_v2_ids_resolve` fails while
`Try system book/photo_library_ai/selected/print/AIAS-3.0-curved-slats.png` is missing (moved by another lane on
Sun ~10:47 pm); it does not touch the Preview's cover.

## 4. Figures, paper, report (about 7 s of machine time)

Real mode (no `--synthetic`, no watermark); the fill refuses synthetic outputs and the report builder uses the cover
`AIAS-6.0-Preview-concrete-lattice` (checked: `AIAS_ROOT=$PWD ~/aias/venv/bin/python rehearsal/check_cover.py`
resolves the print file and no other report uses it).
```
python3 scripts/build_charts_aias6.py                                     # 1 s: reports/figs/aias6/chart_01, chart_02
python3 papers/aias_6_0_preview/fill_paper_aias6.py                       # <1 s: aias_6_0_preview_paper_draft.md (class C refuses: options memo instead)
python3 scripts/build_paper_aias6.py                                      # 2 s: papers/aias_6_0_preview/aias_6_0_preview_paper.pdf
~/aias/venv/bin/python scripts/build_charts_aias6_report.py               # 1 s: reports/figs/aias6/report/
~/aias/venv/bin/python reports/build_report_aias6_preview.py --out-dir ~/aias/_worktrees/_runner_tmp/aias6_real/report     # 1 s, prints pre-flight PASS/FAIL
```
Synthetic rehearsal: paper 16 pages, report 14 pages, pre-flight PASS. The whole step 3-4 chain as one command,
for a re-run after an addendum: `zsh rehearsal/run_rehearsal_chain.sh <outputs dir> <build dir>` (synthetic flags;
drop them for real).

## 5. Page check (by eye; about 15 min for 30 pages)

```
mkdir -p /tmp/aias6_pf/paper /tmp/aias6_pf/report
pdftoppm -r 80 -png papers/aias_6_0_preview/aias_6_0_preview_paper.pdf /tmp/aias6_pf/paper/p
pdftoppm -r 80 -png ~/aias/_worktrees/_runner_tmp/aias6_real/report/<report>.pdf /tmp/aias6_pf/report/p
~/aias/venv/bin/python rehearsal/tools/sheets.py /tmp/aias6_pf/paper /tmp/aias6_pf/sheets/paper 2   # two pages per image
```
Check by hand (PIPELINE §5): headline against §6.6 (class, k, d, parts named); W1; W2 (Sentiment NOT RUN); W3
("retest pending" must be gone once Stage 2 exists: no "needs the $t_5$ retest", no "retest wave"); the MARGINAL
legs named from their own files (Ranking: Stage 1 legs plus Stage 2's H3 if MARGINAL); MQ_Blind; DEVIATIONS count
after the lock; chart titles never repeat a finding; "provisional" on every chart.

## 6. Brief and study explorer: none for this study

- Brief: CLAUDE.md step 7, "a study with a full report needs no brief". The Preview ships a full report.
- Study explorer: only for Presence (category) studies; "not for Validity, Consistency, Method or Synthesis papers"
  (claude/study-explorers.md). The Preview is a Synthesis.

## 7. Website (CLAUDE.md step 7; about 1 min of machine time plus the hand edits and Playwright)

Branch `site-preview-6.0-draft` (website repo), rebased on `main` after Monday's v0.40 launch (77f3052). The
rehearsal rebase onto 77f3052 was clean (1 s).
```
export PATH=~/aias/_worktrees/_node/node-v24.11.0-darwin-arm64/bin:$PATH PW_CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
cd ~/aias/_worktrees/site-preview-6.0-draft && git fetch origin && git rebase origin/main && npm ci --include=dev
npm run build            # once BEFORE the hand-off: methodology_data.py reads src/generated/studies.json (7 s)
cd ~/aias/_worktrees/preview-6.0-draft
python3 rehearsal/site_handoff_aias6.py --outputs osf/aias_6_0_preview/outputs \
  --paper papers/aias_6_0_preview/aias_6_0_preview_paper.pdf --paper-md papers/aias_6_0_preview/aias_6_0_preview_paper_draft.md \
  --report ~/aias/_worktrees/_runner_tmp/aias6_real/report/<report>.pdf --site ~/aias/_worktrees/site-preview-6.0-draft \
  --out ~/aias/_worktrees/_runner_tmp/aias6_real/site_filled.json \
  --method-src ~/aias/_worktrees/_runner_tmp/r1129_reh/method_src_base --method-src-out ~/aias/_worktrees/_runner_tmp/aias6_real/method_src
cd ~/aias/_worktrees/site-preview-6.0-draft
python3 scripts/methodology_data.py && npm run build          # content step, then the build (27 s)
python3 scripts/abstracts.py                                   # re-derive the abstract from the served PDF; compare with the hand-off's
```
The hand-off (`rehearsal/site_handoff_aias6.py`, <1 s) fills `site/aias-6-0-preview.json` (`{{v:KEY}}` from the
outputs, `{{build:KEY}}` from the PDFs), prepends the Studies DATA entry, adds the SLUGS line in
`boards/Studies.dc.html` and `scripts/convert-boards.mjs`, the abstract and plain summary (indent 1, newest first),
copies the PDFs (`files/papers/aias_6_0_preview_paper.pdf`, `files/reports/aias_6_0_preview_report.pdf`), adds the
two LEDGER rows (H_Structure, H_PC_N3) and regenerates the ledger fixture with the Preview's results file.
`method_src_base` is the Nov 28 `--src` folder plus v0.40's verdict file (`v0.40-report-r3:osf/v40/v40_verdicts.json`);
it reproduces every SHA-256 in the current ledger fixture (34 of 34).

Then by hand (not scripted; these took the longest in earlier uploads):
1. Test fixtures that count: `tests/unit/pages-nov9.test.ts`, `plain.test.ts`, `tools.test.ts` (58 → 59 studies; the
   Synthesis filter count), `methodology.test.ts` (tests 165 → 165 + 2, studies 34 → 35; the parts list gains
   ['All parts', 'Provisional'] and ['All parts', 'AIAS 6.0 Preview']), `study-notes.test.ts` (held/part/fail/none by
   the real verdict words), `plain.test.ts` industries list (+ 'AIAS 6.0 Preview'), and the e2e counts in
   `tests/e2e/site.spec.ts` (Studies filter counts, design-v2 card counts, Nov 9 plain-line count).
2. Plain summary within the site's limits (found 61-160 characters; short 2-4 sentences; no straight quotes): see
   "Still open" below; check with `python3 rehearsal/check_site_lengths.py osf/aias_6_0_preview/outputs`.
3. Page lines that have no slot yet: the validation status line, the data line and the report code beside the
   download (`page_lines` in the site JSON) are not placed by the hand-off; the study page today shows only title,
   topic, In short, abstract, Report and Working paper.
4. Keeps-up pages (Nov 11 rule): Methodology "Where the score stands today", Home status line and findings, The idea,
   Claims Register rows (one per new line; replaced rows marked Cut).
5. Voice: `python3 ~/aias/_worktrees/_runner_tmp/voice/voice_check.py --strings <changed lines>` (0 HARD) and the
   site's `tests/unit/voice.test.ts`.
6. Checks: `zsh ~/aias/_worktrees/_runner_tmp/r1129b/site_checks.sh $PWD <log>` (vitest, build, check:launch,
   Playwright). **If another worktree is running Playwright, use a private port**: the config reuses any server on
   4321, so a second lane's run tests the other lane's `out/` (that happened in this rehearsal: 37 false failures
   against `rehearsal-site-aias-3.0`). `playwright.rehearsal.config.ts` (rehearsal branch, untracked) sets the port from
   `PW_PORT`: `PW_PORT=47391 npx playwright test --config playwright.rehearsal.config.ts --reporter=line`.
7. Phone and desktop look: `node rehearsal/tools/shots.mjs` (edit its import path and out folder to the worktree) against `node scripts/serve.mjs out 47392`
   (study page full height, Studies card, Methodology "All parts" lane, at 390 and 1280 px; reports sideways scroll and
   console errors). 11 s.
8. Push to `main` only at the ship (author Claude; `git push origin <sha>:main` after a fetch shows a fast-forward),
   confirm Vercel and the live pages. No SSRN step (paused until at least Jan 31, 2027).

## 8. Measured times (rehearsal, Sun 11/29 night)

| Step | Measured |
|---|---|
| merge paper branch and locked head into the pipeline branch | 1 s |
| lock check and the four test suites (59 + 22 + 13 + 91 tests) | about 29 s |
| ref pre-check; schema check | 3 s; 1 s |
| scorer `run()` at the real draw counts (synthetic scenario) | 6 s |
| paper charts, fill, paper PDF, report charts, report PDF, page PNGs | 1 + 0 + 2 + 1 + 1 + 2 s (chain 6-7 s) |
| page check by eye (16 + 14 pages) | about 15 min |
| site rebase on 77f3052; `npm ci` (warm cache) | 1 s; 2 s |
| first build (fresh worktree); hand-off; methodology content; build | 7 s; <1 s; <1 s; 27 s |
| vitest; check:launch | 13 s first run (1-2 s warm); <1 s |
| Playwright, 882 tests, private port | 3.5 min (210 s) |
| phone and desktop screenshots | 11 s |

Machine total from the scorer's outputs to a checked site build: under 6 minutes. Hand work on the real day, from
earlier uploads and this rehearsal: test-fixture counts and e2e counts (about 30-45 min), plain summary within limits
and page lines (needs Pablo's words), keeps-up pages and Claims Register rows (about 1 h), page check of PDFs and pages
(about 30 min), OSF deposits through the control chat. Fits inside 48 h after the data lock if Pablo is reachable for
the wording calls.

## 9. Still open after the rehearsal (each needs a decision or a later input)

1. **Plain summary vs the site's limits** (`tests/unit/plain.test.ts`: found 61-160 characters, short 2-4 sentences,
   no straight quotes). The draft in `site/aias-6-0-preview.json` fails in 12 of 13 synthetic outcomes: `short` has 5
   sentences in every outcome but reduced_panel; `found` (the §6.6 headline) is 161 characters in class A_k (the
   expected outcome) and 264 in six_partial; six_falsified has a straight quote. Wording is Pablo's: shorten `short` to
   four sentences (for example by dropping one fixed sentence) and choose a `found` line of at most 160 characters,
   both drawn from the abstract.
2. **Page lines with no slot**: status line, data line and report code beside the download (`page_lines`) are not
   shown by `StudyPage`; needs a site decision (a study note, or a field the template reads).
3. **Studies title**: the hand-off uses the paper's question ("Are the Six Parts of AI Availability Separate Readings of
   a Brand?") as `{{build:paper_title}}` says; AIAS 2.0's Studies entry uses the report title ("How Often, and How
   Evenly"). The Preview's report title is "All the Parts at Once". Pablo's call.
4. **Report file name** on the site: `aias_6_0_preview_report.pdf` (rehearsal choice after
   `aias_2_0_synthesis_report.pdf`); fix before the real hand-off if another name is wanted.
5. **v0.42 erratum** (Nov 25): whether the paper names it (the Preview reads the pinned original, as locked).
6. ~~Report limitation sentence on Sentiment~~: done Sun 11/29 (lane F): it prints only when S_t4 was scored, else
   "Sentiment has no score on this panel."
7. ~~No test fixture with a v1.14 Stage 2 file~~: done Sun 11/29 (lane F): fixtures `ranking_final_marginal` (Stage 2
   GATE MARGINAL, retest leg MARGINAL) and `ranking_final_fail` (GATE FAIL). The rehearsal scenario takes
   `--gate=FAIL --h3=FALSIFIED` for a FAIL case.
8. **Photo library**: `selected/print/AIAS-3.0-curved-slats.png` disappeared during the rehearsal (another lane's work,
   ~10:47 pm); one report test fails until it is back. The Preview's own cover file is present.
