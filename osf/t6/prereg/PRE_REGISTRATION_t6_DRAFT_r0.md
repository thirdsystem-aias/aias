# AIAS™ Presence Measurement Protocol — Pre-Registration of the t₆ wave (DRAFT r0, not locked)

**Status:** DRAFT r0, written Thu 2026-11-26 (US Central) on branch `aias-5.0-draft` by a lane of the AIAS runner, for Pablo's instruction of Thu 11/26, 6:54 am ("a DRAFT of t6's pre-registration (locks in January on OSF Registries)"). Nothing in it is locked, tagged, pushed or deposited; no model was called and no answer was read. It locks in January 2027 on OSF Registries (deposit convention from January 2027, CLAUDE.md, Pablo Wed Nov 25, 7:31 pm: "for t6 (Feb 12) and everything after: each new pre-registration goes to OSF Registries ... data, code, papers, briefs and reports go to Zenodo, linked from the registration").
**Study:** The t₆ wave — the t₄ wave on the newest models (v0.42) repeated, unchanged, about three months later: three-month stability of the parts of AIAS (programme study #61, "3-month stability (t6)", Full study list, goes in Validated AIAS 5.0), the final confirmation wave of the AIAS 5.0 release, and the Stage 2 wave of Grounding Paper B's #45 (v1.22 DRAFT r2, `d17dc92`, §3.6).
**Phase number:** [OPEN] — the next free v0.NN at the lock (no branch or tag named v0.47 to v0.61 exists on Thu 2026-11-26; v0.46, v0.62, v0.63 and v0.65 are taken). This draft lives at `osf/t6/prereg/` until the number is fixed.
**Design:** v0.42's design (tag `v0.42-prereg-r1`, `58d1891`, §4.2), as v0.45 repeated it (`f827d9d`, §4.2): the 142 probes of the five-substrate omnibus (v0.19 audiophile headphones, v0.20 skincare, v0.21 cosmetics, v0.22 automotive, v0.23 premium spirits; 112 brand units), in a probe file byte-identical to t₄'s and t₅'s (SHA-256 `7aa246ee1b28a9bf4f55b8a5c124f099a75bb4ca029c0e42bf2ba1459c6323aa`, v0.45 §4.1), asked of the same three model IDs: Phase B (30 category questions) without search (S0), three runs; Phase A (112 brand questions), S0, one run; Phase B with the provider's own web search (S1), three runs: 3 × (90 + 112 + 90) = 876 calls, in that order, with t₄'s decoding, call modes, call policy, budget guard and raw-record schema. v0.42 §6 fixes this: "t₅ (target 2026-12-03) and t₆ (target 2027-02-12) re-ask the same probes to the same three model IDs with the same design (§4.2), conditions, runs, call modes, call policy and budget guard, each under its own pre-registration and its own $100 budget".
**Budget:** at most US$100 of paid model calls, hard cap; pause at $80 (CLAUDE.md, "Collection budget (Pablo, Nov 10, 2026) — non-negotiable"; v0.42 §6). Estimate: [OPEN] until t₅'s recorded usage exists (t₅ collects Thu 2026-12-03 to Sun 2026-12-06). The only figures today are t₅'s: $70.40 central and $149.55 conservative high for the 876 calls at t₅'s prices, from t₄'s recorded usage (v0.45 §4.5, `f827d9d`). Before this draft is sent, §4.5 is re-estimated from t₅'s recorded usage at the prices read on the vendors' pages at that time (figures only; the design does not change).
**Collection window (proposed):** first call not before Fri 2027-02-12 06:00 UTC (00:00 US Central); every call within 72 hours of the first; no new request after Sun 2027-02-14 23:59:59 US Central (2027-02-15 05:59:59 UTC). One paid collection at a time on the collection machine.
**Pre-registrant:** Pablo Ulpiano González Castro.

---

## §1 Context

t₄ (v0.42, collected 2026-11-11) is the baseline of a series on the newest-models panel; t₅ (v0.45, from 2026-12-03) is its three-week retest; t₆ is its three-month retest. v0.45 §7 item 10: "Two waves three weeks apart cannot separate short-term noise from a slow trend; t₆ (about three months) addresses that." v0.45 §6 already names what t₆ inherits: "the same design under its own pre-registration and budget; the J1 winner as the v0.23 judge".

| Consumer | What it needs from t₆ | Source |
|---|---|---|
| AIAS 5.0 (final validated release) | three-month stability of every part both waves can measure (#61); the confirmation wave of the five-score calibration and dissociation | control panel milestone row 19 ("Validated AIAS 5.0 (the final release): five-part calibration, 3-month stability, predictive validity on the snapshots, discriminant validity"; due ~Fri 3/26/2027, "t6 2/12") |
| Grounding Paper B (v1.22) Stage 2 | the S1 answers with their search records, as at t₄ and t₅, for HB45_t5t6 and HB45_t4t6 | v1.22 DRAFT r2 §3.6 (`d17dc92`), C12 "Pre-register the t₆ legs of #45 now (Stage 2, run when t₆ exists, ~Feb 2027)" |
| Sentiment (v1.21), only if its gate passes | the S0 category answers, stored for judging under Sentiment's own budget | v1.21 §8 (tag `v1.21-prereg-r1`): a PASS makes TONE the score v0.45 §2.6's Sentiment leg waits for |
| Coverage | nothing in this design: t₄'s design has no Coverage block, and a re-ask does not fit beside it under $100 (v0.45 §4.5: $101.24 central / $206.37 high for t₅ plus a re-ask) | decision T6-D3 below |

---

## §2 Pre-registered hypotheses

### §2.1 Definitions

Everything in v0.42 §2.1 and v0.45 §2.1 applies unchanged: the 112 brand units; Phase A and Phase B; k_{b,m,r}; recall Presence π̂_{b,P}; φ by the v1.8 formula; S0 and S1; ρ_pw = Pearson's r of within-substrate average ranks centred on each substrate's mean rank (v0.42 C25); permutation p one-sided, y shuffled within substrate, 10,000 draws; bootstrap within substrate, 10,000 resamples, percentile 95%; α = 0.05 per test, no multiplicity correction; verdict labels CONFIRMED, PARTIAL, FALSIFIED, UNDETERMINED. Every statistic is computed by v0.42's functions, imported unchanged (as v0.45 §5.2).

- **Waves.** t₄ = v0.42's answers (tag `v0.42-acquisition-locked`); t₅ = v0.45's answers (tag `v0.45-acquisition-locked`, when it exists); t₆ = this study's answers.
- **Common panel.** As v0.45 §2.1, over the waves a test compares.
- **Seeds (proposed).** 460041 (`H_Stab3m_Presence`), 460042 (`H_Stab_t5t6_Presence`), 460043 (`H_Stab3m_Consistency`), 460044 (`H_Stab3m_Search_Presence`), 460045 (descriptives), 460046 (component legs). None occurs in a text file on branches v0.42, v0.43, v0.45, v1.22, aias-3.0-prereg or sentiment-redesign (`git grep -I`, Thu 2026-11-26). `H_Stab3m_Drift` uses an exact enumeration and no seed.
- **Fixed before t₅ and t₆.** The hypotheses, thresholds and seeds of this section are written before any t₅ answer exists (t₅'s first call is not before 2026-12-03) and before any t₆ answer. A later revision before the lock may change cost figures, the window and logistics; a change to anything in §2 is listed in §9.

### §2.2 PRIMARY: `H_Stab3m_Presence` — recall Presence holds over three months

**Statement.** On the same three models and the same questions, recall Presence orders brands at t₆ as it did at t₄.
**Operationalisation.** x = π̂_{b,N3,S0} at t₄; y = π̂_{b,N3,S0} at t₆ (three runs each); all 112 brands; common panel in S0.
**Test.** ρ_pw(x, y); permutation p (seed 460041); bootstrap interval.
**Verdict rule.** CONFIRMED if ρ ≥ 0.70 and p < 0.05 · FALSIFIED if ρ < 0.50 · PARTIAL otherwise · UNDETERMINED if fewer than two N3 models are retained in S0 at both waves. (v0.45 §2.2's bars; "0.70 is the programme's stability bar (v0.34)".)
**Reported alongside.** As v0.45 §2.2: per-substrate Spearman ρ, per-model ρ_pw, the level shift with its bootstrap interval, and the Presence score P_S0 at both waves. The v0.23 recognition codes of t₄, t₅ and t₆ come from one judge (§5.1).

### §2.3 SECONDARY: `H_Stab_t5t6_Presence` — the same from t₅ to t₆

As §2.2 with t₅ in place of t₄ (seed 460042); UNDETERMINED if t₅ was not collected and scored. It never changes §2.2's verdict.

### §2.4 SECONDARY: `H_Stab3m_Consistency`

As v0.45 §2.3 with t₆ in place of t₅: x = φ at t₄, y = φ at t₆; brands with φ defined at both waves; all three N3 models retained in S0 at both waves. UNDETERMINED if n < 40 or an N3 model is dropped · CONFIRMED if ρ ≥ 0.50 and p < 0.05 · FALSIFIED if ρ < 0.30 · PARTIAL otherwise (seed 460043).

### §2.5 SECONDARY: `H_Stab3m_Drift` — no change beyond run-to-run noise

As v0.45 §2.4 with t₆ in place of t₅ (six runs per model: three at t₄, three at t₆; 20 splits per model, 8,000 for three models; exact; smallest p 0.001). CONFIRMED if p_exact ≥ 0.05 and SR ≥ 0.90 · FALSIFIED if p_exact < 0.05 and SR < 0.75 · PARTIAL otherwise · UNDETERMINED under v0.45 §2.4's conditions. Reported alongside: the 9 × 9 run-pair matrix over t₄, t₅ and t₆ (descriptive).

### §2.6 SECONDARY: `H_Stab3m_Search_Presence`

As §2.2 with S1 in place of S0 (seed 460044). It never changes §2.2's verdict.

### §2.7 The parts

| Part | t₄ → t₆ test | Where the verdict comes from |
|---|---|---|
| Presence (Ranking reported within it) | §2.2, §2.3, §2.5, §2.6 | this study; R\* (v1.14) as a descriptive column only (Ranking closed, v1.16) |
| Consistency | §2.4 | this study |
| Grounding | v1.22 HB45_t5t6, HB45_t4t6 | carried from v1.22 Stage 2 (one test, one owner); if v1.22 does not lock, the component leg below with G\* |
| Coverage | none | NOT MEASURED (T6-D3) |
| Sentiment | component leg, only if v1.21's gate is PASS and the t₆ S0 answers are judged under Sentiment's own budget | NOT MEASURED otherwise |

**Component legs.** As v0.45 §2.6 (input: the component's locked score at both waves, SHA-256 recorded; active only if the component's gate is PASS or MARGINAL when this study is scored; ρ_pw over units rated at both waves, seed 460046; UNDETERMINED if n < 30 · CONFIRMED if ρ ≥ 0.50 and p < 0.05 · FALSIFIED if ρ < 0.30 · PARTIAL otherwise). **No composite.**

### §2.8 Manipulation checks and descriptives

v0.45 §2.7 and §2.8 on t₆: MC_Complete, MC_Search, MC_Truncation, MC_Window, MC_Served (flag a served ID that differs from t₄'s or t₅'s), MC_Available, MC_Probe_Parity, MC_Call_Parity (against v0.42's source at `58d1891`), MC_Gap (median S0 call time at t₆ minus t₄; about three months expected; the flagging range is [OPEN] (t₅ used 14 to 35 days for three weeks); no verdict changes), MC_Budget, MC_NoOverlap; descriptives 1 to 6 of v0.45 §2.8 at t₆.

---

## §3 Brand registries

Unchanged from t₁–t₅. No brand is added, removed or renamed; each registry's conflict-of-interest handling is carried forward unchanged (§8).

---

## §4 Probes and collection

### §4.1 Probe file

A byte copy of `osf/v42/prereg/probes_v0_42.jsonl` (SHA-256 above). No probe carries a system prompt.

### §4.2 Design

Identical to v0.42 §4.2 and v0.45 §4.2: blocks 1–3 Phase B S0 runs 1–3 (270 calls), block 4 Phase A S0 run 1 (336), blocks 5–7 Phase B S1 runs 1–3 (270); 876 calls. A budget stop can only cut search-on runs.

### §4.3 Panel, availability and the replacement rule

**Panel (v0.42 §6: the same three model IDs; [VERIFY AT LOCK] on the vendors' own pages, at the lock and again the day before the window):**

| Provider | Model ID at t₄ and t₅ | Status to verify | Noted in the repository on Thu 2026-11-26 (not re-read today) |
|---|---|---|---|
| Anthropic | `claude-fable-5-2` (Message Batches API) [VERIFY AT LOCK] | active; no retirement before the window ends | "Active"; retirement "Not sooner than November 9, 2027" (v0.45 §4.3, read 2026-11-10/11). `claude-mythos-5-2` listed Active, access not confirmed (v1.22 DRAFT r2 §5, Wed 2026-11-25, `d17dc92`) |
| OpenAI | `gpt-6-astra` (synchronous) [VERIFY AT LOCK] | still served under its ID; no shutdown before the window ends | The models page "lists `gpt-6.2-astra` as the 'most capable model'"; `gpt-6-astra` still priced, no shutdown notice found; GA status of `gpt-6.2-astra` not stated (v1.22 DRAFT r2 §5, `d17dc92`) |
| Google | `gemini-4-argon` (synchronous) [VERIFY AT LOCK] | still GA; not deprecated | "Gemini 4 Carbon is also listed GA beside it"; which is newer unresolved (v1.22 DRAFT r2 §5); Carbon GA on Google Cloud "for verified enterprise customers in select regions" (v0.45 change log, 2026-11-12) |

**Newest generally available flagships ([VERIFY AT LOCK]).** The programme rule for new collections is the newest generally available flagship of each provider, verified on the vendors' pages at pre-registration. For this wave the series rule of v0.42 §6 governs: a newer flagship "is added as an extra arm only if the wave still fits its $100 budget, and is never substituted". Candidates to verify, from the repository only: `gpt-6.2-astra` (OpenAI), `gemini-4-carbon` (Google), `claude-mythos-5-2` (Anthropic, if generally available). Decision T6-D1.

**Replacement rule.** v0.45 §4.3 rules 1–6, unchanged, with t₆ in place of t₅: a t₄ model that is retired, shut down or no longer served under its ID is replaced by the vendor's named replacement (else that provider's newest generally available flagship); the replacement enters no t₄ → t₆ test (reduced panel), is reported as a provider-continuity descriptive, and the change is an ex ante DEVIATIONS entry before its first call.

**Availability record.** On the day before the window the coordinator reads the three vendors' model and deprecation pages and writes the availability record; the acquisition script refuses unless every panel model is marked available.

### §4.4 Conditions, decoding and call policy

Exactly v0.42 §4.4 as v0.45 §4.4 restates it (S0 without tools; S1 with each provider's own web search configured exactly as at t₄ and t₅; provider-default sampling; maximum output 16,384 tokens; Claude Fable 5.2 through the Message Batches API, the other two synchronously; t₄'s retry policy, one logged re-run pass inside the window). The acquisition script is generated from v0.42's script at `58d1891` by the text replacements of v0.45's `_fork_v0_45.py`, with paths and window changed; MC_Call_Parity checks it.

### §4.5 Budget

**Cap.** $100 hard, pause at $80, projection pause after block 5 (v0.45 §4.5 guard, unchanged).
**Prices.** [VERIFY AT LOCK] on the vendors' pages. Recorded in the repository (CLAUDE.md, prices read Nov 10, 2026, US$ per 1M tokens in/out, standard → batch): Claude Fable 5.2 8/40 → 4/20; GPT-6 Astra 10/50 → 5/25; Gemini 4 Argon 4/20 from Dec 1; search $10 per 1,000 (Anthropic, OpenAI), Google grounding $14 per 1,000 queries; Claude Sonnet 5.5 2/10 → 1/5.
**Estimate.** [OPEN] — re-estimated from t₅'s recorded usage at t₆'s prices by v0.45's `reestimate_t4_v0_45.py` method (usage fields only, never answer text), before this draft is sent. Reference today: t₅'s r1 estimate, $70.40 central / $149.55 high (v0.45 §4.5); at the high estimate the projection pause stops the collection before S1 runs 2–3, as at t₅.
**Judge.** The v0.23 recognition judge is the J1 winner, `claude-sonnet-5-5` (PASS: binary agreement 1.000 over 216 answers; `osf/v45/data/judge_parity_J1_v0_45.json` at `f754bff`); its retirement is "not sooner than 2027-09-28" (v0.45 §6). It codes the 72 t₆ Phase A v0.23 answers. Judge reserve: [OPEN] (t₅ used $2.50, v0.45 §4.5).
**What does not fit.** A Coverage re-ask beside this design (v0.45 §4.5: about $101 central with t₅'s design); an extra newest-flagship arm unless the re-estimate leaves room under $80 (T6-D1).

### §4.6 Window, order and dependencies

- **Lock first.** The pre-registrant receives the re-estimated draft; at least 24 hours later it is locked and registered on OSF Registries (§9). Nothing is sent before. Proposed lock: ~Tue 2027-01-19; latest Wed 2027-02-10.
- **Window (proposed).** First call not before Fri 2027-02-12 06:00 UTC; no new request after the earlier of 72 hours from the first recorded call and 2027-02-15 05:59:59 UTC (Sun Feb 14, 23:59:59 US Central). Enforced by the acquisition script.
- **One paid collection at a time.** None may run during the window (CLAUDE.md Mac rule; v0.45 §4.6).
- **If t₅ is not collected.** t₆ still runs on t₄; §2.3 is UNDETERMINED.
- **Order after the lock.** (1) The day before the window: availability record. (2) From Fri 2027-02-12: collection under `caffeinate -w`. (3) After the last call: tag `<vNN>-acquisition-locked`, pushed (v1.22 Stage 2 needs it). (4) Coding (§5.1). (5) Scoring once (§5.2). (6) v1.22 Stage 2 and the AIAS 5.0 confirmation read t₆ on their own schedules.

---

## §5 Analysis plan

### §5.1 Coding

v0.42's certified coder `osf/v42/scripts/code_t4_v0_42.py`, unchanged (blob `2d36735d512cf9e13b74010ba5a7f655fc7de0bc`, the pin of v0.42 §5.1 and v0.45 §5.1). v0.23 recognition: the J1 winner (`claude-sonnet-5-5`) with v0.45's request settings; its codes for t₄ and t₅ are used for every comparison (judge held constant). The typographic-apostrophe sensitivity S-Q of v0.45 DEVIATIONS Entry 2 (`47f1748`) is reported for t₆ in the same form: [OPEN] whether it is primary or sensitivity here (T6-D4).

### §5.2 Computation

A scorer that imports v0.42's scoring functions unchanged (as `score_v0_45.py`), written and tested on synthetic data before the lock, its SHA-256 in the lock manifest, run once.

### §5.3 Gates (before any t₆ statistic)

G1 probe parity; G2 call parity; G3 t₄ parity (as v0.45 §5.3); G4 t₅ parity (π̂ and φ recomputed from v0.45's coded t₅ tables equal v0.45's scored brand table).

### §5.4 Model drop rule and missing data

v0.42 §5.4 at each wave (fewer than 90% of a model × condition's calls answered after the re-run pass → dropped). No imputation.

### §5.5 Reporting

Every test, including failures and undetermined results, in the AIAS 5.0 release and its deposit (Zenodo, linked from the OSF Registries entry).

---

## §6 What t₆ provides to other studies

- **AIAS 5.0:** the three-month stability tests (#61) and the confirmation wave of the five-score calibration and dissociation, read under the AIAS 5.0 release pre-registration ([OPEN], not drafted).
- **v1.22 Stage 2:** the raw record and the acquisition tag.
- **Sentiment:** the S0 answers, stored.
- **v0.43:** nothing; v0.43's Stage 2 predictors are the November scores (§2.4 of v0.43), not t₆.

---

## §7 Limitations

1. The same model IDs are not proof of the same models (v0.45 §7 item 1); undated IDs can change behind the name over three months.
2. The OpenAI ID may no longer be OpenAI's newest flagship (v1.22 DRAFT r2 records this as a limitation); a stability wave keeps its IDs by design.
3. S1 answers depend on the web on the day; mid-February differs from mid-November and early December (season and news cannot be separated from drift).
4. Three runs per wave estimate run-to-run noise coarsely.
5. One market and language (US English); five categories chosen in May 2026.
6. Coverage is not re-asked (T6-D3).
7. No human check: coding and judging are automated with the J1 parity check as the independent check (CLAUDE.md, "No manual checks by Pablo").

---

## §8 Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study re-asks questions against brand registries fixed in earlier phases (v0.19–v0.23); it performs no new brand selection, and each registry carries its source-phase conflict-of-interest handling forward unchanged. Two items of record apply. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands — Harman International (audio systems), Samsung SDI (battery cells), and Samsung Display (infotainment) — characterized in the source phase as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B). In the audiophile-headphones registry, AKG was substituted with Denon before the v0.19 pre-registration lock because AKG's parent, Harman International, is a Samsung subsidiary. Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. Cheil Worldwide, a marketing company of the Samsung group in which Samsung Electronics holds 28.43%, or its agency Iris has done advertising, public-relations or search-marketing work for five registry brands: Chevrolet (for GM Korea, 2017), BMW (UK consumer public relations, 2018), Bentley (experiential agency of record in the Americas from 2021), Jack Daniel's (UK digital agency from 2022, since replaced) and Eucerin (search marketing for Beiersdorf from 2024) (conflict-of-interest screen of v0.62, DEVIATIONS Entry 0, Part F). These five brands stay in every analysis as locked. Acquisition, coding and scoring are fully automated against the locked registries, and this pre-registration is locked and deposited before any t₆ call. Samsung Electronics had no role in the design, conduct, analysis or reporting of this work. [Text: v0.45 §8 (`f827d9d`) with "t₅" changed to "t₆", plus the Cheil Worldwide / Iris sentences verbatim from the published v1.12 revision (`86b929a`); [OPEN]: Pablo confirms this combination before the lock (CLAUDE.md: Cheil handling beyond v0.62 is his call).]

**Funding.** Self-funded.

**Ethics.** Not applicable; no human subjects.

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.

---

## §9 Lock procedure and change log

- **r0 (this draft), Thu 2026-11-26.** Written before any t₅ or t₆ answer exists. No paid call, no vendor page read for this draft: every model and price fact is quoted from a dated repository record and marked [VERIFY AT LOCK].
- **Before sending (r1):** t₅ collected; §4.5 re-estimated from t₅'s recorded usage; vendor pages read (models, deprecations, prices); the phase number fixed; the scripts forked and tested on synthetic data with a dry run; T6-D1 to T6-D4 answered.
- **Lock:** lock manifest; commit; tag `<vNN>-prereg-r1`; push; registration on OSF Registries (its own DOI and timestamp); scripts and manifest to Zenodo, linked from the registration; the acquisition script refuses until the tag is on `origin` and the registration's DOI is recorded in the anchor file. ([OPEN]: whether Zenodo is ready — Pablo's ORCID sign-in and upload token, and the December test deposit, CLAUDE.md rule 4.)

---

## §10 Decisions for the pre-registrant (each with a recommended default)

- **T6-D1 Newest flagships.** Default: keep the three t₄ IDs (v0.42 §6); add one newest-flagship arm only if the re-estimate leaves the central total with it below $80, never as a substitute; otherwise record it as a limitation.
- **T6-D2 Search-on runs.** Default: three S1 runs with the projection pause, as t₅. Alternative: two S1 runs to protect the cap.
- **T6-D3 Coverage over time.** Default: not in t₆ (it does not fit). Alternative: a separate Coverage re-ask collection under its own pre-registration and $100 cap (v0.45 §4.5 smallest budget: $30.84 central / $56.82 high with Claude Fable 5.2 through the Batch API, r0 basis), never in the same window.
- **T6-D4 Apostrophe handling.** Default: the locked coder as primary and S-Q as the labelled sensitivity, as t₅ (v0.45 Entry 2).

`[OPEN]` items: phase number; cost estimate; judge reserve; vendor status and prices; Zenodo readiness; the AIAS 5.0 release pre-registration that reads t₆.
