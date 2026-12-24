#!/usr/bin/env python3
"""config_v1_44.py -- the bridge on other questions: panel, categories, sizes, bars, seeds, sources and paths in one place."""
import os
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(os.environ.get("AIAS_ROOT", str(Path(__file__).resolve().parents[4])))
STUDY = ROOT / "osf" / "methodology" / "v1_44"
PREREG, DATA, ANCHOR = STUDY / "prereg", STUDY / "data", STUDY / "anchor"
PREREG_TAG = "v1.44-prereg-r1"

# Seats: one model a provider in each generation, as in v0.68. GPT-4o mini is asked too and takes the seat if GPT-4o fails.
OLD_SEATS = [["claude-opus-4-5"], ["gpt-4o", "gpt-4o-mini"], ["gemini-2.5-flash-lite"]]
NEW_SEATS = [["claude-fable-5-2"], ["gpt-6-astra"], ["gemini-4-carbon"]]
VENDORS = ("Anthropic", "OpenAI", "Google")
OLD, NEW = [m for s in OLD_SEATS for m in s], [m for s in NEW_SEATS for m in s]
PROVIDER_OF = {"claude": "anthropic", "gpt": "openai", "gemini": "google"}
PANEL = [{"model_id": m, "provider": PROVIDER_OF[m.split("-")[0]], "mode": "batch" if m.startswith("claude") else "standard"} for m in OLD + NEW]

CATEGORY = {"v0.20": "skincare", "v0.21": "makeup", "v0.23": "premium spirits", "HOT": "hotels", "INS": "car insurance"}
TESTED = ("v0.20", "v0.21", "v0.23")               # both generations asked, on one day; v0.68 has their jumps on the six questions in use
KEPT = ("HOT", "INS")                              # older models only, kept for later: no test here
V68_SUB = {"v20": "v0.20", "v21": "v0.21", "v23": "v0.23"}
N_BANK, N_SIX = 24, 6                              # questions a category: cut by rule from v0.75's 36; and the six in use, asked again on the same day
RUNS_24 = {"old": 3, "new": 1}                     # repeats of the 24 in the tested categories
RUNS_SIX = {"old": 3, "new": 2}                    # repeats of the six on the day (December's had twelve on each side)
RUNS_KEPT = 1                                      # hotels and car insurance, older models only
# Order. Block 1: everybody, once. Block 2: the older models again. Block 3: hotels and car insurance. After these three every test can be scored. Block 4: the newest
# models' second repeat of the six. Block 5: the older models' third repeat. So a stop for money cuts repeats, and never empties a seat.
BLOCKS = [("B", "S0", 1), ("B", "S0", 2), ("K", "S0", 1), ("B", "S0", 3), ("B", "S0", 4)]
WHICH = {("old", "bank"): (1, 2, 4), ("old", "six"): (1, 2, 4), ("new", "bank"): (1,), ("new", "six"): (1, 3)}      # the run numbers, by generation and kind of question


def asked(model, probe, run):
    """Which calls exist. `probe` is a line of the question file."""
    side = "old" if model in OLD else "new"
    if probe["substrate"] in KEPT:
        return side == "old" and run <= RUNS_KEPT
    return run in WHICH[(side, probe["frame_id"])]


N_PROBES = len(CATEGORY) * N_BANK + len(TESTED) * N_SIX                                              # 138
N_CALLS = (len(OLD) * (len(TESTED) * (N_BANK * RUNS_24["old"] + N_SIX * RUNS_SIX["old"]) + len(KEPT) * N_BANK * RUNS_KEPT)
           + len(NEW) * len(TESTED) * (N_BANK * RUNS_24["new"] + N_SIX * RUNS_SIX["new"]))           # 1,272 + 324 = 1,596
MAX_BATCH = 24

