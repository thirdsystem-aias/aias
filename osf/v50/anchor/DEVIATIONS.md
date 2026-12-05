# v0.50 (#62): DEVIATIONS

AIAS™ Measurement Program, Third System™. Study v0.50, "Predictive validity on the monthly snapshots". Pre-registration: `osf/v50/prereg/PRE_REGISTRATION_v0_50.md`, tag `v0.50-prereg-r1`. Every entry is dated and recorded before the data it could affect, with its type, the locked text quoted where it applies, the handling and the effect on inference (§13).

## Entry 0 (ex ante, written before the lock, Sat 2026-12-05)

Type: record. Written by lane C9 of the control chat at the coordinator's request, in the lock commit. Part C is the coordinator's to confirm before the tag.

### A. Conflict of interest, carried forward

The handling is the one the locked text's Declarations state (§10: v1.26 §10 at `f0eff7d`, word for word, with three listed changes), carried forward from the source records it cites; this entry adds nothing to it. Every test is also reported without Denon and the five agency-tie brands of §10 (sensitivity S-COI: `v0.19|Denon`, `v0.20|Eucerin`, `v0.22|BMW`, `v0.22|Bentley`, `v0.22|Chevrolet`, `v0.23|S03`). The panel holds no bank.

### B. The record of the December 2026 snapshot

As §9.1 of the locked text gives it, compiled by lane C9 on Dec 3 from names, logs and other lanes' reports, without reading a snapshot value:

- The runner took the snapshot on Tue Dec 1 with v0.43's locked script (commit `dd78374`, 00:12 CST), which prints only request and missing counts; its console log holds checks, counts, the output folder and the push.
- The control chat deposited it on OSF `ec6wh`, `v43/data/trends_raw/snapshot_2026-12-01/`. The deposit log (`runbooks/RB-02_v043_snapshots.md`, commit `64bd267`) records 10:43:39 to 10:45:46 UTC, "28 JSON files, 1,851,317 B", "28 of 28 SHA-256 and sizes match": file counts, bytes and hash matches, no value.
- The runner's Dec 1 discovery sweep read t₄ scores and answers and v0.40 and v0.44 files; its "Data read" list names no v0.43 file, no snapshot and no Google Trends series.
- Lane G1's scratch folder (`r1203_ctl_G1/`) lists the snapshot's 28 file paths in two tree listings; no file of the snapshot was copied there.
- Lanes A18, R10, R17, C5, R35 and C9 state in writing that they didn't open it. One copy is on this Mac, in the `_worktrees/v0.43` checkout.

### C. Outside the drafting lanes' reach (the coordinator confirms before the tag)

The chats and cloud sessions from Dec 1 to the lock, the OSF upload's console output beyond the deposit log of B, and OSF's download counts. The coordinator confirms, before the tag, that none of these shows a value of the December snapshot, or of any week after 2026-11-07, read for analysis; any statistic computed on such a week; or any preview of §4.6 (p) computed since r1's commit `166ebfc`. If the coordinator can't confirm it, the grade below becomes b and the lock stops (§4.6).

**The coordinator's confirmation (control chat, Sat 2026-12-05, 5:00 pm CT, before the tag).** What was checked: (1) the chats in Pablo's account updated since Dec 1, listed (four: a student labelling exercise, PhD routes, a vendor comparison and the book) and searched for snapshot, Google Trends and search-interest terms; (2) the program's project documents, searched the same way; (3) OSF's download counts for the 28 files of `v43/data/trends_raw/snapshot_2026-12-01/`, read through the public API at 4:57 pm CT: 0 for each; (4) the OSF upload's console output of Dec 1, which prints file names, sizes and hash checks only, as the deposit log of B records. None of these shows a value of the December snapshot, a search-interest value of a week after 2026-11-07 for these units, a statistic computed on such a week, or a preview of §4.6 (p). The project documents that mention the snapshot say it was listed by name and not opened. Limit: the scheduled runner's own cloud sessions can't be searched from the control chat beyond their panel and project records; part B records the runner's Dec 1 snapshot run and discovery sweep. On this record the coordinator confirms part C, and the grade below stays (a). This confirmation is committed on top of the lock commit `6fe0a22`, and the tag `v0.50-prereg-r1` goes on that commit.

