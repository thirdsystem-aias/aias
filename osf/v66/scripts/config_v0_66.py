#!/usr/bin/env python3
"""config_v0_66.py -- false-recognition study: every size, bar, seed, pin and path in one place."""
import os
from pathlib import Path

ROOT = Path(os.environ.get("AIAS_ROOT", str(Path(__file__).resolve().parents[3])))
STUDY = ROOT / "osf" / "v66"
PREREG, DATA, ANCHOR = STUDY / "prereg", STUDY / "data", STUDY / "anchor"
PREREG_TAG = "v0.66-prereg-r3"

SUBS = ["v19", "v20", "v21", "v22"]                # the four categories asked the closed (yes/no) recognition question
CATEGORY = {"v19": "headphones", "v20": "skincare", "v21": "cosmetics", "v22": "cars"}
SERIES = ["claude-fable-5-2", "gpt-6-astra"]       # same model IDs as the fourth and fifth waves: the verdict rests on these
REPLACED = "gemini-4-carbon"                       # Google's slot since 2026-12-15 (Argon's requests route to it)
MODELS = SERIES + [REPLACED]

KINDS = ["coined", "plausible"]
NEED = {"coined": {"bare": 15, "cue": 20}, "plausible": {"surnames": 13, "place": 10, "words": 12}}   # names per category
N_KIND, N_CANDIDATES = 35, 60                      # invented names (4 x 2 x 35 = 280) and candidates, per category and kind
N_INVENTED = len(SUBS) * len(KINDS) * N_KIND
N_OBSCURE = 25                                     # obscure real brands per category: 100
N_REGISTRY = 88
N_PROBES = N_INVENTED + len(SUBS) * N_OBSCURE + N_REGISTRY      # 468 names, 1,404 calls

FA_BAR, CONF, MIN_ANSWERED, ANCHOR_AGREE, KIND_GAP = 0.10, 0.95, 0.90, 0.90, 0.10
SEED_NAMES, SEED_PLAUSIBLE, SEED_OBSCURE = 95001, 95005, 95003

# Archived fifth-wave inputs
T5_RAW = ("v0.45-scored", "osf/v45/data/t5_raw.jsonl")
T5_CODED = ("v0.45-scored", "osf/v45/data/coded")
PROBES_T5 = ROOT / "osf/v45/prereg/probes_v0_45.jsonl"
PROBES_T5_SHA = "7aa246ee1b28a9bf4f55b8a5c124f099a75bb4ca029c0e42bf2ba1459c6323aa"

# Files of earlier studies that this study runs or reads; locked with it
DEPS = ("osf/v19/acquire_v0_19.py osf/v19/panel_registry_v0_19.csv osf/v42/scripts/code_t4_v0_42.py osf/v45/scripts/code_t5_v0_45.py "
        "osf/v45/scripts/budget_v0_45.py osf/v45/prereg/probes_v0_45.jsonl prereg/v0_20_registry.json prereg/v0_21_registry.json "
        "prereg/v0_22_automotive_content.py prereg/v0_31_cpc_baseline_content.py prereg/v0_33_provider_asymmetry_content.py "
        "scripts/run_acquisition_v20.py scripts/run_acquisition_v21.py scripts/run_acquisition_v22.py scripts/score_v0_23.py "
        "scripts/score_v0_31.py scripts/score_v20.py scripts/score_v21.py scripts/score_v22.py scripts/score_v33.py").split()
