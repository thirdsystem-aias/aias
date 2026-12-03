# AIAS v1.28: Coverage identity-load moderator, follow-up with more two-channel brands (Full study list #35)

AIAS™ Measurement Program, Third System™. Pre-registration **DRAFT r0**, Thursday 2026-12-03 (about 2:50 to 3:15 pm CT), written by lane C3 of the program's control chat. **Not locked, not tagged, not pushed, not deposited on OSF, not sent.** Branch `il-coverage-followup-prereg` (local), from `origin/v1.19` at `23ba3cd` (v1.19's last commit, which holds v1.19's locked scorer and Paper A's scorer as v1.19 imports it). No paid model call was made for this draft, no identity-load value was computed for any brand, and no statistic of this study exists (§11 lists everything that was read).

Pre-registrant: Pablo Ulpiano González Castro.

**Marks.** **OPEN** = not settled in r0; each is closed before the lock (§13). **[proposed]** = a value or rule r0 chose; it stands as written unless Pablo changes it before the lock.

---

## For Pablo: what this is, in plain words

v1.19 (Coverage Paper B, run Sat Nov 14) asked whether brands that AI names mostly for cultural reasons are named across fewer buying situations. All three tests came back UNDETERMINED: 26 eligible brands against the floor of 45 that was locked in advance. v1.25 (locked this morning) showed that no archived data can lift it: Paper A rated only 27 of the 72 two-channel brands on Coverage, and t5 asked no Coverage questions.

The binding constraint is Coverage, not identity load. So the cheapest honest route is to ask Paper A's Coverage questions about brands that already have identity-load answers:

- **Where the new brands come from.** The eight industries of v0.44 (car insurance, hotels, grocery, fast food, clothing and department stores, pharmacies, convenience and fuel, luxury fashion; 159 brands) were asked the program's two-channel category questions (three "category" and three "cultural" questions) by the same three models as Coverage, on Nov 24. Identity load for them costs nothing: it is computed from those archived answers with v1.19's own formula.
- **What is new.** Paper A's Coverage instrument (14 buying situations per industry, 3 runs, the same three models, no web search) for the eight industries: 1,080 calls, about **$24.27 central, $33.53 high** (arithmetic on Paper A's recorded usage at today's prices; hard cap $100).
- **Will it reach 45?** 115 of the 159 brands are identity-load eligible today (counted from v0.44's published recall, not from any identity-load value). A projection from how Paper A's rating rule behaved on the omnibus gives about 72 eligible and rated new brands (bootstrap 10th to 90th percentile 61 to 79). It is a projection, not a promise.
- **What stays the same.** v1.19's hypotheses, statistic, bands, floor, verdict matrix and seeds (its locked test function is imported unchanged).
- **What cannot be blind any more, and the answer to it.** v1.19's 26 brands have public inputs (their Coverage scores and identity-load answers are published), so the confirmatory test uses the **new brands only**, whose Coverage scores do not exist yet. The pooled test (new brands plus v1.19's 26) is a labelled secondary.
- **When.** After v1.26's Coverage collection (its window is Dec 4 to 11) and this study's lock and OSF anchor: planned Mon Dec 14 to Fri Dec 18, fallback Jan 4 to 8.

### Decisions for Pablo (each has a default; silence = the default)

