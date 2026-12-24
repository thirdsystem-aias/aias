#!/usr/bin/env python3
"""budget_v1_44.py -- the program's price table and spend ledger (budget_v0_45.py, an unchanged copy), the other models' prices and this
study's limits. List prices, USD per 1M tokens, read on the vendors' live pages on 2026-12-24, 03:05 to 03:27 UTC:
  claude-fable-5-2  8 / 40, Batch 4 / 20; claude-opus-4-5  5 / 25, Batch 2.50 / 12.50    platform.claude.com/docs/en/about-claude/pricing
  gpt-6-astra       10 / 50      developers.openai.com/api/docs/models/gpt-6-astra
  gpt-4o            2.50 / 10    developers.openai.com/api/docs/models/gpt-4o ; gpt-4o-mini 0.15 / 0.60, its own page
  gemini-4-carbon   4 / 20, output with thinking; gemini-2.5-flash-lite 0.10 / 0.40      aistudio.google.com/docs/pricing
They are read once more on the day of the first call.
"""
import budget_v0_45 as _B
from budget_v0_45 import part_cost, record_cost, worst_case, prices, SEARCH_FEE, WORST, OUTPUT_CAP   # noqa: F401

import config_v1_44 as K

for _m, _p, _t in (("gemini-4-carbon", "google", {"standard": (4.0, 20.0)}),
                   ("claude-opus-4-5", "anthropic", {"standard": (5.0, 25.0), "batch": (2.5, 12.5)}),
                   ("gpt-4o", "openai", {"standard": (2.5, 10.0)}), ("gpt-4o-mini", "openai", {"standard": (0.15, 0.60)}),
                   ("gemini-2.5-flash-lite", "google", {"standard": (0.10, 0.40)})):
    _B.PROVIDER[_m], _B.TOKEN_PRICES[_m] = _p, _t
PROVIDER, TOKEN_PRICES = _B.PROVIDER, _B.TOKEN_PRICES
BUDGET_CAP_USD, PAUSE_AT_USD, JUDGE_RESERVE_USD = K.STOP_USD, K.PAUSE_USD, 0.0      # no model codes an answer


class Ledger(_B.Ledger):
    def __init__(self, raw_path, state_path, cap=BUDGET_CAP_USD, pause_at=PAUSE_AT_USD, judge_reserve=JUDGE_RESERVE_USD):
        super().__init__(raw_path, state_path, cap, pause_at, judge_reserve)
