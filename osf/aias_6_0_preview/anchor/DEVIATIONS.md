# DEVIATIONS — AIAS™ 6.0 Preview

## Entry 0 — ex ante (2026-11-10, draft r0, before the lock)

**Type:** ex ante (pre-lock record, conflict-of-interest carry-forward, anchor preamble). No t4 answer exists and no t4-based score has been read or computed.

**Pre-lock record (what was read and computed for the draft).** Read: the locked records cited in the pre-registration (AIAS 2.0 `osf/aias_2_0/aias_2_0_synthesis_data.json` and `aias_2_0_profiles.csv` at tag `aias-2-0-data-locked`; v1.9's content module at tag `v1.9-prereg-r1`; v1.10's verdict file on branch `v1.10`; v1.14's pre-registration, anchor and calibration file at tag `v1.14-prereg-r1`; v1.11's pre-registration and DEVIATIONS at tag `v1.11-prereg-r1` and branch `v1.11`); the unlocked texts for the lock of v1.12 (branch `v1.12` @ `5fd87f6`), v1.13 (branch `v1.13` @ `e98055f`) and v0.42 r2 (branch `v0.42` @ `61515b4`); the programme's CLAUDE.md, roadmap and STATUS.md. Computed: the synthetic precision note (`scoping/precision_aias_6_0_preview.py`, seed 600900, synthetic data only) and the cost arithmetic of §12 from v1.11's locked cost model. No archived answer was read and no statistic was computed on any archived or new data.

**Conflict of interest.** No brand selection and no collection. The five omnibus registries keep their source-phase handling as recorded in v1.10 DEVIATIONS Entries 0 and 2 and in v1.11 and v1.14 DEVIATIONS Entry 0: the v0.19 AKG → Denon substitution with the correction of November 10, 2026 (Denon owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025; source: HARMAN press release, Business Wire, September 23, 2025), and the v0.22 tier-2/3 supply relationships (Harman International audio systems, Samsung SDI battery cells, Samsung Display infotainment; non-competitive; no restriction on registry composition). Handling here: Denon stays in the primary analysis; every structure statistic is also reported without the Denon unit (sensitivity SA). No v0.22 brand is removed (supply, not ownership).

**Anchor preamble.** Content lock → `prereg/LOCK_MANIFEST_aias_6_0_preview.sha256` → commit → tag `aias-6-0-preview-prereg-r1` → push → `anchor/git_anchor_aias_6_0_preview.json` → OSF deposit of `prereg/`, `scoping/` and `anchor/`, SHA-256 verified → before the first t4-based component score (pre-registration §11.1). The scorer refuses to score without the tag and the anchor, and checks blindness at run time (MQ_Blind).


## Clarifications C1–C2 — ex ante (2026-11-10, r1, before the lock)

**Type:** ex ante. Found while wiring the r1 readers to the components' locked scorers; no t4 answer or t4-based score exists and none was read. No hypothesis, test, band, floor, seed, unit set, gate rule or wording rule changes. Text changed: §2 (Units), §11.2 (rows MQ_Lock and MQ_Join).

**C1 — MQ_Join on score maps that list only units with data (§2, §11.2).** As written, MQ_Join requires "every input carries the same 112 unit keys, 1:1". Two locked inputs cannot meet that: v1.14's Stage 1 output lists in `units[]` only the units named in at least one rankable answer (`score_v1_14.py`, `stage1_core`: the units of `unit_scores`, built from rankable rows; tag `v1.14-prereg-r1`), and v1.11's Stage J scores list only the units with judged windows (`score_v1_11.py`, `score_map`; tag `v1.11-prereg-r1`). A literal check would halt on valid locked outputs. In addition, v1.13 keys its units by its own (substrate, brand_id) (`v19`…, `brand_id`), not by the coder's (substrate, brand). Clarified: MQ_Join requires the same 112 keys 1:1 in every unit table (v0.42's brand table; v1.12's unit table; v1.13's units, mapped to the coder's keys through the `coder_key` column of its own `registries/brand_domains_v1_13.csv`, as v1.13 maps v1.14's and v1.12's units; S_t4's table; AIAS 2.0's t3 profile rows); a score map that lists only units with data (v1.14 Stage 1, v1.11 Stage J) must carry no key outside the 112 and no duplicate, and a unit it omits is NOT RATED on that part. MQ_Parity's equality of P_S0 and C\*_S0 is checked on every unit v1.14 lists. Effect on inference: none; no unit is added, removed or imputed, and every unknown, missing or duplicated key still halts.

