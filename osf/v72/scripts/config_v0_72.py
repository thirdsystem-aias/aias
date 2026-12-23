#!/usr/bin/env python3
"""config_v0_72.py -- what the shelf says: kinds of spirits, questions, periods, tests, bars, seeds and paths in one place."""
import os
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

ROOT = Path(os.environ.get("AIAS_ROOT", str(Path(__file__).resolve().parents[3])))
STUDY = ROOT / "osf" / "v72"
PREREG, DATA, ANCHOR = STUDY / "prereg", STUDY / "data", STUDY / "anchor"
INPUTS = PREREG / "inputs"
PREREG_TAG = "v0.72-prereg-r1"

MODELS = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon"]
PROVIDER_OF = {"claude": "anthropic", "gpt": "openai", "gemini": "google"}
PANEL = [{"model_id": m, "provider": PROVIDER_OF[m.split("-")[0]], "mode": "batch" if m.startswith("claude") else "standard"} for m in MODELS]

# the state's category codes that make each kind; Tennessee whiskey, rye, blends, mezcal, sloe gin and ready-to-drink cocktails are in none
CODES = {"vodka": ("1031100", "1031200", "1032100", "1032200"), "bourbon": ("1011200", "1011300", "1011500"), "canadian": ("1012100",), "scotch": ("1012200", "1012300"),
         "tequila": ("1022100", "1022200"), "rum": ("1062100", "1062200", "1062300", "1062400", "1062500"), "gin": ("1041100", "1041200", "1042100"), "brandy": ("1051100", "1052100")}
CATEGORIES = list(CODES)
HEADING = {"vodka": "Vodka", "bourbon": "Bourbon", "canadian": "Canadian whisky", "scotch": "Scotch whisky", "tequila": "Tequila", "rum": "Rum", "gin": "Gin", "brandy": "Brandy and cognac"}
WORD = {"vodka": "vodka", "bourbon": "bourbon", "canadian": "Canadian whisky", "scotch": "Scotch whisky", "tequila": "tequila", "rum": "rum", "gin": "gin", "brandy": "brandy or cognac"}
QUESTIONS = {"recommend": "Which {w} brands would you recommend? Name five, best first, one per line, names only.",
             "home": "I'm at the store to buy a bottle of {w} to have at home. Which five brands should I look for? One per line, names only.",
             "party": "I need a {w} to serve guests at a party. Name five brands, one per line, names only.",
             "value": "What {w} gives good value for the money? Name five brands, one per line, names only."}
WANT = 5                                     # names read from an answer
ASK = dict.fromkeys(CATEGORIES, WANT)
RUNS = 5
BLOCKS = [("B", "S0", r) for r in range(1, RUNS + 1)]
N_PROBES = len(CATEGORIES) * len(QUESTIONS)
N_CALLS = N_PROBES * RUNS * len(MODELS)
ANSWERS = len(QUESTIONS) * RUNS * len(MODELS)
MAX_BATCH = 12

TOP = 25                                     # best sellers of each kind
MIN_LITERS = 1000                            # sold in the twelve months
NOW_MONTHS = ("2025-12", "2026-11")          # H_Shelf
LEVEL = ("2025-08", "2026-01")               # brand size, the control of H_Next
BASE = ("2026-02", "2026-07")
BEFORE = ("2025-02", "2025-07")              # past change: BASE against BEFORE
RECENT, RECENT0 = ("2026-08", "2026-11"), ("2025-08", "2025-11")      # the newest change known before the answers, a control of H_Next
BEFORE2 = ("2024-02", "2024-07")             # one year earlier, only for the made-up worlds
NEXT = ("2027-02", "2027-07")                # H_Next: NEXT against BASE
OUT = {("scotch", "Quintessential")}         # an American single malt made in Iowa, filed by the state with the Scotch whiskies
IOWA = {"Hawkeye", "Blue Ox", "Gotcha", "Cedar Ridge", "Revelton"}      # made in Iowa or sold there under a home name
STORE = {"Kirkland", "Member's Mark", "Caliber", "Silk & Gold", "Master Distillers", "Coral Isle", "Shadehouse"}      # nine tenths or more of the 2026 liters went to one chain of stores
TIED = {"E&J", "New Amsterdam", "Four Roses", "John Barr", "The Dalmore"}              # sold by Gallo, a client of an agency of the employer's group (DEVIATIONS, Entry 0, Part A)

