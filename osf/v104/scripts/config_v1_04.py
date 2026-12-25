"""config_v1_04.py -- every fixed number of v1.04 (who is named instead of you). Nothing here opens an answer."""
from pathlib import Path

STUDY = Path(__file__).resolve().parents[1]
ROOT = STUDY.parents[1]
PREREG, DATA, ANCHOR = STUDY / "prereg", STUDY / "data", STUDY / "anchor"
PREREG_TAG = "v1.04-prereg-r1"

AIS = ("claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon")
SETS = ("grid", "claude", "openai", "google")      # who wrote v0.80's questions
LENGTH = 3            # names on each of the two lists
FROM = 0.10           # a brand is looked at if at least this share of the answers of the finding half names it
LEFT_OUT = 12         # and if at least so many answers leave it out, in each half
BAR = 0.0             # points between the name on the brand's own list and the one on the leaderboard, in the other half
LITTLE = 0.05         # a yes under this many points has to be written as "by little"
LEVEL = 0.95
MIN_CASES = 3         # brands with two different lists that a category needs, over its six splits
MIN_CATEGORIES = 8
MIN_USABLE80 = 14     # v0.80 has no result with fewer usable categories, and then this study has none
MIN_QUESTIONS = 10    # of 12 that all three AIs answered, in each of the four sets

# v0.80's codes, on origin. The commit is named when the scorer is started, and saved with the result
BRANCH80, CODED80, JOINS80 = "origin/v0.80", "osf/v80/data/v80_coded.csv", "osf/v80/data/joins_v0_80.csv"
VERDICT80, RAW80 = "osf/v80/data/v80_verdicts.json", "osf/v80/data/v80_raw.jsonl"
