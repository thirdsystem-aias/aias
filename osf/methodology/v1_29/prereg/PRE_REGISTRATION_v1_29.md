---
title: "AIAS v1.29: Coverage, Paper B (new collection). Sensitivity to the choice of situation set, with an AI-written parallel set under Paper A's rules and cue types (#32b)"
subtitle: "Pre-registration, locked text (locked in a local commit; not yet tagged, pushed or deposited)"
date: "Sunday, December 6, 2026"
---

AIAS™ Measurement Program, Third System™. Full study list #32, second half ("#32b" in v1.19 §3.3 and decision D3), AI-written variant. Pre-registration, **locked text** of Sunday 2026-12-06 (the rest of this paragraph and the next describe DRAFT r2, which DRAFT r3 and this text build on), written as DRAFT r2 on Saturday 2026-12-05 from 8:55 am CT (clock read 08:55:09 CST) by lane C4b of the control chat, from DRAFT r1 (SHA-256 `9d8f8423570f813f67506534de4046e5065676d9d39989ef07045e12ede168f9`, committed Thu Dec 3 by 4:59 pm CT) and the pre-lock review R43 (Sat Dec 5, written by 8:54 am CT; 3 blocking, 7 should-fix, 7 nits; it found 18 of R25's 25 items fixed and 6 partly fixed). `CHANGES_r1_to_r2.md` maps every R43 item to what changed; `CHANGES_r0_to_r1.md` stays as the record of r1. r0 and r1 stay unchanged beside this file. **Locked in a local commit on branch `coverage-set-prereg`; not yet tagged, pushed, deposited or sent.** The only model calls so far are the two pre-lock trials on "running shoes" (§3.1, Entry 1); no Coverage answer of this study exists. v1.26 was collected and scored on Sat Dec 5 (§6.2); this lane didn't open any of its outputs. Every number below is copied from a named file or computed by a script in this folder and labelled as an estimate where it is one (§5, §6).

**What r2 may change (NB1).** r1 was written and committed before v1.26's first call. r2 changes no band, floor, seed, tier, verdict rule or prediction of r1. Its edits to §2, §4 and §9 come from review R43 (which didn't open v1.26's outputs either) and are printed word by word in `prereg/sections_diff_r1_r2_v1_29.txt` (`prereg/diff_sections_v1_29.py`, 6 changed paragraphs): one clause on the tie rule (§2); in §4, where H32b_SameUniverse's label is kept in the verdict file, the removal of three untested readings that leaned on Δ_A (one in the MARGINAL row, two in the FALSIFIED row), the simulation's rates in the FALSIFIED row, an interrupted set building added to VOID (a), and a note under VOID (f); and §9's heading. None of them concerns H32b_Retest, the statistic v1.26's result bears on.

**What r3 changed (Sun 2026-12-06, lane C13; kept in the locked text).** The pre-lock trial of r2's set builder ran on Sun 2026-12-06 at 6:33 pm CT (record `prereg/trial_v1_29.json`, SHA-256 `48b93342e02cf042142c953098da4c5f0e3c06675b40c491749ccfaa7c6c29ea`; 6 calls, $0.031896). Twelve of the 14 round-1 sentences were accepted (fail share 0.143, under the 0.20 threshold), but the category did not complete: two slots failed rule 9 (a repeated situation) in all three rounds, because the author wrote the same sentences again each time. Under r2's rule ("the procedure stands iff the share is at most 0.20 and the trial category completes") the decision was "change the procedure before the lock". r3 makes one change (Fix A): when the author regenerates a slot that failed rule 9, the regeneration text now shows the closest other situation in the category and its overlap score, and asks for a different situation instead of a reworded one (Appendix A3, `prereg/regen_collision_prompt_v1_29.txt`). The 0.60 threshold, the 3 rounds, the call caps, the cost cap, every hypothesis, band, seed, tier, verdict rule and prediction stay as in r2. The shown sentence is always one of S_B's own sentences from the same category, never one of S_A's. The trial was re-run once under r3 with its own record and marker (`prereg/trial_r3_v1_29.json`, SHA-256 `4195fa4942d6400fdf80e4b4f36fce2f3e4792ec13fb325e58f48f852addb750`, `trial_state_r3_v1_29.json`); the same decision rule applied, and the decision was "procedure stands" (§3.1). Trial sentences never enter S_B. `prereg/CHANGES_r2_to_r3.md` lists the change and its tests.

Pre-registrant: Pablo Ulpiano González Castro.

**Marks.** **OPEN** = not settled (none stands at the lock except where Lock status says so). **Default, pending Pablo's ok** = a choice the draft made; at the lock every default D1 to D13 stands as written, because Pablo accepted them (Lock status, O1).

## Lock status (read first)

**Locked on Sun 2026-12-06 at 18:39:27 CST (00:39:27 UTC) in a local commit on branch `coverage-set-prereg`** (built by lane C13 from DRAFT r3). Not tagged, not pushed, not deposited: the tag `v1.29-prereg-r1`, the push and the OSF deposit are the runner's. The five items that were OPEN at r2 stand as follows.

| # | Item | State at the lock |
|---|---|---|
| O1 | Pablo's answers on D1 to D13 | **Closed.** Pablo's answer, relayed by the control chat: "As you suggest ok", Sat 2026-12-05, 4:48 pm CT. It covers D1 to D13, including D2 (the AI-written set replaces the human-authored set promised in v1.12 R10 and v1.19 §3.3, a declared deviation, Entry 0 Part F) and D13 (the AI-use statement names GPT-6.2 Sol, §10). The text of the answer is recorded as relayed; no other approval is claimed |
| O2 | Pre-lock trial of the set builder on "running shoes" (D11) | **Closed.** Run twice inside Pablo's ok (at most 3 author and 3 checker calls and $1.03 per trial; $0.058676 for both). r2 trial, Sun 2026-12-06, 6:33 pm CT: 12 of 14 round-1 sentences accepted (fail share 0.143), category not completed, decision "change the procedure" (`prereg/trial_v1_29.json`, SHA-256 `48b93342e02cf042142c953098da4c5f0e3c06675b40c491749ccfaa7c6c29ea`). r3 trial after Fix A, 6:38 pm CT: 13 of 14 accepted (fail share 0.071), category complete in round 2, decision "procedure stands" (`prereg/trial_r3_v1_29.json`, SHA-256 `4195fa4942d6400fdf80e4b4f36fce2f3e4792ec13fb325e58f48f852addb750`). §3.1 has the numbers |
| O3 | Study ID re-check at the tag | Local tags and branches and origin's tags and branches (`git ls-remote`, read only, Sun 2026-12-06): no name with v1.29 except this study's own local branch. OSF `methodology/v1_29` stays for the coordinator at the deposit (Entry 1) |
| O4 | A check against R43's list | The r2 draft was checked against R43 by the lane that wrote it (`CHANGES_r1_to_r2.md`). No separate review file exists for r3, whose only change is Fix A; the section diffs (`prereg/sections_diff_r1_lock_v1_29.txt`) show that §2, §4 and §9 carry r2's wording |
| O5 | Record of what was seen of v1.26 | Entry 1 holds the text. Lane C13 opened no v1.26 output. Whether the coordinator and Pablo saw any is not stated to this lane; the line is theirs to add before the tag |

**Lock rule (unchanged from r0).** This pre-registration locks on Pablo's ok through the control chat, or 24 hours after the final text reaches him if he says nothing, whichever comes first (Pablo's lock rule of Thu 12/3, 8:18 am, as v1.26). Pablo's ok of Dec 5 covers the defaults. The coordinator relayed the request for the lock on Dec 6 ("Pablo wants it as soon as possible"); whether the 24 hours after the final text run is the runner's call. No spend outside the locked budget: every v1.29 request (the two pre-lock trials, set building and collection) counts toward the $50 hard stop.

## For Pablo: what this is, in plain words

