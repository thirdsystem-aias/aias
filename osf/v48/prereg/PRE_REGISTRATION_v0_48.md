# r2, Thu Dec 3 2026 (US Central): locked Thu Dec 3, 2026 (tag v0.48-prereg-r1), not deposited

# AIAS Presence Measurement Protocol: Pre-Registration of the Option B panel-overlap study (B1), v0.48, revision r2

## Changes from r1

| Section | Change | Source |
|---|---|---|
| Header, §9 | Study number v0.48 (provisional until the lock tag); lock rule is Pablo's 8:18 am rule (locks on his ok through the control chat, or 24 h after it reaches him if he says nothing); L5 start moved earlier: from Thu Dec 3 20:00 UTC at the earliest, once the OSF anchor is confirmed and no other paid run is going; Mon Dec 7 06:00 UTC stays the latest planned start; window end unchanged (Thu Dec 10 05:59:59 UTC) | Pablo, Thu 12/3, 8:17 to 8:18 am; control chat 8:20 am (2), (3) |
| §2.1, §9 | t₅ facts with times to the second; t₅ tags cited (`v0.45-acquisition-locked` f8c1c76, `v0.45-scoring-locked` 2d83c30, `v0.45-scored` f6827c7) | control chat 8:20 am (3), (4), (6) |
| §2.3 | Parameter table corrected from the code: v0.20 to v0.22 send `max_tokens` 64 (yes/no) and 2,048 (recall) to Anthropic and OpenAI, not 1,024 (1,024 is only the function default, never passed); v0.19 runner read (1,024 caps, no temperature). (b) and (c) closed: Gemini's output limit with no cap sent is 65,536 tokens (models.get, Dec 3). What L5 sends does not change: it is what each runner sends, now checked by the kit's tests | this lane, code read Dec 3; Gemini API models.get, Dec 3 14:25 UTC |
| §2.3, §5, §10 | Acquisition kit built and tested on branch `option-b-kit` (fork, M2 filter, guard, provenance, MC_Served, probe-hash gate, one-collection check; 17 tests pass; dry run 710 stub calls, 0 network attempts) | this lane, Dec 3 |
| §3.1, §3.2 | Free models-list checks of Dec 3: both Anthropic organizations serve `claude-opus-4-5` (current one used); OpenAI lists the four GPT IDs; Gemini API reaches both 2.5 models. Provider pages re-read Dec 3 (dates unchanged) | models lists 14:25 UTC; vendor pages read Dec 3 |
| §4.1 | Seeds fixed to the study number: 480041, 480043, 480044, 480045 | v0.45 seed pattern (450041 ...) |
| §4.4 | Index Presence formula confirmed from the Index builder | website `scripts/explore_data.py` (origin/main 84327b5); `osf/methodology/v1_9/scripts/score_v1_9.py` at `aias-2-0-data-locked` |
| §7 | Prices re-read on the vendors' pages Dec 3 (all unchanged); per-cell High values now shown; row totals shown to five decimals so the columns add up (r1's High column summed to $2.4889 against $2.4888 shown); guard worst case computed ($22.28 with every call at its cap) | vendor pages Dec 3; `osf/v48/prereg/cost_v48.json` |
| §11 | Supply sentence worded as the v0.41 declaration text sent to SSRN on Dec 3 (no em dashes) | control chat 8:20 am (1) |
| §8, limitation 4 | Gap to t₅ restated from the new start | control chat 8:20 am (3) |
| Open items | Items 1, 3, 5, 6, 7, 8 closed; item 10 partly | this lane |

---

**Study:** Panel overlap for the AI Presence Index (Option B, variant B1). Bridges the fixed 2024 to 2025 panel and the newest-models panel on all 112 Index brands, so that the Index's score series can be calibrated across the panel change: t₅ (v0.45) is the new-panel half; a legacy round on the five panel models still served (L5) is the old-panel half, collected right after t₅ and before Jan 14, 2027.
**Study number:** v0.48 (provisional until the lock tag `v0.48-prereg-r1`). Checked Dec 3 against branches, tags and `osf/` folders: v0.7 to v0.46, v0.62, v0.63, v0.65 and v1.x are in use; the t6 draft (`t6-prereg-draft`, 1fc2a4b) holds v0.47 provisionally; nothing uses v0.48.
**Design:** L5 = the t₃ (v0.41) legacy design, repeated with Claude Sonnet 4.5 removed: the same 142 probes (112 brand questions, 30 category questions; five omnibus substrates v0.19 to v0.23), the same verbatim per-substrate runners and their own call parameters, one run, no search: 5 × 142 = 710 calls. The new-panel half is t₅'s S0 answers on N3, collected under t₅'s own locked pre-registration (`v0.45-prereg-r1`); this study adds no call to t₅ and changes nothing in it.
**Pablo's decision (Wed 12/2, 10:28 pm):** "the runner drafts the overlap pre-registration now (B1: t5 as the current-panel half and a legacy round on the five models still served, right after t5; $2.41 central, $2.95 high), acquired before Jan 14, 2027, with Sonnet 4.5 recorded as missing".
**Pablo's decisions (Thu 12/3, 7:47 am and 7:55 am):** Option B plans for all five legacy models, with a pre-registered served-model check (MC_Served, §3.2: the modelVersion each response reports); if another model answers for `gemini-2.5-flash`, that model is dropped and recorded as a limitation. Old and new series join by ordinal splice (§4.7). The draft keeps the settings the code ran with (§2.3). The overlap round takes brands off Watch when the splice is established (§4.6 first row) and not otherwise. Lock about Fri Dec 4; legacy round Mon Dec 7 06:00 UTC.
**Pablo's decision (Thu 12/3, 8:17 to 8:18 am):** a new pre-registration locks as soon as he says ok to it through the control chat, or 24 hours after it reaches him if he says nothing, whichever comes first; anchored on OSF before any acquisition; one paid collection on the Mac at a time; $100 cap per paper. Asked: close the open items so this study can lock today, and propose the earliest legacy-round start the one-collection rule allows.
**Budget:** estimate $2.41 central, $2.95 high at the prices read on the vendors' pages on Dec 3 (§7). Guard [proposed]: pause at $5, hard stop at $10, from recorded usage, judge included. Inside the program's $100 cap per paper.
**Pre-registrant:** Pablo Ulpiano González Castro.
**Status:** r2, written Thu 2026-12-03 by a lane of the AIAS runner, from r1 and the control chat's 8:20 am read. No paid call was made for this revision: the vendors' pricing, model and deprecation pages were read (free), and one free models-list request was made to each provider. Locks on Pablo's ok through the control chat, or 24 hours after it reaches him if he says nothing, whichever comes first.
**Marks:** **[proposed]** = a value or rule this lane chose; Pablo can change it before the lock. **[decided]** = fixed by Pablo (date and time given).

