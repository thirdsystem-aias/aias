#!/usr/bin/env python3
"""v0.65 paper values: every number the paper prints, read from the scored files (never typed).

Forked in spirit from papers/v0_62/values_v0_62.py (branch v0.62-paper). Reads
  osf/v65/outputs/v65_verdicts.json   (score_v0_65.py --run, the single locked run; SHA-256 checked below)
  osf/v62/v62_verdicts.json           (v0.62's scored file, a run input of v0.65; SHA-256 in postlock/RUN_INPUTS_v0_65.sha256)
and writes papers/v0_65/v65_values.json: {key: {value, display, source}}. Display rules: correlations and rates
to 3 decimals with a true minus sign; permutation p at its floor (1/10,001) shown as "< 0.001", otherwise 4 decimals.

Run from the worktree root:  python3 papers/v0_65/values_v0_65.py
"""
import hashlib
import json
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
V65 = ROOT / "osf/v65/outputs/v65_verdicts.json"
V62 = ROOT / "osf/v62/v62_verdicts.json"
OUT = ROOT / "papers/v0_65/v65_values.json"
SHA_V65 = "a9b5b5004d22b4c8ee0e90b02929f434ebea269344c6eadf6dd1499cf771d06d"   # tag v0.65-scored
SHA_V62 = "c6bf66a31c7abf2d04863b426ba0a636f435835c4776719d27778cc348dcd916"   # postlock/RUN_INPUTS_v0_65.sha256
LANGS = ["es", "ko", "zh"]
P_FLOOR = 1 / 10001

V = {}


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def num(x, nd=3, sign=False):
    s = f"{x:+.{nd}f}" if sign else f"{x:.{nd}f}"
    if s.startswith("-"):
        s = "−" + s[1:]
    return s


def pdisp(p):
    return "< 0.001" if abs(p - P_FLOOR) < 1e-12 else num(p, 4)


def put(key, value, display, source):
    if key in V:
        sys.exit(f"duplicate key {key}")
    V[key] = {"value": value, "display": display, "source": source}


def put_h1(pref, rec, src):
    put(f"{pref}.n", rec["n"], str(rec["n"]), f"{src}.n")
    put(f"{pref}.rho", rec["rho_c"], num(rec["rho_c"]), f"{src}.rho_c")
    put(f"{pref}.rho_u", rec["rho_uncentred"], num(rec["rho_uncentred"]), f"{src}.rho_uncentred")
    put(f"{pref}.p", rec["p_perm_one_sided"], pdisp(rec["p_perm_one_sided"]), f"{src}.p_perm_one_sided")
    lo, hi = rec["ci95_rho_c"]
    put(f"{pref}.ci", [lo, hi], f"{num(lo)}–{num(hi)}", f"{src}.ci95_rho_c")
    put(f"{pref}.verdict", rec["verdict"], rec["verdict"], f"{src}.verdict")
    for c, r in rec["per_category_rho_c"].items():
        put(f"{pref}.cat.{c}", r, num(r), f"{src}.per_category_rho_c.{c}")


def put_h2(pref, rec, src):
    put(f"{pref}.n", rec["n"], str(rec["n"]), f"{src}.n")
    put(f"{pref}.rho", rec["rho_partial"], num(rec["rho_partial"]), f"{src}.rho_partial")
    put(f"{pref}.p_lo", rec["p_lower"], pdisp(rec["p_lower"]), f"{src}.p_lower")
    put(f"{pref}.p_up", rec["p_upper"], pdisp(rec["p_upper"]), f"{src}.p_upper")
    put(f"{pref}.verdict", rec["verdict"], rec["verdict"] + (f" ({rec['label']})" if rec["label"] else ""), f"{src}.verdict")
    a = rec["reported_alongside_rho_c_IL_EN_vs_delta_pi"]
    put(f"{pref}.along", a, num(a), f"{src}.reported_alongside_rho_c_IL_EN_vs_delta_pi")


