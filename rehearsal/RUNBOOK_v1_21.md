# v1.21 Sentiment (co-mention tone) judge run: day-of runbook

Rehearsed Mon 2026-11-30, from 8:20 am CT, by one lane of the AIAS runner (BOOST 2 item b, approved by Pablo Mon 11/30, 8:14 am). Everything was SYNTHETIC: invented t5 and t4 answers in v0.45's raw and coded schemas, a stub judge with deterministic fake labels, invented P and C\* tables and invented student labels. No model was called. No data was collected, nothing went to OSF, nothing was pushed to main, and no locked file was edited.

**Lock status: LOCKED. Nothing blocks the lock.** Tag `v1.21-prereg-r1` (tag object dd359e4, commit 2b39fc5, Tue 11/24 10:00 pm CT) is on origin. The anchor record `anchor/git_anchor_v1_21.json` is at commit 75c56b9. Its OSF field reads "https://osf.io/ec6wh/ ... 65 files verified by SHA-256; anchor/git_anchor_v1_21.json added to methodology/v1_21/anchor after this record". `rehearsal/scripts/check_real_inputs_v1_21.py` re-checked the lock read-only today: 14 of 14 OK (section 0).

**Branches**
- `rehearsal-v1.21`: from `v1.21-u0` (1ce46c9), pushed. It carries `rehearsal/` (this file, scripts, tests, times) and the paper path (`papers/v1_21/`, `scripts/build_paper_v1_21.py`, `scripts/watermark_v111.py`). Pushing it also put v1.21-u0's two post-lock commits (fc7c823, 1ce46c9) on origin under this branch name.
- `v1.21-u0`: local only. It holds U0 on t5 (`u0_t5_v1_21.py`, fc7c823) and the judge run (`judge_t5_v1_21.py`, 1ce46c9). Neither file is in the lock manifest (item 1.1).
- `sentiment-redesign`: the lock and anchor (75c56b9), pushed.

Rehearsal outputs, logs and PDFs: `~/aias/_worktrees/_runner_tmp/r1130_v121/full/` (A to D, 10,000 draws) and `.../dbg_*` (200 draws). Times: `rehearsal/times.tsv`.

## 0. Inputs on the day

| Input | Real-day source | State today | Rehearsal stand-in |
|---|---|---|---|
| Lock, manifest, anchor | tag `v1.21-prereg-r1`; `anchor/git_anchor_v1_21.json` (75c56b9) | done; manifest hashes on this tree, v1.11 judge blob at its tag, code pins OK | the real files, checked read-only |
| t5 raw answers | `osf/v45/data/t5_raw.jsonl` at tag `v0.45-acquisition-locked` | collection Thu 12/3 06:00 UTC to Mon 12/7 05:59:59 UTC; tag does not exist yet | 606 synthetic records (270 S0 Phase B answers + 336 Phase A) in a scratch git checkout tagged `v0.45-acquisition-locked` |
| t5 mention record | `osf/v45/data/coded/{v19..v23}_phase_b.csv` at the coding commit (`--coded-ref`); Stage C also pins the five `phase_a` tables | after v0.45's coding | synthetic coded rows; header-only `phase_a` tables |
| t5 P and C\* | `<v0.45 checkout>/osf/v45/v45_unit_table.csv` (`P_t5_S0`, `phi_t5_S0`, `phi_partition_t5_S0`) | after v0.45 is scored | synthetic table with those columns, read by the scorer's own `presence_t5` and pinned by its own `v45_pins` |
| t4 judge replies | `~/aias/_worktrees/v1.15/osf/methodology/v1_15/` (units, frozen record, raw) | units and frozen record in git (branch v1.15); **the raw file `data/judge_raw_v1_15.jsonl` is untracked, on disk only**; SHA-256 matches the pin 926ed9b0... | a second synthetic world, stub-judged, rows relabelled t4 (uncapped; the real t4 record is v1.15's capped one) |
| t4 P and C\* | `v1.14:osf/methodology/v1_14/outputs/stage1/stage1_v1_14.json` | in git; SHA-256 matches the pin 4de97fea... | synthetic file of the same shape (`units[]`: substrate, brand, P_S0, C_star_S0) |
| v1.20 H2 (S_ref replication row) | `osf/methodology/v1_20/outputs/v1_20_verdicts.json` | on this tree | the real file (it is already public in Sentiment Paper A) |
| Human labels (Paper B) | Paper B's label file under tag `v1.11-paperB-prereg-r1` | **on hold; no label file and no Paper B scorer exist** | path "none", and synthetic students (paths "agree", "noisy") scored with Paper B §2's V0 to V3 as written |

## 1. Before the first real call (must be locked, anchored or done)

1. **Post-lock code (Pablo's call).** U0 (`u0_t5_v1_21.py`, SHA-256 d7897dfb...) and the judge run (`judge_t5_v1_21.py`, SHA-256 c26ff332...) were written after the lock as new files. They change no locked file, and the judge run checks the lock manifest before any call. They have no DEVIATIONS entry and are not on OSF. Recommended before U0 runs: an ex ante `anchor/DEVIATIONS.md` Entry 2 that names both files and their tests with SHA-256, a push, and the OSF deposit of `scripts/` and both test folders (pushing and depositing are Pablo's gates).
2. **v1.15's raw t4 record is only on disk.** Stage J pins it by SHA-256 and reads it from `~/aias/_worktrees/v1.15/osf/methodology/v1_15/data/judge_raw_v1_15.jsonl`. It is untracked in git. Pablo decides whether to commit it, copy it to OSF, or keep a dated backup before Mon 12/7.
3. **v0.45 records.** Tag `v0.45-acquisition-locked` exists; v0.45's coded Phase B tables are committed at a ref (U0's `--coded-ref`); the curly-apostrophe coder issue named in `u0_t5_v1_21.py` (Nov 24: "Paula's Choice", "L'Oreal Paris" typed with U+2019) is fixed or recorded before U0, since a re-code after U0 means a new U0 before any judge call.
4. **U0 on t5** (`--build`), unit table SHA-256 recorded, extraction-miss check passed (≤ 5% per category), committed. Then `--check-coded` against the v0.45 checkout Stage C will read.
5. **First-run-day re-read** of both judges' model pages and batch prices (§5, §12). Code prices are Claude Opus 5.5 $2 / $10 and GPT-6.1 Sol $1 / $5 per million tokens (batch). A change is a DEVIATIONS entry before any call.
6. **No other paid collection** on the machine, and none whose window overlaps a batch's 24 hours (declare each with `--blackout`). The AIAS 4.0 runbook already plans around this run (its section 1 item 5).
7. **Window.** No batch before Mon 2026-12-07 06:00 UTC (Mon 12/7, 00:00 CST). The script refuses earlier.
8. **Keys.** `ANTHROPIC_API_KEY` and `OPENAI_API_KEY` in the shell that runs `--run` only (the Gemini key only under `--replace`).

