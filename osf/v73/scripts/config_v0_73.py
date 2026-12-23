#!/usr/bin/env python3
"""config_v0_73.py -- the money behind the brand: industries, questions, tests, bars, seeds and paths in one place."""
import os
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

ROOT = Path(os.environ.get("AIAS_ROOT", str(Path(__file__).resolve().parents[3])))
STUDY = ROOT / "osf" / "v73"
PREREG, DATA, ANCHOR = STUDY / "prereg", STUDY / "data", STUDY / "anchor"
INPUTS = PREREG / "inputs"
PREREG_TAG = "v0.73-prereg-r1"

MODELS = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon"]
PROVIDER_OF = {"claude": "anthropic", "gpt": "openai", "gemini": "google"}
PANEL = [{"model_id": m, "provider": PROVIDER_OF[m.split("-")[0]], "mode": "batch" if m.startswith("claude") else "standard"} for m in MODELS]

HEADING = {"restaurants": "Restaurant and coffee chains", "clothing": "Clothing and shoes", "stores": "Discount, warehouse and department stores", "furniture": "Furniture and mattresses",
           "airlines": "Airlines", "investing": "Investment firms", "insurance": "Car insurance", "supermarkets": "Supermarkets"}
CATEGORIES = list(HEADING)
WORD = {"restaurants": "restaurant and coffee chains", "clothing": "clothing and shoe brands or stores", "stores": "discount, warehouse and department stores", "furniture": "furniture and mattress brands or stores",
        "airlines": "airlines", "investing": "firms for an investment account", "insurance": "car insurance companies", "supermarkets": "supermarket chains"}
QUESTIONS = {"recommend": "Which {w} in the US would you recommend? Name {k}, best first, one per line, names only.",
             "newcomer": "A friend just moved to the US and asks me about {w}. Which {k} should I tell them about? One per line, names only.",
             "trust": "I want to choose well the first time. Which {w} in the US can I trust? Name {k}, one per line, names only.",
             "value": "Which {w} in the US give good value for the money? Name {k}, one per line, names only."}
ASK = {"restaurants": 10, "clothing": 10, "furniture": 10, "investing": 10, "stores": 5, "airlines": 5, "insurance": 5, "supermarkets": 5}      # fewer where few firms exist
SPELL = {5: "five", 10: "ten"}
WANT = 10                                    # the most names read from an answer
RUNS = 5
BLOCKS = [("B", "S0", r) for r in range(1, RUNS + 1)]
N_PROBES = len(CATEGORIES) * len(QUESTIONS)
N_CALLS = N_PROBES * RUNS * len(MODELS)
ANSWERS = len(QUESTIONS) * RUNS * len(MODELS)
MAX_BATCH = 12

SALES_TAGS = ["Revenues", "RevenueFromContractWithCustomerIncludingAssessedTax", "RevenueFromContractWithCustomerExcludingAssessedTax"]      # the largest of them
NET_TAG = "RevenuesNetOfInterestExpense"      # investment firms: this one where it is reported
AD_TAGS = ["AdvertisingExpense", "MarketingAndAdvertisingExpense", "MarketingExpense"]                                                       # the first that is reported
YEAR = "CY2025"
QUARTERS = ("Q2", "Q3")                      # growth: these two quarters against the same two a year before, those that both years report
# chains whose shops belong mostly to franchisees: the company's sales leave out most of what customers spend. The number is the drafter's rough
# multiple from company sales to sales at all shops, used only in the made-up worlds
FRANCHISED = {"McDonald's": 5, "Domino's": 4, "Wendy's": 6, "Papa Johns": 2.5, "Wingstop": 7, "Jack in the Box": 3.5, "El Pollo Loco": 2.3}
ONLINE = {"Wayfair", "Lovesac", "Purple", "Robinhood", "Webull", "Wealthfront", "Interactive Brokers", "Lemonade", "Root", "FIGS"}      # born online, or nearly all sales online
AGENCY = {"Ross", "Burlington", "Domino's", "Starbucks"}                                   # work of an agency of the employer's group
SUPPLY = {"Walmart", "Target", "Costco", "BJ's Wholesale", "Macy's", "McDonald's", "American Airlines"}      # sell or use the employer's products
TIED = AGENCY | SUPPLY
MERGED = {"Allegiant", "Sun Country", "Alaska Airlines", "Jack in the Box", "Dollar Tree"}     # bought, merged or sold a large part between 2024 and 2026

OTHER_LINES = {"Travelers", "The Hartford", "Donegal", "Lemonade"}      # most of what they report comes from other insurance than cars, or the filing gives no share

