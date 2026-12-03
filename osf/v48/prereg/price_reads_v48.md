# v0.48 price and model reads, Thu Dec 3, 2026

Read by a runner lane between 14:25 and about 14:40 UTC on Dec 3, 2026 (Mac clock 14:24:33 UTC before the first read, 14:36:42 UTC during them), with a web fetch of each vendor's official page. Free reads; no paid call. Prices are US$ per 1M tokens, standard (paid) tier, input / output.

## Prices used in the cost estimate and the guard (L5 and the judge)

| Model (API ID) | Input | Output | Page read | Note |
|---|---|---|---|---|
| Claude Opus 4.5 (`claude-opus-4-5`) | 5.00 | 25.00 | https://platform.claude.com/docs/en/about-claude/pricing (redirected from docs.anthropic.com/en/docs/about-claude/pricing) | |
| GPT-4o (`gpt-4o`) | 2.50 | 10.00 | https://developers.openai.com/api/docs/pricing.md (Flagship models, Standard, second table) | The HTML page at https://developers.openai.com/api/docs/pricing, read the same minute, did not show the gpt-4o rows in the fetch; the Markdown form of the same page did |
| GPT-4o mini (`gpt-4o-mini`) | 0.15 | 0.60 | as GPT-4o | |
| Gemini 2.5 Flash (`gemini-2.5-flash`) | 0.30 | 2.50 | https://ai.google.dev/gemini-api/docs/pricing | Output price includes thinking tokens; page footer "Last updated 2026-06-02 UTC" |
| Gemini 2.5 Flash-Lite (`gemini-2.5-flash-lite`) | 0.10 | 0.40 | as Gemini 2.5 Flash | as above |
| Claude Sonnet 5.5 (`claude-sonnet-5-5`, v0.23 judge) | 2.00 | 10.00 | Anthropic pricing page above | |

All six equal the prices the r0 and r1 figures used (`osf/v40/scripts/budget_v0_40.py` TOKEN_PRICES for the legacy five; J1's recorded cost for the judge), so no cost figure changes.

## Status pages

- Anthropic, https://platform.claude.com/docs/en/about-claude/model-deprecations: `claude-opus-4-5-20251101` Deprecated, deprecated November 23, 2026, tentative retirement January 22, 2027; `claude-sonnet-4-5-20250929` Retired (deprecated September 30, 2026, retired November 30, 2026 on Anthropic-operated platforms; Amazon Bedrock still serves it as deprecated).
- OpenAI, https://developers.openai.com/api/docs/deprecations: "Jan 14, 2027 | GPT-4o (`gpt-4o-2024-08-06`, `gpt-4o-2024-11-20`) | Deprecated | `gpt-6-luna` | Oct 14, 2026" and "Jan 14, 2027 | GPT-4o mini (`gpt-4o-mini-2024-07-18`) | Deprecated | `gpt-6-luna` | Oct 14, 2026". (The fetch covered the first 100,000 of 108,283 characters.)
- Google, https://ai.google.dev/gemini-api/docs/models (last updated 2026-10-28 UTC): Gemini 2.5 Flash and Flash-Lite listed, not deprecated, "will continue to be served until further notice"; no stage label.

## The current arm (N3, t5) and each provider's newest generally available flagship

Not used in any cost of this study (the new half is t5's locked collection, already paid). Recorded because the request asked for the newest generally available flagship of each provider, verified from vendor docs on the day.

| Provider | t5 arm model | Price (in / out) | Newest generally available flagship on Dec 3 | Price (in / out) | Source |
|---|---|---|---|---|---|
| Anthropic | `claude-fable-5-2` | 8 / 40 | `claude-fable-5-2` (first row of the latest-models table; no restriction label; the page recommends it for the most demanding work) | 8 / 40 | Anthropic models overview https://platform.claude.com/docs/en/about-claude/models/overview and pricing page. Claude Mythos 5.2 is priced on the pricing page, but neither page states its availability, it is not in the program's models list, and "Claude Mythos Preview" links to a restricted programme: left out as not shown to be generally available |
| OpenAI | `gpt-6-astra` | 10.00 / 50.00 | `gpt-6.2-astra` (first row of "Flagship models", no preview label; in the program's models list) | 8.00 / 40.00 | https://developers.openai.com/api/docs/pricing; https://developers.openai.com/docs/models/gpt-6-astra (gpt-6-astra price, no deprecation notice) |
| Google | `gemini-4-argon` | not on the pricing page as fetched | `gemini-4-argon` ("Stable"; "Our flagship reasoning model") | not on the pricing page as fetched (the page's text, read in full, names no Gemini 4 model; the model page links to a pricing anchor) | https://ai.google.dev/gemini-api/docs/models; https://ai.google.dev/gemini-api/docs/models/gemini-4-argon (last updated 2026-10-30 UTC; output limit 65,536 by default) |

So the t5 arm is still each provider's newest generally available flagship for Anthropic and Google; for OpenAI, `gpt-6.2-astra` is newer than t5's `gpt-6-astra` (the t6 draft adds it as an extra arm). This does not touch this study: its new half is t5 as locked.

## Free models-list requests (Dec 3, 14:25:23 UTC; `models_list_check_v48.json`)

- Anthropic, current organization (`ANTHROPIC_API_KEY`) and legacy organization (`ANTHROPIC_API_KEY_LEGACY`): `GET /v1/models/claude-opus-4-5` → 200, `claude-opus-4-5-20251101`; `claude-sonnet-4-5` → 404; `claude-sonnet-5-5` → 200. Both list 14 models.
- OpenAI: `gpt-4o`, `gpt-4o-2024-08-06`, `gpt-4o-mini`, `gpt-4o-mini-2024-07-18` all listed.
- Gemini API (`GOOGLE_API_KEY`): `models.get` for `gemini-2.5-flash` and `gemini-2.5-flash-lite` → 200, version 001, inputTokenLimit 1,048,576, outputTokenLimit 65,536.
