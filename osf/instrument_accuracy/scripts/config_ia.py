#!/usr/bin/env python3
"""config_ia.py -- instrument-accuracy study (provisional name): every size, bar, seed, pin and path in one place."""
import os
from pathlib import Path

ROOT = Path(os.environ.get("AIAS_ROOT", str(Path(__file__).resolve().parents[3])))
IA = ROOT / "osf" / "instrument_accuracy"
PREREG, DATA, ANCHOR = IA / "prereg", IA / "data", IA / "anchor"
PREREG_TAG = "instrument-accuracy-prereg-r1"

SUBS = ["v19", "v20", "v21", "v22", "v23"]
CATEGORY = {"v19": "headphones", "v20": "skincare", "v21": "cosmetics", "v22": "cars", "v23": "premium spirits"}
YN_SUBS = ["v19", "v20", "v21", "v22"]             # closed (yes/no) recognition question
SERIES = ["claude-fable-5-2", "gpt-6-astra"]       # same model IDs as the fourth and fifth waves: verdicts rest on these
REPLACED = "gemini-4-carbon"                       # Google's slot since 2026-12-15 (Argon's requests route to it)
MODELS = SERIES + [REPLACED]
JUDGE = "claude-sonnet-5-5"

# Part A sizes (names)
N_INVENTED = {"v19": 30, "v20": 30, "v21": 30, "v22": 30, "v23": 72}
N_OBSCURE = 12                                     # per category; the arm is dropped whole if it cannot be sourced
OVERSAMPLE = 2                                     # candidates written per name needed
# Part A bars
FA_BAR = 0.10
CONF = 0.95
MIN_ANSWERED = 0.90
ANCHOR_AGREE = 0.90
# Part B sizes and bars
WAVES = ["t4", "t5"]
PER_STRATUM = 2                                    # answers per wave x category x model x search condition (60 strata)
ACC_BAR = 0.95
DEFF_FLOOR = 1.5
KAPPA_FLAG = 0.80
JUDGE_SAMPLE_PER_MODEL = {"invented": 15, "real": 15}
JUDGE_BAR = 0.85
# Seeds
SEED_NAMES, SEED_ORDER, SEED_OBSCURE, SEED_POWER = 95001, 95002, 95003, 95004
# Part B samples are seeded from the lock commit (sample_ia.lock_seed), so they cannot be drawn before the lock.

# Archived inputs of Part B: (git ref, path, SHA-256 of the bytes)
RAW_PINS = {
    "t4": ("v0.42-acquisition-locked", "osf/v42/data/t4_raw.jsonl",
           "f3109091f51af7899098d83a1d7b2080a26a06824caa5f6fc0486f3d6196d4bf"),
    "t5": ("v0.45-scored", "osf/v45/data/t5_raw.jsonl",
           "457ba68b4918670b2dee9a508c2e83bf5b2dad18477dd638aa0a1037b682a3eb"),
}
CODED = {   # (git ref, folder) of the machine codes under test
    ("t4", "corrected"): ("v0.45-scored", "osf/v45/sensitivity/t4_SQ/coded"),
    ("t5", "corrected"): ("v0.45-scored", "osf/v45/sensitivity/out/coded_t5"),
    ("t4", "original"): ("c84f6fa", "osf/v42/data/coded"),
    ("t5", "original"): ("v0.45-scored", "osf/v45/data/coded"),
}
PROBES_T5 = ROOT / "osf/v45/prereg/probes_v0_45.jsonl"
PROBES_T5_SHA = "7aa246ee1b28a9bf4f55b8a5c124f099a75bb4ca029c0e42bf2ba1459c6323aa"