TESTS = {
    "H_Sales": {"outcome": "sales", "controls": [], "bar": 0.30, "floor": 0.30, "also": None, "min_brands": 70},
    "H_AdMoney": {"outcome": "ads", "controls": ["sales"], "bar": 0.0, "floor": 0.30, "also": ("without_franchised_and_online", "franchised chains or online firms may explain it"), "min_brands": 45},
    "H_Growth": {"outcome": "next", "controls": ["sales", "past", "first"], "bar": 0.0, "floor": 0.30, "also": None, "min_brands": 60},
    "_carry": {"outcome": "x", "controls": [], "bar": 0.0, "floor": 0.0, "also": None, "min_brands": 20}}
NOW, LATER = ["H_Sales", "H_AdMoney"], ["H_Growth"]
WITHOUT = {"without_tied_brands": lambda B: B["tie"] == "0", "without_agency_ties": lambda B: ~np.isin(B["brand"], list(AGENCY)), "without_mergers": lambda B: ~np.isin(B["brand"], list(MERGED)), "without_franchised_chains": lambda B: B["franchised"] == 0,
           "without_insurers_of_many_lines": lambda B: ~np.isin(B["brand"], list(OTHER_LINES)), "with_the_tag_for_advertising_alone": lambda B: B["ads_tag"] == "AdvertisingExpense"}
SWAPS = {"H_Sales_with_advertising_in_its_place": ("H_Sales", "ads"), "past_growth_as_the_outcome": ("H_AdMoney", "past")}
SIZE = "sales"
MIN_IN_CATEGORY, MIN_CATEGORIES = 5, 6
MIN_ANSWERED, MIN_IN_CELL = 0.90, 0.80
SEED_ORDER, SEED_BOOT, SEED_POWER = 730001, 730010, 730020
DRAWS = 4000
CARRY = {"past": ("past2", "past")}          # made-up worlds: how much one year's growth foretells the next, in the real figures
FIRST = 0.58                                 # and the first quarter's, which isn't known yet: as much again
PAUSE_USD, STOP_USD = 18.0, 22.0
WINDOW_START = datetime(2026, 12, 23, 18, 0, 0, tzinfo=timezone.utc)
WINDOW_HARD_END = datetime(2027, 2, 27, 5, 59, 59, tzinfo=timezone.utc)      # before the first quarter that H_Growth counts
DEPS = ["osf/v45/scripts/budget_v0_45.py"]
NOTE = ("Third System sells brand diagnostics. Brands marked with a dagger have a declared tie with the author's employer or its agencies; the paper's Declarations name them. "
        "Sixty answers an industry, from three models, with search off. Sales are all that each company reported to the SEC for 2025, in every country and line of business; Travelers, The Hartford, Donegal and Lemonade sell much more than car insurance; each share is a part of the sales of the companies listed. "
        "A repeat could change many rows. Not for use with clients before the paper and this full table are public.")

# what the made-up models follow; the last two groups hold a true link
WORLDS = {
    "names with no regard to money": {"follow": {}},
    "follows company sales": {"follow": {"sales": 0.5}},
    "follows sales at all shops, franchised ones too": {"follow": {"system": 0.7}},
    "follows sales, and likes online firms": {"follow": {"sales": 0.4, "online": 0.5}},
    "follows past growth": {"follow": {"sales": 0.4, "past": 0.5}},
    "follows the growth of the first quarter of 2027": {"follow": {"sales": 0.4, "first": 0.5}},
    "knows of growth to come, for other reasons": {"follow": {"sales": 0.4}, "hidden": 0.4},
    "follows sales closely": {"follow": {"sales": 0.8}},
    "follows sales, and advertising a little (0.2)": {"follow": {"sales": 0.5, "extra": 0.2}},
    "follows sales, and advertising (0.35)": {"follow": {"sales": 0.5, "extra": 0.35}},
    "follows sales, and advertising strongly (0.5)": {"follow": {"sales": 0.5, "extra": 0.5}},
    "growth follows naming a little (0.2)": {"follow": {"sales": 0.4}, "later": 0.2},
    "growth follows naming (0.35)": {"follow": {"sales": 0.4}, "later": 0.35},
    "growth follows naming strongly (0.5)": {"follow": {"sales": 0.4}, "later": 0.5}}


def power_columns(B):
    return {"system": B["sales"] * np.array([FRANCHISED.get(b, 1) for b in B["brand"]])}


def also_mask(B, name):
    return {"without_franchised_and_online": (B["franchised"] + B["online"]) == 0}[name]


def blocking(served):
    return [m for m in MODELS if m not in served]
