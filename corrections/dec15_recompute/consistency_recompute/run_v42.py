"""v0.42 scorer (locked, r2 basis) under a variant. The t4 coded tables are the S-Q (apostrophe-corrected) tables
that the published r2 numbers use. The t3 table is the variant's own three-wave table (from run_core), so the
apostrophe switch reaches t3 as well. No model call; the raw file is read from a copy so the scorer's network
tag check is not triggered (synthetic mode path)."""
import sys, os, json, shutil
from pathlib import Path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C0
sys.path.insert(0, C0.ROOT + "/osf/v42/scripts")
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
T3 = Path(sys.argv[2])                    # variant three-wave table
CODED = Path(sys.argv[3])                 # S-Q coded folder
RAW = Path(C0.ROOT + "/osf/v42/data/t4_raw.jsonl")
d = out / "synth"; d.mkdir(exist_ok=True)
if not (d / "t4_raw.jsonl").exists():
    shutil.copy(RAW, d / "t4_raw.jsonl")
import score_v0_42 as M
M.load_t3_table.__defaults__ = (T3,)
cfg = M.Cfg()
raw = M.C.read_raw(d / "t4_raw.jsonl")
A, B = M.C.read_tables(CODED)
gates = {"passed": True, "enforce": False, "detail": "SKIPPED_SYNTHETIC"}
o, rows = M.score_t4(raw, A, B, M.load_t3_table(), cfg, gates)
M.write_outputs(o, rows, out / "v42_verdicts.json", out / "v42_brand_table.csv")
print("done", out)
