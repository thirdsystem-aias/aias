# CHANGES, v0.49 pre-registration draft r4 to r5

Tue 2026-12-08, lane C16. Source: the independent review of r4 (`claude/review-v0-49-prereg-r4-dec08.md`, NOT READY). r4 and r0 to r3 are unchanged beside `PRE_REGISTRATION_v0_49_DRAFT_r5.md`. r5 is a draft, not locked. No tag, no OSF deposit, no paid call, no manifest.

## Blockers

| # | Item | What r5 does | Where |
|---|---|---|---|
| 1 | Persona floors unset; rule 2 of section 14 false | Persona simulation run as specified (seed 490300, 200 replicates, 299 draws; v0.40's 108 generic answers). Floors set by the rule written in the script before the run: F_P 0.01, F_R 0.10 rank positions, F_L 0.10 logits (r0 to r4: 0.05, 0.50, 0.25, no basis). Script, seed and output saved with SHA-256 (`simulate_v49_persona.py` `f6c944dc…`, output `f33c1b25…`, floors file `580c4445…`). Persona family no longer exploratory; rule 2 now true. | 7.4, 8, 14; DEVIATIONS Part E |
| 2 | Inputs and kit not frozen | `build_pa_v0_49.py` (tested on synthetic files; no PA count computed on real data). MA2 join table frozen (`12af8e0a…`) and r_MA2 source (`frozen/r_ma2_source_v0_49.json`). FDIC county field downloaded (`f2a230e0…`). `acquire_v0_49.py` (mock mode only, sockets blocked), `score_v0_49.py` (guards, parity gates, discriminant and persona families, joint-R2 bootstrap, sensitivities), `v49_persona.py`, `v49_coding.py`, `v49_xlsx.py`, `dry_run_v0_49.py`. 121 tests, all pass, run without `-I`. Full synthetic dry run through scoring saved in `dry_run_r5/`. D-P1 run on real v0.40 files: 2,821 answers, 27,647 mentions, 0 differing. List of frozen files with SHA-256: `FROZEN_FILES_r5.sha256` (not the manifest). | 3.4, 3.5, 5.3, 5.4, 9, 17; DEVIATIONS Part F |
| 3a | #64 coordination (choice 18) | The draft records a default; r5 applies it and says no answer is recorded. #64's draft needs the matching change, which r5 does not make. Listed for Pablo. | choices table row 18, For Pablo item 4, 16 |
| 3b | COI part of Entry 0 and v0.40 gap entry | Screen of the 35 units by the v0.62 Part F method, run Dec 8, with Arm A Part E carried forward and its quotes checked against the record. New ties: Delta (Iris), American (device, display and wallet deals), wallet-level ties for 15 more banks. Canonical v0.19 and v0.22 phrasings cited as precedent. v0.40 gap entry text written (Part H). Third S-COI list (without American and Delta) proposed; decision for Pablo. | 13, 10; DEVIATIONS Parts G and H |
| 3c | Study id and roadmap | Re-checked: no `v0.49*` tag, no other history, roadmap files unchanged. Kept provisional; both roadmap files are a lock-step item. | PHASE_ID row, 16 |
| 3d | Model re-read within 48 h | Written as an explicit pre-first-call gate, not a lock condition; `acquire_v0_49.py --collect` refuses without a fresh record. | 5.1, 16; DEVIATIONS Part I |

## Should-fix

| # | Item | What r5 does |
|---|---|---|
| 4 | Fable not re-estimated | Re-estimated like Carbon from the 12 Fable length-check records: $11.71 central, $17.05 high (r4 $7.93 / $11.20). MAIN $37.53 central, $66.60 high, margin $33.40 under the cap and $13.40 under the $80 pause ($32.50 and $12.50 with the length check). `cost_fable_r5.py`. Sections 11.1, For Pablo, summary. OPT_S1 left at its r4 figures and said so. |
| 5 | Stale r3 figures | Q0 "+$3.35 central" now +$4.89 (r5 per-call central; $4.40 at r4's). "Five runs adds about $9" now about $15.01 (2/5 of MAIN). |
| 6 | Missing headings | Added "### 7.4 Persona family" and "### 3.6 No convergent measure". |
| 7 | Unit-n floor | One floor: G3's 20 units, counting every unit with both values in the frozen join. Section 3.5 "floor of 12" removed; section 6 and G3 reworded. |
| 8 | Section 5.1 model rule | Newer flagship between lock and re-read: the locked model is kept unless retired, shut down or not served under its id. v0.45 section 4.3 replacement rule quoted (items 1 and 2), not cited. Served-id rule added (id must equal the requested id or the id plus an eight-digit date). |
| 9 | Degrees of freedom | Statement added in 5.6: the 36 length-check answers were used for the stop rule and cost only, not brand-coded for statistics, not used for the persona floors. DEVIATIONS Part A item 3 updated. |

## Nits

| # | Item | What r5 does |
|---|---|---|
| 10 | Persona cells omit Q0 | Section 6 now lists P0, Q0, Q1 to Q4. |
| 11 | "H49_Fam" tag | Now "Reading S-v028". |
| 12 | FALSIFIED iff p >= 0.05 | Kept, with a stated reading: "below the smallest effect the design reliably detects", with the simulated power (0% FALSIFIED at the floor effect, 30% at tau 0.75, 89% at tau 0.5, 99% under no effect). |
| 13 | "3% to 8%" | Now "2% to 8%". |
| 14 | Refused Fable batch: split or wait | Split to the number of requests that fit; with none fitting, stop and report; at $80 recorded spend, pause before the next batch or request and do not resume by itself. Section 5.3, 11.1; implemented and tested in `acquire_v0_49.py`. |
| 15 | "Closed in r1: the COI text" vs section 13 | Section 16 rewritten: r1's COI text is called a first version, completed in r5. |
| 16 | "DRAFT r0" intro | Marked as history; the file says DRAFT r5, not locked. |
| 17 | American Presence figures at two places | Recounted from v0.40's answers (DEVIATIONS Part E2). Section 3.1's figures (0.00 to 0.10 and 0.83 to 0.90 under v0.40's rule, 0.69 to 1.00 with bare aliases) use all 16 airline probes, 48 answers per provider. The ceiling reading in 7.5 (0.00, 0.94, 0.11 for American) uses the 6 generic probes only, 18 answers per provider; with bare aliases counted the same cells read 0.78, 1.00, 0.78. Both lines now say which set they use. |
| 18 | Untracked `length_check/out/dry_run/` | Not deleted. Moved (not removed) to the lane's scratch folder `_runner_tmp/r1208_ctl_C16/length_check_dry_run_moved/`. It is regenerable fake-data output of `--dry-run`. The worktree no longer carries it. |

## Corrections of fact found while doing the work

- BRAND data were collected in 2020 (familiarity, liking, memory) and 2024 (familiarity, liking), not 2023 and 2024. Familiarity 2020 (column H) is primary, as in v0.28; 2024 (column AJ) is sensitivity S-Fam24. The age limitation changes from two to three years to about six.
- PA_air: the local T-100 extract has no airport field. The source is the On-Time marketing-carrier file.
- PA_bank: the local SOD extract has no county field. County downloaded from the FDIC API.
- r_MA2: the paper gives reliability only for liking. Release-code split-half figures suggest recognition about 0.54, below G3. Pre-set 0.85 stays primary; code figures printed as S-rMA2-code. Decision for Pablo.
- C* (open item in 7.6): decided as not computed.

## New in the kit, not in the review

- Sensitivities S-Fam24 and S-rMA2-code (section 10), S6 uncentred Spearman, S-COI list 3.
- The persona simulation and the dry run are recorded in `osf/v49/DEVIATIONS.md` Parts E to I.

## Not done, by design

No lock, tag, manifest, OSF deposit, paid or real model call, or website change. `pa_window_v0_49.json` is a lock-step file. Nothing was written to v0.40's branch.