## 2. Day-of commands (run branch: a worktree holding the lock, the anchor and v1.21-u0's two files)

```
cd <run worktree>; PY=~/aias/venv/bin/python; export PYTHONDONTWRITEBYTECODE=1
$PY rehearsal/scripts/check_real_inputs_v1_21.py                       # read-only, ~2 s; all OK
# Step 4: U0 (no model call)
$PY osf/methodology/v1_21/scripts/u0_t5_v1_21.py --build --coded-ref <v0.45 coding commit>
$PY osf/methodology/v1_21/scripts/u0_t5_v1_21.py --check-coded osf/methodology/v1_21/prereg/u0_v1_21.json <v0.45 checkout>
#   commit prereg/units_v1_21.csv + prereg/u0_v1_21.json
# Step 5: judge run (paid; from Mon 12/7 06:00 UTC)
$PY osf/methodology/v1_21/scripts/judge_t5_v1_21.py --dry-run           # no network; read the cost lines and the refusal list
$PY osf/methodology/v1_21/scripts/judge_t5_v1_21.py --run \
    --no-other-collection "<who, when>" --prices-reread "<who, when, what was read>"
#   rc 4 = stopped (guard or interruption): run --run again; it re-attaches batches in flight and never resends
#   pause at US$80 recorded: ask Pablo, then add --approve-past-pause "<who, when>"
$PY osf/methodology/v1_21/scripts/judge_t5_v1_21.py --freeze
#   commit data/judge_raw_v1_21.jsonl, batches, guard log, plan, outputs/judge_outputs_frozen_v1_21.json
# Step 6: scoring, once each
$PY osf/methodology/v1_21/scripts/score_v1_21.py --stage J \
    --t4-dir ~/aias/_worktrees/v1.15/osf/methodology/v1_15 --t5-dir osf/methodology/v1_21
#   commit outputs/stage_j_v1_21.json + unit_outcomes_t{4,5}_v1_21.csv BEFORE Stage C opens P and C*
$PY osf/methodology/v1_21/scripts/score_v1_21.py --stage C \
    --t4-stage1 <v1.14 checkout>/osf/methodology/v1_14/outputs/stage1/stage1_v1_14.json \
    --t5-presence <v0.45 checkout>/osf/v45/v45_unit_table.csv [--t5-rank <v1.14 Stage 2 t5 table>]
$PY osf/methodology/v1_21/scripts/score_v1_21.py --exploratory          # RQ3 on t1-t3, only after Stage C
# Paper
$PY papers/v1_21/fill_paper_v1_21.py --scored osf/methodology/v1_21/outputs --t5-dir osf/methodology/v1_21 \
    [--paperB <Paper B results JSON>] --out papers/v1_21/v1_21_paper_draft.md
$PY scripts/build_paper_v1_21.py                                        # refuses template syntax; no watermark on a real build
```