### D. Previews

None is known to have been computed. Lanes C5, C9 and R35 state that they computed none, and review R17 found no trace of "any all-weeks, horizon-by-horizon or 2025-level statistic" (Dec 3). Gate V-P4 (E) isn't a preview (§4.6 (p)). Until v0.50's scoring run, any analysis that relates an AIAS score of these units to v0.43's Stage 1 search data waits (§14).

### E. Gates at the lock

Every gate passed on Sat 2026-12-05 at 10:01 CST (`prereg/lock_gates_v0_50.json`): V-P0, V-P1, V-P2(a), V-P3 and V-P5; V-P2(b) on 112 of 112 units, largest difference 0.0, from byte-identical copies of v0.42's locked outputs at tag `v0.42-scoring-locked` (`registries/inputs/v42/`); V-P4 with ρ = −0.1859935412130373 and n = 105, equal to `v43_stage1_verdicts.json`. V-P4 read Stage 1's three main pulls (weeks to 2026-11-07) inside the gate and printed nothing else.

### F. ID and OSF path

Sat 2026-12-05, 9:59 am CT: `git ls-remote --tags origin 'v0.50*'` returned no tag; no local tag `v0.5*`; no local or remote-tracking branch whose name contains "50"; no deposit record in `runbooks/` names OSF path `v50/` (checked by name only; OSF itself wasn't queried).

### G. Inputs whose status the run depends on

GB is MARGINAL (`verdicts.GB` of `osf/methodology/v1_22/outputs/stage1/v122_stage1.json` at `c0b92d2`, tag `v1.22-stage1-scored`), so `H62_Grounding` is NOT IN FORCE. v1.21 has tag `v1.21-prereg-r1` and no scoring tag; D7 waits for entry I.5. D6 runs if v0.45 is scored by the run.

### H. Choices

Pablo approved R35's answers to choices 1 to 13 and choice 14 (i) on Sat Dec 5, 2026 at 9:08 am CT, through the control chat. The scorer carries `PRIMARY_LEVEL = "early"`.

### I. Ex ante entries to follow (each dated before the data it bears on)

1. SerpAPI's terms page and the account call, before V1 (Wed 2027-02-03).
2. Other users of the SerpAPI key in February, before V1.
3. The N3 models' training cut-off dates, before the scoring run (D4 only).
4. The t₃ artifact count (limitation 9), before the scoring run.
5. v1.21's status, before the scoring run.
6. The Zenodo token, before Thu 2027-02-18.
7. R10's Stage 2 amendment, v0.43's decision, before the closure record and in any case before Stage 2's first pull.
8. The closure record, about Fri 2027-01-29.
9. The optional lean estimate, any time before the scoring run.

In every later text, a lag result short of CONFIRMED is "not shown", never "not there" (§4.5 (d)).

### Grade

The grade is (a) on the record of B, subject to C. The scorer reads the next line, which carries nothing else.

PRIOR_LOOK_GRADE: a

## Entry 1 (the lock, Sat 2026-12-05)

Type: record. The lock commit on branch `snapshots-predictive-prereg` adds the locked text, this file, `prereg/lock_gates_v0_50.json`, `registries/inputs/v42/` and `prereg/LOCK_MANIFEST_v0_50.sha256`, which lists every pinned file with its SHA-256. The runner puts tag `v0.50-prereg-r1` on that commit, pushes the branch and the tag, and deposits `prereg/`, `anchor/`, `registries/` and `scripts/` at OSF `ec6wh` → `v50/` with a hash check. Only after that may V1 be sent or a snapshot be opened for v0.50 (§13).
