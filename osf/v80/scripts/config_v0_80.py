#!/usr/bin/env python3
"""config_v0_80.py -- the brands AI names, December 2026: categories, question sets, models, limits, seeds and paths."""
import os
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(os.environ.get("AIAS_ROOT", str(Path(__file__).resolve().parents[3])))
STUDY = ROOT / "osf" / "v80"
PREREG, DATA, ANCHOR = STUDY / "prereg", STUDY / "data", STUDY / "anchor"
PREREG_TAG = "v0.80-prereg-r1"

MODELS = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon"]
PROVIDER_OF = {"claude": "anthropic", "gpt": "openai", "gemini": "google"}
PANEL = [{"model_id": m, "provider": PROVIDER_OF[m.split("-")[0]], "mode": "batch" if m.startswith("claude") else "standard"} for m in MODELS]

# key: (label for readers, what is asked for, the field in "don't know much about ...")
CATEGORIES = {
    "skincare": ("Skincare", "skincare brands", "skincare"), "makeup": ("Makeup", "makeup brands", "makeup"),
    "shampoo": ("Shampoo", "shampoo brands", "shampoo"), "toothpaste": ("Toothpaste", "toothpaste brands", "toothpaste"),
    "mattresses": ("Mattresses", "mattress brands", "mattresses"), "cookware": ("Cookware", "cookware brands", "cookware"),
    "luggage": ("Luggage", "luggage brands", "luggage"), "running": ("Running shoes", "running shoe brands", "running shoes"),
    "jeans": ("Jeans", "jeans brands", "jeans"), "jackets": ("Outdoor jackets", "outdoor jacket brands", "outdoor jackets"),
    "coffee": ("Packaged coffee", "packaged coffee brands", "coffee"), "dogfood": ("Dog food", "dog food brands", "dog food"),
    "hotels": ("Hotel chains", "hotel chains", "hotels"), "airlines": ("Airlines", "airlines", "airlines"),
    "insurance": ("Car insurance", "car insurance companies", "car insurance"), "chocolate": ("Chocolate", "chocolate brands", "chocolate")}
SETS = ["grid", "claude", "openai", "google"]      # who wrote the questions: a rule and a draw; a Claude model; an OpenAI model; a Google model
PER_SET = 12
N_MAIN = len(SETS) * PER_SET                       # 48 questions a category
ENDING = "Name five, one per line, names only."
ASK = 5
BRIDGE = {"skincare": "v0.20", "makeup": "v0.21", "hotels": "HOT", "insurance": "INS"}      # the six questions of the year's earlier tables, copied from v0.75

# The grid of v0.75, word for word; only the ending differs
GRID = {"need": ["quality", "a name I can trust", "that I can find it in any state", "that it isn't what everybody else picks"],
        "occasion": ["I need to choose this week.", "I'm in no hurry and I'm comparing options.", "The last one I chose let me down."],
        "budget": ["I want to keep the cost low", "I'd like to stay at a middle price", "I'm ready to pay more for something better"],
        "buyer": ["I live in the US and don't know much about {field}.", "I live in the US and I'm in my thirties.", "I live in the US and I'm in my sixties."],
        "form": ["Which {what} would you recommend?", "What are the best {what} for me?", "Which {what} should I look at first?"]}
SENTENCE = "{buyer} {occasion} {budget}, and what matters most to me is {need}. {form} " + ENDING

RUNS = 1
BLOCKS = [("B", "S0", 1)]
N_PROBES = len(CATEGORIES) * N_MAIN + len(BRIDGE) * 12      # 816
N_CALLS = N_PROBES * len(MODELS)                            # 2,448
MAX_BATCH = 70

MIN_ANSWERED = 0.90                                # of each model's calls in a category, else the category isn't printed
MIN_CATEGORIES = 14                                # with fewer usable categories the three tests are UNDETERMINED
HOLDS, ONE = 0.70, 0.50                            # bars of H_Holds and H_One
FAVORITE_YES, FAVORITE_NO = 0.75, 0.25             # H_Favorite: 12 of 16 or more; 4 of 16 or fewer
SEED_GRID, SEED_ORDER = 800010, 800011
PAUSE_USD, STOP_USD = 38.0, 50.0
WINDOW_START = datetime(2026, 12, 26, 0, 0, 0, tzinfo=timezone.utc)
WINDOW_HARD_END = datetime(2027, 1, 1, 5, 59, 59, tzinfo=timezone.utc)      # Thu 2026-12-31 23:59:59 US Central

DEPS = ["osf/v45/scripts/budget_v0_45.py", "osf/v45/prereg/probes_v0_45.jsonl"]


def blocking(served):
    """Every model is needed: the study doesn't start without one."""
    return [m for m in MODELS if m not in served]


def open_today(specs, raw_path, now=None):
    """One sitting: every call is open until the window closes. What failed is asked again; an answered call never is."""
    return specs