---

## §1 Purpose

The AI Presence Index ranks 112 brands in five categories on a fixed panel of six 2024 to 2025 models (Claude Opus 4.5, Claude Sonnet 4.5, GPT-4o, GPT-4o mini, Gemini 2.5 Flash, Gemini 2.5 Flash-Lite). That panel is being retired. Read on the providers' pages on Dec 3, 2026: Claude Sonnet 4.5 (`claude-sonnet-4-5-20250929`) was retired on Anthropic-operated platforms on Nov 30, 2026 (Amazon Bedrock still serves it as deprecated); Claude Opus 4.5 (`claude-opus-4-5-20251101`) has been deprecated since Nov 23, 2026, tentative retirement Jan 22, 2027; GPT-4o (`gpt-4o-2024-08-06`, `gpt-4o-2024-11-20`) and GPT-4o mini (`gpt-4o-mini-2024-07-18`) shut down on Jan 14, 2027 (replacement `gpt-6-luna`, notice Oct 14, 2026); Gemini 2.5 Flash and Flash-Lite are not deprecated and "will continue to be served until further notice". The Index rules allow a move to current models only through a pre-registered overlap: one round measured on both panels, the link rule fixed before scoring, and the old series kept and labeled.

No wave so far measured the 112 brands on both panels in one round. The nearest pair is t₃ (v0.41, legacy six, Nov 9) and t₄ (v0.42, N3, from Nov 11 02:57 UTC), about two days apart; v0.42's `H_Gen_Presence` compared them (ρ_pw = 0.8285, CONFIRMED; 0.8274 after the straight-quote recode, `osf/v45/anchor/DEVIATIONS.md` Entry 2), but it was pre-registered as a generation test; a splice for the Index was never its question.

This study answers one question before the data exist: **do the old panel (as it can still be measured, L5) and the new panel (N3) order the Index brands closely enough, on nearly the same days and the same questions, for the Index to carry its series across the panel change; and if so, how the two series are joined.**

## §2 Design

### §2.1 The two halves

| Half | Panel | What is asked | When | Governed by |
|---|---|---|---|---|
| New (t₅) | N3: Claude Fable 5.2 `claude-fable-5-2`, GPT-6 Astra `gpt-6-astra`, Gemini 4 Argon `gemini-4-argon` | t₅'s full design (876 calls); this study uses only the S0 answers: Phase B S0 runs 1 to 3 (blocks 1 to 3) and Phase A S0 run 1 (block 4) | Thu 2026-12-03. Attempt 1 started 06:00:11Z and was refused by its own guard at 06:00:41Z (it counted the kit's own launch as another paid collection), 0 calls sent; relaunch log created 06:07:36Z, first request 06:07:37Z, last answer 08:36:23Z (2:36 am CT); 876 of 876 answered; $75.40 recorded (`_runner_tmp/t5_arm/status.json`; DEVIATIONS Entry 3, 66da3ed) | `v0.45-prereg-r1` (locked). Data locked: `v0.45-acquisition-locked` f8c1c76; coded and scored: `v0.45-scoring-locked` 2d83c30, `v0.45-scored` f6827c7 (all on origin). Nothing here changes t₅ |
| Old (L5) | the legacy six minus Claude Sonnet 4.5 (§3) | the t₃ design: 142 probes, one run, no search, the t₃ runners' own parameters | from Thu Dec 3 20:00 UTC at the earliest, under the conditions of §9 [proposed]; Mon Dec 7 06:00 UTC is the latest planned start [decided, Pablo 12/3 7:47 am]; before Jan 14, 2027 | this pre-registration |

### §2.2 Probes and brands

The same 112 brand units and the same 142 probes as t₁ to t₅. L5 uses t₃'s probe artifacts, each re-hashed against the eight SHA-256 values of `osf/v41/prereg/acquisition_manifest_v41.md` before any call: the kit refuses to start unless 8 of 8 match (checked Dec 3 on branch `option-b-kit`: 8 of 8), and scoring halts on any mismatch (G1). t₅'s probe file is byte-identical to t₄'s (`probes_v0_45.jsonl`, SHA-256 `7aa246ee…23aa`), and t₄'s probes match t₃'s 8 of 8 (v0.42 §4.1). Per model: 88 yes/no recognition questions (v0.19 16, v0.20 24, v0.21 24, v0.22 24), 24 open recognition questions (v0.23), 24 category questions (six per substrate, v0.19 to v0.22) and 6 category questions (v0.23) = 142 calls. No system prompt. No brand is added, removed or renamed.

### §2.3 L5 call parameters (the t₃ runners, unchanged)

L5 runs t₃'s dispatcher design: `osf/v48/scripts/run_acquisition_v48.py`, a fork of `osf/v41/scripts/run_acquisition_v41.py` over the verbatim per-substrate runners, in t₃'s environment (`~/aias/.venv-v41`: Python 3.14.4, anthropic 0.97.0, openai 2.33.0, google-genai 1.74.0, google-generativeai 0.8.6), in t₃'s order (v0.20, v0.21, v0.22, v0.23, v0.19) and with t₃'s arguments (6 workers where the runner takes them). The parameters are whatever each runner sends; they differ by substrate, and this study keeps them as they are, because the old-half answers must be comparable with the old series. Read in the code on Dec 3 (branch `option-b-kit` = `v0.45-scored` f6827c7 plus `osf/v48/`):

| Substrates | Runner | What it sends |
|---|---|---|
| v0.19 | `osf/v19/run_v0_19.py` through `protocol/providers.py` | Anthropic and OpenAI `max_tokens=1024`; Google `generation_config={"max_output_tokens": 1024}`; no temperature; one call at a time; up to 3 attempts on rate-limit, 5xx or timeout errors |
| v0.20 to v0.22 | `scripts/run_acquisition_v20.py`, `_v21.py`, `_v22.py` (`call_llm`) | Anthropic and OpenAI: `max_tokens=64` for the yes/no questions (Phase A) and `max_tokens=2048` for the recall questions (Phase B); the function's default of 1,024 is never used, because both call sites pass a value. Gemini: `generate_content(prompt)` with no generation config (no output cap, no temperature). Up to 4 attempts per call; 6 workers |
| v0.23 | `scripts/acquire_v0_23.py` | `temperature=0.0` and a 2,048-token cap for all three providers; one call at a time |

