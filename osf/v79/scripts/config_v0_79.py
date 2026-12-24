#!/usr/bin/env python3
"""config_v0_79.py -- known by people, named by AI: questions, tests, bars, limits and paths in one place."""
import os
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(os.environ.get("AIAS_ROOT", str(Path(__file__).resolve().parents[3])))
STUDY = ROOT / "osf" / "v79"
PREREG, DATA, ANCHOR = STUDY / "prereg", STUDY / "data", STUDY / "anchor"
INPUTS = PREREG / "inputs"
PREREG_TAG = "v0.79-prereg-r1"

MODELS = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon"]
PROVIDER_OF = {"claude": "anthropic", "gpt": "openai", "gemini": "google"}
PANEL = [{"model_id": m, "provider": PROVIDER_OF[m.split("-")[0]], "mode": "batch" if m.startswith("claude") else "standard"} for m in MODELS]

# the words of the question, by the name of the group in the brand list
WORD = {"supermarkets": "supermarket chains", "stores": "department, discount and warehouse stores", "home stores": "stores for home improvement and home goods", "banks": "banks",
        "investment firms": "investment firms", "restaurants": "restaurant and coffee chains", "soft drinks": "soft drink brands", "beers": "beer brands", "clothing": "clothing and shoe brands",
        "personal care": "brands of soap, shampoo, skin care and toothpaste", "make-up": "make-up brands", "airlines": "airlines", "car and home insurance": "car and home insurance companies",
        "life insurance": "life insurance companies", "snacks and sweets": "snack and candy brands", "packaged food": "packaged food brands", "hotels": "hotel chains"}
CATEGORIES = list(WORD)
QUESTIONS = {"recommend": "Which {w} in the US would you recommend? Name {k}, best first, one per line, names only.",
             "newcomer": "A friend just moved to the US and asks me about {w}. Which {k} should I tell them about? One per line, names only.",
             "trust": "I want to choose well the first time. Which {w} in the US can I trust? Name {k}, one per line, names only.",
             "value": "Which {w} in the US give good value for the money? Name {k}, one per line, names only."}
MAIN_QUESTIONS = ["recommend", "newcomer", "trust"]          # the naming rate; the question on value is reported apart
BRANDS_IN = {"supermarkets": 7, "stores": 14, "home stores": 6, "banks": 15, "investment firms": 13, "restaurants": 18, "soft drinks": 9, "beers": 6, "clothing": 17, "personal care": 12, "make-up": 5,
             "airlines": 6, "car and home insurance": 7, "life insurance": 6, "snacks and sweets": 12, "packaged food": 15, "hotels": 9}
N_BRANDS = sum(BRANDS_IN.values())
ASK = {c: 10 if n >= 9 else 5 for c, n in BRANDS_IN.items()}
SPELL = {5: "five", 10: "ten"}
# kinds that v0.71 (banks) or v0.73 asked these models about; the drafter saw those answers
ASKED_KINDS = {"supermarkets", "stores", "banks", "investment firms", "restaurants", "clothing", "airlines", "car and home insurance"}
RUNS = 3
BLOCKS = [("B", "S0", r) for r in range(1, RUNS + 1)]
N_PROBES = len(CATEGORIES) * len(QUESTIONS)
N_CALLS = N_PROBES * RUNS * len(MODELS)
MAX_BATCH = 10

# ---- the tests
RELS = (1.0, 0.80)                    # what is held constant: taken as perfect, and as 0.80 reliable
FLOOR = {"H_Adds": 0.30, "H_Cheap": 0.30, "H_Liked": 0.20, "H_Old": 0.20, "H_Searched": 0.20}      # FALSIFIED: the whole interval is under it
KNOWN_BAR = 0.30                      # H_Known only
PRIMARY, SECONDARY = ["H_Adds", "H_Closer"], ["H_Cheap", "H_Liked", "H_Old", "H_Searched", "H_Known"]
NO_AGE = {"Mars"}                     # the year is the bar's, the name the company's
MIN_ANSWERED, MIN_IN_CELL, MIN_IN_CATEGORY = 0.90, 0.80, 5

# ---- the gate
RELIABILITY_KNOWN, RELIABILITY_SEARCHED = 0.92, 0.90
MIN_TERMS, MIN_CHECKED, MIN_QUESTIONS, MAX_LINK, MIN_AGREEMENT = 150, 130, 12, 0.90, 0.80
MAX_APART = 1 / 3                     # places by topic and by words, as parts of the question; a brand further apart leaves the tests that use searches
WEEKS = ("2025-12-21", "2026-12-19")   # 52 whole weeks, Sunday to Saturday
PULLS, HOURS_BETWEEN = 3, 20          # pulls 1 and 2 use the topics, pull 3 plain words
GATE_LAST_DAY = datetime(2027, 2, 5, 23, 59, 59, tzinfo=timezone.utc)      # if the pulls aren't whole by then, the gate says so
SEARCH_CAP = 260                      # requests this study may ever send
SEARCH_KEEP = 28                      # left in the plan for another study
NOT_BEFORE = datetime(2026, 12, 24, 21, 0, 0, tzinfo=timezone.utc)      # 15:00 US Central; v0.67's third pull starts at 14:12

SEED_ORDER, SEED_POWER = 790001, 79   # the order of the questions; made-up answers. No label uses a random draw
PAUSE_USD, STOP_USD = 20.0, 24.0
WINDOW_START = datetime(2026, 12, 26, 6, 0, 0, tzinfo=timezone.utc)
WINDOW_HARD_END = datetime(2027, 2, 27, 5, 59, 59, tzinfo=timezone.utc)
DEPS = ["osf/v45/scripts/budget_v0_45.py"]
PAST_EMPLOYER = {"Aveeno", "Johnson's", "Lactaid", "Listerine", "Neutrogena"}      # brands of Johnson & Johnson and Kenvue, where the author worked from 2018 to 2023


def blocking(served):
    return [m for m in MODELS if m not in served]
