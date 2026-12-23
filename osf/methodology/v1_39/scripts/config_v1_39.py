#!/usr/bin/env python3
"""config_v1_39.py -- does a brand's jump at a change of models come back on matched settings? Pins, bars, seeds, paths."""
import os
from pathlib import Path

os.environ["PYTHONDONTWRITEBYTECODE"] = "1"         # v0.68's coder may start Python again
ROOT = Path(os.environ.get("AIAS_ROOT", str(Path(__file__).resolve().parents[4])))
STUDY = ROOT / "osf" / "methodology" / "v1_39"
PREREG, DATA, ANCHOR = STUDY / "prereg", STUDY / "data", STUDY / "anchor"
PREREG_TAG = "v1.39-prereg-r1"

CATEGORY = {"v19": "headphones", "v20": "skincare", "v21": "cosmetics", "v22": "cars", "v23": "premium spirits"}
N_LIVE, N_REGISTRY = 97, 112                       # named at least once in the archive by the six models below; all registry brands
WRONG_HIT = {("v22", "Mercury")}                   # its one archived mention is about the Mercury astronauts, so it was never named
SEATS = ["anthropic", "openai", "google"]
OLD, STAND_IN = ["claude-opus-4-5", "gpt-4o", "gemini-2.5-flash-lite"], "gpt-4o-mini"       # v0.68's older generation and its stand-in
NEW = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon"]                               # v0.68's newest generation
NEW_PAST = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-argon"]                           # the newest generation in the archive

# The archive: two bridges. (tag, folder or file, SHA-256 where it is one file)
OLD_ROUNDS = {"november": ("v0.41-acquisition-locked", "osf/v41/data"), "december": ("v0.48-L5-acquisition-locked", "osf/v48/data")}
NEW_ROUNDS = {"november": ("v0.42-acquisition-locked", "osf/v42/data/t4_raw.jsonl", "f3109091f51af7899098d83a1d7b2080a26a06824caa5f6fc0486f3d6196d4bf"),
              "december": ("v0.45-scored", "osf/v45/data/t5_raw.jsonl", "457ba68b4918670b2dee9a508c2e83bf5b2dad18477dd638aa0a1037b682a3eb")}
V136 = ("fc1ea08e", "osf/methodology/v1_36/data/rates_v1_36.csv")
# Gemini 4 Carbon was asked 24 of the 30 questions, three runs each, on November 28, 2026 (v0.46): read only for the look ahead of section 2
CARBON = ("1cee685a", "osf/v46/data/v46_raw.jsonl", "89aecde2b5babde0e593b6068bd8b59a0ab09b98b6218af904ecacacec726ecf")
# The fresh test
V68_LOCK, V68_LOCK_COMMIT = "v0.68-prereg-r1", "ecd1e39c"
V68_ACQ, V68_BRANCH = "v0.68-acquisition-locked", "v0.68"
V68_RAW, V68_CODED = "osf/v68/data/v68_raw.jsonl", "osf/v68/data/v68_coded.csv"
QUESTIONS, RUNS = 6, 12
MIN_ANSWERED, MIN_BRANDS = 0.90, 60

BAR, LOW, HOLD = 0.50, 0.30, 0.30                  # H_Jump_Travels
STRICT = ("with a curve in the older rate taken out", "size")      # these two checks need 0.50, the others 0.30
GAIN, NO_GAIN = 0.20, 0.10                         # H_Own_Jump_Helps
DRAWS, SEED_JUMP, SEED_GAIN = 10000, 296201, 296202
# Every brand named in v0.68's section 8, Entry 0 or Entry 3 (25 of 112), by registry name
TIED = {"v19": ["Denon"], "v20": ["Eucerin", "Lanc\u00f4me", "SkinCeuticals", "La Roche-Posay", "CeraVe"], "v21": ["Maybelline", "L'Or\u00e9al Paris", "NYX Professional Makeup", "Giorgio Armani Beauty"],
        "v22": ["BMW", "Bentley", "Cadillac", "Chevrolet", "Ford", "Hyundai", "Lucid", "Mercedes-Benz", "Polestar", "Porsche", "Rivian", "Tesla", "Toyota", "Volkswagen"], "v23": ["Jack Daniel's"]}
