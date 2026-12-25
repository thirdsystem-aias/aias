"""config_v1_45.py -- every fixed number of v1.45 (several writers or one). Nothing here opens an answer."""
from pathlib import Path

STUDY = Path(__file__).resolve().parents[1]
ROOT = STUDY.parents[2]
PREREG, DATA, ANCHOR = STUDY / "prereg", STUDY / "data", STUDY / "anchor"
PREREG_TAG = "v1.45-prereg-r1"

# Tuning: v0.75's published files at the commit of its result
TUNE_COMMIT = "75099f7c"
TUNE_FILES = ["osf/v75/data/v75_coded.csv", "osf/v75/prereg/other_questions_v0_75.csv", "osf/v75/prereg/brands_v0_75.csv", "osf/v75/prereg/probes_v0_75.jsonl"]
TUNE_CATEGORIES = {"v0.20": "skincare", "v0.21": "makeup", "v0.23": "premium spirits", "HOT": "hotels", "INS": "car insurance"}

# Test: v0.80's published coding, once its own result is public
TEST_REF = "origin/v0.80"
TEST_TAG = "v0.80-acquisition-locked"
RAW = "osf/v80/data/v80_raw.jsonl"       # read for the time of the first call only
CODED, JOINS, RESULT = "osf/v80/data/v80_coded.csv", "osf/v80/data/joins_v0_80.csv", "osf/v80/data/v80_verdicts.json"
MODELS = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon"]
CATEGORIES = ["skincare", "makeup", "shampoo", "toothpaste", "mattresses", "cookware", "luggage", "running",
              "jeans", "jackets", "coffee", "dogfood", "hotels", "airlines", "insurance", "chocolate"]
SETS = ["grid", "claude", "openai", "google"]
PER_SET = 12
MIN_PER_SET = 8                      # questions that all three models answered; fewer in any set and the category is out
MIN_ANSWERED = 0.90                  # of each model's 48 answers in a category, v0.80's own rule
FLOOR = 0.10                         # brands named in 10% of the answers or more (mean of the four sets)
MIN_BRANDS = 4
MIN_CATEGORIES = 14
LEVEL = 0.95
NUMBERS = ("H_Writers", "same number of questions", "half the questions")      # only the first has a verdict

# v0.75's published figures, used for the printed margin only
KAPPA, STYLE = 0.559, 0.149
