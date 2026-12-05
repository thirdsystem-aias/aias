#!/usr/bin/env python3
"""v1.31 draft r1: turn the power-simulation preview (dryrun/power_preview_v1_31.json) into the section 5.3
table and score criteria P1 to P8 mechanically, exactly as section 5.2 states them. Synthetic results only.
Run from the repository root. Writes dryrun/power_preview_table_v1_31.md and dryrun/power_preview_criteria_v1_31.json.
"""
import json, os, subprocess

ROOT = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, check=True).stdout.strip()
D = os.path.join(ROOT, "osf/methodology/v1_31/dryrun")
src = json.load(open(os.path.join(D, "power_preview_v1_31.json")))
rows = src["rows"]
NOISE = sorted({float(k.split("|sigma")[1]) for k in rows})


def r(scn, s):
    return rows[f"{scn}|sigma{s}"]


def cmfu(x):
    return "/".join(f"{x[v]:g}" for v in "CMFU")


crit = {}
crit["P1"] = {s: all(r("NULL", s)[h]["F"] <= 5 and r("NULL", s)[h]["U"] <= 10 for h in ("WP", "WN")) for s in NOISE}
crit["P2"] = {s: all(r("NULL", s)[h]["C"] >= 60 for h in ("WP", "WN")) for s in NOISE}
crit["P3"] = {s: all(r("P100", s)[h]["F"] >= 50 and r("P100", s)[h]["C"] <= 20 for h in ("WP", "WN")) for s in NOISE}
crit["P4"] = {s: all(r("D050P100", s)[h]["C"] <= 30 for h in ("WP", "WN")) and
              all(r("D050P100", s)[h]["F"] >= 50 for h in ("same_WP", "same_WN")) for s in NOISE}
scns = sorted({k.split("|")[0] for k in rows})
crit["P5"] = {s: all(min(r(c, s)["rated_median"][k] for k in ("t5", "W0", "WP", "WN")) >= 30 and
                     min(r(c, s)["cats3_share"].values()) >= 95 for c in scns) for s in NOISE}
crit["P6"] = {s: all(min(r(c, s)["rated_median"][k] for k in ("W0r1", "WPr1", "WNr1")) >= 20 and
                     max(r(c, s)[h]["U"] for h in ("same_WP", "same_WN")) <= 10 for c in scns) for s in NOISE}
crit["P7"] = {s: r("U100", s)["WP"]["F"] <= 10 for s in NOISE}
crit["P8"] = {s: r("N070", s)["WN"]["U"] <= 20 for s in NOISE}
summary = {k: {"by_noise": {str(s): v for s, v in d.items()}, "met_at_every_noise_level": all(d.values())} for k, d in crit.items()}
json.dump({"source": "power_preview_v1_31.json", "criteria": src["criteria"], "result": summary},
          open(os.path.join(D, "power_preview_criteria_v1_31.json"), "w"), indent=1, sort_keys=True)

order = ["NULL", "P025", "P050", "P100", "D050", "D100", "D050P100", "U100", "N070"]
lines = ["| Scenario | Noise SD | H21_WP C/M/F/U | H21_WN C/M/F/U | H21_Same_WP C/M/F/U | H21_Same_WN C/M/F/U | median ρ_T | median rated units (t5, W0, WP, WN; W0 run 1) |",
         "|---|---|---|---|---|---|---|---|"]
for c in order:
    for s in NOISE:
        x = r(c, s)
        rm = x["rated_median"]
        lines.append(f"| {c} | {s:g} | {cmfu(x['WP'])} | {cmfu(x['WN'])} | {cmfu(x['same_WP'])} | {cmfu(x['same_WN'])} | "
                     f"{x['T_rho_median']:.2f} | {rm['t5']:g}, {rm['W0']:g}, {rm['WP']:g}, {rm['WN']:g}; {rm['W0r1']:g} |")
lines += ["", "| Criterion | " + " | ".join(f"noise {s:g}" for s in NOISE) + " | met at every noise level |",
          "|---|" + "---|" * (len(NOISE) + 1)]
for k, d in crit.items():
    lines.append(f"| {k} | " + " | ".join("met" if d[s] else "missed" for s in NOISE) + f" | {'yes' if all(d.values()) else 'no'} |")
open(os.path.join(D, "power_preview_table_v1_31.md"), "w").write("\n".join(lines) + "\n")
print("\n".join(lines))
