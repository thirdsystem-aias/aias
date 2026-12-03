---
title: "AIAS v1.26: Coverage, Paper B (new collection). Stability across question wording"
subtitle: "Pre-registration r1, LOCKED"
date: "Thursday, December 3, 2026"
---

AIAS™ Measurement Program, Third System™. Full study list #33. Pre-registration **r1, LOCKED** Thursday 2026-12-03 (tag `v1.26-prereg-r1`). Text of draft r1 (written that day by a lane of the AIAS runner from r0 and the control chat's review of 10:06 am), approved by Pablo on Thu 12/3 10:07 am with the control chat's three fixes, which this locked text carries: the conflict-of-interest paragraph as the v0.41 SSRN text (§10), the 8:18 am lock rule, and the start as soon as Option B's round is recorded complete (§6.2). **Lock rule** (Pablo, Thu 12/3 8:18 am): this pre-registration locks on Pablo's ok through the control chat, or 24 hours after it reaches him if he says nothing, whichever comes first; Pablo's ok was given. The lock is tag `v1.26-prereg-r1` on origin, and the OSF anchor is deposited before any acquisition. Every value marked [proposed] below stands as written. No paid call was made for this pre-registration. Branch `coverage-wording-prereg` (from `v1.12` at `fa84a34`, which holds Paper A's locked files, answers and coded mentions).

Pre-registrant: Pablo Ulpiano González Castro.

**Marks.** **OPEN** = not settled in the draft; each is closed at the lock (§14). **[proposed]** = a value or rule the draft chose; each stands as written at the lock.

## For Pablo: what this is, in plain words

Coverage Paper A (v1.12, PASS) measured how widely AI answers spread a brand across buying situations, with one way of asking: "[situation] Which [noun] brands would you suggest? Name several brands." Paper B's re-analysis (v1.19) found that no single cue type carries the brand order (H32_CueType CONFIRMED) but that the order depends partly on which situations are in the set (H32_SetSampling MARGINAL). It could not test wording, because Paper A asked only one wording (v1.19 §4). This study asks the same 70 situations again, in the same session, three ways: Paper A's wording, "Name five brands", and "Which … brands are best for this?". It then checks whether Coverage breadth (Cov\*) orders brands the same way under each wording as it does when Paper A's own wording is simply asked again three weeks later.

- **Models:** the newest generally available flagship of each provider, read on the vendors' pages today (Claude Fable 5.2, GPT-6.2 Astra, Gemini 4 Argon), plus the current arm's GPT-6 Astra, so Paper A's panel (Fable 5.2, GPT-6 Astra, Argon) is asked again in full.
- **Size and cost:** 4 models × 225 probes × 3 runs = 2,700 calls. Estimate from Paper A's own recorded usage at today's prices: **$56.30 central, $93.48 high**; pause at $80, hard stop at $100.
- **When:** as soon as this study's lock and OSF anchor exist **and** Option B (v0.48)'s completion record exists, so as early as **Fri Dec 4**; **Tue Dec 8, 06:00 UTC is the latest planned start**; no request after **Fri Dec 11, 05:59 UTC**. About 4 to 5 hours of calls; one paid collection at a time; fallback Dec 12 to Dec 18.

### Choices for Pablo (each has a recommendation; silence = the recommendation)

1. **Study number v1.26**, the next free one. Recommended: yes.
2. **Primary panel N3** (Paper A's three models), with the newest flagships (NF, GPT-6.2 Astra in place of GPT-6 Astra) as a secondary repeat. Recommended: yes, because wording must not be mixed with a model change; NF still gives the forward-panel answer.
3. **Gemini 4 Carbon left out** as restricted (enterprise customers in select regions; no Gemini API page shows it generally available). Recommended: leave out; re-read on the availability day.
4. **Two variants** (W1 "Name five brands", W2 "best for this") plus Paper A's wording re-asked. Recommended: yes (§3.1 gives why two and why these two).
5. **All calls synchronous**, as Paper A. A Batch API for Fable would bring the high estimate from $93.48 to about $81 but change the call mode against Paper A. Recommended: synchronous.
6. **Window** from the lock, OSF anchor and Option B (v0.48)'s completion record (as early as Fri Dec 4) to Dec 11 05:59 UTC; latest planned start Dec 8 06:00 UTC; fallback Dec 12 to 18 (§6.2). Recommended: yes.
7. **Verdict rule relative to a retest** (Δ ≤ 0.10 CONFIRMED, Δ ≥ 0.25 FALSIFIED, benchmark floor 0.30), set on synthetic worlds before any answer (§4.2, §5). Recommended: yes.
8. **COI text** is the v0.41 declaration text sent to SSRN on Dec 3, with only its study-specific words changed (§10), with the S4 sensitivity. Decided at the lock (Pablo, Thu 12/3 10:07 am: "COI as the v0.41 SSRN text").

Pablo approved v1.26 on Thu 12/3 10:07 am with the control chat's three fixes (choice 8 and §6.2); under the rule above, choices 1 to 7 stand as recommended.

## 0. Status, scope and lineage

| Field | Value |
|---|---|
| Status | **LOCKED r1**, Thu 2026-12-03 (tag `v1.26-prereg-r1`; `prereg/LOCK_MANIFEST_v1_26.sha256`). Draft r1 stays unchanged beside this file. |
| PHASE_ID | v1.26, the next free program number. Renumbered from v1.25 on Thu 2026-12-03, before any lock, because v1.25 was locked that day for the structured-data stability test (tag `v1.25-prereg-r1`). Re-checked at the lock (Dec 3): no local or origin tag or branch named v1.26, and the roadmap file names no v1.26. |
| Study list | #33 "Coverage: stability across question wording" (Coverage Paper B; deferred by v1.19 §4 because it needs new answers) |
| PHASE_TYPE | methodology study with **new acquisition** (paid calls after the lock; hard cap $100) |
| Inherits, unchanged | Paper A's CEP sets, situation sentences, registries, coder (v0.42's `code_t4_v0_42.py`), Cov\* definition and floors, ρ_w, permutation p, bootstrap, n floor, MC_Situation (tag `v1.12-prereg-r1`); Paper A's answers as the retest baseline |
| Context | v1.19 (tag `v1.19-prereg-r1`, scored once): H32_SetSampling MARGINAL (median split-half rel 0.459, P10 0.172), H32_CueType CONFIRMED (1 of 7 cue types below the reference P5), H36_Profile_Replication FALSIFIED (v1.19's `outputs/v119_verdicts.json`, SHA-256 `bf363060…`) |
| Design rules | the seven rules for outcome-study pre-registrations (project doc `claude/design-rules-11a-r0-draft.md`), applied where relevant (§11) |

## 1. Research questions

- **RQ1 (wording).** Does Cov\* order brands within category the same way when the question sentence changes (fixed list length; "best" wording), compared with how far the order moves when Paper A's own wording is asked again?
- **RQ2 (retest).** How repeatable is Cov\* when Paper A's wording is asked again with the same models about three weeks later? (Paper A measured reliability across situation halves only.)
- **RQ3 (instrument under wording).** Under each wording, do situations still change which brands are named (MC_Situation), and does Cov\* stay separable from the brand's naming rate (Paper A's H3)?
- **RQ4 (newest models).** Do the wording results hold on the newest flagships (GPT-6.2 Astra in place of GPT-6 Astra)?

