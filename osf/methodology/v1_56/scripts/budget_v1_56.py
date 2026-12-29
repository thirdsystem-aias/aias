#!/usr/bin/env python3
"""budget_v1_56.py -- the fifth wave's price table and spend ledger (budget_v0_45.py, imported unchanged), Gemini 4 Carbon's price and this
study's limits. List prices, USD per 1M tokens, read again on the vendors' pages on 2026-12-23:
  claude-fable-5-2  8 / 40, Batch 4 / 20            platform.claude.com/docs/about-claude/pricing
  gpt-6-astra       10 / 50                       openai.com/index/gpt-6-astra (stored copy of 2026-12-22)
  gemini-4-carbon   4 / 20, output with thinking    aistudio.google.com/docs/pricing
The two readers: claude-sonnet-5-5 2 / 10, Batch 1 / 5 (budget_v0_45.py) and gpt-4o 2.50 / 10 (v1.44's budget file).
They are read once more on the day of the first call.
"""
import sys

import config_v1_56 as K

sys.path.insert(0, str(K.ROOT / "osf/v45/scripts"))
import budget_v0_45 as _B   # noqa: E402
from budget_v0_45 import part_cost, record_cost, worst_case, prices, SEARCH_FEE, WORST, OUTPUT_CAP   # noqa: E402,F401

_B.PROVIDER["gemini-4-carbon"], _B.TOKEN_PRICES["gemini-4-carbon"] = "google", {"standard": (4.0, 20.0)}
_B.PROVIDER["gpt-4o"], _B.TOKEN_PRICES["gpt-4o"] = "openai", {"standard": (2.5, 10.0)}      # a reader; price as in v1.44's budget file
PROVIDER, TOKEN_PRICES = _B.PROVIDER, _B.TOKEN_PRICES
BUDGET_CAP_USD, PAUSE_AT_USD, JUDGE_RESERVE_USD = K.STOP_USD, K.PAUSE_USD, K.READER_RESERVE_USD      # set aside for the two readers


class Ledger(_B.Ledger):
    def __init__(self, raw_path, state_path, cap=BUDGET_CAP_USD, pause_at=PAUSE_AT_USD, judge_reserve=JUDGE_RESERVE_USD):
        super().__init__(raw_path, state_path, cap, pause_at, judge_reserve)
