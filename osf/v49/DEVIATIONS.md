# v0.49 DEVIATIONS

Draft record, branch `mapa-discriminant-prereg`. Not deposited; nothing here is locked.

## Entry 0 (draft): what was seen before the lock

Written Mon 2026-12-07, Mac clock 07:28 CST (lane C14). Each line says what data was opened, by whom, and when. "Seen" means a person or a lane looked at the values, or computed from them, before this study's rules were set.

**Part A. Data of earlier phases that was seen.**

1. **v0.40 locked answers, usage fields only (token counts and per-call cost), for the cost estimate.** Thu 2026-12-03 (lane C2, r0) and again Mon 2026-12-07 07:22 CST (lane C14, to recompute for 1,380 calls). File `osf/v40/data/v40_raw.jsonl` at tag `v0.40-acquisition-locked`, SHA-256 `c43535e3d9f67e2686ea5d3b41f25e7bdc7bc4f980a350d51d06137c4f2d947f`. No answer text was read for this step. Script `osf/v49/prereg/cost_v0_49.py`.
2. **v0.40 locked answers, Presence by unit and provider, α_P, and Presence's correlation with market share.** Thu 2026-12-03, Mac clock 15:21 to 15:33 CST, by the independent pre-lock review R13, using v0.40's own coder on the same file. Values published in the review: Presence for the ten airline units under both coding rules (per provider), 35-unit pooled inter-provider correlations (0.870, 0.789, 0.745), α_P 0.924 (0.939 with bare aliases counted), ρ_w with market share 0.643 (0.668), the review's bootstrap interval for ρ\* [0.292, 0.924], the count of bank units with Presence 0 on all 16 probes (4) and on the 6 generic probes (12 of 35). **No PA count was correlated with Presence**, so the confirmatory PA statistic is unseen. These values were used to set two r1 choices: the category-scoped coding rule (§3.1) and gate G4 at 0.80 (§7.1). Lane C14 did not open the answer file for them; it read the review's published numbers.
3. **Nothing from v0.40's answers was used to tune the persona floors.** The persona simulation is still to be run (§8) and will be recorded here when it opens v0.40's generic-probe answers.

**Part B. Synthetic data.** The rule simulation of §8 (`simulate_v49_rules.py`, run Mon 2026-12-07 07:22 to 07:26 CST, seed 490400) uses synthetic data only. Its one real-data anchor is the review's published α_P of 0.92 to 0.94. No file of any phase, no registry and no survey response was read by it.

**Part C. To complete before the lock** (see §16 items 4 and 9): the conflict-of-interest screen of the 35 units by the method of v0.62 Part F; the screen of the outside measures; whether v1.11 Paper B had an ethics determination; the v0.40 DEVIATIONS entry that closes the gap in its record of unit ties.