**Settled (a) [decided, Pablo 12/3 7:47 am]:** "The draft keeps the settings the code ran with (1,024-token cap, no temperature)." r2 correction of the description, not of what is sent: the 1,024 cap is the v0.19 setting; v0.20 to v0.22 send 64 and 2,048 to Anthropic and OpenAI and no cap to Gemini; v0.23 sends temperature 0 and 2,048. L5 sends exactly what each runner sent at t₃, and the kit's tests check every one of the 710 calls against this table. **(b) closed:** the v0.19 runner was read (row above). **(c) closed:** with no cap sent, Gemini 2.5 Flash and Flash-Lite answer up to their output limit, 65,536 tokens each (Gemini API `models.get`, Dec 3 14:25 UTC: `outputTokenLimit` 65536, version 001); this sets the guard's worst case (§7).

**The only changes around the runners (none inside them).** The fork (i) removes Claude Sonnet 4.5 (`claude-sonnet-4-5`, slot M2) from each runner's model list from outside: v0.20 and v0.21 through the registry dict it passes in, v0.22 through the registry its loader returns, v0.23 through the module's `MODELS` list, v0.19 through a filtered copy of the query batch; (ii) wraps each SDK call (retries included) with the budget guard and the provenance sidecar; (iii) runs the probe-hash gate and a one-collection check before any call; (iv) writes to `osf/v48/data/` and gives v0.22 the hashed pre-registration module path explicitly (byte-identical to the file t₃ read from the default path, SHA-256 `431f919c…`). The runner files are unchanged (`git diff` against f6827c7 shows changes only under `osf/v48/`).

**Kit tests (all pass, 17 of 17; §10).** On local fakes at the four SDK boundaries, with network connections disabled (0 attempts): t₃'s own dispatcher sends 852 calls; the fork with the filter off sends the same multiset of calls (substrate, phase, SDK, model, prompt, cap, temperature); with the filter on, the same multiset minus every M2 call: 710 calls, 142 per model, in the per-substrate counts of §2.2; every call carries the parameters of the table above; the sidecar records the returned model ID for every call; MC_Served passes on t₃'s IDs and drops a model when another model answers for `gemini-2.5-flash` or another dated snapshot answers for `gpt-4o`; the guard blocks before sending at the hard stop, reserves 65,536 output tokens for an uncapped Gemini call, charges thinking tokens, and pauses a full run at $5 with no call sent unrecorded; the probe-hash gate refuses a changed registry with no call sent; the one-collection check sees another collection and not itself.

### §2.4 Coding

- v0.19 to v0.22 mentions and recognition: t₃'s coder (`osf/v41/scripts/v41_code_t3.py`), unchanged.
- v0.23 recognition (24 open answers × 5 models = 120): `claude-sonnet-5-5`, the judge that passed J1 against Sonnet 4.5's codes (216 of 216 binary agreement: t₃ 144 of 144, t₄ 72 of 72; exact R-level 136 of 144 and 72 of 72; 0 R_ERR; `osf/v45/data/judge_parity_J1_v0_45.json`), with t₅'s request settings (§5.1 of v0.45). The same judge coded t₅'s v0.23 answers under v0.45 (step 13.1, ce9ab6e), so both halves of the overlap have one judge. Sonnet 4.5's t₃ codes stay the locked t₃ values; J1's binary agreement on t₃ was 144 of 144, so the binary codes are the same either way. (J1's file stores the t₄ codes; the t₃ codes stay in t₃'s locked files.)
- t₅ is coded and scored under v0.45; this study reads its coded tables.

## §3 Panel: exact model IDs and snapshot handling

### §3.1 The five L5 models

All five are planned for L5 [decided, Pablo 12/3 7:47 am]; MC_Served (§3.2) decides at collection time whether each one's answers count.

| Slot | Model | Requested ID (as at t₃) | Served at t₃ (Nov 9) and v0.40 legacy arm (Nov 17) | Provider status, read Dec 3 | Free check, Dec 3 14:25 UTC |
|---|---|---|---|---|---|
| M1 | Claude Opus 4.5 | `claude-opus-4-5` | `claude-opus-4-5-20251101` | Deprecated Nov 23, 2026; tentative retirement Jan 22, 2027 (Anthropic model deprecations page) | `GET /v1/models/claude-opus-4-5` → `claude-opus-4-5-20251101` on both the current and the legacy organization |
| M3 | GPT-4o | `gpt-4o` (bare alias) | `gpt-4o-2024-08-06` | Shutdown Jan 14, 2027 for `gpt-4o-2024-08-06` and `gpt-4o-2024-11-20`, replacement `gpt-6-luna`, notice Oct 14, 2026 (OpenAI deprecations page) | `gpt-4o` and `gpt-4o-2024-08-06` in the models list |
| M4 | GPT-4o mini | `gpt-4o-mini` | `gpt-4o-mini-2024-07-18` | Shutdown Jan 14, 2027, same row pattern | `gpt-4o-mini` and `gpt-4o-mini-2024-07-18` in the models list |
| M5 | Gemini 2.5 Flash | `gemini-2.5-flash` | `gemini-2.5-flash` (undated) | Not deprecated; "will continue to be served until further notice" (Gemini models page, updated 2026-10-28) | `models.get` 200, version 001, output limit 65,536 |
| M6 | Gemini 2.5 Flash-Lite | `gemini-2.5-flash-lite` | `gemini-2.5-flash-lite` (undated) | as M5 | `models.get` 200, version 001, output limit 65,536 |

Served IDs at t₃: `osf/v41/data/v41_provenance.csv` and `acquisition_manifest_v41.md`.

**Missing:** M2, Claude Sonnet 4.5 (`claude-sonnet-4-5` → `claude-sonnet-4-5-20250929` at t₃). Retired on Anthropic-operated platforms Nov 30, 2026; Amazon Bedrock is not used (a different serving path is a different call). `GET /v1/models/claude-sonnet-4-5` answered 404 on both organizations on Dec 3. It is recorded as missing in every table of this study and is never imputed.

### §3.2 Snapshot handling

