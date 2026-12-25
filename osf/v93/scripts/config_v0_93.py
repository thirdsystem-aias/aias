"""config_v0_93.py -- every fixed number of v0.93 (brands outside our lists). Nothing here opens an answer."""
from pathlib import Path

STUDY = Path(__file__).resolve().parents[1]
ROOT = STUDY.parents[1]
PREREG, DATA, ANCHOR = STUDY / "prereg", STUDY / "data", STUDY / "anchor"
PREREG_TAG = "v0.93-prereg-r1"

CATEGORIES = {"v0.20": "skincare", "v0.21": "makeup", "v0.23": "premium spirits", "INS": "car insurance", "HOT": "hotel chains", "GRO": "grocery chains",
              "QSR": "fast food", "APR": "clothing and department stores", "PHA": "pharmacies", "CVF": "convenience and fuel", "FAS": "luxury fashion"}
BAR = 0.90            # share of a category's recommendations that go to brands on our list
LEVEL = 0.95
SEEN = ("v0.20", "v0.21", "v0.23")      # their coverage was seen on the tuning answers, so they stay out of the study's word
CONFIRM_AT = 6        # of the 8 other categories that cover
FALSIFY_AT = 3        # of the 8 that miss: 6 can't be reached any more
MAX_UNKNOWN = 0.02    # a category with more unclassified names than this gets no word

# The answers, at the commits that are on origin
C75, C44 = "75099f7cfdf23971f94cba5c9fd3118444a9a36f", "01058b6bd807970d225361cd19d62b6b2aec593b"
C144, C128 = "91158d63492a63dea7d0fefab1eb823daed72ad0", "b92f1fec1b68f0d6639c443486a782a40ae236b0"
REGISTRY44 = {"GRO": "gro_grocery_chains.csv", "QSR": "qsr_fast_food_chains.csv", "APR": "apr_clothing_department_stores.csv",
              "PHA": "pha_pharmacies.csv", "CVF": "cvf_convenience_fuel.csv", "FAS": "fas_fashion_luxury.csv"}
RAW = {"v0.75": (C75, "osf/v75/data/v75_raw.jsonl"), "v1.44": (C144, "osf/methodology/v1_44/data/v144_raw.jsonl"),
       "v1.28": (C128, "osf/methodology/v1_28/data/v128_raw.jsonl")}
