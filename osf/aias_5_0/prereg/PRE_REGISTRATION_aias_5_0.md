# AIAS™ 5.0: the third part released, with the t6 wave: calibration of N → N+1 scores, dissociation, stability over three months, predictive and discriminant validity, and reporting rules: pre-registration (analysis plan)

AIAS™ Measurement Program, Third System™. Pre-registration **r0** (Mon 2026-11-30, US Central, branch `aias-5.0-prereg-r0` from `origin/rehearsal-aias-5.0` at `229ac2c`, which holds the AIAS 5.0 pre-build of `aias-5.0-draft` at `b1b024a` and the AIAS 4.0 lock). **DRAFT: no lock, tag, deposit or sending yet.** No release statistic exists: no 5.0 scorer has been written, no input of the third part exists, and no number below was computed for this text. Every number is copied from a locked or dated record named beside it; every date comes from a dated record or is marked *proposed* (a derivation already written in the pre-build, cited) or **TBD**.

**This pre-registration is conditional twice over.** Which part AIAS 5.0 adds depends on two gates that have not run: Grounding's completion rule GB (v1.22 §3.5, tag `v1.22-prereg-r1`, `d62c711`; Stage 1 expected about Sun 2026-12-06, Pablo, Thu 2026-11-26, 7:11 am) and Sentiment's redesign gate (v1.21 §8, tag `v1.21-prereg-r1`, `2b39fc5`; judge run from Mon 2026-12-07 06:00 UTC, v1.21 §13; gate date TBD). §1.4 fixes, before either exists, which case applies and what this text computes in each. In two of the five cases AIAS 5.0 adds no new part; in one this text never runs.

**Pre-registrant:** Pablo Ulpiano González Castro

## Open questions for Pablo (r0; each with the drafter's default; silence = default)

