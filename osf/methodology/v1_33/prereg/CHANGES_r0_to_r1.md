# v1.33 (proposed): changes from DRAFT r0 to DRAFT r1

Lane C11 of the control chat, Sat 2026-12-05, from 09:39 CST (clock read), after review R46 (`r1205_ctl_R46/review-v1-33-prereg-r0-dec05.md`, SHA-256 `faadc0103293274c9d392f271178379c09d9d4d769ac9901a7b14951f6e7632d`). r0 (`PRE_REGISTRATION_v1_33_DRAFT_r0.md`, SHA-256 `63fa5b1e7f08f46153e509f96a0e3577663500a09b2919060b84348604044275`, commit `aae7a67`) is unchanged. Every rule change below was made on synthetic worlds only, before any TONE value exists. No paid call, no tag, no push, no OSF deposit, and no judge reply, valence, TONE, Presence or Consistency value read.

## Blocking items

| R46 | What r1 does | Where |
|---|---|---|
| B1, the nulls don't hold the level fixed | The lean is weighted by each channel's own retest (L = r^C/√ρ_C − r^Q/√ρ_Q, floored at 0.30), so a channel that repeats better doesn't carry more of the level into the lean. The brand permutation leaves the rule (it's reported) and a level-preserving **channel-label null** takes its place: within each category and wave the answers' channel labels are permuted, every channel's TONE is refitted, and R_T is recomputed, so each brand keeps its level and answers. The within-answer shuffle stays. The hypothesis now says what the nulls exclude. The simulation reports the CONFIRMED share in 1,000 no-lean worlds for each of three reliability settings: 41, 30 and 22 of 1,000 (equal noise, the quality channel noisier, much noisier); without the weights 43, 88 and 99. With a real lean of sd 0.25, 0.40 and 0.60 the rule confirms in 24, 66 and 133 of 200 worlds, so the level-preserving null costs power. | §2 (lean, nulls), §3.3, §4.1, §4.2, §5; `score_v1_33.py` (`lean_weights`, `r_t`, `Bank`, `label_null_p`, `shuffle_null_p`) |
| B2, inert bands | FALSIFIED iff R_T < 0.10. CONFIRMED iff R_T ≥ 0.20 and both p < .05. MARGINAL otherwise, with its reason recorded ("beyond chance but small" or "not beyond chance at this size"). The same form for H24_Lean_CrossQuestion and H24_Lean_J2. A MARGINAL that isn't beyond chance opens no typology (NOT ASSESSED); this reading was added after the quick synthetic run showed MARGINAL in about four in ten no-lean worlds. r0's "about 0.28" is corrected to about 0.32 (R46's critical value). §9 and the release sentences follow. | §4.2, §4.3, §4.4, §5, §9; `lean_replication_verdict`, `crossq_verdict`, `typology_cell`; tests |
| B3, structure null on one seed | Both machineries (and a third, S-PCPERM) run over 50 synthetic worlds per row on t4's structure: false types on a continuous lean and detection of three built-in types are reported side by side, with R46's own rates (r1's machinery: types in 2 of 50 continuous worlds, built-in types found in 3 of 50; v1.19's: 14 and 45 of 50). The one-seed sentence is gone; UNSTRUCTURED now reads "types weren't shown" with the detection rate beside it; v1.19's cell is printed beside every primary cell; the two limits of the normal null are stated; the cell is said not to be comparable one to one with v1.19's or v0.36's. | §4.3, §4.4, §5, Q9; `structure_arm(machinery=...)` |
| B4, lock items | The precision simulation ran (`scripts/simulate_precision_v1_33.py`, `dryrun/precision_v1_33_r1.json`), with t4's real answer structure standing in for both waves because t5's unit table doesn't exist yet (said in §5). v1.19's own `presence_tiers` replaces the placeholder (loaded from its tag with blob checks, with Paper A's `_finite` that it calls). PG3 ran and passed (`prereg/pg3_matcher_v1_33.py`, `.json`; counts only; the 20 coded tables pinned). The scorer gained the nulls, the tiers and the r1 rules; what's still to write is listed, with the rule that it's written after the lock against synthetic data only, tested and logged before v1.21's Stage C, and that the text governs. | §5, §8, §13, §14.1, §15 |

## Should-fix items

| R46 | What r1 does | Where |
|---|---|---|
| S1, judge runs | The runs' differences are stated (about 26 days apart, aliases, t4 capped and t5 not, v1.15's own halt) with their likely pull toward FALSIFIED or UNDETERMINED; MC_Cap becomes a per-channel balance check with a flag; S-CAP5 caps t5 like t4; S-SPLIT adds a same-run yardstick at t5; v1.32's judge-run check is reported if it runs. | §3.3, §4.4, §4.5, §7 |
| S2, level guard | Both jobs of the guard are stated; the simulation reports ρ_Q and ρ_C. | §3.3, §5 |
| S3, H24_Lean_Presence on noise | v1.21 §6's noise guard: UNDETERMINED unless the primary is CONFIRMED or MARGINAL beyond chance. | §4.2; `sep_verdict` |
| S4, NO TYPOLOGY beside UNDETERMINED | NOT ASSESSED for an UNDETERMINED primary (and for a MARGINAL not beyond chance). | §4.3; `typology_cell` |
| S5, Paper B rule | Cited from the program CLAUDE.md (line 335); v1.13 §8 kept as an example; v1.21 §11's "Paper B" identified as the human-label study. | For Pablo, §0 |
| S6, uneven channels and U's selection | The per-question window counts are stated (v0.23 CC-2, v0.19 q5); U is described as the brands named often enough on both kinds of question, in §2 and every release sentence; per-question shares added to the descriptives. | §2, §4.4, §7 |
| S7, v1.32 and v1.31 | Pinned to v1.32 r1b (`af497d0`); choice 7 restated against its batch; the pinning rule goes into both DEVIATIONS (open item); a t5 to v1.31 lean retest is out of scope; the coordinator's record that nobody splits v1.31's or v1.32's outputs by kind of question is an open item and part of the fallback. | §2, §0, §3.4, §14.1 |
| S8, lock target | Sun Dec 6, 4:00 pm CT; the cut is the tag on origin and its OSF hash verified before v1.21's first judge batch is sent. | For Pablo, §3.4, §6 |
| S9, blinding on disk | On-disk listing of the six `osf/methodology/v1_21/` folders (09:51 CST: no output file, no `outputs/` or `data/`); what exists and matters is named; the claim is v1.21 §4.1's. | §3.4, `anchor/DEVIATIONS.md` |
| S10, kit and tests | Tests added for the r1 rule, the weights, the noise guard, NOT ASSESSED, the bank's exact match to v1.21's `Comps`, and the end-to-end r1 path; the done and still-to-write lists are separate; the lock manifest hashes the draft after the COI copy. Multi-seed rates live in the simulation record. | §14.1, §13, §15; tests |

## Nits

1. t5's date is v0.45's recorded date (Dec 3; acquisition locked 08:04 CST). 2. The 0.28 is corrected (B2). 3. §9 is rewritten. 4. §10's sentence on acquisition is left as copied (v1.26's text, word for word). 5. The en dashes are inside the copied COI paragraph and stay. 6. The lane bookkeeping moved from §0 to §12. 7. "Why now" now says that after Stage J each brand's level is public and the lean isn't.

## Defaults

Every open question's default is now R46's answer (§14.2): Q1, Q2, Q4, Q5, Q7 and Q8 as r0 recommended; Q6 is r1's rule (R46 rejected r0's as written); Q9 keeps r1's structure machinery as primary only with both rates shown; Q3 locks early only if the four blocking items are closed, otherwise after the gate.
