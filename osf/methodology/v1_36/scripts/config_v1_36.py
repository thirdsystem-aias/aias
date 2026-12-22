#!/usr/bin/env python3
"""config_v1_36.py -- matching check, v1.36: pins, rules and paths in one place."""
import os
from pathlib import Path

ROOT = Path(os.environ.get("AIAS_ROOT", str(Path(__file__).resolve().parents[4])))
STUDY = ROOT / "osf" / "methodology" / "v1_36"
PREREG, DATA, ANCHOR = STUDY / "prereg", STUDY / "data", STUDY / "anchor"
PREREG_TAG = "v1.36-prereg-r2"
SUBS = ["v19", "v20", "v21", "v22", "v23"]
CATEGORY = {"v19": "headphones", "v20": "skincare", "v21": "cosmetics", "v22": "cars", "v23": "premium spirits"}
MODELS = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-argon"]
WAVES = ["t4", "t5"]
RAW = {"t4": ("v0.42-acquisition-locked", "osf/v42/data/t4_raw.jsonl", "f3109091f51af7899098d83a1d7b2080a26a06824caa5f6fc0486f3d6196d4bf"),
       "t5": ("v0.45-scored", "osf/v45/data/t5_raw.jsonl", "457ba68b4918670b2dee9a508c2e83bf5b2dad18477dd638aa0a1037b682a3eb")}
CODED = {("t4", "corrected"): ("v0.45-scored", "osf/v45/sensitivity/t4_SQ/coded"), ("t5", "corrected"): ("v0.45-scored", "osf/v45/sensitivity/out/coded_t5"),
         ("t4", "original"): ("c84f6fa", "osf/v42/data/coded"), ("t5", "original"): ("v0.45-scored", "osf/v45/data/coded")}
BRAND_TABLE = ("v0.45-scored", "osf/v45/sensitivity/t4_SQ/v42_brand_table_SQ.csv")   # t3 counts per older model, corrected
T3 = ("v0.45-scored", "osf/v41/data")
PROBES = ROOT / "osf/v45/prereg/probes_v0_45.jsonl"
MISS_BAR = 0.05        # share of brand mentions missed, overall and in every category (section 2.3)
MOVE_FLAG = 0.05       # a brand is named in the results if its inclusion rate moves by this much
FLOOR = 1 / 6
OFF_MARKET = {"Pontiac", "Oldsmobile", "Plymouth", "Mercury", "Saturn", "Fisker"}      # the measurement paper's 106 brands on the market leave these out

# Files of earlier studies that this study runs or reads; locked with it
DEPS = ("osf/v19/acquire_v0_19.py osf/v19/panel_registry_v0_19.csv osf/v42/scripts/code_t4_v0_42.py osf/v45/scripts/code_t5_v0_45.py "
        "osf/v45/scripts/budget_v0_45.py osf/v45/prereg/probes_v0_45.jsonl prereg/v0_20_registry.json prereg/v0_21_registry.json "
        "prereg/v0_22_automotive_content.py prereg/v0_31_cpc_baseline_content.py prereg/v0_33_provider_asymmetry_content.py "
        "scripts/run_acquisition_v20.py scripts/run_acquisition_v21.py scripts/run_acquisition_v22.py scripts/score_v0_23.py "
        "scripts/score_v0_31.py scripts/score_v20.py scripts/score_v21.py scripts/score_v22.py scripts/score_v33.py").split()
RHO_BAR = 0.70         # the waves' registered bar for the rank correlation
