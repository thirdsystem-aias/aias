# AIAS 5.0 (the final validated release): ship-chain runbook

Rehearsed Mon 2026-11-30, 8:23 to about 9:00 am CT, by the AIAS 5.0 lane of the AIAS runner (BOOST 2 item (d), Pablo's go of 8:14 am), on SYNTHETIC inputs only. No model call, no spend, no data collected. Nothing was tagged, uploaded to OSF, pushed to main or published. The website branch is local only.

**What 5.0 is.** Under the release rule of Thu 2026-11-12 (roadmap FAST TRACK note), AIAS 3.0 is Coverage, 4.0 is the second part to pass its gate and 5.0 is the third part and "the final validated release". The run order called it "Coverage release: N to N+1 calibration, dissociation study, synthesis and report". Coverage is 3.0's part. This rehearsal follows the pre-build on `aias-5.0-draft` (b1b024a): 5.0 adds whichever part passes third, calibrates N to N+1 scores, runs the dissociation study, reads the t6 wave (three-month stability), the v0.43 Stage 2 predictive result and the discriminant test, and ships a paper, a Tier 1 report and a website page.

**The release cannot run as rehearsed yet.** It has no pre-registration (STILL_NEEDS row 13: "not drafted"; proposed draft ~Mon 12/21, lock ~Tue 1/5) and so no scorer. The rehearsal uses a stand-in scorer whose rules are marked STAND-IN everywhere. Everything downstream of the scorer is real builder code (data lock, charts, paper, report, site content, website wiring), written to read the stand-in's output schema. When the pre-registration exists, fork the 5.0 scorer from `osf/aias_4_0/scripts/score_aias_4_0.py` (4.0's calibration and dissociation are the same N to N+1 pattern with one more part) and re-point the readers listed in section 5, open item 13.

## Branches

- `rehearsal-aias-5.0`: from `aias-5.0-draft` b1b024a, with `rehearsal-aias-4.0` d2a51ae merged in (the 4.0 lock, scorer, builders and report design system v2). This folder lives here. Pushed.
- `rehearsal-site-aias-5.0`: website, from origin/main 1677e79, LOCAL only, no upstream, SYNTHETIC PDFs. Never push it.
- `aias-5.0-draft`: unchanged (local, never pushed).

Logs, values files, PDFs and page sheets: `~/aias/_worktrees/_runner_tmp/r1130_aias5/`. Times: `rehearsal/times_aias5.tsv`.

## 1. Where 5.0 depends on 4.0, and the cases rehearsed

5.0 builds on 4.0's released score set, and 4.0 depends on v1.22's Grounding gate GB (about Sun 12/6). If GB is not PASS, 4.0's Fri 2/19 slot goes to the next part that passes (Sentiment, under its own release pre-registration; `papers/aias_4_0/SENTIMENT_SWITCH_NOTES.md`). The third part is then whichever passes after that.

| Case | GB (v1.22) | v1.21 Sentiment | AIAS 4.0 part | 5.0 adds | Scores | What the chain did |
|---|---|---|---|---|---|---|
| G5 | PASS | PASS | Grounding | Sentiment | P C Cov G S | full chain; class A |
| G4 | PASS | not PASS | Grounding | none | P C Cov G | full chain; prints "five" in fixed text (section 5, item 1) |
| F5 | not PASS | PASS | Sentiment | Grounding, if a later Grounding gate passes | P C Cov S G | full chain; no later Grounding gate is registered: [OPEN] |
| F4 | not PASS | PASS | Sentiment | none | P C Cov S | full chain; same "five" problem |
| N3 | not PASS | not PASS | none | none | P C Cov | data lock stops, exit 4: no wording exists for a 5.0 without a 4.0 (STILL_NEEDS D1) |
| G5B | PASS | PASS | Grounding | Sentiment | P C Cov G S | adverse data: class B (dissociation MARGINAL, Presence over three months MARGINAL) |
| G5C | PASS | PASS | Grounding | Sentiment | P C Cov G S | adverse data: class C, data lock stops, exit 3, no headline (stand-in rule, as 4.0) |
| G5T6 | as G5 | | | | | G5 with the t6 numbers from v0.45's locked scorer run on a synthetic t6 wave (`RUNBOOK_final_confirmation_t6.md`) |

Composite NOT ADOPTED was reached only in the class C data (where the lock stops first); its wording is covered by `papers/aias_5_0/tests/test_datalock_aias5.py`.

## 2. Inputs and where they come from on the day