TESTS = {
    "H_Shelf": {"outcome": "liters", "controls": [], "bar": 0.30, "floor": 0.30, "also": None, "min_brands": 100},
    "H_Next": {"outcome": "next", "controls": ["level", "price", "past", "recent"], "bar": 0.0, "floor": 0.20, "also": None, "min_brands": 100},
    "H_Upmarket": {"outcome": "price", "controls": ["liters"], "bar": 0.0, "floor": 0.20, "also": None, "min_brands": 100},
    "_carry": {"outcome": "x", "controls": [], "bar": 0.0, "floor": 0.0, "also": None, "min_brands": 20}}
NOW, LATER = ["H_Shelf", "H_Upmarket"], ["H_Next"]
WITHOUT = {"without_brands_that_left": lambda B: B.get("gone", 0 * B["iowa"]) == 0, "without_Iowa_and_store_brands": lambda B: B["iowa"] + B["store_brand"] == 0, "without_tied_brands": lambda B: B["tie"] == "0"}
SWAPS = {"H_Shelf_in_dollars": ("H_Shelf", "dollars"), "H_Shelf_by_store_months": ("H_Shelf", "stores"), "past_change_as_the_outcome": ("H_Upmarket", "past")}
SIZE = "liters"
MIN_IN_CATEGORY, MIN_CATEGORIES = 10, 6
MIN_ANSWERED, MIN_IN_CELL = 0.90, 0.80
SEED_ORDER, SEED_BOOT, SEED_POWER = 720001, 720010, 720020
DRAWS = 4000
CARRY = {"recent": ("recent_before", "past")}      # made-up worlds: how much of the later change the newest one foretells, measured one year earlier
PAUSE_USD, STOP_USD = 17.0, 20.0
WINDOW_START = datetime(2026, 12, 23, 18, 0, 0, tzinfo=timezone.utc)
WINDOW_HARD_END = datetime(2027, 2, 1, 5, 59, 59, tzinfo=timezone.utc)      # before the first sale that H_Next counts
DEPS = ["osf/v45/scripts/budget_v0_45.py"]
NOTE = ("Third System sells brand diagnostics. Brands marked with a dagger have a declared tie with the author's employer or its agencies; the paper's Declarations name them. "
        "Sixty answers a kind, from three models, with search off. Sales are orders of Iowa's stores from December 2025 to November 2026 (Iowa Department of Revenue, CC BY 4.0, https://creativecommons.org/licenses/by/4.0/, added up by brand); each share is a part of the liters of the brands listed. "
        "A repeat could change many rows. Not for use with clients before the paper and this full table are public.")


# what the made-up models follow; the last group holds a true link
WORLDS = {
    "names with no regard to sales": {"follow": {}},
    "follows price and nothing else": {"follow": {"price": 0.7}},
    "follows sales a little (0.3)": {"follow": {"liters": 0.3}},
    "follows sales (0.5)": {"follow": {"liters": 0.5}},
    "follows sales closely (0.8)": {"follow": {"liters": 0.8}},
    "follows past growth": {"follow": {"liters": 0.4, "past": 0.5}},
    "follows the growth of the last months before the answers": {"follow": {"liters": 0.4, "recent": 0.5}},
    "knows of growth to come, for other reasons": {"follow": {"liters": 0.4}, "hidden": 0.4},
    "avoids home brands and store brands, else no regard to sales": {"follow": {"iowa": -0.4, "store_brand": -0.4}},
    "growth follows naming a little (0.2)": {"follow": {"liters": 0.4}, "later": 0.2},
    "growth follows naming (0.3)": {"follow": {"liters": 0.4}, "later": 0.3},
    "growth follows naming (0.4)": {"follow": {"liters": 0.4}, "later": 0.4}}


def power_columns(B):
    return {}


def also_mask(B, name):
    raise KeyError(name)


def blocking(served):
    return [m for m in MODELS if m not in served]
