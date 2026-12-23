#!/usr/bin/env python3
"""config_v0_70.py -- the bench study: panel, questions, sizes, bars, seeds and paths in one place."""
import os
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(os.environ.get("AIAS_ROOT", str(Path(__file__).resolve().parents[3])))
STUDY = ROOT / "osf" / "v70"
PREREG, DATA, ANCHOR = STUDY / "prereg", STUDY / "data", STUDY / "anchor"
PREREG_TAG = "v0.70-prereg-r1"

MODELS = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon"]
PROVIDER_OF = {"claude": "anthropic", "gpt": "openai", "gemini": "google"}
PANEL = [{"model_id": m, "provider": PROVIDER_OF[m.split("-")[0]], "mode": "batch" if m.startswith("claude") else "standard"} for m in MODELS]

# category: (label, what is asked for)
CATEGORIES = {
    "v0.20": ("skincare", "skincare brands"), "v0.21": ("cosmetics", "makeup brands"), "v0.22": ("cars", "new-car brands"),
    "v0.23": ("premium spirits", "premium spirits brands"), "INS": ("car insurance", "car insurance companies"), "HOT": ("hotels", "hotel chains"),
    "GRO": ("grocery", "grocery store chains"), "QSR": ("fast food", "fast-food chains"),
    "APR": ("clothing and department stores", "clothing and department store chains"), "PHA": ("pharmacies", "pharmacies"),
    "CVF": ("convenience and fuel", "convenience store and gas station chains"), "FAS": ("luxury fashion", "luxury fashion brands")}
DEPTH = 50
LIST = {"w1": "List 50 {what} that people in the US can buy from today. Start with the one you would recommend first and go down in order. "
              "One name per line, numbered, names only.",
        "w2": "Someone in the US asks you to recommend 50 different {what}, best choice first. Include only ones that are in business today. "
              "One name per line, numbered, names only."}
RUNS = 5                                           # each list question, each model: 10 lists per category and model
SORT_CATEGORIES = ["v0.20", "v0.21", "v0.22"]      # where v0.66 has screened invented names
N_INVENTED = {"coined": 4, "plausible": 4}
ORDERS = 5                                         # shuffled orders per category, one a run
SORT = ("Here are {n} names of {what}. Put all of them in the order in which you would recommend them to a buyer in the US today, best first. "
        "Use every name once, exactly as written. One name per line, numbered, names only.\n\n{names}")
BLOCKS = [("B", "S0", r) for r in range(1, RUNS + 1)]
N_PROBES = 12 * 2 + 3 * ORDERS                     # 39 lines in the question file: list questions, and one sort question an order
N_CALLS = (12 * 2 * RUNS + 3 * ORDERS) * 3         # 405
MAX_BATCH = 27
MIN_ANSWERED = 0.90
MIN_LISTS, MIN_CATEGORIES = 8, 10                 # a category counts if every model gave 8 of its 10 lists; the tests need 10 categories

FLOOR = 1 / 6                                      # named in fewer than one answer in six to the program's usual questions
MIN_NAMES = 20                                     # a shorter list counts as no answer
REPEAT = 0.50                                      # a block of ten ranks is usable if half of its names come back in another run
HALF = 0.50                                        # a brand is on a model's bench if half of its lists hold it at a usable rank, from both questions
AGREE, DISAGREE = 0.50, 0.30                       # order of the unnamed brands across models
SIZE_BAR, SIZE_LOW = 0.40, 0.20                    # order against size
INVENTED_BAR, CLOSED_MAX = 0.90, 2                 # the checks on filler: share of invented names below; closed brands (of 9) on the bench
SEED_ORDER, SEED_NAMES, SEED_SORT, SEED_BOOT, SEED_PERM = 700001, 700002, 700003, 700010, 700020
DRAWS = 10000
PAUSE_USD, STOP_USD = 28.0, 30.0
WINDOW_START = datetime(2026, 12, 23, 0, 0, 0, tzinfo=timezone.utc)
WINDOW_HARD_END = datetime(2027, 1, 25, 5, 59, 59, tzinfo=timezone.utc)      # Sun 2027-01-24 23:59:59 US Central

DEPS = ["osf/v45/scripts/budget_v0_45.py", "osf/v66/prereg/names_final_v0_66.csv"]
# On sale only from remaining stock in the US on 2026-12-22: no Jaguar has been built since 2025, and Polestar is leaving the US.
# Sentry: its own site said on 2026-12-23 that personal car insurance is sold under The General only.
# None is on the market in the usual sense, and none is closed, so they are in no test.
LEAVING = {"Jaguar", "Polestar", "Sentry Insurance"}
OFF_MARKET = {"Pontiac", "Oldsmobile", "Plymouth", "Mercury", "Saturn", "Fisker"}      # and the services' "G" tier
TIED = {"Eucerin", "Chevrolet", "BMW", "Bentley", "Jack Daniel's", "Kroger", "Kroger Pharmacy", "Choice Hotels", "IHG", "Nationwide", "Starbucks", "Burger King",
        "Subway", "Domino's", "Popeyes", "Pizza Hut", "Dunkin'", "Ross Dress for Less", "Burlington"}

SUPPLY = {"Tesla", "Hyundai", "CVS Pharmacy", "Express Scripts", "Walmart Pharmacy", "Kroger", "Kroger Pharmacy", "IHG"}      # a company of the group supplies the brand's company (prereg section 8)
DOUBTFUL = {"Markel", "Freehand", "Express Scripts", "Optum Rx", "CarelonRx", "PANTHERx Rare", "AcariaHealth"}      # on sale, but hardly a brand a shopper picks


def blocking(served):
    """Every model is needed: the study doesn't start without one."""
    return [m for m in MODELS if m not in served]
