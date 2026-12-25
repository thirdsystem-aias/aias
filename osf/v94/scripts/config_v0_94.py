"""config_v0_94.py -- every fixed number of v0.94 (house favorites). Nothing here opens an answer."""
from pathlib import Path

STUDY = Path(__file__).resolve().parents[1]
ROOT = STUDY.parents[1]
PREREG, DATA, ANCHOR = STUDY / "prereg", STUDY / "data", STUDY / "anchor"
PREREG_TAG = "v0.94-prereg-r1"

AIS = ("claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon")
SETS = ("grid", "claude", "openai", "google")                               # who wrote v0.80's questions
OWN = {"claude-fable-5-2": ("grid", "claude"), "gpt-6-astra": ("openai",), "gemini-4-carbon": ("google",)}
FIND = 0.20           # a find: the AI names the brand 20 points more often than either of the two others, in half of the question sets
BAR = 0.10            # points of lead that have to be left in the other half
OWN_ORDER = 0.50      # a repeated lead may be called a favorite only if the AI places the brand higher in its own order than both others do in more than half of the finds
LEVEL = 0.95
MIN_FINDS = 3         # finds a category needs, over its six splits
MIN_CATEGORIES = 8
MIN_USABLE80 = 14     # v0.80 has no result with fewer usable categories, and then this study has none
MIN_QUESTIONS = 10    # of 12 that all three AIs answered, in each of the four sets

# v0.80's codes, on origin. The commit is named when the scorer is started, and saved with the result
BRANCH80, CODED80, JOINS80 = "origin/v0.80", "osf/v80/data/v80_coded.csv", "osf/v80/data/joins_v0_80.csv"
VERDICT80, RAW80 = "osf/v80/data/v80_verdicts.json", "osf/v80/data/v80_raw.jsonl"

# Named before v0.80 is collected: every listed brand that one AI named 15 points or more above both others in v0.75's 36 bank questions, three runs,
# in a category that v0.80 asks about as well
EXPECTED = [("skincare", "Cetaphil", "gpt-6-astra", 18), ("skincare", "Eucerin", "gpt-6-astra", 29), ("skincare", "La Roche-Posay", "claude-fable-5-2", 18),
            ("insurance", "Progressive", "gemini-4-carbon", 16), ("insurance", "Allstate", "gemini-4-carbon", 28), ("insurance", "Travelers", "gemini-4-carbon", 25),
            ("insurance", "Nationwide", "gemini-4-carbon", 28)]
