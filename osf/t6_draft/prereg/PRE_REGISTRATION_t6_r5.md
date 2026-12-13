# AIAS™ Presence Measurement Protocol: Pre-Registration of the t₆ wave (provisional number v0.47), revision r5 DRAFT

r5 DRAFT. This text is not locked.

Pablo Ulpiano González Castro  
School of Visual Arts, MPS Branding Program, New York, NY (primary academic affiliation)  
Third System™ (research entity; data archive and methodology venue)  
Correspondence: pablou@pablou.com · pablou.com  
ORCID: 0009-0003-8968-9990 (linked: https://orcid.org/0009-0003-8968-9990)

Third System is independent of the School of Visual Arts.

**Study:** The t₆ wave. The t₄ wave on the newest models (v0.42), repeated three months later on the same probes, the same design and the same scorer as t₄ and t₅ (v0.45): stability of the parts of AIAS over three months (t₄ → t₆), over the whole newest-models series (t₄, t₅, t₆), and, as descriptives, against the legacy waves t₁–t₃. Google's slot in the series panel changes at t₆: Gemini 4 Argon is deprecated and its requests route to Gemini 4 Carbon from 2026-12-15 (§4.3). The slot is compared across waves and every verdict that includes it is labelled "model changed (Google slot)" (§2.1). Google's search-on calls are not made at t₆ (§4.5). Two extra arms sit beside the series panel: OpenAI's newest flagship and the current arm's Anthropic model.
**Design:** t₅'s locked design (pre-registration v0.45 r1, tag `v0.45-prereg-r1`) repeated: the 142 probes of the five-substrate omnibus (112 brand units), in a probe file byte-identical to t₄'s and t₅'s; the series panel N3 (Claude Fable 5.2 `claude-fable-5-2`, GPT-6 Astra `gpt-6-astra`, and in Google's slot Gemini 4 Carbon `gemini-4-carbon`) in t₅'s block order, with Google's slot asked in the search-off blocks only: 3 × (90 + 112) = 606 search-off calls and 2 × 90 = 180 search-on calls (Fable and GPT-6 Astra), 786 in all. Added, collected last (block 4x, after block 7): GPT-6.3 Astra (`gpt-6.3-astra`) and Claude Opus 5.5 (`claude-opus-5-5`) on the 30 category questions without search, three runs each (180 calls). Total 966 calls.
**Budget:** at most US$100 of paid model calls, hard cap, re-sends and the judge included; $80 pause as in t₅. Estimate (r4; `cost_t6_r4.py`, from t₅'s recorded usage): **$79.29 central and $165.92 high** with the $2.50 judge reserve (on t₄'s usage: $76.72 and $161.96). Central stays $0.71 under the $80 pause. High is a bound above the cap in every design that keeps t₅'s search-on blocks; the guard limits real spend (§4.5), and the answer to each pause is declared in advance (§4.5).
**Programme position:** third wave on the newest-models panel (t₄ = v0.42, Nov 11, 2026; t₅ = v0.45, Dec 3, 2026; t₆ = this study, from Feb 12, 2027). It is (i) the data of the three-month stability paper; (ii) the last wave of the t₄–t₆ series that v0.42 §6 declares; (iii) a stored corpus for the studies that read t₆ (§1.1).
**Protocol version:** as v0.42 and v0.45: recall Presence (π̂), recognition and Consistency (φ, Methodology v1.8) computed by v0.42's own functions, imported unchanged through `osf/v45/scripts/score_v0_45.py`.
**Lock target (provisional):** tag `v0.47-prereg-r5` (the revision that locks; the tag name is one constant in the acquisition script, §4.4) on branch `v0.47`, pushed to `origin`, with an OSF deposit at `ec6wh` → `v47/` before any t₆ call. The number is provisional and takes the next free number when scaffolded. Seeds (§2.1) stay fixed if the number changes.
**Pre-registrant:** Pablo Ulpiano González Castro
**Status:** r5 draft, written on 2026-12-12 on branch `t6-prep-r2`. It keeps the pre-registrant's decisions of 2026-12-12 (4:42 pm US Central, "approve the defaults") and applies the second-pass review of r4 (B1 to B4, S1 to S8, N1 to N9; §9) and the four decisions P1 to P4 that the pre-registrant confirmed on 2026-12-12 at 6:40 pm US Central (§11). Part c (2026-12-13) applies the independent final check of r5 (B1, B2, S1 to S9, N1 to N12; §9). Nothing is locked, tagged, deposited or published. One paid check was made, the GPT-6.3 Astra interface ping of 2026-12-12 (US$0.000984; §4.3); no other model was called. The text locks only when the pre-registrant says go and no item is open (§4.6); no clock locks it. Items marked [VERIFY AT LOCK] are re-read or confirmed at the lock and gathered in LOCK_STEPS.
**Collection window:** first call not before Fri 2027-02-12 06:00 UTC (00:00 US Central); every call within 72 hours of the first; no new request after Sun 2027-02-14 23:59:59 US Central (2027-02-15 05:59:59 UTC).
**Depends on:** t₄ (v0.42) locked, collected, coded and scored (tags `v0.42-prereg-r1`, `v0.42-acquisition-locked`, `v0.42-scoring-locked`); t₅ (v0.45) locked (tag `v0.45-prereg-r1`, 2026-11-12), J1 passed (DEVIATIONS Entry 1: Claude Sonnet 5.5, 216 of 216), collected and scored (tags `v0.45-acquisition-locked`, `v0.45-scored`, `v0.45-scoring-locked`).

---

## §1 Context

v0.42 §6 declares the series: "t₅ (target 2026-12-03) and t₆ (target 2027-02-12) re-ask the same probes to the same three model IDs with the same design (§4.2), conditions, runs, call modes, call policy and budget guard, each under its own pre-registration and its own $100 budget". It adds: "A newer flagship released before t₅ or t₆ is added as an extra arm only if the wave still fits its $100 budget, and is never substituted. If a model is retired or changed, the series continues on the remaining models and says so." This document is t₆'s pre-registration.

Four facts shape the panel (§4.3):

1. Google released Gemini 4 Argon on October 13, 2026 and announced its deprecation on December 1, 2026: from December 15, 2026 requests to `gemini-4-argon` route to `gemini-4-carbon` at Carbon's rates. Gemini 4 Carbon has been generally available on the Gemini API since November 10, 2026. Google's slot in t₆ is therefore Gemini 4 Carbon, under v0.45 §4.3 rule 2. This corrects r1, which read Carbon as restricted from a Google Cloud page and excluded it.
2. v0.45 §4.3 rule 3 would keep the replacement out of every t₄ → t₆ test. The pre-registrant decided on 2026-12-12 to read the provider slot as the model of the test: Google's slot is compared across waves (Argon at t₄ and t₅, Carbon at t₆) and every verdict that includes it is labelled "model changed (Google slot)", the rule of study v1.34's D3. This departs from rule 3 and is recorded as D12 (§12). `H_Stab3m_Consistency` is therefore measurable (§2.3).
3. GPT-6.3 Astra (`gpt-6.3-astra`, released 2026-12-11, $8 / $40 per 1M tokens) is OpenAI's listed flagship. GPT-6.2 Astra is off the models page and GPT-6 Astra has been off it since r3's read; the GPT-6 Astra page, price and API ID remain. Under the panel rule the OpenAI extra arm is GPT-6.3 Astra, and GPT-6.3 Astra is rule 2's replacement if OpenAI retires GPT-6 Astra (§4.3; decision D2). The vendor pages are re-read at the lock (LOCK_STEPS step 1).
4. The v0.23 recognition judge for t₄ and t₅ is Claude Sonnet 5.5 (J1 PASS, v0.45 DEVIATIONS Entry 1), retirement not sooner than 2027-09-28, so t₆ keeps it with no new parity run.

### §1.1 Dependents: what each study that reads t₆ needs from it

Each locked dependent binds t₆'s design; this text designs around the table, and no locked study is changed. Blocks are numbered as in §4.2. Because Google's search-on calls are not made (§4.5), no study reads a Google search-on answer from t₆.

| Dependent | State | Reads from t₆ | Blocks | Providers | What it means for t₆'s design |
|---|---|---|---|---|---|
| Study v1.34 (Grounding redesign), branch `grounding-redesign-prereg`, r2 tip 96c8d040 | not locked | S1 Phase B answers with provider, model, sources, citations, call time and served ID; coded tables and the brand table of blocks 1–4 for its P and C* comparators (it computes them itself) | 5–7 (answers); 1–4 (tables) | Anthropic and OpenAI answers analysed. Google's search-off answers (blocks 1–4, Carbon in the slot) enter its comparators | Keep the S1 blocks and their fields; block 4x not read; 4x after block 7 (its D6) and the other requests are met in §1.2. Its comparators at t₆ are built on a two-model S1 panel (Fable and GPT-6 Astra) because Google's search-on calls do not exist. t₆ asks v1.34, separately and outside this text, for a like-for-like two-model Grounding retest (G* on Fable and GPT-6 Astra at t₄ against t₆) as a descriptive (§2.7). No other study's arm runs in t₆'s window or counts in t₆'s ledger: v1.34's P6 arm, its "inside t₆'s budget" wording and its $40 precondition on the Anthropic and OpenAI lines (about $64 at central) are for v1.34 to settle |
| Study v1.22 Stage 2 (locked, tag `v1.22-prereg-r1`, `d62c711b`), legs `HB45_t5t6` (seed 122451), `HB45_t4t6` (122452), D45 | locked | t₆ raw file at `v0.47-acquisition-locked`; coded tables and brand table at t₆'s scored commit; S1 Phase B `sources` | 5–7 (S1 answers); 1–4 (tables) | Panel taken from the answered S1 records: at t₆ Anthropic and OpenAI. With fewer than two models having S1 answers the leg is NOT MEASURED; it refuses to run unless t₆'s tags are on `origin` and v1.22 Stage 1 exists | Two models still measure, on a panel of two where t₄ and t₅ had three (§2.7 labels the carried verdict; decision D5, §11). Extra arms are S0 only and never enter. Locked code names `gemini-4-argon` (`A.GEM4`); its rule MQ4 (unresolved Google domains) has no input at t₆, because no Google search-on answer exists, so it is not applied (settled in this row). t₆ accepts only v1.22's `v122_stage2.json`, read at the commit tagged `v1.22-stage2-scored` on origin (§2.7). That tag is not named in v1.22's locked text: it is t₆'s convention (decision P3), so v1.22's owner is asked for a dated clarification that creates and pushes it on the commit of Stage 2, and agreeing it is a lock-day check (LOCK_STEPS step 0, item 8). Stage 2 writes `osf/methodology/v1_22/outputs/stage2/v122_stage2.json` |
| t₆'s own component legs (§2.7) | this study | Grounding: none computed; pending at t₆'s scoring run and carried afterwards from v1.22's `HB45_t4t6` verdict. Coverage and Sentiment NOT MEASURED; Ranking stored (S0) | 5–7; 1–3 | as v1.22 | One test, one owner: v1.22's `HB45_t4t6` and a t₆ Grounding leg would be the same test (t₄ → t₆, G*). t₆ carries v1.22's verdict by the rule of v0.45 §2.6 ("if Grounding Paper B pre-registers the same retest before t₅'s answers exist, its verdict is carried instead"); t₅ itself was scored with Grounding NOT MEASURED, and its paper reports it so. v1.22 Stage 2 needs t₆'s scored outputs, so its verdict cannot exist when t₆ scores: the scorer writes Grounding as pending and a later one-time step carries the verdict (§2.7) |
| Study v0.49 (locked r1, tag `v0.49-prereg-r1`, `40628432`; r4 draft) | locked | only t₆'s completion record (`--t6-record`, §4.6); its own window opens 2027-02-15 00:00 UTC | none | Gemini 4 Carbon itself | No design need. v0.49's window opens six hours before t₆'s hard end (2027-02-15 05:59:59 UTC). The two collections do not overlap in practice: v0.49's script refuses to start without t₆'s completion record, and each script refuses to start while another paid collection runs (§4.6) |
| Arm A (locked, tag `arm-a-prereg-r1`) | locked | `H_A7` (t₄ → t₆ ΔP, 18 cars, SECONDARY), which rests on t₄, t₅ and t₆ being "on one panel ... so ΔP is not a panel change"; collection by 2027-03-31 | 1–4 | the t₄ panel | Read literally, Arm A's condition is not met, because Google's slot changes model at t₆. t₆ states that reading: `H_A7` is recorded UNDETERMINED, with Arm A's t₄ → t₅ exploratory fallback, unless Arm A records a dated amendment before 2027-02-12 (decision D6, §11) |
| AIAS 5.0 (r0 text on branch `aias-5.0-prereg-r0` at `6cb435e9`; no tag exists) | not locked | P and C* of t₆ by t₆'s scorer; `H_Stab3m_Presence` as issued; G*_t6 from v1.22 Stage 2; TONE not measured | 1–7 | N3 | Its fixed sentence A4 ("on the same models") needs wording for Carbon in Google's slot. C* at t₆ exists (φ on the three slots, labelled), and the brand table of §6 carries it |
| AIAS 4.0 (locked; DEVIATIONS Entry 2) | locked | the Grounding redesign is tested once on t₆, through v1.34 | 5–7 | as v1.34 | No design need beyond v1.34's |
| AIAS 4.0 calibration pre-registration (branch `aias-4-0-calibration-prereg`, unlocked draft) | not locked | v1.34's Stage 1 table (its open item O4); t₆ only through v1.34 | 5–7 through v1.34 | as v1.34 | No design need beyond v1.34's; it reads no t₆ table directly |
| Three-month stability paper | planned | `H_Stab3m_*` | 1–7 | N3 | The paper reads results labelled "model changed (Google slot)" |
| Studies v0.50 and v1.25 (locked) | locked | v0.50: a schedule row (t₆ Feb 12 to 14); v1.25: lists the #45 Stage 2 only | none | none | No interaction |
| Studies v1.12 and v1.13 Paper B | planned | no t₆ data beyond v1.22's | none | none | none |

