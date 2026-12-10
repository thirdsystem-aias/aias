# v0.64 (proposed) Muse Spark: design notes (r0, not locked)

Lane W35, 2026-12-10. Companion to `prereg/PRE_REGISTRATION_v0_64.md`. Internal; not part of the lock.

## Choices made while drafting

- **Number.** v0.64 is the next free number (v0.62, v0.63, v0.65 taken; no tag, branch, `osf/` folder or origin ref for v0.64 or v0.66+; no STATUS.md exists; the roadmap holds no reservation of v0.64). The old roadmap's v0.64 line (AMS) is stale: v0.62, v0.63 and v0.65 were taken by other content. v0.66 would also be free.
- **Base.** Branch from `main` as asked. `main` is old (v0.20 era). The v0.45 and v0.46 scripts live on their own branches (`v0.45`, `v0.46-stage1`, `brief-v0-46-r2`; locked text at commit 0f63f07b). The lock branch `v0.64` needs the v0.45 and v0.46 scripts merged in, as v0.46 merged v0.45's head. Not done at r0.
- **Part 1 = v0.45's S0 blocks only** (Phase B x3, Phase A x1: 202 of 292 calls per model). The search-on blocks are left out (the brief says web search off).
- **Part 2 = v0.46's final design** (Stage 1 r10: 90 live units, Fisker in Cell D, 180 LIST + 72 OPEN per model). Its prereg file still reads "r1" in its header; the locked design is in `osf/v46/stage1/stage1_manuscript_r10.md`. v0.46's panel at collection was Fable 5.2, Gemini 4 Carbon, GPT-6.2 Astra, which differs from v0.45's panel. Part 1 compares with v0.45's panel as asked; Part 2 reports v0.46's pooled and per-model values as a descriptive.
- **Predictors for Part 2 come from Muse's own Part 1 answers** (v0.46's reasoning: nothing used in a confirmatory test exists at the lock). v0.46's three-model P is a sensitivity only, since the author has seen it.
- **One-model scaling.** Minimum valid choices 450/200/120 become 150/67/40 (divide by 3). One-model P is 100*(C_P + 2*pi)/3.
- **New Part 1 hypotheses** (order agreement, known-but-not-named, concentration) are my proposals; bars follow programme precedent (0.70 / 0.50 from v0.34, v0.42, v0.45) or are marked for review.
- **Model id rule.** Standard `muse-spark-X.Y` only. Meta lists a cheaper `-contributor` id "used to improve products"; excluded so the study prompts are not fed back to the vendor.
- **Interface check** is specified (model list plus one neutral ping), not run.
- **Cost.** Computed from usage fields only (tokens, never answer text) of v0.45's t5 raw file and v0.46's raw file, at US$1.25 / US$4.25: central 1.23, high 4.86, stress 14.32, plus 0.50 judge reserve. The cost script for the lock is not written yet.

## Not settled

- Meta and Samsung disclosure (bracketed in section 9 of the prereg; competition in AI glasses and assistants found; any supply or distribution tie not verified).
- Meta developer terms on benchmarking and publishing outputs (not read).
- Whether the API exposes reasoning settings, defaults, rate limits and the real endpoint paths (the interface check answers this).
- Whether the Muse agent runs the same Muse Spark id as the API (unknown).
- A power note for one chooser (to run `precision_sim_v0_46.py` with one model before the lock).

## Rules kept

No API call to any provider; no key read, printed or decoded; nothing written to Downloads; v0.38 and v0.39 not used; no tag, no OSF, no main.