- Each L5 call requests the ID t₃ requested (aliases, as the verbatim runners do) and the sidecar records, per SDK call: substrate, phase, call index, alias, returned model ID, finish reason, input, output and thinking tokens, the cap requested, the call's cost and the cumulative spend, time.
- **MC_Served (decision rule) [decided, Pablo 12/3 7:47 am].** The pre-registered served-model check reads the model version each response reports (Anthropic and OpenAI `model`; Gemini `model_version`). A model's answers count as L5 only if every answered call returns t₃'s served ID for it (table above). A different dated snapshot of the same model (e.g. `gpt-4o-2024-11-20` for `gpt-4o`) or any other model (e.g. another model answering for `gemini-2.5-flash`) makes that model's calls "not served as at t₃": the model is dropped from L5 under §5.4, its answers are kept and reported descriptively, and the drop is labeled and recorded as a limitation (§8). A pinned dated ID is never substituted mid-study. Implemented in `osf/v48/scripts/mc_served_v48.py`.
- **GPT-4o.** The bare alias served `gpt-4o-2024-08-06` at t₃ and v0.40; that snapshot ends Jan 14, 2027, so the alias's target after that date is unknown and the L5 window ends well before it.
- **Anthropic key (closed).** Both the current and the legacy organization serve `claude-opus-4-5` (Dec 3). L5 uses the current organization (`ANTHROPIC_API_KEY`, the variable the runners read). The key's variable name is recorded in the run log; no key is printed.
- **Gemini access.** `model_cutoffs.csv` (Nov 8) records both Gemini 2.5 models as "access limited to prior users (Gemini API)"; the Gemini API changelog entry of Sep 18, 2026 limits 2.5 access to users who actively used the models before (control chat read, Dec 2). The program used both on Nov 9 and Nov 17, and `models.get` reached both with the program's key on Dec 3. A models-list answer does not prove that generation is allowed; that shows only at collection (MC_Complete).

### §3.3 Record on Gemini 2.5 Flash (settled: plan for five, MC_Served decides)

STATUS.md (runner entry of Nov 14, 8:59 pm CT) records: "Google routes gemini-2.5-pro to gemini-3.8-flash and gemini-2.5-flash to gemini-3.5-flash-lite from Dec 1 (re-read the AI Studio changelog)". Google's models page, read Dec 3 (last updated 2026-10-28), lists `gemini-2.5-flash` and `gemini-2.5-flash-lite` as not deprecated and to be "served until further notice"; the control chat's Dec 2 reads found no Dec 1 routing entry in the Gemini API changelog. **Settled [decided, Pablo 12/3 7:47 am]:** L5 plans for all five models; MC_Served (§3.2) decides at collection time. If another model answers for `gemini-2.5-flash`, M5 is dropped, L5 becomes L4 under §5.4, and the drop is recorded as a limitation. The kit's tests confirm that the served model version is recorded for every call and that the check drops a substituted model.

## §4 Hypotheses and decision rules (fixed before any L5 answer exists)

### §4.1 Definitions

As v0.42 §2.1 and v0.45 §2.1: 112 brand units; k_{b,m,r}; recall Presence π̂_{b,P} = Σ_{m∈P} Σ_r k_{b,m,r} ÷ (6 · |P| · R), answered calls as denominator; φ by the v1.8 formula with the locked partitions; ρ_pw = Pearson's r of within-substrate average ranks centred on each substrate's mean rank, pooled over brands (v0.42 C25); permutation p one-sided, y shuffled within substrate, 10,000 draws; bootstrap: brands resampled within substrate, 10,000 resamples, percentile 95% interval. All statistics are computed by v0.42's functions (`osf/v42/scripts/score_v0_42.py`: `rho_pw`, `pi_hat`, `phi_panel`, `perm_p_within`, `bootstrap`, `presence_test`, `verdict_gen`; each has one `def` at tag `v0.42-prereg-r1`, control chat Dec 3), imported unchanged, as `H_Gen_Presence` used them.

- **L5 at overlap** = this study's answers, R = 1.
- **N3 at overlap** = t₅ S0, Phase B runs 1 to 3 (R = 3) and Phase A run 1, as t₅ codes them.
- **L5 at t₃** = t₃'s locked answers and codes with every M2 (Sonnet 4.5) call removed.
- **Seeds:** 480041 (primary), 480043 (Consistency), 480044 (legacy continuity), 480045 (descriptives). 480042 is not used.

### §4.2 PRIMARY: `H_Overlap_Presence`, the two panels order the Index brands alike

x = π̂_{b,L5} at overlap; y = π̂_{b,N3,S0} at t₅; all 112 brands. ρ_ov = ρ_pw(x, y); permutation p (seed 480041); bootstrap interval.

**Verdict:** CONFIRMED if ρ_ov ≥ 0.70 and p < 0.05 · FALSIFIED if ρ_ov < 0.50 · PARTIAL otherwise · UNDETERMINED if fewer than 3 L5 models or fewer than 2 N3 models are retained (§5.4).

Rationale: 0.70 and 0.50 are the program's stability and generation bars (v0.34, v0.42); `H_Gen_Presence` used the same bars for t₃ vs t₄.

### §4.3 GATE: `C_Legacy_Continuity`, the old panel is still the old panel

x = π̂_{b,L5} at t₃; y = π̂_{b,L5} at overlap; 112 brands; ρ_pw; seed 480044. PASS if ρ ≥ 0.70 and p < 0.05 · FAIL if ρ < 0.50 · MARGINAL otherwise. If it fails, the overlap cannot tell whether the two series differ because of the panel or because the old models changed, and the splice is not established (§4.6). (For reference only, outside the thresholds: the legacy six held per-substrate recall ρ of 0.93 to 0.98 over 152 days, v0.41.)

### §4.4 SECONDARY (verdicts reported; they do not change the splice decision)

- `H_Overlap_Index_Presence`: as §4.2 on the Presence score the Index ranks, P = 100 · (C_P/|P| + 2 · π̂)/3, with C_P the number of retained panel models coding the brand recognized (Phase A). **Confirmed from the Index builder (Dec 3):** the Index's standings (website `scripts/explore_data.py`, origin/main 84327b5) show the AIAS 2.0 per-brand P (`osf/aias_2_0/aias_2_0_profiles.csv`, tag `aias-2-0-data-locked`), computed by `osf/methodology/v1_9/scripts/score_v1_9.py` as "P = 100 * (C_P/6 + 2*pi_hat) / 3 (v0.25 composite, channel-agnostic form)", the same quantity as the published P = 100 × (C_P/6 + R_cat/18 + R_cult/18)/3. On L5, |P| = 5 (or the number retained); on N3, |P| = 3 as v0.45 §2.2.
- `H_Overlap_Consistency`: ρ_pw of φ_{L5} (one run) and φ_{N3,S0} (mean over defined runs) on brands with φ defined in both; seed 480043; UNDETERMINED if n < 40 or fewer than 3 L5 or 3 N3 models; CONFIRMED ρ ≥ 0.50 and p < 0.05; FALSIFIED ρ < 0.30; PARTIAL otherwise (v0.41 and v0.42 bands).

### §4.5 Pre-registered agreement descriptives (no verdicts)

