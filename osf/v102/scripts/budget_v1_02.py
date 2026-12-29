#!/usr/bin/env python3
"""budget_v1_02.py -- the price table and spend ledger of v0.79, imported unchanged, with this study's pause and hard stop. What the
writing of two questions cost counts too, if it was done.
List prices, USD per 1M tokens, input / output:
  claude-fable-5-2  8 / 40, Batch 4 / 20     platform.claude.com, pricing, read 2026-12-25 for v0.89
  gpt-6-astra       10 / 50                  its own page at OpenAI (copy of 2026-12-19); not on OpenAI's general price page any more
  gemini-4-carbon   4 / 20, Batch 2 / 10, output with thinking   aistudio.google.com/docs/pricing, read 2026-12-25
They are read again on the day of the lock (LOCK_STEPS.md, block 0)."""
import json

import config_v1_02 as K
import budget_v0_79 as _B79   # noqa: F401  (adds gemini-4-carbon to the table)
import budget_v0_45 as _B
from budget_v0_45 import record_cost, worst_case, prices   # noqa: F401

_B.TOKEN_PRICES["gemini-4-carbon"]["batch"] = (2.0, 10.0)      # Google's batch service, half of the list price; the same page, read 2026-12-25


def spent_in(path):
    return sum(record_cost(json.loads(x)) for x in path.read_text(encoding="utf-8").splitlines() if x.strip()) if path.exists() else 0.0


class Ledger(_B.Ledger):
    def __init__(self, raw_path, state_path, cap=K.STOP_USD, pause_at=K.PAUSE_USD, writing=None):
        super().__init__(raw_path, state_path, cap, pause_at, 0.0)      # no model reads an answer, so nothing is kept back
        self.actual += spent_in(writing or K.WRITING)
