# v0.49 DRAFT r5 to r6: what changed (Tue 2026-12-08, lane C17)

r6 answers the final review of r5 (R55, `review-v0-49-prereg-r5-dec08.md`: READY AFTER LISTED EDITS; 4 blocking, 7 should-fix, 11 nits) and writes in Pablo's five decisions as defaults. r0 to r5 are unchanged beside `PRE_REGISTRATION_v0_49_DRAFT_r6.md`. Section and line numbers below are r6's sections; R55's line numbers refer to r5.

No hypothesis, bound, seed, unit, probe, floor, model, price, cap or output limit changed. One rule changed by decision 2 (recognition's r_MA2, below). The persona simulation was not re-run: no floor rule changed, and the frozen simulation script, persona module, output and floors file are byte-identical to r5.

## Review R55 items

| Item | What R55 asked | What r6 did |
|---|---|---|
| B1 | The model gate refused when a newer flagship exists, against the text's "keep the locked model unless retired". | `acquire_v0_49.py`: the gate now needs `retired` false and `locked_model_is_newest_ga` present and boolean; a newer flagship (false) is recorded and passes. Docstrings (header and `check_model_reread`) updated. Test: a record with `locked_model_is_newest_ga = False` passes; a record with the field missing or not boolean raises. §5.1 sentence replaced with R55's wording. DEVIATIONS Part I item 1 replaced. |
| B2 | Gate G1 made the discriminant family UNDETERMINED when only the persona block was short; its denominator was the records present. | `score_v0_49.py`: `g1_discriminant()` = at least 98% of the 480 planned P0 calls and every model at least 90% of its 160 P0 calls; persona G1 = every model at least 90% of its 60 planned answers in each condition (the old `persona_g1`, unchanged); `mc_complete` is usable answers out of the 1,380 planned calls. `res["gates"]` reports `G1_discriminant`, `G1_persona`, `G1_detail`. §7.1 G1 replaced with R55's wording (no two-model fallback; a persona shortfall does not touch the discriminant family). Tests: one model's Q3 answers dropped (persona verdicts UNDETERMINED, discriminant not); 20 P0 records of one model dropped (discriminant G1 fails); the function's edge cases. |
| B3 | DEVIATIONS Part E must disclose the 07:42 smoke run and the edits after it. | Part E: "run once in full" qualified; the "has not been edited since" sentence qualified; R55's paragraph added (quick run, hashes, what changed, what did not, R55's exact reproduction, floors at the rule's minimum, the wall-clock field). `persona_simulation_v0_49_quick_out.json` copied unchanged from lane C16's scratch folder (SHA-256 `71adecae…c952` verified), committed beside the full output, listed in `FROZEN_FILES_r6.sha256`. §8 and §14 rule 6 mention it. |
| B4 | Part H contradicted v0.40's Entry 0 promise and its pending Entry 5. | Part H heading and sentence replaced with R55's text (adds to v0.40 Entry 5; Entry 0's rule bites for Delta and American; v0.40's own lane decides; no published v0.40 verdict changes). §13 sentence replaced. The lock-step item moved to "after the tag" (§16). v0.40's branch is not touched. |
| SF1 | S-COI promised for every result, coded for PA and familiarity only. | `score_v0_49.py`: S-COI for recognition (`S_COI_*_Rec`, at the primary 0.54, with 0.85 printed and no verdict word) and for the persona family (`sensitivities_persona.S_COI_*`: T_P, T_R and the tier contrasts for P and R, both baselines, seeds 490042 and 490043). §10, §13 and DEVIATIONS S-COI paragraph say what is coded. Tests added. |
| SF2 | S2 was a no-op on PA. | `S2_T3_Fam` (21 units) and `sensitivities_persona.S2_T3` (tier contrasts) added; `S2_T3_PA` kept (equal to the primary, as the test now asserts). §10 says where S2 bites. |
| SF3 | The registry office check of §3.4 was not wired. | R55's text-only option: §3.4 now says the builder refuses unless at least 99.9% of the SOD rows join a county and the SOD extract is pinned by hash; the unused optional registry check is described as optional in the `build_pa_v0_49.py` docstring. |
| SF4 | Pin the PA inputs. | §3.4 names the window (2025-08 to 2026-07) and the files. `build_pa_v0_49.write_window` now also writes the SHA-256 of the 12 On-Time files and of the SOD extract (`--write-window` requires `--sod-main`); `check_window_inputs` and a guard in `score_v0_49.check_run_guards` refuse a run if a file differs or the window file carries no hashes. Tests added. §9.2 mentions the guard. |
| SF5 | TD Bank wording in the programme's voice. | DEVIATIONS Part G row and §13 corrected as R55 wrote them ("issues"; the Samsung pages say "issued by TD Bank, N.A."). |
| SF6 | Envoy Air display sale mislabelled. | §13 item 4 and Part G "No tie found" paragraph: the purchase is of Samsung Electronics America's commercial displays, not of the Samsung Display subsidiary. |
| SF7 | Cite Arm A's locked record. | §13: "locked in tag `arm-a-prereg-r1`, commit `76b10881`; unchanged at `12d72fcb`". The v0.19 AKG to Denon citation stays at the pre-registration §2.3 and Declaration (CLAUDE.md's "DEVIATIONS Entry 1" is not used). |
| NIT 1 | "unlisted words have share 0". | "0.05 or less" (§8). |
| NIT 2 | "tau = 3.0" not in the table. | Reworded to "the most, 16%, in the τ = 3.0 world of the output file, which the table above does not list" (§8). |
| NIT 3 | American's figures in a different order. | §7.5 uses Part E2's order and names the slots C1, C2, C3 (0.00, 0.11, 0.94; bare aliases 0.78, 0.78, 1.00). |
| NIT 4 | Part C stale. | Closed (DEVIATIONS Part C). |
| NIT 5 | `v49_rules.py` docstring stale. | Docstring only: "The scorer (score_v0_49.py) imports these", and the title line says it was written in r1 and frozen in r6. No code change. |
| NIT 6 | "Cheil's Iris agency tie" outside §13. | "carry ties found by the §13 screen" (For Pablo, item 3). |
| NIT 7 | State precedence and the G4 unit set. | §7.2 "Precedence within a test" paragraph (FALSIFIED applies); §7.1 G4 "computed on the units of the test (23 or 28)". |
| NIT 8 | Galaxy Tab 2011 was Samsung Mobile. | §13 and Part G: "Samsung's US business (Samsung Electronics America; in 2011, Samsung Mobile)". |
| NIT 9 | v0.45 item 5. | §5.1 quotes item 5's sentence ("The script change is limited to the panel entry and the price table.") so a replacement does not open the kit. |
| NIT 10 | The lock manifest should list every file under `osf/v49`. | `FROZEN_FILES_r6.sha256` adds the §8 precision outputs, the quick output and `length_check/out/*`; the lock manifest (lock step, `LOCK_STEPS_v0_49.md`) lists every tracked file under `osf/v49`. |
| NIT 11 | Status lines to update at the lock. | The r6 draft carries draft status lines; the lock text is made from r6 by exact-string substitutions listed in `LOCK_STEPS_v0_49.md` (subtitle, intro sentence, status and PHASE_ID rows, §11.2 lock bullet, fill-ins for Pablo's ok, the lock time, t6's record path and the id check). §16 is closed in r6 except the lock steps. |