def put_h3(pref, rec, src):
    put(f"{pref}.n", rec["n"], str(rec["n"]), f"{src}.n")
    put(f"{pref}.d", rec["delta_IL"], num(rec["delta_IL"], sign=True), f"{src}.delta_IL")
    lo, hi = rec["ci95"]
    put(f"{pref}.ci", [lo, hi], f"{num(lo, sign=True)} to {num(hi, sign=True)}", f"{src}.ci95")
    put(f"{pref}.verdict", rec["verdict"], rec["verdict"], f"{src}.verdict")
    put(f"{pref}.dir", rec["direction"], rec["direction"] or "none recorded", f"{src}.direction")
    for ch in ("cat", "cult"):
        for side, k in (("en", "mean_rate_en"), ("l", "mean_rate_l")):
            x = rec["channel_rates"][ch][k]
            put(f"{pref}.rate.{ch}.{side}", x, num(x), f"{src}.channel_rates.{ch}.{k}")
        dx = rec["channel_rates"][ch]["mean_rate_l"] - rec["channel_rates"][ch]["mean_rate_en"]
        put(f"{pref}.rate.{ch}.diff", dx, num(dx, sign=True), f"{src}.channel_rates.{ch} (L minus EN)")


def main():
    for p, want in ((V65, SHA_V65), (V62, SHA_V62)):
        if sha(p) != want:
            sys.exit(f"ERROR: {p} SHA-256 differs from the recorded value")
    d = json.loads(V65.read_text(encoding="utf-8"))
    g = json.loads(V62.read_text(encoding="utf-8"))
    put("n_trio", d["n_trio_units"], str(d["n_trio_units"]), "v65.n_trio_units")
    put("joint", d["joint_reading"], d["joint_reading"], "v65.joint_reading")
    put("en_drop", d["en_dropped_models"], "none" if not d["en_dropped_models"] else ", ".join(d["en_dropped_models"]),
        "v65.en_dropped_models")
    eps = d["tests"]["H3_IL_Shift_es"]["sesoi"]
    assert Fraction(eps).limit_denominator(100) == Fraction(2, 27)
    put("eps", eps, num(eps), "v65.tests.H3_IL_Shift_es.sesoi (= 2/27)")
    put("t1hash", d["t1_il_hash"], d["t1_il_hash"][:8], "v65.t1_il_hash")
    for L in LANGS:
        t = d["tests"]
        put_h1(f"H1.{L}", t[f"H1_IL_Order_{L}"], f"v65.tests.H1_IL_Order_{L}")
        put_h2(f"H2.{L}", t[f"H2_IL_Moderates_Language_{L}"], f"v65.tests.H2_IL_Moderates_Language_{L}")
        put_h3(f"H3.{L}", t[f"H3_IL_Shift_{L}"], f"v65.tests.H3_IL_Shift_{L}")
        s = d["sensitivities"][L]
        src = f"v65.sensitivities.{L}"
        put_h1(f"COI.{L}.H1", s["S-COI"]["H1"], f"{src}.S-COI.H1")
        put_h2(f"COI.{L}.H2", s["S-COI"]["H2"], f"{src}.S-COI.H2")
        put_h3(f"COI.{L}.H3", s["S-COI"]["H3"], f"{src}.S-COI.H3")
        put(f"COI.{L}.units", s["S-COI"]["n_units"], str(s["S-COI"]["n_units"]), f"{src}.S-COI.n_units")
        put(f"COI.{L}.differs", s["S-COI"]["H1_differs_from_primary"],
            "yes" if s["S-COI"]["H1_differs_from_primary"] else "no", f"{src}.S-COI.H1_differs_from_primary")
        put_h1(f"DRIFT.{L}.H1", s["S-Drift"]["H1"], f"{src}.S-Drift.H1")
        put_h3(f"DRIFT.{L}.H3", s["S-Drift"]["H3"], f"{src}.S-Drift.H3")
        fk = s["S-Drift"]["frames_kept"]
        put(f"DRIFT.{L}.frames.n", len(fk), str(len(fk)), f"{src}.S-Drift.frames_kept (count)")
        put(f"DRIFT.{L}.frames", fk, ", ".join(fk), f"{src}.S-Drift.frames_kept")
        put(f"DRIFT.{L}.differs", s["S-Drift"]["H1_differs_from_primary"],
            "yes" if s["S-Drift"]["H1_differs_from_primary"] else "no", f"{src}.S-Drift.H1_differs_from_primary")
        put_h1(f"COUNT.{L}.H1", s["S-Count"]["H1"], f"{src}.S-Count.H1")
        for nm in ("S-Language", "S-Script", "S-Alias"):
            put(f"{nm}.{L}", s[nm]["status"], s[nm]["status"], f"{src}.{nm}.status")
        e = d["exploratory"][f"E1_{L}"]
        put(f"E1.{L}.n", e["n"], str(e["n"]), f"v65.exploratory.E1_{L}.n")
        put(f"E1.{L}.rho", e["rho_c"], num(e["rho_c"]), f"v65.exploratory.E1_{L}.rho_c")
        put(f"E1.{L}.p", e["p_perm_one_sided"], pdisp(e["p_perm_one_sided"]), f"v65.exploratory.E1_{L}.p_perm_one_sided")
        lo, hi = e["ci95_rho_c"]
        put(f"E1.{L}.ci", [lo, hi], f"{num(lo)}–{num(hi)}", f"v65.exploratory.E1_{L}.ci95_rho_c")
        for c, r in e["per_category_rho_c"].items():
            put(f"E1.{L}.cat.{c}", r, num(r), f"v65.exploratory.E1_{L}.per_category_rho_c.{c}")
        cnt = d["descriptives"]["D5_counts"][L]["counts"]
        for k, x in cnt.items():
            kk = k.replace(f"_{L}", "_l")
            put(f"D5.{L}.{kk}", x, str(x), f"v65.descriptives.D5_counts.{L}.counts.{k}")
        mc = d["descriptives"]["D5_counts"][L]["MC_Channel_answered_calls"]
        put(f"MC.{L}.min", min(mc.values()), str(min(mc.values())),
            f"v65.descriptives.D5_counts.{L}.MC_Channel_answered_calls (min)")
        put(f"MC.{L}.cells", len(mc), str(len(mc)), f"v65.descriptives.D5_counts.{L}.MC_Channel_answered_calls (cells)")
        pr = g["tests"][f"H_Lang_Presence_{L}"]   # v0.62 context (its primary test), from v0.62's scored file
        put(f"V62.{L}.rho", pr["rho_c"], num(pr["rho_c"]), f"v62.tests.H_Lang_Presence_{L}.rho_c")
        put(f"V62.{L}.verdict", pr["verdict"], pr["verdict"], f"v62.tests.H_Lang_Presence_{L}.verdict")
        put(f"V62.{L}.dL", pr["delta_L"], num(pr["delta_L"], sign=True), f"v62.tests.H_Lang_Presence_{L}.delta_L")
    for pair, r in d["descriptives"]["D2_pairwise_language_rho_c"].items():
        put(f"D2.{pair}.n", r["n"], str(r["n"]), f"v65.descriptives.D2_pairwise_language_rho_c.{pair}.n")
        put(f"D2.{pair}.rho", r["rho_c"], num(r["rho_c"]), f"v65.descriptives.D2_pairwise_language_rho_c.{pair}.rho_c")
    d3 = d["descriptives"]["D3_benchmark_t1_vs_t4_EN"]
    put("D3.n", d3["n"], str(d3["n"]), "v65.descriptives.D3_benchmark_t1_vs_t4_EN.n")
    put("D3.rho", d3["rho_c"], num(d3["rho_c"]), "v65.descriptives.D3_benchmark_t1_vs_t4_EN.rho_c")
    put("D4.status", d["descriptives"]["D4_home_language"]["status"], "NOT AVAILABLE",
        "v65.descriptives.D4_home_language.status")
    put("V62.joint", g["joint_reading"], g["joint_reading"], "v62.joint_reading")
    meta = {"v65_verdicts": {"path": str(V65.relative_to(ROOT)), "sha256": SHA_V65},
            "v62_verdicts": {"path": str(V62.relative_to(ROOT)), "sha256": SHA_V62}}
    OUT.write_text(json.dumps({"_meta": meta, "values": V}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)}: {len(V)} keys")


if __name__ == "__main__":
    main()
