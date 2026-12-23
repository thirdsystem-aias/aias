#!/usr/bin/env python3
"""config_v1_42.py -- the reading check: paths, seeds and bars in one place."""
import os
from pathlib import Path

ROOT = Path(os.environ.get("AIAS_ROOT", str(Path(__file__).resolve().parents[4])))          # the repository
STUDY = Path(__file__).resolve().parents[1]
PREREG, TOOL, DATA, ANCHOR = STUDY / "prereg", STUDY / "tool", STUDY / "data", STUDY / "anchor"
PREREG_TAG = "v1.42-prereg-r1"
OFFLINE, LINKED = TOOL / "answer_check_v1_42.html", TOOL / "answer_check_page_v1_42.html"
KEY_HASH = PREREG / "KEY_SHA256.txt"
KEY = Path(os.environ.get("AIAS_V142_KEY", str(DATA / "key_v1_42.json")))          # private until the reading is over, then in data/

SEED_DRAW, SEED_BOOT, SEED_SECOND, SEED_POWER = 142001, 142010, 142020, 142030
DRAWS = 10000
BAR, CEILING = 0.05, 0.10                 # shares: at most 5%, and an interval that ends by 10%
KAPPA_MET, KAPPA_LOW = 0.90, 0.80
STEADY = 0.10                             # share of the reader's own marks that may change on the repeats
CONTROLS, CONTROLS_ONE = 12, 4             # second look: questions on which both sides agreed
MIN_SHARE, MIN_STUDY, MIN_REPEATS = 0.90, 0.80, 7