Per category (five) and pooled: Spearman ρ of π̂ and of P; Kendall's τ_b of Index places; share of brands whose place differs by at most one between panels; Jaccard of the top 3 and top 5; mean absolute place change; brands moving three or more places (listed by name); recognition share per model; the level shift Δ = mean(y − x). Sensitivities: N3 on run 1 only (R = 1, as L5); without the five Cheil-touched brands and Denon (S-COI, as v0.62); after the straight-quote recode (v0.45 DEVIATIONS Entry 2, S-Q); L5 at overlap vs the published L6 values at t₃. Descriptives use seed 480045 where resampling is needed.

### §4.6 What counts as success, and what the Index does

| Outcome | Rule | Index consequence [proposed, except where marked decided] |
|---|---|---|
| **Splice established** | `H_Overlap_Presence` CONFIRMED and `C_Legacy_Continuity` PASS | The L5 series (rounds 1 to 3 recomputed on L5, plus the overlap round) closes at the overlap round, labeled; later rounds run on N3. The overlap round is published on both panels. The link rule of §4.7 (ordinal splice) applies. The overlap round counts as the re-measure that takes brands off Watch [decided, Pablo 12/3 7:55 am]. |
| **Weak bridge** | primary PARTIAL, or continuity MARGINAL | Series break: the overlap round is published on both panels with the agreement figures; no "places moved" across the break; every brand carries the break label for one round. The overlap round does not take brands off Watch [decided, Pablo 12/3 7:55 am]. |
| **No bridge** | primary FALSIFIED, or continuity FAIL | The splice is not made; the runner proposes Option C (close the old series, start a new one) to Pablo with these results. The overlap round does not take brands off Watch [decided]. |
| **Not determined** | UNDETERMINED (too few models) | As "no bridge", plus the §5.5 retry if a cause was transient and time remains. The overlap round does not take brands off Watch [decided]. |

A category whose per-category Spearman ρ of π̂ is below 0.30 carries the series-break label even when the splice is established [proposed].

### §4.7 Link rule [decided, Pablo 12/3 7:47 am]