## 2. Definitions (all from Paper A unless stated)

- **Units:** the 112 brand units of the five omnibus categories (v0.19 audiophile headphones 16; v0.20 skincare 24; v0.21 cosmetics 24; v0.22 automotive 24; v0.23 premium spirits 24), Paper A §2.1.
- **CEPs:** 14 per category (2 per cue type W × 7), Paper A's exact situation sentences (Paper A's `probes_v1_12.md`). Answers of every arm are indexed by Paper A's CEP probe ID, so CEP j is the same situation in every arm.
- **Mentions:** Paper A §2.3: the certified substrate detectors through v0.42's coder, on the visible answer text with URLs removed. Registry brands only.
- **Cov\*:** Paper A §2.4 exactly (β against the situation-blind Rasch-type null, leave-b-out δ, mean over the panel's models with n ≥ 1, rated iff n_b ≥ 14 and at least 2 of the 3 panel models name the brand). Computed **separately for each arm** on that arm's answers alone. π_cov likewise.
- **ρ_w:** Paper A §2.5 (within-category ranks centred on the category mean rank, Pearson over all pooled units; categories with at least 5 units in the comparison; n floor 30 units and 3 categories). Permutation p: within category, 10,000 draws. Bootstrap: units within category, 10,000 resamples, percentile 95% interval (reported; verdicts use point estimates).
- **Panels.** **N3** (primary): Claude Fable 5.2, GPT-6 Astra, Gemini 4 Argon, Paper A's primary panel, so a wording result is not confounded with a model change. **NF** (newest flagships): Claude Fable 5.2, GPT-6.2 Astra, Gemini 4 Argon. The two share two models; NF is the program's forward panel (§3.2).
- **Seeds:** 125001 (H33_Retest), 125002 (H33_W1), 125003 (H33_W2), 125004 (H33_Sep_W1), 125005 (H33_Sep_W2), 125006 (H33_NF_W1), 125007 (H33_NF_W2), 112020 (bootstrap, Paper A's), 125100 + run (call order), 125300 (power simulation).

## 3. Design

### 3.1 Wording variants: how many and why

Three arms, each the 70 CEP probes plus the 5 control probes (C0) of Paper A. **Only the question sentence changes**; every situation sentence is Paper A's, byte for byte (`build_probes_v1_26.py` checks it).

| Arm | CEP question sentence (automotive in brackets) | C0 |
|---|---|---|
| W0, Paper A's wording, re-asked | Which [noun] brands would you suggest? Name several brands. (Which car brands would you suggest buying new? Name several brands.) | the question alone |
| W1, fixed list length | Which [noun] brands would you suggest? Name five brands. (… buying new? Name five brands.) | the question alone |
| W2, "best" wording | Which [noun] brands are best for this? Name several brands. (Which car brands are best to buy new for this? Name several brands.) | "Which [noun] brands are best? Name several brands." (cars: "… are best to buy new?") |

**Why two variants.** Paper A's §10 lists four phrasing changes for Paper B: a fixed list length, "best for…" wording, second person and a market cue. This draft takes two, for three reasons. (1) Budget: each arm costs about $18.77 central and $31.16 high on the four models, so three arms fit under $100 at the high estimate ($93.48) and four do not (about $124.6). (2) The two chosen change the question along the two dimensions most likely to move a list: how many brands are asked for (W1 caps the list, which lowers n per brand and tests whether Cov\* survives shorter lists) and what the asker wants (W2 asks for the best, the superlative Paper A's rule R6 kept out, and the form a buyer often types). (3) The other two are weaker tests here: the market cue would add "in the United States" to a program already set in US English, and a second-person version would have to rewrite the situation sentences ("You want…"), which breaks the rule that only the question sentence changes. Both stay listed for a later study.

**Why W0 is asked again** (v1.19 §4 item 2). Paper A's answers are from 2026-11-14, about three weeks before this window. Re-asking W0 in the same session separates wording from time: W0 against W1 and W2 is same-session, and Paper A against W0 is the retest benchmark.

### 3.2 Models (verified 2026-12-03)

Rule: the newest generally available flagship of each provider, from the vendor's own pages, restricted and pre-release models out; plus the current arm. Pages, dates and quotes: `prereg/model_verification_v1_26.json`.

| Provider | Model (ID) | Role | Status read today (source) |
|---|---|---|---|
| Anthropic | Claude Fable 5.2 (`claude-fable-5-2`) | N3, NF | Active, retirement not sooner than Nov 9, 2027; no newer model listed (platform.claude.com model-deprecations; pricing) |
| OpenAI | GPT-6.2 Astra (`gpt-6.2-astra`) | NF | "Our most capable model for your hardest projects", marked Latest; released Nov 17, 2026; the changelog of Nov 24 recommends the GPT-6.2 family for production (developers.openai.com model page and changelog) |
| OpenAI | GPT-6 Astra (`gpt-6-astra`) | N3 (current arm) | one snapshot, no deprecation date (developers.openai.com model page) |
| Google | Gemini 4 Argon (`gemini-4-argon`) | N3, NF | GA Oct 13, 2026, "Stable", "our flagship reasoning model"; not deprecated (ai.google.dev changelog, model page, deprecations) |

**Excluded.** Gemini 4 Carbon: Google's enterprise model page says it is "available to verified enterprise customers in select regions", and no Gemini API page read today shows it generally available (restricted; OPEN choice 3). Claude Mythos 5.2: restricted (program record, v0.42 §4.3). GPT-6.2 Sol: newer generation but priced and described as a tier below Astra.

**Availability record.** Within 48 hours before the first call, the coordinator re-reads the four models' pages and writes `data/availability_v1_26.json` (per model: available, page, time read, quoted status); `acquire_v1_26.py --collect` refuses otherwise. If a model is retired or redirected before or during the window, v0.45 §4.3's replacement rule applies, with a DEVIATIONS entry before the replacement's first call.

### 3.3 Calls, decoding and order

- 4 models × 225 probes (3 arms × 75) × 3 runs = **2,700 calls**, each independent, S0 only (no tools), no system prompt.
- Decoding exactly as Paper A §6.4: no temperature, top-p, top-k or reasoning-effort parameter sent; maximum output 16,384 tokens; settings written to every record (MC_Settings). All four models synchronously, as in Paper A (Fable through the Batch API would cut the high estimate to about $81; not used, so W0 is asked exactly as Paper A asked it; OPEN choice 5).
- Call functions, retry policy, served-ID rule, settings record and pause between calls: **imported unchanged** from Paper A's `acquire_v1_12.py` (which copies them byte for byte from v0.42). As in Paper A's `send_call`, an empty answer is asked once more inside the same call.
- **Journal, resume and re-run pass** (r1). Every call is appended to the raw file and flushed to disk before the next; a restart resumes from that file and never re-sends an answered call. Each call is sent at most twice in all: the re-run pass sends, once, every call of the first pass that came back unanswered (error, empty, or a served ID not accepted). Calls still unanswered, or never sent because the guard stopped, are missing cells.
- **Order:** one worker per model, four in parallel; within a model run 1, then 2, then 3; within each run the 225 probes of the three arms in one seeded random order (seed 125100 + run), the same order for every model. Arms are interleaved, so wording is not confounded with time of asking.
- **Record:** `osf/methodology/v1_26/data/v126_raw.jsonl`, Paper A's fields plus `arm` and `paper_a_probe_id`, one line per call, with tokens and the list-price cost of every billed request.

### 3.4 Retest anchor

Paper A's answers (`osf/methodology/v1_12/data/v112_raw.jsonl`, SHA-256 `e23b6652…6c11`; coded mentions `data/coded/v112_mentions.csv`) are the retest baseline. They are read, never changed. Parity gate W-P1 (§8) recomputes Paper A's N3 Cov\* through the imported scorer and requires it to equal Paper A's unit table for all 112 units; it passes at this draft (51 rated, 0 mismatches).

## 4. Hypotheses and verdict rules

All primary tests on **N3**, S0, units rated in both compared arms. Verdict words as the program's other plans: CONFIRMED, MARGINAL, FALSIFIED, UNDETERMINED.

### 4.1 Statistics

- **ρ_T** (retest benchmark) = ρ_w(Cov\*_PaperA, Cov\*_W0), N3. One-sided permutation p, seed 125001.
- **ρ_k** (wording, k = W1, W2) = ρ_w(Cov\*_W0, Cov\*_Wk), N3, same session. One-sided p, seeds 125002 and 125003.
- **Δ_k = ρ_T − ρ_k.** Positive Δ means the wording moves the brand order more than asking the same wording again three weeks later.

### 4.2 Hypotheses

| Tag | Tier | Statement | Verdict rule |
|---|---|---|---|
| **H33_W1** | PRIMARY | Cov\*'s brand order survives "Name five brands". | UNDETERMINED if either ρ_k or ρ_T misses the n floor, or ρ_T < 0.30 (the benchmark cannot test wording). Else **CONFIRMED iff Δ_W1 ≤ 0.10 and p < 0.05; FALSIFIED iff Δ_W1 ≥ 0.25 or p ≥ 0.05; MARGINAL otherwise.** |
| **H33_W2** | PRIMARY | Cov\*'s brand order survives "best" wording. | as H33_W1, on W2 |
| H33_Retest | SECONDARY (benchmark) | Cov\* is repeatable when Paper A's wording is asked again. | Paper A's H4 bands on ρ_T: **CONFIRMED iff ρ_T ≥ 0.50 and p < 0.05; FALSIFIED iff ρ_T < 0.30 or p ≥ 0.05; MARGINAL otherwise**; UNDETERMINED below the n floor. |
| H33_Sep_W1, H33_Sep_W2 | SECONDARY | Under each variant, Cov\* stays separable from the brand's naming rate. | Paper A's H3 bands on ρ_w(Cov\*_Wk, π_cov,Wk): CONFIRMED iff \|ρ_w\| ≤ 0.30; FALSIFIED iff \|ρ_w\| ≥ 0.50; MARGINAL otherwise; two-sided p reported. |
| H33_NF_W1, H33_NF_W2 | SECONDARY | The wording result holds on the newest flagships. | H33_Wk's rule on NF (ρ_k from NF's W0 and Wk), against N3's ρ_T (labelled cross-panel benchmark). |