| Input | Real-day source | State on 11/30 | Rehearsal stand-in |
|---|---|---|---|
| 5.0 release pre-registration | `osf/aias_5_0/prereg/`, tag `aias-5-0-prereg-r1`, OSF Registries (2027 deposit convention) | NOT DRAFTED | none; the stand-in rules are in the scorer and the data lock |
| 5.0 scorer (calibration, dissociation, class) | fork of `score_aias_4_0.py` | NOT WRITTEN | `rehearsal/scripts/rehearse_scorer_aias5.py` (STAND-IN rules, 112 real unit keys, generated scores) |
| 4.0 released score set | `aias-4-0-data-locked` outputs | 4.0 prereg locked 11/29 (fffb9f8); GB about 12/6; ship ~12/30 or 2/19 | part names and order per case |
| Third part's gate | v1.21 (Sentiment, about 12/6) or a later Grounding gate | v1.21 locked; no later Grounding gate exists | the case table |
| t6 wave (stability over three months) | t6 pre-registration and its scorer; window from Fri 2027-02-12 | DRAFT r0; no t6 scorer | stand-in legs, or v0.45's scorer on a synthetic t6 (G5T6) |
| v0.43 Stage 2 (prospective predictive) | `osf/v43/` Stage 2 verdicts, pulls from Wed 2027-03-10 | Stage 1 scored; Stage 2 needs the pulls | stand-in permutation test on generated search change |
| #62 snapshots, #63 discriminant, Keepa, labels | each its own pre-registration | none drafted | SYNTHETIC sentences in `rehearsal/facts1_aias5_SYNTHETIC.json`; flags off |
| Build facts | registration DOI, Zenodo record, month, report code, cover | Zenodo token pending (December) | SYNTHETIC facts; MONTH "March 2027" (STILL_NEEDS row 27 target, the site needs a month) |

## 3. Research repo commands

```
cd ~/aias/_worktrees/rehearsal-aias-5.0; PY=~/aias/venv/bin/python; export PYTHONDONTWRITEBYTECODE=1
$PY papers/aias_5_0/tests/test_tokens_aias5.py        # 22 tests, 0.7 s
$PY papers/aias_5_0/tests/test_datalock_aias5.py      # 6 tests, 6 s (runs the stand-in scorer)
zsh rehearsal/scripts/chain_aias5.sh CASE OUT TAG [--seed N --share S --t6-noise X]     # about 5 s per case
T6=<v45_verdicts.json> zsh rehearsal/scripts/chain_aias5.sh G5 OUT TAG                  # t6 numbers from v0.45's scorer
```

The chain, step by step (all outputs outside the repository; real-day equivalents in brackets):

| Step | Command | Time |
|---|---|---|
| 0 scorer | `rehearsal/scripts/rehearse_scorer_aias5.py CASE OUT` [the 5.0 scorer, three modes] | 0.8 s |
| 1 data lock | `papers/aias_5_0/datalock_aias5.py --outputs OUT/outputs --facts FACTS1 --out V --fig-dir F --synthetic [--t6 FILE]`; exit 3 = class C, 4 = no wording for the branch; refuses a real run until `PREREG_LOCKED` is set | 0.04 s |
| 2 charts | `scripts/build_charts_aias5.py --values V --outputs OUT/outputs --out F` (paper 3, report 4) | 0.6 s |
| 3 paper | `papers/aias_5_0/build_aias5.py --mode final --values V --out P --synthetic --pdf` | 1.9 s, 10 pp |
| 4 report | `AIAS_ROOT=$PWD reports/build_report_aias5.py --mode final --values V --charts F/report --out-dir R --synthetic` | 0.7 s, 13 pp, pre-flight PASS |
| 5 site content | `papers/aias_5_0/site_aias5.py --values V --paper-dir P --report-dir R --out-dir S --synthetic [--found "..."]` | 0.1 s |

The photo library's print file `AIAS-5.0-round-atrium.png` was unchanged across every build (SHA-256 starts 0bfc94d9e7dffbcd).

**Page check.** Every page of every PDF built was looked at (`rehearsal/scripts/sheet_all.py PDF PNG 50`, one sheet per PDF; G5, G4, F5, F4, G5B and G5T6, paper and report each, 12 PDFs, 138 pages). Builds after the last code change were compared pixel by pixel with the checked sheets (`same_pages.py`): identical, except G5T6 report page 8, where the intended chart-subtitle change moved 9 pixels.

**Voice.** `rehearsal/scripts/public_lines_aias5.py` over every report and site line of G5, G4, F5, F4 and G5B (117 distinct lines), then `voice_check.py --strings`: 0 HARD.

## 4. Website (local branch only)

