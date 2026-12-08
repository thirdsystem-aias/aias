# v0.49 pre-lock length check (kit)

What it is: the small paid check of `PRE_REGISTRATION_v0_49_DRAFT_r3.md` section 5.6 (open item 10 of section 16). 3 models (`claude-fable-5-2` through the Message Batches API as v0.40; `gpt-6.2-astra`; `gemini-4-carbon`) x the 12 generic probes (AG1 to AG6, BG1 to BG6 of v0.40, byte for byte), each prefixed by one opening drawn from Q0 to Q4 by seed 490301 (same opening for the three models) = 36 calls. One user turn, no system prompt, search off, no temperature, top-p, top-k or reasoning-effort parameter, maximum output 16,384 tokens (v0.40's current arm); the settings are written into every record.

**Pre-lock and non-acquisition.** It is not part of the 1,380 calls, is scored by nothing and is used in no statistic. Approved by Pablo Mon 2026-12-07, 2:44 pm CT (about $1; stop and report above $2). It refuses to run once any tag `v0.49-prereg*` exists. The kit makes no model call by itself: only `--run` does, and only after the guards pass.

## Commands for the runner (Mac, from this folder; calls over 55 s go in the background under caffeinate)

1. Re-read the three vendor price pages today (Anthropic pricing incl. Batch, OpenAI pricing, Google Gemini API pricing), and confirm the three model ids are still the newest generally available flagships (section 5.1).
2. Copy `prices_read_TEMPLATE.json` to `prices_read_<YYYY-MM-DD>.json` (today's date, Mac clock), fill every model's `input_usd_per_m`, `output_usd_per_m`, `batch` (true only for Fable's Message Batches price), `source_url` and `read_date` (today). The template itself is never valid.
3. `python3 length_check_v0_49.py --estimate` writes `out/estimate_<today>.json` and prints central, high and worst. Exit code 3 and "STOP" when high is above $2.00: do not run; report to Pablo.
4. `python3 length_check_v0_49.py --run` only if the estimate says `OK to --run`. It needs `ANTHROPIC_API_KEY`, `OPENAI_API_KEY` and `GOOGLE_API_KEY` (or `GEMINI_API_KEY`) in the environment (`zsh -ic`). Run it in the background; it is resumable: start the same command again after an interruption. Outputs in `out/`: `length_check_journal_<today>.jsonl` (append-only, one record per attempt), `length_check_summary_<today>.json`, `length_check_deviations_entry_<today>.md` (ready to paste into `osf/v49/DEVIATIONS.md`; the script never appends it).
5. `python3 length_check_v0_49.py --dry-run` (fake providers, every socket blocked) and `python3 -m unittest -v test_length_check_v0_49` need no keys and no money.

## Guards in `--run`

Refuses unless: estimate file from today with high <= $2.00 and made from the same prices file; prices file dated today with every model read today; no process matching `acquire_v*.py ... --collect` (other than itself); no local or remote tag `v0.49-prereg*`; every pinned file matches its SHA-256 (checked when the script is imported); v0.40's functions can call each of the three models. Spend cap $2.00: before each request (each Fable batch chunk counts all its requests) the request's worst case (16,384 output tokens plus input) is added to recorded spend and requests in flight, and nothing is sent past $2.00.

## Provenance (pinned)

`vendor/` holds byte-identical copies of files at git tag `v0.40-acquisition-locked` (`osf/v40/...`): scripts `acquire_v0_40.py` (provider call functions, Fable batch parameters), `budget_v0_40.py`, `stoprule_v0_40.py` (length-stop test `assess`), `score_v0_40.py` (the coder, `code_answer`), registry CSVs and `probes_v0_40.json`. Hashes are in `PINS` of `length_check_v0_49.py`. `cost_v0_49.py` (one level up) is pinned too. v0.40's functions take the model id as a parameter, so no new API client is written; Gemini and GPT-6.2 Astra are called with the same adapters v0.40 used for Gemini 4 Argon and GPT-6 Astra (Gemini 4 Argon is deprecated; Google routes it to Gemini 4 Carbon from 2026-12-15, same request schema).

## Flags after the run

An answer "stopped at the length limit" by the finish/stop reason (Anthropic `max_tokens`; OpenAI `incomplete:max_output_tokens`; Google `MAX_TOKENS`), and "before naming a brand" when v0.40's coder finds no registry brand in it. One answer stopped before naming a brand fails section 5.6: do not lock; report to Pablo.

## Not done by this kit

No retry of an empty answer (v0.40's synchronous path re-sends once; here an empty answer is recorded as such), at most 3 attempts for a failed call, no web search, no persona analysis, no append to DEVIATIONS.md.