1. **When this text locks.** Default: as AIAS 4.0 did (Pablo, Thu 2026-11-26, 7:13 am, for 4.0), before t5's first call, Thu 2026-12-03 06:00 UTC (= Wed 12/2, midnight CT; v0.45 §4.6 at `f827d9d`), so every t5-based input and both gates are unseen at the lock; latest safe lock Wed 12/2 evening CT; deposit to OSF `ec6wh` (a 2026 lock). If that slips, MQ_PreT5 (§12.2) labels every t5-based row and the lock must still precede t6's first call (Fri 2027-02-12 06:00 UTC, t6 draft r1), so the t6 confirmation stays blind. Alternative: the pre-build's *proposed* lock about Tue 2027-01-05 on OSF Registries (`papers/aias_5_0/STILL_NEEDS_aias_5_0.md` row 13), with every t4/t5 row labelled "registered after t5 was scored".
2. **No third part (cases G4 and F4, §1.4).** Default: the release keeps the number AIAS 5.0, reports four scores, runs every validation analysis of this text (t6 confirmation, stability, predictive and discriminant validity) and says in its abstract that no third part passed (the pre-build's wording since `da10cfb`, branch `aias-5.0-abstract-fix`). Alternative: merge 4.0 and 5.0 (STILL_NEEDS D1).
3. **Neither Grounding nor Sentiment passes (case N3).** Default: this text never runs (MQ_Gate); Claude writes a one-page options memo and you decide.
4. **Adopting a combined score.** Default: a candidate that passes is reported and not adopted, as in AIAS 3.0 and 4.0 (§4.6): Coverage has no second wave (t6 draft r1 §6: "Coverage Paper B: nothing"), so no candidate that contains it can be confirmed on re-measured data. Alternative: adopt as provisional a candidate that also passes on t6 with Cov\* held at t4, labelled so.
5. **Sentiment in v0.43's Stage 2.** v0.43 §2.6 (locked, `8c96d9c`): "A component that failed its Paper A separability gate is not added." Sentiment Paper A's separability leg against Presence was FALSIFIED (v1.20, `d8efc4e`). Default: Sentiment is not added to Stage 2 by amendment; its predictive reading is printed as a labelled descriptive (§8.3). Alternative: read v1.21's PASS as the redesigned instrument's own gate and deposit Appendix A's Sentiment variant.
6. **TONE at t6.** No locked record registers a judge run on t6's answers (v1.21 §13 covers t5 and t4; t6 draft r1 §2.7: a component leg runs only "when a locked score exists at t4 and t6; otherwise NOT MEASURED"). Default: TONE is not measured at t6; the t6 confirmation holds TONE at its t5 value and says so. Alternative: a dated amendment registering a t6 judge run under the $100 rule, before t6's answers exist.
7. **A later Grounding gate (case F5).** Default: Grounding can be 5.0's part only through a route already written in a locked record and issued before 5.0's data lock: GB UNDETERMINED decided by t6 through a dated v1.22 amendment deposited before t6's answers exist (v1.22 §3.5), or, for GB MARGINAL, a decision under v1.13 §3 with its own pre-registration. GB FAIL never.
8. **Sentiment's binding pre-check** (v1.21 §8: "Before any calibration that combines Sentiment with another component, ρ_w(TONE, that component) is computed on the same units under the same bands; FALSIFIED there turns PASS into FAIL"). Default: run once, before any 5.0 statistic, under v1.21 §6's conventions (its floors: ≥ 4 units per category, ≥ 20 units, ≥ 3 categories), on the t4 week against Cov\* (the only Coverage wave) and on t5 against P, C\* and G\* where they exist (§5.0). Alternative: t4 week for every pair.
9. **Discriminant validity against Mental and Physical Availability (#63).** Default: its own pre-registration, written once you choose its outside measures (STILL_NEEDS D3, A3: `[OPEN]`); AIAS 5.0 reports its result only if it exists at 5.0's data lock, otherwise "registered, pending" or "not registered". Alternative: register it inside r1 of this text.
10. **Keepa sales rank.** Default: not in 5.0; a licensed month needs your separate go and its own dated v0.43 amendment (v0.43 §4.6; STILL_NEEDS D2). Alternative: 5.0 waits for it.
11. **Naming.** The pre-build calls 5.0 "the final validated release" (template, site file, STILL_NEEDS); the coordinator's programme note for this lane and v0.43 §2.4 ("a predictive-validity claim for Presence in validated AIAS 6.0 rests on it") have AIAS 6.0 after it. Default: this text says only "AIAS 5.0" and "AIAS 6.0 follows"; the pre-build's wording waits for your call.
12. **Reproduction tolerances and sensitivity floors.** Default: AIAS 4.0's R1 and R5 unchanged (§2.1). Alternative: none offered.

## 0. Status, scope and lineage

| Field | Value |
|---|---|
| PHASE_ID | AIAS 5.0 (release; the third part to pass its gate, plus the t6 wave) |
| PHASE_TYPE | Release synthesis of locked records plus pre-registered re-analyses: calibration of N → N+1 scores (§4), dissociation (§5), confirmation of both on t6 (§4.7, §5.6), the three-month stability reading (§7), the predictive-validity update (§8), the discriminant-validity reading (§9). **No collection, no model call, no spend of its own** (§13); t6 is collected under its own pre-registration. |
| Decisions of record | Pablo, Thu 2026-11-12, 6:57 am (roadmap `aias_roadmap_ssot.md`, "Release names", as quoted in AIAS 4.0 §0 at `fffb9f8`): "AIAS 3.0 = the next part that passes its gate (Coverage first in line), AIAS 4.0 = the second, AIAS 5.0 = the third and the final validated release". Pablo, Thu 2026-11-26, 6:54 am (STILL_NEEDS, header): 5.0 ships within about a week of the March results, about Fri 2027-03-19. Programme note given to this lane (coordinator, Mon 2026-11-30): 5.0 = the third component to pass its gate plus the t6 wave (provisional v0.47, Fri 2027-02-12), then 6.0; each release = N → N+1 calibration, dissociation study, predictive-validity update where listed, synthesis and report. |
| Status | r0, draft, with no lock. Conditional on the case table of §1.4. |
| Locks on | TBD (open question 1). Default path: r1 to the pre-registrant → 24 hours → content lock → `prereg/LOCK_MANIFEST_aias_5_0.sha256` → commit → tag `aias-5-0-prereg-r1` → push → `anchor/git_anchor_aias_5_0.json` → deposit (OSF `ec6wh/aias_5_0/` for a 2026 lock; OSF Registries with Zenodo for a lock from January 2027, CLAUDE.md "Deposit convention from January 2027"), SHA-256 verified; Appendix A deposited to v0.43 in the same session, conditional as it states. |
| Consumes | (by case, §1.4) AIAS 4.0's data lock (its released score set, class and calibration outcome; tag `aias-4-0-data-locked`, not yet made) or, in case F, the data lock of the Sentiment 4.0 release under its own pre-registration (not written); AIAS 3.0's data lock (tag `aias-3-0-data-locked`, not yet made); the third part's gate output (v1.21 outputs, or a later Grounding gate as §1.4 allows); v1.22 Stage 1 and Stage 2; v0.45 (t5) scored; the t6 study's scored outputs (number provisional v0.47; draft r1 at `5816333`, branch `t6-prereg-draft`); v0.43 Stage 2 verdicts and its amendments; the AIAS 6.0 Preview's outputs; #62 and #63 outputs if they exist at the data lock. Each is used as its own lock defines it. |
| Feeds forward | The AIAS 5.0 paper, Third System™ report, 2-page brief and website page (pre-build on `rehearsal-aias-5.0`: `papers/aias_5_0/`, `reports/aias5_release_report_content.py`; tokens in `tokens_aias5.py`, filled by `datalock_aias5.py` at the data lock); AIAS 6.0. |

### 0.1 Records read for this draft (file and commit)

| Record | Commit (tag) | Read |
|---|---|---|
| AIAS 4.0 release pre-registration, **locked** | `fffb9f8` (tag `aias-4-0-prereg-r1`, Sun 2026-11-29, 10:30 pm CT) | `osf/aias_4_0/prereg/PRE_REGISTRATION_aias_4_0.md` (whole; the structure of this text) |
| AIAS 4.0 release scorer, locked before any t5 data | `aaa7878` (tag `aias-4-0-scoring-locked`; branch `aias-4.0-scorer`) | tag message only |
| AIAS 3.0 release pre-registration, **locked** | `2545427` (tag `aias-3-0-prereg-r1`, Fri 2026-11-27, 10:40 am CT) | section list; `prereg/AMENDMENT_v0_43_coverage.md` (whole) |
| AIAS 3.0 release results and deviations | `776099b`; DEVIATIONS to `ff1d1c8` (`origin/aias-3.0-scorer`, Entries 1–5) | as quoted in AIAS 4.0 §0.2; commit subjects of Entries 3–5 |
| AIAS 5.0 pre-build | `b1b024a` (`aias-5.0-draft`, local only); rehearsal `c6c8ba6`, `1557af7`, `229ac2c` (`origin/rehearsal-aias-5.0`) | `STILL_NEEDS_aias_5_0.md`, the paper template, `tokens_aias5.py` (inputs I0–I7), `datalock_aias5.py`, `site/aias-5-0.json`, `rehearsal/RUNBOOK_aias_5.0.md` §1–§2 |
| t6 pre-registration, DRAFT r1 (not locked) | `5816333` (branch `t6-prereg-draft`); r0 `de5be87` | `osf/t6_draft/prereg/PRE_REGISTRATION_t6_r1.md` (header, §1, §2, §4.6, §5, §6, §11) |
| Sentiment redesign, **locked** | `2b39fc5` (tag `v1.21-prereg-r1`, Tue 2026-11-24) | header, §3.2–§3.3, §6, §8, §13 |
| Sentiment Paper A (v1.20, scored once) | `d8efc4e` | `osf/methodology/v1_20/outputs/v1_20_verdicts.json` (`VERDICTS`: H2 FALSIFIED) |
| Grounding Paper B, **locked** | `d62c711` (tag `v1.22-prereg-r1`) | §3.5 row UNDETERMINED, §3.6 #45 (Stage 2, seeds 122451 and 122452), stage table |
| v0.43 predictive validity, **locked** | `8c96d9c` (tag `v0.43-prereg-r1`) | §2.4–§2.6, §4.5, §4.6 |
| t5 (v0.45), **locked** | `f827d9d` (tag `v0.45-prereg-r1`) | as quoted in AIAS 4.0 and the t6 draft |
| Programme rules | working copy, read-only | `Try system book/CLAUDE.md` (pre-registration discipline, COI rule, AI-use statement, collection budget, no manual checks, S&P rules) |

**Lineage.** Foundational: *AI Availability* (SSRN 6659000); framework: MSI Working Paper Report No. 26-132. Presence: AIAS 1.0 (SSRN 6817841). Consistency: AIAS 2.0 (no composite). Coverage: v1.12 (gate PASS), v1.19, AIAS 3.0 (locked `2545427`). Ranking: reported within Presence (v1.16). Grounding: v1.13 Paper A (gate MARGINAL) and v1.22 Paper B (rule GB); AIAS 4.0 (locked `fffb9f8`, conditional on GB = PASS). Sentiment: v1.11 → v1.20 (separability from Presence FALSIFIED) → v1.21 (redesign, locked; "the last Sentiment redesign", v1.21 §8). Stability: t4 (v0.42), t5 (v0.45), t6 (draft). Predictive validity: v0.43. This release follows AIAS 4.0's locked structure (calibration, joint I-test, classes, fixed sentences) with one part added and the t6 wave read.

### 0.2 What is already known (and therefore not tested blind here)

- **AIAS 3.0** (results `776099b`, as AIAS 4.0 §0.2 quotes them): CANDIDATE COMPOSITE `ADD3 | Cov* | SHRINK`, not adopted; H3_Cov_Joint CONFIRMED (R_adj = 0.0, n = 47); class A with G3 not issued; Cov\* rated for 51 of 112 units. Its data lock does not exist yet.
- **AIAS 4.0** is locked and its scorer is locked (`aaa7878`); none of its statistics exists. Its complete-profile set U4 was counted read-only at 32 units in 5 categories (9 / 5 / 8 / 5 / 5; 4.0 §5.1). Its synthetic precision note: H4_G_Joint CONFIRMED with probability 0.766 at n = 32 with no true overlap (4.0 §5.2).
- **Grounding:** v1.13 gate MARGINAL; 42 of 112 units rated on G\*; H6_Sep_Coverage MARGINAL (ρ_w = −0.304, n = 33) (4.0 §0.2). GB not issued.
- **Sentiment:** v1.20 H2_Sep_Presence FALSIFIED; v1.21 locked; nothing of TONE computed. TONE is rated at a wave iff a unit has ≥ 6 answers contributing a comparison and lies in the largest connected component (v1.21 §3.3); it maps to 0–100 by 100·σ(θ_b) for publication (v1.21 §3.2).
- **Nothing of t5 or t6 exists.** t5's first call is not before Thu 2026-12-03 06:00 UTC (v0.45 §4.6).

**Not computed by anyone, to the drafter's knowledge:** any statistic with TONE beside Cov\* or G\*; any five-score statistic; any t6 statistic; the size of the five-score complete-profile set U5 (it needs TONE's rated flags, which do not exist).

## 1. Purpose and claims

### 1.1 What AIAS 5.0 will claim (each tied to the verdict that governs it)

- **C1 Profile.** For each of the 112 omnibus units, the released scores side by side (five, or four in cases G4 and F4), each with its rating rule. Governing: §3.
- **C2 The third part is a separate reading.** Separable pairwise (its own gate), adds information beyond the four released parts together (H5_Joint, §5.2), and its ungated pairs stated as measured (§5.3). Wording: §6. Cases G4 and F4 make no such claim.
- **C3 Combined score.** Whether any combination passes v1.9's constraints extended to N + 1 parts, on the discovery waves and again on t6 (§4). Default: a passing candidate is reported and left unadopted (§4.6).
- **C4 Stability over three months.** Read from the t6 study's verdicts and the component legs (§7), carried, not re-tested.
- **C5 Predictive validity.** v0.43 Stage 2's verdicts as issued, for Presence (primary) and each component added by amendment (§8); the result exists no earlier than Fri 2027-03-12.
- **C6 Discriminant validity.** Only if its own pre-registration exists and has a result at the data lock (§9).
- **C7 Continuity.** AIAS 3.0's and 4.0's classes, headlines and bridge sentences carried unchanged (W2, W11, W12).

### 1.2 What AIAS 5.0 will not claim

AIAS 5.0 makes no claim of stability beyond about three months; of Coverage over time (no second Coverage wave); of Sentiment validated by human labels (v1.21 LABEL: "provisional (AI-judged) until Paper B's human-label validation (on hold)"); of behavioural validity beyond the search-interest outcome of v0.43; of panel generality (N3; G\* search on, the others search off); of a model ranking; or of a Keepa result (open question 10).

### 1.3 Research questions

- **RQ1 (dissociation).** On N3 in the t4 week, among units rated on every released score, is the third part separable from the four released parts taken together?
- **RQ2 (ungated pairs).** Is the third part separable from each released part that its own gate did not test?
- **RQ3 (calibration).** Does any 0–100 combination of the N + 1 scores add information to P, keep each part separate and avoid windfall for one or two mentions, on the discovery waves and on t6?
- **RQ4 (confirmation on t6).** Do RQ1's and RQ3's answers hold when the parts re-measured at t6 are read at t6?
- **RQ5 (validity).** What do t6 stability, v0.43 Stage 2 and, if registered, #63 say about the released scores?

### 1.4 Which part AIAS 5.0 adds: the case table, fixed now

"Third to pass" depends on two gates. Grounding's GB is expected first (about Sun 12/6; Pablo, Thu 2026-11-26, 7:11 am); Sentiment's judge run starts no earlier than Mon 2026-12-07 06:00 UTC (v1.21 §13), so its gate follows. AIAS 4.0 §1.4 (locked) already fixes that if both pass, Grounding is AIAS 4.0 and Sentiment becomes the AIAS 5.0 candidate. The rule, fixed before either gate exists:

| Case | GB (v1.22) | v1.21 gate | AIAS 4.0 part | AIAS 5.0 adds | Scores | This text |
|---|---|---|---|---|---|---|
| **G5** | PASS | PASS, and the binding pre-check (§5.0) not FALSIFIED | Grounding (4.0 as locked) | **Sentiment (TONE)** | P, C\*, Cov\*, G\*, TONE | runs in full |
| **F5** | not PASS | PASS | Sentiment, under its own 4.0 release pre-registration (not written; Fri 2027-02-19 slot, 4.0 §1.4) | **Grounding**, only if a later Grounding gate allowed by a locked record (open question 7) returns PASS before 5.0's data lock | P, C\*, Cov\*, TONE, G\* | runs in full with X5 = Grounding |
| **G4** | PASS | FAIL, MARGINAL or UNDETERMINED, or the pre-check FALSIFIED | Grounding | none | P, C\*, Cov\*, G\* | runs without §4.1–§4.5's new-part rows and without §5.2–§5.4; runs the t6 confirmation of 4.0 (§4.7, §5.6) and §7–§9 |
| **F4** | not PASS | PASS | Sentiment | none (no later Grounding gate passes in time) | P, C\*, Cov\*, TONE | as G4, with 4.0 = Sentiment |
| **N3** | not PASS | not PASS | none | none | P, C\*, Cov\* | **never run** (MQ_Gate): options memo, Pablo decides (open question 3) |

Notation used below: **X4** = AIAS 4.0's part, **X5** = AIAS 5.0's part (cases G5 and F5 only), **S4** = the score set AIAS 4.0 releases ({P, C\*, Cov\*, X4\*} as 4.0's data lock defines it), **N** = |S4| = 4.

**Why the condition.** As for AIAS 4.0: a text locked before either gate exists cannot be fitted to the gate's result. With a case not listed above (for example, a 4.0 release that changes its own score set by addendum) the text runs on S4 as 4.0's data lock defines it, and the case is written into `anchor/DEVIATIONS.md` before any statistic.

**Sentiment's pre-check moves a case.** In case G5 or F5 with X4 or X5 = Sentiment, if v1.21 §8's binding pre-check (§5.0) is FALSIFIED against any released part, v1.21's PASS becomes FAIL by its own locked rule: G5 becomes G4. In cases F5 and F4 the Sentiment 4.0 release is governed by its own pre-registration; if it ends with no released Sentiment, this text runs only if a later Grounding gate (open question 7) makes Grounding the second part, with case G4's rules, and otherwise not at all.

## 2. Units, panel, waves and conventions

- **Units.** The 112 brand units of the five omnibus registries (v0.19 16; v0.20–v0.23 24 each), unchanged; keys as AIAS 4.0 §2 (through v1.13's `coder_key` for Grounding). No brand added, removed or renamed.
- **Panel.** N3 = Claude Fable 5.2, GPT-6 Astra, Gemini 4 Argon, as in t4, t5 and t6. t6's extra arms (GPT-6.2 Astra and Claude Opus 5.5, block 4x of the t6 draft) never enter a release statistic; their t6 descriptives are quoted from the t6 study if it reports them.
- **Waves.** t4 (v0.42, the "t4 week" of AIAS 3.0 §2 and 4.0 §2), t5 (v0.45, from Thu 2026-12-03 06:00 UTC) and t6 (number provisional v0.47; window from Fri 2027-02-12 06:00 UTC, at most 72 hours, hard end 2027-02-15 05:59:59 UTC, t6 draft r1 header; target 2027-02-12, v0.42 §6). **Primary wave of every release test: the t4 week** (as 3.0 and 4.0; Cov\* exists only there). t5 serves the calibration's selection (§4.5); t6 serves the confirmation rows (§4.7, §5.6) and the stability reading (§7).
- **Conditions.** P, C\*, Cov\* and TONE search off (S0); G\* search on (S1), as 4.0 §2.
- **ρ_w, floors, permutation, bootstrap, bands.** As AIAS 3.0 §2 and 4.0 §2, locked: v1.12's pooled within-category Spearman on ranks centred on each category's mean rank (function imported unchanged); a category enters with ≥ 5 units; UNDETERMINED below 30 units pooled or 3 categories; 10,000 permutations within category; 10,000 bootstrap resamples, 95% percentile interval, report only; |ρ_w| ≤ 0.30 CONFIRMED, ≥ 0.50 FALSIFIED, MARGINAL between. The one exception is Sentiment's pre-check (§5.0), which runs under v1.21 §6's own conventions (open question 8).
- **Seeds (proposed; collision check at r1).** 505001 (H5_Joint), 505002–505005 (the four U5 pairwise rows, in §5.3's order), 505010 (calibration bootstrap), 505011 (calibration selection bootstrap, t5), 505012 (calibration confirmation, t6), 505020 (dissociation bootstrap), 505021 (H5_Joint_t6), 505022 (H5_X4_Joint_t6, cases G4/F4), 505030–505041 (sensitivities, in §11.1's order), 505050 (synthetic precision note, §5.2), 505060 (Sentiment pre-check bootstrap, report only), 430053 (Appendix A, Sentiment variant: the seed AIAS 4.0's unlocked `papers/aias_4_0/SENTIMENT_SWITCH_NOTES.md` item 6 already gives `H_Pred_Sentiment_Confirm`, and that the 4.0 scorer's DEVIATIONS reserves beside 430052; at most one Sentiment amendment is ever in force), 430054 (Appendix A, Grounding variant). AIAS 3.0 used 330001–330036 and 430051, AIAS 4.0 404001–404040 and 430052, v1.22 122001–122494, t6 draft 470041–470047. **Checked Mon 2026-11-30:** `git grep -I -w` over all 381 local and origin refs finds 505000–505099 only as a data value in a test fixture of `arma-seo-prereg` (`pos_51_60`: 505097), never as a seed; 430053 only as above; 430054 nowhere.
- **Orientation.** Higher G\* = answers rest more on the brand's own domain; higher TONE = described more warmly than the brands it is named with (v1.21 §3.2). Signs reported; verdicts use |ρ_w| and R_adj.

### 2.1 Rules carried from AIAS 4.0's lock (R1–R5), unchanged

- **R1 Reproduction tolerances (REPRO_RULE_5 = 4.0's REPRO_RULE_4).** Exact: unit keys, rated flags, unit sets, n per set and per category, labels, coded cells and registries, presence of every leaf, row and column. Per-unit scores and counts within 10⁻⁹. Re-computed statistics within 0.01, strict. Every value beyond 10⁻⁹ and within 0.01 is listed with its path and both values; anything beyond refuses and nothing is written. Inputs read and not recomputed (3.0's and 4.0's outputs) equal their files byte for byte (SHA-256).
- **R2 Bootstrap intervals and non-finite draws.** A step-up only on a split-half reliability; each interval records `n_draws` and `dropped_nonfinite`; the percentile interval only with at least 9,500 finite draws of 10,000, else `ci95` = null, "not computable (k of 10,000 draws non-finite)"; an R_adj interval also reports its share of draws at 0; intervals never enter a verdict.
- **R3 Output fields name the candidate they describe.** No field named `best`; `composite.selected` and `composite.min_abs_rho_A_P` as 4.0 §2.1 R3; the scorer refuses to write a sentence that names a candidate other than `composite.selected.candidate`.
- **R4 Concurrent jobs (MQ_Concurrent).** Before each run the scorer reads the process list and refuses to start while any `acquire_v*.py`, a paid judge run, a v1.22 stage or another release scorer is running; it writes the patterns, matches and time to `outputs/`. Known windows: t6 Fri 2027-02-12 06:00 UTC to 2027-02-15 05:59:59 UTC (draft); v0.43 Stage 2 pulls from Wed 2027-03-10.
- **R5 Floors in sensitivities.** The primary's floors; below a floor the statistic is still computed and printed (R_adj whenever n − c − (N) ≥ 1), labelled "below the floor, descriptive", verdict UNDETERMINED; label changes list "UNDETERMINED by the floor" apart from a change of band.

## 3. The scores (read, not recomputed, except as parity checks)

| Score | Definition (locked) | Read from |
|---|---|---|
| **S4** (AIAS 4.0's released set) | as AIAS 4.0 releases it: P, C\*, Cov\* (AIAS 3.0's released set) and X4\*; in case G = 4.0 §3 (G\*_t4, v1.13 §2.4, rated iff g_b ≥ 6 and an own domain D_b) | 4.0's profile file at tag `aias-4-0-data-locked` (case G) or the Sentiment 4.0's data lock (case F); SHA-256 logged |
| **TONE** (X4 in case F, X5 in case G5) | v1.21 §3.2: θ_b from `score_v1_16.fit_bt(W, prior=1.0)`; reported 0–100 as 100·σ(θ_b); rated iff ≥ 6 answers contributing a comparison and in the largest connected component (v1.21 §3.3); TONE_t4 and TONE_t5 from v1.21's outputs (J1 judge) | `osf/methodology/v1_21/outputs/` at v1.21's scored commit (TBD) |
| **G\*** (X5 in case F5) | G\*_t4 as 4.0 §3; G\*_t5 from v1.22 Stage 1; G\*_t6 from v1.22 Stage 2 (HB45 inputs) | v1.13 `v1_13_verdicts.json` at `07d0e6c`; v1.22 Stage 1 and 2 outputs (TBD) |
| **t6 values** | P and C\* at t6 by the t6 study's scorer (imports `score_v0_45.py` unchanged; t6 draft r1 §5.2); G\*_t6 as above; TONE_t6 not measured (open question 6); Cov\* not re-measured | t6 study outputs at its scored commit (TBD) |

**Parity (MQ_Parity).** Before any release statistic: S4 equals the 4.0 data lock's profile file (SHA-256) and, under R1, AIAS 3.0's profile and v1.13's `units[]`; X5's values at t4 and t5 recomputed with its own imported functions equal its gate's outputs under R1; t6's P and C\* recomputed from t6's coded tables equal the t6 study's values under R1. Anything beyond halts and is logged first.

**Coding.** The locked coding stays primary for every score at every wave; the straight-quote rule S-Q is a pre-specified sensitivity with all waves mapped together (as 4.0 §3 and §10.2; t6 draft r1 §5.1 runs S-Q on t6).

## 4. Calibration of N + 1 scores (the N → N+1 step)

### 4.1 Status

A declared calibration and no hypothesis test (as v1.9 Stage 1, AIAS 3.0 §4.1 and 4.0 §4.1). Run once (`score_aias_5_0.py --calibration`) after the lock, after 4.0's data lock and after X5's gate. Cases G4 and F4 skip §4.2–§4.5 and run only §4.7 on 4.0's own grid.

### 4.2 X5's scale and rating rule (CAL_RULE)

X5 keeps its locked definition, scale and floor; the floor is not re-selected. TONE: 0–100 by 100·σ(θ_b), floor ≥ 6 comparison answers and the main component (v1.21 §3.2–§3.3). G\*: 0–100, floor g_b ≥ 6 with D_b (v1.13 §2.4). `selected.share_rated_112` = rated / 112 (TBD).

### 4.3 Candidates (eight; all computed, none dropped)

- **Low-count rule for X5:** FLOOR (X5 as rated) or SHRINK. For G\*: 4.0 §4.3's SHRINK (w = g_b / (g_b + 6) toward the category's own-site share). For TONE: the Bradley–Terry fit already pulls each brand toward the reference by its λ = 1 virtual comparison (v1.21 §3.2), so SHRINK = TONE for every unit with at least one comparison in the main component, unrated units included, on the same 0–100 map.
- **Members of S4:** as released (AIAS 4.0's set), or the variants of 4.0's selected candidate if 4.0 reports a CANDIDATE COMPOSITE (its Coverage and X4 members, as `composite.selected.candidate` names them); under 4.0 NO COMPOSITE, the SHRINK variants of Cov\* (3.0 §4.3) and of X4 (4.0 §4.3 or the Sentiment 4.0's own).
- **Composite form:** ADD5 (mean of the rated scores among the five; P always present) or MOD5 (P · Π over the others of (0.5 + 0.5 · X/100), factor 0.5 for a part not rated).

### 4.4 Constraints (every candidate must pass all three)

- **K1_5 (separation).** |ρ_w(X5_cand, Y)| ≤ 0.50 for every Y in S4 on its pairwise-complete set; 4.0's K1_4 for S4's members as 4.0 defines it.
- **K2_5 (adds information).** |ρ_w(A, P)| ≤ 0.95 over all 112 units.
- **K3_5 (no windfall).** mean A over units with 1–2 N3 S0 recall mentions minus mean A over units with none ≤ [the same difference in P] + 5 points.

### 4.5 Selection on the discovery waves (CAL_COMPOSITE_SENTENCE, CAL_RHO_AP)

**Default: partial retest reliability, t4 → t5** (as 4.0 §4.5). For each candidate, A_t5† uses P, C\*, G\* and TONE at t5 where they exist and holds Cov\* at t4; the criterion is ρ_w(A_t4, A_t5†) over the 112 units (bootstrap seed 505011, report only). Because Cov\* is held, the criterion overstates reliability for candidates that weight Coverage more; stated beside the table. Ties: within 0.01 of the best (inclusive); the simpler wins in this order: FLOOR over SHRINK (X5), released S4 members over variants, ADD5 over MOD5. A non-finite criterion cannot be selected.

- No candidate passes → **NO COMPOSITE**; N + 1 scores side by side; the smallest |ρ_w(A, P)| printed with its candidate (R3).
- One or more pass → **CANDIDATE COMPOSITE**, reported with its table, `composite.selected` (R3), and **not adopted** (§4.6).

The 8-row table goes to `osf/aias_5_0/outputs/aias_5_0_calibration.json` and into the paper whatever the outcome.

### 4.6 Why a passing candidate is not adopted (default; open question 4)

Coverage has no second wave at t5 or t6, so no candidate that contains it can be confirmed on re-measured data; v1.9 adopted nothing without a blind confirmation wave. A passing candidate is published as a candidate, named, "not adopted until a wave that re-measures every part confirms it". AIAS 3.0 and 4.0 apply the same default.

### 4.7 Confirmation on t6 (SECONDARY; class-bearing only as §6.2 states)

After the t6 study is scored: for every candidate of §4.3 (cases G5, F5) or of 4.0's own calibration file (cases G4, F4), A_t6† is computed with P, C\* and G\* at t6, TONE held at t5 (open question 6) and Cov\* held at t4. Reported per candidate: K1–K3 recomputed on the t6 values where defined, and the three-month criterion ρ_w(A_t4, A_t6†) (seed 505012). **CAL_T6 rule:** CONFIRMED if the discovery outcome (NO COMPOSITE, or the selected candidate passing K1–K3) is the same on t6; NOT REPLICATED otherwise; UNDETERMINED if fewer than two N3 models are retained in S0 at t6 (t6 draft r1 §2.2's floor). Every row carries "parts held: Cov\* at t4[, TONE at t5]".

## 5. The scores on the same brands (dissociation)

### 5.0 Sentiment's binding pre-check (cases with Sentiment; run first)

v1.21 §8 (locked) requires, before any calibration that combines Sentiment with another component, ρ_w(TONE, each component) on the same units under the same bands, with FALSIFIED turning PASS into FAIL. This release runs it once, before §4 and §5, as `--precheck` → `outputs/aias_5_0_sentiment_precheck.json`: TONE_t4 against Cov\* (t4 week), and TONE_t5 against P_S0,t5, C\*_S0,t5 and (case G) G\*_t5, under v1.21 §6's conventions (open question 8); bootstrap seed 505060, report only. If a Sentiment 4.0 release has already run this check under its own pre-registration on the same pairs, its output is read and the run covers only the pairs it did not. Any FALSIFIED row: the case moves as §1.4 states, written into `anchor/DEVIATIONS.md` before anything else; nothing below is computed with Sentiment.

### 5.1 Unit sets

- **U5 (complete-profile set, cases G5 and F5):** units with P defined and C\*, Cov\*, G\* and TONE rated, in the t4 week. **Bound (locked records):** U5 ⊆ U4 (32 units in 5 categories, 9 / 5 / 8 / 5 / 5, AIAS 4.0 §5.1, counted read-only). Three categories hold exactly 5 units of U4; any one of their units not rated on TONE removes the category from every U5 statistic. **U5 may therefore fall below the floor (30 units, 3 categories), and H5_Joint is then UNDETERMINED by construction (class U).** U5 cannot be counted at r0 (TONE's rated flags do not exist); it is counted read-only when v1.21's outputs exist, before any statistic, and a count other than the one recorded then is logged in DEVIATIONS.
- **Pairwise sets:** each pair's complete set.

### 5.2 H5_Joint: PRIMARY (the release's own test; cases G5 and F5)

**Statement.** X5 adds information beyond the four released parts taken together.

**Statistic (the Preview's I-test form, with j = 4).** On U5: within each category with ≥ 5 units in U5, ranks of X5 and of the four S4 scores recomputed within U5 and centred on the category's mean rank; c = categories entering, n = units entering. X5's centred ranks regressed by least squares on the four others (no intercept). R² = 1 − SSR/SST; **R²_adj = 1 − (1 − R²) · (n − c) / (n − c − 4)**; **R_adj = √max(0, R²_adj)**. One-sided permutation p on R² (X5 permuted within category; 10,000 draws; seed 505001), reported.

**Verdict.** CONFIRMED iff R_adj ≤ 0.30; FALSIFIED iff R_adj ≥ 0.50; MARGINAL otherwise; UNDETERMINED below the floor. (`joint.statistic`, `joint.n` = DIS_JOINT, DIS_N.)

**Precision (synthetic only; to be run at r1).** `prereg/precision_aias_5_0.py`, AIAS 4.0's generator with j = 4, seed 505050, 4,000 replications per cell, category sizes of U4's counted shape and of declared smaller shapes; no program data beyond category sizes. Printed beside the test.

### 5.3 Pairwise rows on U5 (SECONDARY)

In this order (seeds 505002–505005): X5 against Cov\*, X5 against X4, X5 against P, X5 against C\*. **Class-bearing (G3):** the rows X5's own gate did not test (TONE: Cov\* and G\*; G\* in case F5: Cov\*, whose only locked reading is v1.13 H6 MARGINAL, and TONE). **Never set the class alone:** the rows X5's gate governs (TONE: v1.21 H2_t5 and H3_t5 against P and C\*; G\*: GB's HB1 and HB4 against P and C\*).

### 5.4 The Preview's rows for X5 (G4; read as issued)

If the AIAS 6.0 Preview's outputs exist at the data lock, the rows that involve X5 (its I-test if the Preview counts X5 in K, else its `descriptive_marginal_pairs`) are read and printed beside §5.2–§5.3, labelled as the Preview labels them, and enter the class only by §6.2's rule. If they do not exist, they are added by dated addendum before the paper lock.

### 5.5 Earlier releases' classes (G5)

AIAS 5.0 carries AIAS 3.0's and 4.0's classes and headlines as published (W11, W12). If AIAS 4.0 is class C (drafting paused), 5.0's data lock waits for the pre-registrant's decision on 4.0; nothing in §4–§5 is computed with a score 4.0 did not release.

### 5.6 Confirmation on t6 (SECONDARY in cases G5 and F5; H5_X4_Joint_t6 is PRIMARY in cases G4 and F4)

- **H5_Joint_t6 (cases G5, F5):** §5.2's statistic on U5 with P, C\*, G\* at t6, TONE at t5 and Cov\* at t4 (seed 505021). Units: U5 restricted to units still rated at the waves read.
- **H5_X4_Joint_t6 (cases G4, F4; the four-score release's primary confirmatory test):** 4.0's joint test (H4_G_Joint, or the Sentiment 4.0's) with P, C\* and G\* at t6, TONE at t5 and Cov\* at t4 (seed 505022), bands of §2.
- Same bands, floors and labels as §5.2; every row carries "parts held".

## 6. Outcome-contingent wording (locked before the release's analyses)

### 6.1 Governing verdicts

- **G1 X5's gate** (v1.21 GATE = PASS with the pre-check standing, or the later Grounding gate of §1.4), read at run time by MQ_Gate and written to the outputs; governs X5's gated pairs. Every Grounding sentence carries 4.0's W10; every Sentiment sentence carries W13.
- **G2 H5_Joint** (§5.2). **G3** the class-bearing pairs (§5.3). **G4** the Preview's X5 rows (§5.4). **G5** AIAS 3.0's and 4.0's classes (§5.5).
- **G6 the t6 confirmation:** H5_Joint_t6 (cases G5, F5) or H5_X4_Joint_t6 (cases G4, F4), and CAL_T6.
- **G7 the three-month stability of Presence:** the t6 study's `H_Stab3m_Presence` as issued (§7).
- **G8 the calibration outcome** (§4.5): sets W1 and leaves the class alone.

### 6.2 Classes (CLASS, HEADLINE, REPORT_HEADLINE)

Computed mechanically at the data lock, top to bottom. Square brackets are filled from the outputs; "[parts]" lists the released parts in the programme's order (Presence, Consistency, Coverage, Grounding, Sentiment, as released).

**Cases G5 and F5 (five scores):**

| Class | Condition | HEADLINE (paper) | REPORT_HEADLINE (report) | What changes |
|---|---|---|---|---|
| **C** | G2 FALSIFIED, or a G3 row FALSIFIED, or a G4 row at \|ρ\| ≥ 0.50 against an S4 part, or G6 FALSIFIED | none: **drafting pauses** | none | Claude writes a one-page options memo (for example: release X5 with the overlap stated, release four scores, or return X5 to redesign); Pablo decides |
| **U** | G2 UNDETERMINED | "On the newest models, AI Availability is measured on five components; [X5] is separable from Presence and Consistency by its own gate, and whether it adds to the four released components together could not be determined: [cause]." | "[X5] adds a fifth reading of a brand; how far it overlaps the other four together isn't known yet." | Claim C2 rests on G1 alone, stated so |
| **B** | G2 MARGINAL, or a G3 row MARGINAL or UNDETERMINED, or G6 MARGINAL or NOT REPLICATED, or G7 PARTIAL (and not C or U) | "On the newest models, AI Availability is measured on five components; [X5] is separable from Presence and Consistency by its own gate and only partly separable from [the part (ρ = …) / the four together (R_adj = …)], and [the stability or confirmation reading that set B] is stated beside it." | "[X5] adds a fifth reading of a brand, with some overlap with the other four." | the overlap or the weaker reading in the abstract; C2 carries "partly" |
| **A** | G2 CONFIRMED, every G3 row CONFIRMED, G6 CONFIRMED and G7 CONFIRMED (and not C) | "On the newest models, AI Availability is measured on five separable components, [parts], reported side by side; Presence kept its brand order over three months on the same models." | "Five readings of a brand from AI answers, each separate from the others, and the main one held over three months." | full claim set |

**Cases G4 and F4 (no third part; four scores):**

| Class | Condition | HEADLINE (paper) | REPORT_HEADLINE (report) |
|---|---|---|---|
| **C4** | G6 (H5_X4_Joint_t6) FALSIFIED | none: **drafting pauses**; options memo | none |
| **U4** | G6 UNDETERMINED | "No third component passed its gate before this release, so AI Availability stays measured on four components, [parts]; whether [X4] still adds to the other three at three months could not be determined: [cause]." | "No new reading this time; the four readings carry on, and one check at three months couldn't be run: [cause]." |
| **B4** | G6 MARGINAL, or CAL_T6 NOT REPLICATED, or G7 PARTIAL (and not C4 or U4) | "No third component passed its gate before this release, so AI Availability stays measured on four components, [parts]; at three months [the reading that set B4] is weaker than at release, and the paper says where." | "No new reading this time; the four readings carry on, with [the weaker reading] stated." |
| **A4** | G6 CONFIRMED, CAL_T6 CONFIRMED and G7 CONFIRMED | "No third component passed its gate before this release, so AI Availability stays measured on four components, [parts]; they kept their separation and Presence its brand order over three months on the same models." | "No new reading this time; the four readings held over three months." |

G7 FALSIFIED in any case: the class is at best B (B4), and the stability sentence W6 states it in the abstract. G7 UNDETERMINED: the class is not lowered, and W6 says why. Predictive and discriminant results never set the class (W4, W14); they are reported with the prominence of their own verdicts.

### 6.3 Rules in every class

- **W1 Composite sentence.** NO COMPOSITE: "No combination of the [N + 1] scores both adds information to Presence and keeps each part separate, so AIAS 5.0 reports [N + 1] scores side by side." CANDIDATE COMPOSITE: "One combined score ([candidate]) passed the calibration's constraints on [the discovery waves / the discovery waves and on t6]; it's reported as a candidate and isn't adopted until a wave that re-measures every part confirms it." The |ρ_w(A, P)| printed against 0.95 and AIAS 2.0's 0.969 is the selected candidate's (CANDIDATE COMPOSITE) or the smallest of the eight (NO COMPOSITE), each with its candidate named; AIAS 3.0's and 4.0's own W1 sentences printed beside it verbatim.
- **W2 Bridge sentence.** AIAS 3.0's W2, verbatim as 3.0 publishes it.
- **W4 Predictive validity (PRED_SENTENCE).** v0.43 Stage 2's verdicts as issued, Presence first (§8); if Stage 2 has no result at the data lock: "[the tests] are registered in the programme's prospective study (v0.43); the result is due no earlier than 12 March 2027 and is reported by dated addendum before the paper lock, or in AIAS 6.0."
- **W5 Coding sensitivity (APOS_SENTENCE).** From §11.2, as 3.0 W5.
- **W6 Stability (T6 sentences).** The t6 study's verdicts as issued, Presence first, with the component legs and "parts not re-measured: Coverage[, Sentiment]".
- **W7 Status words.** X5 is a "released component"; never "validated" alone. Sentiment stays "provisional (AI-judged)" (v1.21 LABEL).
- **W8** No unregistered statistic in a confirmatory sentence. **W9** Sensitivities and descriptives never change the class.
- **W10** 4.0's conditional label on every Grounding separability sentence, verbatim.
- **W11, W12** AIAS 3.0's and 4.0's headlines, verbatim, with their classes.
- **W13 Sentiment label.** Every Sentiment separability sentence carries "Sentiment's first instrument wasn't separable from Presence; this redesigned measure, co-mention tone, passed its own gate on a later wave of answers by rules fixed in advance, and its scores are AI-judged" (v1.20, v1.21 §8 and LABEL).
- **W14 Discriminant validity.** Its pre-registration's verdict and wording if it exists at the data lock; otherwise "not yet tested" with its status.

## 7. Stability over three months (read, not re-tested)

Read from the t6 study's verdict file as issued (draft r1 names, to be checked against its lock): `H_Stab3m_Presence` (PRIMARY there: CONFIRMED if ρ ≥ 0.70 and p < 0.05; FALSIFIED if ρ < 0.50), `H_Stab3m_Consistency`, `H_Stab3m_Drift`, `H_Stab3m_Search_Presence`, `H_Series_Presence`, and the component legs of its §2.7 (Grounding, Coverage, Sentiment "when a locked score exists at t4 and t6; otherwise NOT MEASURED"). v1.22 Stage 2 (HB45_t5t6, HB45_t4t6) is read for Grounding. Nothing here is recomputed except as parity (MQ_Parity). If the t6 study is not locked, collected or scored by the data lock, §7 reports "not run" with its cause, G6 and G7 are UNDETERMINED, and the release waits only as open question 1's dates allow (§12.5).

## 8. Predictive validity: the update

### 8.1 What is read

v0.43 Stage 2 verdicts (locked `8c96d9c`): `H_Pred_Presence_Confirm` (PRIMARY), `H_Pred_Presence_Confirm_SA`, `H_Pred_Presence_NewPanel`, `H_Pred_Consistency_Confirm`; `H_Pred_Coverage_Confirm` (3.0's amendment, seed 430051); `H_Pred_Grounding_Confirm` (4.0's Appendix A, seed 430052, in force only if GB = PASS). Outcome pulls: three, at least 24 hours apart, the first no earlier than Wed 2027-03-10 (v0.43 §4.5); the result exists no earlier than Fri 2027-03-12.

### 8.2 The X5 leg (Appendix A)

Case F5: Grounding enters Stage 2 only through Appendix A's Grounding variant (4.0's amendment is void if GB ≠ PASS), deposited before the first Stage 2 pull and in force only if the later Grounding gate of §1.4 returns PASS before that pull. Case G5: open question 5 (default: Sentiment not added; §8.3).

### 8.3 Sentiment, if not added (default)

TONE_t4's partial correlation with the Stage 2 outcome, v0.43 §2.1's statistic with Z = {L, P_new}, is printed as a descriptive labelled "not registered in v0.43 (§2.6: Sentiment's Paper A gate failed)", with no verdict and no class role.

### 8.4 Monthly snapshots (#62) and sales rank

#62 (predictive validity on v0.43's monthly snapshots, Tue 2026-12-01 to Sat 2027-05-01) needs its own pre-registration (STILL_NEEDS row 21: "pre-register by ~Fri 12/18 (*proposed*)"); its result is read if it exists at the data lock. Sales rank: not registered (v0.43 §4.6; open question 10).

## 9. Discriminant validity (#63)

No test is registered here (open question 9). Inputs that would stand for Mental and Physical Availability are `[OPEN]` (STILL_NEEDS A3: candidates in the record are v0.26 Amazon sales rank and v0.28 BRAND norms, on earlier panels and categories). The release reads #63's verdicts only if a separate pre-registration locked them before its inputs were read.

## 10. Scope and exclusions

Data: the 112 units on N3 (t4 week primary; t5 for the selection; t6 for confirmation and stability), the third part's gate outputs, the Preview's X5 rows, v0.43 Stage 2. Left out: v0.40's arms, the continuity and four-model panels except as 3.0 and 4.0 use them, t6's extra arms (descriptive only), Ranking scores, G\*_pool (except sensitivity SG). Units: none excluded; NOT RATED is never imputed; the five defunct automotive brands have no D_b and are never rated on G\*. COI-flagged units stay in, with sensitivities SA and S-COI. No step of this text is a manual check by anyone (CLAUDE.md, Nov 21): every check is automated against locked inputs.

## 11. Sensitivities, the coding sensitivity S-Q, and descriptives

### 11.1 Sensitivities (reported beside every verdict; never change one; every label change listed)

SA without Denon; S-COI without the six COI-flagged units; SB uncentred ranks; SC leave one category out (UNDETERMINED by construction wherever U5 has a category at exactly 5 units, R5); SG G\*_pool (v1.22 C7) in place of G\*_t4; SH without Gemini 4 Argon's answers in G\*; SI G\* floors 3 and 10; SJ Cov\*_mid in place of Cov\*; SK without the three house or portal-domain units (v1.22 S-House); ST1 TONE with λ = 0.1 and λ = 10 (v1.21 S_prior); ST2 TONE floors 3 and 10 (v1.21 S_floor); SW the t6 rows with the same model IDs only where t6 serves them (MC_Served of the t6 study). Seeds 505030–505041 in this order. A sensitivity that names a part not in the case's score set is not run and is listed as "not applicable".

### 11.2 S-Q (the typographic apostrophe)

As AIAS 3.0 §10.2 and 4.0 §10.2 (locked coding primary; S-Q a pre-specified sensitivity; all waves mapped together; never changes a verdict or the class). Inputs: S4 under S-Q from 3.0's and 4.0's S-Q runs; X5 under S-Q from its own study's S-Q output if it exists (TBD for v1.21); t6 under S-Q from the t6 study (draft r1 §5.1). Before anything is written, each S-Q reproduction first reproduces its primary under R1 (MQ_SQ5). U5 under S-Q is recounted and reported.

### 11.3 Descriptives (no verdicts)

D1 per-unit profile with rated flags. D2 rated counts per category and the share of U5 among the 112. D3 each re-measured part t4 → t5 → t6 (carried from its own study). D4 joint distribution on U5. D5 the calibration tables (discovery and t6). D6 t6's extra-arm continuity rows, quoted from the t6 study.

## 12. Order of operations, checks and dates

### 12.1 Before any release statistic

1. Lock and anchor (§0; open question 1), Appendix A deposited in the same session. 2. GB issued and v1.21's gate issued; the case of §1.4 written into the outputs by MQ_Gate. 3. AIAS 4.0's data lock exists (or the Sentiment 4.0's, case F). 4. `score_aias_5_0.py` written to the locked text (fork of `score_aias_4_0.py` at `aaa7878`, as the rehearsal runbook proposes) and tested on synthetic data only, then locked by tag `aias-5-0-scoring-locked` before any input it reads exists, if the lock date allows; otherwise before its first real run.

### 12.2 Checks (each halts unless stated)

MQ_Lock (tag, anchor, manifest unchanged); MQ_Blind (the tag's date precedes every output under `osf/aias_5_0/outputs/`; else exploratory label, DEVIATIONS entry, Pablo told); **MQ_PreT5** (does not halt): the tag's time against t5's first recorded call, v0.45's scored commit, v1.22 Stage 1 and v1.21's scored commit; a tag after t5's first call labels every t5-based row "registered after t5's collection began, before any t5 score existed", and a tag after any of those commits labels it "registered after t5 was scored" (open question 1); **MQ_PreT6** (halts the t6 rows only): the tag precedes t6's first recorded call, else the t6 rows of §4.7 and §5.6 are exploratory and G6 is UNDETERMINED; **MQ_Gate** (the case of §1.4 from GB, v1.21 GATE and the pre-check; case N3 refuses now and on any later attempt, and a dated not-run note goes to `anchor/DEVIATIONS.md` within one day of the second gate's issue); **MQ_Concurrent** (R4); MQ_Inputs (every input read with `git show` at its commit, blob and SHA-256 logged); MQ_Join (112 keys 1:1 across every table); MQ_Parity (§3); MQ_SQ5 (§11.2; S-Q refuses, the primary runs).

### 12.3 Runs (each once; each refuses to overwrite)

`--precheck` (cases with Sentiment) → `outputs/aias_5_0_sentiment_precheck.json`; `--calibration` → `outputs/aias_5_0_calibration.json`; `--dissociation` → `outputs/aias_5_0_dissociation.json`; `--confirm-t6` (after the t6 study is scored) → `outputs/aias_5_0_t6_confirmation.json`; `--read` (t6 stability, v0.43 Stage 2, #62, #63, the Preview's rows, as issued) → `outputs/aias_5_0_read.json`. One release run at a time.

### 12.4 Data lock and addenda

Tag `aias-5-0-data-locked` after every run of §12.3 that can run, and after v0.43 Stage 2's verdicts exist or the date of §12.5 passes without them: the class (§6.2) computed mechanically and written before any chart or text. A result that arrives later (Stage 2, #62, #63, a Preview row) enters by dated addendum before the paper lock only; both classes kept on record.

### 12.5 Dates (from dated records; TBD where none exists)

| Date | Step | Source |
|---|---|---|
| Mon 2026-11-30 | r0 (this file), not sent | this lane |
| TBD | r1 to the pre-registrant; lock 24 hours after receipt | open question 1 |
| Wed 2026-12-02, evening CT | latest safe lock under the default | as AIAS 4.0 §11.5 (must precede t5's first call) |
| Thu 2026-12-03 06:00 UTC | t5's first call (not before); hard end by Mon 12/7 05:59:59 UTC | v0.45 §4.6 at `f827d9d` |
| ~Sun 2026-12-06 (estimate) | GB issued (v1.22 Stage 1) | Pablo, Thu 2026-11-26, 7:11 am |
| from Mon 2026-12-07 06:00 UTC | v1.21 judge run; its gate after it, date TBD | v1.21 §13 |
| ~Thu 2026-12-10 | AIAS 6.0 Preview public, as soon as it is ready | Pablo, Thu 2026-11-26, 7:39 am |
| ~Tue 2026-12-15 | AIAS 3.0 ships | same |
| ~Fri 2026-12-18 (fallback Wed 12/30); else Fri 2027-02-19 | AIAS 4.0 ships (Grounding if GB = PASS; otherwise the next part to pass, under its own pre-registration) | same; AIAS 4.0 §1.4 |
| first day of each month, 2026-12-01 to 2027-05-01 | v0.43 monthly snapshots (stored) | v0.43 §4.5 |
| TBD (t6 draft: "before 2027-02-12") | t6 pre-registration lock | t6 draft r1 §4.6 |
| Fri 2027-02-12 06:00 UTC to 2027-02-15 05:59:59 UTC | t6 collection window (draft) | t6 draft r1 header; target 2027-02-12, v0.42 §6 |
| Fri 2027-02-19 | OSF `ec6wh` read-only | CLAUDE.md, deposit convention |
| ~Tue 2/16 to Fri 2/19 (*proposed*) | t6 coded and scored once; v1.22 Stage 2 | STILL_NEEDS row 18 |
| ~Mon 2/22 to Fri 2/26 (*proposed*) | 5.0 t6 confirmation runs | STILL_NEEDS row 19 |
| before Wed 2027-03-10 | every v0.43 Stage 2 amendment deposited | v0.43 §2.6, §4.5 |
| Wed 2027-03-10 → (three pulls ≥ 24 h apart); result not before Fri 2027-03-12 | v0.43 Stage 2 pulls | v0.43 §4.5 |
| ~Sat 2027-03-13 (*proposed*) | AIAS 5.0 data lock | STILL_NEEDS row 24 |
| ~Fri 2027-03-19 | AIAS 5.0 ships (target) | Pablo, Thu 2026-11-26, 6:54 am (STILL_NEEDS header); control panel milestone ~Fri 2027-03-26 (STILL_NEEDS, "Program dates") |
| TBD | AIAS 6.0 | not dated in any record read for this draft |

## 13. Cost

No paid model call and no collection of its own: $0; the $100 rule is not engaged. t6's spend is the t6 study's (draft estimate $77.62 central, $161.45 high with reserve, under its own pause and stop rules). A t6 judge run for TONE (open question 6) or a Keepa month (open question 10) would each be its own registration with its own estimate under the $100 rule.

## 14. Limitations

1. **Two conditions in one profile** (G\* search on, the others search off). 2. **Small complete-profile set:** U5 ⊆ U4 = 32 units with three categories at the 5-unit minimum; H5_Joint may be UNDETERMINED by construction. 3. **Parts held at t6:** Coverage is never re-measured, TONE not at t6 by default; the t6 confirmation is partial and says so. 4. **Sentiment is AI-judged** and provisional until human-label validation (on hold). 5. **Grounding's first gate was MARGINAL;** its completion rests on later waves on the same models. 6. **One panel, US English, five categories fixed in May 2026;** the same model IDs are not proof of the same models across waves. 7. **One predictive outcome** (search interest) over one horizon. 8. **Effect-size bands, no multiplicity correction;** R_adj's bands calibrated on synthetic data only. 9. **Conditional text:** in cases G4 and F4 the release adds no part; in case N3 it does not run. 10. **Earlier classes can still move** by their own addenda; 5.0 carries them as they stand at its data lock.

## 15. Deviations policy

As AIAS 3.0 §14 and 4.0 §14 (locked): `anchor/DEVIATIONS.md` opens with Entry 0 (ex ante record); after the lock every change is a dated entry made before the step it changes; tests, bands, floors, seeds, candidates, constraints, selection rule, case table, class rule and wording rules do not change; an unfavourable class is published with the prominence of a favourable one; a published correction gets a corrections-log row the same day; a held study is never named in the public text.

## 16. Declarations

### Conflict of interest {-}

This release selects no brands and makes no collection of its own; it reads the records of the studies it synthesises, and the t6 wave's pre-registration states its own handling. The declaration of Coverage Paper A (Methodology v1.12, revision of November 2026; `papers/v1_12/v1_12_ssrn_paper_draft.md` at `86b929a`) covers all five registries and every item of record and is reproduced here unchanged, as in AIAS 4.0 §15 (copied from the locked file at `fffb9f8`).

> The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. Samsung does not market brands in skincare, cosmetics, passenger cars or premium spirits. In audiophile headphones, Samsung's subsidiary Harman International owns brands in the category; v0.19 substituted Denon for AKG before its pre-registration lock because AKG's parent, Harman International, is a Samsung subsidiary. This study performs no new brand selection: it uses the registries fixed in v0.19--v0.23, and each keeps its source-phase handling. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands --- Harman International (audio systems), Samsung SDI (battery cells) and Samsung Display (infotainment) --- characterized in the source phase as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B). Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. Source: HARMAN press release, Business Wire, September 23, 2025. Every gate statistic is also reported without Denon (sensitivity S10). Cheil Worldwide, a marketing company of the Samsung group in which Samsung Electronics holds 28.43%, or its agency Iris has done advertising, public-relations or search-marketing work for five registry brands: Chevrolet (for GM Korea, 2017), BMW (UK consumer public relations, 2018), Bentley (experiential agency of record in the Americas from 2021), Jack Daniel's (UK digital agency from 2022, since replaced) and Eucerin (search marketing for Beiersdorf from 2024) (conflict-of-interest screen of v0.62, DEVIATIONS Entry 0, Part F). These five brands stay in every analysis as locked. The situation questions name no brand; headphone situations stay inside audiophile listening, because consumer, sport and true-wireless uses are where Samsung-owned brands compete. Brands outside the registries named in answers, which may include Samsung-owned brands, are not scored and their mentions are not counted. Acquisition, coding and scoring are automated against the locked registries, and the pre-registration was locked and deposited before any v1.12 call. Samsung Electronics had no role in the design, conduct, analysis or reporting of this work.

In this release Denon and the five agency-tie brands stay in every analysis; every statistic is also reported without Denon (SA) and without all six (S-COI). All statistics are computed automatically from locked inputs under this pre-registration.

### Funding {-}

Self-funded. No external funding supported this research.

### Ethics {-}

Not applicable; no human subjects. The release analyses scores computed from responses of large language models queried under their public interfaces.

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.

## 17. Files and lock steps

**In r0 (Mon 2026-11-30):** this file only. **By r1:** `osf/aias_5_0/anchor/DEVIATIONS.md` (Entry 0, draft); `prereg/precision_aias_5_0.py` and `.json` (synthetic only); the seed check of §2; the pre-build's `I0_release_prereg` input re-pointed to this file. **At the lock:** lock manifest (this file, the precision note, the amendment file, DEVIATIONS); commit; tag `aias-5-0-prereg-r1`; push; anchor; deposit (§0); Appendix A to v0.43 as `prereg/AMENDMENT_v0_43_aias5.md`, conditional as it states. **After the lock:** `osf/aias_5_0/scripts/score_aias_5_0.py` and tests; outputs under `osf/aias_5_0/outputs/` (never in case N3).

## 18. Open items at r0

GB's and v1.21's outcomes and dates (they set the case); the size of U5 (needs TONE's rated flags); the t6 study's lock, final hypothesis names and phase number; whether v1.21 writes an S-Q output; the seed check (§2); the precision note (§5.2); AIAS 4.0's and 3.0's classes at 5.0's data lock; #62 and #63 pre-registrations; AIAS 6.0's date; the deposit route (2026 OSF `ec6wh` or 2027 OSF Registries with Zenodo), which follows the lock date.

---

## Appendix A. Draft amendment to v0.43 (§2.6): the AIAS 5.0 part in Stage 2

*To be deposited as v0.43's dated amendment with the AIAS 5.0 lock, before the first Stage 2 outcome pull (no earlier than Wed 2027-03-10). It changes no locked text of v0.43. It applies only in the case named in its variant; in every other case a dated note deposited beside it in `v43/prereg/` within one day of the case being known records the case and "void".*

**Variant F5 (Grounding through a later gate).** Applies only if GB ≠ PASS (so AIAS 4.0's Appendix A is void) and the later Grounding gate of the AIAS 5.0 pre-registration §1.4 returns PASS before the first Stage 2 pull.

- **`H_Pred_Grounding_Confirm` (SECONDARY).** X = G\*_t4 (N3, search on; v1.13 §2.4; `units[].G_star` at `07d0e6c`; rated units only); Y = the change from W(2026-11-07) to W(2027-03-06) (§2.4); Z = {L at W(2026-11-07), P_new at t4} (§2.1); ρ_pw|Z; one-sided permutation p, 10,000 draws, seed 430054; bootstrap intervals as §2.1; verdict rule of §2.1 unchanged, including REVERSED; minimum n 30 units with a defined outcome. (The same hypothesis as AIAS 4.0's Appendix A with its own seed; at most one of the two is ever in force.)

**Variant G5-S (Sentiment; only if the pre-registrant answers open question 5 with the alternative).** Applies only in case G5 with v1.21's PASS standing after the pre-check. **`H_Pred_Sentiment_Confirm` (SECONDARY):** X = TONE_t4 (v1.21 §3.2–§3.3; rated units only); Y, Z, statistic, seed 430053 (as AIAS 4.0's Sentiment switch notes), intervals, verdict rule and minimum n as above. Under the default this variant is not deposited, and §8.3's descriptive is printed instead.

- **Reported beside it (no verdict):** per substrate (§2.8 item 1); S-Q as AIAS 5.0 §11.2.
- **Data.** Stage 2's three outcome pulls as §4.5 fixes them; no request added; no sales-rank outcome added.
- **Effect on the locked text.** None.

---

## Change log

**r0 (Mon 2026-11-30, branch `aias-5.0-prereg-r0`; runner lane; not locked, not sent).** First draft. Structure copied from AIAS 4.0's locked text (`fffb9f8`): every analysis it carries is kept (calibration with eight candidates, three constraints and a declared selection; joint I-test and pairwise rows; the Preview's rows; earlier classes carried; outcome-contingent classes and fixed sentences W1–W11; sensitivities, S-Q and descriptives; checks MQ_*; runs; data lock and addenda; cost; limitations; deviations policy; declarations; v0.43 amendment). Added for 5.0: the five-case table (§1.4); Sentiment's binding pre-check (§5.0); the t6 confirmation of calibration and dissociation (§4.7, §5.6); the three-month stability reading (§7); the predictive-validity update with the Sentiment question (§8); the discriminant-validity placeholder (§9); classes for the four-score cases (§6.2); MQ_PreT6; W13–W14; open questions with defaults. No release statistic computed; seeds proposed and checked against all refs (§2).