Look at every page of the PDF before commit, tag or deposit (CLAUDE.md). On a real build the filler refuses draw counts other than the pre-registered 10,000.

**Timing from the rehearsal** (Mac, 10,000 draws, synthetic world of about 1,400 windows per wave): U0 0.2 s; stub judge run 0.6 s (the real run waits on the batch services, up to 24 h per batch); Stage J 1.6 s; Stage C about 6 minutes (the ten sensitivities dominate); Paper B 2 s; fill and build a few seconds. Per case, see `rehearsal/times.tsv`.

## 3. Cost (from the locked plan only)

- **Planning figure, §12:** US$7.99 for the t5 judge run, computed in the locked text as 7.514511 × 1,644 / 1,547 from v1.15's recorded t4 spend (US$7.514511 over 1,547 judged windows, both judges, the 5% repeat and retries). At the realised window count N, the dry run prints 7.514511 × N / 1,547 (US$0.0048575 per window); t5's N is known only after U0.
- **Cap and pause:** US$100 hard cap, pause at US$80 of recorded spend (v1.11 §7, Pablo's rule), enforced by v1.11's guard with the worst case reserved before every batch.
- **What the rehearsal's dollar figures are not.** The stub's "recorded spend" (US$11.18 for 3,002 records in case A) comes from token counts the stub invented; it says nothing about cost. The dry run's v1.11 projection line was computed on synthetic windows that are shorter than real ones. The guard simulation line ("every call at its worst case ... PAUSED at $80.03 after 2,229 calls") assumes 4,096 output tokens on every call; it is a bound on the worst case and was the same in every rehearsal case.
- t4 re-scoring and the exploratory t1 to t3 analysis cost US$0.

## 4. What the rehearsal ran and found

Cases (`rehearsal/scripts/chain_v1_21.sh OUT 10000`):

| Case | World | Labels | Expected | Got |
|---|---|---|---|---|
| A | tone independent of popularity | synthetic students, close to the truth | gate PASS; Paper B CONFIRMED | all seven rows CONFIRMED, gate PASS; Paper B V0 PASS (α 0.904), V1 CONFIRMED, verdict CONFIRMED. 366 s |
| B | tone tracks popularity | none (Paper B on hold) | H2_t5 FALSIFIED, gate FAIL | H2_t5, H5_t4 and H6_t5 FALSIFIED, H1_t5, H3_t5, H4 CONFIRMED, gate FAIL, consequence "NOT PASS". 880 s |
| C | 6% of windows never parse | none | Stage J halts on JUDGE_FAIL > 2% | HALT at Stage J's JUDGE_FAIL check: every wave × judge × category above 2%; no `stage_j_v1_21.json`, no Stage C (but see finding 5). 6 s |
| D | same world as A | synthetic students, noisy | gate PASS; Paper B INCONCLUSIVE | gate PASS; Paper B V0 FAIL (α 0.450), V1 MARGINAL, verdict INCONCLUSIVE; label stays provisional. 604 s |

All values above are SYNTHETIC. In every case the judge run took two passes, as designed: the first stopped on a simulated interruption with a batch in flight (rc 4), the second re-attached it without resending any item and finished (rc 0), then `--freeze`. In case A: 16 batches, 2,924 planned calls, 78 retries (73 second and 5 third attempts), 15 errored batch items, 3,002 records, 0 judge failures, zero records not produced by the stub. Stage J took under 2 s. Stage C took 6 to 15 minutes at 10,000 draws, while other runner lanes held the Mac's load average near 37, so these times are upper bounds. The paper was filled and built for A, B and D (8, 7 and 8 pages, watermark on every page). Every page of all three, and of two earlier 200-draw builds, was looked at; the fixes it led to (retry count, served-model list, OSF line, p-value display, a table that split a paragraph, wording that assumed H4 passed) are in the committed filler and template.

Every case ran with fake `ANTHROPIC_API_KEY` and `OPENAI_API_KEY` values in the test environment; the rehearsal removed every `*_API_KEY`, blocked provider SDK imports and socket connections, replaced the real dispatch and batch client with functions that raise, and asserted that every stored reply came from the stub (`run_record_SYNTHETIC.json`, `no_network.ASSERTED`).

Tests: `rehearsal/tests/test_rehearsal_v1_21.py`, 14 tests (no network, key removal, SDK and socket blocks, refusal to write inside the repository, batching with an interruption and re-attachment and retries, the dry run's cost and refusal lines, PASS and FAIL worlds, the JUDGE_FAIL halt, the v0.45 pins on the scratch checkout, the three Paper B paths, fill and build with the watermark rule, the locked declarations verbatim, voice check of the paper prose). The existing suites were re-run unchanged: scorer 63 (1 skipped), U0 26, judge 37, all OK.

Findings:
1. **The real `--stage J` and `--stage C` modes were not run on synthetic data, by design**: they pin the real t4 files and refuse anything else. The rehearsal calls the functions those modes call (`load_wave_dir` for t5, `load_u0_misses`, `stage_j_core`, `read_stage_j`, `misses_from_stage_j`, `v45_pins`, `presence_t5`, `stage_c_core`). Only `presence_t4` was replaced, because of its pin; the real pins were checked separately (section 0).
2. **`u0_t5_v1_21.py --synthetic` refuses any raw path that ends like v0.45's real one**, so the rehearsal's U0 reads a byte copy of the checkout file. No change needed.
3. **`judge_t5_v1_21.py --dry-run` counts a provider SDK as imported if its name is in `sys.modules`**, even as a blocked placeholder. A first rehearsal attempt that blocked SDKs that way made the dry run report "imported" and return 1. The rehearsal now blocks with an import hook. No effect on the real day.
4. The v1.15 raw t4 record is untracked (item 1.2). Its hash matches the pin today.
5. **A JUDGE_FAIL halt leaves two files behind.** `score_v1_21.write_stage_j` writes `unit_outcomes_t4_v1_21.csv` and `unit_outcomes_t5_v1_21.csv` before `stage_j_core` runs the 2% check, so after a halt they sit in `outputs/` with no `stage_j_v1_21.json`. They are part of the halt record: commit them with a DEVIATIONS entry. They are not a Stage J output, and Stage J's run-once guard (which looks only for `stage_j_v1_21.json`) would not stop a second run from overwriting them.
6. The paper path is new: `papers/v1_21/v1_21_paper_template.md`, `fill_paper_v1_21.py` and `scripts/build_paper_v1_21.py` (a path-only fork of v1.20's builder). Every number comes from the output files; the conflict-of-interest paragraph, the agency-work sentence, the AI-use statement and the lock date are read from the locked pre-registration at the tag; the provenance file records each input's SHA-256. The prose (abstract to limitations) has 0 hard hits on the voice checker.

## 5. Human labels: the two paths

- **Without labels (now).** The paper says Paper B is on hold, that no label was read, and that the score stays provisional. Under a PASS the locked consequence text already says "labelled provisional until Paper B".
- **With labels.** No Paper B scorer exists yet. The rehearsal scores synthetic students with Paper B §2's rules as written (V0 α among students ≥ 0.667 or INCONCLUSIVE; V1 α judge-vs-students ≥ 0.667 and the lower 95% bound of Δ ≥ -0.10; V2 bias within ±5 points; V3 nominal α on the evaluative flag; bootstrap 2,000, seed 111024), so the paper text for each outcome is ready. The real Paper B analysis belongs to Paper B's own pipeline.

## 6. Decisions for Pablo

1. DEVIATIONS Entry 2, push and OSF deposit for the post-lock U0 and judge files, before U0 runs (item 1.1).
2. What to do with v1.15's untracked raw t4 record before Mon 12/7 (item 1.2).
3. Who re-reads the judges' pages and prices on Mon 12/7 and attests `--prices-reread` and `--no-other-collection`, and when the run starts (no earlier than Mon 12/7 00:00 CST).
4. Paper B and the label: Paper B labels v1.11's windows (t1 to t3), and its consequence clause names v1.11's F and E scores. v1.21 §8 and §11 say TONE stays provisional "until Paper B". Whether a Paper B CONFIRMED lifts "provisional" from TONE as well needs Pablo's reading, written down before Paper B reports.
5. The paper: whether the v1.21 result is its own paper (the draft here, 7 to 8 pages) or a section of a later Sentiment paper, and whether it gets charts. The draft has tables only.
6. Pushing `rehearsal-v1.21` put v1.21-u0's two post-lock commits on origin under that branch name. If Pablo wants them published only with Entry 2, delete the remote branch.