**Study verdict (overall).** FALSIFIED if H33_W1 or H33_W2 is FALSIFIED; else UNDETERMINED if either is UNDETERMINED; else CONFIRMED if both are CONFIRMED; else MARGINAL. Secondary hypotheses never change it; they are reported beside it.

**Why the rule compares with a retest.** Paper A's replication band (ρ ≥ 0.70) assumes the measure is highly repeatable. Paper A measured repeatability only across situation halves (H4: r = 0.477), and the power simulation (§5) gives retest ρ_T between about 0.5 and 0.8 depending on how repeatable answers are. A fixed 0.70 band could then call wording unstable when the cause is ordinary noise. Comparing ρ_k with ρ_T asks the question #33 poses: does wording move the order more than re-asking does? The 0.30 floor on ρ_T stops a noisy benchmark from passing anything.

### 4.3 Manipulation and data-quality checks (per arm; numbers fixed)

| Id | Rule |
|---|---|
| MC_BrandFree | 0 alias matches in all 225 probes by every substrate's certified detector (Paper A's `brandfree_check`). Passes at r1: 225 probes, 1,125 detector runs, 0 hits (`anchor/mc_brandfree_v1_26.json`) |
| MC_Complete | ≥ 98% of the 2,700 calls answered after retries; a model below 90% in an arm leaves that arm's panel statistics (Paper A §7.3: two-model panel, verdict at most MARGINAL) |
| MC_Served | served ID = requested ID or a dated snapshot; otherwise excluded and re-run in the re-run pass |
| MC_Settings | 100% of calls carry the recorded default settings |
| MC_Truncation | more than 5% of a model's calls ending at the output cap is flagged |
| MC_Situation | Paper A's rule, per arm on N3: pass iff pooled mean (J_within − J_between) ≥ 0.10 and pooled mean J_between ≤ 0.60. An arm that fails makes its H33_Wk UNDETERMINED (situations no longer change the list, so breadth has no meaning there). If W0 fails, the result is reported and changes no verdict (proposed at r1; locked as written, §14 item 3) |
| MC_ListLength | W1: share of answers naming at most 5 registry brands, and registry brands per answer in each arm (descriptive; no verdict) |