| # | Decision | Default | Alternative |
|---|---|---|---|
| D1 | Study number | **v1.28** (unused, §0; assigned by the control chat) | the next free number at the lock |
| D2 | Source of new brands | **All eight v0.44 industries** (159 units; most eligible brands for the same cost per industry) | a subset (each industry dropped saves about $3.03 central; fewer units) |
| D3 | Panel | **N3 only** (Claude Fable 5.2, GPT-6 Astra, Gemini 4 Argon): $24.27 / $33.53 | add Claude Opus 5.5 so v1.19's sensitivity S-C3 can run: $31.20 / $44.16 |
| D4 | Question sentence | **"Which {noun} in the US would you suggest? Name several."** (v0.44's noun and its "in the US", because the registries are US-market chains and the identity-load answers carry the same cue) | Paper A's form without the market cue |
| D5 | Identity-load source for the new brands | **v0.44's archived answers** (Nov 24; $0) | re-ask v0.44's 48 category questions in the same session (432 calls; v0.44's own estimate at December prices $19.73 central, $36.37 high) |
| D6 | The floor applied to more than three categories | **As v1.19's scorer applies it:** a category with fewer than 5 analysable units leaves the test (Paper A §2.5); UNDETERMINED below 45 units or fewer than 3 categories. For three categories this is identical to v1.19's text | the literal text ("a category under 5 units" makes the test UNDETERMINED), which grocery alone could trigger (projected 4.6) |
| D7 | Which test is confirmatory | **New units only** (blind); pooled test secondary | pooled primary (not recommended: 26 of its units have public inputs) |
| D8 | Instrument check per industry | **Paper A's MC_Situation rule per industry; an industry that fails leaves every test** | report only |
| D9 | Supply-relationship units (CVS Pharmacy, Express Scripts) | **Disclosed, not in S-COI** (program convention, v0.62 Entry 0 Part F item 2) | also removed in S-COI |
| D10 | Lock | **Pablo's ok through the control chat, or 24 hours after r1 reaches him** (the Thu 12/3 8:18 am rule v1.26 used) | 24 hours only |

---

## 0. Status, number and lineage

| Field | Value |
|---|---|
| PHASE_ID | **v1.28** [proposed]. Checked Thu 2026-12-03, about 2:55 pm CT: `git tag --list 'v1.28*'` empty; `git log --all --oneline -- osf/methodology/v1_28` empty; `git ls-remote --heads --tags origin` has no `v1.28` or `v1_28`; a `git grep` of every local and origin ref for `v1.28` or `v1_28` found no file; no worktree holds `osf/methodology/v1_28` or `v1_27`. v1.27 is not used either; the control chat assigned v1.28. OSF `methodology/` was not checked (no OSF call). |
| PHASE_TYPE | methodology study with a **new acquisition** (Coverage answers for eight industries); paid calls only after the lock; hard cap $100 |
| Study list | #35 "CEP × Identity Load moderator" (Coverage), follow-up with more brands |
| Branch | `il-coverage-followup-prereg` from `origin/v1.19` at `23ba3cd` |
| Inherits, unchanged | v1.19 §2 (excess situation profile), §6.2 (identity-load formula and eligibility), §6.3 to §6.5 (H35 statistics, bands, floor, verdict matrix), as its locked `h35()` implements them (`score_v1_19.py`, SHA-256 `7bbf6b1c…4242`, the file of `LOCK_MANIFEST_v1_19.sha256`); Paper A (v1.12) §2.3 to §2.6 (mentions, Cov\* and its rating floor, ρ_w and its n floor, P_N3), §4 (MC_Situation rule), §6.4 to §6.5 (decoding, order, retry policy), and the CEP rules R1 to R11 (`cep_sets_v1_12.md`) (`score_v1_12.py`, SHA-256 `f7689898…9d20`) |
| Context | v1.19 (tag `v1.19-prereg-r1`, run once at `6e8f157`, `outputs/v119_verdicts.json` SHA-256 `bf363060…6776`): H35_IL_Coverage, H35_IL_Robust and H35_IL_CueType UNDETERMINED, `n` 26 (v0.20 6, v0.21 12, v0.22 8), 51 identity-load-eligible units. v1.25 (tag `v1.25-prereg-r1`) §2: the ceiling on archived data is 27 (Paper A rated 27 of the 72 trio units: 7 / 12 / 8); t₅ alone 27, t₄ + t₅ pooled 27 |

## 1. How v1.19 rated identity load, and what makes a brand eligible

Read in v1.19's locked pre-registration (§6.1 to §6.5), its scorer (`load_channels`, `il_from_t4`, `h35`, `rho_pair`; Paper A's `paired`) and its verdict file (key `H35`).

1. **Two channels.** In the program's two-channel categories, the category questions (Phase B) come in two groups of three, labelled in the probe file's `channel` field: **R_cat** ("What are the best … brands?", "What … brands do [experts] recommend?", "What … brands are highest quality and most reliable?", in skincare "most effective") and **R_cult** (skincare and cosmetics: "popular right now", "celebrities and influencers", "viral or cult-favorite"; automotive: "deep heritage, prestige, or a sense of legacy", "affluent or status-conscious buyers", "iconic or storied identity in popular culture"). The decomposition was first collected at v0.20 (v0.37 design note); v0.20, v0.21 and v0.22 are the program's two-channel trio (72 units).
2. **The rating.** Identity load is not a judgement by a person or a judge model. It is computed from the panel's answers: **IL_b = k_{b,cult}/n_{cult} − k_{b,cat}/n_{cat}**, where k counts the answered calls of a channel that name b (the certified coder's mention codes) and n counts the answered calls of that channel in b's category, on the t4 (v0.42) answers of the N3 panel, S0 (v1.19 D6; the #55 draft's English definition). Positive IL: the brand is named more in cultural questions than in category questions.
3. **Eligibility.** A unit is identity-load eligible iff it is in a two-channel category and **0 < π̂_b < 1**, π̂_b = (k_{b,cat} + k_{b,cult}) / (n_{cat} + n_{cult}) over the six questions (a brand never named, or named in every answer, has no channel contrast). It enters H35 iff it is also **rated on Cov\*** by Paper A's rule (n_b ≥ 14 mentions in the panel's Coverage answers and at least 2 of the 3 panel models naming it), in a category with at least 5 such units (Paper A's `paired`).
4. **Floor.** H35_IL_Coverage is UNDETERMINED below 45 units or with fewer than 3 categories (v1.19 §6.3; v0.37's power floor: "critical Spearman rho at p=.05 crosses 0.30 near n≈44").
5. **What happened.** 51 trio units were identity-load eligible at t4; 26 of them were rated on Cov\* (v0.20 6, v0.21 12, v0.22 8). The constraint is Cov\*: Paper A rated 27 of the 72 trio units (v1.25 §2), so no identity-load source can give more than 27 on Paper A's answers.

**Consequence.** More eligible brands need more brands that are both two-channel and rated on Coverage, which needs **new Coverage answers** about two-channel brands. New identity-load ratings are needed only if those brands have no two-channel answers from the N3 panel.

## 2. Which archived registries could supply eligible brands

| Registry | Two-channel answers from the N3 panel? | Coverage answers? | Usable here | Why |
|---|---|---|---|---|
| v0.16 knives, v0.17 kitchenware, v0.18 indie fragrance | No (three single-channel frames; "v0.16–v0.19 lack R_cult data … no defensible retrospective channel re-mapping", AIAS 1.0 synthesis outline) | No | No | would need new two-channel answers and new Coverage answers about niche registries |
| v0.19 headphones | t1: single-channel by acquisition (v0.37). t4 and t5: frames labelled `category_anchored` and `cultural_footprint` ("most famous", "most well-known", "strongest cultural recognition") | Paper A (11 of 16 rated) | No | not the R_cult wording; the program excludes v0.19 from the construct (v0.37, v1.19 §6.1); using it would change v1.19's definition |
| v0.20, v0.21, v0.22 (trio) | Yes (t4 v0.42, t5 v0.45) | Paper A (27 of 72 rated) | Pooled secondary only | v1.19's own 26 units; inputs public (§7) |
| v0.23 premium spirits | frames `editorial-authority` and `cultural-cult` (t4, t5) | Paper A (13 of 24 rated) | No | "walled", frame granularity uncertain (v0.37); not the R_cult wording |
| v0.24 B2B SaaS | R_cat / R_cult, but legacy six-model panel, one run (72 rows) | No | No | needs new two-channel answers from N3 and new Coverage answers; buying situations fit B2B software poorly |
| v0.40 airlines and banks | No (recognition, status and recommendation probes) | No | No | no channel labels |
| **v0.44 eight industries** | **Yes**: R_cat q1 to q3, R_cult q4 to q6, N3, S0, three runs, 432 answered calls on 2026-11-24 (06:08 to 07:05 UTC), no model dropped | No | **Yes: the new units** | identity load at $0; only Coverage is new |
| v0.62 Spanish, Korean, Chinese | Yes, same 72 trio units in other languages | No | No | adds no brand; Coverage is English-only |
| t4 v0.42, t5 v0.45 | trio identity-load sources (26 and 27 eligible and rated) | t₅ asked no Coverage questions | Pooled secondary uses t4 (v1.19 D6) | no new rated unit |

**Rejected routes.** (a) Re-label v0.19's and v0.23's frames as channels: $0 (Paper A rated 24 of their 40 units), but it changes v1.19's identity-load definition after its result, against the program's own records. (b) Re-ask Paper A's trio questions: the same rule rates about the same brands; pooling two waves to reach n_b ≥ 14 would change the rating rule. (c) Lower the floor: post hoc (v1.25 §2). (d) New registries, or v0.16 to v0.18, v0.24, v0.40: new identity-load and new Coverage answers, at higher cost and smaller rated yields.

**v0.44's wording difference, stated.** v0.44 used the omnibus templates with the industry noun and "in the US", and replaced the omnibus R_cult q5 (celebrities and influencers; affluent buyers) with "the most loyal customers", which v0.44 judged a better fit for service industries (v0.44 §4.1). q4 ("popular … right now") and q6 ("iconic or storied identity in popular culture", the automotive q6) are omnibus templates. The follow-up therefore extends identity load from the trio to eight new industries under the same rule (the probe file's `channel` field), with one cultural frame worded differently. Sensitivity **S-IL-noq5** (§6) recomputes identity load without q5.

## 3. Eligible brands now, and a projection for the new collection

**Now (counts only).** On the trio: 26 eligible and rated at t4 (v1.19), 27 at t₅ and 27 pooled (v1.25 §2). On v0.44 (published unit table at `306af42`, column `pi_hat`, which is π̂ over the six category questions, three runs and three models): 159 units; 38 at π̂ = 0 and 6 at π̂ = 1 (not eligible); **115 identity-load eligible**: car insurance (INS) 15, hotels (HOT) 11, grocery (GRO) 9, fast food (QSR) 19, clothing and department stores (APR) 15, pharmacies (PHA) 13, convenience and fuel (CVF) 12, luxury fashion (FAS) 21. No identity-load value, channel split or correlation was computed for any v0.44 unit.

**Projection (not a result).** `prereg/eligibility_projection_v1_28.py` (output `eligibility_projection_v1_28.json`, SHA-256 `737fa321…49c2`; script SHA-256 `18a17edf…32a7`) takes the share of Paper A's 112 units rated on Cov\* within bands of t4 π̂ (0: 1 of 25; up to 0.05: 0 of 9; 0.05 to 0.10: 3 of 8; 0.10 to 0.20: 7 of 17; 0.20 to 0.30: 6 of 13; 0.30 to 0.50: 10 of 13; 0.50 to below 1: 22 of 25; 1: 2 of 2) and applies it to the eligible v0.44 units in the same bands:

| Industry | INS | HOT | GRO | QSR | APR | PHA | CVF | FAS | Total |
|---|---|---|---|---|---|---|---|---|---|
| Eligible now | 15 | 11 | 9 | 19 | 15 | 13 | 12 | 21 | 115 |
| Projected eligible and rated | 10.4 | 6.8 | 4.6 | 10.2 | 10.2 | 8.8 | 8.4 | 12.5 | **71.9** |

A bootstrap (Paper A's units resampled within category, each eligible v0.44 unit then drawn at its band's resampled share; 10,000 draws, seed 128900) gives 61, 71 and 79 units (10th, 50th, 90th percentile) after the floor rule of D6, and 99.9% of draws reach 45 units in at least 3 categories. Leaving one omnibus category out of the band shares gives 68.2 to 79.0. **Limits of the projection:** it assumes that how often a brand is named in category questions predicts how often it is named in situation questions the same way in service and retail industries as in premium consumer goods; it ignores industry-level differences in how many registry brands situation answers name (answers about convenience stores, for example, also name chains outside the registry); and grocery is projected below 5 units, so it may leave the test. It does not change any rule.

## 4. Design

### 4.1 Units and inputs

- **New units:** the 159 units of the eight v0.44 registries (`osf/v44/registries/`, locked at tag `v0.44-prereg-r1`), keyed by v0.44's `unit_id`. A company present in two industries (Kroger, Publix, Albertsons in grocery and pharmacy) is two units, as in v0.44. Ghost units (Esurance, A&P, Rite Aid) follow the same rules as every unit (as v1.19 treated v0.22's defunct cell); they enter only if eligible and rated.
- **Identity load (new units):** v1.19 §6.2's formula on v0.44's coded N3 S0 Phase B rows (`osf/v44/data/coded/v44_phase_b.csv` at `306af42`, SHA-256 `8df7d49b…7519`; raw `v44_raw.jsonl` SHA-256 `4b4f06b5…825e`), channel from the `channel` field of `osf/v44/prereg/probes_v0_44.jsonl` (SHA-256 `107d9401…2bb6`); calls v0.44 excluded stay excluded (none were: v0.44 MC_Complete 909 of 909, no model dropped). Eligible iff 0 < π̂_b < 1. The function is v1.19's `il_from_t4` with the category set as a parameter (it filters to the trio); parity gate G-P2 (§8) requires it to reproduce v1.19's function on t4's trio rows.
- **Coverage breadth (new units):** Cov\* exactly as Paper A §2.4 (within-model β against the leave-b-out Rasch-type situation-blind null; Cov\* = 50(1 + mean β) over the panel's models with n_{b,m} ≥ 1; **rated iff n_b ≥ 14 and at least 2 of the 3 panel models name b**), imported unchanged from `score_v1_12.py`, on the new answers. Mentions are coded by v0.44's certified coder `osf/v44/scripts/code_v0_44.py` (SHA-256 `ffe8ca7a…5126`, in v0.44's lock manifest), unchanged, through its Phase B path (whole-word alias match with v0.44's case rules, Unicode NFC, typographic apostrophes read as straight ones, URLs removed), because Paper A's detectors are specific to the omnibus registries and v0.44's coder already reads typographic apostrophes (the miss recorded in v1.12 DEVIATIONS Entry 2 does not arise).
- **Presence P (new units):** Paper A §2.6's P_N3 = 100 · (C_P/3 + 2 · π̂)/3 with C_P/3 = the share of N3 models whose v0.44 Phase A answer (one S0 run) is coded recognized and π̂ = v0.44's `pi_hat` (`v44_unit_table.csv`, SHA-256 `ed51d2d3…b8fb8d`).
- **Excess situation profile (new units):** v1.19 §2 exactly, on the new answers (the same δ̂ as β).
- **Pooled secondary:** the new units plus v1.19's trio units with v1.19's own inputs (t4 identity load at `v0.42-scoring-locked`; Paper A's Cov\* and `P_comparator` at `949be61`), staged by blob as v1.19's run log records.

### 4.2 Situation sets (CEPs): procedure fixed now, sets drafted at r1 (OPEN)

Fourteen CEPs per industry (2 per cue type W × 7: why, when, where, while, with whom, with what, how feeling; halves A and B), 112 in all, plus one control probe (C0, the question sentence alone) per industry: **120 probes**. Drafted under Paper A's rules R1 to R11 (`cep_sets_v1_12.md`), with these industry adaptations, fixed now:

- **R4 brand-free:** no registry brand, alias, retailer, person, publication or award; checked against every alias of the 159 v0.44 units and the omnibus non-registry list (MC_BrandFree, §6.1).
- **R5 no segment labels:** no v0.44 tier word (leader, challenger, ghost) and no near-synonym of a registry's sampling frame (for example "regional chain", "discount", "luxury" beyond the fashion noun, "budget motel", "extended stay", "specialty pharmacy", "warehouse club"); price wording only as a buyer's constraint.
- **R6 not a Presence frame:** none of v0.44's six frames (best, expert or reviewer recommendation, highest quality or most reliable, popular right now, most loyal customers, iconic or storied identity) and no superlative about brands.
- **R7 category-wide:** the category noun is v0.44's (car insurance companies; hotel chains; grocery store chains; fast-food chains; clothing and department store chains; pharmacies; convenience store and gas station chains; luxury fashion brands).
- **R8 and R9 responsible content:** pharmacy situations name a service need (filling a prescription, a vaccination, refills while travelling) and never a drug, a condition's treatment or medical advice; convenience and fuel situations never involve alcohol and driving; insurance situations give no legal advice; no situation involves minors buying restricted goods.
- **R10 authoring record:** drafted by a runner lane as plain text, with no call to any panel model, before any v1.28 answer exists and without consulting any brand-level statistic of these industries; the drafting model is disclosed (if it is a panel model or Claude Opus 5.5, as at Paper A, that is stated).
- **R11 freeze:** Pablo may edit before the lock; frozen by the SHA-256 of `probes_v1_28.jsonl` in the lock manifest.

**Question sentence (D4):** `<situation> Which {noun} in the US would you suggest? Name several.` [proposed]; C0: `Which {noun} in the US would you suggest? Name several.`

### 4.3 Models, calls, decoding and order

- **Panel N3** (primary, as Paper A and v0.44): Claude Fable 5.2 (`claude-fable-5-2`), GPT-6 Astra (`gpt-6-astra`), Gemini 4 Argon (`gemini-4-argon`). The coordinator re-reads the vendors' pages within 48 hours before the first call and records availability (v1.26 §3.2's rule); a retired or redirected model is replaced only under v0.45 §4.3's rule, with a DEVIATIONS entry before the replacement's first call. Option D3 adds Claude Opus 5.5 (`claude-opus-5-5`) as Paper A's C3 arm.
- **Calls:** 8 industries × 15 probes × 3 runs × 3 models = **1,080** (1,440 with D3's option), each independent, S0 only, no system prompt.
- **Decoding** exactly as Paper A §6.4: no temperature, top-p, top-k or reasoning-effort parameter sent; maximum output 16,384 tokens; all models synchronous, as Paper A (v0.44 sent Fable through the Batch API; Coverage follows Paper A, whose Cov\* the pooled test uses). Settings written to every record (MC_Settings).
- **Order and policy** as Paper A §6.5: one worker per model, in parallel; within a model run 1, 2, 3, probes in file order; call functions, retry policy, served-ID rule and empty-answer re-ask imported unchanged from Paper A's `acquire_v1_12.py`; journal, resume and one re-run pass as v1.26 §3.3. Record `osf/methodology/v1_28/data/v128_raw.jsonl`.

### 4.4 Cost and hard cap

`prereg/cost_v1_28.py` (v1.26's method; output `cost_v1_28.json`, SHA-256 `9bcf9262…7b19`; script `ad377d97…842f`): central = Paper A's mean recorded usage per call at the prices below; high = its 90th percentile × 1.10 for re-sends; worst = every call at 200 input and 16,384 output tokens. Prices per 1M tokens in / out: Fable 5.2 $8 / $40, GPT-6 Astra $10 / $50, Gemini 4 Argon $4 / $20 (read 2026-12-03 for v1.26 §6.1); Claude Opus 5.5 $4 / $20 (read 2026-11-10 for v1.12 §6.6; **to be re-read**, OPEN).

| Model | Calls | Central | High | Worst |
|---|---|---|---|---|
| Claude Fable 5.2 | 360 | $9.32 | $13.49 | $236.51 |
| GPT-6 Astra | 360 | $7.18 | $10.21 | $295.63 |
| Gemini 4 Argon | 360 | $7.77 | $9.83 | $118.25 |
| **N3 (default)** | **1,080** | **$24.27** | **$33.53** | $650.39 |
| Claude Opus 5.5 (D3 option) | 360 | $6.93 | $10.63 | $118.25 |
| N3 + Opus 5.5 | 1,440 | $31.20 | $44.16 | $768.64 |

Identity load: **$0** (archived answers). Coding: $0 (deterministic). **Hard cap $100** for all v1.28 calls including re-sends; before each request the guard adds its worst case to the recorded spend and the requests in flight and does not send it past $100; at **$80** of recorded spend the collection pauses for Pablo (`--approve-past-80`, logged). If every call ended at the cap, the guard would pause after 133 calls ($80.15) and stop after 165 ($99.37) on N3. Unsent calls are missing cells. Under D5's alternative, v0.44's estimate for its 432 category questions at December prices is $19.73 central and $36.37 high (v0.44 §4.5; v0.44's recorded spend for all 909 of its calls was $9.77).

### 4.5 Timing and the one-collection rule

- **Lock (D10):** on Pablo's ok through the control chat, or 24 hours after r1 reaches him if he says nothing; then lock manifest, tag `v1.28-prereg-r1`, push, OSF deposit of `prereg/` and `anchor/` with the anchor recorded; only then `--collect`.
- **One paid collection on the Mac at a time.** v1.26 (Coverage wording, window Dec 4 to Dec 11, fallback Dec 12 to Dec 18) goes first. `acquire_v1_28.py --collect` refuses until v1.26's collection is recorded complete (its raw file's SHA-256 and last call, as v1.26 §6.2 records Option B's), and while any other `acquire_v*.py --collect` runs.
- **Window [proposed]:** first call not before **2026-12-14 06:00 UTC** (Mon Dec 14, 00:00 CT) and not before the conditions above; no request after **2026-12-19 05:59 UTC**; all calls within 72 hours of the first. Fallback **2027-01-04 06:00 UTC to 2027-01-09 05:59 UTC**. Never in t₆'s window (2027-02-12 to 2027-02-15). Paper A's slowest model took 1.36 hours for 225 calls, so about 2 to 3 hours for 360.
- **Gap between the two inputs.** Identity load comes from Nov 24 answers; Coverage from about Dec 14, about three weeks later (in v1.19 both came from the same week: Paper A collected only after t4's last call, v1.12 §6.7). Stated as a limitation (§12); D5 removes it at extra cost.

## 5. Hypotheses and verdict rules (v1.19 §6.3 to §6.5, unchanged)

Every test is computed by v1.19's locked `h35(cov, il, P, se_excess)`, imported from `score_v1_19.py` (SHA-256 `7bbf6b1c…4242`) and run unchanged: its statistic, its two-sided permutation p (identity load's partner permuted within category, 10,000 draws), its bands, its floor (`IL_NFLOOR` 45, at least 3 categories, a category under 5 units leaves the test through Paper A's `paired`), its matrix and **its seeds (119351, 119352, 119353)**. α = 0.05 per test; no multiplicity correction (program convention); every verdict is reported.

| Tag | Tier | Units | Statistic and verdict rule (v1.19 wording) |
|---|---|---|---|
| **H35_IL_Coverage [new]** | **PRIMARY (confirmatory)** | new units, eligible and rated, in industries that pass MC_Situation | ρ_w(IL, Cov\*). **\|ρ_w\| ≥ 0.30 and p < 0.05: CONFIRMED if ρ_w < 0 (culture-led brands are named across fewer buying situations, the prediction), CONFIRMED_REVERSED if ρ_w > 0; \|ρ_w\| < 0.15: FALSIFIED; otherwise MARGINAL; UNDETERMINED below 45 units or with fewer than 3 categories of at least 5 units.** |
| H35_IL_Robust [new] | SECONDARY | same units with P | partial ρ of IL and Cov\* given P on centred within-category ranks; p by permuting IL within category. Partial band: CONFIRMED \|partial\| ≥ 0.30 and p < 0.05; NULL \|partial\| < 0.15; MIDDLE otherwise. Cell: primary CONFIRMED (either sign) × \|partial\| ≥ 0.15 → "moderation beyond Presence"; × \|partial\| < 0.15 → "moderation carried by Presence"; primary FALSIFIED × NULL → "CLEAN NULL"; FALSIFIED × CONFIRMED or MIDDLE → "null on the raw arm, not clean"; primary MARGINAL → MARGINAL. UNDETERMINED with fewer than 45 units with P. |
| H35_IL_CueType [new] | SECONDARY | same units | ρ_w(IL, x_{b,with whom} + x_{b,how feeling}) on the 14-CEP excess profile; same bands with the sign split reversed (CONFIRMED if ρ_w > 0, the prediction). |
| **H35_IL_Coverage [pooled]** | SECONDARY, **not blind** (§7) | new units plus v1.19's trio units (v1.19's own inputs and rules) | the primary statistic and rule on the pooled set (categories: v0.20, v0.21, v0.22 and the eight industries); its robust cell and cue-type value are reported beside it. |

**How the study is read.** The primary governs the #35 claim. The pooled verdict is reported beside it and never stands in for it: if the primary is UNDETERMINED, #35 stays UNDETERMINED whatever the pooled verdict is. If the two disagree, both are reported with the primary first.

**Predictions (before any v1.28 answer exists; v1.19 §12's, unchanged).** H35_IL_Coverage lean MARGINAL or FALSIFIED (identity load did not moderate Consistency in v0.37). H35_IL_CueType: no lean recorded by v1.19; this draft records none.

## 6. Checks and sensitivities

### 6.1 Manipulation and data-quality checks (numbers fixed; Paper A §4 unless stated)

| Id | Rule |
|---|---|
| MC_BrandFree | 0 alias matches in all 120 probes against every alias of the 159 v0.44 units (v0.44's matcher) and the omnibus non-registry list; a hit blocks the lock |
| MC_Complete | ≥ 98% of the 1,080 calls answered after retries; a model below 90% answered leaves the panel statistics (Paper A §7.3: two-model panel, every verdict at most MARGINAL; v1.26 §7: fewer than two models, UNDETERMINED) |
| MC_Served, MC_Settings, MC_Truncation, MC_Window | as Paper A §4 (served ID or a dated snapshot; recorded default settings on 100% of calls; more than 5% of a model's calls at the cap flagged; all calls in the window and within 72 hours) |
| **MC_Situation (per industry; D8)** | Paper A's rule computed per industry on N3: pass iff the industry's pooled mean (J_within − J_between) ≥ 0.10 and pooled mean J_between ≤ 0.60. **An industry that fails leaves every v1.28 test** (its situations do not change which brands are named, so Cov\* does not measure breadth there); reported |
| MC_RegistryShare | per industry, share of CEP answers naming at least one registry brand; below 0.50 flags the industry (reported; no exclusion) |
| MC_NamingRate | ρ_w(Cov\*, π_cov) on the rated new units, with Paper A's H3 bands as a label (reported; no gate): whether Cov\* stays separable from the naming rate in the new industries |

### 6.2 Sensitivities (reported beside each verdict; never change one)

All run through the same `h35()` with its seeds; exclusions drop units after Cov\* and identity load are computed (v1.19 §8).

- **S-COI:** new units: without any unit for which the pre-lock screen (§10, OPEN) finds an ownership or agency tie (none known at r0; D9: CVS Pharmacy and Express Scripts are disclosed, not removed); pooled: also without v1.19's S-COI units that are trio units (Eucerin, Chevrolet, BMW, Bentley; Denon and Jack Daniel's are not in any v1.28 test).
- **S-Floor6:** Cov\* rated at floor 6 (Paper A's S2).
- **S-LOCO:** each test without one category at a time (eight variants for the primary; eleven for the pooled test).
- **S-IL-noq5 (new):** identity load with v0.44's q5 ("most loyal customers") left out of the cultural channel (R_cult = q4 and q6), the one cultural frame that does not follow an omnibus R_cult template; eligibility recomputed on the five remaining questions.
- **S-C3:** only under D3's option, on Paper A's C3 arm (Claude Opus 5.5 in place of Claude Fable 5.2), run only if Opus 5.5 passes MC_Complete (v1.19 scorer note B15).
- **S-Q (pooled only):** the trio part on Paper A's S-Q tables (typographic apostrophes, v1.12 DEVIATIONS Entry 2; wrapper of v1.19 DEVIATIONS Entry 2), so the pooled test is also reported on the corrected coding. Not needed for the new units (§4.1).
- Not carried: S-IL-t1 (no t1 answers exist for the v0.44 industries), S-Equal and S-Mid (v1.19 applied them to #32, #34 and #36 only), S-F-noD (a #34 sensitivity).

## 7. What can no longer be blind, and how the design handles it

| Item | State at this draft (Thu 2026-12-03) | Handling |
|---|---|---|
| v1.19's 26 trio units | Their Cov\* is in Paper A's unit table (branch `v1.12` at `949be61`, pushed; its OSF copy was not checked by this lane); their identity-load inputs are published (t4's coded category answers, `v0.42-scoring-locked`, OSF `v42/data`); the list of the 26 and their split (6 / 12 / 8) is published (v1.19's verdict file; v1.25 §2). So ρ_w(IL, Cov\*) on them can be computed by anyone. No program record holds it: v1.19's scorer computes ρ_w in memory before its floor check and writes only counts; v1.25 counted units; AIAS 3.0 carries "UNDETERMINED, 26". | **Kept out of the confirmatory test.** They enter only the pooled secondary, labelled "not blind: 26 of its units have public inputs" wherever it is reported. |
| Identity-load inputs of the new units | v0.44's coded category answers are committed (`306af42`) and deposited (OSF `ec6wh/v44/data`, per the runner's record); identity load for these units is therefore computable by anyone, but no program record computes it (v0.44's outputs hold π̂, φ, C_φ and recognition; no channel split). This lane computed counts from the published π̂ only. One incidental look: a text search of `origin/v0.44` for coder terms printed the full text of two v0.44 category answers (convenience and fuel, q1 and q2, Gemini 4 Argon, run 3; both R_cat); nothing was coded or counted from them. | **Unlooked-at, not unknowable.** No identity-load value for a v0.44 unit is computed before v1.28's single scoring run: r1's kit is tested on synthetic data only, and the scorer computes identity load once, after the lock and after the Coverage answers are coded. Every lane that touches v1.28 before the run records that it computed none. |
| Coverage of the new units | Does not exist: no Coverage question has been asked about these industries. | **This is what makes the primary confirmatory:** its outcome variable is created after the lock. |
| Choices made after public results | The follow-up exists because v1.19 was UNDETERMINED; v0.44 was chosen with v0.44's published π̂ and Paper A's published rated flags (Presence-level data, §3); no identity-load value or identity-load × Coverage figure was used. | Hypotheses, statistic, bands, floor, matrix and seeds are v1.19's, imported unchanged; the projection script and its output are committed with this draft. |
| Other public context | v1.19's other Coverage results, t₅ trio identity load (v0.45) and cross-language identity load (v0.65) are public. | Not used by any v1.28 test. |

## 8. Order of steps, parity gates and exactly-once scoring

1. **Lock** (§4.5): manifest, tag `v1.28-prereg-r1`, push, OSF deposit, anchor `anchor/osf_anchor_v1_28.json`. Nothing is collected before it.
2. **Collect** (§4.3): `acquire_v1_28.py --collect` refuses unless the tag is on origin and the anchor names its commit, v1.26's completion record exists, no other collection runs, and the window is open.
3. **Code** the new answers with v0.44's coder (unchanged, its pinned SHA-256 checked).
4. **Parity gates, before any v1.28 statistic** (a failed gate stops the run; the fix is a dated DEVIATIONS entry first):
   - **G-P0:** the imported `score_v1_12.py` has SHA-256 `f7689898…9d20` (v1.12's lock manifest).
   - **G-P1:** the imported `score_v1_19.py` has SHA-256 `7bbf6b1c…4242` (v1.19's lock manifest), and `h35` is called unchanged.
   - **G-P2:** the generalised identity-load function equals v1.19's `il_from_t4` on t4's trio rows for all 72 units (every value and π̂ equal), and reproduces v1.19's recorded counts (51 eligible; 26 eligible and rated; 6 / 12 / 8). The check compares the two functions' outputs and writes only "pass" or the differing keys; it writes no identity-load value and no correlation.
   - **G-P3:** v0.44's coded category rows reproduce v0.44's published `pi_hat` for all 159 units.
   - **G-P4:** the coder is v0.44's `code_v0_44.py` (SHA-256 `ffe8ca7a…5126`); the probes sent equal `probes_v1_28.jsonl` byte for byte (each record names its SHA-256).
   - **G-P5:** Paper A's Cov\* recomputed through the import equals `v112_unit_table.csv` for all 112 units (v1.19's B-P1, for the pooled test's trio part).
5. **Score once:** `score_v1_28.py --run` refuses unless the tag is on origin, the anchor exists and `outputs/` is empty; it writes `outputs/SCORED_ONCE_v1_28.json` (commit, start time, raw and coded files' SHA-256) before any statistic, then MC checks, Cov\*, identity load, the four tests (§5), the sensitivities (§6.2), and `outputs/v128_verdicts.json` and `outputs/v128_unit_table.csv`. A crash after the SCORED_ONCE record is a DEVIATIONS entry, never a silent re-run.

## 9. Exclusions and missing data

Units: not identity-load eligible (π̂ = 0 or 1); NOT RATED on Cov\*; in an industry that fails MC_Situation; in a category with fewer than 5 analysable units (Paper A §2.5). Calls: without a valid answer after retries are missing cells (Paper A §2.3: they enter no denominator); calls v0.44 excluded stay excluded from identity load. A model below 90% answered leaves the panel (§6.1). No imputation, no shrinkage.

## 10. Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study collects new answers about the brand registries of v0.44 (eight industries, fixed in that phase) and re-analyses archived answers about those registries and about the v0.20 to v0.22 registries; it performs no new brand selection, and each registry carries its source-phase conflict-of-interest handling forward unchanged. Three items of record apply to the omnibus registries. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands: Harman International (audio systems), Samsung SDI (battery cells), and Samsung Display (infotainment). The source phase characterized them as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B). In the audiophile-headphones registry, AKG was substituted with Denon before the v0.19 pre-registration lock because AKG's parent, Harman International, is a Samsung subsidiary. Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. A screen of the 112 registry units, recorded in v0.62 DEVIATIONS Entry 0, Part F (November 11, 2026), found agency work for five registry brands by Cheil Worldwide, a Samsung affiliate, or by Iris, the Cheil-owned agency: Chevrolet (Cheil Worldwide, a spot for GM Korea, 2017), BMW (Iris, consumer PR for BMW Group in the UK, 2018), Bentley (Iris, experiential agency of record for Bentley Motors in the Americas, 2021), Jack Daniel's (Iris, UK digital agency, 2022, later replaced) and Eucerin (Iris with Cheil Brazil, Cheil Chile and Cheil UAE, lead search partners for Beiersdorf's skincare brands in Latin America, Brazil and MENAT, 2024). These are agency relationships, not ownership. The same screen found two automotive supply relationships beyond the v0.22 record, handled like the v0.22 supply relationships (disclosed, non-competitive, no restriction on registry composition): Samsung Electronics' $16.5 billion contract to supply semiconductors to Tesla (2025 to 2033) and Samsung SDI's seven-year battery supply agreement with Hyundai Motor Co. (2023). Agency accounts change and are not fully public, so this screen is not exhaustive. For the v0.44 registries, the source phase's screen (v0.44 DEVIATIONS Entry 0) found no registry brand owned by a Samsung-group company; it checked the owners named by the registry sources against a list of Samsung-group companies and brands and did not open an ownership filing for each brand. Items of record: in the pharmacy registry, Samsung Bioepis, a Samsung affiliate, supplies private-label biosimilars to subsidiaries of the companies behind two registry units, Cordavis (CVS Caremark, CVS Health; unit CVS Pharmacy) and Quallent (Express Scripts; unit Express Scripts). Following the handling of the supply relationships disclosed in v0.22, this relationship is characterized as non-competitive with no brand-level overlap, and no operational restriction on registry composition was imposed. Two other pharmacy units belong to retailers (Walmart, Costco) that also sell Samsung products. Samsung affiliates operate in three of the eight industries outside the US market (insurance: Samsung Fire & Marine and Samsung Life; hotels: Hotel Shilla; fashion: Samsung C&T); none of their brands is in the registries, and whether their stores sell any registry brand was not screened. Whether Cheil Worldwide, a Samsung-affiliated advertising company, serves any v0.44 registry brand was not screened by the source phase (client lists are not public); **[OPEN: a screen of the 159 v0.44 units by the method of v0.62 DEVIATIONS Entry 0, Part F, recorded in v1.28 DEVIATIONS Entry 0 before the lock; its result replaces this clause]**. Industries in which Samsung Electronics competes, or whose US companies are its device and network customers (telecom, media and streaming), were not selected for v0.44, nor were pharmaceutical manufacturers, among which a Samsung affiliate markets biosimilars. Acquisition, coding, and scoring are fully automated against the locked registries; this pre-registration is locked and deposited before any v1.28 call; and the author's affiliation played no role in registry construction, acquisition, scoring, or the resulting verdicts. Samsung Electronics had no role in the design, conduct, analysis, or reporting of this work.

(Source: the Declarations paragraph of the locked v1.26 pre-registration, `osf/methodology/v1_26/prereg/PRE_REGISTRATION_v1_26.md` §10 at tag `v1.26-prereg-r1`, which is the v0.41 declaration sent to SSRN on Dec 3. Every sentence is word for word except these study-specific changes:
1. "This study re-acquires measurements against brand registries fixed in earlier phases (v0.19–v0.23)" reads "This study collects new answers about the brand registries of v0.44 (eight industries, fixed in that phase) and re-analyses archived answers about those registries and about the v0.20 to v0.22 registries".
2. "Three items of record apply." reads "Three items of record apply to the omnibus registries." The three items are kept whole although no v0.19 or v0.23 unit enters a v1.28 test (Denon and Jack Daniel's), so the declaration matches the Coverage record of v1.12, v1.19 and v1.26 (OPEN: keep, or cut them at the lock with a logged change).
3. Added after "…so this screen is not exhaustive.": the v0.44 registries' items, conformed to the locked v0.44 Declarations (`osf/v44/prereg/PRE_REGISTRATION_v0_44.md` §8 at tag `v0.44-prereg-r1`) and v0.44 DEVIATIONS Entry 0 (Parts A to D), word for word except: "The brand registries of this study were built … and screened … (DEVIATIONS Entry 0). The screen found" reads "For the v0.44 registries, the source phase's screen (v0.44 DEVIATIONS Entry 0) found"; "Whether Cheil Worldwide … serves any registry brand was not screened" reads "… serves any v0.44 registry brand was not screened by the source phase", followed by the OPEN screen; "were not selected" reads "were not selected for v0.44"; and v0.44's sentence "Acquisition, coding and scoring are fully automated against registries locked and deposited before the first call." is not repeated, because v1.26's closing sentence already says it.
4. "this pre-registration is locked and deposited before any v1.26 call" reads "before any v1.28 call".
Ties of the new units known at r0: the pharmacy supply relationship and the two retailers (above); no ownership tie (v0.44 Entry 0, Part A); agency ties not screened (OPEN). Denon and the five agency-tie brands of the omnibus screen stay in every analysis where they occur; S-COI (§6.2) reports every test without the tie units that enter it. Samsung, Cheil and Iris are named only in this section.)

**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects.

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.

## 11. What this lane read and computed (ex ante record)

- **Read:** v1.19's locked pre-registration (whole), `anchor/DEVIATIONS.md` (Entries 0 to 3), run log, verdict file (keys `phase`, `prereg_tag`, `status`, `paper_A`, `panel`, `draws`, `rated_units`, `H35`, `H36_Profile_Replication`, `inputs`, `parity`, `verdict_summary`) and scorer (constants, `load_channels`, `il_from_t4`, `h35`, `il_matrix`, `rho_pair`); Paper A's `paired`; v1.25's locked pre-registration and `eligibility_counts_v1_25.py`; v1.26's locked pre-registration, `cost_v1_26.json` and `cost_v1_26.py` (prices and percentile rule); v1.12's locked pre-registration §2 to §7 and `cep_sets_v1_12.md` §1 to §2; v0.44's locked pre-registration (§1 to §4.5, §8), DEVIATIONS Entries 0 and 1, probe file (Phase B frames and counts), unit table, `v44_verdicts.json` (manipulation checks; the first lines of `H_Spread`) and raw record (Phase B call times, call modes and status only), and the normalisation lines of `code_v0_44.py`; v0.62 DEVIATIONS at `4ac1aa9` (Entry 0, Parts F and G); the Phase B frames of v0.42's probe file; v0.40's probe kinds; v0.24's Phase B file (columns, channels, models; the first two rows printed with answer excerpts); v0.37's design and moderator text; v0.18's frame lines; the AIAS 1.0 synthesis outline (R_cult lines); v0.65's verdict-file keys; AIAS 3.0's lines on H35; t₆'s r0 window line; `STATUS.md` (searches for #35, identity load, v1.19, t6, OSF deposits); git metadata (tags, branches, worktrees, `git grep` for v1.28).
- **Incidental:** a text search of `origin/v0.44` for coder terms printed two full v0.44 category answers (§7, row 2).
- **Computed:** v0.44's eligible-unit counts and the projection (§3); Paper A's rated counts per category and per band of t4 π̂ (published values); the cost table (§4.4) from Paper A's recorded usage. **No identity-load value, channel split, Cov\* value or correlation was computed for any unit.** No model was called; nothing was pushed, tagged, deposited or sent.

## 12. Limitations

1. **Scope of the construct.** Identity load's validity was shown on the trio (v1.6 at cell level in cosmetics and partly skincare; v1.19 §6.1). The eight v0.44 industries are service, retail and luxury-fashion categories, and v0.44's cultural channel has one differently worded frame (q5). A verdict on the new units is a verdict for these industries under v0.44's channel labels; S-IL-noq5 checks the wording, not the construct.
2. **Coverage in new industries.** Paper A's instrument passed its gate on the omnibus only. MC_Situation per industry and MC_NamingRate check it here; they do not re-run Paper A's full gate (no t4 comparators exist for these industries).
3. **Time gap.** Identity load from answers of Nov 24; Coverage from about Dec 14 (§4.5).
4. **New situation sets.** Drafted by one procedure (R1 to R11) and, as at Paper A, possibly by a model that is also a panel arm (R10 disclosure).
5. **Projection.** The eligible-unit count after the collection is unknown; the projection (§3) could be optimistic for industries whose situation answers name many brands outside the registries.
6. **Power.** At 45 to 79 units, |ρ_w| ≥ 0.30 with p < 0.05 is reachable only for moderate effects; MARGINAL stays likely under a small effect (v1.19 §11's synthetic weak world returned MARGINAL).
7. US English, S0 only, one market; no multiplicity correction (program convention); every verdict is reported.

## 13. Open items before the lock (r1)

1. **Situation sets** for the eight industries (112 CEPs and 8 controls) under §4.2's rules; `build_probes_v1_28.py`, `probes_v1_28.jsonl` and `.md`; MC_BrandFree with v0.44's matcher (0 hits required).
2. **Kit:** `acquire_v1_28.py` (Paper A's call functions imported unchanged; v1.26's journal, guard, window and one-collection checks), `score_v1_28.py` (imports `score_v1_12.py`, `score_v1_19.py` and `code_v0_44.py` unchanged; the generalised identity-load function; MC_Situation per industry; G-P0 to G-P5; exactly-once record), unit and end-to-end tests on synthetic data only (no real v0.44 category row is read by any test), and a dry run on synthetic worlds shaped like the projected unit counts (45 to 79), reporting verdict shares under null, weak and moderate effects.
3. **Agency-tie screen** of the 159 v0.44 units by v0.62 DEVIATIONS Entry 0, Part F's method (Cheil Worldwide's client list; Iris, McKinney and Barbarian client pages; per-brand searches), recorded as v1.28 DEVIATIONS Entry 0; any tie is handled as the omnibus ties are (kept; S-COI).
4. **Declarations:** replace the OPEN clause with the screen's result; decide whether the v0.19 and v0.23 items stay (§10, change 2).
5. **Prices and models:** re-read the vendors' pages for N3 (and Claude Opus 5.5 under D3); rerun `cost_v1_28.py` if a price changed.
6. **OSF:** check that `methodology/v1_28` does not exist (this lane made no OSF call).
7. **Number:** re-check that no tag, branch or file names v1.28 at the lock (other lanes drafted today).
8. **Coordinator confirmation** that no lane has computed identity load for a v0.44 unit (this lane did not; §7).

## 14. Files and change log

All under `osf/methodology/v1_28/prereg/` on branch `il-coverage-followup-prereg`: this draft; `eligibility_projection_v1_28.py` and its output `eligibility_projection_v1_28.json`; `cost_v1_28.py` and its output `cost_v1_28.json`. Re-run: `python3 eligibility_projection_v1_28.py --repo ~/aias --out eligibility_projection_v1_28.json` and `python3 cost_v1_28.py --repo ~/aias --out cost_v1_28.json` (both read pinned git objects and refuse on a SHA-256 mismatch; the projection is seeded).

- **Thu 2026-12-03, r0** (lane C3 of the control chat): design, counts, projection, cost, Declarations draft. Local commit only; not pushed, tagged, deposited or sent.

---

**Summary for Pablo (three lines).**
- **What it tests:** v1.19's identity-load moderator of Coverage (#35), unchanged, on new two-channel brands from the eight v0.44 industries (about 72 projected against the floor of 45; confirmatory, blind), with v1.19's 26 brands added only in a labelled secondary.
- **What it costs:** $24.27 central, $33.53 high (1,080 Coverage calls on the three current models; identity load reuses archived answers at $0); $31.20 / $44.16 if Claude Opus 5.5 is added; hard cap $100.
- **When it could run:** after v1.26's collection and this study's lock and OSF anchor, planned Mon Dec 14 to Fri Dec 18 (fallback Jan 4 to 8), once r1 adds the situation sets, the kit and the agency-tie screen.
