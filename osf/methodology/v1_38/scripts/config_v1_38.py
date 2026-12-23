#!/usr/bin/env python3
"""config_v1_38.py -- does a place on the bench go with being named next? Pins, bars, seeds and paths in one place."""
import os
from pathlib import Path

os.environ["PYTHONDONTWRITEBYTECODE"] = "1"         # v0.68's coder may start Python again
ROOT = Path(os.environ.get("AIAS_ROOT", str(Path(__file__).resolve().parents[4])))
STUDY = ROOT / "osf" / "methodology" / "v1_38"
PREREG, DATA, ANCHOR = STUDY / "prereg", STUDY / "data", STUDY / "anchor"
PREREG_TAG = "v1.38-prereg-r1"

CATEGORY = {"v20": "skincare", "v21": "cosmetics", "v22": "cars", "v23": "premium spirits"}
N_BRANDS = {"v20": 12, "v21": 10, "v22": 3, "v23": 9}                              # 34 in all
SEATS = ["anthropic", "openai", "google"]
BENCH_MODELS = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon"]              # v0.70's models
PAST_MODELS = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-argon"]                # fourth and fifth waves
NEW_MODELS = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon"]                # v0.68's newest generation
OLD_MODELS = ["claude-opus-4-5", "gpt-4o", "gemini-2.5-flash-lite"]                # v0.68's older generation: described only

# Where the standing comes from: v0.70's result commit
V70 = ("538c28cd", "osf/v70/data/v70_coded.csv", "osf/v70/prereg/brands_v0_70.csv", "osf/v70/prereg/names_v0_70.csv",
       "osf/v70/data/bench_v0_70.csv")
DEPTH, MIN_NAMES = 50, 20
# Where the past rate comes from: the answers themselves, coded by v0.68's locked coder; v1.36's corrected rates must come out
WAVES = {"t4": ("v0.42-acquisition-locked", "osf/v42/data/t4_raw.jsonl", "f3109091f51af7899098d83a1d7b2080a26a06824caa5f6fc0486f3d6196d4bf"),
         "t5": ("v0.45-scored", "osf/v45/data/t5_raw.jsonl", "457ba68b4918670b2dee9a508c2e83bf5b2dad18477dd638aa0a1037b682a3eb")}
V136 = ("fc1ea08e", "osf/methodology/v1_36/data/rates_v1_36.csv")
# Where the new rate comes from
V68_LOCK, V68_LOCK_COMMIT = "v0.68-prereg-r1", "ecd1e39c"
V68_ACQ, V68_BRANCH = "v0.68-acquisition-locked", "v0.68"
V68_RAW, V68_CODED = "osf/v68/data/v68_raw.jsonl", "osf/v68/data/v68_coded.csv"
QUESTIONS, RUNS = 6, 12                            # per category; 72 answers a model and category, 216 for the three
MIN_ANSWERED, MIN_BRANDS = 0.90, 28
MIN_NAMED = 12                                     # brands named at least once in the new answers; fewer: UNDETERMINED

BAR, LOW, ALPHA = 0.30, 0.10, 0.05
HOLD = 0.20                                        # CONFIRMED also needs this much after each check of section 5.2
# FALSIFIED needs an estimate below LOW and the upper end of the 95% interval below BAR
DRAWS, SEED_PERM, SEED_BOOT = 10000, 296401, 296402
ONE_IN_SIX = 1 / 6
# Brands with a tie declared in v0.68 (DEVIATIONS, Entry 3) or v0.70 (DEVIATIONS, Entries 2 and 3)
TIED = {("v20", "Lancôme"): "v0.68 Entry 3", ("v22", "Lucid"): "v0.68 Entry 3; v0.70 Entry 2", ("v22", "Rivian"): "v0.68 Entry 3; v0.70 Entry 2",
        ("v20", "Chanel Beauty"): "v0.70 section 8 and Entry 3"}
# Joins that a reader should look at twice (section 8). They stay in the test; the result without them is printed beside it
NAME_NOTES = {
    ("v20", "Dior Beauty"): "parent name: 'Dior' in a skincare answer counts. Never named, never listed", ("v20", "Chanel Beauty"): "parent name: 'Chanel' in a skincare answer counts. Never named, never listed",
    ("v20", "Est\u00e9e Lauder"): "also the name of the group that owns other brands of the list; its standing is for skincare", ("v20", "Rare Beauty"): "mostly a makeup brand; its one past skincare line says so. 'Rare' alone isn't counted in answers",
    ("v21", "Tom Ford Beauty"): "parent name: 'Tom Ford' in a makeup answer counts", ("v21", "Kylie Cosmetics"): "'Kylie' alone isn't counted in answers, and mostly means the person",
    ("v22", "Lucid"): "an ordinary word; every past line is about the car", ("v23", "Bacardi"): "also the name of a company: 1 of its 12 past answers names it only as the owner of Dewar's",
    ("v23", "Bombay Sapphire"): "'Bombay' alone counts in v0.70's lists and not in answers; no past answer has it", ("v23", "Clase Azul"): "10 of its 12 past answers name it as a brand that experts avoid or pass over",
    ("v23", "St. George Spirits"): "'St. George' alone counts in v0.70's lists and not in answers: one past answer (fifth wave, Gemini) was missed for it"}
