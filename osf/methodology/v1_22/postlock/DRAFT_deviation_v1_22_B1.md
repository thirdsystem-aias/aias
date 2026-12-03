# DRAFT: proposed deviation-log text on HB3's unit count (for the coordinator and Pablo to decide; not yet an entry)

**Status: DRAFT.** Nothing in this file is part of the deviation log. It is not appended to `postlock/DEVIATIONS_continued_v1_22.md` and the anchor file (`anchor/DEVIATIONS.md`) is not touched. If the text below is accepted, it is appended to `postlock/DEVIATIONS_continued_v1_22.md` as the next entry (Entry 4), dated on the day it is appended; if it is declined, this file is deleted. Drafted Thu 2026-12-03, about 3:30 pm CT, by a lane of the AIAS runner, from Fable review E1, finding B1.

---

## Entry 4 (ex post, a wording gap found after Stage 1; no rule, statistic or verdict changes)

**Type:** ex post clarification. Written after Stage 1 (Entry 3) and after the review of the draft paper. It records a difference between the wording of the locked text and the locked scorer's order of operations. It changes no hypothesis, statistic, band, floor, seed, input, script or verdict.

**What.** Pre-registration §3.3 (HB3_Run_Reliability_t5) reads: "ρ_w for each run pair with ≥ 30 units rated in both; ... UNDETERMINED with fewer than 30 units in two or more of the three run pairs." The locked scorer imports v1.13's `reliability_test`, which calls v1.13's `paired()` for each run pair. `paired()` first drops every category with fewer than five units rated in both runs (`MIN_UNITS_PER_SUB` = 5, the rule every ρ_w in v1.13 and v1.22 applies; §2.2 of the paper) and only then counts the units against the floor of 30. §3.3 does not repeat that drop. Paper A's H3 (v1.13) used the same functions, so its 23, 27 and 24 units per pair were counted the same way.

**On the Stage 1 data** (`outputs/stage1/v122_stage1.json`, `results.HB3.pairs`): units rated in both runs were 32 (runs 1 and 2), 32 (runs 1 and 3) and 31 (runs 2 and 3). After the drop, 24 (automotive 4 and spirits 4 dropped), 32 (none dropped) and 27 (automotive 4 dropped). One pair reaches 30 under the scorer's count, so HB3 is UNDETERMINED; under the literal reading of §3.3 all three pairs would reach 30.

**Decision recorded.** The verdict stands as the locked scorer returned it (UNDETERMINED). The scorer is the locked instrument (SHA-256 `f2afe835fc4d731e0c84fc3156d7571bc5785a8d756b983d44c5ac83ff31b8ee`), and the general rule the paper states in its §2.2 ("only categories with at least five units in the comparison enter") applies to every ρ_w the study reports. No recomputation under the literal reading is reported as a verdict.

**Effect on inference.** None on GB, whatever HB3's verdict. HB1 is MARGINAL, so GB cannot be PASS; FAIL needs HB1 or HB4 FALSIFIED or R FAILED, and R cannot be FAILED while HB2 is CONFIRMED. Under §3.5, GB is MARGINAL for every HB3 verdict. No value under the literal count is computed here. The paper (§3.4, Table 4, Figure 3) gives both counts per pair, names the five-per-category rule and says the wording gap is noted.

**Open for the decision.** (1) Whether to append this entry. (2) Whether a later Grounding pre-registration should word any per-pair floor as "units rated in both, in categories with at least five such units".