**Ordinal splice** (r0's option (a)): no numeric mapping between panels. Places compare brands within a category on one panel; "places moved" is computed only between two rounds on the same panel (overlap round L5 vs round 3 on L5; next N3 round vs overlap round on N3). The published L6 values of rounds 1 to 3 stay visible, labeled, beside the L5 recomputation. r0's alternative (b), a quantile link, is not adopted. Watch: the overlap round ends Watch only when the splice is established (§4.6 first row) [decided, Pablo 12/3 7:55 am]; this closes index-rules A3.1 item 3 for this study.

## §5 Checks, missing data and failure mid-run

### §5.1 Manipulation checks (L5)

MC_Complete (710 expected; 142 per model); MC_Served (§3.2); MC_Probe_Parity (8 of 8 artifact hashes before any call, §2.2); MC_Call_Parity (the kit's tests, §2.3, at the locked commit); MC_Truncation (finish reasons per model × question type, compared with t₃'s: Gemini 2.5 Flash at t₃ ended 46 of 46 v0.23 open answers and 6 of 6 v0.23 category answers at MAX_TOKENS, so its counts are a floor, as on the site); MC_Gap (median S0 call time of t₅ blocks 1 to 4 vs L5's median call time, in days; expected ≤ 14; outside, flagged); MC_NoOverlap (no other paid collection on the Mac during L5: the kit refuses to start while one runs, and the run log is checked afterwards); MC_Budget (§7).

### §5.2 Gates before any statistic

G1 probe parity; G2 call parity; G3 t₃ parity: π̂ and φ on L6 recomputed from t₃'s coded tables equal v0.41's locked table (`osf/v41/v41_three_wave_table.csv`) exactly, before M2 is removed. A failed gate stops scoring; the fix is a DEVIATIONS entry before scoring resumes.

### §5.3 Drop rule

As v0.42 §5.4: a model with fewer than 90% of its 142 calls answered after one logged re-run pass inside the window (i.e. fewer than 128) is dropped from L5. A model failing MC_Served is dropped. Calls not sent because of the budget guard count as unanswered. No imputation. Rates use answered calls.

### §5.4 If a model fails mid-run

- **One L5 model dropped (L4):** every statistic runs on the four retained models, labeled "reduced panel (L4)", and the old series for rounds 1 to 3 is recomputed on the same four, so like is compared with like. The study is not stopped. (This is the path if another model answers for `gemini-2.5-flash`, §3.3.)
- **Two dropped (L3):** as above, labeled L3; primary still decided (§4.2 allows ≥ 3).
- **Three or more dropped:** UNDETERMINED (§4.6).
- **An N3 model dropped by t₅'s own rule:** the overlap runs on the N3 models t₅ retains in S0, labeled reduced; with fewer than two, UNDETERMINED. A replacement model t₅ may bring in under its §4.3 rule does not enter the overlap.
- **Interrupted run** (crash, network, budget pause): the unanswered calls are resumed inside the window, as t₃ did (v0.41 Entry 2: restart), with the kit's logged `--append` resume; the restart is logged.

Every drop and restart is reported with the calls lost.

### §5.5 Retry window

If L5 ends UNDETERMINED for a transient cause (provider outage, key or quota), one second attempt is allowed in the fallback window (§9), under the same rules, with a DEVIATIONS entry before its first call. A model that failed MC_Served is not retried.

## §6 Deviations policy

`osf/v48/anchor/DEVIATIONS.md`: Entry 0 (ex ante) carries the COI handling forward from the source phases (§11). Any change after the lock is a dated entry written before the step it changes; a locked rule never changes, and an insight after the data becomes a declared exploratory analysis. Index values derived from this study follow the Index's restatement rule: a published round is restated only for an input error, a collection fault or a rule applied wrongly, found within 14 days of publication, earlier values visible, with a corrections-log row.

## §7 Cost

**Method (as index-rules v1.2 A3.1; script `osf/v48/scripts/cost_v48.py`, output `osf/v48/prereg/cost_v48.json`).** Calls per model: 88 yes/no + 24 open (v0.23) + 24 category + 6 category (v0.23) = 142; × 5 models = 710. Tokens per call = t₃'s recorded output tokens plus thinking tokens per model and question type, from `osf/v41/data/v41_provenance.csv` (1,157 rows; the 46 v0.23 open answers per model include an interrupted pass). Central = mean × calls × output price. High = 90th percentile (linear interpolation) × calls × 1.10 for re-sends × output price (v0.45 r1's rule).

**Prices, read on the vendors' pages Thu Dec 3, 2026 (US$ per 1M tokens, standard tier, input / output).** Claude Opus 4.5 $5 / $25 (platform.claude.com/docs/en/about-claude/pricing); GPT-4o $2.50 / $10.00 and GPT-4o mini $0.15 / $0.60 (developers.openai.com/api/docs/pricing, Flagship models, Standard); Gemini 2.5 Flash $0.30 / $2.50 and Gemini 2.5 Flash-Lite $0.10 / $0.40, output price including thinking tokens (ai.google.dev/gemini-api/docs/pricing, paid tier); judge Claude Sonnet 5.5 $2 / $10 (Anthropic pricing page). All equal the v0.40 `TOKEN_PRICES` the r0 and r1 figures used, so no figure changes. Page addresses, read times and the current arm's prices: `osf/v48/prereg/price_reads_v48.md`.

| Model | 88 yes/no | 24 open (v0.23) | 24 category | 6 category (v0.23) | Central | High |
|---|---|---|---|---|---|---|
| Claude Opus 4.5 | 5.1 tok → $0.0112 | 1,885.1 → $1.1311 | 276.5 → $0.1659 | 539.0 → $0.0809 | $1.38898 | $1.73416 |
| GPT-4o | 2.0 → $0.0018 | 720.4 → $0.1729 | 401.8 → $0.0964 | 645.0 → $0.0387 | $0.30979 | $0.42539 |
| GPT-4o mini | 2.0 → $0.0001 | 816.1 → $0.0118 | 443.5 → $0.0064 | 797.8 → $0.0029 | $0.02112 | $0.02878 |
| Gemini 2.5 Flash | 4.4 → $0.0010 | 2,044.0 → $0.1226 | 662.0 → $0.0397 | 2,044.0 → $0.0307 | $0.19398 | $0.25667 |
| Gemini 2.5 Flash-Lite | 1.0 → $0.0000 | 1,787.8 → $0.0172 | 1,100.1 → $0.0106 | 1,857.3 → $0.0045 | $0.03222 | $0.04384 |
| **L5 output** | | | | | **$1.94609** | **$2.48884** |

High cells (90th percentile tokens → $, with the 1.10 factor): Opus 4.5 4.0 → $0.0097, 2,048.0 → $1.3517, 350.6 → $0.2314, 857.0 → $0.1414; GPT-4o 2.0 → $0.0019, 813.5 → $0.2148, 600.5 → $0.1585, 760.0 → $0.0502; GPT-4o mini 2.0 → $0.0001, 906.5 → $0.0144, 680.2 → $0.0108, 891.0 → $0.0035; Gemini 2.5 Flash 2.0 → $0.0005, 2,044.0 → $0.1349, 1,326.6 → $0.0876, 2,044.0 → $0.0337; Gemini 2.5 Flash-Lite 1.0 → $0.0000, 2,037.0 → $0.0215, 1,599.2 → $0.0169, 2,048.0 → $0.0054. (For Opus 4.5 yes/no the 90th percentile, 4 tokens, is below the mean; for Gemini 2.5 Flash yes/no, 2 tokens against a mean of 4.4, because a few answers carry thinking tokens. The high follows a rule and is no upper bound.)

**Rounding.** Cells are shown to four decimals and row totals to five; every total is the script's unrounded sum, rounded once. The five-decimal row totals add to the column totals shown ($1.94609 and $2.48884). r1 showed the rows to four decimals, whose High column added to $2.4889 against the $2.4888 shown (unrounded $2.488844); no figure was wrong.

- Input, capped: the longest prompt is 332 characters (index-rules A3.1; not re-measured here); at 100 input tokens per call, 142 × 100 × ($5 + $2.50 + $0.15 + $0.30 + $0.10) / 1M = **$0.11431**, added to both.
- v0.23 coding: 120 judge calls × $0.0028966 (J1 recorded $0.625662 for 216 calls) = **$0.34759**, added to both.
- **Total: central $1.94609 + $0.11431 + $0.34759 = $2.40799 ≈ $2.41; high $2.48884 + $0.11431 + $0.34759 = $2.95074 ≈ $2.95.** Same as Pablo's figures.
- New half (t₅): no new cost; inside t₅'s own budget. t₅ recorded $75.40.
- Cross-check: v0.40's legacy arm recorded $3.80 for 1,786 calls ($0.00213 per call, Sonnet 4.5 included); L5 is $2.41 / 710 = $0.00339 per call (long v0.23 answers).

**Guard [proposed].** Pause at $5, hard stop at $10, spend computed from each call's recorded usage at the prices above (input; output plus thinking), judge included (the coding step starts from the acquisition's recorded spend, `budget_state_v48.json`). Before each call (each retry included) the guard reserves its worst case: the prompt's characters as input tokens (an upper bound on its token count) and output at the cap the runner sends, or 65,536 tokens for an uncapped Gemini call. No call is sent that could take spend plus open reservations past $10, and none is sent once recorded spend reaches $5; after a pause, the remaining calls go only on Pablo's go, through the logged resume of §5.4. A blocked call is recorded by its runner as a failed call and counts as unanswered. **Worst case if every call used its full cap:** Opus 4.5 $3.1360, GPT-4o $1.2544, GPT-4o mini $0.0753, Gemini 2.5 Flash $14.9555 (90 uncapped calls in v0.20 to v0.22 at 65,536 tokens), Gemini 2.5 Flash-Lite $2.3929; with input and judge, $22.2760. That case is far outside t₃'s record (the High estimate is $2.95), and the $10 stop is what bounds it.

## §8 Limitations

1. **Sonnet 4.5 is missing.** The old half has five models where the published series had six. The old series is recomputed on L5 for rounds 1 to 3, so comparisons are like for like, but the published L6 values and the L5 values differ, and both are shown.
2. **GPT-4o snapshot ends Jan 14, 2027.** The bare alias served `gpt-4o-2024-08-06` at t₃ and v0.40; that snapshot (and `gpt-4o-2024-11-20`) shuts down Jan 14 (replacement `gpt-6-luna`). L5 must finish before; no later re-measure on the old panel is possible, so this overlap is the last.
3. **Gemini 2.5 Flash may be answered by another model** (§3.3). Google's pages (read Dec 2 and Dec 3) say it continues to be served; a Dec 1 redirect is recorded only in STATUS.md and a third-party article. If MC_Served finds another model answering for `gemini-2.5-flash`, that model is dropped, L5 is L4, and the drop is recorded here as a limitation.
4. **Not the same day.** t₅'s last answer was at Dec 3 08:36:23 UTC. If L5 starts at the earliest proposed time (Dec 3 20:00 UTC), it starts about half a day after t₅ ended; at the latest planned start (Dec 7 06:00 UTC), about three and a half days after (t₃ and t₄ were about two days apart). MC_Gap reports the gap between median call times; the study cannot separate panel from days.
5. **Designs differ by panel.** N3 has three S0 runs of the category questions, provider-default decoding and a 16,384-token cap; L5 has one run with the t₃ runners' parameters (§2.3: 64, 1,024 or 2,048 tokens, or no cap for Gemini in v0.20 to v0.22). The panel contrast is the bundle as a user meets it (as v0.42 limitation 1). Sensitivity on N3 run 1 only (§4.5).
6. **Gemini 2.5 Flash truncation.** Its v0.23 answers ended at the 2,048 cap in every t₃ call; its counts are a floor.
7. **Judge change for v0.23.** Sonnet 5.5 replaces Sonnet 4.5; J1 bounds it (216 of 216 binary).
8. Same IDs are not proof of same models: aliases and undated IDs can change behind the name; MC_Served sees only what the API reports.
9. One market and language (US English); five categories chosen in May 2026; 16 to 24 brands per category, so per-category figures are imprecise.

