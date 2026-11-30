#!/usr/bin/env python3
"""
rehearse_t5.py -- SYNTHETIC REHEARSAL, NOT RESULTS. The t5 (v0.45) day-of chain from "data locked" to scored outputs,
on invented answers in the locked schemas. No model is called and nothing under osf/v45/data is read or written.

For one CASE it:
  1. writes a SYNTHETIC t4 wave and a SYNTHETIC t5 wave (raw lines in t4's raw schema, 876 calls each) with the
     locked tests' own generator (osf/v45/scripts/tests/make_synthetic_t5.py -> v0.42's make_synthetic_t4.build),
     with a case-specific change at t5 (drift, a model lost, search-on runs cut by a budget stop);
  2. codes the t5 raw file with the locked coder (code_t5_v0_45.code_t5: v0.42's coder, blob-pinned) and a STUBBED
     successor judge (a fake Anthropic client that answers "R2"; the test suite's FakeInner pattern);
  3. scores with the locked scorer, unchanged (score_v0_45.score, the same function --run calls), with the extras
     --run passes: a SYNTHETIC J1 record (pass, t4 v0.23 codes), a SYNTHETIC v1.14 Stage 2 file (carried Ranking) and,
     where the case says so, SYNTHETIC Grounding scores at both waves with a gate state;
  4. runs the pre-specified sensitivity S-Q (DEVIATIONS Entry 2) with its own functions (quotes_v0_45.run_sq and
     compare), after the primary scoring, as the --t5 mode does on the day.

Outputs: OUT/{t4,t5}/ (raw + coded), OUT/_score/v45_verdicts.json + v45_unit_table.csv, OUT/sq/ (S-Q verdicts,
flips, comparison), OUT/extras/ (synthetic J1, Stage 2, Grounding), OUT/CASE.json. Every output dir carries
SYNTHETIC_README.txt.

  python3 rehearsal/scripts/rehearse_t5.py CASE OUT [--draws N]       CASE in A, B, C, D, E (see CASES)
"""
import argparse
import csv
import json
import os
import sys
import time
from pathlib import Path
from types import SimpleNamespace as NS

ROOT = Path(__file__).resolve().parents[2]
V45 = ROOT / "osf/v45/scripts"
sys.path.insert(0, str(V45))
sys.path.insert(0, str(V45 / "tests"))
sys.path.insert(0, str(ROOT / "osf/v45/sensitivity"))
sys.path.insert(0, str(ROOT / "osf/v42/scripts/tests"))
import code_t5_v0_45 as K          # noqa: E402
import score_v0_45 as SC           # noqa: E402
import make_synthetic_t5 as M5     # noqa: E402
import make_synthetic_t4 as M4     # noqa: E402
import quotes_v0_45 as Q           # noqa: E402
import numpy as np                 # noqa: E402

C, S = K.C, SC.S
BANNER = "SYNTHETIC REHEARSAL, NOT RESULTS: invented answers in the locked t5 schema; no model was called."

CASES = {
    "A": "stable: t5 = t4's base with fresh run noise (sd 0.8); Grounding leg active (gate MARGINAL); curly quotes in "
         "some t5 answers (S-Q has something to change)",
    "B": "drift: t5 base = 45% t4 base + 55% a within-substrate shuffle of it, per model; Grounding gate FAIL "
         "(descriptive only)",
    "C": "model lost: every gpt-6-astra call at t5 fails (retired or redirected); reduced panel",
    "D": "budget stop: search-on runs 2-3 at t5 not sent (projection pause, no approval)",
    "E": "noisy runs: run-to-run noise sd 2.6 at both waves (Drift test cannot judge)",
    "F": "strong drift: t5 base = 10% t4 base + 90% a within-substrate shuffle of it, per model",
    "G": "mild drift: t5 base = 80% t4 base + 20% a within-substrate shuffle of it, per model; curly quotes in "
         "every t5 answer that has an apostrophe",
    "H": "two models lost: every gpt-6-astra and gemini-4-argon call at t5 fails",
}


class FakeInner:
    """Stub for anthropic.Anthropic(): every judge request gets a thinking block and the text 'R2'."""

    def __init__(self):
        self.messages, self.n = self, 0

    def create(self, **kw):
        self.n += 1
        return NS(content=[NS(type="thinking", thinking="..."), NS(type="text", text="R2")],
                  usage=NS(input_tokens=900, output_tokens=3), stop_reason="end_turn")