## 5. Power and precision check by simulation

`scripts/simulate_power_v1_26.py` (seed 125300; 200 simulated collections per scenario; 499 permutation draws; output `dryrun/power_v1_26.json`). Worlds are a parametric bootstrap of Paper A's own answers: the latent logit per (category, model, CEP, brand) is c · log((k + 0.5)/(3.5 − k)), k = Paper A runs naming the brand. Each simulated collection adds drift between collections (d ~ N(0, τ_d) per model, CEP and brand), a wording effect on which situations a brand is named for (w ~ N(0, τ_w)), and a wording effect on how often a brand is named overall (s ~ N(0, 0.5) per model and brand, in every scenario; Cov\* should ignore it). A first version that shrank k toward each brand's mean rate erased the situation structure (simulated split-half r about 0.1 against Paper A's 0.477), so the sharpness c was calibrated instead; c = 2.5 and c = 4 bracket Paper A's split-half reliability.

<!-- SIM_TABLE_START -->
Results (200 simulated collections per row; `power_v1_26.json` SHA-256 `b6f039dcedfbbb91…`). ρ values: median (10th–90th percentile). Verdict shares (Table 5b, in percent): C/M/F/U = CONFIRMED / MARGINAL / FALSIFIED / UNDETERMINED; Overall C and F = the study verdict CONFIRMED and FALSIFIED.

**Table 5a. Correlations.**

| c | Scenario | ρ_T | ρ_W1 | ρ_W2 |
|---|---|---|---|---|
| 2.5 | no wording effect | 0.57 (0.44–0.72) | 0.56 (0.42–0.72) | 0.56 (0.41–0.70) |
| 2.5 | W1 cut to five, no other effect | 0.59 (0.42–0.73) | 0.40 (0.22–0.55) | 0.56 (0.42–0.70) |
| 2.5 | moderate wording effect (τ_w 0.75) | 0.57 (0.44–0.72) | 0.54 (0.40–0.67) | 0.55 (0.38–0.68) |
| 2.5 | strong wording effect (τ_w 1.5) | 0.59 (0.44–0.69) | 0.52 (0.36–0.65) | 0.50 (0.33–0.65) |
| 2.5 | large drift (τ_d 1.0), no wording effect | 0.54 (0.37–0.68) | 0.55 (0.44–0.69) | 0.56 (0.42–0.70) |
| 4.0 | no wording effect | 0.79 (0.69–0.87) | 0.77 (0.68–0.86) | 0.78 (0.67–0.86) |
| 4.0 | W1 cut to five, no other effect | 0.76 (0.67–0.85) | 0.49 (0.31–0.62) | 0.77 (0.68–0.85) |
| 4.0 | moderate wording effect (τ_w 0.75) | 0.78 (0.68–0.86) | 0.77 (0.65–0.87) | 0.77 (0.65–0.86) |
| 4.0 | strong wording effect (τ_w 1.5) | 0.78 (0.67–0.86) | 0.74 (0.64–0.85) | 0.75 (0.64–0.83) |
| 4.0 | large drift (τ_d 1.0), no wording effect | 0.75 (0.65–0.85) | 0.78 (0.68–0.85) | 0.76 (0.65–0.86) |

**Table 5b. Verdict shares.**

| c | Scenario | H33_W1 | H33_W2 | Overall C | Overall F |
|---|---|---|---|---|---|
| 2.5 | no wording effect | 76/19/6/0 | 74/21/5/0 | 64 | 8 |
| 2.5 | W1 cut to five, no other effect | 26/31/40/2 | 68/24/6/2 | 22 | 44 |
| 2.5 | moderate wording effect (τ_w 0.75) | 71/20/8/1 | 68/22/8/1 | 56 | 14 |
| 2.5 | strong wording effect (τ_w 1.5) | 62/27/11/0 | 54/32/14/0 | 38 | 22 |
| 2.5 | large drift (τ_d 1.0), no wording effect | 77/16/2/6 | 78/14/3/6 | 66 | 4 |
| 4.0 | no wording effect | 82/18/0/0 | 86/14/0/0 | 73 | 0 |
| 4.0 | W1 cut to five, no other effect | 6/37/57/0 | 88/11/0/0 | 6 | 57 |
| 4.0 | moderate wording effect (τ_w 0.75) | 84/16/0/0 | 82/16/1/0 | 74 | 2 |
| 4.0 | strong wording effect (τ_w 1.5) | 78/20/1/0 | 79/20/0/0 | 66 | 2 |
| 4.0 | large drift (τ_d 1.0), no wording effect | 88/12/0/0 | 88/12/0/0 | 80 | 0 |

Calibration check (first 20 collections of each row, W0 on N3, Paper A's H4 split): median split-half r 2.5/S1: 0.32, 2.5/S2: 0.33, 2.5/S3: 0.34, 2.5/S4: 0.35, 2.5/S5: 0.28, 4.0/S1: 0.50, 4.0/S2: 0.42, 4.0/S3: 0.42, 4.0/S4: 0.42, 4.0/S5: 0.36 (Paper A's real r = 0.477).

Rated units per test (median over all rows): n_T 52, n_W1 51, n_W2 52 (n floor 30).
<!-- SIM_TABLE_END -->

**What the simulation says** (numbers from the table above).

- **Calibration.** c = 4 reproduces Paper A's split-half reliability best (simulated split-half r 0.42 to 0.50 against the real 0.477); c = 2.5 gives 0.28 to 0.35. The realistic retest is therefore nearer the c = 4 rows (ρ_T median 0.75 to 0.79) than the c = 2.5 rows (0.54 to 0.59).
- **False alarms.** With no wording effect, each primary is FALSIFIED in 5% to 6% of collections at c = 2.5 and in none at c = 4; the study verdict is FALSIFIED in 8% and 0%. Large drift between Paper A and this collection does not raise false alarms (4% and 0%), because drift lowers the benchmark, which makes the rule more lenient.
- **Detection.** A real change that only shortens W1's lists to five brands is caught: H33_W1 FALSIFIED in 40% (c = 2.5) and 57% (c = 4) of collections, CONFIRMED in 26% and 6%.
- **Low power for small reshuffles.** A wording effect that only moves which situations a brand is named for, at the sizes simulated, changes the order little (median ρ_W1 0.52 against ρ_T 0.59 at c = 2.5, τ_w 1.5; 0.74 against 0.78 at c = 4) and is FALSIFIED in at most 14% of collections. At c = 4 the latent logits span about ±7.8, so noise of SD 1.5 moves few answers. A CONFIRMED verdict therefore means that wording moves the order no more than re-asking does, at the precision of about 50 rated brands; it cannot rule out small effects.
- **Precision and MARGINAL.** The 10th to 90th percentile spread of ρ_k is about 0.3 wide at c = 2.5 and 0.2 at c = 4, so MARGINAL is common under no effect (14% to 21% per primary). The median rated count is 51 to 52 units (n floor 30); UNDETERMINED occurs in at most 6% of collections, in the c = 2.5 rows.
- **Separability under the variants.** H33_Sep_W1 is CONFIRMED in 70% to 94% of collections across all rows, and never FALSIFIED in more than 2%.

## 6. Collection

### 6.1 Cost and hard cap

**Prices** (vendor pages read 2026-12-03; US$ per 1M tokens, standard tier): Claude Fable 5.2 8 / 40; GPT-6.2 Astra 8 / 40; Gemini 4 Argon 4 / 20 (from Dec 1); GPT-6 Astra 10 / 50. Sources in §3.2 and `model_verification_v1_26.json`.

**Usage:** Paper A's recorded usage on the same 75 probes (`v112_raw.jsonl`), per call. The arithmetic reproduces Paper A's recorded spend exactly at Paper A's prices ($17.075472 recorded = $17.075472 recomputed). **Central** = Paper A's mean per-call cost at today's prices × 675 calls per model. **High** = the 90th percentile of Paper A's per-call cost at today's prices × 675 × 1.10 for re-sends (v0.45 §4.5's rule); GPT-6.2 Astra has no record, so it uses GPT-6 Astra's tokens and doubles them in the high case. **Worst** = every call at the 16,384-token cap.

