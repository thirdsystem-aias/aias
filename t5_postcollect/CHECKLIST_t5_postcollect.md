# t5 (v0.45) post-collection: checklist and one-command data lock

Prepared Tue 2026-12-01 (night of Mon Nov 30, CT) by a runner lane. Branch `t5-postcollect` from `origin/v0.45` (47f1748); no locked
file changed, no tag, no push to `v0.45`, nothing paid. Sources are v0.45 @ 47f1748 unless marked `rehearsal-t5` (5c3bdc0).

## Can the judge start on its own right after collection? No.

The locked order puts the paid judge coding **after** the acquisition tag is on origin: prereg §4.6 "Order after the lock"
items (4) tag `v0.45-acquisition-locked`, pushed, then (5) coding (`PRE_REGISTRATION_v0_45.md:260`); LOCK_STEPS 12 before 13
(`osf/v45/LOCK_STEPS.md:144-155`); RUNBOOK_t5 step 2 "push = Pablo's gate" (`rehearsal/RUNBOOK_t5.md:46`). The coder itself only
checks the prereg tag (`code_t5_v0_45.py:224`), so it would run earlier, but that would break the pre-registered order. So:

- `wait_and_check_t5.sh` waits for the collection to finish and runs every data-lock precondition (read-only), then STOPS
  and notifies (macOS notification + `_runner_tmp/t5_postcollect_status.json`).
- `datalock_t5.sh` does the rest in the locked order with a typed **GO** before each irreversible step. Pablo can run it
  himself (no Claude needed): about 70 s of machine time in the rehearsal plus the real judge calls.

## Ordered post-collection steps (locked plan)

| # | Step | Exact command (worktree `~/aias/_worktrees/v0.45`) | Inputs | Precondition | Source |
|---|---|---|---|---|---|
| 1 | Re-run pass (once, in the window) if the main pass exited 0 with < 876 answered | `echo "=== re-run pass $(date -u +%FT%TZ) ===" >> osf/v45/data/collect_v0_45.log && <step-10 command>` | raw file, journal | main pass `result: done`, < 876 answered, window open | LOCK_STEPS.md:137-142 |
| 2 | Acquisition lock | `git add osf/v45/data/t5_raw.jsonl osf/v45/data/t5_batches.jsonl osf/v45/data/collect_v0_45.log osf/v45/data/t5_availability_v0_45.json` (+ `t5_budget_state.json` if present) `&& git commit -m "v0.45 t5 acquisition: <answered>/876 calls answered, <lines> raw lines, recorded spend $<x> (t5_raw.jsonl sha256 <12>)" && git tag -a v0.45-acquisition-locked -m "AIAS v0.45 t5 raw answers locked (t5_raw.jsonl sha256 <full>)" HEAD && git push origin v0.45 && git push origin refs/tags/v0.45-acquisition-locked` | those files | no collection process, no open batch, `status_v0_45.py` read and its numbers reported | LOCK_STEPS.md:144-150; RUNBOOK_t5.md:46 |
| 3 | Coding with the J1 winner (paid, 72 judge calls) | `python3 -u osf/v45/scripts/code_t5_v0_45.py --code osf/v45/data/t5_raw.jsonl osf/v45/data/coded --judge claude-sonnet-5-5 > osf/v45/data/code_v0_45.log 2>&1`; commit tables + log | t5_raw.jsonl, probes, J1 record | prereg tag on origin (code:224), J1 judge = claude-sonnet-5-5 (code:233), coder blob = pin 2d36735d (code:215); order: after step 2 | LOCK_STEPS.md:154; RUNBOOK_t5.md:47; prereg §5.1 (:266-275) |
| 4 | Scoring once (Ranking pending, Grounding not measured) | `python3 osf/v45/scripts/score_v0_45.py --run --t4-dir T4 --t4-brand-table T4/v42_brand_table.csv --j1 osf/v45/data/judge_parity_J1_v0_45.json` (no `--ranking-stage2`, no `--component`); commit `osf/v45/v45_verdicts.json`, `v45_unit_table.csv`; tag `v0.45-scoring-locked`; push | T4 = `t4_raw.jsonl` at v0.42-acquisition-locked (sha256 f3109091…) + `coded/` and `v42_brand_table.csv` at v0.42-scoring-locked (31c64c6) | both v0.45 tags on origin (score:562-566); verdicts file absent (score:569-572); gates G1-G3 pass or HALT exit 4 (prereg §5.3, :281-288) | LOCK_STEPS.md:155; RUNBOOK_t5.md:48, :71-75 |
| 5 | S-Q sensitivity | `python3 osf/v45/sensitivity/quotes_v0_45.py --t5 --t4-dir T4 --t4-sq-dir osf/v45/sensitivity/t4_SQ --j1 osf/v45/data/judge_parity_J1_v0_45.json`; commit `osf/v45/sensitivity/out/` | same as 4 + `t4_SQ/` | primary verdicts exist, `out/` absent (quotes:251-254) | RUNBOOK_t5.md:49; DEVIATIONS Entry 2 |
| 6 | Tag `v0.45-scored` on the step-5 commit, push | `git tag -a v0.45-scored … && git push …` | | step 5 committed | RUNBOOK_t5.md:50 (new; "coordinator creates; push = Pablo's gate") |
| 7-18 | Merge pipeline, facts.json, charts, fill, PDFs, page look, copy, review, OSF, website | RUNBOOK_t5.md:51-62 | | runner | not in this kit |

