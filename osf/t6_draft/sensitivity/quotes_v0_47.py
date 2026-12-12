#!/usr/bin/env python3
"""
quotes_v0_47.py -- AIAS v0.47 (t6), DEVIATIONS Entry 2 carried: sensitivity S-Q, "typographic quotes normalised".
Not part of the locked pipeline: the locked coding (code_t6_v0_47.py -> v0.42's coder) and the locked scorer
(score_v0_47.py) decide every verdict; this file adds a second, separately reported run and changes no locked file.

Definition (as t5's, osf/v45/sensitivity/quotes_v0_45.py, whose primitives are imported unchanged):
  1. In the answer text of every call of the three waves (t4, t5, t6), U+2019 and U+2018 become U+0027. Nothing else changes.
  2. v0.42's coder (blob checked against the pin) codes the mapped text as the primary run does. v0.23 Phase A labels
     come from the judge and are NOT re-requested: S-Q copies the primary run's v0.23 Phase A rows. No model call.
  3. score_v0_47.score(), unchanged, scores the S-Q tables of the three waves with the primary run's settings. The t4 and
     t5 S-Q tables are produced here from the locked raw files (t4: v0.42, t5: v0.45); t5's S-Q tables are those of
     v0.45's Entry 2 run if given with --t5-sq-dir.
  4. Reporting: beside every primary verdict, the S-Q verdict and whether the label is the same (comparison_SQ.json);
     a test whose label differs is "coding-sensitive". S-Q never replaces a primary verdict.

Usage (after score_v0_47.py --run has written osf/v47/v47_verdicts.json, with the same inputs):
  python3 osf/v47/sensitivity/quotes_v0_47.py --t4-dir D4 --t5-dir D5 --t6-dir D6 --j1 F --availability F
        [--t4-brand-table F] [--t5-unit-table F] [--t5-verdicts F] [--v122-grounding F --v122-commit SHA] [--component ...]
Writes osf/v47/sensitivity/out/ (refuses before the primary run or when out/ exists). No model API is called.
"""
import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "osf/v45/sensitivity"))
sys.path.insert(0, str(ROOT / "osf/v45/scripts"))
import quotes_v0_45 as Q      # noqa: E402  (primitives: normalise, code_sq, roundtrip, cell_diffs, compare)


def _scripts():
    for p in (ROOT / "osf/v47/scripts", ROOT / "osf/t6_draft/scripts"):
        if (p / "score_v0_47.py").exists():
            sys.path.insert(0, str(p))
            return
    raise Q.Refused("score_v0_47.py not found")


PRIMARY = ROOT / "osf/v47/v47_verdicts.json"
OUT = ROOT / "osf/v47/sensitivity/out"
T4_PROBES = ROOT / "osf/v42/prereg/probes_v0_42.jsonl"


def run_sq_t6(t4, t5, t6, probes, cfg, extras, coded_dir):
    """t4, t5, t6 = (raw, A, B) primary. Returns (out, rows, diffs by wave)."""
    _scripts()
    import score_v0_47 as SC
    C = Q.C
    diffs, waves = {}, []
    for name, (raw, A, B) in (("t4", t4), ("t5", t5), ("t6", t6)):
        calls = C.dedupe_calls(raw)
        As, Bs = Q.roundtrip(*Q.code_sq(calls, probes, A), Path(coded_dir) / name)
        d = Q.cell_diffs(A, B, As, Bs)
        d["answers_with_U2019_or_U2018"] = Q.curly_counts(calls)
        diffs[name] = d
        waves.append((raw, As, Bs))
    out, rows = SC.score(waves[0], waves[2], cfg, t5=waves[1], extras=extras)
    return out, rows, diffs


def main(argv=None):
    ap = argparse.ArgumentParser(description="AIAS v0.47 sensitivity S-Q (quotes normalised)")
    for k in ("t4-dir", "t5-dir", "t6-dir", "j1", "availability", "t4-brand-table", "t5-unit-table", "t5-verdicts",
              "v122-grounding", "v122-commit"):
        ap.add_argument("--" + k, default=None)
    ap.add_argument("--component", action="append", default=[])
    a = ap.parse_args(argv)
    try:
        _scripts()
        import score_v0_47 as SC
        S, V, C = SC.S, SC.V, Q.C
        if not PRIMARY.exists():
            raise Q.Refused(f"primary run first: {PRIMARY} does not exist")
        if OUT.exists():
            raise Q.Refused(f"{OUT} exists; S-Q is run once")
        if not (a.t4_dir and a.t5_dir and a.t6_dir and a.j1 and a.availability):
            ap.error("--t4-dir, --t5-dir, --t6-dir, --j1 and --availability are required")
        j1 = json.load(open(a.j1, encoding="utf-8"))
        extras = {"t4_brand_table": a.t4_brand_table, "t5_unit_table": a.t5_unit_table,
                  "availability": json.load(open(a.availability, encoding="utf-8")),
                  "v23_t4_successor": j1.get("t4_codes") if j1.get("verdict", {}).get("pass") else None,
                  "grounding_carried": a.v122_grounding, "grounding_commit": a.v122_commit,
                  "components": {n: tuple(r.split(",")) for n, r in (s.split("=", 1) for s in a.component)}}
        if a.t5_verdicts:
            extras["carried45"] = json.load(open(a.t5_verdicts, encoding="utf-8"))["verdicts"]["H_Stab_Presence"]
        waves = [V.load_dir(d, f) for d, f in ((a.t4_dir, "t4_raw.jsonl"), (a.t5_dir, "t5_raw.jsonl"), (a.t6_dir, "t6_raw.jsonl"))]
        OUT.mkdir(parents=True)
        out, rows, diffs = run_sq_t6(*waves, C.load_probe_map(SC.AQ.PROBES_PATH), S.Cfg(), extras, OUT / "coded")
        S.write_outputs(out, rows, OUT / "v47_verdicts_SQ.json", OUT / "v47_unit_table_SQ.csv")
        (OUT / "flips_SQ.json").write_text(json.dumps(diffs, indent=1, ensure_ascii=False), encoding="utf-8")
        cmp_ = Q.compare(json.load(open(PRIMARY, encoding="utf-8")), json.load(open(OUT / "v47_verdicts_SQ.json", encoding="utf-8")))
        (OUT / "comparison_SQ.json").write_text(json.dumps(cmp_, indent=1, ensure_ascii=False), encoding="utf-8")
        print(f"S-Q -> {OUT}: cells differ {({k: v['n_cells_differ'] for k, v in diffs.items()})}; "
              f"all verdicts same: {cmp_['all_verdicts_same']}")
        return 0
    except Q.Refused as e:
        print(f"[v47 S-Q] REFUSED: {e}", file=sys.stderr)
        return 3


if __name__ == "__main__":
    sys.exit(main())