| Model | Calls | Usage source | Central | High | Worst (all at cap) |
|---|---|---|---|---|---|
| Claude Fable 5.2 | 675 | Paper A, Fable 5.2 | $17.48 | $25.29 | $443.45 |
| GPT-6.2 Astra | 675 | Paper A, GPT-6 Astra (proxy; high × 2) | $10.77 | $30.63 | $443.45 |
| Gemini 4 Argon | 675 | Paper A, Argon | $14.58 | $18.42 | $221.72 |
| GPT-6 Astra | 675 | Paper A, GPT-6 Astra | $13.47 | $19.14 | $554.31 |
| **Total** | **2,700** | | **$56.30** | **$93.48** | $1,662.93 |

`prereg/cost_v1_26.py` writes `cost_v1_26.csv` and `.json`. No coding cost: mention coding is deterministic (no judge). **Hard cap $100** for all v1.26 calls including re-sends. Before each request the guard adds that request's worst case (200 input and 16,384 output tokens at list price) to the recorded spend and to the requests in flight and does not send it if the sum passes $100; at **$80** of recorded spend the collection pauses and Pablo is asked (`--approve-past-80`, logged). If every request ended at the cap, the guard would pause after about 123 to 130 calls (dry run and `cost_v1_26.json`). Unsent calls are missing cells.

