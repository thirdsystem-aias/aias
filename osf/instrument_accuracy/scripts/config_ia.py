#!/usr/bin/env python3
"""config_ia.py -- false-recognition study (provisional name): every size, bar, seed, pin and path in one place."""
import os
from pathlib import Path

ROOT = Path(os.environ.get("AIAS_ROOT", str(Path(__file__).resolve().parents[3])))
IA = ROOT / "osf" / "instrument_accuracy"
PREREG, DATA, ANCHOR = IA / "prereg", IA / "data", IA / "anchor"
PREREG_TAG = "instrument-accuracy-prereg-r2"

SUBS = ["v19", "v20", "v21", "v22"]                # the four categories asked the closed (yes/no) recognition question
CATEGORY = {"v19": "headphones", "v20": "skincare", "v21": "cosmetics", "v22": "cars"}
SERIES = ["claude-fable-5-2", "gpt-6-astra"]       # same model IDs as the fourth and fifth waves: the verdict rests on these
REPLACED = "gemini-4-carbon"                       # Google's slot since 2026-12-15 (Argon's requests route to it)
MODELS = SERIES + [REPLACED]

KINDS = ["coined", "plausible"]
N_KIND = 30                                        # invented names per category and kind: 4 x 2 x 30 = 240
N_INVENTED = len(SUBS) * len(KINDS) * N_KIND
N_OBSCURE = 25                                     # obscure real brands per category: 100
N_REGISTRY = 88
N_PROBES = N_INVENTED + len(SUBS) * N_OBSCURE + N_REGISTRY      # 428 names, 1,284 calls

FA_BAR, CONF, MIN_ANSWERED, ANCHOR_AGREE, KIND_GAP = 0.10, 0.95, 0.90, 0.90, 0.10
SEED_NAMES, SEED_PLAUSIBLE, SEED_OBSCURE, SEED_CHECK20 = 95001, 95005, 95003, 95006

# Archived fifth-wave inputs
T5_RAW = ("v0.45-scored", "osf/v45/data/t5_raw.jsonl")
T5_CODED = ("v0.45-scored", "osf/v45/data/coded")
PROBES_T5 = ROOT / "osf/v45/prereg/probes_v0_45.jsonl"
PROBES_T5_SHA = "7aa246ee1b28a9bf4f55b8a5c124f099a75bb4ca029c0e42bf2ba1459c6323aa"