MIN_ANSWERED = 0.90                                # of a model's calls on the 24 in the tested categories (the older models' first two runs), else its seat is empty
SEAT_RUNS = {"old": 2, "new": 1}
MIN_QUESTIONS = 20                                 # a category needs 20 of its 24 questions answered at least once in all six seats
MIN_BRANDS = 40
Z = 1.959964
TRAVELS, LOST = 0.50, 0.30                         # H_Same_Jump: v1.39's bars for the same statistic
HOLD = 0.50                                        # what every check of H_Same_Jump has to reach. v1.39 asked 0.30 of some; made-up worlds showed that this lets one vendor or one category through
SAME, OTHER = 0.70, 0.50                           # H_Bridge_24: the program's bars for the reliability of a set of questions (v0.75, H_Six)
SAME_DAY = 0.70                                    # FALSIFIED of H_Same_Jump also needs December's and January's jumps on the six to agree this well
MIN_SIX = 5                                        # and at least five of the six answered in every seat, in each category
GAIN, NO_GAIN = 0.20, 0.10                         # H_Old_Bridge_Helps, v1.39's bars
SIZES = (6, 12, 24)
SEED_CUT, SEED_ORDER = 1440001, 1440002            # which 24 questions, and the order in which they are asked. No verdict uses a seed

PAUSE_USD, STOP_USD = 20.0, 24.0
WINDOW_START = datetime(2026, 12, 28, 6, 0, 0, tzinfo=timezone.utc)
WINDOW_HARD_END = datetime(2027, 1, 11, 5, 59, 59, tzinfo=timezone.utc)      # Sun 2027-01-10 23:59:59 US Central; a batch sent then ends by January 12
WINDOW_HOURS = 24                                  # everything is sent within a day of the first request

# Sources, read with git at fixed tags. v0.75's answers are never read here.
V75 = "v0.75-prereg-r1"
V75_FILES = {"probes": "osf/v75/prereg/probes_v0_75.jsonl", "brands": "osf/v75/prereg/brands_v0_75.csv", "names": "osf/v75/prereg/names_v0_75.csv"}
V68_RAW = ("v0.68-acquisition-locked", "osf/v68/data/v68_raw.jsonl")
V68_PROBES = ("v0.68-prereg-r1", "osf/v68/prereg/probes_v0_68.jsonl")
V68_CODED = ("7c775196ac87415cebdd471a5e07d98268ac19ff", "osf/v68/data/v68_coded.csv")
DEPS = []

AGENCY = {"Eucerin", "Cetaphil", "L'Oréal Paris", "Jack Daniel's", "Choice Hotels", "IHG", "Nationwide"}      # agency work, past or present (v0.75 section 8; Cetaphil and L'Oréal Paris: DEVIATIONS, Entries 1b and 1d)
SUPPLY = {"IHG", "Hilton", "Marriott"}
PAST = {"Lancôme", "SkinCeuticals", "La Roche-Posay", "CeraVe", "Maybelline", "L'Oréal Paris", "NYX Professional Makeup", "Giorgio Armani Beauty"}   # v0.68 DEVIATIONS Entry 3

# What stands behind each mark of the three tested categories, with its year: printed in the table beside the brand
_JOINT = "owner L'Oréal: joint company with Hotel Shilla, 2022 to January 2025"
TIE_NOTE = {**dict.fromkeys(PAST, _JOINT), "Eucerin": "agency work, search marketing, from 2024", "Cetaphil": "agency work, global digital, named November 2020; end not found",
            "Jack Daniel's": "agency work, UK digital, from 2022, later replaced", "L'Oréal Paris": "agency work, one hair color line in India, April 2013; and " + _JOINT}


def seat(options, good):
    """The first model of the seat that is in `good`, or None."""
    return next((m for m in options if m in good), None)


def blocking(served):
    """Seats that nobody can take: the study doesn't start with one."""
    return [" or ".join(s) for s in OLD_SEATS + NEW_SEATS if seat(s, served) is None]
