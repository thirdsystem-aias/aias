"""config_v0_87.py -- every fixed number of v0.87 (own a buying situation). Nothing here opens an answer."""
from pathlib import Path

STUDY = Path(__file__).resolve().parents[1]
ROOT = STUDY.parents[1]
PREREG, DATA, ANCHOR = STUDY / "prereg", STUDY / "data", STUDY / "anchor"
PREREG_TAG = "v0.87-prereg-r1"

CATEGORIES = {"v0.19": "high-end headphones", "v0.20": "skincare", "v0.21": "cosmetics", "v0.22": "cars", "v0.23": "premium spirits",
              "INS": "car insurance", "HOT": "hotels", "GRO": "grocery", "QSR": "fast food", "APR": "clothing and department stores",
              "PHA": "pharmacies", "CVF": "convenience and fuel", "FAS": "luxury fashion"}
SITUATIONS = {c: 28 if c.startswith("v0") else 14 for c in CATEGORIES}
MODELS, RUNS = 3, 3
CUT = 0.50            # a brand holds a situation: named 50 points more often there than in its other situations, in two AIs
BAR = 0.10            # points over the closest rival of its type, in the third AI
LEVEL = 0.95
MIN_MATES = 2         # a brand needs two others of its type
MIN_PICKS = 3         # finds a category needs
MIN_CATEGORIES = 8
SMALL_TYPE = 4        # printed beside: types of 3 or 4 brands apart from larger ones
SEED, SHUFFLES = 870001, 200

# The answers and their coding come from the locked scripts of v1.37, unchanged, at the commit of its lock.
C137 = "5d786627a0bdf6f397d2ae0197fe6091b72cc767"
