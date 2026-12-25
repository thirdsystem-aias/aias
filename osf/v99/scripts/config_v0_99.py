#!/usr/bin/env python3
"""config_v0_99.py -- do our questions match what people type: sets, bars, limits and paths in one place."""
import json
import os
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(os.environ.get("AIAS_ROOT", str(Path(__file__).resolve().parents[3])))
STUDY = ROOT / "osf" / "v99"
PREREG, DATA, ANCHOR, DESIGN = STUDY / "prereg", STUDY / "data", STUDY / "anchor", STUDY / "design"
PREREG_TAG = "v0.99-prereg-r1"

MODELS = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon"]
PROVIDER_OF = {"claude": "anthropic", "gpt": "openai", "gemini": "google"}
PANEL = [{"model_id": m, "provider": PROVIDER_OF[m.split("-")[0]], "mode": "batch" if m.startswith("claude") else "standard"} for m in MODELS]

# ---- categories, from the one with the most usable searches to the one with the fewest
NAMES = {"skincare": "Skincare", "jeans": "Jeans", "makeup": "Makeup", "jackets": "Outdoor jackets", "cookware": "Cookware", "luggage": "Luggage", "shampoo": "Shampoo", "mattresses": "Mattresses"}
SIZE = PREREG / "size_v0_99.json"      # written once v0.80 is scored: v0.80's cost of a call and the categories that follow from it
_size = json.loads(SIZE.read_text(encoding="utf-8")) if SIZE.exists() else {"categories": list(NAMES), "usd_per_call": {}}
CATEGORIES = _size["categories"]
USD_PER_CALL = _size["usd_per_call"]
FEW, MOST_USD_PER_CALL = 6, 0.0145      # above this cost of a call in v0.80, only the first six categories are asked
EXTRA = ["jeans", "makeup", "jackets"]      # 100 searches instead of 48

# ---- question sets
N_PEOPLE, N_TWINS, N_EACH, N_BARE, N_MORE = 48, 24, 8, 4, 52      # a category; N_EACH questions from each of the three writers of OURS
OURS = ("grid", "openai", "google")
OLD_SETS = ("grid", "claude", "openai", "google")      # v0.80's four sets, 12 questions a category
ASK, ENDING = "Which brands would you suggest?", "I'm in the US. Name five, one per line, names only."
FIRST = 6      # the main sets of the first six categories are asked first: if the money ends later, six whole categories are there and the rule can be read
BLOCKS = [("1", "S0", 1), ("2", "S0", 1), ("3", "S0", 1), ("4", "S0", 1)]      # the main sets of the first six categories; of the other two; the bare searches; the extra searches
EXTRA_BLOCK, EXTRA_ROOM = "4", 8.0      # the extra searches start only with this much left under the hard stop
MAX_BATCH = 20

# ---- rules (shares, 0 to 1)
N_BRANDS = 24      # from v0.80, and as many from the answers to the shoppers' words
ORDER, ORDER_LOW, MOVE = 0.70, 0.50, 0.15
FLOOR = 0.10
SAME_DAY = 0.05      # v0.80's answers are compared only if our questions moved no more than this between the two days
MIN_ANSWERED, MISSING_CATEGORIES = 0.90, {8: 2, 6: 1}
KAPPA, STYLE = 0.55901, 0.14893      # v0.75's widened margin (its registration, Entry 5, and its result)

SEED_DRAW, SEED_ORDER, SEED_SHOW = 990001, 990002, 990003      # which searches; the order of the questions; two described figures. No label uses a random draw after the calls
PAUSE_USD, STOP_USD = 34.0, 40.0
WINDOW_START = datetime(2026, 12, 27, 6, 0, 0, tzinfo=timezone.utc)
WINDOW_HARD_END = datetime(2027, 3, 1, 5, 59, 59, tzinfo=timezone.utc)
DEPS = ["osf/v45/scripts/budget_v0_45.py"]
_extra = [c for c in EXTRA if c in CATEGORIES]
N_PROBES = len(CATEGORIES) * (N_PEOPLE + N_TWINS + 3 * N_EACH + N_BARE) + len(_extra) * N_MORE      # 956 with eight categories
N_CALLS = N_PROBES * len(MODELS)


def blocking(served):
    return [m for m in MODELS if m not in served]