## Decisions written in as defaults (control chat collecting Pablo's ok; recorded at the lock as FILL_PABLO_OK)

1. **Persona floors:** 0.01 / 0.10 / 0.10, as r5. "For Pablo" item 1 adds R55's reading of what CONFIRMED will mean.
2. **r_MA2 (the third option):** primary r_MA2 is the smaller of the pre-set 0.85 and the release-code figure. Familiarity 0.85 (code 0.96 printed as S-rMA2-code); recognition 0.54 (0.85 printed as S-rMA2-preset). H49_Disc_Rec is UNDETERMINED by gate G3, fixed before any data. R55's wording used in §3.5, §7.3, §10, §15 item 5, choices row 20; R55's synthetic result added to §8 (reading item 5) and "For Pablo" item 2. Code: `R_FAM`, `R_REC`, per-test G3, `reason` and `rho_w_point` on the recognition entry, verdict words removed from its printed numbers at other reliabilities. Tests updated (`at_other_r["0.54"]` replaced by the primary entry; recognition UNDETERMINED in both dry-run worlds).
3. **COI:** American and Delta flagged, with the persona and recognition sensitivities (SF1). The paper is to say that list 3 leaves one airline leader.
4. **Choice 18:** default; stated not to be a v0.49 lock condition (row 18, "For Pablo" item 4, §16).
5. **Study id v0.49:** kept; repo roadmap in the lock commit, master roadmap separately (outside git).

## Files

Changed: `acquire_v0_49.py`, `score_v0_49.py`, `build_pa_v0_49.py`, `v49_rules.py` (docstring), `test_v49_kit_r5.py` (85 tests; name kept), `../DEVIATIONS.md` (Parts C, E, G, H, I edited; Part J added). New: `PRE_REGISTRATION_v0_49_DRAFT_r6.md`, `CHANGES_r5_to_r6.md`, `persona_simulation_v0_49_quick_out.json`, `dry_run_r6/`, `FROZEN_FILES_r6.sha256`. Unchanged and still frozen: every other file of `FROZEN_FILES_r5.sha256`.

## Checks

Tests (run from this directory, without `-I`): 17 + 85 + 27 = 129, all OK (r5: 121). Synthetic dry run, both worlds, with v0.40's raw answers and mention table (D-P1 PASS: 2,821 answers, 27,647 mentions, 0 differing): outputs in `dry_run_r6/`. Versus `dry_run_r5/`: the family and persona verdicts are unchanged; `H49_Disc_Rec` is UNDETERMINED by G3; new keys for the added sensitivities and gates. See the commit message for the hashes.
