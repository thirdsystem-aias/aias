"""config_v1_05.py -- every fixed number of v1.05 (does a special need open the door to other brands?). Nothing here opens an answer."""
from pathlib import Path

STUDY = Path(__file__).resolve().parents[1]
ROOT = STUDY.parents[1]
PREREG, DATA, ANCHOR = STUDY / "prereg", STUDY / "data", STUDY / "anchor"
PREREG_TAG = "v1.05-prereg-r1"
KINDS = PREREG / "kinds_v1_05.csv"       # question -> kind, fixed before any answer existed

AIS = ("claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon")
EVERYDAY, SPECIAL, MONEY, OTHER, UNCLEAR = "everyday", "special", "money", "other", "unclear"
PLACES = 5            # names an answer is asked for, and the length of the list of usual names
BAR = 1.0             # places of five that the usual names lose
HALF = 0.5            # share of the door that has to be left against the same writers' other questions, or a yes is blocked
LEVEL = 0.95
MIN_EVERYDAY = 6      # of 8 everyday questions that a category needs
MIN_SPECIAL = 6       # questions with a special need that it needs
MIN_PLAIN = 3         # money and other questions of the same two writers, for the check on the writer
MIN_CATEGORIES = 8
MIN_USABLE80 = 14     # v0.80 has no result with fewer usable categories, and then this study has none

# v0.80's codes, on origin. The commit is named when the scorer is started, and saved with the result
BRANCH80, CODED80, JOINS80 = "origin/v0.80", "osf/v80/data/v80_coded.csv", "osf/v80/data/joins_v0_80.csv"
VERDICT80, RAW80 = "osf/v80/data/v80_verdicts.json", "osf/v80/data/v80_raw.jsonl"
PROBES80, PROBES80_COMMIT = "osf/v80/prereg/probes_v0_80.jsonl", "v0.80-prereg-r1"