def readme(d):
    d = Path(d)
    d.mkdir(parents=True, exist_ok=True)
    (d / "SYNTHETIC_README.txt").write_text(BANNER + "\n", encoding="utf-8")


def write_raw(raw, path):
    with open(path, "w", encoding="utf-8") as f:
        for r in raw:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def drifted(base, seed, keep=0.45):
    out = {}
    for m, km in base.items():
        sh = M4.shuffled(km, seed + M4.MODELS.index(m))
        out[m] = {k: int(round(keep * v + (1 - keep) * sh[k])) for k, v in km.items()}
    return out


def curly(raw, every=2):
    """Write some straight apostrophes in t5 answers as U+2019 (as real answers do); returns lines changed."""
    n = 0
    for i, r in enumerate(raw):
        if r.get("phase") == "B" and "'" in (r.get("text") or "") and i % every == 0:
            r["text"] = r["text"].replace("'", "’")
            n += 1
    return n


def build_case(case, out, draws):
    t_start = time.time()
    out = Path(out)
    for d in ("t4", "t5", "_score", "sq", "extras"):
        readme(out / d)
    readme(out)
    t3 = S.load_t3_table()
    base = M5.base_maps(t3)
    sd = 2.6 if case == "E" else 0.8
    base5 = {"B": lambda: drifted(base, 450), "F": lambda: drifted(base, 450, keep=0.10),
             "G": lambda: drifted(base, 450, keep=0.80)}.get(case, lambda: base)()
    k4 = lambda m, c, r: M5.noisy(base[m], m, c, r, 4, sd)
    k5 = lambda m, c, r: M5.noisy(base5[m], m, c, r, 5, sd)
    fail5 = {"C": lambda s: s["model"] == "gpt-6-astra",
             "H": lambda s: s["model"] in ("gpt-6-astra", "gemini-4-argon")}.get(case)
    drop5 = (lambda s: s["condition"] == "S1" and s["run"] in (2, 3)) if case == "D" else None
    # t4 (generator tables are the stand-in for v0.42's locked coded tables)
    raw4, A4, B4 = M4.build(k4, None, t0="2026-11-11T03:00:00+00:00")
    for r in raw4:
        r["finished_utc"] = "2026-11-11T09:50:00+00:00"
    write_raw(raw4, out / "t4/t4_raw.jsonl")
    C.write_tables(A4, B4, out / "t4/coded")
    # t5 raw, then coded by the locked coder with the stubbed successor judge
    raw5, _, _ = M4.build(k5, None, fail=fail5, drop=drop5, t0="2026-12-03T06:05:00+00:00")
    for r in raw5:
        r["finished_utc"] = "2026-12-03T13:00:00+00:00"
    n_curly = curly(raw5, every=1 if case == "G" else 2) if case in ("A", "G") else 0
    write_raw(raw5, out / "t5/t5_raw.jsonl")
    ok, blob = K.coder_blob_ok()
    if not ok:
        raise SystemExit(f"coder blob {blob} != pin")
    fake = FakeInner()
    A5, B5 = K.code_t5(C.dedupe_calls(raw5), "claude-sonnet-5-5", fake)
    C.write_tables(A5, B5, out / "t5/coded")
    A5, B5 = C.read_tables(out / "t5/coded")
    A4, B4 = C.read_tables(out / "t4/coded")
    # extras (all SYNTHETIC)
    t4_codes = {r["call_id"]: "R2" for r in A4 if r["substrate"] == "v0.23"}
    j1 = {"SYNTHETIC": BANNER, "runs": [], "judge": "claude-sonnet-5-5",
          "verdict": {"binary_share_all": 1.0, "n_all": 216, "pass": True,
                      "rule": "binary agreement >= 0.95 over all AND >= 0.9 on t4, no R_ERR"}, "t4_codes": t4_codes}
    (out / "extras/SYNTHETIC_j1.json").write_text(json.dumps(j1, indent=1), encoding="utf-8")
    h3 = {"C": ("PARTIAL", 0.41, 72), "B": ("FALSIFIED", 0.22, 112)}.get(case, ("CONFIRMED", 0.66, 112))
    st2 = {"SYNTHETIC": BANNER, "verdicts": {"H3_Retest_Reliability": {
        "verdict": h3[0], "rho": h3[1], "n": h3[2], "p_perm": 0.0001 if h3[1] > 0.3 else 0.03, "p_shuffle": 0.0002}}}
    (out / "extras/SYNTHETIC_v114_stage2.json").write_text(json.dumps(st2, indent=1), encoding="utf-8")
    comps = {}
    if case in ("A", "B"):
        rng = np.random.default_rng(450 + ord(case))
        brands = SC.brands_list()
        g4 = {k: float(rng.uniform(10, 90)) for k in brands}
        g5 = {k: (g4[k] + float(rng.normal(0, 12 if case == "A" else 40))) for k in brands}
        for w, g in (("t4", g4), ("t5", g5)):
            with open(out / f"extras/SYNTHETIC_grounding_{w}.csv", "w", newline="", encoding="utf-8") as f:
                wr = csv.writer(f)
                wr.writerow(["substrate", "brand", "value"])
                for (s, b), v in g.items():
                    wr.writerow([s, b, "NOT RATED" if rng.random() < 0.2 else f"{v:.4f}"])
        comps["Grounding"] = (str(out / "extras/SYNTHETIC_grounding_t4.csv"),
                              str(out / "extras/SYNTHETIC_grounding_t5.csv"), "MARGINAL" if case == "A" else "FAIL")
    extras = {"t4_brand_table": None, "j1": j1, "ranking_stage2": str(out / "extras/SYNTHETIC_v114_stage2.json"),
              "components": comps, "v23_t4_successor": t4_codes}
    cfg = S.Cfg(draws, draws) if draws else S.Cfg()
    t_score = time.time()
    res, rows = SC.score((raw4, A4, B4), (raw5, A5, B5), cfg, extras, enforce=True)
    res["SYNTHETIC"] = BANNER
    res["synthetic"] = True
    res["rehearsal_case"] = {"case": case, "description": CASES[case], "draws": cfg.n_perm,
                             "judge_stub_requests": fake.n, "curly_lines_t5": n_curly}
    SC.write_outputs(res, rows, out / "_score")
    t_sq = time.time()
    # S-Q (DEVIATIONS Entry 2), after the primary run, with the same inputs
    probes4 = C.load_probe_map(Q.T4_PROBES)
    A4s, B4s = Q.roundtrip(*Q.code_sq(C.dedupe_calls(raw4), probes4, A4), out / "sq/coded_t4")
    sq_out, sq_rows, d5 = Q.run_sq((raw4, A4, B4), (A4s, B4s), raw5, A5, B5, C.load_probe_map(K.PROBES_PATH), cfg,
                                   extras, out / "sq/coded_t5")
    S.write_outputs(sq_out, sq_rows, out / "sq/v45_verdicts_SQ.json", out / "sq/v45_unit_table_SQ.csv")
    (out / "sq/flips_t5_SQ.json").write_text(json.dumps(d5, indent=1, ensure_ascii=False), encoding="utf-8")
    cmp_ = Q.compare(json.load(open(out / "_score/v45_verdicts.json", encoding="utf-8")),
                     json.load(open(out / "sq/v45_verdicts_SQ.json", encoding="utf-8")))
    (out / "sq/comparison_SQ.json").write_text(json.dumps(cmp_, indent=1, ensure_ascii=False), encoding="utf-8")
    t_end = time.time()
    summary = {"case": case, "description": CASES[case], "SYNTHETIC": BANNER,
               "verdicts": {k: v.get("verdict") for k, v in res["verdicts"].items()},
               "parts": {k: v.get("verdict", v.get("verdict_from")) for k, v in res["parts"].items()},
               "sq_all_same": cmp_["all_verdicts_same"], "sq_t5_cells_differ": d5.get("n_cells_differ"),
               "seconds": {"generate_and_code": round(t_score - t_start, 1), "score": round(t_sq - t_score, 1),
                           "sq": round(t_end - t_sq, 1)}}
    (out / "CASE.json").write_text(json.dumps(summary, indent=1), encoding="utf-8")
    print(json.dumps(summary, indent=1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("case", choices=sorted(CASES))
    ap.add_argument("out")
    ap.add_argument("--draws", type=int, default=None)
    a = ap.parse_args()
    if Path(a.out).resolve().is_relative_to((ROOT / "osf").resolve()):
        raise SystemExit("rehearsal outputs never go under osf/")
    build_case(a.case, a.out, a.draws)


if __name__ == "__main__":
    os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
    main()