**C2 — MQ_Lock and post-lock DEVIATIONS entries (§11.2, §14, §16).** MQ_Lock requires "every file in the lock manifest is unchanged", the manifest includes `anchor/DEVIATIONS.md` (§16), and §14 requires an entry in that file for every change after the lock. As written, the first post-lock entry would make `--run` refuse for good. Clarified: MQ_Lock checks every manifest file against the manifest at the tag and on disk; `anchor/DEVIATIONS.md` passes on disk if its locked text is an unchanged prefix of the current file (entries are appended, never edited); every other locked file must be byte-identical. Effect on inference: none.

**Pre-lock record (r1).** Read for r1 (code, schemas and record formats; no statistic was computed on archived or new data): the scorers and tests of v0.42 (branch `v0.42` @ `61515b4`), v1.12 (`v1.12` @ `5fd87f6`) and v1.13 (`v1.13` @ `e98055f`), and of v1.14 and v1.11 at tags `v1.14-prereg-r1` and `v1.11-prereg-r1`; the anchor writers of v1.12 and v1.13, v0.42's `LOCK_STEPS.md` and lock helpers, v1.14's anchor file; the header, `cell` column and row counts of `osf/v41/v41_three_wave_table.csv` (branch `v0.42`, blob `86168a68…`) and three of its rows (Denon, Rare Beauty, Pontiac) to confirm their unit keys; the header and status counts of v1.13's `registries/brand_domains_v1_13.csv` (blob `1143a404…`); the header, wave counts and SHA-256 of `osf/aias_2_0/aias_2_0_profiles.csv` at `aias-2-0-data-locked` (`022ef56e…`, as pinned in §7.3).


## Clarification C3 — ex ante (2026-11-10, evening, r1, before the lock)

**Type:** ex ante. No t4 answer or t4-based score exists and none was read. No hypothesis, test, band, floor, seed, unit set, gate rule or wording rule changes; the pre-registration text is unchanged.

**C3 — v1.14 re-locked as r2 before any t4 answer: crash fix only; no statistic changed.** v1.14's r1 Stage 1 would have stopped with an error, before writing `stage1_v1_14.json`, if a brand were ranked in search-on answers but never in search-off answers (its unit listing; v1.14 DEVIATIONS Entry 1). r2 fixes that listing only; R\*_S0, R\*_S1, their floor and rated sets, the Stage 1 and Stage 2 verdict rules and the output paths and fields read here are unchanged, and the functions this scorer imports from `scripts/score_v1_14.py` (`comparators`, `read_coded`, `dedupe_calls`, `excluded_calls`, `_models_dropped`, `read_jsonl_text`, `RANK_COLS`) are byte-identical in r2. The single pinned-input block (`INPUTS["v1.14"]`) now reads `lock_tag` `v1.14-prereg-r2`, `lock_commit` `a5feb4b1c4b9e9d19979129afcfd616a50b88c64`, `scorer_blob` `7aeb18316a23c699a0a6a4358e52ab09f9546ca9` (was `v1.14-prereg-r1`, `20fbc342…`, `c479004c…`); v1.14's Stage 1 output carries `prereg_tag` `v1.14-prereg-r2`, which the reader checks against the pin. The synthetic repository of the tests tags `v1.14-prereg-r2` and writes that `prereg_tag` accordingly (57 tests pass). `LOCK_STEPS.md` steps 0.2 and 1 name the r2 tag. Not changed here: this branch's own copy of `scripts/score_v1_14.py` (imported; still r1's file, blob `c479004c…`, which the test `test_imported_v1_14_is_the_locked_file` pins) and the pre-registration's citations of where r1's records were read.


## Clarification C4 — ex ante (2026-11-11, r1, before the lock)

**Type:** ex ante. Found by a pre-lock dry run of the whole t4 chain on a fake collection (no t4 answer or t4-based score exists; none was read). No hypothesis, test, band, floor, seed, unit set, gate rule or wording rule changes; the pre-registration text is unchanged.

**C4 — v1.12's record of an active H5 that does not gate (§16 item 2).** When v1.14's Stage 1 interim verdict is not SEPARABLE, v1.12 keeps H5 active but out of its gate (v1.12 SCORER_NOTES N35): its `paper_A_verdict` then lists `H5_Sep_Ranking` under `inactive` and records `h5_reported_not_gating`. `read_v112` read "listed under `inactive`" as "not active", so `check_activation` halted the run against the pin `h5_active_at_lock = true` in exactly that case (reproduced on the fake chain: `HALT: activation recorded by the component differs from the pin … {'v1.12_H5': (True, False)}`). `read_v112` now reports H5 as active when `h5_reported_not_gating` is present. Which v1.12 legs are carried (§6.2: H5 only when it gated) is unchanged. Tests: 2 added (`TestClarificationC4`); 59 of 59 pass. Effect on inference: none (a halt is removed).