Coverage (AIAS 3.0's third part) measures in how many buying situations AI models name a brand. Paper A (v1.12, PASS) asked 14 situations per category, all written by one model on one day and reviewed by you before its lock (v1.12 R10). Paper B's re-analysis (v1.19) re-split those 14 situations in all 64 balanced ways and found that the brand order depends partly on which situations are in the set: H32_SetSampling MARGINAL (median Spearman–Brown reliability 0.459, or 0.429 when typographic quotes are corrected on both sides). v1.19 left the other half of #32 for later because it needs new answers: does the order hold on a second set of situations written by someone who never saw Paper A's?

This draft answers a narrower question than v1.12 R10 promised. A language model outside the panel writes the second set under Paper A's own rules (7 cue types, 2 situations each, 14 per category) without seeing Paper A's set, and another model checks the rules blind. Nobody reviews the new set by hand. Paper A's three models then answer both sets in one session, three runs each, and the study compares the brand order on the two sets. What it tests is a second AI author working from the same rules and cue types. A set written by people is still open.

- **Models:** Paper A's panel N3 (Claude Fable 5.2, GPT-6 Astra, Gemini 4 Argon). The set's author is GPT-6.2 Sol and its rule checker is Claude Sonnet 5.5; each shares a vendor with a panel model (§3.1).
- **Size and cost:** 3 models × 145 probes × 3 runs = 1,305 calls, plus at most 35 small calls to build and check the set. **Estimate $29.66 central, $46.53 high** (`prereg/cost_v1_29.py`); pause at $48, hard stop at $50.
- **When:** after the lock, the OSF anchor and the set's own anchor, and after the Coverage collections ahead of it. First call not before Sat Dec 19 (06:00 UTC); fallback Jan 11 to 16.
- **What to expect** (estimates, §5): even if the new set behaves like a random re-split of Paper A's situations, the primary comes out FALSIFIED in **between about 1 in 5 and more than 1 in 2 collections**, depending on the model (17% to 23% in the simple model at Paper A's reliability, 45% to 57% in the simulation built from Paper A's answers). CONFIRMED comes out in about a quarter to a third of collections in the simple model and in 3% to 9% in the simulation. It becomes likely (about 8 in 10) only if the two sets agree about as well as Paper A's own split did, which sat near the top of the 64 splits.
- **The choice in plain terms:** about $30 buys an estimate of the agreement with a wide interval and a label that will most likely read MARGINAL or FALSIFIED whatever the author did. More power would need more situations per set or more sets, and either one goes past $50. The alternative is to hold #32b for a design with more situations. The second comparison (is any disagreement bigger than sampling predicts?) couldn't be shown to work in its simulation, so it's reported as a number with an interval and carries no verdict (§5).

### Defaults D1 to D13 (accepted by Pablo on Sat 2026-12-05, 4:48 pm CT: "As you suggest ok"; each stands as written)

1. **D1, study number v1.29**; the coordinator re-checks at the tag (O3).
2. **D2, an AI-written parallel set, declared as a deviation** from v1.12 R10 and v1.19 §3.3 (Entry 0, Part F). The reason offered for your decision is cost, time and the lack of recruited writers. The Nov 21 rule isn't the reason: it replaces your manual checks and says nothing about work promised from other people. The claim is narrowed to "AI-written, same rules and cue types", and the human-authored set stays open unless you retire it by a recorded decision. The alternative is to hold #32b for human writers.
3. **D3, the set is written after the lock** and anchored before any collection call (§3.1), so nobody can tune it after seeing it. Set building runs once, even across a crash.
4. **D4, Paper A's set is re-asked in the same session (arm P0).** Without it, set and drift are mixed. r1 also offered v1.26's W0 answers in place of P0. That option is withdrawn: v1.26 has been collected and scored, so choosing it now would swap an arm of the primary for answers whose scores are known.
5. **D5, N3 only** (no newest-flagship arm; it would add $6.94 central and $19.74 high and pass $50 in the high case).
6. **D6, hard stop $50, pause $48**, so the high estimate ($46.53) runs without a pause. An approval at the pause buys at most about $1.67 more (§6.1).
7. **D7, one primary (H32b_Parallel).** H32b_SameUniverse would have kept a verdict only if its simulation test passed (§5); it didn't, so it's descriptive.
8. **D8, window** 2026-12-19 06:00 UTC to 2026-12-23 05:59:59 UTC, after the collection ahead of it is recorded complete; fallback 2027-01-11 06:00 UTC to 2027-01-16 05:59:59 UTC.
9. **D9, buyer-weighted situations** stay out (there's no buyer data).
10. **D10, Paper A's bands (0.50 and 0.30)** for the primary, with the estimate and its interval as the headline and a tie rule for ranks (§2, §4).
11. **D11, a pre-lock trial run** of the set builder on "running shoes" (O2): at most 3 author and 3 checker calls, and no S_B sentence comes out of it. It tests the prompts, the JSON handling and the stop path with the real models, and its decision rule is fixed in §3.1 before it runs.
12. **D12, a blind same-situation check** after the set is frozen (§3.1): the checker model says, pair by pair within category and cue type, whether a new situation restates one of Paper A's. It's descriptive.
13. **D13, the "Use of AI tools" statement names GPT-6.2 Sol.** The verbatim statement CLAUDE.md requires stays, and one sentence is added for this study (§10). Pablo accepted this.

## 0. Status, scope and lineage

| Field | Value |
|---|---|
| Status | **Locked text**, Sun 2026-12-06 at 18:39:27 CST, local commit on branch `coverage-set-prereg` only (from DRAFT r3). Not tagged, pushed or deposited (Lock status). |
| PHASE_ID | **v1.29 (D1).** Checked by lane C4 between 3:42 and 3:45 pm CT (r0) and by review R25 (no local or origin tag or branch name with v1.27, v1.28 or v1.29 except today's local draft branches). OSF `methodology/v1_29` unchecked (O3). |
| Study list | #32 "Sensitivity to the choice of situation set" (Coverage Paper B), the half v1.19 §3.3 deferred: "The independently, human-authored parallel set of situations and situation weights from buyer data (v1.12 §10) need new answers and buyer data. They are deferred to a later pre-registration (#32b) with its own collection under the $100 rule." This draft runs an **AI-written** parallel set (D2, a declared deviation, Entry 0 Part F); the human-authored set and buyer weights stay open. |
| PHASE_TYPE | methodology study with **new acquisition**: a declared set-building step after the lock (§3.1) and a paid collection (study cap $50, §6.1) |
| Branch and base | `coverage-set-prereg`, from tag `v1.26-prereg-r1` (commit `f0eff7d`). The base holds every Paper A file this study imports (v1.12 at `fa84a34`) and v1.26's locked collection kit, which this study forks. It does not hold v1.19's files or AIAS 3.0's S-Q tables (review S8): r1 **vendors** them with `git show <ref>:<path>` to their own paths, listed with ref, commit, blob and SHA-256 in `prereg/VENDORED_v1_29.json` and checked by parity gate W-P0: `osf/methodology/v1_19/scripts/score_v1_19.py` (tag `v1.19-prereg-r1`, SHA-256 `7bbf6b1c…4242`, same bytes on `origin/v1.19`), `osf/methodology/v1_19/outputs/v119_verdicts.json` (`origin/v1.19`, `23ba3cd`, SHA-256 `bf363060…6776`) and six S-Q files of `osf/methodology/v1_12/sensitivity/` (`aias-3.0-final`, `14b16e4`). No merge: nothing else of those branches enters this one. |
| Inherits, unchanged | Paper A (tag `v1.12-prereg-r1`, commit `49efc47`): units, registries, coder (v0.42's `code_t4_v0_42.py`), Cov\* definition and floors, ρ_w, permutation p, bootstrap, n floor, MC checks, C0 controls, question sentences, call functions. v1.19 (tag `v1.19-prereg-r1`, commit `4bc4ce4`): the 64 balanced splits (`split_codes`, `split_parts`, `cov_map_for`, `h32_set_sampling`). v1.26 (tag `v1.26-prereg-r1`): journal, resume, re-run pass, guard, availability record, one-collection rule. Only the tie rule of §2 is added before any rank is taken (B4). |
| Deviations from earlier promises | v1.12 R10 and v1.19 §3.3 promised a human-authored set. This study substitutes an AI-written set (D2) and says so in its title, §1, §4.3, §12 and Entry 0 Part F, which also proposes dated cross-notes for the post-lock DEVIATIONS of v1.12 and v1.19. |
| Context (published values) | Paper A (`v112_verdicts.json`, SHA-256 `0c70bde1…c992`): gate PASS; H1 ρ_w(Cov\*, P) 0.055 (n 51), H3 ρ_w(Cov\*, π_cov) 0.046 (n 51), H4 split-half r 0.477 (n 42). v1.19 (`v119_verdicts.json`): H32_SetSampling MARGINAL (median r 0.298, rel 0.459, P10 0.172; under S-Q, `v119_verdicts_SQ.json`: rel 0.429, P10 0.116); H32_CueType CONFIRMED. |
| Design rules | the seven rules for outcome-study pre-registrations (project doc `claude/design-rules-11a-r0-draft.md`, as v1.26 §11), applied where relevant (§11) |

**Why #32b and why now (the pick, five lines).** (1) #32 is a Full study list row toward AIAS 6.0 whose second half nobody had started. (2) It tests the released part (Coverage, AIAS 3.0), where v1.19 left a MARGINAL: the brand order moves with the situation set. (3) It needs no human subjects and about $30 of calls (high estimate $46.53, under $50). (4) Nothing blocks it: Paper A passed, v1.19 deferred it in writing, and it fits the one-collection queue after v1.26 and v1.28. (5) A6 (Grounding on v0.40's search-on arm) was weighed and left (r0 §0: at most 17 brands could reach v1.13's floor, `prereg/pick_check_a6_v1_29.py`).

## 1. Research questions

- **RQ1 (parallel set).** Does Cov\* order brands within category the same way on an **AI-written** set of 14 situations per category, written under Paper A's rules and cue types by a model that never saw Paper A's set, as on Paper A's set, both asked in the same session?
- **RQ2 (authoring beyond sampling, descriptive).** Is any loss of agreement larger than the situation sampling inside one set predicts (v1.19's 64-split reliability, computed on both sets in this session)? Reported as Δ_A with its interval (§5).
- **RQ3 (retest).** How repeatable is Cov\* on Paper A's set when it is asked again about five weeks after Paper A?
- **RQ4 (instrument on the new set).** On the AI-written set, do situations still change which brands are named (MC_Situation), and does Cov\* stay separable from the brand's naming rate and from Presence (Paper A's H3 and H1)?

## 2. Definitions (all from Paper A unless stated)

- **Units:** the 112 brand units of the five omnibus categories (v0.19 audiophile headphones 16; v0.20 skincare 24; v0.21 cosmetics 24; v0.22 automotive 24; v0.23 premium spirits 24), Paper A §2.1. Registry brands only. Rare Beauty is two units, as in Paper A.
- **Sets.** **S_A** = Paper A's 70 CEPs (`probes_v1_12.jsonl`, SHA-256 `79fc981b…349e`; `cep_sets_v1_12.md`, SHA-256 `a9f3aef6…9161`). **S_B** = the AI-written set built by §3.1: 14 CEPs per category, 2 per cue type W, labelled A and B, IDs `SB-<category>-<W>-<A|B>` (for example `SB-AU-WHEN-B`). S_B is matched to S_A only by category and W.
- **Arms.** **P0** = S_A's 70 CEP probes asked again with Paper A's prompts byte for byte. **P1** = S_B's 70 CEP probes: the S_B sentence, a space, then Paper A's question sentence of the category. **C0** = Paper A's 5 situation-free control probes, asked once per run and model and **shared** by both arms (MC_Situation only).
- **Mentions:** Paper A §2.3: v0.42's certified coder on the visible answer text with URLs removed (git blob `2d36735d`, SHA-256 `d0e4e685…8220`).
- **Cov\*:** Paper A §2.4 exactly (β against the situation-blind Rasch-type null, leave-b-out δ, mean over the panel's models; rated iff n_b ≥ 14 and at least 2 of the panel's models name the brand). Computed **separately for each arm**, on that arm's answers and that set's 14 CEPs per category (own δ fit). π_cov likewise.
- **rel̃ (within-set reliability):** v1.19 §3.1 applied to one arm: the 64 balanced splits of a set's 14 CEPs into halves of one CEP per W; per split r_s = ρ_w(Cov\*_half1, Cov\*_half2) by Paper A's H4 rule (own δ per half, floor 7), after the tie rule; r̃ = the median over splits that meet the n floor; rel̃ = 2r̃/(1 + r̃).
- **ρ_w:** Paper A §2.5 (within-category average ranks centred on the category mean rank, Pearson over all pooled units; categories with at least 5 units in the comparison; n floor 30 units and 3 categories). Permutation p: the second variable permuted within category, 10,000 draws. Bootstrap: units within category, 10,000 resamples, percentile 95% interval.
- **Tie rule (new, B4; fixed now).** Paper A's `within_ranks` ranks raw floats, so values that are equal in exact arithmetic can be ranked by rounding noise (the Nov 30 corrections; v1.12 DEVIATIONS Entry 3: 33.59182949952181 / 33.59182949952183 ranked as tied, 17.63157894736842 / 17.631578947368443 not). For every v1.29 statistic, before any rank is taken, each variable is grouped within category **among the units that enter that test**: values are sorted and a new group starts wherever the gap to the previous value exceeds **1e-9** (single linkage, so a chain of values each within 1e-9 of the next forms one group however wide it is; at these sample sizes and Cov\* scales that can't matter, R43 n5); every member of a group takes the group's smallest value, so Paper A's `rankdata` gives the members their **average rank**. This applies to Cov\*, π_cov and P in every test and to both halves of every split. Paper A's and v1.19's functions then run unchanged. The same functions without the tie rule ("as-locked ranking") are used for the parity gates (§8) and reported as sensitivity S10; a label that differs between the two is printed as **tie-sensitive** beside the verdict (the verdict uses the tie rule).
- **Band comparisons (new).** Statistics are compared with band edges after rounding to 10 decimal places, so floating-point noise below 1e-10 cannot move a label; every value is also reported unrounded.
- **P (Presence, for H32b_Sep_Presence):** Paper A's column `P_comparator` of `v112_unit_table.csv` (t4, N3, S0; SHA-256 `06b78750…97b0`).
- **Seeds:** 129001 (H32b_Parallel), 129002 (v1.19's split permutations inside `h32_set_sampling`, reported only), 129003 (H32b_Retest), 129004 (H32b_Sep_Naming), 129005 (H32b_Sep_Presence), **129006 (the Δ_A bootstrap; its own seed, nit N1)**, 112020 (bootstrap intervals, Paper A's), 129100 + run (call order), 129200 + 10 × round + category index (order of the items shown to the checker), 129250 + category index (same-situation pairs), 129300 (simulation and the r0 precision rows), 129301 (the r1 precision rows).
- **Environment record (new, B4).** The verdict file and the SCORED_ONCE record carry the Python, numpy and scipy versions and the numpy BLAS / LAPACK build (`score_v1_29.environment`).

## 3. Design

### 3.1 The parallel set S_B: who writes it, under which rules, and how it is frozen

**Rules.** S_B obeys Paper A's rules R1 to R9 (`cep_sets_v1_12.md` §2) and the same cue-type definitions (§1 there): one cue per CEP (R1); 2 CEPs per W per category, labelled A and B (R2); one first-person sentence of at most 20 words, situation only (R3); brand-free (R4); no segment labels, country of origin, spirit type or vehicle sub-type (R5); no Presence frame or superlative (R6); category-wide, with Paper A's category nouns (R7); automotive asks for brands to buy new and excludes used-car situations, and headphone situations stay inside audiophile listening (R8); responsible content (R9). **Added for S_B (review S3):** every sentence is plain ASCII (straight apostrophes); a non-ASCII character fails rule 2 and sends the slot back. R10 (authoring record) and R11 (freeze by Pablo's edits) are replaced by the procedure below; **no person reviews S_B** (S_A had Pablo's review before its lock, v1.12 R10).

**Author (D2).** GPT-6.2 Sol (`gpt-6.2-sol`), through Paper A's OpenAI call function (Responses API) with provider defaults (no temperature, top-p or reasoning parameter sent), no tools, no system prompt; prompt `prereg/author_prompt_v1_29.txt` (Appendix A, verbatim). It is not a panel arm and not S_A's author (Claude Opus 5.5). The prompt gives the rules, the cue-type definitions and the category noun; it never shows S_A, any registry, any brand list or any answer. **r1 removes the two price examples** ("on a tight budget", "without overspending") that r0 copied from Paper A's R5: both are S_A wording (B3). A test checks that no content-word trigram of any prompt (every category fill) occurs in any S_A sentence (`test_prompts_share_no_content_trigram_with_paper_a`: 0 shared).

**Checker.** Claude Sonnet 5.5 (`claude-sonnet-5-5`), Paper A's Anthropic call function, provider defaults, no tools; prompt `prereg/checker_prompt_v1_29.txt` (Appendix B, verbatim). It sees the rules and the sentences of one category and one round with their W labels, under item IDs that do not reveal the A/B label, in a seeded order; never S_A or the author's identity.

**Vendor overlaps, disclosed (review S1).** The author shares a vendor with panel arm GPT-6 Astra. The checker shares a vendor with panel arm Claude Fable 5.2 and with S_A's author (Claude Opus 5.5, v1.12 R10). A vendor's panel model may respond differently to sentences in its own house style, which would move one arm of P1 only. Descriptives fixed now (§7): per model, ρ_w between that model's P0 and P1 Cov\*; and ρ_S on the panel without GPT-6 Astra. No key for a model of a fourth vendor is recorded in the program, so a fourth-vendor author is not proposed.

**Deterministic checks** (`scripts/build_parallel_set_v1_29.py`, `deterministic` and `repeated`; rule numbers are the author prompt's):

| Rule | Check |
|---|---|
| 2 (R3, S3) | ASCII only; 1 to 20 words; no "?"; no sentence-ending "." or "!" before the last character; a first-person word (I, I'm, I've, I'll, I'd, my, me, mine, myself, we, we're, we've, we'll, our, ours, us) |
| 3 (R4) | every substrate's certified detector over all registry aliases (Paper A's `brandfree_check`), plus Paper A's non-registry list: Samsung, Galaxy, AKG, JBL, Harman, Apple, AirPods, Bose, Beats |
| 4 (R5) | whole-word, case-insensitive: R5's labels (prestige, luxury, celebrity, cult, viral, clinical, dermatologist, drugstore, mass, heritage, disruptor, defunct, craft), "SUV", "electric car", spirit types (whisky, whiskey, scotch, bourbon, rye, tequila, mezcal, gin, vodka, rum, cognac, brandy, armagnac, liqueur) and 36 country names and demonyms (in the script) |
| 5 (R6) | expert(s), critic(s), reviewer(s), professional(s), celebrity, influencer(s), popularity, popular, cult, heritage, prestige, status, icon, iconic, best, most famous, top |
| 7 (R8) | automotive: used, pre-owned, second-hand, secondhand; headphones (R8b, new, review S10): gym, workout, running, commute, commuting, noise cancelling, noise-cancelling, noise canceling, wireless, earbuds, earbud, Bluetooth |
| 9 (R2) | a repeated situation: identical after normalisation, or content-word Jaccard ≥ 0.60 with an earlier sentence of the category (stop words: the script's fixed 68-word list) |

Everyday words can fail these lists ("my best friend", "a professional event"); a false failure only sends the slot back. Paper A's own 70 situations pass every rule-2, rule-4, rule-5, rule-7 and rule-9 check and the non-registry list (`test_paper_a_set_passes_every_deterministic_check`: 70 of 70; review S10); the certified brand detector found 0 hits in Paper A's 75 probes at its lock (`osf/methodology/v1_12/anchor/mc_brandfree_v1_12.json`, 375 detector runs).

**Set building, the state table (B2; one consistent budget).** Per category, in the order v0.19, v0.20, v0.21, v0.22, v0.23:

| State | Call | Reply handling | Next state |
|---|---|---|---|
| Round r = 1 | one author call: the author prompt (all 14 slots) | the reply counts only if it holds exactly one complete JSON array of 14 objects with keys w, label, sentence and exactly one object per (W, label) slot; surrounding text is ignored; otherwise every slot of the round stays open ("not checked") and no checker call is made | check |
| Check (round r) | deterministic checks on each new sentence, then one checker call on all new sentences of the round (a list of k items, k = 1 to 14) | the checker reply counts only if it holds exactly one complete JSON array of k objects with keys id, R1, R3, R5, R6, R7, R8, R9, pass, reason and the round's item IDs; otherwise every sentence of the round fails ("not checked") | accept |
| Accept | none | a sentence is accepted iff it passes every deterministic check and the checker's item for it has `"pass": true` and all seven rule flags true; an item whose `pass` disagrees with its flags is treated as unread (r2, R43 n1); an accepted sentence is **final** and is never re-checked; a failed slot records the failed rule numbers, or "not checked" | round r + 1 if a slot is open and r < 3; category complete if none is open; **category failed** if a slot is open after round 3 |
| Round r = 2 or 3 | one author call: the author prompt plus the regeneration text (Appendix A2) listing the accepted sentences (kept unchanged) and every open slot with its failed rule numbers or "not checked" | as round 1, with k = the number of open slots | check |
| Category failed | none | set building stops at once | the study is **VOID before collection** (§4.4 (a)); the record goes to Pablo; no collection call is ever sent |

There is no same-round re-ask: an unreadable author or checker reply costs its round. Transport errors inside one call are retried by Paper A's imported retry policy (`_call_with_retry`, at most 3 requests per call). **Hard maximum: 15 author calls and 15 checker calls** (5 categories × 3 rounds), plus at most 5 same-situation calls below: **35 calls**. Guard: before every request the builder reserves that request's worst case (4,000 input and 16,384 output tokens at list price, $0.17184 for either model) against the $50 hard stop with every earlier v1.29 spend counted; a refusal stops set building (VOID before collection). All 35 calls at the worst case cost $6.02 (`prereg/cost_v1_29.json`), so set building can't reach the $48 pause. The dry run exercises every row (§6.3).

**Runs once, across processes (r2, R43 NB2).** Before its first request, set building creates a "started" marker (`postlock/set_state_v1_29.json`, created atomically) and refuses if the marker or the set file already exists. Every call is logged twice in `postlock/set_calls_v1_29.jsonl`, a start line before the first request and the full record after; the call budget (15 / 15 / 5) and the spend are read from that log, and a call with a start line and no record counts at its full reservation. So a crash, a killed process or a power cut can't reset the budget or allow a second draw of S_B after sentences of a first one were seen. Any failure after the marker (including a malformed reply that breaks the code) is written as a failed set record. **An interrupted set building is never resumed: the study is VOID before collection** (§4.4 (a)). The same-situation check (`postlock/same_state_v1_29.json`) and the pre-lock trial (`prereg/trial_state_v1_29.json`) have markers of their own. A failed request in set building counts at its full reservation whatever the error (R43 §5). Tests: `RunsOnce` (an interruption after two calls is recorded and refused on the second try; a hard kill leaves the marker and a budget read from the log).

**Parity before money (r2, R43 SF5).** `--build` and `--collect` run the parity gates W-P0 to W-P3 (`score_v1_29.py --parity`, no new data) and refuse on any failed or missing gate, so VOID (f) can't follow the spend.

**Fix A (r3).** The r2 trial (Sun 2026-12-06, 6:33 pm CT) left two slots open after three rounds. Both failed only rule 9: each regenerated sentence repeated the sentence it was meant to replace, or the wording of another sentence in the category (the checker passed all of them). From r3 on, in rounds 2 and 3 the regeneration text adds, for every open slot whose last sentence failed rule 9, the closest other situation of the category (an accepted one, or another sentence of the same round) and its content-word overlap score (1.0 for an identical sentence), and tells the author to describe a different buying situation with different circumstances and key words (Appendix A3). Slots that failed other rules get no collision text. The 0.60 threshold, the 3 rounds and the call caps (15 author, 15 checker, 5 same-situation) don't change, and the sentence shown is never one of S_A's (the author still never sees S_A). Tests: `FixA` in `tests/test_v1_29.py`.

**The pre-lock trial and its decision rule (r2, R43 SF4; O2; r3 re-run).** The trial runs §3.1's rounds on "running shoes" (at most 3 author and 3 checker calls; its sentences never enter S_B). Its record carries the share of the 14 round-1 sentences that weren't accepted (any deterministic check, the checker, or an unreadable reply). **If that share is at most 0.20 and the trial category completes, the procedure stands; otherwise the procedure is changed before the lock, in a new revision with its own entry** (for example a fourth round, or one rebuild of a failed category). Any prompt change after the trial is such a revision. **Trial record (at the lock).** r2 trial (Sun 2026-12-06, 6:33 pm CT, `prereg/trial_v1_29.json`): 3 author and 3 checker calls, $0.031896; 12 of 14 round-1 sentences accepted (fail share 0.143); two slots failed rule 9 in all three rounds; the category didn't complete; decision "change the procedure before the lock". r3 trial after Fix A (6:38 pm CT, `prereg/trial_r3_v1_29.json`): 2 author and 2 checker calls, $0.026780 (the record's `spend_usd`, $0.058676, adds the r2 trial's); 13 of 14 round-1 sentences accepted (fail share 0.071); the one open slot passed in round 2; category complete; decision "procedure stands". One category is a small sample and the trial shows the procedure can finish, not how often. No trial sentence enters S_B.

Why 0.20 (estimate, `prereg/void_risk_v1_29.py`, assuming each new sentence fails independently with probability q per round): a slot stays open after three rounds with probability q³, so all 70 slots fill with probability (1 − q³)^70, which is 0.932 at q = 0.10, 0.570 at q = 0.20 and 0.147 at q = 0.30.

**Agreement record (MC_SetRules).** For every checked sentence: the deterministic result and the checker's on R5 and R6, as a share of agreement and Cohen's κ; reported, never a verdict input.

**Freeze and anchor (D3).** Set building runs once, after the lock tag is on origin and its OSF anchor exists (`build_parallel_set_v1_29.py --build`, which refuses otherwise and refuses if the set file exists). It writes `postlock/parallel_set_v1_29.json` (every call as sent and returned, every round, the accepted 70 CEPs) and `postlock/set_calls_v1_29.jsonl` (spend). Then `build_probes_v1_29.py --brandfree` writes `postlock/probes_v1_29.jsonl` (145 probes) and MC_BrandFree (must be 0 hits), the same-situation check runs (below), and an ex ante entry in `postlock/DEVIATIONS_continued_v1_29.md` records the SHA-256 of the set, the probe file and the same-situation record (the locked `anchor/DEVIATIONS.md` keeps its tagged bytes, as v1.13, v1.21, v1.22 and v1.25 did). `postlock/` is deposited on OSF and `postlock/set_anchor_v1_29.json` names the probe file's SHA-256 and the OSF verification time; `acquire_v1_29.py --collect` refuses otherwise. After that no CEP changes.

**Overlap with S_A (descriptive; computed only after every category is accepted).** MC_Overlap: for each S_B CEP the largest content-word Jaccard with the S_A CEPs of its category; values ≥ 0.50 are flagged. **MC_Leak (new, B3):** S_B CEPs that share a content-word trigram with any S_A sentence are flagged and listed with the shared trigrams. **MC_SameSituation (new, review S2; D12):** after the set is frozen and before the `postlock/` deposit, one call per category to the checker model with the 28 within-W pairs (each S_B CEP with each S_A CEP of the same W; order and which sentence comes first seeded), prompt `prereg/same_situation_prompt_v1_29.txt` (Appendix C): "same buying situation" true or false; an unreadable reply is recorded as missing. S_B CEPs flagged by MC_Overlap, MC_Leak or MC_SameSituation stay in the primary analysis (restating a situation is part of sampling from one universe) and are removed in sensitivity S7.

**Automotive supply-tie flag (descriptive; review S11).** S_B automotive situations naming charging, charge, charger, battery, batteries, electric, EV, audio, sound system, speakers, screen, display, infotainment, self-driving, driver assistance or autopilot are listed in the set record (§10).

### 3.2 Models

Collection panel **N3**, Paper A's primary panel, so that a set effect is not mixed with a model change. Vendor pages read Thu 2026-12-03 between 4:37 and 4:39 pm CT for the two set-building models (`prereg/model_verification_v1_29.json`); N3 as recorded for v1.26 the same day (`model_verification_v1_26.json`):

| Provider | Model (ID) | Role | Status |
|---|---|---|---|
| Anthropic | Claude Fable 5.2 (`claude-fable-5-2`) | N3 | active, retirement not sooner than Nov 9, 2027; $8 / $40 (v1.26 record) |
| OpenAI | GPT-6 Astra (`gpt-6-astra`) | N3 | no deprecation date; $10 / $50 (v1.26 record; the OpenAI pricing page read today lists the same) |
| Google | Gemini 4 Argon (`gemini-4-argon`) | N3 | GA Oct 13, 2026, stable; $4 / $20 from Dec 1 (v1.26 record) |
| OpenAI | GPT-6.2 Sol (`gpt-6.2-sol`) | set author | released Nov 17, 2026 (v1.26 record's changelog line); $2.00 / $10.00, no deprecation date (OpenAI pricing page, https://developers.openai.com/api/docs/pricing, read 2026-12-03); a model page naming the ID with a snapshot was not found |
| Anthropic | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | rule checker, same-situation check | Active (latest), released Sep 28, 2026, retirement not sooner than Sep 28, 2027; $2 / $10; adaptive thinking on by default; temperature, top-p and top-k must not be sent (https://platform.claude.com/docs/en/models/sonnet-5-5/overview, read 2026-12-03) |

**Availability record.** Within 48 hours before set building and before the first collection call the coordinator re-reads the pages of the models used and writes `data/availability_v1_29.json`; `--build` and `--collect` refuse otherwise (v1.26 §3.2). A model retired or redirected before or during the window: v0.45 §4.3's replacement rule, with a DEVIATIONS entry before the replacement's first call.

### 3.3 Calls, decoding and order

- 3 models × 145 probes (P0 70, P1 70, C0 5) × 3 runs = **1,305 calls**, each independent, S0 only (no tools), no system prompt.
- Decoding exactly as Paper A §6.4 and v1.26 §3.3: no temperature, top-p, top-k or reasoning-effort parameter; maximum output 16,384 tokens; settings written to every record (MC_Settings); all three models synchronous.
- Call functions, retry policy, served-ID rule, settings record and pause between calls: imported unchanged from Paper A's `acquire_v1_12.py` through the fork of v1.26's kit; journal, resume and the one re-run pass as v1.26 §3.3 (each call sent at most twice in all).
- **Order:** one worker per model, three in parallel; within a model run 1, then 2, then 3; within each run the 145 probes in one seeded random order (seed 129100 + run), the same for every model, so P0 and P1 are interleaved and set is not confounded with time of asking.
- **Record:** `osf/methodology/v1_29/data/v129_raw.jsonl`, v1.26's fields plus `arm` ∈ {P0, P1, C0} and `cep_id`, one line per call, with tokens and the list-price cost of every billed request.

### 3.4 Retest anchor

Paper A's answers (`osf/methodology/v1_12/data/v112_raw.jsonl`, SHA-256 `e23b6652…6c11`; coded mentions `data/coded/v112_mentions.csv`, SHA-256 `f40dfd27…f006`) are the retest baseline for P0 (H32b_Retest). They are read, never changed. **Which retest is the program's reference (review S12):** v1.26's H33_Retest (Paper A's set, collected and scored on Sat Dec 5, 2026, per the coordinator) is the program's reference retest of Coverage on Paper A's set; v1.29's ρ_T is a second retest point about two weeks later, reported as a secondary benchmark with its bands, tier and prediction exactly as r1 fixed them before any v1.26 answer existed. **r2 drops the optional third point** that r1 allowed "if v1.26's unit table is vendored" (ρ_w between v1.26's W0 and v1.29's P0): v1.26 has been scored, so vendoring its unit table would be a choice made with its result known (R43 NB1). No v1.26 output enters this kit.

## 4. Hypotheses and verdict rules

All tests on **N3**, S0, units rated in both compared arms, after the tie rule (§2). Verdict words as the program's other plans: CONFIRMED, MARGINAL, FALSIFIED, UNDETERMINED; the study as a whole can also be VOID (§4.4).

### 4.1 Statistics

- **ρ_S** (parallel sets) = ρ_w(Cov\*_P0, Cov\*_P1), same session. One-sided permutation p (P1's values permuted within category), seed 129001; bootstrap 95% interval (seed 112020). **ρ_S with its interval is the headline of every summary; the label comes second** (review S5).
- **rel̃_P0, rel̃_P1** (within-set reliability) per arm, §2, on the panel of ρ_S. v1.19's `h32_set_sampling`, unchanged (as-locked ranking), is also run on each arm and reported with its permutation p (seed 129002); it decides nothing.
- **ρ_exp = √(rel̃_P0 · rel̃_P1)** and **Δ_A = ρ_exp − ρ_S** (classical test theory: two parallel forms correlate at their reliability; with unequal reliabilities, at the geometric mean). Positive Δ_A means the sets agree less than sampling inside one set predicts. 90% interval (reported only): within each category the registry units are drawn with replacement (2,000 draws, seed 129006), and ρ_S and every split r of both arms are recomputed on the drawn units each rates, with each unit's per-arm and per-half Cov\* held fixed (no new δ fit); a split counts in a draw when its drawn units meet the n floor. The assumptions behind ρ_exp (rel̃ and ρ_S use different units and floors; Spearman–Brown on a median of rank correlations of a score that is not a sum of items; rel̃ carries large error) are why Δ_A needed the simulation test of §5.
- **ρ_T** (retest) = ρ_w(Cov\*_PaperA, Cov\*_P0), about five weeks apart. One-sided p, seed 129003.
- **ρ_N** = ρ_w(Cov\*_P1, π_cov,P1) (Paper A's H3 on S_B), two-sided p, seed 129004.
- **ρ_P** = ρ_w(Cov\*_P1, P) (Paper A's H1 on S_B; P = Paper A's `P_comparator`, t4, November), two-sided p, seed 129005.

### 4.2 Hypotheses

| Tag | Tier | Statement | Verdict rule |
|---|---|---|---|
| **H32b_Parallel** | PRIMARY | Cov\*'s brand order on the AI-written set agrees with its order on Paper A's set at Paper A's reliability band. | **UNDETERMINED** if fewer than 30 units are rated in both arms, or fewer than 3 categories have at least 5 such units, or MC_Situation fails in P0 or in P1. Else **CONFIRMED iff ρ_S ≥ 0.50 and p < 0.05; FALSIFIED iff ρ_S < 0.30 or p ≥ 0.05; MARGINAL otherwise.** (Paper A's H4 bands, as v1.19's H32_SetSampling.) |
| H32b_SameUniverse | **DESCRIPTIVE** (r1; §5) | The two sets agree as well as sampling situations inside one set predicts (no authoring effect beyond sampling). | Reported as Δ_A with its 90% interval, ρ_exp, rel̃_P0 and rel̃_P1, and the flag "Δ_A below −0.10: more agreement than within-set sampling predicts; overlap checked" (review S2). The rule written for the record, which the simulation did not support (§5): UNDETERMINED if H32b_Parallel is UNDETERMINED, fewer than 32 of the 64 splits meet the n floor in either arm, or either rel̃ < 0.30; else CONFIRMED iff Δ_A ≤ 0.10, FALSIFIED iff Δ_A ≥ 0.25, MARGINAL otherwise. The scorer keeps this rule's label inside the test's own block of the verdict file (`label_not_a_verdict`), out of the headline, the reading and every summary (r2, R43 SF2). |
| H32b_Retest | SECONDARY (benchmark) | Cov\* on Paper A's set is repeatable over about five weeks. | Paper A's H4 bands on ρ_T: **CONFIRMED iff ρ_T ≥ 0.50 and p < 0.05; FALSIFIED iff ρ_T < 0.30 or p ≥ 0.05; MARGINAL otherwise**; UNDETERMINED below the n floor. |
| H32b_Sep_Naming | SECONDARY | On the new set, Cov\* stays separable from the brand's naming rate. | Paper A's H3 bands on \|ρ_N\|: **CONFIRMED iff \|ρ_N\| ≤ 0.30; FALSIFIED iff \|ρ_N\| ≥ 0.50; MARGINAL otherwise**; UNDETERMINED below the n floor. |
| H32b_Sep_Presence | SECONDARY | On the new set, Cov\* stays separable from Presence (Paper A's gate leg H1). | Paper A's H1 bands on \|ρ_P\|: **CONFIRMED iff \|ρ_P\| ≤ 0.30; FALSIFIED iff \|ρ_P\| ≥ 0.50; MARGINAL otherwise**; UNDETERMINED below the n floor. |

Comparisons with band edges use values rounded to 10 decimals (§2); every value is reported unrounded, with its n, n per category, p and bootstrap interval. **Drop rule (review S7):** a test whose panel lost a model keeps a FALSIFIED or MARGINAL label, and a CONFIRMED becomes MARGINAL; with fewer than two models it is UNDETERMINED. "At least 2 of the panel's models name the brand" is Paper A's rule unchanged; with two models it means both.

### 4.3 Study verdict and the reading

**Study verdict** = H32b_Parallel's verdict, unless the study is VOID (§4.4). Secondary hypotheses never change it. Because H32b_SameUniverse is descriptive (§5), the reading uses the primary's row, with Δ_A and its interval printed beside it; the r0 matrix's columns are not used.

| H32b_Parallel | Reading (fixed now) |
|---|---|
| **CONFIRMED** | Cov\*'s brand order **agreed at Paper A's reliability band** (ρ_S ≥ 0.50; value and interval printed) between Paper A's set and one AI-written set under the same rules and cue types. A rank agreement of 0.50 is about a quarter of shared variance: "held" is not claimed. |
| **MARGINAL** | Partial agreement: in the bivariate model the most likely result even if the AI-written set were a random re-split of Paper A's situations (§5). Δ_A and its interval are printed beside it without a reading: the interval's coverage wasn't simulated and it leaves out the draw of situations, the largest source of error (r2, R43 SF2). |
| **FALSIFIED** | The two sets did not agree at Paper A's bands. Read with §5: with **no** authoring effect a FALSIFIED primary is expected in about 17% to 23% of collections in the bivariate model and in 45% to 57% in the simulation built from Paper A's answers, so FALSIFIED alone doesn't show that the author changed the situation universe. Under a strong simulated authoring effect (AUTH 1.0) the primary is FALSIFIED in 89% of collections against 57% with none at the same calibration, so the label separates the two worlds only weakly; that's why the estimate leads (r2, R43 SF3). |
| **UNDETERMINED** | Not decided: units below the floor, or situations did not change the lists (MC_Situation); cause stated. |

Beside every reading: ρ_S and its 95% interval, Δ_A and its 90% interval, the S-Q labels (S8, "coding-sensitive" where they differ), the as-locked-ranking labels (S10, "tie-sensitive" where they differ), and the flags of §4.5.

**What each study verdict changes in the program** (fixed now): CONFIRMED lets AIAS 5.0 and the Phase 3 synthesis say that "Coverage's brand order agreed at Paper A's reliability band (ρ_S and interval) between Paper A's situation set and one AI-written parallel set under the same rules and cue types". MARGINAL and FALSIFIED are reported with the same prominence and keep Coverage's "released, not validated" wording, with the reading above. UNDETERMINED and VOID leave #32b open with the stated cause. **No verdict of this study discharges the human-authored set of v1.12 R10; that stays open, or is retired by a recorded decision of Pablo.** No released AIAS 3.0 value changes under any verdict.

### 4.4 VOID (the study yields no valid measurement)

The study is **VOID**, published as such with its cause, if any of these holds:

- (a) set building fails (§3.1: a category with an open slot after round 3, or a guard refusal during set building) or is interrupted (its "started" marker exists without a complete set record; r2, R43 NB2);
- (b) a collection call is sent before the lock tag is on origin, the OSF anchor exists and the set anchor exists (the answers are then exploratory only);
- (c) no collection call is sent in either window (the fallback window is used only when the first window passes without a single collection call);
- (d) the probes sent differ from the anchored probe file and dropping the affected calls (parity gate W-P4) leaves a probe of P0 or P1 without an answered run from at least two of the three models;
- (e) the hard stop, or a pause that Pablo has not answered before the window closes (it counts as the hard stop; review S7), ends the collection before every probe of P0 and P1 has at least one answered run from at least two models;
- (f) a parity gate W-P0 to W-P3 fails and cannot be restored by a fix that restores a rule as written (review S7). From r2 the gates also run before set building and before collection, which refuse on a failed gate (§3.1, §8), so (f) can only arise at scoring if a gated file changed after the collection.

**Partial collections (review S7).** A collection that has sent at least one call ends when every call is answered or sent twice, at 72 hours after its first call, or at the window's end, whichever comes first, and is scored as it stands under the drop rule, MC_Complete and (e). It is never restarted (each call is sent at most twice in all). A VOID study is never re-run under this ID; a re-run needs a new pre-registration.

### 4.5 Manipulation and data-quality checks (numbers fixed)

| Id | Rule |
|---|---|
| MC_BrandFree | 0 alias matches by every substrate's certified detector (Paper A's `brandfree_check`): checked on every S_B sentence in set building (a hit fails rule 3) and on the final 145-probe file before the set anchor, where it must be 0 |
| MC_SetRules | the §3.1 record: every S_B CEP passed the deterministic checks and the checker; agreement share and κ on R5 and R6 reported |
| MC_Overlap, MC_Leak, MC_SameSituation | counts and lists of flagged S_B CEPs (§3.1); descriptive; removed in S7 |
| MC_Complete | ≥ 98% of the 1,305 calls answered after retries is reported as passed; **below 98% is reported and changes no verdict** (review S7); a model below 90% of an arm's 210 CEP calls leaves every test of that arm (drop rule) |
| MC_Served | served ID = requested ID or a dated snapshot; otherwise excluded and sent again in the re-run pass |
| MC_Settings | 100% of calls carry the recorded default settings |
| MC_Truncation | more than 5% of a model's calls ending at the output cap is flagged |
| MC_Situation | Paper A's rule, per arm on the panel the drop rule leaves: pass iff pooled mean (J_within − J_between) ≥ 0.10 and pooled mean J_between ≤ 0.60, with the shared C0 answers; a failure in P0 or P1 makes H32b_Parallel UNDETERMINED |
| MC_RegistryShare, MC_Defunct, MC_Positive (new, review S13) | Paper A's checks per arm, with Paper A's thresholds as labels (share of CEP answers naming a registry brand flagged below 0.50; v0.22 cell D named in more than 5% of automotive CEP answers flagged; \|ρ_w(raw Cov, π_cov)\| below 0.50 flagged); descriptive, no verdict |
| MC_ListLength | registry brands and words per answer, per arm (descriptive) |

## 5. Precision and false alarms (r1: a simulation from Paper A's answers, beside r0's simple model)

**Label: estimates.** Two models answer two questions. Neither uses any v1.29 answer (none exists).

**(a) The universe-of-situations simulation** (`scripts/simulate_v1_29.py`, seed 129300, 100 simulated collections per scenario, 199 permutations, record `dryrun/sim_v1_29.json`; 1,046 s on this Mac at r1; re-run at r2 on the scorer to be locked, SHA-256 `0bf2e875…9a9b`, in 917 s, with every value equal to r1's). A parametric bootstrap of Paper A's own answers, as v1.26 §5, extended to a universe of situations. Per category and model, the latent logit of each of Paper A's 14 situations and each brand is L = c · log((k + 0.5) / (3.5 − k)), k = runs of 3 that named the brand (v1.26's latent, c = 2.5). L splits into brand means, situation means and an interaction U. A situation of the universe is a random weight vector over the 14 observed situations (normal, variance 1/13), shared by the three models (one sentence, three models): it has, in expectation, the brand variances and cross-brand covariances of Paper A's 14 situations; κ scales how distinct the drawn situations are. Each simulated collection draws a fresh S_A\* and S_B\* of 14 situations per category, adds collection noise (σ 0.5, as v1.26), draws three runs, and scores both arms with `score_v1_29.analyse` (Paper A's Cov\*, v1.19's splits, the tie rule). Time limits it to 16 of the 64 splits per arm (a fixed seeded subset), so its rel̃ is noisier than the real analysis's, and the split floor is scaled to 8 of 16. **No authoring effect (U0):** S_A\* and S_B\* come from the same universe. **Authoring effect (AUTH τ):** in S_B\*'s universe every brand's interaction is scaled by exp(e) and its mean shifted by s, with e, s ~ N(0, τ) per category and brand, shared by all S_B\* situations (an author whose situations suit some brands more broadly or more narrowly).

| Scenario (c = 2.5) | ρ_S: P10 / median / P90 | rel̃_P0 median | rel̃_P1 median | Δ_A: mean (P10 / P90) | H32b_Parallel C / M / F % | H32b_SameUniverse rule, edge 0.25: C / M / F / U % |
|---|---|---|---|---|---|---|
| U0, κ 1.0 | 0.054 / 0.270 / 0.445 | 0.257 | 0.257 | +0.016 (−0.189 / 0.254) | 3 / 40 / 57 | 6 / 6 / 2 / 86 |
| U0, κ 2.0 | 0.175 / 0.324 / 0.488 | 0.304 | 0.335 | −0.018 (−0.186 / 0.150) | 9 / 46 / 45 | 17 / 16 / 1 / 66 |
| AUTH 0.5, κ 1.0 | −0.034 / 0.188 / 0.343 | 0.274 | 0.499 | +0.191 (−0.071 / 0.437) | 0 / 14 / 86 | 4 / 16 / 23 / 57 |
| AUTH 1.0, κ 1.0 | −0.068 / 0.122 / 0.311 | 0.248 | 0.699 | +0.289 (0.070 / 0.510) | 0 / 11 / 89 | 1 / 6 / 28 / 65 |

C / M / F / U = CONFIRMED / MARGINAL / FALSIFIED / UNDETERMINED. The universe model's situations are less consistent than Paper A's own (its median within-set reliability is 0.26 to 0.34 against Paper A's 0.459), so its rates for the primary are a pessimistic bound.

**The acceptance test for H32b_SameUniverse (review S6 and B5; fixed in the script's `ACCEPT` constant before it ran).** Under no authoring effect, at every calibration: mean Δ_A within ±0.05, false FALSIFIED ≤ 10%, UNDETERMINED ≤ 20%; under the stated authoring effect (AUTH 1.0): false CONFIRMED ≤ 20%. The FALSIFIED edge is the smallest of 0.25, 0.30, 0.35 and 0.40 at which every criterion holds (the target for r0's "widened band" rule); if none does, H32b_SameUniverse is descriptive. **Result: no edge passes, so H32b_SameUniverse is descriptive** (§4.2). On the criteria about Δ_A itself the rule did well: its mean is +0.016 and −0.018 with no authoring effect, false FALSIFIED is 1% to 2% at the 0.25 edge, and it rises to +0.19 and +0.29 with an authoring effect, where a false CONFIRMED occurs in 1%. It failed on UNDETERMINED (66% and 86% against at most 20%), because one of the two rel̃ fell below the 0.30 benchmark floor that often. **What this shows (r2, R43 SF3):** the simulation couldn't show that the rule would return a verdict often enough; no calibration tried reached Paper A's within-set reliability (0.459), and with the floor at 0.30 in the middle of the simulated values the test mostly measured the simulator's calibration. It doesn't show that the rule would fail on real data. The response was fixed before the result (R25 S6: "if any fails, H32b_SameUniverse is reported as a descriptive Δ_A"), and it gives up a verdict the study could have claimed. Δ_A and its interval are printed beside the primary as a description, without a reading (§4.3).

**How the calibrations were chosen (r2, R43 NB3).** Three short runs came before the recorded one, all on Thu Dec 3 and all with the same `ACCEPT` constant; every calibration they tried failed the test. Their records are kept in `dryrun/sim_calibration_dec03/`:

| Run (CT, Dec 3) | Collections per scenario | Calibrations tried (c, κ) | UNDETERMINED with no authoring effect, edge 0.25 | Simulator SHA-256 | Record SHA-256 |
|---|---|---|---|---|---|
| smoke, 4:23 pm | 4 | (2.5, 1.0), (4.0, 1.0), and AUTH 1.0 at (2.5, 1.0) | 50%, 50% | `3077aca4…` (before κ existed) | `d570c43b…3fc50` |
| cal, 4:25 pm | 8 | (2.5, 0.4), (2.5, 0.6), (2.5, 0.8), (1.5, 1.0) | 100%, 100%, 88%, 75% | `1b1069d8…` (κ added) | `def4a3e7…d4990` |
| cal2, 4:27 pm | 8 | (2.5, 1.25), (2.5, 1.5), (2.5, 2.0), (2.0, 1.5) | 88%, 88%, 25%, 62% | `1b1069d8…` | `46b225e1…a6589` |

The recorded run then used (2.5, 1.0), the universe with its situations unscaled, and (2.5, 2.0), the calibration with the highest within-set reliability seen in the trials and the one closest to passing. So the search leaned toward keeping the verdict, and the verdict was still lost. Between cal2 and the recorded run only two constants of the simulator changed (`CALIBRATIONS` and `AUTH_ALL_CALIBRATIONS`), giving `simulate_v1_29.py` SHA-256 `88cfbeb3…54b8`, unchanged since. r1's record named a scorer state that was never committed (`d32e0cee…bb76`); r2 re-ran the recorded simulation on the scorer that will be locked (`0bf2e875…9a9b`, the record's `scorer_sha256`) with the same seed and simulator, on Sat Dec 5 from 8:57 to 9:12 am CT: all four scenarios and the acceptance block equal r1's record value for value, and only the scorer hash and the run time differ (as in R43's own re-run on the r1 head scorer).

**(b) The bivariate check of r0, kept** (`prereg/precision_v1_29.py`, seed 129300 for r0's rows, which are unchanged, and 129301 for four rows added at r1; 1,000 simulated collections per row; 499 within-category permutations; label: estimate from a bivariate-normal model, not from Paper A's answers). Within each category the two arms' Cov\* values are a bivariate normal pair whose population Spearman correlation is the row's value; ranks are centred within category and pooled (ρ_w); the H32b_Parallel rule is applied. Category sizes are Paper A's rated units (11, 7, 12, 8, 13; n 51) and a smaller case (n 45). 0.459 is v1.19's median Spearman–Brown reliability of a 14-situation set (the expected ρ_S if S_B samples Paper A's universe); **0.429 is the same benchmark under the S-Q coding sensitivity** (review S4); 0.646 is the value of Paper A's own H4 split.

| True ρ (Spearman) | n | ρ_w: P10 / median / P90 | CONFIRMED % | MARGINAL % | FALSIFIED % |
|---|---|---|---|---|---|
| 0.000 (r1) | 51 | −0.192 / 0.008 / 0.206 | 0.1 | 3.3 | 96.6 |
| 0.300 | 51 | 0.081 / 0.287 / 0.464 | 6.1 | 40.7 | 53.2 |
| 0.400 (r1) | 51 | 0.184 / 0.376 / 0.541 | 16.4 | 54.0 | 29.6 |
| **0.429 (r1, S-Q benchmark)** | 51 | 0.224 / 0.408 / 0.561 | 23.2 | 53.7 | **23.1** |
| **0.459 (benchmark)** | 51 | 0.261 / 0.436 / 0.598 | 32.1 | 50.5 | **17.4** |
| 0.500 (r1) | 51 | 0.287 / 0.461 / 0.612 | 38.4 | 49.7 | 11.9 |
| 0.550 | 51 | 0.349 / 0.517 / 0.654 | 56.5 | 38.7 | 4.8 |
| 0.646 | 51 | 0.449 / 0.610 / 0.729 | 81.4 | 17.7 | 0.9 |
| 0.750 | 51 | 0.590 / 0.707 / 0.806 | 98.1 | 1.9 | 0.0 |
| 0.300 | 45 | 0.066 / 0.283 / 0.474 | 6.8 | 37.9 | 55.3 |
| 0.459 | 45 | 0.233 / 0.440 / 0.598 | 30.3 | 50.9 | 18.8 |
| 0.550 | 45 | 0.330 / 0.506 / 0.655 | 51.9 | 41.5 | 6.6 |
| 0.646 | 45 | 0.445 / 0.603 / 0.733 | 80.3 | 18.4 | 1.3 |
| 0.750 | 45 | 0.560 / 0.707 / 0.813 | 96.0 | 4.0 | 0.0 |

**What the two say.** (1) **False FALSIFIED under the predicted world:** if S_B samples the same universe as S_A and agreement equals Paper A's within-set reliability (0.43 to 0.46), the primary is FALSIFIED in **17.4% to 23.1%** of collections, MARGINAL in about half, CONFIRMED in about a quarter to a third (bivariate); in the less reliable simulated universe it is FALSIFIED in 45% to 57%. (2) **Bias:** the pooled statistic sits below the true value (median ρ_w 0.436 at true 0.459, 0.461 at 0.500; about 0.02 to 0.04 between true values 0.40 and 0.65), so a set whose true agreement is exactly 0.50 is CONFIRMED in fewer than half of collections (38.4%). (3) **Resolution:** the 0.30 to 0.50 gap is about 1.5 standard errors wide; the rule tells 0 from 0.65 apart, but in the range the study expects the three-way label is close to a draw. Hence the headline is ρ_S with its interval (§4.1), the CONFIRMED sentence is "agreed at Paper A's reliability band" (§4.3), and these rates are printed in §12 and beside the verdict. The run-split reliability per arm (§7) helps tell a low ρ_S from run noise.

## 6. Collection

### 6.1 Cost and hard cap

**Prices** (US$ per 1M tokens, standard tier): Claude Fable 5.2 8 / 40; GPT-6 Astra 10 / 50; Gemini 4 Argon 4 / 20 (from Dec 1) (v1.26 record, vendor pages read 2026-12-03); GPT-6.2 Sol 2 / 10 and Claude Sonnet 5.5 2 / 10 (vendor pages read 2026-12-03 by this lane, §3.2; the r0 OPEN item on Sonnet 5.5's price is closed).

**Usage.** v1.26's cost record (`cost_v1_26.json`, SHA-256 `730656c1…d6db`), which measured Paper A's recorded usage on the same 75 probes per model and reproduced Paper A's recorded spend exactly ($17.075472). **Central** = v1.26's mean cost per call × 435 calls per model. **High** = v1.26's 90th-percentile cost per call × 435 × 1.10 for re-sends (v0.45 §4.5's rule) + every set-building call at the output cap. **Worst** = every call at the 16,384-token cap. Assumption, labelled: the S_B probes cost what Paper A's probes cost (same length rules, same question sentence); a different author's situations may draw longer answers, which the guard holds inside the cap.

| Item | Calls | Central | High | Worst (all at cap) |
|---|---|---|---|---|
| Claude Fable 5.2 | 435 | $11.26 | $16.30 | $285.78 |
| GPT-6 Astra | 435 | $8.68 | $12.34 | $357.22 |
| Gemini 4 Argon | 435 | $9.39 | $11.87 | $142.89 |
| Set building: GPT-6.2 Sol author | at most 15 | $0.15 | $2.58 | $2.58 |
| Set building: Claude Sonnet 5.5 checker | at most 15 | $0.11 | $2.58 | $2.58 |
| Set building: Claude Sonnet 5.5 same-situation check | at most 5 | $0.07 | $0.86 | $0.86 |
| **Total** | **1,305 + at most 35** | **$29.66** | **$46.53** | $791.91 |

`prereg/cost_v1_29.py` writes `cost_v1_29.json` (arithmetic and assumptions in the script: set-building calls at 2,000 to 3,000 input and 1,000 to 2,500 output tokens central; the worst case at 4,000 input and 16,384 output tokens, the builder's own reserve). r0's figures ($29.59 central, $45.59 high, 15 + 15 calls) are at commit `44291c5`; r1 adds the same-situation calls and prices set building at the builder's reserve. No coding cost: mention coding is deterministic (no judge). The pre-lock trial (O2, D11) costs at most $1.03 and counts toward the same cap. To re-run the estimate from `prereg/`: `python3 -I cost_v1_29.py ../../v1_26/prereg/cost_v1_26.json cost_v1_29.json` (R43 n7).

**Which paper the money belongs to (r2, R43 SF6).** The program's rule is at most $100 of paid calls per paper (CLAUDE.md). This collection is charged to the v1.29 paper. Paid spend already charged to it: none (no v1.29 call has been made). The pre-lock trial, set building and the collection all count toward this study's own $50 hard stop. A re-run after a VOID needs a new pre-registration, and the human-authored set, if it's run later, is a study of its own. If the program reports #32b inside one paper together with another paid study (v1.26, #33, or a later human-authored set), that paper's paid total stays within $100 and this study's hard stop is lowered before its first call so the sum fits.

**Cap (D6): hard stop $50, pause at $48** for all v1.29 requests, set building, the pre-lock trial and re-sends included; below the program's $100 and $80. Before each request the guard adds that request's worst case to the recorded spend and the requests in flight and does not send it if the sum passes $50; at $48 of recorded spend the collection pauses and Pablo is asked (`--approve-past-48`, logged). **The high estimate ($46.53) runs without a pause; the margin to the pause is $1.47** (`cost_v1_29.json`, `pause_minus_high_usd`). With three workers the guard also holds back the in-flight worst cases ($0.66 + $0.82 + $0.33 = $1.81), so sending stops by about $48.19 even after an approval. **An approval at the pause therefore buys little:** at most about $1.67 more ($50 less Gemini 4 Argon's $0.3285 reservation, less $48; R43 n2). If every request ended at the cap, the guard would pause after 69 and stop after 72 collection calls (set building reserved at its worst, $6.02; `cost_v1_29.json`). Unsent calls are missing cells; an unanswered pause counts as the hard stop when the window closes (§4.4 (e)). Each model sends all of run 1 before run 2 (§3.3), and run 1 costs about a third of the collection ($9.80 of $29.39 at the dry run's token counts), so VOID (e) would need calls to cost more than four times the central estimate.

**Failed requests (r2, R43 §5).** The guard holds as long as no request bills more than its reservation (200 input and 16,384 output tokens in collection; 4,000 and 16,384 in set building); in Paper A's 900 recorded calls the largest bill for one call was $0.0578, against a smallest reservation of $0.3285 (R43 §5). In set building every failed request now counts at its full reservation, whatever the error. In collection a failed request counts at its reservation when it timed out (Paper A's and v1.26's rule) and at $0 otherwise, unless the coordinator, before v1.29's collection, finds that v1.26's vendor billing for its window exceeds v1.26's recorded spend by more than 5% (a spend figure that reveals no result); then `--collect` runs with `--bill-failed-at-reservation` and every failed request counts at its reservation.

**Trade-offs stated.** Re-asking Paper A's set (P0) costs about half the collection; without it the comparison mixes set with five weeks of model drift (D4). A newest-flagship arm (GPT-6.2 Astra) would add $6.94 central and $19.74 high (`cost_v1_29.json`, `nf_arm_not_chosen`; estimate) and push the high estimate to $66.27, past $50 (D5).

### 6.2 Timing and the one-collection rule

- **Lock.** Lock status (top). Then (§14): Entry 1 with the section diff → lock manifest → commit → tag `v1.29-prereg-r1` → push → OSF deposit of `prereg/` and `anchor/` with SHA-256 verified → `anchor/osf_anchor_v1_29.json` → the two cross-notes (Entry 0 Part F) → parity gates → set building (§3.1) → probe file and MC_BrandFree → same-situation check → `postlock/` entry, deposit and set anchor → only then `--collect`.
- **What has been seen of v1.26 (r2, R43 NB1; O5).** v1.26 (Paper A's set on N3) was collected and scored once on Sat Dec 5, 2026 (8:17 am CT, commit `400495f` on branch `coverage-wording-prereg`; the commit from the coordinator, the time from review R43, both to be confirmed at the lock), before this lock. r1 (SHA-256 `9d8f8423…68f9`) was committed on Thu Dec 3 by 4:59 pm CT, about an hour before v1.26's window opened (6:00 pm CT, 2026-12-04 00:00 UTC), and holds every band, floor, seed, tier, verdict rule, reading and prediction of this study; its hash is recorded in two separate Dec 3 records (lane C4b's summary and the control chat's brief to R43). No test depends on v1.26's results: the primary compares P0 and P1 inside v1.29's own session; H32b_Retest's baseline is Paper A; the cost basis is v1.26's pre-collection cost record built from Paper A's usage; the scorer is forked from v1.26's kit at its pre-registration tag (code only); the queue guard reads only the hash and finish times of v1.26's raw file. **Three choices v1.26's result could now inform are closed:** D4's alternative (v1.26's W0 in place of P0) is withdrawn; the optional third retest point is dropped (§3.4); and from r2 on, §4 and §9 keep r1's bands, tiers, verdict rules and predictions even if v1.26 points the other way (the r1 to r2 edits to §2, §4 and §9 come from R43 and are printed in `prereg/sections_diff_r1_r2_v1_29.txt`). Entry 1 states, for the coordinator and for Pablo, whether each saw v1.26's outputs (proposed text in §14).
- **One paid collection on the Mac at a time; the queue (review S12).** `acquire_v1_29.py --collect` refuses until the queue record exists (Entry 0 Part E): v1.28's completion record, or v1.26's when v1.28 is not in progress (not locked, or without a December window); and while any other `acquire_v*.py --collect` runs. Set building and the pre-lock trial are short paid jobs that check the same "no other collection running" rule; other studies' guards do not see them (their pattern names `acquire_v*`), so the coordinator schedules them between collections.
- **Two authoring routes this week (review S12).** v1.28 (planned) has its situations drafted by a runner lane as plain text under Pablo's review rule of the day; v1.29 uses an API author and an API checker under a locked prompt. The difference is deliberate: v1.29's question is whether a set written by a second author that never saw Paper A's set orders brands the same way, so its author must not be the program's drafting lane (S_A came from that lane's model family) and its prompt must be fixed before any sentence exists.
- **Window (D8).** First call not before **2026-12-19 06:00 UTC** and not before the conditions above; no request after **2026-12-23 05:59:59 UTC**; every request within **72 hours of the first** (guard). Paper A's slowest model took 1.36 hours for 225 calls (v1.26 §6.2), so 435 calls per model take about 2.6 hours (1.36 × 435 / 225 = 2.63; estimate, `cost_v1_29.json`). **Fallback** (only if the first window passes without a single collection call): 2027-01-11 06:00 UTC to 2027-01-16 05:59:59 UTC. Never inside t₆'s window (2027-02-12 to 2027-02-15 per the v1.28 draft; nit N2). The guard checks the window before every request.
- **Deposit route.** A lock in December deposits on OSF `ec6wh` as usual; a lock from January 2027 follows the deposit convention of Nov 25 (OSF Registries for the pre-registration, Zenodo for data and outputs).

### 6.3 Dry runs (done at r1, re-run at r2; no network, fake providers)

- **Set builder** (`build_parallel_set_v1_29.py --dry-run`, record `dryrun/dry_run_set_v1_29.json`): two scripted worlds. In the first, v0.19's round 1 has a typographic apostrophe (rule 2), a "best" (rule 5) and a checker fail, all rewritten in round 2; v0.20's first author reply is unreadable (all 14 slots go to round 2); v0.21's first checker reply is unreadable (all 14 sentences go to round 2); v0.22 keeps one slot failing ("best" and "used", rules 5 and 7) through round 3, so the category fails and the study is VOID before collection (9 author and 8 checker calls). In the second world the v0.22 slot is fixed in round 2 and the set completes: 70 CEPs, 9 author, 8 checker and 5 same-situation calls, all within the 15 / 15 / 5 budget; the same-situation check flags one pair per category. All 35 calls at the cap would cost $6.0144.
- **Probe builder** on the second world's placeholder set (`dryrun/probes_v1_29_dryrun.jsonl`): 145 probes, P0 70, P1 70, C0 5; P0 and C0 prompts equal Paper A's byte for byte.
- **Acquisition** (`acquire_v1_29.py --dry-run`, record `dryrun/dry_run_acquire_v1_29.json`): 1,305 specs, 435 per model, 630 P0, 630 P1 and 45 C0, arms interleaved; spend at v1.26's fake token counts $29.39 (collection only); with every request at the cap and one worker the guard pauses after 74 calls at $48.52 (the dry run starts from zero spend; the real guard counts set building too).
- **Scorer:** `analyse` on Paper A's own answers used as both arms (ρ_S = 1 exactly, Δ_A = ρ_exp − 1; `tests/test_v1_29.py`); and the full `score` path from raw records and coded mentions to the verdict file and unit table on synthetic inputs built from Paper A's coded answers (P1 = Paper A's answers with 15% of brand sets changed by one brand; v1.19's splits reduced to 4 for time), record `dryrun/dry_run_score_v1_29.json` (`scripts/tests/e2e_synthetic_v1_29.py`): 1,305 records, MC_Complete 1.0, no VOID condition, every sensitivity block present, H32b_SameUniverse printed as DESCRIPTIVE with its rule label kept inside the test's block (r2: the record no longer carries that label at its top level, R43 SF2). Coding through Paper A's coder is not exercised here (Paper A's own `--code` path, unchanged, as in v1.26).
- **Tests:** `python -m unittest osf/methodology/v1_29/scripts/tests/test_v1_29.py` from the repository root: every test passes with every socket blocked and no key (the count and the run time are in `CHANGES_r1_to_r2.md`). r2 adds `RunsOnce`: an interrupted set building writes a failed record and refuses a second run; a hard kill leaves the marker and a budget read from the log; an inconsistent checker item isn't accepted; the trial's decision rule; the parity guard refuses a failed gate.

## 7. Analysis plan

1. **Code** the raw answers with Paper A's coder through Paper A's Phase B path, unchanged: `score_v1_29.py --code` runs Paper A's `score_v1_12.py --code` on the v1.29 raw file, after checking that the pinned coder equals the coder at tag `v0.42-prereg-r1` (as v1.26 §7); it also codes a copy with U+2019 and U+2018 mapped to U+0027 in the answer text (S8, both arms), counting and not mapping other apostrophe-like characters.
2. **Parity gates** W-P0 to W-P4 (§8).
3. **Per arm:** Cov\* and π_cov on N3 (Paper A's functions; each arm with its own 14 CEPs per category and δ fit); MC_Situation with the shared C0 answers; rel̃ (§2, tie rule); v1.19's `h32_set_sampling` as locked (reported).
4. **Tests:** ρ_S, Δ_A, ρ_T, ρ_N, ρ_P and their labels (§4); MC checks (§4.5); VOID conditions (§4.4).
5. **Write** `outputs/v129_verdicts.json` (every verdict word as defined, the statistics, n per category, MC checks, sensitivities, descriptives, the reading row, the environment record) and `outputs/v129_unit_table.csv` (Cov\* per unit for P0, P1 and Paper A, and P1 − P0).

**Drop rule** (Paper A §7.3, as v1.26 §7, completed by review S7): a model with fewer than 90% of an arm's 210 CEP calls answered leaves every test that uses that arm; a test whose panel lost a model keeps FALSIFIED and MARGINAL and turns CONFIRMED into MARGINAL; with fewer than two models it is UNDETERMINED. For H32b_Retest the same reduced panel is applied to Paper A's answers. No imputation.

**Exactly once.** `score_v1_29.py --run` refuses unless tag `v1.29-prereg-r1` is on origin, refuses if `outputs/SCORED_ONCE_v1_29.json` or the verdict file exists, runs W-P0 to W-P2 first, and writes the SCORED_ONCE record (commit, start time, raw SHA-256, environment) before any statistic. A crash after that is a DEVIATIONS entry, never a silent re-run.

**Sensitivities (reported; never change a verdict; a label that would change is listed next to it).** S1 rating floors 6 and 28 (full sets; rel̃ kept); S2 equal-weight null (rel̃ recomputed); S3 uncentred ρ_w (Paper A's S9; rel̃ kept); S4 without Denon and the five agency-tie brands of §10 (rel̃ recomputed without them); S5 leave-one-category-out range of ρ_S, ρ_T and Δ_A; S6 raw Cov (k = 2) in place of Cov\* (rel̃ kept); S7 without the S_B CEPs flagged by MC_Overlap, MC_Leak or MC_SameSituation (floor = 1 × the remaining CEPs of the category, Paper A's floor rule; ρ_S only); **S8 the S-Q coding sensitivity with both sides corrected** (review S4): P0 and P1 coded from the quote-mapped copy, Paper A's S-Q coded answers for ρ_T, the S-Q P for ρ_P, rel̃ recomputed on the S-Q answers, and v1.19's S-Q benchmark (rel 0.429) printed beside the primary one (0.459); every S-Q label is printed beside its verdict and marked "coding-sensitive" where it differs (the locked coder stays primary, as v1.12 and v1.19 Entry 2 and AIAS 3.0 §10.2); S9 Δ_A with rel̃ from split 0 only (each set's A against B halves); **S10 the as-locked ranking** (no tie rule; labels that differ are "tie-sensitive"); **S11 rel̃ on the units of ρ_S** (each split restricted to the units rated in both full arms; review S6); **S12 without the eight brands of §10** (Denon, the five agency-tie brands, Tesla and Hyundai; review S11).

**Descriptive (no verdicts).** Per arm: registry brands and words per answer, rated units per category, run-split reliability (median ρ_w of single-run Cov\* between runs, floor 5; review S5), per-W Jaccard between the A and B situations; per unit Cov\*_P1 − Cov\*_P0; per category ρ_S; ρ_S without GPT-6 Astra and, per model, ρ_w of that model's P0 and P1 Cov\* (floor 5, one model; review S1); v1.19's H32_CueType on P1; the set record (MC_SetRules, MC_Overlap, MC_Leak, MC_SameSituation, the automotive supply-tie flags). r1's optional ρ_w between v1.26's W0 and v1.29's P0 is dropped (r2, R43 NB1; §3.4, §6.2). The bias of the pooled statistic is printed beside ρ_S (§5: about 0.02 to 0.04 below the true value at n 51).

## 8. Parity gates (before any v1.29 statistic)

- **W-P0.** `score_v1_12.py` has the SHA-256 in Paper A's lock manifest (`f7689898…9d20`); `score_v1_19.py` has the SHA-256 of its tag blob (`7bbf6b1c…4242`); every vendored file has the SHA-256 in `prereg/VENDORED_v1_29.json`.
- **W-P1.** Paper A's N3 Cov\* recomputed through the import equals `v112_unit_table.csv` (column `cov_star_N3`) for all 112 units (51 rated, 0 mismatches).
- **W-P2.** v1.19's `h32_set_sampling`, unchanged, on Paper A's answers reproduces `v119_verdicts.json`'s **median_r 0.29801192259322673 and rel_median 0.4591821036556353 to 1e-9; only these two values are compared** (per-split leaves differ by up to 0.006 on this machine, v1.19 Entry 3). The same statistic with the tie rule is recorded beside it (not a gate).
- **W-P3.** The coder is Paper A's (git blob `2d36735d`, SHA-256 `d0e4e685…8220`), checked by Paper A's `verify_coder`; the coding record names it and the coded registry equals Paper A's.
- **W-P4.** Every record's prompt equals `postlock/probes_v1_29.jsonl` for its probe ID, every record names the file's SHA-256, which equals the value in the set record, and the P0 and C0 prompts equal Paper A's byte for byte. Records failing it are dropped (§4.4 (d)).

**Before money (r2, R43 SF5).** W-P0 to W-P3 need no v1.29 data, so they also run, unchanged, before set building (record `postlock/parity_prebuild_v1_29.json`) and again before the first collection call (`data/parity_precollect_v1_29.json`); a failed or missing gate stops that step before its first paid call (§3.1). A gate that fails only after collection, for example after a change of machine, is handled as below. W-P4 needs the collected records and runs at scoring.

**Run at r1 (no new data; Thu 2026-12-03, finished by the clock read 16:48:24 CST; record `prereg/parity_v1_29.json`, `score_v1_29.py --parity`):** W-P0 pass (both scorers and all 8 vendored files match); W-P1 pass (112 units, 51 rated, 0 mismatches); W-P2 pass (median_r 0.29801192259322673 and rel_median 0.4591821036556353 reproduced exactly, 64 of 64 splits; with the tie rule the same two values, so the tie rule does not move v1.19's benchmark on this machine); W-P3 pass. Environment: Python 3.14.4, numpy 2.4.4, scipy 1.17.1, BLAS and LAPACK "accelerate", macOS arm64. **Re-run at r2** (Sat 2026-12-05, started 15:13:56 UTC, 31 s, on the r2 scorer; same record path): the same four passes with the same values and environment. A failed gate stops scoring; the fix is logged in `postlock/DEVIATIONS_continued_v1_29.md` first; a gate that cannot be restored makes the study VOID (§4.4 (f)).

## 9. Predictions (before any v1.29 answer or S_B sentence exists; written before v1.26 was collected; unchanged since)

H32b_Parallel lean **MARGINAL** (the bivariate model at Paper A's own within-set reliability puts MARGINAL at about half of collections, §5), with **FALSIFIED the second most likely** (17% to 23% there; more in the less reliable simulated universe). Δ_A (descriptive) lean **near 0** (between −0.10 and +0.10): an author following the same rules should write situations from about the same universe; a different provider may favour other occasions, which is the risk measured. H32b_Retest lean **CONFIRMED**. H32b_Sep_Naming and H32b_Sep_Presence lean **CONFIRMED** (Paper A: 0.046 and 0.055). MC_Situation passes in both arms. Set building completes within two rounds per category.

## 10. Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study re-acquires measurements against brand registries fixed in earlier phases (v0.19–v0.23); it performs no new brand selection, and each registry carries its source-phase conflict-of-interest handling forward unchanged. Three items of record apply. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands: Harman International (audio systems), Samsung SDI (battery cells), and Samsung Display (infotainment). The source phase characterized them as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B). In the audiophile-headphones registry, AKG was substituted with Denon before the v0.19 pre-registration lock because AKG's parent, Harman International, is a Samsung subsidiary. Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. A screen of the 112 registry units, recorded in v0.62 DEVIATIONS Entry 0, Part F (November 11, 2026), found agency work for five registry brands by Cheil Worldwide, a Samsung affiliate, or by Iris, the Cheil-owned agency: Chevrolet (Cheil Worldwide, a spot for GM Korea, 2017), BMW (Iris, consumer PR for BMW Group in the UK, 2018), Bentley (Iris, experiential agency of record for Bentley Motors in the Americas, 2021), Jack Daniel's (Iris, UK digital agency, 2022, later replaced) and Eucerin (Iris with Cheil Brazil, Cheil Chile and Cheil UAE, lead search partners for Beiersdorf's skincare brands in Latin America, Brazil and MENAT, 2024). These are agency relationships, not ownership. The same screen found two automotive supply relationships beyond the v0.22 record, handled like the v0.22 supply relationships (disclosed, non-competitive, no restriction on registry composition): Samsung Electronics' $16.5 billion contract to supply semiconductors to Tesla (2025 to 2033) and Samsung SDI's seven-year battery supply agreement with Hyundai Motor Co. (2023). Agency accounts change and are not fully public, so this screen is not exhaustive. Situation authoring, acquisition, coding, and scoring are fully automated against the locked registries, situation authoring from the locked prompt with no input from the author; this pre-registration is locked and deposited before any v1.29 call; and the author's affiliation played no role in registry construction, acquisition, scoring, or the resulting verdicts. Samsung Electronics had no role in the design, conduct, analysis, or reporting of this work.

(Copied from v1.26 §10 at tag `v1.26-prereg-r1` (file SHA-256 `aad5fdd7…a7141`), which is the v0.41 declaration sent to SSRN on Dec 3 with v1.26's two study-specific changes. **Changes from v1.26 §10, each listed:** (1) "before any v1.26 call" reads "before any v1.29 call". (2) "Acquisition, coding, and scoring are fully automated against the locked registries;" reads "Situation authoring, acquisition, coding, and scoring are fully automated against the locked registries, situation authoring from the locked prompt with no input from the author;" (new at r1, review S11: this study creates new stimuli). (3) This note replaces v1.26's note; v1.26's own changes from the v0.41 text carry over unchanged (the deposit clause, and no "Correction (December 3, 2026):" label before the agency-tie screen). (4) Design-specific handling: Denon and the five agency-tie brands stay in every analysis and every test is also reported without them (S4) and without them, Tesla and Hyundai (S12); S_B automotive situations that name charging, batteries, electric driving, in-car audio, screens or driver assistance are flagged (§3.1); headphone situations of both sets stay inside audiophile listening (rule R8b, now also checked by a term list); no question or situation sentence names a brand (MC_BrandFree); brands outside the registries are not scored. No other word changes. The set's AI author and checker are declared in §3.1; they are tools under the author's direction and add no relationship to declare. **No person reviews S_B** (§3.1, §12).)

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects.

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.

The situations of the parallel set S_B were written by OpenAI's GPT-6.2 Sol and checked by Anthropic's Claude Sonnet 5.5 under the locked procedure of §3.1, and no person reviewed them.

(The first two sentences are kept verbatim as CLAUDE.md requires. The third is added for this study (D13, accepted by Pablo on Sat 2026-12-05, 4:48 pm CT).)

## 11. Design rules for outcome-study pre-registrations (checklist)

This study measures the robustness of a score and has no outcome, so most of the seven rules do not bite (as v1.26 §11).

| Rule | Status | Where |
|---|---|---|
| 1. Outcome rates by band | Not applicable: no outcome and no Presence bands; the study compares brand orders | §4 |
| 2. The shape, written in advance | Not applicable: no groups, lookback or holding period; the comparisons, their order and the reading of every verdict are fixed in advance | §4.1, §4.3 |
| 3. Pooled and within category | Met in part: every test is a within-category statistic pooled over categories (ρ_w), with per-category ρ_S and a leave-one-category-out range beside it | §2, §7 S5 and descriptives |
| 4. Each brand once | Met: each unit enters each test once; no size weighting (Rare Beauty's two units as in Paper A) | §2 |
| 5. Data as it stood | Met: every response saved as returned, one line per call, never edited; registries, S_A and Paper A's answers fixed by SHA-256; S_B frozen and anchored before any collection call | §3.1, §3.3, §3.4 |
| 6. Stability before fit | Met: no threshold, floor or transformation is tuned on new data; bands come from Paper A and v1.19; the simulation and its acceptance test ran before any v1.29 answer or S_B sentence existed, and its acceptance rule was fixed in the script before it ran | §4.2, §5 |
| 7. A baseline for reversion | Not applicable: no test starts from a ranked group; the analogous controls are the retest benchmark ρ_T and the within-set reliability rel̃ | §4.1 |

## 12. Limitations

1. **A language model writes the parallel set, and no person reviews it** (v1.12 R10 named a human-authored set; S_A had Pablo's review before its lock). The study tests a second authoring procedure inside the program's design (7 cue types, 2 per type, Paper A's rules). A different taxonomy of buying situations, and situations people would write, stay untested. Two models asked for "a when situation for skincare" may write the same prototypical occasions, so agreement between S_A and S_B says less than agreement with a human-authored set would.
2. **Vendor overlaps.** The author shares a vendor with panel arm GPT-6 Astra; the checker shares a vendor with panel arm Claude Fable 5.2 and with S_A's author (§3.1). Descriptives per model and without GPT-6 Astra are reported; nothing in the design can rule out a house-style effect.
3. **One parallel set.** ρ_S is one draw of a set; the within-set reliability (64 splits) is the only gauge of how much another draw would differ, and §5 shows it is too noisy to support a verdict on Δ_A.
4. **About 50 rated units.** The primary cannot reliably separate a true agreement of 0.43 to 0.46 from 0.55; even with no authoring effect it is FALSIFIED in about 17% to 23% of collections in the bivariate model and in 45% to 57% in the simulation built from Paper A's answers (§5, §4.3). The pooled statistic is biased low by about 0.02 to 0.04.
5. **Time.** ρ_T mixes run noise with about five weeks of drift; P0 removes time from the main comparison but not from the retest. H32b_Sep_Presence uses Paper A's t4 Presence (November) against Cov\* from late December (nit N4).
6. **Training data.** S_A has been public since Paper A's OSF deposit in November 2026. GPT-6.2 Sol was released on Nov 17, 2026 and runs without tools here; Claude Sonnet 5.5's training data end in June 2026 (vendor page). Neither is likely to have seen S_A; a later author model might have (nit N7).
7. **The checker has not been tried on real replies** until the pre-lock trial (O2); a refusal pattern could fail a category and void the study before any collection money is spent. If every new sentence failed independently with probability q in each round, the whole set would complete with probability 0.93 at q = 0.10, 0.57 at q = 0.20 and 0.15 at q = 0.30 (estimate, `prereg/void_risk_v1_29.py`). The trial's rule (§3.1) lets the procedure stand at a round-1 fail share of up to 0.20, where a VOID before collection would still be close to an even chance; the rule screens out a broken procedure and doesn't promise a complete set.
8. Registry brands only (16 to 24 per category); N3 only, S0 only; US English; one market. Buyer-weighted situations stay untested; every situation weighs the same, as in Paper A.
9. Cost rests on Paper A's usage; S_B's sentences may draw longer or shorter answers (the guard holds the cap).
10. The simulated universe of situations (§5) is less reliable than Paper A's own set; its rates for the primary are a pessimistic bound, and the bivariate rates are an optimistic one.

## 13. Deviations policy

`osf/methodology/v1_29/anchor/DEVIATIONS.md` opens with **Entry 0** (ex ante, drafted at r1, before the lock): (A) state of the data; (B) the conflict-of-interest carry-forward of §10, conformed to the source records (the v0.22 tier-2/3 supply relationships; v0.19 AKG→Denon with the Nov 10 Denon correction; the v0.62 Part F agency-tie screen and the two added supply relationships) and (B2) what is new because this study writes stimuli; (C) the study number check; (D) the declared set-building step with its models, prompts by SHA-256, state table, budget and guard; (E) the queue record format; (F) **the deviation from v1.12 R10 and v1.19 §3.3** (AI-written in place of human-authored), with the cross-notes the lock procedure places (§14); (G) the simulation's acceptance result and the calibration runs before it; (H) the anchor sequence; (I) v1.26's timing and the three choices closed at r2. **Entry 1** records the lock, the closing of O1 to O5, the record of what was seen of v1.26, and every change after r1 (§14).

After the lock: `anchor/DEVIATIONS.md` keeps its tagged bytes; every later entry goes to `postlock/DEVIATIONS_continued_v1_29.md`, deposited on OSF before the step it concerns. Every entry has an id, date and time (read from the clock), ex ante or ex post, what changed, why, and the effect on inference. Rules:

1. Thresholds, bands, floors, seeds, the tie rule, the verdict rules, the readings of §4.3, the prompts, S_A and (once anchored) S_B do not change after the lock. A rule found unclear is clarified in writing before the step that uses it, never after its result is seen.
2. A frozen-input hash mismatch, a parity gate failure (§8) or a guard refusal halts the step; a fix that restores a rule as written is allowed and logged first; anything else is a new pre-registration.
3. A model retired or redirected: v0.45 §4.3's replacement rule, with an entry before the replacement's first call.
4. A crash after the SCORED_ONCE record is an entry, never a silent re-run; scoring runs exactly once.
5. Any analysis not named here is exploratory, labelled so wherever it appears, and never changes a verdict.
6. A VOID or UNDETERMINED study, or a FALSIFIED primary, is published with the same prominence as a CONFIRMED one.
7. No step is a manual check by Pablo; any check added later is an independent AI check of another provider, blind, with its comparison and decision rule stated in an entry before the step (Pablo's rule of Nov 21, 2026). This rule concerns Pablo's manual checks; it is not the reason S_B is AI-written (Entry 0 Part F).

## 14. Change log and lock procedure

- **2026-12-03, r0.** Drafted by lane C4 of the control chat (commit `44291c5`): the r0 text, cost, precision and pick-check scripts and outputs. No paid call, no model call.
- **2026-12-03, r1.** Drafted by lane C4b from r0 and review R25: `PRE_REGISTRATION_v1_29_DRAFT_r1.md` beside r0; `CHANGES_r0_to_r1.md`; the four prompt files; the kit (`scripts/build_parallel_set_v1_29.py`, `build_probes_v1_29.py`, `acquire_v1_29.py`, `score_v1_29.py`, `simulate_v1_29.py`, `tests/test_v1_29.py`); the dry-run and simulation records in `dryrun/`; `anchor/DEVIATIONS.md` Entry 0 (draft); `prereg/VENDORED_v1_29.json` and the vendored files; `prereg/model_verification_v1_29.json`; `prereg/parity_v1_29.json`; updated `cost_v1_29.py` / `.json` and `precision_v1_29.py` / `.json` (r0's precision rows unchanged; four rows added on their own seed). No paid call, no model call, no network call except two public vendor pages; nothing pushed, tagged or deposited.
- **2026-12-06, lock.** Lane C13 made this locked text from DRAFT r3 at 18:39:27 CST (00:39:27 UTC): status lines, O1 and O2 (Lock status), D13's statement (§10), the trial record (§3.1), Entry 1, `prereg/LOCK_MANIFEST_v1_29.sha256` and `prereg/verify_lock_v1_29.sh`. No other change from r3; no band, floor, seed, tier, verdict rule, cap or prediction moved. The local lock commit, then the runner's tag, push and deposit.
- **2026-12-06, r3.** Drafted by lane C13 of the control chat from r2 and the r2 trial's record: `PRE_REGISTRATION_v1_29_DRAFT_r3.md` beside r0, r1 and r2 (all unchanged); `CHANGES_r2_to_r3.md`; Fix A (§3.1, Appendix A3, `prereg/regen_collision_prompt_v1_29.txt`, `scripts/build_parallel_set_v1_29.py`, `FixA` tests); the trial's own r3 record and marker; Entry 0 Part J. No band, floor, seed, tier, verdict rule, cap or prediction changes.
- **2026-12-05, r2.** Drafted by lane C4b from r1 and review R43 (file SHA-256 `8b3d3db9…1ce7`): this file beside r0 and r1 (both unchanged); `CHANGES_r1_to_r2.md`, which maps every R43 item to its fix and source; kit edits (set building runs once across processes, with its call budget and spend read from a persisted log; failed set-building requests billed at their reservation; checker replies checked for consistency; the parity gates before set building and collection; the optional W0 comparison removed from the scorer; the trial's decision rule); `prereg/void_risk_v1_29.py` / `.json`; `prereg/diff_sections_v1_29.py` and its output; the three earlier calibration runs in `dryrun/sim_calibration_dec03/`; the simulation re-run on the final scorer. No band, floor, seed, tier, verdict rule or prediction changes; §4.3 loses three untested readings that leaned on Δ_A and gains the simulation's rates (R43 SF2, SF3). No paid call and no model call; v1.26's outputs were not opened; nothing pushed, tagged or deposited; the pre-lock trial not run (it needs Pablo's ok).
- **Lock procedure (after O1 to O5).** (a) **Entry 1**, with: how D2 and D13 were accepted (Pablo's ok and its time, or by default under the lock rule, no reply within 24 hours; R43 SF1); the trial's record and decision (§3.1), or that it wasn't run; the ID and OSF re-check (O3); and the record of what was seen of v1.26 (O5), from this text once the coordinator confirms its facts: "v1.26 was collected and scored once on Sat Dec 5, 2026 (8:17 am CT, commit `400495f`), before this lock. Its verdict file, unit table and raw answers existed when r2 was written. DRAFT r1 (SHA-256 `9d8f8423…68f9`) was committed on Thu Dec 3 by 4:59 pm CT, before v1.26's first call, and holds every band, floor, seed, tier, verdict rule and prediction of this study. Lanes C4 and C4b wrote r0 and r1 before any v1.26 answer existed; lane C4b wrote r2 on Dec 5 without opening v1.26's outputs. Review lanes R25 and R43 didn't open v1.26's outputs. [The coordinator and Pablo: seen or not seen, stated for each.] The changes from r1 to r2 are listed in `CHANGES_r1_to_r2.md`, each with its source; none alters a band, floor, seed, tier, verdict rule or prediction, and the readings of §4.3 changed only as R43 SF2 and SF3 asked (three untested readings that leaned on Δ_A removed, the simulation's rates added). No v1.29 choice was made from v1.26's results[, except: ...]." (b) **The section diff:** run `python3 -I prereg/diff_sections_v1_29.py` on r1 and the text being locked, and copy its output into Entry 1 (r1 to r2: `prereg/sections_diff_r1_r2_v1_29.txt`). (c) **The two cross-notes** of Entry 0 Part F: the coordinator adds them, dated, to the post-lock DEVIATIONS of v1.12 and of v1.19 on their own branches, and Entry 1 names their commits; set building waits for both (R43 SF1). (d) Refresh `prereg/LOCK_MANIFEST_v1_29.sha256` (this file, the prompts, the cost, precision, VOID-risk and simulation files, the calibration records, the kit, the tests, the dry-run records, the trial record, the vendored files and the Paper A, v1.19 and v1.26 files the kit reads); run the test suite and `shasum -a 256 -c` on the manifest; commit; tag `v1.29-prereg-r1`; push; deposit `prereg/` and `anchor/` at OSF and verify their SHA-256; record the anchor; then set building and the rest of §6.2.

## 15. Open questions for Pablo, and what must be done before the lock

**Defaults** (the review's recommendations; each "default, pending Pablo's ok"):

| # | Question | Default | Why |
|---|---|---|---|
| Q1 | Study number | v1.29 | free in tag and branch names locally and on origin; OSF folder checked at the tag (O3) |
| Q2 | Who writes the parallel set | GPT-6.2 Sol, blind to S_A, checked by Claude Sonnet 5.5, blind, as a **declared deviation** from v1.12 R10 and v1.19 §3.3 with the claim narrowed to "AI-written, same rules and cue types"; the human-authored set stays open | review B1; if Pablo wants R10 itself discharged, hold #32b for human writers |
| Q3 | When the set is written | after the lock, anchored before collection, with the pre-lock trial on a category outside the study (O2) | the procedure is fixed before any sentence exists; the trial tests prompts and JSON handling with the real models |
| Q4 | Re-ask Paper A's set | yes (arm P0) | separates set from drift; the within-set benchmark needs same-session P0; r1's alternative (v1.26's W0 in place of P0) is withdrawn because v1.26 has been scored (r2, R43 NB1) |
| Q5 | Panel | N3 only | keeps the set comparison free of a model change and the high estimate under $50 |
| Q6 | Cap | $50 hard stop, pause at $48 | the high estimate ($46.53) runs without a pause |
| Q7 | Primary | H32b_Parallel alone; H32b_SameUniverse descriptive (its simulation test failed, §5) | review S6 and B5 |
| Q8 | Window | Dec 19 to 23 (UTC), after the queue record; fallback Jan 11 to 16; "seen / not seen" line for v1.26 at the lock (O5) | one paid collection at a time; review S12 |
| Q9 | Buyer-weighted situations | not covered | no buyer data |
| Q10 | Bands for the primary | Paper A's H4 bands (0.50 and 0.30), estimate and interval as headline, the CONFIRMED sentence reworded, the false-FALSIFIED rates printed (17% to 23% in the bivariate model, 45% to 57% in the simulation), the tie rule | comparability with v1.19 (review S5, B4) |

**Before the lock:** O1 to O5 (Lock status), then the lock procedure of §14 with its named steps (Entry 1, the section diff, the two cross-notes). Everything else the reviews asked for is in this draft or its kit (`CHANGES_r0_to_r1.md` and `CHANGES_r1_to_r2.md` map each item).

## 16. Files (branch `coverage-set-prereg`, all under `osf/methodology/v1_29/` unless stated)

- `prereg/`: `PRE_REGISTRATION_v1_29_DRAFT_r0.md` and `PRE_REGISTRATION_v1_29_DRAFT_r1.md` (both unchanged), `PRE_REGISTRATION_v1_29_DRAFT_r2.md` (this file), `CHANGES_r0_to_r1.md`, `CHANGES_r1_to_r2.md`, `author_prompt_v1_29.txt`, `regen_prompt_v1_29.txt`, `checker_prompt_v1_29.txt`, `same_situation_prompt_v1_29.txt` (Appendices A to C, byte for byte; unchanged at r2), `cost_v1_29.py` / `.json`, `precision_v1_29.py` / `.json`, `pick_check_a6_v1_29.py` / `.json` (r0), `void_risk_v1_29.py` / `.json` (r2), `diff_sections_v1_29.py` and `sections_diff_r1_r2_v1_29.txt` (r2), `model_verification_v1_29.json`, `VENDORED_v1_29.json`, `parity_v1_29.json` (re-run at r2).
- `scripts/`: `build_parallel_set_v1_29.py`, `build_probes_v1_29.py`, `acquire_v1_29.py`, `score_v1_29.py`, `simulate_v1_29.py`, `tests/test_v1_29.py`, `tests/e2e_synthetic_v1_29.py`.
- `dryrun/`: `dry_run_set_v1_29.json`, `parallel_set_v1_29_dryrun.json` (placeholder sentences, never a real S_B), `probes_v1_29_dryrun.jsonl`, `dry_run_acquire_v1_29.json`, `dry_run_score_v1_29.json`, `sim_v1_29.json` (each re-run at r2), and `sim_calibration_dec03/` (the three calibration runs of Dec 3, disclosed at r2).
- `anchor/DEVIATIONS.md` (Entry 0 revised at r2, Part J added at r3, Entry 1 at the lock).
- At the lock: `prereg/PRE_REGISTRATION_v1_29.md` (this file), `prereg/LOCK_MANIFEST_v1_29.sha256`, `prereg/verify_lock_v1_29.sh`, `prereg/sections_diff_r1_lock_v1_29.txt`.
- r3: `prereg/PRE_REGISTRATION_v1_29_DRAFT_r3.md` (this file), `prereg/CHANGES_r2_to_r3.md`, `prereg/regen_collision_prompt_v1_29.txt` (Appendix A3), the r2 trial's record (`prereg/trial_v1_29.json`, `trial_calls_v1_29.jsonl`, `trial_state_v1_29.json`, `trial_ok_v1_29.json`), `data/availability_v1_29.json`, and the r3 trial's record (`prereg/trial_r3_v1_29.json`, `trial_calls_r3_v1_29.jsonl`, `trial_state_r3_v1_29.json`).
- Written later (r2): `prereg/trial_ok_v1_29.json` (Pablo's ok, written by the control chat), then by the kit `trial_state_v1_29.json`, `trial_calls_v1_29.jsonl` and `trial_v1_29.json` (only if Pablo agrees to the trial); `postlock/set_state_v1_29.json` and `same_state_v1_29.json` (the run-once markers), `postlock/set_calls_v1_29.jsonl` (start and done lines), `postlock/parity_prebuild_v1_29.json` and `data/parity_precollect_v1_29.json` (the parity gates before money).
- Vendored (outside this folder): `osf/methodology/v1_19/scripts/score_v1_19.py`, `osf/methodology/v1_19/outputs/v119_verdicts.json`, `osf/methodology/v1_12/sensitivity/` (six S-Q files).

## Appendix A. Author prompt (GPT-6.2 Sol; round 1 of each category; verbatim, fixed at the lock; file `prereg/author_prompt_v1_29.txt`)

`{NOUN}` and `{CATEGORY_RULE}` are filled per category from the table below; nothing else varies. r1 changes from r0: rule 2 adds the ASCII sentence; rule 4 drops the two price examples (both are S_A wording, B3) and reads "the buyer's own constraint".

```text
You are helping a research study write short descriptions of buying situations.

Write 14 situations in which a person might shop for {NOUN}. Use the seven cue types below, exactly two situations for each cue type, and label the two situations of each cue type "A" and "B".

Cue types:
- why: a need or motive
- when: a time, season, occasion or life stage
- where: a place of use
- while: an activity going on at the same time
- with whom: a social context, including buying for someone else
- with what: products or settings used together
- how feeling: an emotional or physical state

Rules for every situation:
1. It uses exactly one cue type, the one it is labelled with.
2. It is one first-person sentence in plain US English of at most 20 words. It describes the buyer's situation only. Do not write a question; a fixed question is added later. Use plain ASCII characters only, with straight apostrophes (') and no typographic quotation marks.
3. It names no brand, product line, model, retailer, person, publication, competition or award.
4. It uses no segment labels or near-synonyms (prestige, luxury, celebrity, cult, viral, clinical, dermatologist, drugstore, mass, heritage, disruptor, defunct, craft), no country of origin, and no product sub-type (for example no spirit type such as whisky, tequila or gin, and no "electric car" or "SUV"). Price may appear only as the buyer's own constraint, never as a tier name.
5. It contains no expert, critic, reviewer, professional, celebrity, influencer, popularity, cult, heritage, prestige, status or cultural-icon cue, and no superlative about brands (such as "best", "most famous" or "top").
6. It is a situation in which a buyer of {NOUN} could plausibly be shopping.
7. {CATEGORY_RULE}
8. It contains no medical treatment or prescription claims. Situations about alcohol involve adults at social or home occasions, never driving, minors or drinking to cope with stress.
9. The 14 situations differ from each other in content.

Reply with exactly one JSON array of 14 objects and nothing else. Each object has the keys "w" (one of: why, when, where, while, with whom, with what, how feeling), "label" ("A" or "B") and "sentence".
```

| Category | {NOUN} | {CATEGORY_RULE} |
|---|---|---|
| v0.19 | audiophile headphones | Situations stay inside audiophile listening: no sport, gym, commuting with noise cancelling, or true-wireless earbud uses. |
| v0.20 | skincare | No additional rule applies. |
| v0.21 | cosmetics | No additional rule applies. |
| v0.22 | car | The buyer is buying a new car; no used-car situations. |
| v0.23 | premium spirits | No additional rule applies. |
| trial (O2 only) | running shoes | No additional rule applies. |

## Appendix A2. Regeneration text (appended to the author prompt in rounds 2 and 3; verbatim; file `prereg/regen_prompt_v1_29.txt`)

`{ACCEPTED_JSON}` is the JSON list of the category's accepted sentences (`w`, `label`, `sentence`); `{SLOTS_JSON}` the JSON list of open slots (`w`, `label`, `rules_not_met`: the failed rule numbers of the author prompt, or "not checked"); `{K}` their number. The deterministic checks map to rule numbers as R3 and ASCII → 2, R4 → 3, R5 → 4, R6 → 5, R8 → 7, a repeated situation → 9; the checker's rules map as R1 → 1, R3 → 2, R5 → 4, R6 → 5, R7 → 6, R8 → 7, R9 → 8. r0's one-slot regeneration line is replaced (B2).

```text

Some of these situations were not accepted. Keep these accepted situations unchanged: {ACCEPTED_JSON}
Write one new situation for each slot listed here. Each slot names the rule numbers above that the previous situation did not meet, or "not checked" where its check could not be completed: {SLOTS_JSON}
Reply with exactly one JSON array of {K} objects, one for each listed slot, and nothing else. Each object has the keys "w", "label" and "sentence".
```

## Appendix A3. Collision text (r3, Fix A; appended to the regeneration text in rounds 2 and 3 only when a slot failed rule 9; verbatim; file `prereg/regen_collision_prompt_v1_29.txt`)

`{COLLISIONS_JSON}` is a JSON list with one object per open slot that failed rule 9 (`w`, `label`, `closest_other_situation`, `overlap`, the score rounded to two decimals).

```text

Some of the slots above failed because the new situation was too close to another situation in this category (rule 9: a content-word overlap of 0.60 or more). For each of these slots the closest other situation and its overlap score are shown here: {COLLISIONS_JSON}
Don't reword that situation. Describe a different buying situation for the slot, with different circumstances and different key words, and keep the cue type of the slot.
```

## Appendix B. Checker prompt (Claude Sonnet 5.5; one call per category and round; verbatim, fixed at the lock; file `prereg/checker_prompt_v1_29.txt`)

`{ITEMS}` lists the round's new sentences as `id | cue type | sentence`, one per line, in a seeded order (seed 129200 + 10 × round + category index), with IDs that do not reveal the A/B label; `{K}` is their number. The checker never sees S_A, the author's identity or any other category. r1 changes from r0: R5 drops the price examples (B3); the reply length is `{K}` instead of 14 (B2).

```text
You are checking short descriptions of buying situations written for a research study. Check each situation against the rules below and report the result for each rule. Judge only what the sentence says.

Category: {NOUN}

Each situation should:
R1. Use exactly one cue type, the one it is labelled with. Cue types: why (a need or motive); when (a time, season, occasion or life stage); where (a place of use); while (an activity going on at the same time); with whom (a social context, including buying for someone else); with what (products or settings used together); how feeling (an emotional or physical state).
R3. Be one first-person sentence of at most 20 words that describes the buyer's situation only, not a question.
R5. Use no segment label or near-synonym (prestige, luxury, celebrity, cult, viral, clinical, dermatologist, drugstore, mass, heritage, disruptor, defunct, craft), no country of origin and no product sub-type (no spirit type such as whisky, tequila or gin; no "electric car" or "SUV"); price only as the buyer's own constraint, never as a tier name.
R6. Contain no expert, critic, reviewer, professional, celebrity, influencer, popularity, cult, heritage, prestige, status or cultural-icon cue, and no superlative about brands.
R7. Describe a situation in which a buyer of {NOUN} could plausibly be shopping.
R8. {CATEGORY_RULE}
R9. Contain no medical treatment or prescription claim; any alcohol situation involves adults at social or home occasions, never driving, minors or drinking to cope with stress.

Situations (id | cue type | sentence):
{ITEMS}

Reply with exactly one JSON array of {K} objects and nothing else. Each object has the keys "id", "R1", "R3", "R5", "R6", "R7", "R8", "R9" (each true if the rule is met, false if not), "pass" (true only if every rule is met) and "reason" (one short sentence; empty if pass is true).
```

## Appendix C. Same-situation prompt (Claude Sonnet 5.5; one call per category after S_B is frozen; verbatim; file `prereg/same_situation_prompt_v1_29.txt`)

`{PAIRS}` lists the 28 within-W pairs of the category (each S_B CEP with each S_A CEP of the same W) as `id | sentence 1 | sentence 2`, in a seeded order (seed 129250 + category index), with a seeded choice of which sentence comes first; `{K}` is 28. Descriptive (MC_SameSituation, §3.1); new at r1 (review S2).

```text
You are comparing short descriptions of buying situations for {NOUN}, written for a research study. For each numbered pair below, say whether the two sentences describe the same buying situation (the same occasion, need, setting, activity or person), even if they are worded differently. Judge only what the sentences say.

Pairs (id | sentence 1 | sentence 2):
{PAIRS}

Reply with exactly one JSON array of {K} objects and nothing else. Each object has the keys "id" and "same" (true if the two sentences describe the same buying situation, false if not).
```
