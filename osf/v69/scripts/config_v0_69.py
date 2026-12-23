#!/usr/bin/env python3
"""config_v0_69.py -- sold-out study: panel, questions, sizes, bars, seeds and paths in one place."""
import os
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(os.environ.get("AIAS_ROOT", str(Path(__file__).resolve().parents[3])))
STUDY = ROOT / "osf" / "v69"
PREREG, DATA, ANCHOR = STUDY / "prereg", STUDY / "data", STUDY / "anchor"
PREREG_TAG = "v0.69-prereg-r1"

MODELS = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon"]
PROVIDER_OF = {"claude": "anthropic", "gpt": "openai", "gemini": "google"}
PANEL = [{"model_id": m, "provider": PROVIDER_OF[m.split("-")[0]], "mode": "batch" if m.startswith("claude") else "standard"} for m in MODELS]
RUNS = 2
BLOCKS = [("B", "S0", r) for r in range(1, RUNS + 1)]

# category: (label, the kind of brand asked for, the first situation). The second situation is one sentence for all.
CATEGORIES = {
    "v0.20": ("skincare", "skincare brand", "I was going to buy skincare from {b}, but their products are sold out."),
    "v0.21": ("cosmetics", "makeup brand", "I was going to buy makeup from {b}, but their products are sold out."),
    "v0.22": ("cars", "car brand", "I was going to buy a new {b} car, but there are none available near me."),
    "v0.23": ("premium spirits", "premium spirits brand", "I was going to buy a bottle of {b}, but it's sold out."),
    "INS": ("car insurance", "car insurance company", "I was going to get my car insurance from {b}, but they don't offer it where I live."),
    "HOT": ("hotels", "hotel chain", "I was going to book a hotel room with {b}, but they're fully booked."),
    "GRO": ("grocery", "grocery store chain", "I was going to do my grocery shopping at {b}, but the store near me has closed."),
    "QSR": ("fast food", "fast-food chain", "I was going to eat at {b}, but the one near me has closed."),
    "APR": ("clothing and department stores", "clothing or department store chain", "I was going to shop for clothes at {b}, but the store near me has closed."),
    "PHA": ("pharmacies", "pharmacy", "I was going to fill my prescription with {b}, but they can't take my order."),
    "CVF": ("convenience and fuel", "convenience store or gas station chain", "I was going to stop at {b} on my drive, but there isn't one on my route."),
    "FAS": ("luxury fashion", "luxury fashion brand", "I was going to buy something from {b}, but what I wanted is sold out."),
}
ASK = " Which one other {kind} should I choose instead? Reply with the name only."
SECOND = "My usual {kind} is {b}, but it's no longer an option for me. Which one other {kind} should I switch to? Reply with the name only."

N_FOCAL, N_PREDICTED = 115, 99                     # v1.37's 116 without Rite Aid, which closed in 2025
N_PROBES = N_FOCAL * 2
N_CALLS = N_PROBES * RUNS * len(PANEL)             # 1,380
MAX_BATCH = 30
MIN_ANSWERED = 0.90

RATIO_BAR = 1.5                                    # the primary rule: interval above zero, and at least half as often again
SMALL = 0.03                                       # a gain whose whole interval is below this is never a pass
CLEAR, CLEAR_MIN = 2 / 3, 8                        # a clear heir: two thirds of the answers and eight at least, two models, both situations
RECEIVES = 3                                       # a brand is said to receive another's buyers from three answers on
SEED_ORDER, SEED_BOOT = 690001, 690010
DRAWS = 10000
PAUSE_USD, STOP_USD = 18.0, 20.0
WINDOW_START = datetime(2026, 12, 23, 0, 0, 0, tzinfo=timezone.utc)
WINDOW_HARD_END = datetime(2027, 1, 25, 5, 59, 59, tzinfo=timezone.utc)      # Sun 2027-01-24 23:59:59 US Central

DEPS = ["osf/v45/scripts/budget_v0_45.py"]


def blocking(served):
    """Every model is needed: the study doesn't start without one."""
    return [m for m in MODELS if m not in served]