## Clarification C5 — ex ante (2026-11-11, r1, before the lock)

**Type:** ex ante. No t4 answer or t4-based score exists and none was read. No hypothesis, test, band, floor, seed, unit set, gate rule or wording rule changes; the pre-registration text is unchanged.

**C5 — v0.42 scorer pin follows v0.42's clarification C27.** v0.42's C27 (branch `v0.42` @ `f1f3668`, local until v0.42's lock) writes its brand table's `pi_N3_<c>`, `phi_N3_<c>` and `phi_partition_N3_<c>` on the full N3 panel also when its drop rule excludes a model (before, v1.14's Stage 1 halted at MQ8 in that case, leaving the Preview's Ranking input NOT RUN), and resolves Gemini redirect domains in its descriptive 5. `INPUTS["v0.42"]["scorer_blob"]` is re-pinned from `3bbe58db…` to `934f09ae…`. The Preview recomputes P and C\* with `score_v1_14.comparators` from v0.42's coded tables and reads no v0.42 statistic; MQ_Parity compares them with v1.14's Stage 1. Revert together with v0.42's C27 if C27 is not accepted.

## Clarification C6 — ex ante (2026-11-11, r1, before the lock)

**Type:** ex ante, citation only. No t4 answer or t4-based score exists and none was read. No hypothesis, test, band, floor, seed, unit set, gate rule or wording rule changes; the scorer is unchanged by this clarification.

**C6 — v1.9 citation: SSRN 7685126 replaced by its Third System and OSF copy.** SSRN declined the v1.9 paper (abstract 7685126) on 2026-11-11. In the pre-registration's Lineage paragraph the citation "v1.9 (SSRN 7685126; C\*, no composite)" now reads "v1.9 (https://thirdsystem.ai/studies/v1-9/; OSF https://osf.io/ec6wh/files/osfstorage/6af1fd459966c813ee53ba87; C\*, no composite)". Nothing else in the pre-registration changes; every other mention of v1.9 names the study, not the SSRN number. Effect on inference: none.


## Entry 1 — ex post (2026-11-25): Sentiment's legacy-panel reading not delivered (plan §3.4, W2, SG)

**Type:** ex post: decided after the lock (2026-11-11) and filed 2026-11-30, before the data lock. The Preview has not been scored.

**What the plan says.** §3.4: without S_t4, "Sentiment is reported beside the profile as a separate reading on the legacy panel (v1.11's S at t3), labelled 'legacy panel; not on the Preview panel'". §6.6 W2: the headline "names Sentiment's separate legacy-panel reading". §10: sensitivity SG uses v1.11's S at t3.

**What happens instead.** v1.11 issued no verdict file: its judge stage halted under its own pre-registered rule. The Preview's scorer is therefore run without `--ref v1.11` (Preview calls 1 and 2, Pablo, Wed 2026-11-25, 7:15 am CT: "Ok to all"), so v1.11's legacy-panel S is not read: SG reads "not applicable: v1.11's legacy-panel S not read", and no legacy-panel Sentiment reading is printed beside the profile. Sentiment is NOT RUN (no S_t4 was pre-registered). The paper (§3.2, abstract W2 sentence, Table 8) and the report (finding 03) print the fallback as "pending" with this cause.

**Effect on inference.** None on any verdict: Sentiment is outside K whether or not the legacy reading is printed, and SG is a sensitivity that never changes a verdict (§10). One descriptive reading and one sensitivity are missing. The scorer, its inputs and its rules are unchanged.

## Entry 2 — ex post (2026-11-25): the report states the fixed headline in its own words (plan §6.6)

**Type:** ex post: decided after the lock (2026-11-11) and filed 2026-11-30, before the data lock. The Preview has not been scored.

**What the plan says.** §6.6 fixes the headline wording of every outcome class "before t4", with a column "What changes in the paper and report".

**What happens instead.** The paper prints the §6.6 headline word for word. The report (managerial register) prints an adapted sentence of the same outcome (Pablo, Wed 2026-11-25, 8:38 am CT, Preview report points 2 and 3): Presence and Consistency are not called "provisional" (they are published), and the no-structure-test outcome is said without paper wording or section numbers. Both are computed by the paper fill from the same outputs (`HEADLINE`, `REPORT_HEADLINE`), so the outcome, class, k and the parts named are the same. The report's scored table says so: "The paper prints that headline word for word. This report says the same result in plainer words."

**Effect on inference.** None: wording of the managerial register only.

## Entry 3 — ex post (2026-11-25): Ranking described as reported inside Presence (v1.16)

**Type:** ex post: decided after the lock (2026-11-11) and filed 2026-11-30, before the data lock. The Preview has not been scored.

**What the plan says.** Ranking is one of six parts, read from v1.14 with v1.14's gate (§3.3, §4.1).

**What happens instead.** v1.16, the last pre-registered Ranking redesign (tag `v1.16-prereg-r1`, locked Thu 2026-11-12, after this plan), returned MARGINAL against Presence; under its consequence clause the published score reports Ranking inside Presence. The Preview still analyses Ranking exactly as locked (v1.14's modal position and gate; nothing in the scorer changes), and its text says that the published score reports Ranking as part of Presence (Introduction, abstract, Discussion; report introduction and finding 03; Preview call 3, Pablo, Wed 2026-11-25, 7:15 am CT).

**Effect on inference.** None: description only.

## Entry 4 — ex post (2026-11-18): Cheil Worldwide paragraph added to the Declarations (plan §15)

**Type:** ex post: decided after the lock (2026-11-11) and filed 2026-11-30, before the data lock. The Preview has not been scored.

**What the plan says.** §15's conflict-of-interest statement names the v0.19 Denon correction and the v0.22 supply relationships.

**What happens instead.** The paper's Declarations and the report's disclosures add one item of record: Cheil Worldwide, a Samsung-group marketing company (Samsung Electronics holds 28.43%), or its agency Iris has done advertising, public-relations or search-marketing work for five registry brands (Chevrolet, BMW, Bentley, Jack Daniel's, Eucerin), from the conflict-of-interest screen of v0.62 (DEVIATIONS Entry 0, Part F). The paragraph is the dated v1.12 Declarations revision, applied to every study (Pablo, Wed 2026-11-18: "on everywhere"). The five brands stay in every analysis as locked; the plan specifies no sensitivity analysis without them, and none is added.

**Effect on inference.** None: a disclosure added; no unit, analysis or sensitivity changes.

## Entry 5 — ex post (2026-11-12): validated releases renamed AIAS 3.0 to 5.0 (plan §0, §4.5, §7.1)

**Type:** ex post: decided after the lock (2026-11-11) and filed 2026-11-30, before the data lock. The Preview has not been scored.

**What the plan says.** The validated releases are "AIAS 3.0–6.0", one per component in programme order (§0, §7.1; §4.5: Ranking 3.0, Sentiment 4.0, Coverage 5.0, Grounding 6.0).

**What happens instead.** The release names were changed on November 12, 2026, after the lock; the next releases are AIAS 3.0 to 5.0. The paper says so in Future Research ("the locked plan, written before the release names were changed on November 12, 2026, calls them AIAS 3.0–6.0"), and the report names AIAS 3.0 to 5.0. The programme order that the rules use (§4.5: which part is "earlier" in an I-test, which pair member a falsified S-test marks) is unchanged.

**Effect on inference.** None: names only.

## Entry 6 — ex post (2026-11-25): an exploratory note outside the locked plan (v1.20, v1.21)

**Type:** ex post: decided after the lock (2026-11-11) and filed 2026-11-30, before the data lock. The Preview has not been scored.

**What the plan says.** §6.6 W5: anything beyond the pre-registered statistics is labelled exploratory.

**What happens instead.** Section 3.2 carries one dated exploratory note (Preview call 1, Pablo, Wed 2026-11-25, 7:15 am CT): two later Sentiment studies, v1.20 (a re-scoring of v1.11's judge replies, tag `v1.20-prereg-r1`) and v1.21 (a redesigned measure, tag `v1.21-prereg-r1`, locked on November 24, 2026, before any t5 answer existed), are named, and the note says they are not inputs of the Preview and enter none of its results.

**Effect on inference.** None: no statistic, input or verdict.

## Entry 7 — ex post (2026-11-30): correlations of a part that did not pass, computed at fill time (plan §4.2, FAIL row)

**Type:** ex post: decided after the lock (2026-11-11) and filed 2026-11-30, before the data lock. The Preview has not been scored.

**What the plan says.** §4.2, FAIL or INSTRUMENT FAIL row: the part is excluded from the structure tests, "its correlations printed in an appendix table, descriptive".

**What happens instead.** The locked scorer prints descriptive correlations with the members of K only for MARGINAL parts (`structure()`, `descriptive_marginal_pairs`); for a FAIL part it prints none. If a part is FAIL at the data lock, the paper fill computes that appendix table with the locked scorer's own function (`score_aias_6_0_preview.s_test`, no permutation and no bootstrap, as for the MARGINAL rows) on the deposited per-unit profile (`profile_aias_6_0_preview.csv`), and the provenance file records this. Nothing is computed if no part is FAIL.

**Effect on inference.** None on any verdict (descriptive only). Filed now as a reporting clarification (Pablo, default on the control panel, 2026-11-30).
