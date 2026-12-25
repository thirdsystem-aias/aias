#!/usr/bin/env python3
"""config_v0_85.py -- does a brand's line work on AI: arms, bars, limits and paths in one place."""
import os
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(os.environ.get("AIAS_ROOT", str(Path(__file__).resolve().parents[3])))
STUDY = ROOT / "osf" / "v85"
PREREG, DATA, ANCHOR, DESIGN = STUDY / "prereg", STUDY / "data", STUDY / "anchor", STUDY / "design"
PRIVATE = STUDY / "private"      # the published list of slogans with people's scores: another firm's table, so it stays on this computer
SCORES = PRIVATE / "slogans_people_2026-11-17.csv"
SCORES_SHA256 = "59b62086abf01477ae2931298b52a61b02dbecdf152574112cbff947cc368b39"
SCORES_URL = "https://datawrapper.dwcdn.net/JIZYN/2/dataset.csv"
PREREG_TAG = "v0.85-prereg-r1"

MODELS = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon"]
PROVIDER_OF = {"claude": "anthropic", "gpt": "openai", "gemini": "google"}
PANEL = [{"model_id": m, "provider": PROVIDER_OF[m.split("-")[0]], "mode": "batch" if m.startswith("claude") else "standard"} for m in MODELS]

# ---- arms
ARMS = {"M": "a buyer asks for the idea of a line, in other words", "N": "the same question with no idea in it", "F": "the line itself, or another asset, with the brand taken out",
        "K": "a line made up for this study"}
PHASE_OF = {"M": "1", "N": "1", "F": "2", "K": "2"}
BLOCKS = [("1", "S0", 1), ("2", "S0", 1)]
MAX_BATCH = 20

# ---- rules (shares, 0 to 1)
MIN_LIFT = 0.10           # the lift has to be ten points for a yes; a whole interval under ten points is a no
KNOWN, NEARLY_ALL = 0.90, 0.80      # a line is known if 90% of the answers name its owner; "nearly every line" means 80% of the lines
SMALL_LINK = 0.30         # a whole interval of a rank correlation under this is called little or no link
LEVEL = 0.95
MIN_ANSWERED, MIN_CLEAR = 0.90, 0.80      # of a model's calls answered; of a model's answers in M and N that give a brand

SEED_ORDER = 850001       # the order of the questions; no label uses a random draw
PAUSE_USD, STOP_USD = 30.0, 40.0
WINDOW_START = datetime(2026, 12, 25, 6, 0, 0, tzinfo=timezone.utc)
WINDOW_HARD_END = datetime(2027, 2, 1, 5, 59, 59, tzinfo=timezone.utc)
DEPS = ["osf/v45/scripts/budget_v0_45.py"]
N_PROBES, N_CALLS = 568, 1704      # checked by the tests against the questions


def blocking(served):
    return [m for m in MODELS if m not in served]
