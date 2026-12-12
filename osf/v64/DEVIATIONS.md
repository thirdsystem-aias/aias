# v0.64 DEVIATIONS

## Entry 0. Conflict-of-interest screen

The screen for this study is the declaration in section 9 of `prereg/PRE_REGISTRATION_v0_64.md`, which is the locked record of the handling. The screen was made ex ante, on 2026-12-10. The registries are carried forward from the locked records of v0.19 (the AKG to Denon substitution), v0.22 (the tier-2/3 supply-chain disclosure), v0.45 section 8, v0.46 DEVIATIONS Entry 0 and v0.62 DEVIATIONS Entry 0 Part F; the wording follows those records and section 9. The pinned model's vendor, Meta, was screened on 2026-12-10, with the sources and wording as in section 9 of the pre-registration. No deviation from the pre-registration exists at the time of the lock. Later entries are added only if a deviation occurs, each with its date, its cause and the sections it touches.

## Entry 1. J1 record restored to the working tree before the spirits were coded (execution; the plan is unchanged)

Date: 2026-12-10, US Central, after the tag `v0.64-acquisition-locked` (commit `3217ec04`) and before any scoring. Sections touched: §5.1 (coding) and §10 (pinned inputs). Written before the scorer was run.

Cause. The first coding run (`code_v0_64.py --judge live`, 20:16 CT) coded Part 1 with v0.42's coder and then stopped before the spirits judge with the message "no J1 record (osf/v45/data/judge_parity_J1_v0_45.json)". The J1 record is a pinned input (§10: frozen input `git:v0.45-scoring-locked:osf/v45/data/judge_parity_J1_v0_45.json`, SHA-256 `b4532543d6595e8ace9d4841109b9fa05e290e5450006e420aceb8e778b0c693`). The file sits on the v0.45 branches and wasn't in the v0.64 working tree, where v0.46's judge script reads it, and the post-lock run sheet didn't list the copy. No model was called in that run, and nothing was scored.

Handling. The file was restored byte for byte with `git show v0.45-scoring-locked:osf/v45/data/judge_parity_J1_v0_45.json`. Its SHA-256 is the pinned one and its git blob is `d5a20016`, the same copy v0.46 made and recorded in its own DEVIATIONS (commit `4e145c63`). It names `claude-sonnet-5-5` as the winner with a passing verdict, which is the successor judge §5.1 names. Coding was then run once more into the same folder (20:18 CT) and finished; the judge coded the 24 spirits answers in 24 calls with no errors. Of the ten files the first run wrote, nine are byte-identical in the second run. The tenth, `v23_phase_a.csv`, held only its header after the first run and holds the judge's 24 codes after the second. The first run's files are kept outside the repository with their SHA-256 hashes. The judge, the rubric, the coders and every threshold are unchanged. The restored file is committed with the coded tables.

## Entry 2. A wrong sentence in the locked pre-registration (text only; the plan is unchanged)

Date: 2026-12-12, US Central, after scoring. Section touched: the header's "Programme position" line (text only).

The pre-registration calls this "the first study of a model outside Anthropic, OpenAI and Google". That's wrong: earlier phases of the programme, among them v0.16 (SSRN 6791999), also measured xAI's Grok. The sentence played no part in any test, threshold, count or decision rule. It stays in the locked file as written, and the paper, the brief and the study page don't repeat it. The independent review of the paper draft found it on 2026-12-10.