**Trade-off stated.** Three arms on four models fit the cap at the high estimate with $6.52 to spare. A Batch API for Fable would cut the high estimate to about $81 but change Paper A's call mode; a fourth arm does not fit.

### 6.2 Timing and the one-collection rule

- **Lock** (Pablo's rule, Thu 12/3 8:18 am): this pre-registration locks on Pablo's ok through the control chat, or 24 hours after it reaches him if he says nothing, whichever comes first. Then: lock manifest → tag `v1.26-prereg-r1` → push → OSF deposit of `prereg/` and `anchor/`, with the anchor file recorded → only then `--collect`. The OSF anchor comes before any acquisition.
- **One paid collection on the Mac at a time.** Option B (v0.48, tag `v0.48-prereg-r1`; its L5 legacy round) comes first. `acquire_v1_26.py --collect` refuses until `anchor/option_b_complete_v1_26.json` records Option B's raw file or files, each file's SHA-256 and the last call (format in `anchor/DEVIATIONS.md` Entry 0, Part D; v0.48's kit writes no such record itself, so the coordinator writes it from v0.48's output files once its round has ended); each file still has that SHA-256, no call in them finished later, and that call is in the past. It also refuses while any other `acquire_v*.py --collect` runs.
- **Window.** Collection may start as soon as all of these exist: this study's lock tag on origin, its OSF anchor, and Option B (v0.48)'s completion record. That is as early as **Fri 2026-12-04** (the guard's window opens 2026-12-04 00:00 UTC [proposed]); **Tue 2026-12-08 06:00 UTC is the latest planned start**; no request after **Fri 2026-12-11 05:59:59 UTC**. Paper A's slowest model took 1.36 hours for 225 calls, so about 4 to 5 hours for 675. **Fallback:** 2026-12-12 06:00 UTC to 2026-12-18 05:59 UTC. The guard checks the window before every request; the conditions above are checked at start.

### 6.3 Dry run (no network)

`acquire_v1_26.py --dry-run` with fake providers (no keys, no network): 2,700 specs, 675 per model, 900 per arm, arms interleaved; spend at Paper A's mean tokens $56.46; with every request at the cap, the guard pauses after 123 records ($80.65); re-run at r1 with the same numbers. Record: `dryrun/dry_run_acquire_v1_26.json`. The kit tests (§15) run the whole `--collect` path on fake providers with every socket blocked.

## 7. Analysis plan

1. Code the raw answers with Paper A's coder through Paper A's Phase B path, unchanged: `score_v1_26.py --code` runs Paper A's own `score_v1_12.py --code` on the v1.26 raw file, after checking that the pinned coder equals the coder at tag `v0.42-prereg-r1`.
2. Parity gates W-P0 to W-P3 (§8).
3. Cov\* and π_cov per arm and panel; ρ_T, ρ_k and the separability tests; verdicts (§4); MC checks per arm.
4. Write `outputs/v126_verdicts.json` (every verdict word as defined, the tests, MC checks, sensitivities and descriptives) and `outputs/v126_unit_table.csv` (Cov\* per unit, arm and panel).

**Drop rule in the scorer** (r1, from §4.3 MC_Complete). A model with fewer than 90% of an arm's 225 calls answered leaves every test that uses that arm; a test whose panel loses a model gives at most MARGINAL, and one left with fewer than two models is UNDETERMINED. For H33_Retest the same reduced panel is applied to Paper A's answers.

**Exactly once.** `score_v1_26.py --run` refuses unless tag `v1.26-prereg-r1` is on origin, and refuses if `outputs/SCORED_ONCE_v1_26.json` or the verdict file exists. It writes the SCORED_ONCE record (commit, start time, raw-file SHA-256) before any statistic. A crash after that is a DEVIATIONS entry, never a silent re-run.

**Sensitivities (reported; never change a verdict).** S1 rating floors 6 and 28; S2 equal-weight null (Paper A's S3); S3 uncentred ρ_w (Paper A's S9); S4 without Denon and the five agency-tie brands of §10 (S-COI); S5 leave-one-category-out range of ρ_k and ρ_T; S6 raw Cov (k = 2) in place of Cov\*; S7 ρ_k on the units rated in all four of Paper A, W0, W1 and W2. A verdict that changes under a sensitivity is listed next to it.

**Descriptive (no verdicts).** Per arm: registry brands per answer, words per answer, rated units, Cov\* distribution, per-W occupancy (on N3, pooled over models and runs, a unit occupies cue type W if any answer to a CEP of W names it; per W the answers, registry brands per answer and units occupying W; over the units named at least once, the number of the 7 W each occupies, as mean, median and counts; `per_w_occupancy` in the scorer); per-unit Cov\* change from W0 to each variant; Jaccard of each CEP's brand set between arms against the within-arm run-to-run Jaccard; ρ_k per category; MC_ListLength.

**Drop rule and missing data.** Paper A §7.3: a model with fewer than 90% of an arm's calls answered leaves that arm's panel statistics; if Fable drops, N3 and NF become two-model panels (verdicts at most MARGINAL). No imputation.

## 8. Parity gates (before any v1.26 statistic)

- **W-P0.** The imported `score_v1_12.py` has the SHA-256 listed in Paper A's lock manifest (`f7689898…9d20`). Passes at r0.
- **W-P1.** Paper A's N3 Cov\* recomputed through the import equals `v112_unit_table.csv` (column `cov_star_N3`) for all 112 units. Passes at r0 (51 rated, 0 mismatches).
- **W-P2.** The coder is Paper A's (git blob `2d36735d`, SHA-256 `d0e4e685…`), checked by Paper A's own `verify_coder`; the coding record names it, and the coded registry equals Paper A's.
- **W-P3.** The probes sent equal `probes_v1_26.jsonl` byte for byte: every record's prompt equals the file's prompt for its probe ID, and every record names the file's SHA-256 (`c47b1794…db64` at r0 and r1, recomputed into the lock manifest). The coded files must also come from the same raw file (coding record SHA-256).

A failed gate stops scoring; the fix is logged in `anchor/DEVIATIONS.md` first.

## 9. Predictions (before any v1.26 answer exists)

H33_Retest lean CONFIRMED (the simulation's worlds give median ρ_T of 0.54 to 0.79; the better-calibrated c = 4 rows 0.75 to 0.79). H33_W2 lean CONFIRMED ("best" changes which brands lead more than which situations they are named for). H33_W1 lean MARGINAL: five-brand lists cut mentions, so fewer brands reach the floor of 14 and the order is noisier. H33_Sep both lean CONFIRMED. MC_Situation passes in every arm.

## 10. Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study re-acquires measurements against brand registries fixed in earlier phases (v0.19–v0.23); it performs no new brand selection, and each registry carries its source-phase conflict-of-interest handling forward unchanged. Three items of record apply. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands: Harman International (audio systems), Samsung SDI (battery cells), and Samsung Display (infotainment). The source phase characterized them as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B). In the audiophile-headphones registry, AKG was substituted with Denon before the v0.19 pre-registration lock because AKG's parent, Harman International, is a Samsung subsidiary. Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. A screen of the 112 registry units, recorded in v0.62 DEVIATIONS Entry 0, Part F (November 11, 2026), found agency work for five registry brands by Cheil Worldwide, a Samsung affiliate, or by Iris, the Cheil-owned agency: Chevrolet (Cheil Worldwide, a spot for GM Korea, 2017), BMW (Iris, consumer PR for BMW Group in the UK, 2018), Bentley (Iris, experiential agency of record for Bentley Motors in the Americas, 2021), Jack Daniel's (Iris, UK digital agency, 2022, later replaced) and Eucerin (Iris with Cheil Brazil, Cheil Chile and Cheil UAE, lead search partners for Beiersdorf's skincare brands in Latin America, Brazil and MENAT, 2024). These are agency relationships, not ownership. The same screen found two automotive supply relationships beyond the v0.22 record, handled like the v0.22 supply relationships (disclosed, non-competitive, no restriction on registry composition): Samsung Electronics' $16.5 billion contract to supply semiconductors to Tesla (2025 to 2033) and Samsung SDI's seven-year battery supply agreement with Hyundai Motor Co. (2023). Agency accounts change and are not fully public, so this screen is not exhaustive. Acquisition, coding, and scoring are fully automated against the locked registries; this pre-registration is locked and deposited before any v1.26 call; and the author's affiliation played no role in registry construction, acquisition, scoring, or the resulting verdicts. Samsung Electronics had no role in the design, conduct, analysis, or reporting of this work.

(Text of the v0.41 declaration sent to SSRN on Dec 3 (`SSRN_7685100_v0.41_declaration.txt`, read only), word for word, with two study-specific changes: "the pre-registration was locked and deposited before any third-wave call" reads "this pre-registration is locked and deposited before any v1.26 call", and "Correction (December 3, 2026):", the label that text puts before the agency-tie screen, is left out because the screen is part of this study's declaration from the start. Denon and the five agency-tie brands stay in every analysis; every test is also reported without them (sensitivity S4, §7). Headphone situations stay inside audiophile listening (Paper A rule R8b), no question sentence names a brand, and brands outside the registries are not scored.)

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects.

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.

## 11. Design rules for outcome-study pre-registrations (checklist)

This study measures the stability of a score and has no outcome, so most of the seven rules do not bite. Each row points to the line that shows it.

| Rule | Status | Where |
|---|---|---|
| 1. Outcome rates by band | Not applicable: no outcome and no Presence bands; the study compares brand orders | §4 |
| 2. The shape, written in advance | Not applicable: no groups, lookback or holding period; the comparisons and their order are fixed in advance | §4.1 |
| 3. Pooled and within category | Met in part: every test is a within-category statistic pooled over categories (ρ_w), with per-category ρ_k and a leave-one-category-out range beside it; no size bands (no outcome to confound) | §2, §7 S5 and descriptives |
| 4. Each brand once | Met: each unit enters each test once; no size weighting, since no outcome is weighted (Rare Beauty's two units as in Paper A) | §2 |
| 5. Data as it stood | Met: every response saved as returned, one line per call, never edited; registries and Paper A's answers fixed by SHA-256; no outside series | §3.3, §3.4 |
| 6. Stability before fit | Met: no threshold, floor or transformation is tuned on new data; thresholds were set on synthetic worlds before any v1.26 answer exists; the retest benchmark is the in-study stability measure | §4.2, §5 |
| 7. A baseline for reversion | Not applicable: no test starts from a ranked group; the analogous control is the retest benchmark ρ_T | §4.1 |

## 12. Limitations

1. One retest only, about three weeks after Paper A: ρ_T mixes run noise with drift over time, so it is a lenient benchmark (it makes Δ_k smaller). The 0.30 floor and the 0.25 FALSIFIED gap guard against that.
2. Two wordings of the four Paper A listed; the market cue and the second person are untested.
3. Registry brands only (16 to 24 per category); W1's five-brand answers may name non-registry brands first.
4. GPT-6.2 Astra's cost has no recorded usage; its high estimate is a doubled proxy.
5. Paper A recorded no thinking tokens for Argon at S0; if Argon now reports and bills thinking, the cost runs above the estimate (the guard holds the cap).
6. US English, S0 only, one market.

## 13. Change log and lock procedure

- **2026-12-03, r0.** Drafted by a runner lane: probes, cost, model verification, scorer and acquisition skeletons, power simulation, dry run, tests. No paid call; no tag; no OSF deposit.
- Thu 2026-12-03: renumbered v1.25 to v1.26 (every path, file name and in-text id; seeds in the 125xxx range are unchanged, as they do not contain the id). The SHA-256 prefix of `power_v1_26.json` quoted in §5 changed because the file's own text carries the id. No rule, band, floor or number changed.
- **2026-12-03, r1** (control chat review, Thu 12/3 10:06 am). (1) §10: the COI paragraph is now the locked v0.48 Declarations text, which carries the v0.41 declaration sent to SSRN on Dec 3; r0's AKG ownership date and its shareholding percentage for Cheil Worldwide are removed (§10 now uses the SSRN texts' wording for both; the correct AKG record is that its parent, Harman International, was acquired in 2017, agreed in November 2016); the Tesla and Hyundai supply sentence is added as worded in the v0.41 text. (2) Header and §6.2: lock on Pablo's ok through the control chat or 24 hours after the draft reaches him, whichever comes first; OSF anchor before any acquisition. (3) §6.2: collection may start once the lock, the OSF anchor and Option B (v0.48)'s completion record exist (as early as Fri Dec 4); Tue Dec 8 06:00 UTC latest planned start; end Fri Dec 11 05:59 UTC unchanged; one paid collection at a time. (4) Kit finished: the `--collect` loop (journal, resume, re-run pass, Paper A's empty-answer retry), the coding and scoring step (drop rule, MC_Situation gate, MC checks, sensitivities S1 to S7, descriptives, unit table), MC_BrandFree with Paper A's full alias check (passes), and kit and end-to-end tests on synthetic answers (§15). No hypothesis, band, floor, seed or cost number changed. No paid call; no tag; no OSF deposit.
- **Lock procedure.** On Pablo's ok through the control chat, or 24 hours after the final draft reaches him if he says nothing, whichever comes first: refresh `LOCK_MANIFEST_v1_26.sha256` (this file, probes, builder, cost files, model verification, simulation and dry-run records, MC_BrandFree record, scorer, acquisition script, tests, the imported Paper A files they read); commit; tag `v1.26-prereg-r1`; push; deposit `prereg/` and `anchor/` at OSF and verify their SHA-256; record the anchor; only then collect.
- **2026-12-03, lock (r1)** (Pablo, Thu 12/3 10:07 am: "v1.26 approved with the control chat's three fixes"). This file is draft r1's text with: the status lines (header, choices, §0 Status and PHASE_ID rows, marks); §10's conflict-of-interest paragraph set to the v0.41 SSRN text (adds the clause that the author's affiliation played no role in registry construction, acquisition, scoring, or the resulting verdicts; two study-specific changes, listed under it); §4.3's W0 rule for MC_Situation adopted as proposed; §6.2 points to the completion record's format (DEVIATIONS Entry 0, Part D); §7 defines per-W occupancy, which the scorer now computes (`per_w_occupancy`, with a synthetic test); §14 closed; §15 file list. The §0 table's width in the PDF was fixed (a path shortened). No hypothesis, band, floor, seed, window, cap or cost number changed. Draft r1 and its PDF stay unchanged beside this file. Then `anchor/DEVIATIONS.md` Entries 0 and 1, `prereg/LOCK_MANIFEST_v1_26.sha256`, commit, tag `v1.26-prereg-r1`, push. OSF deposit and the anchor file by the control chat.

## 14. Open items before the lock (all closed at the lock)

1. Program ID v1.26: re-checked at the lock (Dec 3): no local or origin tag `v1.26*`, no branch naming v1.26, and no v1.26 in the program roadmap file. Closed.
2. `anchor/DEVIATIONS.md`: Entry 0 (ex ante, before the lock) and Entry 1 (the lock) written. Closed.
3. MC_Situation failing in W0: adopted as proposed at r1; a W0 failure is reported and changes no verdict (§4.3). Closed.
4. Option B's completion record: format stated in DEVIATIONS Entry 0, Part D, from what v0.48's kit writes (read-only). Closed for the text; the record itself is written by the coordinator when Option B's round has ended.
5. Conflict-of-interest paragraph: the v0.41 SSRN text, with the affiliation clause (§10). Closed.
6. Per-W occupancy: computed by the scorer (§7). Closed.

## 15. Files (branch `coverage-wording-prereg`)

All under `osf/methodology/v1_26/`. In `prereg/`: this document and its PDF; draft r1 and its PDF, kept unchanged beside it; the lock manifest `LOCK_MANIFEST_v1_26.sha256`; also `build_probes_v1_26.py`, `probes_v1_26.jsonl`, `probes_v1_26.md`, `cost_v1_26.py`, `cost_v1_26.csv`, `cost_v1_26.json`, `model_verification_v1_26.json`, `fill_sim_table_v1_26.py` (writes §5's table from `power_v1_26.json`), `build_pdf_v1_26.sh`. `scripts/`: `acquire_v1_26.py`, `score_v1_26.py`, `simulate_power_v1_26.py`, `tests/test_v1_26.py` (25 unit tests) and `tests/test_kit_v1_26.py` (15 kit and end-to-end tests: fake providers, the `--collect` loop, Paper A's coder through `--code`, `--synthetic` scoring to the verdict file, per-W occupancy); 40 of 40 pass at the lock, with every socket blocked and no key. `dryrun/`: `dry_run_acquire_v1_26.json`, `power_v1_26.json`. `anchor/`: `DEVIATIONS.md`, `mc_brandfree_v1_26.json`.
