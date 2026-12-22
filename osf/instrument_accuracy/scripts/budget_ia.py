#!/usr/bin/env python3
"""budget_ia.py -- the fifth wave's price table and spend ledger (budget_v0_45.py, imported unchanged) plus the price of
Gemini 4 Carbon and this study's reserve and pause. Prices are re-read on the vendors' pages before the lock."""
import sys

import config_ia as K

sys.path.insert(0, str(K.ROOT / "osf/v45/scripts"))
import budget_v0_45 as _B   # noqa: E402
from budget_v0_45 import part_cost, record_cost, worst_case, prices, SEARCH_FEE, WORST, OUTPUT_CAP   # noqa: E402,F401

_B.PROVIDER["gemini-4-carbon"] = "google"
# Google's pricing page, read 2026-12-12 (record vendor_pages_t6_r2.txt, branch t6-prep-r2, commit bcbc4e23)
_B.TOKEN_PRICES["gemini-4-carbon"] = {"standard": (4.0, 20.0)}
PROVIDER, TOKEN_PRICES = _B.PROVIDER, _B.TOKEN_PRICES
BUDGET_CAP_USD, PAUSE_AT_USD, JUDGE_RESERVE_USD = 100.0, 60.0, 4.0


class Ledger(_B.Ledger):
    def __init__(self, raw_path, state_path, cap=BUDGET_CAP_USD, pause_at=PAUSE_AT_USD, judge_reserve=JUDGE_RESERVE_USD):
        super().__init__(raw_path, state_path, cap, pause_at, judge_reserve)
