#!/usr/bin/env python3
"""config_v0_68.py -- same-day study: panel, sizes, bars, seeds, pins and paths in one place."""
import os
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(os.environ.get("AIAS_ROOT", str(Path(__file__).resolve().parents[3])))
STUDY = ROOT / "osf" / "v68"
PREREG, DATA, ANCHOR = STUDY / "prereg", STUDY / "data", STUDY / "anchor"
PREREG_TAG = "v0.68-prereg-r1"

SUBS = ["v19", "v20", "v21", "v22", "v23"]
CATEGORY = {"v19": "headphones", "v20": "skincare", "v21": "cosmetics", "v22": "cars", "v23": "premium spirits"}
# Seats: one model a provider in each generation. Where a second older model exists, it is asked too and takes the seat if
# the first isn't served or loses more than a tenth of its answers.
OLD_SEATS = [["claude-opus-4-5"], ["gpt-4o", "gpt-4o-mini"], ["gemini-2.5-flash-lite"]]
NEW_SEATS = [["claude-fable-5-2"], ["gpt-6-astra"], ["gemini-4-carbon"]]
PROVIDER_OF = {"claude": "anthropic", "gpt": "openai", "gemini": "google"}
PANEL = [{"model_id": m, "provider": PROVIDER_OF[m.split("-")[0]], "mode": "batch" if m.startswith("claude") else "standard"}
         for seat in OLD_SEATS + NEW_SEATS for m in seat]
RUNS = 12                                          # four rounds of three runs: 1 to 3, 4 to 6, 7 to 9, 10 to 12
MIN_ROUNDS = 2
BLOCKS = [("B", "S0", r) for r in range(1, RUNS + 1)]
N_PROBES = 30
N_CALLS = N_PROBES * RUNS * len(PANEL)             # 2,520
MAX_BATCH = 30
MIN_ANSWERED = 0.90
FLOOR = 6                                          # mentions a round needed for a score, as in the published measure

ZERO, SMALL = 0.0, 0.10                            # the primary rule
CARRY, LOST = 0.50, 0.30                           # the earlier studies' bars for order across models
MIN_BRANDS = 25                                    # fewer brands with a value in every round: UNDETERMINED
MIN_AGAIN = 0.40                                   # FALSIFIED needs the same models to agree with themselves this well
ITEM_SMALL = 0.15                                  # the bar of H_Model_Change_Item
INCL_BAR = 0.70                                    # the program's bar for the inclusion rate across waves
# Registry brands with an ownership or agency tie to the author's employer's group (v0.62 DEVIATIONS Entry 0, Part F; v1.37)
TIED = {("v19", "Denon"), ("v20", "Eucerin"), ("v22", "Chevrolet"), ("v22", "BMW"), ("v22", "Bentley"), ("v23", "S03")}
SEED_ORDER, SEED_BOOT, SEED_NULL = 680001, 680010, 680020
DRAWS, NULL_DRAWS, Q_DRAWS = 10000, 2000, 2000

PAUSE_USD, STOP_USD = 65.0, 90.0
WINDOW_START = datetime(2026, 12, 23, 0, 0, 0, tzinfo=timezone.utc)
WINDOW_HARD_END = datetime(2027, 1, 7, 5, 59, 59, tzinfo=timezone.utc)       # Wed 2027-01-06 23:59:59 US Central; a batch
# sent at that moment has up to 24 hours, so everything has ended before January 8

# Archived inputs
T5_RAW = ("v0.45-scored", "osf/v45/data/t5_raw.jsonl", "457ba68b4918670b2dee9a508c2e83bf5b2dad18477dd638aa0a1037b682a3eb")
T5_CODED = ("v0.45-scored", "osf/v45/sensitivity/out/coded_t5")
V136 = "v1.36-prereg-r2"                           # source of the name rules and forms
V136_RESULT = "fc1ea08e"                           # v1.36's result, on origin/v1.36
L5 = ("v0.48-L5-acquisition-locked", "osf/v48/data")
PROBES_T5 = ROOT / "osf/v45/prereg/probes_v0_45.jsonl"
PROBES_T5_SHA = "7aa246ee1b28a9bf4f55b8a5c124f099a75bb4ca029c0e42bf2ba1459c6323aa"

DEPS = ("osf/v19/acquire_v0_19.py osf/v19/panel_registry_v0_19.csv osf/v42/scripts/code_t4_v0_42.py osf/v45/scripts/code_t5_v0_45.py "
        "osf/v45/scripts/budget_v0_45.py osf/v45/prereg/probes_v0_45.jsonl prereg/v0_20_registry.json prereg/v0_21_registry.json "
        "prereg/v0_22_automotive_content.py prereg/v0_31_cpc_baseline_content.py prereg/v0_33_provider_asymmetry_content.py "
        "scripts/run_acquisition_v20.py scripts/run_acquisition_v21.py scripts/run_acquisition_v22.py scripts/score_v0_23.py "
        "scripts/score_v0_31.py scripts/score_v20.py scripts/score_v21.py scripts/score_v22.py scripts/score_v33.py").split()


def seat(options, good):
    """The first model of the seat that is in `good`, or None."""
    return next((m for m in options if m in good), None)


def blocking(served):
    """Seats that nobody can take: the study doesn't start with one."""
    return [" or ".join(s) for s in OLD_SEATS + NEW_SEATS if seat(s, served) is None]
