#!/usr/bin/env python3
"""
brief_v0_64_values.py -- every number printed in the Muse Spark brief (TS-BR-v0.64-r1) and its chart.

Numbers are read by code, never typed:
  * results from the study's single locked scoring run, osf/v64/v64_verdicts.json (S-Q primary; S-Q0 gives the same
    verdict on every test), SHA-256 checked;
  * descriptives from osf/v64/descriptives/v64_descriptives.json (SHA-256 checked);
  * decision lines (0.70 and 0.60) from the locked scorer osf/v64/scripts/score_core_v0_64.py;
  * the AI-use statement verbatim from the paper draft (papers/v0_64/v0_64_paper_draft.md, Declarations).
Interface as reports/brief_v0_65_values.py: load() -> (Values, src), write_provenance(), chart_data().
ROOT is the worktree (AIAS_ROOT), never the main tree.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

ROOT = Path(os.environ.get("AIAS_ROOT") or Path(__file__).resolve().parents[1]).resolve()
VERDICTS = ROOT / "osf/v64/v64_verdicts.json"
VERDICTS_SHA = "b0deee20f7c439e779b8f5719e12467369114988ba37746d4e175f2240388454"
DESC = ROOT / "osf/v64/descriptives/v64_descriptives.json"
DESC_SHA = "80715948275935ea2408f41975852c1fb48985a498c7b3a81eb10f6b40b72175"
SCORER = ROOT / "osf/v64/scripts/score_core_v0_64.py"
PAPER_MD = ROOT / "papers/v0_64/v0_64_paper_draft.md"
PROV_OUT = ROOT / "reports/briefs/v0_64/brief_v0_64_provenance.json"


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def _round(x, nd):
    return Decimal(repr(float(x))).quantize(Decimal(1).scaleb(-nd), rounding=ROUND_HALF_UP)


def r2(x):
    return str(_round(x, 2)).replace("-", "−")


def r3(x):
    return str(_round(x, 3)).replace("-", "−")


def r4(x):
    return str(_round(x, 4)).replace("-", "−")


def i0(x):
    return f"{int(x):,}"


def pct0(x):
    return f"{int(_round(float(x) * 100, 0))}%"


def jget(obj, path):
    for k in path:
        obj = obj[k]
    return obj


class Values:
    def __init__(self, src):
        self.src = src
        self.vals, self.prov = {}, {}

    def _set(self, name, s, rec):
        if name in self.vals:
            raise KeyError(f"duplicate value {name}")
        self.vals[name] = s
        self.prov[name] = dict(rec, printed=s)
        return s

    def put(self, name, path, fmt, root="verdicts"):
        obj = self.src if root == "verdicts" else self.desc
        raw = jget(obj, path)
        return self._set(name, fmt(raw), {"kind": "value", "source": "osf/v64/v64_verdicts.json" if root == "verdicts"
                                          else "osf/v64/descriptives/v64_descriptives.json",
                                          "path": list(path), "raw": raw, "fmt": fmt.__name__})

    def rule(self, name, const, raw, fmt):
        return self._set(name, fmt(raw), {"kind": "rule", "source": "osf/v64/scripts/score_core_v0_64.py",
                                          "const": const, "raw": raw, "fmt": fmt.__name__})

    def derive(self, name, raw, how, fmt):
        return self._set(name, fmt(raw), {"kind": "derived", "how": how, "raw": raw, "fmt": fmt.__name__})

    def word(self, name, text, source):
        return self._set(name, text, {"kind": "wording", "source": source, "raw": text, "fmt": "verbatim"})


def ai_use_statement():
    m = re.search(r"## Use of AI tools \{-\}\n\n(.+?)\n", PAPER_MD.read_text(encoding="utf-8"))
    return m.group(1).strip()


def load():
    if _sha(VERDICTS) != VERDICTS_SHA:
        raise SystemExit("v64_verdicts.json differs from the scored file")
    if _sha(DESC) != DESC_SHA:
        raise SystemExit("v64_descriptives.json differs from the recorded descriptives")
    d = json.loads(VERDICTS.read_text(encoding="utf-8"))
    src = d["S-Q"]
    v = Values(src)
    v.desc = json.loads(DESC.read_text(encoding="utf-8"))
    p1, p2 = src["part1"], src["part2"]
    m = re.search(r"U_CONF, U_FALS = ([\d.]+), ([\d.]+)", SCORER.read_text(encoding="utf-8"))
    v.rule("BAR", "U_CONF", float(m.group(1)), r2)
    v.rule("BAR_LOW", "U_FALS", float(m.group(2)), r2)
    v.word("CHANCE", "0.50", "prereg: a value near one half means no link (chance level of the percentile measure)")
    # ---- Part 2: from named to chosen
    t = ("part2", "tests")
    v.put("H1", t + ("H1", "U"), r3)
    v.put("H1_LO", t + ("H1", "ci90", 0), r3)
    v.put("H1_HI", t + ("H1", "ci90", 1), r3)
    v.put("H1_N", t + ("H1", "n"), i0)
    v.put("H1_P", t + ("H1", "p"), r4)
    v.put("H2", t + ("H2", "U"), r3)
    v.put("H2_LO", t + ("H2", "ci90", 0), r3)
    v.put("H2_HI", t + ("H2", "ci90", 1), r3)
    v.put("H2_N", t + ("H2", "n"), i0)
    v.put("H3", t + ("H3", "U"), r3)
    v.put("H4_OR", t + ("H4", "OR_R"), r2)
    v.put("PANELP", ("part2", "sensitivities", "S-PanelP", "H1", "U"), r3)
    v.put("PANELP_LO", ("part2", "sensitivities", "S-PanelP", "H1", "ci90", 0), r3)
    v.put("PANELP_HI", ("part2", "sensitivities", "S-PanelP", "H1", "ci90", 1), r3)
    v.put("PANELP_N", ("part2", "sensitivities", "S-PanelP", "H1", "n"), i0)
    v.put("FIRST_THIRD", t + ("H5", "tercile_shares", "first"), pct0)
    # ---- the 72 free choices and the 27 that matched no unit
    v.put("OPEN_N", ("part2", "shares", "OPEN/muse-spark-1.3", "answered"), i0)
    ex = p2["checks"]["exclusions"]
    other = sum(ex.values())
    v.derive("OTHER_N", other, "sum of the OTHER exclusions in OPEN choices", i0)
    v.derive("OTHER_SPIRITS", ex["OPEN/muse-spark-1.3/spirits/OTHER"], "exclusions, spirits", i0)
    v.derive("OTHER_CARS", ex["OPEN/muse-spark-1.3/cars/OTHER"], "exclusions, cars", i0)
    top = p2["descriptives"]["2_open_other_top10"]
    short = sum(n for nm, n in top["cosmetics"])
    v.derive("SHORT_N", short, "e.l.f. (4) + L'Oréal (1) in 2_open_other_top10, cosmetics", i0)
    v.derive("OUTSIDE_N", other - short, "OTHER minus the short forms of listed brands", i0)
    # ---- concentration of choices
    conc = p2["descriptives"]["7_concentration"]
    for key, nm in (("cars", "CARS"), ("cosmetics", "COSM"), ("skincare", "SKIN"), ("spirits", "SPIR")):
        v.derive(f"TOP3_{nm}", conc[f"LIST/{key}"]["top3_share"], f"7_concentration LIST/{key} top3_share", r2)
    cs = p2["descriptives"]["1_choice_shares"]
    cars = {k: n for k, n in cs.items() if k.startswith("cars/LIST/")}
    tot = sum(cars.values())
    toy = sum(n for k, n in cars.items() if k.endswith("/Toyota"))
    rr = sum(n for k, n in cars.items() if k.endswith("/Rolls-Royce"))
    assert tot == toy + rr == 36
    v.derive("CARS_N", tot, "sum of cars/LIST choice counts", i0)
    v.derive("TOYOTA_N", toy, "cars/LIST Toyota", i0)
    v.derive("RR_N", rr, "cars/LIST Rolls-Royce", i0)
    # ---- v0.46 comparison, read from the verdict file's locked v0.46 values
    c46 = d["v46_locked_for_comparison"]
    v.derive("V46_POOLED", c46["pooled_U"], "v46_locked_for_comparison.pooled_U", r3)
    per = sorted(c46["per_chooser_U"].values())
    v.derive("V46_MIN", per[0], "min of v46_locked_for_comparison.per_chooser_U", r3)
    v.derive("V46_MAX", per[-1], "max of v46_locked_for_comparison.per_chooser_U", r3)
    v.word("V46_OR", "2.17", "TS-BR-v0.46-r2 prints 2.17 per standard deviation (v0.46 locked result)")
    v.word("SD_LO", "0.07", "prereg power note (power_note_v0_64.txt): sd_U about 0.07-0.09 for a concentrated chooser")
    v.word("SD_HI", "0.09", "prereg power note (power_note_v0_64.txt): sd_U about 0.07-0.09 for a concentrated chooser")
    v.derive("CALLS", v.desc["item8_cost_total"]["calls"], "descriptives item8_cost_total.calls", i0)
    # ---- Part 1: how it names brands
    oa = p1["H_Muse_Order_Agreement"]
    v.put("OA", ("part1", "H_Muse_Order_Agreement", "rho"), r3)
    v.put("OA_N", ("part1", "H_Muse_Order_Agreement", "n"), i0)
    v.rule("OA_BAR", "confirm_floor_min_LOO_minus_0.05", oa["confirm_floor_min_LOO_minus_0.05"], r2)
    ps = oa["per_substrate"]
    low = [ps[k]["rho"] for k in ("v0.19", "v0.20", "v0.21", "v0.22")]
    v.derive("OA_SUB_LO", min(low), "min per_substrate rho, v0.19 to v0.22", r2)
    v.derive("OA_SUB_HI", max(low), "max per_substrate rho, v0.19 to v0.22", r2)
    v.derive("OA_SPIR", ps["v0.23"]["rho"], "per_substrate v0.23 (premium spirits)", r2)
    cm = p1["H_Muse_Concentration"]
    v.put("C_M", ("part1", "H_Muse_Concentration", "C_M"), r3)
    v.derive("C_LO", cm["confirmed_band"][0], "confirmed_band[0]", r2)
    v.derive("C_HI", cm["confirmed_band"][1], "confirmed_band[1]", r2)
    kn = p1["H_Muse_KnownNotNamed"]
    rec = kn["recognised_by_M"]
    knn = kn["KNN"]
    k29 = round(knn["muse-spark-1.3"] * rec)
    v.derive("REC_N", rec, "recognised_by_M", i0)
    v.derive("KNN_N", k29, "KNN share x recognised, rounded", i0)
    v.derive("KNN_PCT", knn["muse-spark-1.3"], "KNN muse-spark-1.3", pct0)
    pan = [x for k, x in knn.items() if k != "muse-spark-1.3"]
    v.derive("KNN_PAN_LO", min(pan), "min KNN of the panel", pct0)
    v.derive("KNN_PAN_HI", max(pan), "max KNN of the panel", pct0)
    v.word("AI_USE", ai_use_statement(), "papers/v0_64/v0_64_paper_draft.md Declarations, Use of AI tools, verbatim")
    # guards for statements the text makes in words
    T = p2["tests"]
    assert [T[k]["verdict"] for k in ("H1", "H2", "H3", "H4")] == ["CONFIRMED", "CONFIRMED", "MARGINAL", "CONFIRMED"]
    assert T["H5"]["label"] == "order-sensitive"
    assert oa["verdict"] == "CONFIRMED" and cm["verdict"] == "CONFIRMED" and kn["descriptive"] is True
    assert p2["sensitivities"]["S-PanelP"]["H1"]["verdict"] == "CONFIRMED"
    assert v.desc["item8_cost_total"]["calls"] == 454 and p2["descriptives"]["2_open_samsung_group"]["n"] == 0
    assert float(v.vals["V46_MIN"]) <= float(v.vals["PANELP"]) <= float(v.vals["V46_MAX"])
    assert p1["H_Muse_Order_Agreement"]["n"] == 112
    return v, src


def chart_data(src):
    t = src["part2"]["tests"]
    s = src["part2"]["sensitivities"]["S-PanelP"]["H1"]
    return [
        {"key": "H1", "label": "From a list", "rho": t["H1"]["U"], "ci90": t["H1"]["ci90"], "n": t["H1"]["n"]},
        {"key": "PANELP", "label": "From a list, v0.46 Presence", "rho": s["U"], "ci90": s["ci90"], "n": s["n"]},
        {"key": "H2", "label": "Free choice", "rho": t["H2"]["U"], "ci90": t["H2"]["ci90"], "n": t["H2"]["n"]},
    ]


def write_provenance(v, extra=None):
    PROV_OUT.parent.mkdir(parents=True, exist_ok=True)
    out = {"_note": "Every number printed in TS-BR-v0.64-r1 and its chart: name -> source, JSON path (or locked "
                    "constant), raw value, format. Results: osf/v64/v64_verdicts.json (S-Q primary); descriptives: "
                    "osf/v64/descriptives/v64_descriptives.json; decision lines: osf/v64/scripts/score_core_v0_64.py.",
           "sources_sha256": {str(p.relative_to(ROOT)): _sha(p) for p in (VERDICTS, DESC, SCORER, PAPER_MD)},
           "values": v.prov}
    if extra:
        out.update(extra)
    PROV_OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False, default=str) + "\n", encoding="utf-8")
    return PROV_OUT


if __name__ == "__main__":
    v, src = load()
    for n, s in v.vals.items():
        print(f"{n:<14} {s if len(s) < 90 else s[:90] + '...'}")
