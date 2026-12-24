#!/usr/bin/env python3
"""config_v0_81.py -- does DeepSeek name the same brands? The model, the limits, the dates and the paths. Everything about questions,
categories and names comes from v0.80, unchanged."""
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(os.environ.get("AIAS_ROOT", str(Path(__file__).resolve().parents[3])))
STUDY = ROOT / "osf" / "v81"
PREREG, DATA, ANCHOR = STUDY / "prereg", STUDY / "data", STUDY / "anchor"
PREREG_TAG = "v0.81-prereg-r1"
sys.path.insert(0, str(ROOT / "osf/v80/scripts"))
import config_v0_80 as K80      # noqa: E402

MODEL = "deepseek-flash"                              # the name in the request; it was DeepSeek-V4.1-Flash-1214 on December 24, 2026
SERVED = r"deepseek-(v4\.1-)?flash(-1214)?"           # accepted names in the answers, in small letters
BASE_URL, KEY_NAME = "https://api.deepseek.com", "DEEPSEEK_API_KEY"
MAX_TOKENS = 16384                                    # as v0.80. Nothing else is set: thinking stays at the vendor's default (on, "high")
RUNS = (1, 2)                                         # run 1 is the study; run 2 shows how steady DeepSeek is, and repeats the test
WORKERS = 16                                          # calls at the same time; the account limit is 2,500

US_MODELS, CATEGORIES, SETS, N_MAIN = K80.MODELS, K80.CATEGORIES, K80.SETS, K80.N_MAIN
AIS = US_MODELS + [MODEL]
PROBES = ROOT / "osf/v80/prereg/probes_v0_80.jsonl"
N_CALLS = K80.N_PROBES * len(RUNS)                    # 1,632
MIN_QUESTIONS = 43                                    # of 48, answered with at least one name by all four; fewer: the category doesn't count
MIN_CATEGORIES = 14                                   # fewer: UNDETERMINED
MUCH = 0.20                                           # "much more often" and "much less often", in the descriptive list

# v0.80, as locked and as collected
V80_LOCK, V80_DATA, V80_BRANCH = "v0.80-prereg-r1", "v0.80-acquisition-locked", "origin/v0.80"
V80_RAW, V80_JOINS = "osf/v80/data/v80_raw.jsonl", "osf/v80/data/joins_v0_80.csv"
FROM_V80 = {"osf/v80/prereg/probes_v0_80.jsonl": "5ef24f40dbeae28e59436ba2e3b4a9046d6311fd9fd46cc409f23168859a3947",
            "osf/v80/prereg/names_v0_80.csv": "7cd8590c554450916f1e5a8a1405ff285891c53993277095893560cd36f27d1f",
            "osf/v80/scripts/names_v0_80.py": "b595703da3b664a531f8f1d43f29b28f5debab12897024ebfb6822a63110661b",
            "osf/v80/scripts/score_v0_80.py": "8fae2788466377f7eeb98c144f9abe2989dc952f684259c0c11deec8639490b9",
            "osf/v80/scripts/acquire_v0_80.py": "72cefed16188fbf2c1b2c2d78f9cac722f8cad4336dd53c8f78b8709a139dd86",
            "osf/v80/scripts/config_v0_80.py": "e3fb21d83136d2be19c19b19962fe520e29052ee4dd36106b93d0b24f0460286"}

SEED_ORDER = 810011
PRICE = {"standard": (0.15, 0.60), "peak": (0.30, 1.20)}      # USD per 1M tokens (input not cached, output with thinking), read December 24, 2026
PAUSE_USD, STOP_USD = 5.0, 10.0
WINDOW_START = datetime(2026, 12, 27, 0, 0, 0, tzinfo=timezone.utc)                # Sat 2026-12-26 18:00 US Central
WINDOW_HARD_END = datetime(2027, 1, 1, 5, 59, 59, tzinfo=timezone.utc)             # Thu 2026-12-31 23:59:59 US Central

DEPS = [*FROM_V80, "osf/v80/scripts/groups_v0_80.py", "osf/v80/scripts/budget_v0_80.py", "osf/v80/scripts/lock_v0_80.py", "osf/v80/prereg/ties_v0_80.csv",
        "osf/v75/prereg/names_v0_75.csv", *K80.DEPS]


def peak(when):
    """Peak hours: 01:00-04:00 and 06:00-10:00 UTC, Monday to Friday. Chinese holidays, when nothing is peak, are ignored: the cost is never too low."""
    return when.weekday() < 5 and (1 <= when.hour < 4 or 6 <= when.hour < 10)