## §9 Timeline

| Step | Date (UTC unless CT) |
|---|---|
| r0 written | Wed Dec 2 (late evening CT) |
| r1 reaches Pablo | Thu Dec 3, about 8:18 am CT |
| Free pre-lock checks: models lists (both Anthropic organizations, OpenAI, Gemini API); deprecation and model pages re-read; prices re-read; study number and seeds assigned; kit built, 17 of 17 tests pass on fakes; dry run (710 stub calls, nothing sent) | done Thu Dec 3, 14:25 to about 15:00 UTC |
| r2 reaches Pablo (three-line summary through the control chat) | Thu Dec 3 |
| **Lock** | on Pablo's ok through the control chat, or 24 h after r2 reaches him if he says nothing, whichever is first [decided, Pablo 12/3 8:18 am]. Lock manifest, tag `v0.48-prereg-r1`, push; OSF ec6wh anchor through the control chat with Pablo's per-upload go (a December lock goes to ec6wh under the Nov 25 deposit rule) |
| t₅ collection, data lock and scoring | done (§2.1) |
| **L5 window** | first call at the first full hour (:00 UTC) at least 30 minutes after all of these hold: (i) t₅'s `v0.45-acquisition-locked` tag on origin (met, f8c1c76); (ii) this study's anchor confirmed on OSF by the control chat; (iii) no other paid run on the Mac, judge steps included. Not before Thu Dec 3, 20:00 UTC (2:00 pm CT) [proposed]; Mon Dec 7, 06:00 UTC (00:00 CT) is the latest planned start [decided, Pablo 12/3 7:47 am]. No new request after Thu Dec 10, 05:59:59 UTC [proposed]. Expected run time about two hours (t₃'s 852 calls took 13:32 to 15:36 UTC, Nov 9) |
| L5 acquisition-locked tag | right after the last L5 call |
| Coder wrapper and scorer committed, with their SHA-256 in a DEVIATIONS entry, before any L5 answer is read (§10) | after the acquisition-locked tag |
| Coding (120 judge calls), scoring once | after the coder and scorer are committed, and only while no other paid run is going; proposed within three days of the acquisition lock [proposed] |
| Fallback window (§5.5) | Mon Dec 14 06:00 UTC → Thu Dec 17 05:59:59 UTC [proposed] |
| Last possible L5 call | 2027-01-13 23:59:59 UTC, with MC_Gap flagged (GPT-4o shutdown Jan 14) |
| Index | no Index value from this study goes live before the study is scored; the Index rules go live after the AIAS 6.0 Preview (milestone about Mon Dec 7), on a date Pablo sets. r1's "about Dec 18 to 23" had no source in this lane's reads and is dropped |

## §10 Files

On branch `option-b-kit` (from `v0.45-scored` f6827c7), all under `osf/v48/`:

- `prereg/PRE_REGISTRATION_v0_48.md` (this file); `prereg/cost_v48.json` (cost script output); `prereg/dry_run_v48.json` (stub dry run); `prereg/price_reads_v48.md` (vendor pages read Dec 3); `prereg/models_list_check_v48.json` (free models-list results, Dec 3; model IDs only).
- `scripts/run_acquisition_v48.py` (dispatcher fork: M2 filter, guard, provenance, probe-hash gate, one-collection check); `scripts/v48_provenance.py`; `scripts/guard_v48.py`; `scripts/mc_served_v48.py`; `scripts/cost_v48.py`; `scripts/tests/harness_v48.py` (local SDK fakes, network off); `scripts/tests/test_kit_v48.py` (17 tests); `scripts/tests/dry_run_v48.py`.
- `anchor/DEVIATIONS.md` (Entry 0).
- After the lock: `data/` (L5 raw per substrate, provenance sidecar, budget state, probe-hash check, run summary).

**Coder wrapper and scorer.** Not part of this lock. They are written after the acquisition-locked tag and before any L5 answer is read, and they may only (i) call t₃'s coder `osf/v41/scripts/v41_code_t3.py` unchanged, (ii) send the v0.23 open answers to `claude-sonnet-5-5` with t₅'s request settings (as `code_t5_v0_45.py`), and (iii) import v0.42's scoring functions unchanged to compute §4 and §5 exactly as written. Their SHA-256 values go into a DEVIATIONS entry before first use [proposed].

## §11 Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study re-asks questions against brand registries fixed in earlier phases (v0.19 to v0.23); it performs no new brand selection, and each registry carries its source-phase conflict-of-interest handling forward unchanged. Three items of record apply. In the automotive registry, Samsung subsidiaries hold tier-2/3 component supply relationships with several registry brands: Harman International (audio systems), Samsung SDI (battery cells), and Samsung Display (infotainment). The source phase characterized them as non-competitive, with no brand-level overlap, and imposing no operational restriction on registry composition (v0.22 Declarations; screened in v0.22 DEVIATIONS Entry 0, Part B). In the audiophile-headphones registry, AKG was substituted with Denon before the v0.19 pre-registration lock because AKG's parent, Harman International, is a Samsung subsidiary. Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026. A screen of the 112 registry units, recorded in v0.62 DEVIATIONS Entry 0, Part F (November 11, 2026), found agency work for five registry brands by Cheil Worldwide, a Samsung affiliate, or by Iris, the Cheil-owned agency: Chevrolet (Cheil Worldwide, a spot for GM Korea, 2017), BMW (Iris, consumer PR for BMW Group in the UK, 2018), Bentley (Iris, experiential agency of record for Bentley Motors in the Americas, 2021), Jack Daniel's (Iris, UK digital agency, 2022, later replaced) and Eucerin (Iris with Cheil Brazil, Cheil Chile and Cheil UAE, lead search partners for Beiersdorf's skincare brands in Latin America, Brazil and MENAT, 2024). These are agency relationships, not ownership. The same screen found two automotive supply relationships beyond the v0.22 record, handled like the v0.22 supply relationships (disclosed, non-competitive, no restriction on registry composition): Samsung Electronics' $16.5 billion contract to supply semiconductors to Tesla (2025 to 2033) and Samsung SDI's seven-year battery supply agreement with Hyundai Motor Co. (2023). Agency accounts change and are not fully public, so this screen is not exhaustive. Acquisition, coding and scoring are fully automated against the locked registries, and this pre-registration is locked and deposited before any L5 call. Samsung Electronics had no role in the design, conduct, analysis or reporting of this work.

(Base text carried from the locked v0.45 Declarations, the most recent locked record over the same five registries. The supply sentence, the agency ties and the Tesla and Hyundai sentence are worded as in the v0.41 declaration text sent to SSRN on Dec 3 (`_runner_tmp/r1203_ctl_ssrn_coi_request/SSRN_7685100_v0.41_declaration.txt`, read only), stated here as plain statements rather than under that text's dated "Correction (December 3, 2026)" label, per the control chat's Dec 3 note. The S-COI sensitivity in §4.5 covers the five brands and Denon.)

**Funding.** Self-funded.

**Ethics.** Not applicable; no human subjects.

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.

## §12 Change log

- **2026-12-02, r0.** Drafted by a runner lane on Pablo's 10:28 pm decision (B1). Read only; no paid call. Cost recomputed from t₃'s provenance file and the v0.40 price table ($2.41 and $2.95).
- **2026-12-03, r1.** Pablo's 7:47 am and 7:55 am decisions and the control chat's 7:55 am notes applied (five models with MC_Served, ordinal splice, code's settings kept, Watch rule, §11 ties as plain statements, t₅ facts). §7 re-added; no figure changed.
- **2026-12-03, r2.** Pablo's 8:18 am lock rule and request; control chat's 8:20 am read (§11 supply sentence, lock rule, start time, t₅ tags, §9 Index date). Open items 1, 3, 5, 6, 7 (acquisition kit) and 8 closed; §2.3 parameter table corrected from the code (what is sent is unchanged); seeds fixed; §7 display fixed (five-decimal row totals, High cells shown) with prices re-read, no figure changed; L5 start proposed from Thu Dec 3 20:00 UTC. Paid calls: none. Free calls: one models-list request per provider; vendor pages read.
- **2026-12-03, lock.** Pablo's ok through the control chat, Thu Dec 3, 9:09 am CT ("Yes to all"). It settles open item 10: guard pause at $5 and hard stop at $10; earliest L5 start Thu Dec 3, 20:00 UTC; no new L5 request after Thu Dec 10, 05:59:59 UTC; coding within three days of the acquisition lock; fallback window Mon Dec 14, 06:00 UTC to Thu Dec 17, 05:59:59 UTC. No hypothesis, threshold, panel, probe or decision rule changed.

## Sources

Mac repo, branch `option-b-kit` (= `v0.45-scored` f6827c7 + `osf/v48/`), read Dec 3: `osf/v41/scripts/run_acquisition_v41.py`, `osf/v41/scripts/v41_provenance.py`, `osf/v41/prereg/acquisition_manifest_v41.md`, `osf/v41/data/v41_provenance.csv`, `osf/v19/run_v0_19.py`, `protocol/providers.py`, `scripts/run_acquisition_v20.py`, `_v21.py`, `_v22.py`, `scripts/acquire_v0_23.py`; tag `aias-2-0-data-locked`: `osf/aias_2_0/aias_2_0_profiles.csv`, `osf/aias_2_0/README.md`, `osf/methodology/v1_9/scripts/score_v1_9.py`; website repo origin/main 84327b5: `scripts/explore_data.py`, `boards/Standings.dc.html`; branch `t6-prereg-draft` log (provisional v0.47); `STATUS.md` (Nov 14, and the v0.47 line). Vendor pages read Dec 3 (`prereg/price_reads_v48.md`). Free API reads Dec 3 14:25 UTC (`prereg/models_list_check_v48.json`). Carried from r0 and r1: project docs `claude/index-rules-v1.2-draft.md` and the r0 and r1 drafts; `_worktrees/v0.45` (701064a) files listed in r0; `_worktrees/v0.40` (a30e0b3) `budget_v0_40.py` and `model_cutoffs.csv`; Pablo's lines of Wed 12/2 10:28 pm and Thu 12/3 7:47, 7:55 and 8:17 to 8:18 am; the control chat's notes of Thu 12/3 7:55 am, ~8:00 am and 8:20 am.

## Open items (before the lock)

| # | Item | Status in r2 | Source |
|---|---|---|---|
| 1 | Study number, branch, tag and seeds | **Closed:** v0.48 (provisional until the tag); kit branch `option-b-kit`; lock tag `v0.48-prereg-r1`; seeds 480041, 480043, 480044, 480045 | branches, tags and `osf/` folders, Dec 3 |
| 2 | Gemini 2.5 Flash redirect | **Closed** (r1): plan for five; MC_Served decides; the kit records the served version (tested) | Pablo 12/3 7:47 am |
| 3 | Which Anthropic organization serves `claude-opus-4-5` | **Closed:** both do; the current one is used | models.get, Dec 3 14:25 UTC |
| 4 | Link rule and Watch | **Closed** (r1) | Pablo 12/3 7:47 and 7:55 am |
| 5 | The Index's Presence formula | **Closed** (§4.4) | website `explore_data.py`; `score_v1_9.py` |
| 6 | Gemini's default output limit; the v0.19 runner read | **Closed:** 65,536 tokens; v0.19 read (§2.3) | models.get, Dec 3; code |
| 7 | The fork with the M2 filter, the guard and tests | **Closed for acquisition:** kit built, 17 of 17 tests pass, dry run clean. Coder wrapper and scorer follow the §10 rule [proposed] | branch `option-b-kit` |
| 8 | Legacy prices re-read on the day of the lock | **Closed:** read Dec 3, all unchanged. If the lock slips past Dec 3, they are re-read on the lock day | vendor pages, Dec 3 |
| 9 | Cheil items in §COI | **Closed** (r1); supply sentence reworded in r2 | control chat 7:55 and 8:20 am |
| 10 | Guard levels and dates | **Closed:** Pablo's ok, Thu Dec 3, 9:09 am CT (see §12) | Pablo 12/3 7:47 and 8:18 am |
