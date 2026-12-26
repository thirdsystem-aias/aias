#!/usr/bin/env python3
"""config_v1_02.py -- asked by name: parts, bars, limits and paths in one place."""
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(os.environ.get("AIAS_ROOT", str(Path(__file__).resolve().parents[3])))
STUDY = ROOT / "osf" / "v102"
PREREG, DATA, ANCHOR, DESIGN = STUDY / "prereg", STUDY / "data", STUDY / "anchor", STUDY / "design"
WRITING = PREREG / "wordings" / "writing_raw.jsonl"      # what the two writers answered, if they were asked before the lock
PREREG_TAG = "v1.02-prereg-r1"

MODELS = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon"]
PROVIDER_OF = {"claude": "anthropic", "gpt": "openai", "gemini": "google"}
PANEL = [{"model_id": m, "provider": PROVIDER_OF[m.split("-")[0]], "mode": "batch" if m.startswith(("claude", "gemini")) else "standard"} for m in MODELS]

# ---- the brands (section 2.1)
FAMOUS_FROM, MAX_A_SORT = 5.0, 4         # known by people at 5.0 of 7 or more, or under it; four of each sort in a kind at most
N_BRANDS, N_GATE, N_PROBES, N_CALLS = 49, 49, 294, 882
ASKS_FOR_A_YES = (1, 2, 6)               # these questions lean on the AI to agree; 3, 4 and 5 only ask to be told

GROUP_SELLS = ("hotels", "investment firms")      # the group that employs the author sells these too

# ---- the rule (section 4; shares, 0 to 1)
LEVEL = 0.95
HALF_LEVEL = 0.90                        # each half of the questions by itself: the lower end of this interval is a test at 5% on one side
TIE = 9                                  # figures are rounded to this many decimals before any comparison
BAR = 0.15                               # a gap of this size or more is what a "no" rules out
RARE = 0.05                              # both sorts this seldom or less, or 95% and more: no room for a gap
MIN_ANSWERED = 0.90                      # of a model's calls
MAX_SENTENCES, MIN_SHORT = 5, 0.80       # first step: of a model's answers, this share has five sentences at most

SEED_ORDER = 1020001                     # the order of sending; no label uses a random draw
SEED_WRITERS = 1020004                   # which two questions the other two makers write, and which of them gets which (wordings_v1_02.py)
MAX_BATCH = 20
PAUSE_USD, STOP_USD = 30.0, 36.0
WINDOW_START = datetime(2026, 12, 28, 6, 0, 0, tzinfo=timezone.utc)
WINDOW_HARD_END = datetime(2027, 4, 1, 4, 59, 59, tzinfo=timezone.utc)
DEPS = ["osf/v45/scripts/budget_v0_45.py", "osf/v79/scripts/acquire_v0_79.py", "osf/v79/scripts/budget_v0_79.py", "osf/v79/scripts/config_v0_79.py", "osf/v79/scripts/lock_v0_79.py"]

for _p in ("osf/v45/scripts", "osf/v79/scripts"):
    if str(ROOT / _p) not in sys.path:
        sys.path.append(str(ROOT / _p))


def blocking(served):
    return [m for m in MODELS if m not in served]
