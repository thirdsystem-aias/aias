"""config_v1_46.py -- every fixed number of v1.46 (how to count a brand). Opens no answer."""
from pathlib import Path

STUDY = Path(__file__).resolve().parents[1]
ROOT = STUDY.parents[2]
PREREG, DATA, ANCHOR = STUDY / "prereg", STUDY / "data", STUDY / "anchor"
PREREG_TAG = "v1.46-prereg-r1"

MEASURES = ["share", "first", "weight", "mentions", "peranswer", "rank", "odds"]
LABELS = {"share": "Share of answers", "first": "First name", "weight": "Weight by position", "mentions": "Share of mentions", "peranswer": "Share within each answer", "rank": "Rank in the answer", "odds": "Odds against the category"}
FLOOR = 0.05          # a brand is in if its share of answers, averaged over the question sets, is 5% or more
MIN_BRANDS = 5        # a category needs this many
SEPARATION_LOSS = 0.03
GAIN = 0.90           # the winner has to move 10% less than the plain share
MIN_CATEGORIES = 6
RUNS = 3

# the test: two sets of questions a category, put to the same three AIs
SERVICES = {"GRO": "Grocery", "QSR": "Fast food", "APR": "Clothing and department stores", "PHA": "Pharmacies", "CVF": "Convenience and fuel", "FAS": "Luxury fashion"}
PRODUCTS = {"v0.19": "High-end headphones", "v0.22": "Cars"}
TIED = ["v0.19", "v0.22"]      # the result is also printed without these two

C044, C128, C129 = "0af9cb9197201262e61884b0f30c5f313d11d606", "d76496b2c46604d806876575bd02c93d0139e8fd", "add3dac2beab3bf92dd0797f393263f1d040f502"
C075, C144 = "75099f7cfdf23971f94cba5c9fd3118444a9a36f", "91158d63492a63dea7d0fefab1eb823daed72ad0"
SIX = (C044, "osf/v44/data/v44_raw.jsonl")
SITUATIONS = (C128, "osf/methodology/v1_28/data/v128_raw.jsonl")
REGISTRY = {"GRO": "gro_grocery_chains", "QSR": "qsr_fast_food_chains", "APR": "apr_clothing_department_stores", "PHA": "pha_pharmacies", "CVF": "cvf_convenience_fuel", "FAS": "fas_fashion_luxury"}
CODED129 = (C129, "osf/methodology/v1_29/data/coded_SQ/v112_mentions.csv")
CODED044 = (C044, "osf/v44/data/coded/v44_phase_b.csv")