## Judge setup (confirmed from the locked files, 2026-12-01)

- **Command:** row 3 above. **Model:** `claude-sonnet-5-5` (J1 PASS, 216/216 binary, `osf/v45/data/judge_parity_J1_v0_45.json`
  `"judge"`; DEVIATIONS Entry 1). Request as sent by the proxy: no temperature, `max_tokens` 10, `extra_body`
  `thinking: between_tools`, `output_config: effort low` (`code_t5_v0_45.py:74-80`; seen in the stub log of the fixture run).
- **Budget:** the judge sits inside the $2.50 judge reserve counted as spent from t5's first call (`budget_v0_45.py:106`;
  prereg §4.5 `:248`: at most 72 t5 judge calls of at most 1,500 input / 10 output tokens). J1 recorded $0.625662. The
  programme cap is $100 incl. the judge (prereg `:192`). The coder has no spend guard of its own and does not write its
  usage to a file (its proxy logs usage in memory only): the t5 judge cost is not recorded by the locked code.
- **Halt / refuse rules (locked):** exit 4 "HALT" if the v0.42 coder blob differs from the pin (`code_t5_v0_45.py:215`);
  exit 3 "REFUSED" on the real raw file if `v0.45-prereg-r1` is not on origin (`:224`) or if the judge has not passed J1
  (`:233`); `--judge` is refused on any other file (`:228`). A judge request that errors returns `R_ERR` without stopping
  (`scripts/score_v0_23.py:166-168`); `datalock_t5.sh` therefore refuses to commit if any `R_ERR` or "Judge error" appears.
- **Key:** `ANTHROPIC_API_KEY` set in the login shell (`zsh -ic`, name checked only).
- **Dry run:** the coder has no dry mode for the judge (`--judge` only on the real file). On a 3-row synthetic fixture
  (one v0.23 Phase A, one v0.19 Phase A, one Phase B call): `--code` offline (judge OFF) exit 0, "1 Phase A rows, 16 Phase
  B rows"; the same rows through `code_t5` with the stub client: 2 Phase A rows, 1 stub judge request with the request
  shape above. No network call.

## Sat (data-lock day) checklist

1. `cat ~/aias/_worktrees/_runner_tmp/t5_postcollect_status.json` (if the chain ran) or run
   `cd ~/aias/_worktrees/t5-postcollect && zsh t5_postcollect/datalock_t5.sh --check-only` (read-only; ~15 s).
2. Read the decision line: score now with Ranking pending and Grounding not measured (option a, RUNBOOK_t5.md:71-75).
3. `cd ~/aias/_worktrees/t5-postcollect && zsh t5_postcollect/datalock_t5.sh` and type `GO` at each prompt:
   commit+tag acquisition → push → paid judge coding → score once → tag scoring → push → S-Q → tag scored → push.
   Optional `COMMIT_TRAILER="Co-Authored-By: …"` for attribution lines. Re-running continues where it stopped.