### §1.2 Requests of study v1.34 and how t₆ meets them

From the lock-gate check of v1.34 r2 (lock-day item L7) and v1.34's decisions D4 and D6. Each is a statement about t₆ that v1.34 checks against t₆'s locked text.

1. **Panel and replacement rule, including a mid-window replacement.** The series panel is Claude Fable 5.2 (`claude-fable-5-2`), GPT-6 Astra (`gpt-6-astra`) and, in Google's slot, Gemini 4 Carbon (`gemini-4-carbon`); the replacement rule is v0.45 §4.3 as applied in §4.3. Nothing is replaced inside the window. The script asks one model ID per slot for the whole window and has no fallback model. If a model's requests keep failing after the retry policy, its remaining calls stay unanswered, no other ID is asked in its place, and v0.42's 90% drop rule decides whether the model is retained. A call whose served ID differs from the requested ID is excluded by v0.42's served-ID rule, which accepts the requested ID, the same ID with a `models/` prefix and the ID with a dated snapshot suffix, and nothing else. A served ID outside that rule is re-sent once and five in a row stop the model (§4.4). So a slot never holds two models inside t₆ (v1.34 S2a); a model retired before the lock is replaced in the locking revision, and a model retired after the lock needs a new locked revision and tag before 2027-02-12 (§4.3); either is recorded in DEVIATIONS.
2. **Record fields.** Every raw record carries `provider`, `model_requested`, `served_model`, `condition`, `phase`, `run`, `search` (with `search.citations` and `search.sources` in the S1 condition) and the call times `started_utc` and `finished_utc`, one JSON line per attempt, as t₅'s records do (the record builder is t₅'s, wrapped to add the guard fields of §4.4). The calls of the batched models (Claude Fable 5.2 and Claude Opus 5.5) carry the batch's creation time in `started_utc` and the batch's end time in `finished_utc`; the synchronous calls carry their own times.
3. **Raw path, tags and records.** Raw file `osf/v47/data/t6_raw.jsonl`; coded tables `osf/v47/data/coded/`; tags `v0.47-acquisition-locked`, `v0.47-scored` and `v0.47-scoring-locked` (provisional number; all change together if the number changes at the scaffold, and the lock text names the final names).
4. **MC_Gap (the median S1 call time).** The scorer reports the median S1 call time of each wave (t₄, t₅ and t₆; at t₆ from Fable and GPT-6 Astra, the models that have S1 calls) under `MC_Gap.S1_median_call_time_utc`, next to the S0 gap check.
5. **Block 4x after block 7.** Done (§4.2, v1.34 D6).
6. **Availability record.** The record of 2027-02-11 carries `v1_34_prereg`: every tag of study v1.34's pre-registration that `git ls-remote --tags origin` shows for the pattern `refs/tags/v1.34-prereg-r*` (that study sets N of its tag in its locking commit, so no tag string is guessed), and a boolean `on_origin` that is true if any tag is found. It is asked when the record is written, after v1.34's lock deadline (2027-02-11, 6 pm US Central) where possible, and again, with the same matching function, when the collection starts; the start-time check is written to `t6_v1_34_start_check_v0_47.json` and cited by the completion record. The field is **record only** (decision D1): the acquisition script requires the field, accepts `on_origin: false`, logs it, and `MC_Available` reports it. t₆ collects on schedule whether v1.34's tag is on origin or not; nothing shifts the window. If the tag is missing, v1.34's own lock-slip rule records it from t₆'s record (§4.3).
7. **Brand table.** t₆ writes `v47_brand_table.csv` in v0.42's brand-table schema, with the columns `pi_N3_<c>`, `phi_N3_<c>` and `phi_partition_N3_<c>` for c in S0 and S1 on the slot view (Carbon read as Google's slot; the S1 columns hold Fable and GPT-6 Astra only), the file v1.34's `p_t4` and `c_star_t4` read (§6). A test reads it with v1.13's own functions.

v1.34 computes its comparators from t₆'s coded tables and this brand table itself.

---

## §2 Pre-registered hypotheses

### §2.1 Definitions

Everything in v0.45 §2.1 applies unchanged, with t₆ in place of t₅ where a test names the later wave: the 112 brand units; Phase A and Phase B; π̂ with the answered calls as denominator; φ by the v1.8 formula and the 2-of-3 rule; S0 and S1; ρ_pw (v0.42 clarification C25); α = 0.05 per test, no multiplicity correction; permutation p (one-sided, y shuffled within substrate, 10,000 draws); bootstrap (brands within substrate, 10,000 resamples, percentile 95% interval); verdict labels CONFIRMED, PARTIAL, FALSIFIED, UNDETERMINED. In addition:

