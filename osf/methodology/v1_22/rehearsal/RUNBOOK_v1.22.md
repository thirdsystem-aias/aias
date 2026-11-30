# v1.22 Grounding Paper B — Stage 1 runbook (the day t5 is scored)

Written Sun 2026-11-29 (CT) by lane D of the AIAS runner, branch `v1.22-pipeline`, after an end-to-end rehearsal on
SYNTHETIC files (this folder). Locked text: `prereg/PRE_REGISTRATION_v1_22.md` at tag `v1.22-prereg-r1` (`d62c711`).
The locked scorer `scripts/score_v1_22.py` (SHA-256 `f2afe835fc4d731e0c84fc3156d7571bc5785a8d756b983d44c5ac83ff31b8ee`,
as in the lock manifest; a test checks it) is **not changed**;
everything new is in `postlock/scripts/` and only fills inputs or items the scorer does not write.

## 0. What has to exist first (and who makes it)

| # | Input | Expected path (repo `~/aias`, worktree shown) | Made by | Earliest |
|---|---|---|---|---|
| 1 | t₅ raw record | `~/aias/_worktrees/v0.45/osf/v45/data/t5_raw.jsonl`, tag `v0.45-acquisition-locked` **on origin** | v0.45 collection | after last call, Dec 3–6 |
| 2 | C5 arm raw (only if v0.45's guard paused S1 runs 2–3) | not fixed by the locked text — proposed `osf/methodology/v1_22/data/c5_t5_raw.jsonl` (ledger `osf/methodology/v1_22/data/c5_budget_state.json`) | C5 arm | inside t₅'s window |
| 3 | t₅ coded tables | `~/aias/_worktrees/v0.45/osf/v45/data/coded/v{19..23}_phase_{a,b}.csv` | `code_t5_v0_45.py --code` | after 1 |
| 4 | v0.45 scored once | `~/aias/_worktrees/v0.45/osf/v45/v45_verdicts.json`, `v45_unit_table.csv`, in a commit (its SHA = **V045_SCORED**) | `score_v0_45.py --run` | after 3 |
| 5 | Re-audit pass 3 records (C11) | `osf/methodology/v1_22/data/reaudit/v1_22_reaudit_records_pass3.jsonl` | `postlock/scripts/reaudit_pass3_v1_22.py --collect` | after t₅'s last call **and** after the C5 arm; Paper A's pass 1 took 70 min (07:15–08:25 UTC, 863 requests) |
| 6 | t₄ (archived) | `~/aias/_worktrees/v0.42/osf/v42/data/t4_raw.jsonl` (SHA-256 `f3109091…6d4bf`), `…/data/coded/`, `…/osf/v42/v42_brand_table.csv` (`792e14ad…af7f`, the ORIGINAL table, not `_corrected_2026-11-25`) | archived | now |
| 7 | probes | t₄ `~/aias/_worktrees/v0.42/osf/v42/prereg/probes_v0_42.jsonl`; t₅ `~/aias/_worktrees/v0.45/osf/v45/prereg/probes_v0_45.jsonl` | locked | now |

v0.45 scores **before** v1.22 Stage 1 (B-P3 reads v0.45's `P_t5_S0`), so v0.45's own scoring run cannot contain
HB2: v0.45 carries v1.22's `outputs/stage1/v122_hb2_for_v045.json` into its paper (C4).

**Wait rule.** Stage 1 runs once (its output folder must be empty). It does not need the re-audit for GB, but if it
runs before pass 3 is scored, S-SDRI-t5 is "not available" for good. The locked plan decides GB after t₅ is scored
**and** the re-audit ends, so run Stage 1 after step 3 below.

## 1. Commands, in order

Set once (zsh):

```zsh
W=~/aias/_worktrees/v1.22-pipeline            # or ~/aias/_worktrees/v1.22 after v1.22-pipeline is fast-forwarded into it
P=$W/osf/methodology/v1_22
V42=~/aias/_worktrees/v0.42/osf/v42
V45=~/aias/_worktrees/v0.45/osf/v45
V045_SCORED=<sha of v0.45's scored commit>
ps -axo command | grep -E "acquire_|--collect|--judge|--parity" | grep -v grep   # must print nothing (Mac rule)
```

**Step 1 — re-audit pass 3 (C11), no paid call, ~70 min.** Only when no paid job runs on the Mac.

```zsh
cd $P/postlock/scripts
python3 reaudit_pass3_v1_22.py --dry-run          # offline fixture run of the imported collector (no network)
nohup caffeinate -i python3 reaudit_pass3_v1_22.py --collect > $P/data/reaudit_pass3.log 2>&1 &
```
Refuses unless tag `v1.22-prereg-r1` is on origin and the anchor names it, the records file is absent and no paid
collection runs. Writes `data/reaudit/v1_22_reaudit_records_pass3.jsonl`, `window_pass3.json`, `raw/` (git-ignored).

**Step 2 — t₅ brand table in v0.42's schema (1 s).**

```zsh
python3 wave_brand_table_v1_22.py --raw $V45/data/t5_raw.jsonl --coded $V45/data/coded \
  --out $P/data/t5_brand_table_v1_22.csv --v045-unit-table $V45/v45_unit_table.csv --v045-verdicts $V45/v45_verdicts.json
```
Exit 0 needed. It cross-checks π̂ S0/S1 and φ S0 (with partition) against v0.45's unit table (binding when v0.45
excluded no model). Optional sanity first: the same script on t₄ with `--reproduce-t4 $V42/v42_brand_table.csv`
must say `"passed": true` (rehearsal: byte-for-byte equal).

**Step 3 — SDRI from pass 3 (< 1 s).**

```zsh
python3 reaudit_pass3_v1_22.py --sdri $P/data/reaudit/v1_22_reaudit_records_pass3.jsonl --out $P/data/reaudit/v1_22_sdri_t5.csv
```
Refuses if a QID tie has no adjudication: the runner writes `data/reaudit/qid_adjudication_v1_22_pass3.csv`
(`substrate,brand_id,decision`) and logs it in `postlock/DEVIATIONS_continued_v1_22.md` first (as v1.13 did).

**Step 4 — Stage 1 (locked scorer; rehearsal 98 s at 10,000 draws, 500 gap references).**

```zsh
cd $P/scripts
python3 score_v1_22.py --stage 1 \
  --t4 $V42/data/t4_raw.jsonl --t4-coded $V42/data/coded --t4-brand-table $V42/v42_brand_table.csv \
  --t5 $V45/data/t5_raw.jsonl --t5-coded $V45/data/coded --t5-brand-table $P/data/t5_brand_table_v1_22.csv \
  --probes-t4 $V42/prereg/probes_v0_42.jsonl --probes-t5 $V45/prereg/probes_v0_45.jsonl \
  --v045-unit-table $V45/v45_unit_table.csv --v045-scored-commit $V045_SCORED \
  --sdri-t5 $P/data/reaudit/v1_22_sdri_t5.csv  2>&1 | tee $P/outputs_stage1.log
# add  --t5-c5 $P/data/c5_t5_raw.jsonl  only if the C5 arm ran
```
Prints `Stage 1: GB <verdict>`. Writes `outputs/stage1/v122_stage1.json`, `v122_hb2_for_v045.json`,
`g_star_t4_v1_22.csv`, `g_star_t5_v1_22.csv`. A failed gate (B-P0…B-P3) stops it: log the fix in DEVIATIONS first.

**Step 5 — supplement (rehearsal 5 s).** Same inputs; MQ1/MQ2/MQ4/MQ6/MQ7/MQ8, S-IL-t1, D46 per wave, D48's R\* column.

```zsh
python3 ../postlock/scripts/stage1_supplement_v1_22.py \
  --t4 $V42/data/t4_raw.jsonl --t4-coded $V42/data/coded --t4-brand-table $V42/v42_brand_table.csv \
  --t5 $V45/data/t5_raw.jsonl --t5-coded $V45/data/coded --t5-brand-table $P/data/t5_brand_table_v1_22.csv \
  --sdri-t5 $P/data/reaudit/v1_22_sdri_t5.csv
```

**Step 6 — AIAS 4.0 hand-off check (read-only, 1 s).**

```zsh
python3 $P/rehearsal/check_aias4_interface_v1_22.py --out-dir $P/outputs
```
Runs 4.0's own `read_gate` / `mq_gate` on the real output: `outcome` PASS means 4.0 may run; REFUSED (GB ≠ PASS)
is the expected stop.

**Step 7 — record.** Commit `outputs/stage1/`, `outputs/stage1_supplement/`, `data/t5_brand_table_v1_22.csv*`,
`data/reaudit/` (not `raw/`), the log; tag **`v1.22-stage1-scored`** (the ref AIAS 4.0's config reads); push the
branch and the tag (never main). DEVIATIONS entry (ex post) with GB and the time.

## 2. Measured on the rehearsal (Mac, Sun 2026-11-29, SYNTHETIC files, 10,000 draws)

`rehearsal/REHEARSAL_TIMES.txt` is the run log (`zsh rehearsal/run_rehearsal_v1_22.sh`, 04:55:35–04:59:44 UTC
Mon 11/30 = Sun 11/29 10:55–10:59 pm CT). Per case: synthetic inputs 1 s; v0.45 stand-in scoring 19 s (default
draws; v0.45's own lane runs the real one); t₅ brand table + cross-check 1 s; SDRI 0 s; Stage 1 98.4 s (PASS case)
/ 98.6 s (FAIL case) + supplement 5.1 / 5.0 s; 4.0 check ≤ 1 s; 125 s per case end to end.

| Case | GB | HB1 (ρ_w S1 / S0, n) | HB2 (ρ_pw, p, n) | HB3 rel3 | HB4 | B-P0…B-P3 | AIAS 4.0 MQ_Gate |
|---|---|---|---|---|---|---|---|
| PASS (synthetic) | PASS | CONFIRMED (0.156 / 0.152, 88) | CONFIRMED (0.834, 0.0001, 81) | CONFIRMED 0.862 | CONFIRMED | all passed | ok |
| FAIL (synthetic) | FAIL | FALSIFIED (0.701 / 0.684, 81) | FALSIFIED (−0.114, 0.80, 74) | CONFIRMED 0.863 | CONFIRMED | all passed | Refused (GB = FAIL) |

These are synthetic numbers that check the plumbing; they say nothing about t₅.
With the real inputs in place, steps 2–6 take about 2 minutes; the re-audit (step 1, ~70 min) is the long pole on
our side. Reproduce: `zsh rehearsal/run_rehearsal_v1_22.sh` (seeds fixed; `synthetic/` and `out/*/stage1*` are
git-ignored and rebuilt by it).

## 3. To log before Stage 1 (proposed DEVIATIONS entry, ex ante)

Post-lock scripts added on 2026-11-29, before any t₅ answer exists; no hypothesis, statistic, band, floor, seed or
rule changes and `score_v1_22.py` is unchanged: (a) `wave_brand_table_v1_22.py` — t₅'s brand table in v0.42's schema
with v0.42's own functions, because v0.45 writes none (no φ on S1); (b) `reaudit_pass3_v1_22.py` — C11 collector
and SDRI with audit_v1_13 imported unchanged, because audit_v1_13 cannot write a pass 3; (c)
`stage1_supplement_v1_22.py` — MQ1–MQ8, S-IL-t1, D46 per wave and D48's R\* column, which the locked text names and
the locked scorer does not write. None enters GB.
