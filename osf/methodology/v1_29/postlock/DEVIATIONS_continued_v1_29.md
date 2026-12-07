# v1.29 DEVIATIONS (continued after the lock)

`anchor/DEVIATIONS.md` keeps its bytes as deposited; every later entry is here (pre-registration §13), deposited on OSF before the step it concerns.

## Entry PL-1 (ex post record, Mon 2026-12-07, written 03:16 CST by the clock): the anchor file and one guard refusal

Type: record. Written by the AIAS runner.

- `anchor/osf_anchor_v1_29.json` was committed at `4c342d48` (Mon 2026-12-07, about 3:12 am CT) from the control chat's deposit lists (`osf_ids_v129.txt`, `pub_v129.txt`): 37 files, each SHA-256 re-checked against the deposited worktree (0 mismatches) and against `git show 32054458` (only `anchor/DEVIATIONS.md` differs, by Entries 2 and 3).
- The first `--build` (about 3:09 am CT) was refused by `prereg_guard`: "osf_anchor_v1_29.json missing or does not name 2d5a47e6…". `git ls-remote --tags` returns the annotated tag object (`2d5a47e63cdc10ec9ae964e1131f311e114111af`), not the peeled commit, and the anchor file named only the commit. The fix restores the rule as written (the anchor names the tag): the field `tag_object` was added at `c4abe813`. No call was made before the refusal; no script, prompt, band or rule changed. Rule 2 asks for the entry before the fix; it is written after, here, before any collection step.
- Effect on inference: none.

## Entry PL-2 (ex ante, Mon 2026-12-07, written 03:16 CST by the clock): S_B, the probe file and the same-situation record, frozen before collection

Type: ex ante, before any collection call. Written by the AIAS runner.

Set building (`build_parallel_set_v1_29.py --build`, pid 11037) ran once, 09:10:02 to 09:12:14 UTC. Parity gates before the first paid request: W-P0, W-P1, W-P2, W-P3 all pass (`parity_prebuild_v1_29.json`). Author `gpt-6.2-sol` (OpenAI), checker `claude-sonnet-5-5` (Anthropic). Every category was accepted in 2 rounds (v0.19, v0.20, v0.21, v0.22, v0.23); calls used: 10 author, 10 checker. 70 CEPs; MC_SetRules agreement n 160, share 1.0; MC_Overlap flagged 0; MC_Leak flagged 0; automotive supply-tie flags 0. Status: complete.

Probe file and MC_BrandFree (`build_probes_v1_29.py --brandfree`): 145 probes (P0 70, P1 70, C0 5); 725 detector runs, 0 hits, passed.

Same-situation check (`--same-situation`, descriptive, no verdict), 09:13:37 UTC: 5 calls, all five categories readable; 11 S_B–S_A pairs judged the same situation, naming 10 S_B situations (SB-AU-WHERE-A, SB-AU-WHY-B, SB-HP-WHAT-A, SB-HP-WHAT-B, SB-HP-WHERE-A, SB-HP-WHOM-A, SB-HP-WHY-A, SB-SK-WHAT-A, SB-SK-WHEN-A, SB-SP-WHAT-A). Reported as §3.1 states; nothing is removed or rewritten.

Spend of these steps (sum of `usd` in `set_calls_v1_29.jsonl`): author $0.0523, checker $0.0918, same-situation $0.0442, total $0.1883, inside the study's $50 cap.

SHA-256 (frozen; any change after this entry is a new pre-registration):

| File | SHA-256 |
|---|---|
| `postlock/parallel_set_v1_29.json` | `c4f20fceed957dfa760dc4b8ec83cebb116af3cd7fe5b3d047c6f852d5dc931c` |
| `postlock/probes_v1_29.jsonl` | `38983ce1d679403230bad1616c58342a5be61dd332de3f307346a89c2cc7a548` |
| `postlock/same_situation_v1_29.json` | `40f1b2a4b535dbd0bd0ea9a2711d8d56b6388b96b2b1fdfd46b97985c0711171` |
| `postlock/mc_brandfree_v1_29.json` | `b7aacc619ffe6529a619472dc407a699a83ac8eca262bff8c633946cb7e9ca13` |
| `postlock/parity_prebuild_v1_29.json` | `114ff676d1667a80cac27b78a785998cb6f3656132dfe1241ff4fcf7107168c2` |
| `postlock/set_calls_v1_29.jsonl` | `4c437c6ef862aee1f4fff949b4519439cc0fde0dcd7db417fc0407f408274459` |

Next, in order (Entry 0 Part H): OSF deposit of `postlock/` with SHA-256 verified, `postlock/set_anchor_v1_29.json` (probe file SHA-256 and OSF verification time), then the queue record and `--collect`. Effect on inference: none; the set is fixed before any answer exists.