4. Read `_runner_tmp/t5_budget_events.json` and `_runner_tmp/t5_facts_inputs.json`, then RUNBOOK_t5 steps 7-18.

## BUDGET_EVENTS (RUNBOOK_t5 step 8, fill_paper_v0_45.py:619-620)

The fill needs `BUDGET_EVENTS` = every budget-guard pause and stop, in words, `[]` if none, because `budget_v0_45.Ledger`
writes only approvals to `t5_budget_state.json` (approvals are added by the fill itself from that file). The value comes
from the collection log lines `HALT (pause|stop) in block N: {…'halt_reason': …}` (`acquire_v0_45.py:905`) and
`PAUSE (projection) after block N: {…}` (`:914`). `budget_events_t5.py` extracts them automatically (each `halt_reason`
copied verbatim, with its log line number) to `_runner_tmp/t5_budget_events.json`; a window stop is worded as such.
`datalock_t5.sh` runs it in step 0. Read the sentences before the fill; the wording is editable, the numbers are the log's.

## Locked tests on the day

`run_all_v0_45.py` gives 66 or 67 of 68, not always 67: besides the known `test_judge_and_parity_refuse_before_lock`
(DEVIATIONS Entry 1), `test_projection_pause_after_s1_run_1` failed in 5 of 5 full-suite runs in the v0.45 worktree
and 1 of 3 in the rehearsal clone on 2026-12-01, in 2 of 8 runs of `test_acquire*` alone, and passed under `python3 -m unittest`. Cause: the test's fake runner returns the ledger's `"wait"` as a status (thread race);
the real runners loop on `"wait"` (`acquire_v0_45.py:716-721`). `datalock_t5.sh` accepts these two only, re-running the
second on its own; the G2 sentence should say which failed.

## Rehearsal (SYNTHETIC, 2026-12-01 02:20-02:23 CT): `zsh t5_postcollect/rehearse_datalock_t5.sh`

Scratch clone of branch `rehearsal-t5` whose `origin` is a local bare repository in
`~/aias/_worktrees/_runner_tmp/t5pc_rehearsal/` (GitHub never contacted for writes); 876 synthetic t5 calls from the locked
tests' generator; a synthetic collection log with one $80 pause and an approval relaunch; judge = `rehearsal_stub/anthropic`
(answers "R2", no network) with a dummy key; t4 inputs real (from the v0.42 tags).

- Chain: waited 4 polls while the log showed a running invocation; after the final `result: done` line it ran
  `--check-only`: every precondition PASS, exit 0. Negative check: kit status `"running"` → REFUSED, exit 2.
- Full script with automatic GO (rehearsal only): A commit + tag + push (local origin) → B coding, 72 stub judge requests,
  0 R_ERR, 10 tables → C t4 inputs (sha256 checked), score once (10,000 draws), commit, tag, push → D S-Q (0 t5 cells
  differ: the generator writes no curly quotes), commit, tag `v0.45-scored`, push → E facts inputs. Exit 0, about 70 s
  from step 0 to the end. Second run: every stage skipped, exit 0.
- BUDGET_EVENTS extracted: `the budget guard paused collection in block 7 (category questions with web search, run 3)
  (spend $80.11 >= $80)` (synthetic numbers), with its log line.
- GitHub after the rehearsal: only `v0.45-prereg-r1`; no v0.45 tag created there.

## Open for Pablo / the runner

1. The data-lock push (step 2) is Pablo's gate; the chain cannot do it. Run `datalock_t5.sh` (or tell the runner GO).
2. `wait_and_check_t5.sh` is written, not launched (launch line in its header); the arm kit lane should know it reads
   `_runner_tmp/t5_arm/status.json` (`"state": "finished"`, written after 2026-12-03 06:00 UTC).
3. The t5 judge's own cost is not written by the locked coder; MC_Budget can only state the reserve and J1's recorded cost.
4. G2 wording on the day: 66 or 67 of 68 (flaky test above).
5. `v0.45-scored` vs `v0.45-scoring-locked`: the script makes both (two commits), as RUNBOOK_t5 plans (`:172-173`).