- **Waves.** t₄ = v0.42's answers; t₅ = v0.45's answers; t₆ = this study's answers. All are coded by the same coder and judge (§5.1) and scored by the same functions.
- **Series panel and the Google slot.** N3 at t₄ and t₅ is Claude Fable 5.2, GPT-6 Astra and Gemini 4 Argon. At t₆ Google's slot is Gemini 4 Carbon (v0.45 §4.3 rule 2). The three slots are the unit of the series: Google's slot is compared across waves with Argon at t₄ and t₅ and Carbon at t₆, and every verdict that includes the slot carries the label "model changed (Google slot)" (study v1.34's D3). In the scorer, Carbon's records are read as the slot's model after the served ID is checked to be Carbon's own; the original IDs are kept in the records and in the descriptives.
- **Common panel.** For a test on waves W, the N3 slots retained (v0.42 §5.4 drop rule) in the condition at every wave in W. In S0 that is the three slots at every wave. In S1 Google's search-on calls are not made at t₆ (§4.5), so the slot is short in S1 and v0.42's 90% rule retains Fable and GPT-6 Astra: S1 tests run on two models and carry the label "reduced panel". The extra arms (§4.3) never enter a common panel.
- **Seeds.** 470041 (`H_Stab3m_Presence`), 470043 (`H_Stab3m_Consistency`), 470044 (`H_Stab3m_Search_Presence`), 470045 (descriptives), 470046 (component legs), 470047 (`H_Series_Presence`). 470042 is not used. `H_Stab3m_Drift` uses exact enumeration.

### §2.2 PRIMARY: `H_Stab3m_Presence`: recall Presence holds over three months

**Statement.** On the same three provider slots and the same questions, recall Presence orders brands at t₆ as it did at t₄.
**Operationalisation.** x = π̂_{b,N3,S0} at t₄; y = π̂_{b,N3,S0} at t₆; all 112 brands; the three slots in S0 (Google's slot: Argon at t₄, Carbon at t₆).
**Test.** ρ = ρ_pw(x, y); permutation p (seed 470041); bootstrap interval.
**Verdict rule.** CONFIRMED if ρ ≥ 0.70 and p < 0.05 · FALSIFIED if ρ < 0.50 · PARTIAL otherwise · UNDETERMINED if fewer than two N3 slots are retained in S0 at both waves. The label "model changed (Google slot)" is attached to the verdict.
**Rationale.** The thresholds are v0.45's (`H_Stab_Presence`), so the three-week and three-month results are read on one scale. The slot is read as a provider slot because the question is whether a provider's flagship answers the same questions alike over time; the label keeps the model change in view.
**Reported alongside.** As v0.45 §2.2: per-substrate Spearman ρ; per-model ρ_pw; level shift Δ with bootstrap interval; P_S0 at both waves (v0.23 codes from Claude Sonnet 5.5 at both waves). The sensitivity without the slot (§2.9 item 4) sets the two models that did not change beside these, with no verdict.

### §2.3 SECONDARY: `H_Stab3m_Consistency`

As v0.45 §2.3 with t₆ in place of t₅ (x = φ at t₄, y = φ at t₆; seed 470043; φ on the three slots): UNDETERMINED if n < 40 or an N3 slot is dropped in S0 at either wave · CONFIRMED if ρ ≥ 0.50 and p < 0.05 · FALSIFIED if ρ < 0.30 · PARTIAL otherwise. The verdict carries the label "model changed (Google slot)". Under v0.45 §4.3 rule 3 read literally this test would be UNDETERMINED; the decision of 2026-12-12 reads the slot as the unit, so the test is measured (§12 D12).

### §2.4 SECONDARY: `H_Stab3m_Drift`

As v0.45 §2.4 with t₆ in place of t₅, per slot: six runs (three at t₄, three at t₆), W_m, X_m, D_m, SR; exact enumeration of the 20³ = 8,000 splits; the same UNDETERMINED, CONFIRMED (p_exact ≥ 0.05 and SR ≥ 0.90) and FALSIFIED (p_exact < 0.05 and SR < 0.75) rules. Google's six runs are Argon three times at t₄ and Carbon three times at t₆; the verdict carries the label "model changed (Google slot)", and a drift in Google's slot reads as drift of the slot's model across a model change.

### §2.5 SECONDARY: `H_Stab3m_Search_Presence`

As §2.2 with S1 in place of S0 (seed 470044), on the models with S1 answers at both waves: Fable and GPT-6 Astra, label "reduced panel". The slot has no S1 answers at t₆, because Google's search-on calls are left out. Its result leaves §2.2's verdict as it is. UNDETERMINED if fewer than two models are retained.

### §2.6 SECONDARY: `H_Series_Presence`: the three waves agree pairwise

**Statement.** On the common panel of all three waves, recall Presence orders brands alike at t₄, t₅ and t₆.
**Test.** The three pairwise ρ_pw of π̂_{b,N3,S0} on the three slots: ρ₄₅, ρ₄₆, ρ₅₆, each with a permutation p. One test, one owner (as v0.45 §2.6): ρ₄₅ and its p are carried from v0.45's `H_Stab_Presence` when v0.45's common panel equals this one (the three slots, so normally it does; otherwise recomputed here with seed 470047 and labelled so); ρ₄₆ and its p come from §2.2; ρ₅₆ is computed here (seed 470047). The verdict carries the label "model changed (Google slot)".
**Verdict rule.** UNDETERMINED if t₅ was not collected or scored, or fewer than two N3 slots are retained in S0 at all three waves · CONFIRMED if all three ρ ≥ 0.70 and all three p < 0.05 · FALSIFIED if any ρ < 0.50 · PARTIAL otherwise.
**Reported alongside.** The decay contrast ρ₄₅ − ρ₄₆ with a paired bootstrap interval (seed 470045); its value is descriptive.

### §2.7 The six parts

As v0.45 §2.6 with t₄ → t₆ in place of t₄ → t₅: Presence and Consistency from this study; Ranking: no confirmatory retest at t₆ (v1.14's H3 used t₅), the S0 category answers are stored; **Grounding: no test is computed in t₆.** Study v1.22 Stage 2's `HB45_t4t6` is the same test, and t₆ carries v1.22's verdict by the rule of v0.45 §2.6 (decision of 2026-12-12). At t₅ the leg was reported NOT MEASURED, and t₅'s paper reports it so; t₆ differs in that v1.22 Stage 2 refuses to run before t₆'s acquisition and scoring tags are on origin and reads t₆'s brand table. The verdict therefore cannot exist when t₆ scores, and the scorer writes Grounding as PENDING ("carried from study v1.22 Stage 2 after t₆'s single scoring run"). A later one-time script, `lock/carry_grounding_v0_47.py` (decision P3, §11), carries the verdict into its own record `osf/v47/data/v47_grounding_carried.json`: it refuses unless the commit tagged `v1.22-stage2-scored` is on origin (`git ls-remote`) and the file given, named `v122_stage2.json`, equals `osf/methodology/v1_22/outputs/stage2/v122_stage2.json` at that commit (the path where v1.22's scorer writes it), stores the SHA-256, the commit and the reduced-panel label, and writes once; any other file name is refused, and a missing file gives a plain REFUSED line. The tag `v1.22-stage2-scored` follows `v1.22-stage1-scored`; v1.22's locked text does not name it, so it is t₆'s convention and v1.22's owner is asked to create and push it (LOCK_STEPS step 0, item 8). The scorer has no route for a carried verdict: it takes no Grounding file, always writes PENDING, ignores a locked Grounding score given to it, and leaves the carry to the script. **Label.** At t₄ and t₅ v1.22's G* rests on three models (Argon was kept), at t₆ on the models with S1 answers, which are Claude Fable 5.2 and GPT-6 Astra. When the carried verdict's t₆ panel holds two models, the scorer adds the label "reduced panel at t₆: G*_t6 on Claude Fable 5.2 and GPT-6 Astra, G*_t4 on three models". The two-model comparison is not like for like; a like-for-like retest of Grounding (G* at t₄ and at t₆ both on Fable and GPT-6 Astra) is requested of study v1.34 as a descriptive, and v1.22's owner is asked for a dated clarification before 2027-02-12 (decision D5). No t₆ verdict depends on either. Coverage and Sentiment: component legs with v0.45's rules (seed 470046) when locked scores exist at t₄ and t₆ and are supplied to the scorer with `--component`; otherwise NOT MEASURED. No composite.

### §2.8 Manipulation checks

As v0.45 §2.7, on t₆ (786 expected N3 calls: 202 per slot in S0 and 90 per model in S1 for Fable and GPT-6 Astra; 180 extra-arm calls checked separately), with: **MC_Gap:** median S0 call time at t₆ minus that at t₄ expected between 75 and 110 days, and t₆ minus t₅ between 55 and 90 days (from t₄'s collection day, 2026-11-11, and t₅'s first window day, 2026-12-03, to 2027-02-12: 93 and 71 days); outside, flagged; the median S1 call time of each wave is reported beside it (study v1.34's request). **MC_Served:** served IDs compared with t₄'s and t₅'s; Google's slot must be served as the requested `gemini-4-carbon` (any served ID outside the served-ID rule, §1.2 item 1, is flagged and the call excluded), and its change from Argon is flagged by construction and labelled "model changed". **Stopped models:** a model stopped by a guard (§4.4) is listed, in the completion record (§4.6), with its trigger file's reason, call ID and time and the IDs of the calls it did not answer; v0.42's 90% rule decides, as at t₅, which verdicts it still enters. **MC_Complete_t6_panel:** 786 expected N3 calls on the t₆ panel (flag only; v0.42's own MC_Complete counts Google's search-on calls, which are not made, so it is read beside this one). **MC_Available:** the availability record (§4.3) marks Fable, GPT-6 Astra, Gemini 4 Carbon and both extra arms, and reports study v1.34's tag and whether it is on origin (record only, §1.2 item 6); Argon marked available does not stand in for Carbon. The scorer requires the availability record for its run. **Collection guards** (§4.4): the raw records carry the guard fields (capped answers, empty answers at the cap, any search or tool trace in an S0 answer, served-ID check), and the paper reports their counts; a model stopped by a guard and the calls it left unanswered are listed in the completion record (§4.6). **MC_Judge:** Claude Sonnet 5.5 is still active on Anthropic's deprecations page on the availability date.

### §2.9 Pre-registered descriptives (no verdicts)

1. v0.45 §2.8 items 1–6, on t₄ → t₆ and t₅ → t₆, on the common panel.
2. **Extra arms.** Provider continuity: ρ_pw of GPT-6.3 Astra's π̂ at t₆ with GPT-6 Astra's at t₆ and at t₄; ρ_pw of Claude Opus 5.5's π̂ at t₆ with Claude Fable 5.2's at t₆; run-pair reliability of each arm.
3. **Legacy waves t₁–t₃.** ρ_pw of π̂ at t₆ (S0) with the legacy panel's π̂ at t₁, t₂ and t₃ (`osf/v41/v41_three_wave_table.csv`), beside v0.42's t₃ → t₄ generation contrast. Different models: descriptive only. The scorer computes it (`legacy_t1_t3`).
4. **Google's slot.** Gemini 4 Carbon's π̂ and run-pair reliability at t₆, with its answered share of 202 and its served IDs, and its ρ_pw with Argon's π̂ at t₄ and at t₅ as provider continuity (v0.45 §4.3 rule 3); and a sensitivity without the slot: `H_Stab3m_Presence`'s ρ on Fable and GPT-6 Astra alone (seed 470045), the three series coefficients ρ₄₅, ρ₄₆, ρ₅₆ and the decay ρ₄₅ − ρ₄₆ on the same two models, and ρ₄₅ in S1 on the same two models. ρ₄₅ carries no model change; ρ₄₆ and ρ₅₆ include Google's, and the decay mixes the two, so the sensitivity separates them. No verdict, and no number of this item enters a hypothesis.
5. **S-COI.** Every Presence result of §2.2, §2.5 and §2.6 is also reported without the six units whose brand has a disclosed relationship (§8): Chevrolet, BMW, Bentley, Jack Daniel's, Eucerin and Denon (112 − 6 = 106 units; each test with its own seed: 470041 for §2.2, 470044 for §2.5 and 470047 for §2.6). The six are named in the source records (§8); Jack Daniel's is registry unit S03 of v0.23 (`osf/v23/scripts/acquire_v0_23.py`, line 64), confirmed. No verdict: the primary result stays primary. The handling follows v0.62 DEVIATIONS Entry 0, Part F and v0.64 §9.

---

## §3 Brand registries

Unchanged from t₁–t₅: the five omnibus registries as t₄'s probe file and coder read them. Conflict-of-interest handling carried forward unchanged (§8).

---

## §4 Probes and collection

### §4.1 Probe file

The t₆ probe file is a byte copy of `osf/v45/prereg/probes_v0_45.jsonl`, itself a byte copy of `osf/v42/prereg/probes_v0_42.jsonl` (142 lines: Phase A 112, Phase B 30). SHA-256 of both: `7aa246ee1b28a9bf4f55b8a5c124f099a75bb4ca029c0e42bf2ba1459c6323aa`.

### §4.2 Design

| Block (collection order) | Phase | Condition | Run | Models | Calls |
|---|---|---|---|---|---|
| 1–3 | B (30 category questions) | S0 | 1, 2, 3 | N3 (three slots) | 270 |
| 4 | A (112 brand questions) | S0 | 1 | N3 (three slots) | 336 |
| 5–7 | B | S1 | 1, 2, 3 | Claude Fable 5.2, GPT-6 Astra | 180 |
| 4x (4x-1 to 4x-3) | B | S0 | 1, 2, 3 | GPT-6.3 Astra, Claude Opus 5.5 | 180 |
| **Total** | | | | | **966** |

Blocks 1–7 are t₅'s blocks, with Google's slot left out of the search-on blocks 5–7 (decision R2-D, §4.5): 876 − 90 = 786 N3 calls. Block 4x runs last, after block 7, as study v1.34 requested (its decision D6): the S1 runs that v1.34 and v1.22 read are complete before any extra-arm call, and a budget stop cuts the extra arms first. Blocks are identified by a panel tag as well as by phase, condition and run, because block 4x repeats the (phase, condition, run) of blocks 1–3 (§9, "Code changed to follow the text").

### §4.3 Panel, verification and the replacement rule

**Panel rule (decided for t₆).** The newest generally available flagship of each provider, plus the current arm; restricted and pre-release models out. Sources: the programme plan of Nov 9, 2026 (roadmap line: "latest-models wave t4 now (newest generally available flagship per provider + the current arm; t5 at +3 weeks, t6 at +3 months)"), stated as decided for t₆ in the pre-registrant's brief for r0 (2026-11-30; approved by the pre-registrant that morning). The series panel N3 is kept for every stability test (v0.42 §6: an extra arm is "never substituted"); Google's slot is filled by the vendor-named replacement (rule 2 below). The two models outside N3 are the extra arms. Before collection, a free models-list request on each programme account confirms that `gpt-6.3-astra`, `claude-opus-5-5` and `gemini-4-carbon` are served (as t₅ did on 2026-11-11 for its judge); these requests are recorded in the availability record of 2027-02-11 (`models_list_checked`), and the one paid check is the interface ping below.

**Verification of Google's slot** (Google's own pages on the Gemini API host, read 2026-12-12 at about 19:22 UTC, HTTP 200; the URL, byte count and SHA-256 of each of these six pages are in the vendor-terms record of the lock day, `prereg/vendor_terms_v0_47.txt`, which holds 20 pages in all: the six terms pages of §8; these six Google pages; Anthropic's models page (https://platform.claude.com/docs/en/models/fable-5-2/overview), deprecations page and pricing page, as named below and in §4.5; and OpenAI's GPT-6.3 Astra page (https://developers.openai.com/api/docs/models/gpt-6.3-astra), GPT-6 Astra page, models page (https://developers.openai.com/api/docs/models), pricing page and deprecations page; to be re-read at the lock and again for the availability record the day before the window):

| Page | What it says |
|---|---|
| https://aistudio.google.com/docs/deprecations | "`gemini-4-argon` is deprecated. Effective December 15, 2026 ... API requests to `gemini-4-argon` will automatically route to `gemini-4-carbon` at Gemini 4 Carbon rates." Table row: `gemini-4-argon`, October 13, 2026, December 15, 2026, replacement `gemini-4-carbon`. `gemini-4-carbon`: November 10, 2026, "No shutdown date announced". |
| https://aistudio.google.com/docs/changelog | November 10, 2026: "Gemini 4 Carbon (`gemini-4-carbon`) generally available (GA)". December 1, 2026: the Argon deprecation entry; "Both models share the same API schema and rate limits"; introductory pricing ended November 30; Standard $4.00 input and $20.00 output (thinking tokens included) per 1M. |
| https://aistudio.google.com/docs/models/gemini-4-carbon | "Stable: `gemini-4-carbon`"; Batch API and Grounding with Google Search supported. |
| https://aistudio.google.com/docs/models/gemini-4-argon | "deprecated ... Starting December 15, 2026, API requests automatically route to Gemini 4 Carbon." |
| https://aistudio.google.com/docs/pricing | Carbon Standard $4.00 / $20.00; Batch $2.00 / $10.00; Grounding with Google Search 5,000 free requests a month (shared across Gemini 3 and newer models), then $14 per 1,000, 1,500 a day cap. |
| https://aistudio.google.com/docs/whats-new-gemini-4-carbon | "Migrate from Gemini 4 Argon": requests to Argon route to Carbon from December 15, 2026; rates match; no schema change. |

Corroboration: study v1.28's availability record (read 2026-12-06, 06:07 UTC) quotes the same deprecation row; study v0.49's pre-lock length check (2026-12-08, 12 Carbon calls) recorded the served model as `gemini-4-carbon` and thinking tokens of 591 to 1,665 per call (largest output plus thinking 2,741 tokens, 0.167 of the 16,384 cap). r1's reading of Carbon as restricted rested on a Google Cloud page ("available to verified enterprise customers in select regions") and holds for that channel only; the Gemini API lists Carbon as generally available, and study v0.46 read it so (r1 §11 item 4 is resolved).

**Other providers** (vendors' own pages, read 2026-11-30, 14:15–14:25 UTC; to be re-read at the lock and for the availability record):

| Provider | Model | t₆ role | What the page says |
|---|---|---|---|
| Anthropic | Claude Fable 5.2 `claude-fable-5-2` | N3 | "Latest. Released November 9, 2026"; Active (latest); retirement not sooner than November 9, 2027 (https://platform.claude.com/docs/en/models/fable-5-2/overview). Claude Mythos 5.2 is offered only to verified organizations: restricted, excluded. |
| | Claude Opus 5.5 `claude-opus-5-5` | extra arm | Active, not sooner than September 22, 2027; Claude Sonnet 5.5 (judge) Active, not sooner than September 28, 2027 (https://platform.claude.com/docs/en/about-claude/model-deprecations). |
| OpenAI | GPT-6 Astra `gpt-6-astra` | N3 | Model page, price and snapshot `gpt-6-astra` remain; no deprecation notice (https://developers.openai.com/docs/models/gpt-6-astra, https://developers.openai.com/api/docs/deprecations). No longer listed on the models page. |
| | GPT-6.3 Astra `gpt-6.3-astra` | extra arm | Released 2026-12-11; OpenAI's listed flagship at $8 / $40 per 1M tokens (decision of 2026-12-12; the model page and API ID are re-read at the lock, LOCK_STEPS step 1). GPT-6.2 Astra is off the models page and is not used. |

**Availability record.** On 2027-02-11 the pre-registrant re-reads these pages and writes the availability record with `lock/write_availability_v0_47.py` (per model: available or not, time read, the URL of the page read and the status line quoted from it; the six models are Fable, GPT-6 Astra, Gemini 4 Carbon, the two extra arms and the judge). The record carries `v1_34_prereg`: every tag matching `refs/tags/v1.34-prereg-r*` that `git ls-remote --tags origin` shows (`tags_found`), the one named `tag` (the last in sort order, null if none) and a boolean `on_origin` that is true if any tag is found (study v1.34's decision D4, as amended by decision D1: record only). Study v1.34 sets N of its tag in its locking commit, so no tag string is guessed, and the writer and the acquisition script share one matching function. The record also carries `models_list_checked`: for each of the three accounts, whether the free models-list request showed the model IDs. The acquisition script refuses unless every N3 model, with Gemini 4 Carbon in Google's slot, is marked available and the field `v1_34_prereg` is present with a boolean `on_origin` and a tag or a `tags_found` list; `on_origin: false` is accepted and logged, nothing moves the window, and t₆ collects on schedule. The record is written after study v1.34's lock deadline (2027-02-11, 6 pm US Central) where possible. The acquisition script re-checks the origin when the collection starts with the same function, logs any difference from the record and writes the check to `t6_v1_34_start_check_v0_47.json`, which the completion record cites. An extra arm marked unavailable is dropped and logged.

**Interface ping (decision D2), done.** GPT-6.3 Astra is new, so its interface was checked once before the lock, by `gpt63_interface_ping_v0_47.py`: the free models-list request and three neutral S0 requests through t₆'s own OpenAI call function (no tools), under a hard cap of $2.10. The run was on 2026-12-12 at 23:31 UTC. The models list holds 94 models and includes `gpt-6.3-astra`; the three requests were served as requested, the finish was complete, no search or tool trace appeared, and the cost was $0.000984. The record `prereg/gpt63_interface_ping_v0_47.json` (SHA-256 `944d81263c96653550c303da605f9c15c825cbd54224fb0c6390976a76c31d61`) is written once, carries no keys and is listed in the lock manifest; the ping is not re-run. GPT-6.3 Astra therefore stays in block 4x. No other paid check is made (decision D10).

**Interface evidence for the other paths.** Study v0.46's collection (commit `33e3fbb0`, 2026-11-28) called Gemini 4 Carbon 420 times and GPT-6.2 Astra 420 times through call functions byte-identical to t₆'s: every Carbon call was served as `gemini-4-carbon` and finished with STOP, the largest output plus thinking was 4,288 tokens, and every GPT-6.2 Astra call was served as requested. That is the S0 interface evidence for Carbon and for the OpenAI call path. Claude Fable 5.2 and GPT-6 Astra were called by t₄ and t₅ through the same functions.

**Replacement rule applied** (v0.45 §4.3):

- Rule 2. The vendor-named replacement fills the slot: Google names `gemini-4-carbon` as `gemini-4-argon`'s replacement, so Google's slot at t₆ is Gemini 4 Carbon. All t₆ calls use the requested ID `gemini-4-carbon`; none uses `gemini-4-argon`, so no t₆ call depends on the automatic routing of December 15. If OpenAI retires GPT-6 Astra before the lock, rule 2 fills OpenAI's slot with GPT-6.3 Astra (decision D2); the locking revision records it and drops block 4x's OpenAI arm, which would be the same model as the slot. If OpenAI retires it after the lock, the panel is locked code, so nothing can replace it at the availability record: the replacement needs a new locked revision and tag before 2027-02-12. GPT-6.3 Astra would then be asked search-on as well and has had no search-on interface check; whether to run that ping then is the pre-registrant's call.
- Rule 3. As written, the replacement enters no t₄ → t₆ test and is reported as provider continuity. **Deviation (D12), decided 2026-12-12:** the provider slot is the unit of the test, Google's slot is compared across waves and labelled "model changed (Google slot)", the rule of study v1.34's D3. Carbon's continuity with Argon is also reported as a descriptive (§2.9 item 4), with a sensitivity that leaves the slot out.
- Rule 4. Carbon's price is added to the budget table (§4.5).
- Rule 5. The replacement and the deviation from rule 3 are recorded as entries in the t₆ DEVIATIONS file (Entries 0 and 1, written with this text).
- **No replacement inside the window.** If a model becomes unavailable or is served under another ID during the window, the script asks no other model in its place (§1.2 item 1). A replacement happens before the window only, in the locking revision or, after the lock, in a new locked revision and tag (rule 2); the availability record changes no model.

GPT-6 Astra's absence from OpenAI's models page is no retirement. If OpenAI retires it before t₆, rule 2 applies as above: in the locking revision before the lock, through a new locked revision and tag before 2027-02-12 after it.

### §4.4 Conditions, decoding and call policy

Exactly v0.45 §4.4 (t₄'s code at `58d1891` with C26–C28). N3 call modes as at t₅: Claude Fable 5.2 through the Message Batches API, GPT-6 Astra and Gemini 4 Carbon synchronous (decision of 2026-12-12: Carbon is called synchronously, as Argon was, and not through Google's Batch API). The extra arms use the call mode of their provider's N3 model: GPT-6.3 Astra synchronous (standard), Claude Opus 5.5 through the Message Batches API; S0 only; provider-default decoding; output cap 16,384 tokens. Carbon's thinking tokens are billed as output and recorded per call.

**Generated code and what changes in it.** The acquisition script is generated from `acquire_v0_45.py` at tag `v0.45-prereg-r1` (`f827d9d7`) by `_fork_v0_47.py`; a test checks that the generated file reproduces byte for byte. The call functions (`call_anthropic_current`, `call_openai_current`, `call_google_current`, the batch request builder and the retry policy) are t₅'s, and tests compare each with t₅'s source. What the fork changes: paths, the lock tag, the window, batch request IDs, the panel entries (Carbon in Google's slot, asked in S0 only), the block order and the price table; the functions `availability_guard`, `models_reverified_guard`, `build_specs`, `dry_run`, `blocks_started`, `run_sync`, `make_writer`, `run_collection` and `collect`; `run_anthropic_batch` (one guard check added to its loop) and `main` (the `--clear-guard` and `--guard-note` options); three wrappers around unchanged functions (`_record` around `_record_base`, `_batch_message_out` around `_batch_message_out_base`, and `CURRENT_DISPATCH`, whose OpenAI and Google call functions are wrapped for the S0 trace); and the new guard functions below. No request body and no recorded answer changes, so parity with t₄ and t₅ holds. The lock tag is one constant (`PREREG_TAG = "v0.47-prereg-r5"` in the acquisition script); the scorer imports it, the anchor writer and the lock manifest script carry literal copies, and a test checks that all agree.

**Collection guards** (decision D9; the programme rules of v0.46 and v0.64, added through the fork with tests):

- (a) *Length-limit stop.* An answer that is still empty at the output cap (`max_tokens`, `FinishReason.MAX_TOKENS`, `incomplete:max_output_tokens`) after the one re-send of an empty answer stops that model with a trigger file (`t6_guard_<model>.json`) that stays until `--clear-guard` records a note; a capped answer with text is kept and flagged.
- (b) *MC_NoSearch.* An S0 answer with a billed search or tool trace (the synchronous guard sees billed searches only; Anthropic `server_tool_use` or `web_search_tool_result`, OpenAI `web_search_call` or `url_citation`, Google `grounding_metadata`) is excluded and stops the model; the S0 record keeps `search: null`, so the flag, the status and the trigger file are what remain of the trace.
- (c) *MC_Served.* A served ID outside the served-ID rule (§1.2 item 1) is re-sent once; five in a row stop the model (v0.64 §4.7). A call that fails the rule twice, and an S0 answer with a trace, are final: they are not sent again in any later invocation, also not after `--clear-guard`.
- (d) *MC_KeyHygiene.* Every line is scanned in process for the exact key strings of the environment before it is written; a line that holds one is refused and not written. Only pass or fail is recorded (`t6_key_hygiene_v0_47.json`).
- (e) *Lock guard.* `--collect` checks that every file of the lock manifest matches its recorded SHA-256 on disk (v0.64 `lock_guard`), so the code that runs is the locked code. The manifest lists the files of `prereg/`, `scripts/`, `lock/` and `sensitivity/` and the dependency files, so the lock helpers are included.

**A guard trip stops one model (decision P2, 2026-12-12, 6:40 pm US Central).** A trip stops only that model for the rest of the wave and the other models go on: the run skips that model's remaining calls in every later block, logs the stop, and ends with the list of stopped models (exit code 7 when the run is otherwise complete). `--collect` called again skips each model whose trigger file is uncleared and lists it. A model restarts only with `--clear-guard MODEL --guard-note NOTE` naming that model and giving a written note; clearing one model leaves the others' files in place. A call that fails the served-ID rule twice, and an S0 answer with a trace, stay final (not sent again, also not after `--clear-guard`).

`collect()` runs its checks in this order: another paid collection running, trigger files, models re-verified, the window, the availability record, the lock tag on origin, the lock guard, the keys.

**Edges accepted (N7, N8).** The `pause_turn` continuation of a search-on call and the re-send of an empty answer do not check the window's deadline; at most a few requests can follow it, and t₅ finished in 2 hours 29 minutes (2026-12-03, 06:07 to 08:36 UTC), so the 72-hour window is not expected to bind. The budget guard's worst-case input bound for a search-on call is 150,000 tokens; the largest input observed is 136,734 (GPT-6 Astra at t₅), and the reservation covers the margin because its output and search terms sit far above anything observed and a synchronous request reserves two worst cases (§4.5).

**SDKs.** The Mac that collects runs anthropic 0.102.0, openai 2.37.0 and google-genai 2.3.0 at this draft. The versions in use are recorded again at the lock and before the first call (LOCK_STEPS step 0, item 4).

### §4.5 Budget

**Cap.** $100 of paid model calls, including re-sends and the judge. **Pause.** $80, then `--approve-past-80`.

**Decision (2026-12-12): option R2-D.** Google's search-on (S1) calls are dropped and Google's search-off calls stay. As a result no study reads a Google search-on answer from t₆. The S1 blocks 5–7 ask Fable and GPT-6 Astra only. Its second reason is the Gemini API terms' clause on Grounding with Google Search, which study v1.34's §3.3 reads as restricting how the answers may be used [VERIFY AT LOCK against the terms record, §8].

**Prices** (US$ per 1M tokens in / out; Google's row read 2026-12-12, the others 2026-11-30, GPT-6.3 Astra's by the decision of 2026-12-12; all re-read at the lock [VERIFY AT LOCK]):

| Model | Standard | Batch | Search | Source |
|---|---|---|---|---|
| Claude Fable 5.2 | 8 / 40 | 4 / 20 (used) | $10 per 1,000 | https://platform.claude.com/docs/about-claude/pricing |
| Claude Opus 5.5 | 4 / 20 | 2 / 10 (used) | (S0 only) | same |
| Claude Sonnet 5.5 (judge) | 2 / 10 | 1 / 5 | n/a | same |
| GPT-6 Astra | 10 / 50 | 5 / 25 | $10 per 1,000 calls | https://developers.openai.com/api/docs/pricing |
| GPT-6.3 Astra | 8 / 40 (used) | 4 / 20 | (S0 only) | same |
| Gemini 4 Carbon | 4 / 20 (used; thinking billed as output) | 2 / 10 (not used) | none (no search-on call) | https://aistudio.google.com/docs/pricing |

Carbon's standard rates equal Argon's (4 / 20), so the table changes no rate; the cost rises through the number of tokens Carbon uses (below).

**Estimate (r4).** `cost_t6_r4.py` writes `cost_estimate_t6_r4.json` and `.txt`. Basis: t₅'s recorded usage (raw file at `v0.45-acquisition-locked`, SHA-256 `457ba68b…`, 876 lines; usage fields only), re-priced on 2027-02-12 by t₅'s own `reestimate_t4_v0_45.estimate()`. Google's line: t₅'s Argon search-off usage multiplied by the Carbon-to-Argon cost ratio that study v0.49 measured on 12 search-off length-check calls against Argon calls of an earlier study on other prompts (central 1.827, high 1.895); it is an estimate from a small sample, which the high bound is there to cover. GPT-6.3 Astra: a proxy, t₅'s GPT-6 Astra usage priced at GPT-6.3 Astra's list price. Claude Opus 5.5: a proxy, t₅'s Claude Fable 5.2 Phase B S0 usage priced at Opus 5.5's batch prices; both rest on public records. On t₄'s usage the same script gives $76.72 and $161.96.

| Block | Calls | Central / high | Cumulative central / high (with $2.50 reserve) |
|---|---|---|---|
| 1 B-S0 run 1 | 90 | 3.44 / 7.29 | 5.94 / 9.79 |
| 2 B-S0 run 2 | 90 | 3.43 / 7.29 | 9.36 / 17.08 |
| 3 B-S0 run 3 | 90 | 3.42 / 7.29 | 12.79 / 24.37 |
| 4 A-S0 run 1 | 336 | 8.66 / 10.71 | 21.45 / 35.08 |
| 5 B-S1 run 1 (Fable, GPT-6 Astra) | 60 | 18.56 / 40.01 | 40.00 / 75.09 |
| 6 B-S1 run 2 | 60 | 17.33 / 40.01 | 57.33 / 115.10 |
| 7 B-S1 run 3 | 60 | 17.70 / 40.01 | 75.03 / 155.10 |
| 4x extra arms, B-S0 × 3 | 180 | 4.26 / 10.81 | 79.29 / 165.92 |

**Result.** Central $79.29 (r3, on t₄'s usage and the older proxy: $77.25), high $165.92 (r3: $160.73). Central stays $0.71 under the $80 pause and $20.71 under the cap. After block 5 the projection is $40.00 + 2 × $18.56 = $77.12 at central, so the projection rule does not pause. At the high bound the projection is $155.10 after block 5 and pauses the wave; under decision D7 the run then ends after block 5, so neither the $80 line nor the $100 line is reached. The trigger is plain: the run ends after block 5 if block 5 costs more than about $26.20, which is 41% over its central $18.56 ($21.45 + 3 × block 5 exceeds $100). The high figure exceeds the cap in every design that keeps t₅'s search-on blocks (the N3 blocks alone reach $152.60 at the high bound), so it is an outer bound that the guard turns into a stop. The central margin to $80 is thin: an N3 overrun above 1% puts the $80 pause inside block 4x, and an overrun of about 7% (11% on t₄'s usage) puts it inside block 7.

**Judge.** The $2.50 reserve of `budget_v0_45.py` is kept. t₆ needs 72 judge calls (the N3 v0.23 Phase A answers) and no parity run; t₅ §4.5 bounds 288 such calls on Claude Sonnet 5.5 at $0.89.

**Guard.** v0.45's `Ledger`: $80 pause, $100 hard stop, projection pause after block B-S1 run 1 (spend plus twice that block's cost above $100). The projection is read after block 5, before blocks 6 and 7, and a resumed run applies it once; with block 4x last, the extra arms are the first calls that a stop withholds (tests cover the order, the projection and the resume). The projection leaves block 4x out of its sum, which is harmless because 4x comes last. The judge reserve and the ping cost are kept apart: the ping's $0.000984 is reported in MC_Budget beside the ledger (as `interface_ping_usd`) and is not counted inside t₆'s $100. The ledger reserves each request's worst case before it is sent (two worst cases for a synchronous request) and a test checks that the $100 stop is never exceeded.

**Consequences if the guard stops the wave** (S4). At the high bound the guard stops at or below $100. Under decision D7 the run ends after block 5 when the projection pauses: the wave keeps blocks 1 to 5 ($74.45 at the high bound, t₄ basis; $75.09 on t₅'s) and loses all of block 6, block 7 and block 4x. Both S1 models fall under v0.42's 90% rule, so `H_Stab3m_Search_Presence` is UNDETERMINED, study v1.22's `HB45` legs are NOT MEASURED (and with them t₆'s carried Grounding leg), study v1.34 most likely ends UNDETERMINED (which closes Grounding in its text), and the extra-arm descriptives are lost. The S0 confirmatory set (blocks 1 to 4) is complete at $35.08 (high bound) and is unaffected.

**Answers declared in advance for each pause** (decision D7). Each is logged with the approval note, and no pause is answered by anything but these:

- *Projection pause after block 5.* Not approved (decision P1, confirmed 2026-12-12, 6:40 pm US Central). The run ends after block 5: no partial run 2 is started, and blocks 6, 7 and 4x are not collected. The consequences are those above.
- *The $80 pause inside blocks 5 to 7.* Approved. The $100 stop stays in force.
- *The $80 pause inside block 4x.* Approved. The $100 stop stays in force.
- *Recording the approval (decision P4, 2026-12-12, 6:40 pm US Central).* The $80 approval and the decision D7 note are written once, when collection starts and before the first call, by `lock/record_approval_v0_47.py` through the ledger's own approval record (LOCK_STEPS step 11a). It refuses after any raw line exists, when the approval is already there or when the budget state file is not valid JSON. The approval is one flag for the whole wave and covers the $80 line wherever it falls: blocks 1 to 4 cannot reach it (cumulative $35.08 after block 4 at the high bound), so it falls in blocks 5 to 7 or in block 4x, the two cases declared above. The projection approval is never pre-recorded, and the $100 stop does not change.

**No other study's arm** runs in t₆'s window or counts in t₆'s ledger. Study v1.34's P6 arm and its budget wording are for v1.34 to settle (§1.1).

**Carbon search-on check.** Not needed: t₆ makes no Carbon search-on call. If Google's search-on calls are restored in a later revision, the check returns as a lock-day item that needs the pre-registrant's go.

### §4.6 Window, order and dependencies

- **Lock.** The text locks only when the pre-registrant says go and no item is open (decision D3); no clock locks it. Before 2027-02-12.
- **Window** as in the header; enforced by the script. One paid collection at a time.
- **If t₅ is missing:** not applicable (t₅ is collected and scored); if its record were unusable, `H_Series_Presence` and the t₅ → t₆ descriptives are UNDETERMINED and G4 is skipped; the t₄ → t₆ tests are unaffected. If t₅'s last call falls less than 55 days before the window, MC_Gap flags it (it fell on 2026-12-03, 71 days before 2027-02-12).
- **Order after the lock** (osf/v47/LOCK_STEPS.md, after v0.64 §10): manifest, commit, tag, push, anchor (the writer checks the tag on origin, every manifested file on disk and at the tag, and the coder blob), deposit of `v47/prereg` (with its `scripts/`, `lock/` and `sensitivity/` subfolders and `LOCK_STEPS.md`) and `v47/anchor`, each after its upload scan, SHA-256 verification of each, the availability record (2027-02-11), then the $80 approval record before the first call (decision P4), then the first call from 2027-02-12, collection launched from a script file under `caffeinate -w`; tag `v0.47-acquisition-locked`, pushed, then the completion record; coding (§5.1) into `osf/v47/data/coded/`; scoring once with every input named (`--j1`, `--t5-dir`, `--t5-unit-table` and `--t5-verdicts` are required, and a J1 record that did not pass is refused); tags `v0.47-scored` and `v0.47-scoring-locked`. Grounding is carried afterwards by `lock/carry_grounding_v0_47.py` (§2.7, decision P3).
- **Completion record.** Right after the tag `v0.47-acquisition-locked` is pushed, `lock/write_completion_v0_47.py` writes, once and from the raw file and the ledger, a record for study v0.49's `--t6-record`: `osf/v47/data/t6_completion_v0_47.json` with the acquisition tag and commit, the raw file's SHA-256 and line count, the first and last call times, the spend, and the models dropped or stopped: for each model stopped by a guard, the trigger file's reason, call ID and time and the IDs of the calls it did not answer. It also cites the start-of-collection check of study v1.34's tag, and the writer refuses when the local tag's commit differs from origin's peeled commit.
- **Deposit route.** The lock deposit goes to OSF project `ec6wh` at `v47/` before 2027-02-12. Deposits after collection go to OSF by 2027-02-18; the project turns read-only on 2027-02-19, so deposits made later go to Zenodo (the programme convention of 2026-11-25).
- Study v1.22 Stage 2 refuses to run until the acquisition and scoring tags are on `origin`. Study v1.34's tag is checked when the availability record is written and again when the collection starts (record only).

---

## §5 Analysis plan

### §5.1 Coding

- **Mentions, URL removal, v0.19–v0.22 recognition:** v0.42's certified coder (`code_t4_v0_42.py`, blob `2d36735d512cf9e13b74010ba5a7f655fc7de0bc`), unchanged, for every wave, Carbon and both extra arms, through `code_t6_v0_47.py`, which imports v0.45's coder driver as it is and refuses unless the coder's blob equals the pin.
- **v0.23 recognition (Phase A, N3 only):** Claude Sonnet 5.5, the J1 winner of v0.45 (DEVIATIONS Entry 1: 216 of 216 binary agreements with Claude Sonnet 4.5; t₄ 72 of 72), with v0.45's request settings. The judge is the same at t₄, t₅ and t₆; no new parity run. The J1 record (`judge_parity_J1_v0_45.json`, SHA-256 `b4532543…`) is carried and given to the scorer with `--j1`, so P at t₄ and t₆ uses the Sonnet 5.5 codes at both waves. `code_t6_v0_47.py --judge` refuses unless that record names the judge as passed. If Claude Sonnet 5.5 is unavailable at t₆, v0.45's J1 rule is run again on its fallback before any t₆ answer is coded.
- **S-Q sensitivity:** v0.45 DEVIATIONS Entry 2's S-Q (typographic quotes normalised) is run on t₆ as on t₄ and t₅, as a sensitivity beside the primary coding (`quotes_v0_47.py`, once, after the primary scoring; it recodes all three waves from their raw files and makes no model call).

### §5.2 Computation

By a t₆ scorer (`score_v0_47.py`) that imports `score_v0_45.py` (and through it v0.42's functions) unchanged, tested on synthetic data before the lock, run once. It reads Carbon's records as Google's slot (after checking the served ID is Carbon's own), labels every verdict that includes the slot "model changed (Google slot)" where the slot is among the verdict's models, writes Grounding as PENDING (the carry script adds v1.22's verdict, with the label of §2.7, afterwards), computes the descriptives of §2.9 (items 3, 4 and 5 included), reports the median S1 call times, writes the brand table (§1.2 item 7), and requires the availability record, `--j1` and, for the t₅ values, v0.45's `v45_verdicts.json` exactly as it is at tag `v0.45-scoring-locked` (the SHA-256 of every file it reads is stored in the output: the raw files and coded tables of the three waves, v0.45's verdicts and unit table, the t₄ brand table, the J1 record and the availability record). It refuses unless the lock tag and the acquisition tag are on `origin`. The draft's status line reads "DRAFT scorer (r4); not locked".

### §5.3 Gates

G1 probe parity, G2 call parity, G3 t₄ parity (as v0.45 §5.3), and **G4 t₅ parity:** π̂ and φ recomputed from v0.45's coded t₅ tables equal v0.45's scored values exactly. G4 was run offline on 2026-12-12 against `v45_unit_table.csv` (SHA-256 `764503bf…`): 0 mismatches. The scorer runs it again at scoring.

### §5.4 Model drop rule and missing data

v0.45 §5.4 at each wave, on the slots. Google's slot has no S1 calls at t₆ by design, so the drop rule leaves it out of every S1 test. The labels of §2.1 follow the drop rule: a verdict carries "model changed (Google slot)" only when the slot is among its models, an UNDETERMINED verdict included.

### §5.5 Reporting

Every test and descriptive, including failures and undetermined results.

---

## §6 What t₆ provides to other studies

Grounding Paper B and study v1.34: the S1 answers of Fable and GPT-6 Astra with their search records and served IDs (no Google search-on answer exists). Study v1.22 Stage 2: the raw file at the acquisition tag, the coded tables (`osf/v47/data/coded/`) at the scored commit, and the brand table `v47_brand_table.csv` in v0.42's schema (§1.2 item 7). Study v0.49: the completion record (§4.6). Studies that read Grounding for t₆: the carry record `v47_grounding_carried.json` (§2.7), written after v1.22 Stage 2. Coverage Paper B: nothing (a re-ask is its own collection). Sentiment and Ranking: the S0 answers, stored. The extra arms' answers: the first wave of a possible next panel.

---

## §7 Limitations

1. Same model IDs do not prove the same models (undated IDs `gpt-6-astra`, `gemini-4-carbon`); MC_Served sees only served IDs.
2. Google's slot changed from Argon to Carbon. The t₄ → t₆ tests treat the slot as the unit and label it "model changed (Google slot)", so a change in Google's slot between t₄ and t₆ mixes drift with a model change; the sensitivity without the slot and Carbon's continuity with Argon are descriptive.
3. GPT-6 Astra is no longer on OpenAI's models page; it may be retired before or during t₆ (replacement rule, §4.3).
4. Three runs per wave; the drift test's smallest p is 0.001.
5. S1 answers depend on the web on the day.
6. t₆'s window (Fri Feb 12 to Sun Feb 14, 2027) ends on Valentine's Day; seasonal change in what the web says about skincare, cosmetics and spirits can enter S1, and t₆ cannot separate season from drift.
7. One market and language (US English).
8. The extra arms have one wave only; their cost is a proxy (GPT-6.3 Astra, Claude Opus 5.5), each priced from t₅'s usage of another model.
9. Carbon's cost rests on a ratio measured on 12 search-off calls of study v0.49's length check (thinking tokens recorded, 591 to 1,665 a call) against Argon calls on other prompts; t₆ makes no Carbon search-on call. The estimate is from t₅'s usage; the guard limits real spend.
10. Google's search-on answers are not collected at t₆, so the S1 tests, v1.22's Grounding leg and v1.34's comparators at t₆ run on two models (Fable and GPT-6 Astra) where t₄ and t₅ had three. The carried Grounding verdict compares a two-model G* at t₆ with a three-model G* at t₄ and carries a label (§2.7).
11. t₁–t₃ were asked of a different panel; comparisons with them are descriptive.
12. Arm A's `H_A7` is recorded UNDETERMINED under Arm A's own condition unless Arm A records a dated amendment before 2027-02-12 (§1.1).
13. Study v1.34's tag is recorded and never required: a missing tag on 2027-02-11 does not delay t₆ (§1.2 item 6).
14. The central estimate leaves $0.71 under the $80 pause; the answers declared for each pause (§4.5) replace a decision at the moment of the pause.

---

## §8 Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study re-asks questions against brand registries fixed in earlier phases (v0.19–v0.23); it performs no new brand selection, and each registry carries its source-phase conflict-of-interest handling forward unchanged (source records: v0.22 Declarations and v0.22 DEVIATIONS Entry 0, Part B; v0.19 pre-registration §2.3 and Declaration of interest, and the v0.19 paper's §5 and DEVIATIONS Entry 1 (panel composition); the corrected v0.19 record, the December 2026 revision of the v0.19 paper (§2.2, §5 Entry 1 and the Declaration of interest, with its correction of November 10, 2026), which supersedes the year given in the v0.19 pre-registration; v0.45 §8; v0.46 Declarations and DEVIATIONS Entry 0, as locked; wording of v0.64 §9 at tag `v0.64-prereg-r3`, punctuation adapted). In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands: Harman International (audio systems), Samsung SDI (battery cells) and Samsung Display (infotainment), characterized in the source phase as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B). Two supply ties of the same kind found since, with Tesla (Samsung Electronics semiconductor contract, 2025) and Hyundai (Samsung SDI battery supply agreement, 2023), are likewise non-competitive, with no brand-level overlap, and impose no restriction on registry composition (v0.46 DEVIATIONS Entry 0). In the audiophile-headphones registry, AKG was substituted with Denon before the v0.19 pre-registration lock because AKG's parent, Harman International, has been part of the author's employer's group since 2017. Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. Samsung's affiliate Cheil Worldwide, or its Iris agency, has done agency work for five registry brands used here (Chevrolet, BMW, Bentley, Jack Daniel's, Eucerin; v0.62 DEVIATIONS Entry 0, Part F); every Presence result is also reported without them and Denon (S-COI, 106 units; §2.9 item 5). Acquisition, coding and scoring are fully automated against the locked registries, and this pre-registration is locked and deposited before any study call. Samsung Electronics had no role in the design, conduct, analysis or reporting of this work.

**Financial interests.** Apart from the employment declared above, at the lock the author holds no shares, paid position or patent in any entity whose interests the results could affect; he plans to form a company, Third System, that would offer paid brand diagnostics based on the AIAS measure from 2027, and if it is formed before this study's paper, the paper will declare it. [VERIFY AT LOCK: confirm this sentence, or declare the Third System company instead if it exists by then.]

**Model developers compared.** Samsung Electronics has commercial relationships with, or has been reported in talks with, the developers of the panel's models: Google (Gemini in Galaxy devices; Google, February 25, 2026, https://blog.google/products-and-platforms/platforms/android/samsung-unpacked-2026/), OpenAI (a letter of intent of October 1, 2025 that names Samsung Electronics as a strategic memory partner; Samsung Newsroom, https://news.samsung.com/global/samsung-and-openai-announce-strategic-partnership-to-accelerate-advancements-in-global-ai-infrastructure) and Anthropic (reported foundry talks, July 2026; SamMobile, July 4, 2026, citing The Information, https://www.sammobile.com/2026/07/04/samsung-talks-make-2nm-ai-chips-anthropic-meta/). The author has no role in any of these relationships. The change of Google's slot from Argon to Carbon alters none of them.
**Funding.** Self-funded. **Ethics.** Not applicable; no human subjects. **Vendor terms.** The vendors' terms that bear on use of outputs, benchmarking, publication and acceptable use (Anthropic's Commercial Terms and Usage Policy; OpenAI's terms of use, usage policies and service terms; the Gemini API terms) are recorded at the lock in `vendor_terms_v0_47.txt`: URL, time of request, HTTP status, bytes, SHA-256 and the clauses relied on (the same record holds the model, pricing and deprecation pages of §4.3 and §4.5). The pages themselves are kept privately and are not deposited. [VERIFY AT LOCK]

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.

---

## §9 Lock procedure and change log

- **r0** (2026-11-30, commit `de5be87` on branch `t6-prereg-draft`): first draft, before t₅'s collection; unsent, unlocked, undeposited.
- **r1** (2026-11-30, commit `58163339`): r0 after a self-review against t₅'s lock; `CHANGES_r0_r1.md`.
- **r2** (2026-12-12, commit `d4aca911`, branch `t6-prep-r2`): Gemini 4 Carbon in Google's slot, block 4x after block 7, Carbon cost re-estimate, dependents table, budget options, r1's open decisions carried; `CHANGES_r1_r2.md`.
- **r3** (2026-12-12, commit `c62d5292`, branch `t6-prep-r2`): the six decisions approved on 2026-12-12 ("Ok", 1:59 pm US Central) and study v1.34's requests; `CHANGES_r2_r3.md`.
- **r4** (2026-12-12, branch `t6-prep-r2`, commit `4c9560e9`): the independent review of r3 (B1 to B9, S1 to S10, N1 to N19) and the pre-registrant's decisions D1 to D11 of 2026-12-12 (4:42 pm US Central); `CHANGES_r3_r4.md`. No hypothesis threshold or seed changed.
- **r5** (2026-12-12, this text, branch `t6-prep-r2`): the second-pass review of r4 (B1 to B4, S1 to S8, N1 to N9), applied where no new decision is needed; the ping result; the deposit of the locking code; `CHANGES_r4_r5.md`. No hypothesis, threshold or seed changed. Part b of r5 applies the decisions P1 to P4 (confirmed 2026-12-12, 6:40 pm US Central): a guard trip stops one model, the one-time Grounding carry script, the recorded $80 approval, and the projection pause that ends the run (§11). Part c (2026-12-13) applies the independent final check of r5 (B1, B2, S1 to S9, N1 to N12): the carry script's path to v1.22's Stage 2 file, the v0.19 sentence of §8, the lock helpers in the manifest, the lock-day run of the tests on `osf/v47`, the vendor-terms record's scope, the Grounding route, the stored input hashes, the v1.34 tag pattern, the completion record's content and a single reading of the replacement clause; the tag stays `v0.47-prereg-r5`; `CHANGES_r4_r5.md` lists each item. No hypothesis, threshold or seed changed.

**Text changed to follow the code (r4):**

- §4.4 lists every changed function of the fork and the five collection guards; §1.2 item 2 says the record builder is wrapped and that batched calls carry the batch's times.
- §2.7, §2.9 items 3 to 5 and §5.2 are what the scorer computes: the carried Grounding verdict from `v122_stage2.json` with its label, the legacy descriptive, the series sensitivity, S-COI, the brand table, `--j1`, `--component`, the stored input hashes.

**Code changed to follow the text (r4):**

- `_fork_v0_47.py` and the generated `acquire_v0_47.py`: GPT-6.3 Astra in the extra arm and the price table; the lock tag as one constant; the five guards; the record-only availability field; the two inherited comments about an earlier study neutralised; the dry run reads the r4 estimate.
- `score_v0_47.py`: the items above, the slot label only where the slot is among a verdict's models, the availability record required, `v45_verdicts.json` required at `v0.45-scoring-locked`.
- New files: `cost_t6_r4.py`, `gpt63_interface_ping_v0_47.py` (run once on 2026-12-12; the record is final), `code_t6_v0_47.py`, `lock_manifest_v0_47.py` (with the upload scan), `vendor_terms_v0_47.py`, `scaffold_v0_47.py`, `dependencies_v0_47.txt`, the lock helpers (`write_anchor_v0_47.py`, `osf_verify_v0_47.py`, `status_v0_47.py`, `write_availability_v0_47.py`), `quotes_v0_47.py`, DEVIATIONS and LOCK_STEPS.
- Tests: 114 tests; the dry run is saved as `dry_run_v0_47.txt`.

**Conflicts between text and code on a rule:** none stopped the work.

**Lock (decision D3).** The text locks only on the pre-registrant's explicit go with no open item; the automatic 24-hour lock of earlier drafts is dropped. The order is v0.64 §10's: manifest, commit, tag, push, anchor, deposit of `v47/prereg` and `v47/anchor` after the upload scan, SHA-256 verification, then the availability record and the first call. The scaffold from `osf/t6_draft/` to `osf/v47/` and the branch `v0.47` is a lock-day step; every file it copies exists and is tested in r4 (`LOCK_STEPS.md`). Between sending and the lock, clarifications that change no hypothesis, threshold, test, seed, panel, probe or decision rule are logged in `anchor/DEVIATIONS.md`; any other change reopens the text. Items marked [VERIFY AT LOCK] are settled first.

### §9.1 t₅ values read into this text

Read on 2026-12-12 from t₅'s locked outputs.

| Item | Value | Source | Used in |
|---|---|---|---|
| t₅ raw file | 876 lines; SHA-256 `457ba68b4918670b2dee9a508c2e83bf5b2dad18477dd638aa0a1037b682a3eb`; first call 2026-12-03 06:07:37 UTC, last call end 08:36:23 UTC | `osf/v45/data/t5_raw.jsonl` at `v0.45-acquisition-locked` (commit `f8c1c76b`) | §2.1, §4.5, MC_Served |
| t₅ coded tables (v0.23 codes from Claude Sonnet 5.5) | ten files; SHA-256 prefixes: v19 A `070a42ac`, v19 B `fe387974`, v20 A `a059d150`, v20 B `dfd87d5d`, v21 A `778f8c51`, v21 B `8d2db644`, v22 A `70895b1e`, v22 B `7149b88e`, v23 A `a5e31c7d`, v23 B `5b97dc60` (full values in the lock manifest header) | `osf/v45/data/coded/` at `v0.45-scoring-locked` (commit `2d83c30f`) | §2.1, G4 |
| t₅ scored values | `H_Stab_Presence` CONFIRMED (ρ 0.9679, p 0.0001, n 112, N3 in S0); `H_Stab_Consistency` CONFIRMED (ρ 0.6873, n 78); `H_Stab_Drift` CONFIRMED (p_exact 0.293, SR 0.9974); `H_Stab_Search_Presence` CONFIRMED (ρ 0.9549). `v45_verdicts.json` SHA-256 `0e76b956…`; `v45_unit_table.csv` SHA-256 `764503bf…` | `osf/v45/` at `v0.45-scored` (commit `f6827c71`) and `v0.45-scoring-locked` | §2.6, G4 |
| t₅ manipulation checks | MC_Complete 876 of 876; MC_Served 0 mismatched; MC_Probe_Parity pass; MC_Gap 22.13 days (pass); models dropped: none; MC_Search: Argon used search in 14 of 90 S1 calls (flag), GPT-6 Astra 84, Fable 78; MC_Budget $72.90 recorded for calls plus the $2.50 reserve | `v45_verdicts.json` | §2.1 common panel, §2.8 |
| t₅ recorded usage per model and block | read by `cost_t6_r4.py` (usage fields only) | t₅ raw file | §4.5 |
| t₅ S-Q outputs | not needed: `quotes_v0_47.py` recodes all three waves from their raw files | v0.45 DEVIATIONS Entry 2 (definition) | §5.1 |
| t₅ collection dates | first call 2026-12-03 06:07 UTC, last 08:36 UTC | t₅ raw file | MC_Gap, §4.6 |
| G4 | run offline: 0 mismatches against `v45_unit_table.csv` | scorer function `t5_parity` | §5.3 |

---

## §10 Files

Deposited at the lock (OSF `ec6wh`, `v47/prereg` and `v47/anchor`; the scaffold builds `osf/v47/` from the draft tree):

- `osf/v47/prereg/`: `PRE_REGISTRATION_v0_47.md` (this text, revision r5), the five CHANGES files (`CHANGES_r0_r1.md` to `CHANGES_r4_r5.md`), `LOCK_STEPS.md`, `probes_v0_47.jsonl` (byte copy, SHA-256 `7aa246ee…`) and `probe_parity_v0_47.json`, `cost_estimate_t6_r4.json` and `.txt`, `dry_run_v0_47.txt`, `availability_template_v0_47.json`, `vendor_terms_v0_47.txt`, `gpt63_interface_ping_v0_47.json`, `LOCK_MANIFEST_v0_47.sha256` (covering the files of `prereg/`, `scripts/`, `lock/` and `sensitivity/`).
- `osf/v47/scripts/`: `_fork_v0_47.py`, `acquire_v0_47.py` and `budget_v0_47.py` (generated), `fork_parts/`, `score_v0_47.py`, `code_t6_v0_47.py`, `cost_t6_r4.py`, `gpt63_interface_ping_v0_47.py`, `lock_manifest_v0_47.py`, `vendor_terms_v0_47.py`, `scaffold_v0_47.py`, `dependencies_v0_47.txt`, `tests/` (with `run_all_v0_47.py`). They import `osf/v45/scripts/` and `osf/v42/scripts/` unchanged; a test checks that neither directory differs from its locked state.
- `osf/v47/lock/`: `write_anchor_v0_47.py`, `osf_verify_v0_47.py`, `status_v0_47.py`, `write_availability_v0_47.py`, `set_models_reverified_v0_47.py`, `write_completion_v0_47.py`, `record_approval_v0_47.py`, `carry_grounding_v0_47.py`. `osf/v47/sensitivity/`: `quotes_v0_47.py`. `osf/v47/anchor/`: `DEVIATIONS.md` (entries are appended after the lock) and, at the lock, `osf_anchor_v0_47.json`. `osf/v47/prereg/LOCK_STEPS.md` is listed with the prereg files above. The locking deposit holds `scripts/`, `lock/` and `sensitivity/` under `v47/prereg/` and `anchor/` under `v47/`; only old drafts and the r1 cost files stay out.

Kept in the repository and out of the deposit: the earlier draft revisions r0 to r3 of this text and the cost files of r1 and r2 (decision D11). The vendor pages are kept privately.

---

## §11 Decisions and open items

**Decided on 2026-12-12 (the pre-registrant, 4:42 pm US Central, on the defaults of the review of r3); applied in r4.**

1. **D1. The v1.34 tag is record only.** If study v1.34's tag is not on origin when the availability record is written, t₆ still collects on schedule; no start shift. The field is required, `false` is accepted and logged, and `MC_Available` reports it (§1.2 item 6, §4.3).
2. **D2. GPT-6.3 Astra** (`gpt-6.3-astra`, released 2026-12-11, $8 / $40) is the OpenAI extra arm and rule 2's replacement if GPT-6 Astra retires; the interface ping ran on 2026-12-12 and passed (§4.3).
3. **D3. Lock only on an explicit go with no open item**; no automatic lock (§4.6, §9).
4. **D4. S-COI**, a descriptive on 106 units (§2.9 item 5, §8).
5. **D5. Grounding stays carried** (R2-D kept); the verdict is labelled as a reduced-panel comparison, and a like-for-like two-model retest is requested of study v1.34 (§2.7).
6. **D6. Arm A's `H_A7`** is recorded UNDETERMINED, with its t₄ → t₅ exploratory fallback, unless Arm A records a dated amendment before 2027-02-12 (§1.1).
7. **D7. Answers declared in advance for each pause** (§4.5); the projection answer is confirmed as P1 below.
8. **D8. Financial-interests sentence**: confirmed at the lock, or the Third System company declared instead if it exists by then [VERIFY AT LOCK] (§8).
9. **D9. The five collection guards** (§4.4).
10. **D10. No paid check** other than the GPT-6.3 Astra ping (§4.3).
11. **D11. Deposit** the locking text, the CHANGES files and the code that locks (`scripts/`, `lock/`, `sensitivity/`, `LOCK_STEPS.md`); old drafts and the r1 cost files stay out (§10). In r4 this line was read as leaving the code out; r5 corrects that.

**Carried from earlier revisions:** the six decisions of 2026-12-12 (1:59 pm) in r3: R2-D, the provider-slot reading (D12), Grounding carried (D16), Carbon synchronous, the financial-interests sentence, no lock-day Carbon search-on check.

**Open at the lock** (each is a [VERIFY AT LOCK] item in `LOCK_STEPS.md`): the financial-interests sentence (D8); the vendor pages and prices of §4.3 and §4.5; the vendor terms record (§8); the models-re-verified step (LOCK_STEPS step 1); the locked wording of the draft labels (LOCK_STEPS step 0, item 7); v1.22's agreement to create the tag `v1.22-stage2-scored` (§2.7; LOCK_STEPS step 0, item 8); Arm A's amendment, if any (§1.1); the dependents table (§1.1) against the current repository; SDK versions (§4.4).

**Decided on 2026-12-12 at 6:40 pm US Central (the pre-registrant, on the four defaults of the review of r4); applied in r5 part b.**

1. **P1.** At a projection stop the run ends after block 5; blocks 6, 7 and 4x are not collected (§4.5).
2. **P2.** A guard trip stops only that model for the rest of the wave and the others continue; a model restarts only with `--clear-guard` naming it and a written note (§4.4, §2.8).
3. **P3.** A one-time script, `lock/carry_grounding_v0_47.py`, writes `v47_grounding_carried.json` after v1.22 Stage 2, under the checks of §2.7.
4. **P4.** The $80 approval with the decision D7 note is recorded once, before the first call, by `lock/record_approval_v0_47.py`; the $100 stop does not change (§4.5).

None changes a hypothesis, threshold or seed.

**Notes for the owners of v1.22 and v1.34.** (a) Whether a two-model G*_t6 against a three-model G*_t4 is a fair comparison is for v1.22's owner; t₆ labels it and changes nothing (§2.7). (b) Study v1.34's P6 arm precondition (t₆'s running total after block 7 at most $40 on the Anthropic and OpenAI lines) reads as unreachable at about $64 at central for those two lines, and its §3.1 and §3.3 differ on whether Google's S1 answers are analysed; both are for v1.34's owner.

**Carried unchanged from r1:** extra-arm scope (S0 category questions × 3, no judge calls); version number v0.47 (seeds 470041–470047 stay if it changes); window Fri 2027-02-12 00:00 US Central, at most 72 hours, hard end Sun 2027-02-14 23:59:59 US Central; MC_Gap ranges 75–110 days from t₄ and 55–90 days from t₅; S-Q sensitivity on t₆; thresholds as t₅ (Presence 0.70 / 0.50; Consistency 0.50 / 0.30, n ≥ 40; components 0.50 / 0.30, n ≥ 30, and the same bars for `H_Series_Presence`).

Resolved earlier: block order (4x after block 7, v1.34's D6) and Gemini 4 Carbon's availability (generally available on the Gemini API; r1's restricted reading held for Google Cloud only).

---

## §12 Deviations from t₅'s lock (v0.45 r1, tag `v0.45-prereg-r1`), each with its reason

| # | t₅ (locked) | t₆ (this draft) | Reason |
|---|---|---|---|
| D1 | Hypotheses on t₄ → t₅ (`H_Stab_*`, seeds 450041–450046) | The same tests on t₄ → t₆ (`H_Stab3m_*`, seeds 470041–470046) plus `H_Series_Presence` (seed 470047) | the three-month question and the series; thresholds unchanged |
| D2 | Panel N3 only; rule 6: a newer flagship "is not added" | N3 plus GPT-6.3 Astra and Claude Opus 5.5 (S0 category questions) | the t₆ panel rule; v0.42 §6 allows an extra arm if the wave fits its $100 budget; extra arms never enter a stability test; GPT-6.3 Astra is OpenAI's flagship since 2026-12-11 (decision D2 of 2026-12-12) |
| D3 | 876 calls, blocks 1–7 | 966 calls: 786 N3 (Google's slot asked in S0 only) + 180 in block 4x | D2, D15 |
| D4 | At the high estimate only the projection pause applies (after block 5) | Block 4x runs last; at the central estimate no pause falls before block 4x ends ($79.29 in all, $0.71 under the pause); at the high estimate the projection pauses after block 5 and the run ends there; the answer to each pause is declared in advance (§4.5) | Carbon's cost and the dropped Google search-on calls (§4.5), block order (§4.2), decision D7 |
| D5 | J1 parity run before collection; judge reserve covers parity and coding | No parity run (J1 passed, Entry 1); same judge at three waves; reserve unchanged at $2.50 | Claude Sonnet 5.5 is active until at least 2027-09-28 |
| D6 | t₄ dependency: window moves if t₄ is late | Window anchored to t₄; t₅ absence would make the t₅ tests UNDETERMINED | t₆ is the +3-month wave of v0.42 §6 |
| D7 | MC_Gap 14–35 days | 75–110 days (t₄), 55–90 days (t₅) | wave spacing |
| D8 | Price table: three panel models and two judges | adds GPT-6.3 Astra ($8 / $40) and Gemini 4 Carbon ($4 / $20) | D2, D12 |
| D9 | Cost from t₄'s usage at t₅ prices | the same method on t₅'s usage at t₆ prices; Carbon by the v0.49 ratios; the two extra arms by proxy | t₅ is collected and scored |
| D10 | S-Q a deviation entry (Entry 2) after the lock | S-Q declared in the pre-registration | carried from t₅ |
| D11 | G1–G3 | adds G4 (t₅ parity) | three waves |
| D12 | Google's slot: Gemini 4 Argon. Rule 3: the replacement enters no t₄ → t₆ test | Gemini 4 Carbon in the slot, by v0.45 §4.3 rule 2; the slot is the unit of the t₄ → t₆ tests and labelled "model changed (Google slot)" (departs from rule 3, as study v1.34's D3); Consistency measurable; a sensitivity without the slot is descriptive | Argon deprecated, routed to Carbon from 2026-12-15 (§4.3); pre-registrant's decision of 2026-12-12 |
| D13 | Block 4x does not exist; blocks identified by (phase, condition, run) | Block 4x after block 7; blocks identified with a panel tag | study v1.34's request (D6 of that study); the identity fix (§9) |
| D14 | `MC_Complete` on the full N3 panel | adds `MC_Complete_t6_panel` (786 calls, flag only) and a served-ID rule | D12, D15 |
| D15 | Google's slot asked in S0 and S1 (292 calls) | Google's slot asked in S0 only (202 calls); S1 tests on Fable and GPT-6 Astra, label "reduced panel" | budget decision R2-D (2026-12-12) |
| D16 | Grounding leg: v0.45 §2.6, carried when v1.22's retest exists | the same rule; t₆ computes none and carries v1.22 Stage 2's `HB45_t4t6` after t₆'s scoring run | one test, one owner (2026-12-12) |
| D17 | Availability record: models only | adds `v1_34_prereg` (every tag found by the pattern `refs/tags/v1.34-prereg-r*`, and a boolean `on_origin`) and `models_list_checked`; the acquisition script requires the field and accepts false | study v1.34's decision D4, as amended by decision D1 (record only) |
| D18 | No collection guards beyond t₅'s | five guards: length-limit stop, MC_NoSearch, MC_Served re-send and stop, key hygiene, lock guard; a trip stops only that model (§4.4) | decision D9; the programme rules of v0.46 and v0.64 |
| D19 | No S-COI | S-COI descriptive on 106 units (§2.9 item 5) | decision D4; v0.62 DEVIATIONS Entry 0, Part F |
| D20 | Unit table only | adds `v47_brand_table.csv` in v0.42's schema (§1.2 item 7) | study v1.34 and v1.22 read a brand table |
| D21 | Pauses decided when they occur | the answer to each pause is declared in advance (§4.5) | decision D7 |
| D22 | Lock 24 hours after the filled text reaches the pre-registrant | lock only on an explicit go with no open item (§4.6) | decision D3 |
| D23 | Carried Grounding verdict unlabelled | labelled "reduced panel at t₆" when two models; only `v122_stage2.json` is accepted, read at the commit tagged `v1.22-stage2-scored`; the leg is PENDING at t₆'s scoring run (§2.7) | decision D5 |

Unchanged: probes (byte-identical), registries, conditions, decoding, call modes of N3 (Carbon synchronous), call policy, retry, guard rules ($80, $100, projection after block 5), coder pin, scorer functions, drop rule, verdict labels and thresholds.
