#!/usr/bin/env python3
"""budget_v0_75.py -- the fifth wave's price table and spend ledger (budget_v0_45.py, imported unchanged), Gemini 4 Carbon's price and this
study's limits. List prices, USD per 1M tokens, read again on the vendors' pages on 2026-12-23:
  claude-fable-5-2  8 / 40, Batch 4 / 20            platform.claude.com/docs/about-claude/pricing
  gpt-6-astra       10 / 50                       openai.com/index/gpt-6-astra (stored copy of 2026-12-22)
  gemini-4-carbon   4 / 20, output with thinking    aistudio.google.com/docs/pricing
They are read once more on the day of the first call.
"""
import sys

import config_v0_75 as K

sys.path.insert(0, str(K.ROOT / "osf/v45/scripts"))
import budget_v0_45 as _B   # noqa: E402
from budget_v0_45 import part_cost, record_cost, worst_case, prices, SEARCH_FEE, WORST, OUTPUT_CAP   # noqa: E402,F401

_B.PROVIDER["gemini-4-carbon"], _B.TOKEN_PRICES["gemini-4-carbon"] = "google", {"standard": (4.0, 20.0)}
PROVIDER, TOKEN_PRICES = _B.PROVIDER, _B.TOKEN_PRICES
BUDGET_CAP_USD, PAUSE_AT_USD, JUDGE_RESERVE_USD = K.STOP_USD, K.PAUSE_USD, 0.0      # no model codes an answer


class Ledger(_B.Ledger):
    def __init__(self, raw_path, state_path, cap=BUDGET_CAP_USD, pause_at=PAUSE_AT_USD, judge_reserve=JUDGE_RESERVE_USD):
        super().__init__(raw_path, state_path, cap, pause_at, judge_reserve)