```
export PATH=~/aias/_worktrees/_node/node-v24.11.0-darwin-arm64/bin:$PATH
cd ~/aias/_worktrees/website; git fetch; git worktree add --no-track -b rehearsal-site-aias-5.0 ../rehearsal-site-aias-5.0 origin/main
cd ../rehearsal-site-aias-5.0; npm ci --include=dev; npm run boards                      # about 1 min
zsh ~/aias/_worktrees/rehearsal-aias-5.0/rehearsal/scripts/site_steps_aias5.sh $PWD CASE_DIR PART5 "FOUND LINE"   # 5 s
zsh ~/aias/_worktrees/rehearsal-aias-5.0/rehearsal/scripts/site_checks_private.sh $PWD LOG 4414                     # 4.5 min
```

`site_steps_aias5.sh` resets the worktree, then: site content with the hand-written found line, `wire_site_aias5.py` (PDFs, DATA, SLUGS, plain.json, PART_BY_ID and the part's Methodology row), a REHEARSAL-ONLY month patch (item 9 below), `methodology_data.py`, `npm run boards` (stops until the abstract exists), `abstracts.py`, `keep_abstract_aias5.py`, `methodology_data.py`, `npm run boards`, and `site_fixtures_aias5.py` (reads the current study count from the tests, so it works on any main: 58 to 59 studies here, 107 to 109 PDF links, Spirits 12 to 13).

Results, case G5 wired as AIAS 5.0 with Sentiment its part:
- First run: vitest 335/336 (the found line was 180 characters; item 8), build OK, check:launch OK, Playwright 672 passed, 203 skipped, 7 failed: six were the Spirits filter and search counts (fixed in `site_fixtures_aias5.py`), one was `shift-levels.spec.ts` (the favicon 404 the 4.0 rehearsal found on a clean main; pre-existing).
- Second run after the fixture fix: vitest 336/336, build OK (9 s), check:launch OK, Playwright 678 passed, 203 skipped, 1 failed (the pre-existing `shift-levels.spec.ts` favicon 404), 4.9 min on port 4414.
- Phone and desktop (`rehearsal/scripts/rehearsal_shots_aias5.mjs`, copied into the site worktree, server `node scripts/serve.mjs out 4414`): the study page, Studies and Methodology at 1280 and 390 px; no page scrolls sideways; each page logs one local 404 console error (as in 4.0). Screenshots in `_runner_tmp/r1130_aias5/shots/`.
- The study page's "Cite this study" line says "(2026)" under a "Mar 2027" date: `citeOf()` in `scripts/convert-boards.mjs` hard-codes the year (item 9).

No study explorer (5.0 is a Synthesis paper) and no brief (a study with a full report needs none).

## 5. What the rehearsal found

Fixed on this branch:
1. The report builder, data lock, chart builder and site builder for 5.0 did not exist. Written: `reports/build_report_aias5.py` (forked from 4.0's), `papers/aias_5_0/datalock_aias5.py`, `scripts/build_charts_aias5.py`, `papers/aias_5_0/site_aias5.py`.
2. The at-a-glance label "Rank correlation of Presence with itself three months later, same models" overflowed its box (LayoutOverflow); ", same models" dropped.
3. Finding 1's title was over the contents page's 58 characters and said "Five"; now "The readings side by side, unless one number earns it".
4. The final paper printed "Paper status: DRAFT, pre-data (branch aias-5.0-draft)". Now the token PAPER_STATUS_LEAD, as in 4.0 ("Built after the release's data lock (...)").
5. PART5_SENTENCE sits in three standalone places (paper Introduction and Discussion, report Introduction) without a full stop; added. Claim 3's "; Over" became ". Over".
6. Chart legends overlapped the bars, and the dissociation chart's shading did not show the pre-set band its caption names; both redrawn.
7. The stability chart's subtitle and the at-a-glance number read different files when t6 came from v0.45's scorer (0.853 against 0.856 in G5T6); the subtitle now reads the values file. The dots still come from the stand-in (item 13).

Open, for Pablo or the pre-registration (wording calls; not changed here):
1. **Four-score branches (G4, F4) print "five" in fixed text:** paper title "Five Parts of AI Availability, Validated"; headings 3.2 "The five scores", 4.1 "Calibration of five scores", 4.2 "Five scores on the same brands"; "Dissociation of five scores"; Claim 1 "five parts"; report title "Five Readings, Tested" and its file name; deck "five scores, tested together"; standfirst "asks of all five scores"; glance label "Brands rated on all five scores"; summary "and two more parts released after them"; site topic "five scores validated" and plain short "tests the five scores together". Section 3.2 then reads "Sentiment and no new part are scored by their own locked instruments". STILL_NEEDS D1 decides the numbering; the template needs either tokens or a four-score variant.
2. **No AIAS 4.0 at all (N3):** the abstract opens "AIAS 4.0 added ..."; the data lock refuses with exit 4.
3. **Stale fixed sentences:** the Introduction says Grounding "is re-tested in its Paper B (Methodology v1.22)" and Sentiment's redesign "is confirmed on the t5 wave". By March both have results; these need tokens.
4. **Verdict words in the managerial report:** the scored table prints CONFIRMED, MARGINAL and the drift word raw, though the content module's rule says "no verdict words" (the same finding as 4.0's item 1). "No change beyond run-to-run noise: DETECTED" reads backwards; with v0.45's scorer the drift word is CONFIRMED.
5. **Class-dependent claims:** Claim 2 "each part is separable" stays when the dissociation is MARGINAL (G5B); the class rule must also say how drift enters (G5 was class A with the stand-in's drift DETECTED).
6. **The paper prints no date:** MONTH sits only in the YAML date, and `\maketitle` is suppressed.
7. **Fixed shape:** the report has four findings (five with Keepa), "Four results"; no finding for the discriminant test even when DISC_RUN.
8. **The found line:** the drafted found line is the report headline (180 characters in G5); the site allows 160 (`tests/unit/plain.test.ts`). `site_aias5.py` now warns and takes `--found`; the line is written by hand from the published abstract.
9. **The website timeline has no year.** `scripts/methodology_data.py` MONTHS runs Apr to Nov 2026 by month name; any study dated 2027 stops it (`ValueError`), and `convert-boards` then stops the build. 1e0cdfd (adds Dec, on `site-preview-6.0-draft`, not on main) does not cover 2027, and a month list alone cannot: "Apr 2027" would land on April 2026. This hits **AIAS 3.0 first if it ships in January (fallback Fri 1/8)**, then 4.0 and 5.0. Needs a year-aware timeline from the site owner. The rehearsal patched Dec to Mar into the local branch only. In the same family: `citeOf()` in `scripts/convert-boards.mjs` writes "(2026)" into every study's citation, so a 2027 study cites the wrong year.
10. **One part per study on Methodology:** PART_BY_ID gives AIAS 5.0 one part (the rehearsal used the part it adds). A release that validates all parts may belong in its own row; the site owner's call.
11. **v1.20's keeps-up test** pins Sentiment as "Planned" with v1.20 as its only paper; it must change when Sentiment ships (in 4.0's fallback or in 5.0). Done in the fixtures script.
12. **Keeps-up copy** (CLAUDE.md step 7), not drafted: Home status line and findings, Methodology "Where the score stands today" and its release sentence ("AIAS 3.0, then 4.0, then 5.0, the last validated release"), The idea, About, the tools, the sample diagnostic, and the status line in claude/messaging-standard.md. Claims Register rows and LEDGER rows for the release's verdict files.
13. **Readers to re-point when the real files exist:** `datalock_aias5.py` and `build_charts_aias5.py` read `aias_5_0_meta.json`, `aias_5_0_calibration.json`, `aias_5_0_dissociation.json`, `t6_stability_SYNTHETIC.json` and `v43_stage2_SYNTHETIC.json` in the stand-in's schema. The t6 numbers can already come from v0.45's schema (`--t6`).
14. A Python run on the Mac once saw HOME set to a temporary folder (`/tmp/v42_home_*`); the new scripts find their paths from their own location, not from HOME.

## 6. What forces a wait

**Inputs that don't exist yet:** the 5.0 pre-registration and scorer; GB (about 12/6) and the 4.0 release (about 12/30, or the 2/19 slot); v1.21's result (about 12/6); any later Grounding gate (F5); the locked t6 pre-registration, the t6 scorer and the t6 wave (from 2/12); v0.43 Stage 2 (not before Fri 3/12); #62, #63 and Keepa, each with its own pre-registration.

**Pablo's calls:** D1 (four scores, or 4.0 and 5.0 merged, and the wording in item 1), D2 (Keepa), D3 (discriminant measures), D4 (labels), the report code (default `TS-SY-AIAS5.0-r1`, accepted by the catalogue), the cover (`AIAS-5.0-round-atrium`, in the library), the working title, the found and short lines.

**Gates:** the pre-registration lock, the data-lock tag push, the deposit (OSF Registries and Zenodo; the Zenodo token comes in December), the push to website main, the Fable review.

**Machine time from the last input to a website branch that passes every check:** about 6 minutes (chain 5 s, site steps 5 s, npm ci about 1 min if the worktree is new, checks 4.5 min). The page check, the hand-written lines and the keeps-up copy come on top.
