#!/usr/bin/env python3
"""
parity_t5_v1_34.py -- AIAS(TM) v1.34: RP1 (t5 half) and RP2 as a CODE CHECK. No model is called; no network.

The check reruns v1.22's own imported functions on the archived t4 and t5 data (the three-provider panel those studies used) and
compares the verdicts with the ones v1.22 published:
  RP2  v1.22's primary Stage 1 verdicts (HB1 to HB4, GB, HB44 to HB48b);
  RP1  v1.22's S-Cited sensitivity verdicts (HB1, HB2, HB4, with HB3 and GB), the per-unit cited-set instrument on t4 and t5.
It exists to confirm that this study's imported code behaves as v1.22's did. This study reports no statistic from Google's grounded
answers: the check output is a list of verdict labels, equal or not, written to a file in prereg/dry_run/ for the record, and
nothing computed here enters any v1.34 verdict, sensitivity or table (pre-registration sections 3.3 and 9.4).

The lock guard of v1.22 (its Stage 1 refuses before its own lock) is set by this script, since v1.22 locked and ran in 2026 and
this is a read of its archived inputs. Run: python3 parity_t5_v1_34.py --v42 DIR --v45 DIR [--out FILE] [--draws N].
"""
import argparse
import json
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
import config_v1_34 as CFG  # noqa: E402
import score_v1_34 as SC  # noqa: E402

S, A = SC.S, SC.A
PUBLISHED = "osf/methodology/v1_22/outputs/stage1/v122_stage1.json"


def run(v42, v45, draws=None, boot=None, with_primary=True):
    units, classes = A.load_brand_domains(), A.load_classes()
    pub = json.loads((SC.REPO / PUBLISHED).read_text(encoding="utf-8"))
    S._GUARD["passed"] = 1                                              # a read of archived inputs (see the module note)
    channels, _ = S.load_channels()
    flags = S.roster_flags(units)
    t4bt = Path(v42) / "v42_brand_table.csv"
    t5bt = SC.REPO / "osf/methodology/v1_22/data/t5_brand_table_v1_22.csv"
    w4 = S.load_wave_real("t4", str(Path(v42) / "data/t4_raw.jsonl"), str(Path(v42) / "data/coded"), str(t4bt), units, classes, channels)
    w5 = S.load_wave_real("t5", str(Path(v45) / "data/t5_raw.jsonl"), str(Path(v45) / "data/coded"), str(t5bt), units, classes, channels)
    inputs = {"t4": w4["inputs_sha256"], "t5": w5["inputs_sha256"]}
    equal_inputs = {w: {k: v for k, v in pub["inputs"][w].items() if k != "c5_raw"} == {k: v for k, v in inputs[w].items() if k != "c5_raw"}
                    for w in ("t4", "t5")}
    sdri, kg, site = S.read_sdri_cols(str(S.V113_SDRI), units)
    il = S.il_from_coded(w4["coded_b"], channels, units, S.N3, w4["excluded"])
    _, vdoc = S.paper_a_verdict()
    inp = {"units": units, "flags": flags, "il": il, "sdri": sdri, "sdri_kg": kg, "sdri_site": site, "sdri_t5": None,
           "waves": {"t4": w4, "t5": w5}, "paper_a_verdict": vdoc["gate"]["verdict"], "decision": S.read_decision(),
           "texts": {**w4["texts"], **w5["texts"]}, "named_s0": w4["named_s0"] | w5["named_s0"]}
    n_perm = draws or S.N_PERM
    out = {"inputs_equal_published": equal_inputs, "draws": n_perm}
    r = S.core(inp, n_perm, 0, {"cited": True}, hb2_full=False)
    got = r.get("verdicts")
    want = pub["sensitivities"]["S-Cited"]["verdicts"]
    out["RP1_t5_S_Cited"] = {"got": {h: got.get(h) for h in want}, "published": want,
                             "equal": all(got.get(h) == want[h] for h in want),
                             "HB1_HB2_HB4_equal": all(got.get(h) == want[h] for h in ("HB1", "HB2", "HB4"))}
    if with_primary:
        with tempfile.TemporaryDirectory() as d:
            rp = S.core(inp, n_perm, boot if boot is not None else S.N_BOOT, typology=True, gap_b=S.GAP_B, out_dir=Path(d))
        gotp, wantp = rp["verdicts"], pub["verdicts"]
        out["RP2_stage1"] = {"got": {h: gotp.get(h) for h in wantp}, "published": wantp,
                             "equal": all(gotp.get(h) == wantp[h] for h in wantp)}
    out["note"] = ("code check on archived three-provider t5 data; no Google statistic is reported by v1.34 "
                   "(pre-registration sections 3.3 and 9.4)")
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--v42", required=True)
    ap.add_argument("--v45", required=True)
    ap.add_argument("--out")
    ap.add_argument("--draws", type=int)
    a = ap.parse_args(argv)
    doc = run(a.v42, a.v45, a.draws)
    doc["score_v1_34_sha256"] = SC.sha256_file(SC.__file__)
    if a.out:
        SC.write_json(a.out, doc)
    print(json.dumps({k: (v if not isinstance(v, dict) else {x: y for x, y in v.items() if x in ("equal", "HB1_HB2_HB4_equal")})
                      for k, v in doc.items() if k.startswith(("RP", "inputs"))}, indent=1))
    ok = doc["RP1_t5_S_Cited"]["equal"] and doc.get("RP2_stage1", {}).get("equal", True)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
